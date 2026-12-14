# -*- coding: utf-8 -*-
"""把 H3 完整图切成「采样图 A」+「解码图 B」，用官方 latent cache 节点过盘。

A（跑 4090）：UNET/CLIP/VAE 装载 + TE 编码 + 采样 -> SaveMiniMaxH3AVLatentCache
B（跑 Pro5000）：VAELoader + LoadMiniMaxH3AVLatentCache -> 音频解码 + 视频解码 -> CreateVideo -> SaveVideo

切点选在 125 SamplerCustomAdvanced 的输出（nested video+audio latent）：
它是整条链路里唯一「GPU 大头已结束、后续全是尾巴」的位置，也是官方 latent cache
节点存在的理由（节点 DESCRIPTION 原文：for deferred VAE decoding）。

不做剪枝式省算：A 图该跑的 TE/采样一个不少，B 图该解的解码/压片一个不少，
只是把这两段放到不同进程里去跑，中间过一次盘。

用法：
    python split_graphs.py --base --duration 10 --seed 4242 --cache bench_out/av.safetensors
"""
import argparse
import json
import os
import time

import env

BIN_DIR = env.bin_dir()

from stage_timing import PROMPT, build_graph  # noqa: E402
from cond_split import (SplitPlanError, find_by_class,  # noqa: E402  TK-D-20261201-3 同族解析件（设计 §二：build_b 同型件居本文件）
                        VAE_DEVICE_CLASS)
from split_rules import EXEC_SAMPLERS  # noqa: E402  在册执行采样器类闭集（切点解析复用）

# TK-D-20261201-3 A10：切点采样器类闭集＝EXEC_SAMPLERS ∪ {SelfLiftH3Sampler}
# （lift 族在册面值·本票只解析编号不动切点＝切点现势不动）。
SELF_LIFT_SAMPLER_CLASS = "SelfLiftH3Sampler"
CUT_SAMPLER_CLASSES = frozenset(EXEC_SAMPLERS) | {SELF_LIFT_SAMPLER_CLASS}


def resolve_cut_sampler(graph):
    """切点采样器编号解析（具名件·零 mutation）：class∈CUT_SAMPLER_CLASSES
    恰一枚；0/≥2 枚＝切点不可表达/歧义 → SplitPlanError（消息带类集＋命中数）。"""
    hits = find_by_class(graph, CUT_SAMPLER_CLASSES)
    if not hits:
        raise SplitPlanError(
            "切点采样器缺位：类集 %s 命中 0 枚" % (sorted(CUT_SAMPLER_CLASSES),))
    if len(hits) > 1:
        raise SplitPlanError(
            "切点采样器歧义：类集 %s 命中 %d 枚（%s）"
            % (sorted(CUT_SAMPLER_CLASSES), len(hits), ",".join(hits)))
    return hits[0]


CACHE_NODE = "9001"
# A 图要摘掉的解码/封装侧节点（都有 125 之外的入口，摘掉不会悬空）
DECODE_SIDE = ["121", "122", "130", "950", "92"]

# --- V 门常驻强锚（TK-RAM-27 c案，solution-space §10.4）---
# 锚节点＝3001 实例内 custom node「VAEAnchorHold」（模块级 registry 持
# ModelPatcher 强引用，居 PromptExecutor.caches 之外）。注入形制＝每个
# VAELoader 输出边串入 passthrough（loader→anchor→消费者），登记键＝
# loader 的 vae_name 面值（装载签名）。缺省关（anchor=False），V 门面世腿
# （facade 三段腿）显式开——T/D 图与 1101/2001 提交面零扰动。
ANCHOR_NODE = "9006"
ANCHOR_CLASS = "VAEAnchorHold"
VAE_LOADER_CLASS = "VAELoader"


def v_dedicated_declares(services):
    """注入闸判据（具名件·守卫 B5 可测面）：锚只随 V-dedicated 门（services
    只含 V／AUX 不含 T＝3001 --highvram 驻留契约门）。T+V 双职旧形制门
    （2001 --vram-headroom 动态显存）＝False＝V 图字节缺省零扰动（锚与
    dynamic 管理器语义冲突，不入）。"""
    svc = services or []
    return "V" in svc and "T" not in svc


def _strip(graph, ids):
    g = json.loads(json.dumps(graph))
    for nid in ids:
        g.pop(str(nid), None)
    # 清掉任何指向已删除节点的输入（保险：万一有节点 id 大小写/字符串差异）
    gone = set(map(str, ids))
    for node in g.values():
        ins = node.get("inputs") or {}
        for k, v in list(ins.items()):
            if isinstance(v, list) and v and str(v[0]) in gone:
                ins.pop(k, None)
    return g


def build_a(graph, cache_path):
    """采样图：全链路跑到 125 采样结束，把 latent 存盘，不解码。"""
    g = _strip(graph, DECODE_SIDE)
    g[CACHE_NODE] = {
        "class_type": "SaveMiniMaxH3AVLatentCache",
        "inputs": {"samples": ["125", 0], "cache_path": cache_path},
        "_meta": {"title": "A: save av latent"},
    }
    return g


