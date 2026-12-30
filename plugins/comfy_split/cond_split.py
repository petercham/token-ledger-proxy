# -*- coding: utf-8 -*-
"""conditioning 过盘无损验证 —— 整图(对照) vs T图(TE) + DV图(采样+解码).

背景：三级流水（N-1 解码 ∥ N 采样 ∥ N+1 TE）要求 TE 产物能过盘。
ComfyUI 自带 SaveConditioning/ConditioningLoader（comfy_extras/nodes_cond.py），
MiniMaxH3*ToVideo 产出器（编号按类解析＝TE_PRODUCER_CLASSES，TK-D-20261201-3）
返回 (cond, empty_av_latent)：
  - cond      -> SaveConditioning 存 safetensors（搬到 models/embeddings 才能 Load）
  - empty latent -> 与采样后的 latent 同结构，用 Save/LoadMiniMaxH3AVLatentCache 过盘

验证口径（同 seed、同 prompt、同设备）：
  臂1 整图      build_graph 原图直接跑           -> base.mp4
  臂2 T 图      CLIP+产出器（编号按类解析） -> SaveConditioning + SaveAVLatentCache
  臂3 DV 图     LoadConditioning + LoadAVLatentCache -> 采样+解码+SaveVideo -> split.mp4
  drift_metrics(臂1, 臂3) 预期 SSIM≈1.0（TE 同设备同权重，应逐位一致）。

用法：python cond_split.py --seed 4242 [--base-only]
"""
import argparse
import json
import os
import shutil
import time
import urllib.request

try:  # 环境档案优先（profile.load 带指纹校验）；档案缺失退回缺端口，便于单跑调试
    from profile import urls as _urls
    BASE = _urls()["A"]
except Exception:
    BASE = "http://127.0.0.1:1101"
import env

ROOT = env.work_dir()
BIN_DIR = env.bin_dir()
COMFY_OUT = env.comfy_out()
EMBEDS = env.embeds()
OPENER = urllib.request.build_opener(urllib.request.ProxyHandler({}))

from stage_timing import PROMPT, build_graph  # noqa: E402

SAVE_COND, LOAD_COND = "9002", "9004"
SAVE_EMPTY, LOAD_EMPTY = "9003", "9005"

# TK-D-20261201-3（设计正文 §二）：认死节点号→按类解析。T_KEEP 编号白名单退役。
TE_PRODUCER_CLASSES = ("MiniMaxH3UnifiedToVideo", "MiniMaxH3ImageToVideo",
                       "MiniMaxH3ReferenceToVideo")   # 在册 TE 产出器类闭集（条件+空latent 双输出族）
CLIP_DEVICE_CLASS = "SelectCLIPDevice"                # 可选设备闸类（现 180 之职）
VAE_DEVICE_CLASS = "SelectVAEDevice"                  # build_b 181/182 之职（可选）
CLIP_LOADER_FAMILY = "CLIPLoader"                     # clip 链终点装载类族（endswith 口径）
# T 闭包裁剪口径（设计 §二）：这些入边键不下钻；装载类本体入闭包、其上游不入
T_EXCLUDE_KEYS = ("vae", "audio_vae", "first_frame", "last_frame")
T_LOADER_STOP = ("VAELoader", "LoadImage", "LoadVideo", "LoadAudio",
                 "UNETLoader", "LoraLoader")

# TK-D-20261201-4（设计正文 §2.2＋§六注记⑤-⑨b 两级性质定形）：
# 两表＝唯一判定面（票修订注①：兜底句作废）——表内类按表判定、
# 表外类 pop/摘除沿现语义逐字不动；面值表增行走登记票通道。
VAE_REQUIRED_PRODUCERS = frozenset({"MiniMaxH3ImageToVideo"})
# 校验级（t2 轴·裁决②）：schema required 回填＝提交校验必连；链上 execute
# 无 keyframes 分支不发生 VAE 编码＝回填满足校验而非业务编码（§〇 面值表
# MiniMaxH3ImageToVideo 行「必填＝提交校验必连，不连＝400」升格定形口径）

VAE_CONSUMED_CLASSES = frozenset({"SelfLiftH3Sampler", "MiniMaxH3AddGuide"})
# 业务级（ref2/edit 轴·裁决①）：DiT 前输入资产 VAE 编码业务必用＝回填承载
# D 段编码动作（SelfLift 重编码锚 progressive_sample 内 vae.encode／AddGuide
# 引导编码），非校验兜底