def _anchor_v_loaders(g):
    """TK-RAM-27 c案注入（确定性形制）：图内每个 VAELoader 输出一条
    VAEAnchorHold 登记边，锚节点持全部 loader（一次登记＝一代换锚：
    先弃旧锚同拍挂新锚的语义在锚节点内部闭合，见 3001 实例内
    custom_nodes/comfyui-vae-residency-anchor）。

    重接线：原吃 loader 输出的每条输入边改吃锚节点对应输出槽
    （vae_1→out0, vae_2→out1）。loader 节点本体保留（锚键取值源）。
    无 VAELoader＝不注入（零扰动）。返回 (g, n_loaders)。"""
    loaders = sorted((nid for nid, n in g.items()
                      if n.get("class_type") == VAE_LOADER_CLASS),
                     key=lambda x: (len(x), str(x)))
    if not loaders:
        return g, 0
    slot = {}
    node_inputs = {"vae_1": [loaders[0], 0],
                   "vae_name_1": str(g[loaders[0]]["inputs"].get("vae_name", ""))}
    if len(loaders) > 1:
        node_inputs["vae_2"] = [loaders[1], 0]
        node_inputs["vae_name_2"] = str(g[loaders[1]]["inputs"].get("vae_name", ""))
    for i, nid in enumerate(loaders):
        slot[nid] = i
    g[ANCHOR_NODE] = {
        "class_type": ANCHOR_CLASS,
        "inputs": node_inputs,
        "_meta": {"title": "V: anchor VAE patchers (resident across cache resets)"},
    }
    for nid, node in g.items():
        if nid == ANCHOR_NODE:
            continue
        ins = node.get("inputs") or {}
        for k, v in list(ins.items()):
            if isinstance(v, list) and len(v) >= 2 and str(v[0]) in slot:
                ins[k] = [ANCHOR_NODE, slot[str(v[0])]]
    return g, len(loaders)


def build_b(graph, cache_path, device="gpu:0", anchor=False):
    """解码图：只留 VAE 与解码/封装，从盘上读 latent。
    anchor=True＝TK-RAM-27 V 门常驻强锚注入（仅 3001 门腿传 True）。
    TK-D-20261201-3 A10：keep 白名单保留编号形制（设计 §二 定形）；
    device 写换代＝按 VAE_DEVICE_CLASS 类解析（旧 181/182 认死 if-in-g
    守卫语义等价·缺位跳过＝可选降级）；解码入口重接换代＝边数据驱动
    （旧 121/122 裸索引＝同族潜在炸点）：重接目标＝B 图内
    消费切点 sampler slot0 的边集（切点编号解析自原图·现势不动）；
    空边集＝切点消费边不可表达 → SplitPlanError（禁 KeyError 裸抛）。
    零位移律：11 枚现役模板上该边集恒＝{(121,"samples"),(122,"samples")}。"""
    keep = {"119", "120", "181", "182", "121", "122", "130", "92", "950"}
    g = {k: v for k, v in json.loads(json.dumps(graph)).items() if k in keep}
    for nid in find_by_class(g, [VAE_DEVICE_CLASS]):
        g[nid]["inputs"]["device"] = device
    sampler = resolve_cut_sampler(graph)
    cut_edges = sorted(((nid, k) for nid, node in g.items()
                        for k, v in (node.get("inputs") or {}).items()
                        if isinstance(v, list) and len(v) >= 2
                        and str(v[0]) == str(sampler) and v[1] == 0),
                       key=lambda e: (len(str(e[0])), str(e[0])))
    if not cut_edges:
        raise SplitPlanError(
            "VAEDecode/VAEDecodeAudio 侧无切点消费边（切点 %s slot0 消费者=0）"
            % sampler)
    g[CACHE_NODE] = {
        "class_type": "LoadMiniMaxH3AVLatentCache",
        "inputs": {"cache_path": cache_path},
        "_meta": {"title": "B: load av latent"},
    }
    # 重接解码入口：原吃切点 sampler slot0 的边集逐边改吃 cache 节点
    for nid, key in cut_edges:
        g[nid]["inputs"][key] = [CACHE_NODE, 0]
    if anchor:
        g, _n = _anchor_v_loaders(g)
    return g


def validate(g, tag):
    """零悬空引用检查（本地静态校验，不占 GPU）。"""
    ids = set(g)
    bad = []
    for nid, node in g.items():
        for k, v in (node.get("inputs") or {}).items():
            if isinstance(v, list) and len(v) >= 2 and str(v[0]) not in ids:
                bad.append(f"{nid}.{k} -> {v[0]}")
    if bad:
        raise SystemExit(f"[{tag}] 悬空引用: {bad}")
    print(f"[{tag}] nodes={len(g)} 悬空引用=0", flush=True)
    return g


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--duration", type=float, default=10)
    ap.add_argument("--seed", type=int, default=4242)
    ap.add_argument("--turbo", dest="turbo", action="store_true", default=False)
    ap.add_argument("--base", dest="turbo", action="store_false")
    ap.add_argument("--steps", type=int, default=0)
    ap.add_argument("--warmup", type=float, default=None)
    ap.add_argument("--cache")
    ap.add_argument("--device", default="gpu:0", help="B 图 VAE 所在设备（单实例内可用 gpu:1）")
    ap.add_argument("--out")
    args = ap.parse_args()

    tag = f"{'turbo' if args.turbo else 'base'}{args.duration:g}s_s{args.seed}"
    cache = args.cache or os.path.join(BIN_DIR, f"{tag}.safetensors")
    os.makedirs(os.path.dirname(cache), exist_ok=True)

    graph = build_graph(args.turbo, args.duration, args.seed, PROMPT)
    if args.steps:
        graph["124"]["inputs"]["steps"] = args.steps
        if "159" in graph:
            graph["159"]["inputs"]["steps"] = args.steps
    if args.warmup is not None and "159" in graph:
        graph["159"]["inputs"]["warmup_ratio"] = args.warmup

    a = validate(build_a(graph, cache), "A/采样")
    b = validate(build_b(graph, cache, args.device), "B/解码")

    out = args.out or os.path.join(BIN_DIR, f"{tag}_graphs.json")
    json.dump({"a": a, "b": b, "cache": cache}, open(out, "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    print(f"[graph] A={len(a)} 节点  B={len(b)} 节点  cache={cache}", flush=True)
    print(f"[json] {out}", flush=True)


if __name__ == "__main__":
    main()