class SplitPlanError(Exception):
    """拆段计划不可表达——具名异常，消息必带类名＋实际命中数；
    禁 KeyError 裸抛（旧炸形＝KeyError '180'/'126' 无名目）。
    沿门面现腿＝任务级 error（与旧 KeyError 同落点同形制，仅名目消息改善）。"""


def _nid_sort(nid):
    return (len(str(nid)), str(nid))


def find_by_class(graph, classes):
    """类名→节点号动态解析：命中节点号列表，排序键 (len(nid), nid)（确定性）。"""
    return sorted((nid for nid, node in graph.items()
                   if node.get("class_type") in classes), key=_nid_sort)


def _edge_consumers(graph, src, slot):
    """全图中消费 src:slot 的边集 [(nid, input_key)]（边数据驱动·零认死）。"""
    return sorted(((nid, k) for nid, node in graph.items()
                   for k, v in (node.get("inputs") or {}).items()
                   if isinstance(v, list) and len(v) >= 2
                   and str(v[0]) == str(src) and v[1] == slot),
                  key=lambda e: _nid_sort(e[0]))


def resolve_split_anchors(graph):
    """一次性解析锚点集（纯函数·零 mutation·设计正文 §二签名级定形）：
      producer       ：恰一枚 class∈TE_PRODUCER_CLASSES；0 或 ≥2 枚 → SplitPlanError（必需）
      clip_chain     ：producer.inputs["clip"] 上游链（SelectCLIPDevice 存则含之，缺则
                       直取 CLIPLoader；链未到 CLIPLoader 族 → SplitPlanError＝必需项）
      cond_targets   ：全图中消费 producer:0 的边集 [(nid, input_key)]；空 → SplitPlanError（必需）
      latent_targets ：全图中消费 producer:1 的边集（见 build_dv：空＝跳过，非炸）
    """
    hits = find_by_class(graph, TE_PRODUCER_CLASSES)
    if not hits:
        raise SplitPlanError(
            "TE 产出器缺位：类 %s 命中 0 枚" % (TE_PRODUCER_CLASSES,))
    if len(hits) > 1:
        raise SplitPlanError(
            "TE 产出器切点歧义：类 %s 命中 %d 枚（%s）"
            % (TE_PRODUCER_CLASSES, len(hits), ",".join(hits)))
    prod = hits[0]
    chain, seen, v = [], {prod}, (graph[prod].get("inputs") or {}).get("clip")
    while isinstance(v, list) and len(v) >= 2:
        src = str(v[0])
        if src in seen:
            break
        if src not in graph:
            raise SplitPlanError(
                "clip 链引用图外节点 %s（自 %s）" % (src, prod))
        chain.append(src)
        seen.add(src)
        v = (graph[src].get("inputs") or {}).get("clip")
    if not chain or not any(
            str(graph[c].get("class_type", "")).endswith(CLIP_LOADER_FAMILY)
            for c in chain):
        raise SplitPlanError(
            "CLIPLoader 链缺位：产出器 %s clip 入边链 %s 未到装载类族 %s"
            % (prod, chain, CLIP_LOADER_FAMILY))
    cond = _edge_consumers(graph, prod, 0)
    if not cond:
        raise SplitPlanError(
            "条件重接边集为空：产出器 %s（%s）slot0 无任何消费者＝切点不可表达"
            % (prod, graph[prod].get("class_type")))
    return {"producer": prod, "clip_chain": chain,
            "cond_targets": cond, "latent_targets": _edge_consumers(graph, prod, 1)}


def _t_member_ids(graph, prod):
    """T 成员判定＝producer ∪ 其输入边祖先闭包（排除键 vae/audio_vae/
    first_frame/last_frame/ref_*；止于装载类·本体入、上游不入）。
    TK-D-20261201-4（设计 §2.2 build_t 换代）：producer 类∈
    VAE_REQUIRED_PRODUCERS 时其 vae/audio_vae 供给边例外下钻至
    VAELoader（loader 本体入闭包、上游不入——VAELoader 零输入）；
    表外类排除键零动。供给链引用图外节点＝SplitPlanError（具名·
    禁静默毁图）。
    零位移律：base/edit/lift/lift_edit 四枚现役模板上该闭包与旧 T_KEEP
    逐枚相等（预演算 extra=missing=∅，守卫册静态腿在案）。"""
    ids = {prod}
    stack = [prod]
    vae_keys = ()
    if str((graph.get(prod) or {}).get("class_type") or "") \
            in VAE_REQUIRED_PRODUCERS:
        vae_keys = ("vae", "audio_vae")
    while stack:
        nid = stack.pop()
        ct = str((graph.get(nid) or {}).get("class_type") or "")
        if any(ct.startswith(p) for p in T_LOADER_STOP):
            continue
        for k, v in ((graph[nid].get("inputs") or {}).items()):
            if nid == prod and k in vae_keys:
                # 必填产出器 VAE 供给链例外下钻；引用图外＝具名炸
                if isinstance(v, list) and len(v) >= 2 \
                        and str(v[0]) not in graph:
                    raise SplitPlanError(
                        "VAE 供给链引用图外节点 %s（@产出器 %s 类 %s 键 %s）"
                        % (v[0], prod, ct, k))
            elif k in T_EXCLUDE_KEYS or k.startswith("ref_"):
                continue
            if isinstance(v, list) and len(v) >= 2:
                src = str(v[0])
                if src in graph and src not in ids:
                    ids.add(src)
                    stack.append(src)
    return ids


def vae_backfill_closure(graph, t_members):
    """VAE 供给链回填豁免闭包（TK-D-20261201-4 设计 §2.2 具名件，
    facade strip 腿消费——回填落点＝strip 现位，build_dv 内做会被再摘）：
    consumer 类∈VAE_CONSUMED_CLASSES（业务级·ref2/edit 轴·裁决①）＋
    该 consumer 居 D 留存侧（∉t_members）＋其 vae/audio_vae 入边在原图
    在场 → 沿该入边上溯至 VAELoader 止（途经 SelectVAEDevice 等设备节点
    一并回填＝豁免摘除、边字节保全、设备面值保持模板自有值＝现势律）。
    入边缺位＝零回填＝平凡豁免（票修订注② e) 形制）。上溯引用图外节点
    ＝SplitPlanError（消息带类名＋边面值·禁静默毁图）。
    返回＝豁免节点号集合（边数据驱动·零业务语义·两表唯一判定面）。"""
    exempt = set()
    for nid, node in graph.items():
        if str(node.get("class_type") or "") not in VAE_CONSUMED_CLASSES:
            continue
        if nid in t_members:
            continue
        for k in ("vae", "audio_vae"):
            v = (node.get("inputs") or {}).get(k)
            if not (isinstance(v, list) and len(v) >= 2):
                continue            # 入边缺位＝零回填（平凡豁免·非炸）
            stack = [str(v[0])]
            while stack:
                src = stack.pop()
                if src not in graph:
                    raise SplitPlanError(
                        "VAE 供给链引用图外节点 %s（@consumer %s 类 %s 键 %s）"
                        % (src, nid, node.get("class_type"), k))
                if src in exempt:
                    continue        # 该链已溯过＝幂等跳过（其余支链续溯）
                exempt.add(src)
                if str(graph[src].get("class_type") or "") \
                        .startswith("VAELoader"):
                    continue        # 装载类＝链头（零输入，本体入即止）
                for sv in (graph[src].get("inputs") or {}).values():
                    if isinstance(sv, list) and len(sv) >= 2:
                        stack.append(str(sv[0]))
    return exempt


def _clone(g):
    return json.loads(json.dumps(g))


def build_t(graph, emb_prefix, empty_cache, anchors=None):
    a = anchors or resolve_split_anchors(graph)
    prod = a["producer"]
    g = {k: v for k, v in _clone(graph).items() if k in _t_member_ids(graph, prod)}
    # TK-D-20261201-4 pop 换代（两表唯一判定面＝票修订注①）：
    # 必填表内类（VAE_REQUIRED_PRODUCERS）不 pop——vae 链已由 _t_member_ids
    # 例外下钻入 T（loader 本体在图＝清线不误伤）；表外类（Unified/
    # Reference 等）pop 沿现语义逐字不动（守卫 f) 钉死面）。
    if graph[prod].get("class_type") not in VAE_REQUIRED_PRODUCERS:
        # 纯文生视频：产出器的 vae/audio_vae 输入用不到（无关键帧/参考），摘掉免得白载 VAE
        for k in ("vae", "audio_vae"):
            g[prod]["inputs"].pop(k, None)
    # 模板文件版：T 图自足律——任何 T 成员的入边指向 T 外节点即清线
    # （旧 A4 只裁产出器；闭包换代后同律扩至全体成员，零悬空硬保）
    for node in g.values():
        for k, v in list((node.get("inputs") or {}).items()):
            if isinstance(v, list) and len(v) >= 2 and str(v[0]) not in g:
                node["inputs"].pop(k, None)
    # 设备闸＝SelectCLIPDevice 经 clip 链解析：存在则写（现语义），缺位跳过
    # （可选降级·设备面归模板自有值；禁新增对 CLIPLoader 的 device 改写）
    for nid in a["clip_chain"]:
        if g.get(nid, {}).get("class_type") == CLIP_DEVICE_CLASS:
            g[nid]["inputs"]["device"] = "gpu:0"
    g[SAVE_COND] = {"class_type": "SaveConditioning",
                    "inputs": {"conditioning": [prod, 0], "filename_prefix": emb_prefix},
                    "_meta": {"title": "T: save conditioning"}}
    g[SAVE_EMPTY] = {"class_type": "SaveMiniMaxH3AVLatentCache",
                     "inputs": {"samples": [prod, 1], "cache_path": empty_cache},
                     "_meta": {"title": "T: save empty av latent"}}
    return g


def build_dv(graph, conditioning_name, empty_cache, anchors=None):
    a = anchors or resolve_split_anchors(graph)
    t_members = _t_member_ids(graph, a["producer"])
    g = {k: v for k, v in _clone(graph).items() if k not in t_members}
    # TK-DEFECT-H3-BUILD-DV-BASELINE-DANGLING-20261224-1：供给节点双图留存——
    # 必填产出器 VAE 供给链例外下钻吸入的供给节点（VAELoader），当 D 侧
    # 另有非 T 成员消费者（边数据驱动·消费 src:0 的节点 ∉ t_members）时，
    # DV 图补回一份；T 图例外下钻逐字保留（producer vae 必填边保全＝
    # 提交校验必连·宿主 schema required_input_missing·禁出 T 成员）。
    # 消费者全在 T 侧时不补回＝T 单图现势零变。
    if str((graph.get(a["producer"]) or {}).get("class_type") or "") \
            in VAE_REQUIRED_PRODUCERS:
        for k, v in ((graph[a["producer"]].get("inputs") or {}).items()):
            if k in ("vae", "audio_vae") and isinstance(v, list) and len(v) >= 2:
                src = str(v[0])
                if src in t_members and _edge_consumers(graph, src, 0) and \
                        any(nid not in t_members for nid, _ in
                            _edge_consumers(graph, src, 0)):
                    g[src] = _clone(graph)[src]
    g[LOAD_COND] = {"class_type": "ConditioningLoader",
                    "inputs": {"conditioning_name": conditioning_name},
                    "_meta": {"title": "DV: load conditioning"}}
    g[LOAD_EMPTY] = {"class_type": "LoadMiniMaxH3AVLatentCache",
                     "inputs": {"cache_path": empty_cache},
                     "_meta": {"title": "DV: load empty av latent"}}
    # 认死重接换代＝边数据重接（设计 §二 A8/A9）：cond/latent 逐边改写，
    # mref 形多消费者全重接（修 147/162/169 悬空缺口）；lift 族 300 一并重接＝修炸。
    for nid, key in a["cond_targets"]:
        if nid in g:
            g[nid]["inputs"][key] = [LOAD_COND, 0]
    # 工程席定形注（回流件在案）：latent_targets 空＝跳过不炸——设计降级表标
    # 「必需」，但票 §五-3 未设该红样且两册回归夹具（125 吃 Empty 空 latent）
    # 坐实空集＝合法现役形制；炸之＝违判据 2 零位移。cond 空炸沿设计逐字。
    for nid, key in a["latent_targets"]:
        if nid in g:
            g[nid]["inputs"][key] = [LOAD_EMPTY, 0]
    return g


def validate(g, tag):
    ids = set(g)
    bad = [f"{nid}.{k} -> {v[0]}" for nid, node in g.items()
           for k, v in (node.get("inputs") or {}).items()
           if isinstance(v, list) and len(v) >= 2 and str(v[0]) not in ids]
    if bad:
        raise SystemExit(f"[{tag}] 悬空引用: {bad}")
    print(f"[{tag}] nodes={len(g)} 悬空=0", flush=True)
    return g


# ---------------------------------------------------------------- 提交与等待

def submit(graph, client_id="condsplit"):
    body = json.dumps({"prompt": graph, "client_id": client_id}).encode()
    req = urllib.request.Request(BASE + "/prompt", data=body,
                                 headers={"Content-Type": "application/json"})
    r = json.loads(OPENER.open(req, timeout=60).read())
    if "error" in r:
        raise SystemExit(f"submit error: {json.dumps(r, ensure_ascii=False)[:800]}")
    return r["prompt_id"]


def wait(pid, timeout=1800):
    t0 = time.time()
    while time.time() - t0 < timeout:
        h = json.loads(OPENER.open(f"{BASE}/history/{pid}", timeout=30).read())
        if pid in h:
            st = h[pid].get("status", {})
            if st.get("status_str") != "success":
                # 把报错节点摘要打出来
                for e in (st.get("messages") or []):
                    print("  [err]", json.dumps(e, ensure_ascii=False)[:500], flush=True)
                raise SystemExit(f"history {pid}: {st.get('status_str')}")
            return h[pid], time.time() - t0
        time.sleep(2)
    raise SystemExit(f"timeout waiting {pid}")


def newest_in(folder, ext):
    best, mt = None, 0
    for d, _, fs in os.walk(folder):
        for f in fs:
            if f.endswith(ext):
                p = os.path.join(d, f)
                m = os.path.getmtime(p)
                if m > mt:
                    best, mt = p, m
    return best


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", type=int, default=4242)
    ap.add_argument("--duration", type=float, default=5.0)
    ap.add_argument("--warmup", type=float, default=0.2)
    args = ap.parse_args()

    tag = f"csplit_s{args.seed}"
    emb_prefix = f"conditioning/{tag}"
    emb_name = None
    empty_cache = os.path.join(BIN_DIR, f"{tag}_empty.safetensors")
    os.makedirs(BIN_DIR, exist_ok=True)

    graph = build_graph(False, args.duration, args.seed, PROMPT)
    if args.warmup is not None:
        graph["159"]["inputs"]["warmup_ratio"] = args.warmup

    # ---- 臂1 整图对照 ----
    print("== 臂1 整图对照 ==", flush=True)
    t0 = time.time()
    pid = submit(graph, client_id=tag + "_full")
    _, dur_full = wait(pid)
    full_mp4 = newest_in(os.path.join(COMFY_OUT, "video"), ".mp4")
    dst_full = os.path.join(ROOT, f"vid_{tag}_full.mp4")
    shutil.copyfile(full_mp4, dst_full)
    print(f"  整图 {dur_full:.1f}s -> {dst_full}", flush=True)

    # ---- 臂2 T 图 ----
    print("== 臂2 T 图 (TE) ==", flush=True)
    t_graph = validate(build_t(graph, emb_prefix, empty_cache), "T")
    t0 = time.time()
    pid = submit(t_graph, client_id=tag + "_T")
    hist, dur_t = wait(pid)
    cond_file = newest_in(os.path.join(COMFY_OUT, "conditioning"), ".safetensors")
    emb_name = f"{tag}.safetensors"
    os.makedirs(EMBEDS, exist_ok=True)
    shutil.copyfile(cond_file, os.path.join(EMBEDS, emb_name))
    esz = os.path.getsize(empty_cache) / 1e6
    csz = os.path.getsize(cond_file) / 1e6
    print(f"  T {dur_t:.1f}s  conditioning={csz:.1f}MB  empty_latent={esz:.1f}MB", flush=True)

    # ---- 臂3 DV 图 ----
    print("== 臂3 DV 图 (采样+解码) ==", flush=True)
    dv_graph = validate(build_dv(graph, emb_name, empty_cache), "DV")
    pid = submit(dv_graph, client_id=tag + "_DV")
    _, dur_dv = wait(pid)
    dv_mp4 = newest_in(os.path.join(COMFY_OUT, "video"), ".mp4")
    dst_dv = os.path.join(ROOT, f"vid_{tag}_split.mp4")
    shutil.copyfile(dv_mp4, dst_dv)
    print(f"  DV {dur_dv:.1f}s -> {dst_dv}", flush=True)
    print(f"\n汇总: 整图 {dur_full:.1f}s | T {dur_t:.1f}s | DV {dur_dv:.1f}s "
          f"| T+DV {dur_t + dur_dv:.1f}s", flush=True)
    print(f"对照: {dst_full}\n切分: {dst_dv}", flush=True)


if __name__ == "__main__":
    main()
