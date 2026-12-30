# -*- coding: utf-8 -*-
"""节点级阶段计时探针 —— 直接向 ComfyUI /prompt 提交，自己当客户端收事件。

为什么不用网关：ComfyUI 的 executing / progress 事件只发给「提交该 prompt 的
client_id」，旁听收不到（实测 60 秒窗口只收到 status）。所以计时必须自己提交。

图从 /history 里捞真实提交图（已由网关做过去引用/参数注入），只改这几处：
  132 PrimitiveFloat   -> duration
  129 RandomNoise      -> seed
  160 LoraLoader       -> strength 1.0(turbo) / 0.0(base)
  124 BasicScheduler   -> steps 8 / 20
  159 Spark            -> steps / warmup_ratio（turbo 0，base 0.2）
  138 文本             -> prompt

输出：每段耗时（TE / 采样 / VAE 解码 / 封装压片）+ 逐节点明细，落 JSON。

用法：
  python stage_timing.py --duration 5  --turbo --label probe_turbo5
  python stage_timing.py --duration 14.4 --base --label probe_base14
"""
import argparse
import asyncio
import json
import os
import time
import urllib.request

import aiohttp

try:  # 环境档案优先；档案缺失退回缺端口，便于单跑调试
    from profile import urls as _urls
    BASE = _urls()["A"]
except Exception:
    BASE = "http://127.0.0.1:1101"
OPENER = urllib.request.build_opener(urllib.request.ProxyHandler({}))
import env

PROMPT = "中远景，一只蝴蝶在空中飞舞，一只小猫一跃而起腾空抓向蝴蝶，蝴蝶闪开飞走，真实感毛发，真实比例\n"
OUT_DIR = env.work_dir()
WF = env.workflow_template()
CLIENT_ID = "stageprobe"

# 按真实提交图的节点号归属（一次执行里每个节点只会出现一次）
STAGES = {
    "装载（UNET/CLIP/两个VAE）": {"127", "128", "119", "120"},
    "TE编码（CLIP→条件/空latent）": {"180", "136"},
    "采样（含补丁/调度）": {"160", "156", "162", "158", "159", "123", "124", "129", "126", "125"},
    "VAE解码（audio+video）": {"181", "182", "121", "122"},
    "封装压片（CreateVideo/SaveVideo）": {"130", "950", "92"},
}


def get(path, timeout=30):
    return json.loads(OPENER.open(BASE + path, timeout=timeout).read().decode())


def pick_template(turbo: bool, duration: float):
    """从 history 里挑一张真实提交图；没有同配方时退化为任意一张
    （build_graph 会把 LoRA 强度/步数改成目标配方，图结构是同一张）。"""
    h = get("/history?max_items=30", timeout=40)
    best, best_score = None, 1e9
    for pid, e in h.items():
        pr = e.get("prompt") or []
        if len(pr) < 3:
            continue
        g = pr[2]
        if "160" not in g or "132" not in g or "124" not in g:
            continue
        if "970" in g or "300" in g:   # edit/lift-edit 档模板（vpack/zero-out），base 图里没有
            continue
        is_turbo = float(g["160"]["inputs"].get("strength_model", 0)) > 0
        d = abs(float(g["132"]["inputs"].get("value", 0)) - duration)
        score = d + (0 if is_turbo == turbo else 100)  # 配方不同罚 100 秒
        if score < best_score:
            best, best_score = (pid, g), score
    if best is None:
        # 实例刚重启、history 为空：直接读网关的 base 工作流模板（同结构）
        wf = json.load(open(WF, encoding="utf-8"))
        # 套网关 device_weights.yaml 的权重覆盖（模板文件里是上游默认文件名，本机不存在）
        dw = os.path.join(os.path.dirname(WF), "..", "device_weights.yaml")
        if os.path.exists(dw):
            cur, node, kv = None, None, {}
            for line in open(dw, encoding="utf-8"):
                s = line.strip()
                if s.startswith("- workflow:"):
                    cur = s.split(":", 1)[1].strip()
                elif s.startswith('node:'):
                    node = s.split(":", 1)[1].strip().strip('"')
                elif s.startswith("set:"):
                    kv = {}
                elif cur and node and kv is not None and ":" in s and not s.startswith("#"):
                    k, v = s.split(":", 1)
                    if k.strip() and v.strip():
                        kv[k.strip()] = v.strip()
                if cur and cur.endswith("video_minimax_h3.json") and node and kv and node in wf:
                    wf[node]["inputs"].update(kv)
        if "160" in wf and "132" in wf and "124" in wf:
            return ("template-file", wf)
        raise SystemExit("history 空且模板文件缺关键节点")
    return best


def splice_spark(g: dict):
    """把 Spark 节点按 workflow 文件里的定义补回图里（history 图可能是旁路版）。"""
    if "159" in g and g.get("158", {}).get("inputs", {}).get("model") == ["159", 0]:
        return "history 自带"
    wf = json.load(open(WF, encoding="utf-8"))
    if "159" not in wf:
        return "文件里无 159"
    node = json.loads(json.dumps(wf["159"]))
    node["inputs"]["model"] = ["156", 0]
    g["159"] = node
    g["158"]["inputs"]["model"] = ["159", 0]
    return "从文件补入"


def build_graph(turbo: bool, duration: float, seed: int, prompt: str = PROMPT):
    pid, g = pick_template(turbo, duration)
    g = json.loads(json.dumps(g))  # deep copy
    how = splice_spark(g)
    g["132"]["inputs"]["value"] = duration
    g["129"]["inputs"]["noise_seed"] = seed
    g["138"]["inputs"]["value"] = prompt
    g["160"]["inputs"]["strength_model"] = 1.0 if turbo else 0.0
    steps = 8 if turbo else 20
    g["124"]["inputs"]["steps"] = steps
    if "159" in g:
        g["159"]["inputs"]["steps"] = steps
        g["159"]["inputs"]["warmup_mode"] = "warmup_ratio"
        g["159"]["inputs"]["warmup_ratio"] = 0.0 if turbo else 0.2
        g["159"]["inputs"]["warmup_steps"] = 4
        g["159"]["inputs"]["topk_ratio"] = 0.2
    print(f"[graph] template {pid[:8]}  nodes={len(g)}  spark={how}  steps={steps} "
          f"warmup={'0' if turbo else '0.2'}", flush=True)
    return g


async def run(graph, label, timeout_s):
    events = []
    t_submit = None
    async with aiohttp.ClientSession() as s:
        async with s.ws_connect(f"{BASE}/ws?clientId={CLIENT_ID}") as ws:
            body = {"prompt": graph, "client_id": CLIENT_ID}
            async with s.post(f"{BASE}/prompt", json=body) as r:
                ack = await r.json()
            if "prompt_id" not in ack:
                raise SystemExit(f"[abort] 提交被拒: {json.dumps(ack, ensure_ascii=False)[:500]}")
            pid = ack["prompt_id"]
            t_submit = time.time()
            print(f"[submit] prompt_id={pid}", flush=True)

            deadline = t_submit + timeout_s
            while time.time() < deadline:
                try:
                    msg = await asyncio.wait_for(ws.receive(), timeout=10)
                except asyncio.TimeoutError:
                    continue
                if msg.type != aiohttp.WSMsgType.TEXT:
                    continue
                d = json.loads(msg.data)
                t = d.get("type")
                data = d.get("data") or {}
                if t in ("executing", "progress", "execution_start",
                         "execution_success", "execution_cached", "executed"):
                    events.append({"t": time.time(), "type": t, "data": data})
                if t == "execution_success" and data.get("prompt_id") == pid:
                    break
                if t == "executing" and data.get("node") is None \
                        and data.get("prompt_id") == pid:
                    break
    return pid, t_submit, events


def analyse(events, t_submit, t_end):
    # executing 事件里的节点启动时刻（只记本 prompt 的）
    starts = []
    for e in events:
        if e["type"] != "executing":
            continue
        node = (e["data"] or {}).get("node")
        if node is None:
            continue
        starts.append((e["t"], str(node)))
    # 去重保序（同一节点只取首次）
    seen, seq = set(), []
    for t, n in starts:
        if n in seen:
            continue
        seen.add(n)
        seq.append((t, n))

    per_node = {}
    for i, (t, n) in enumerate(seq):
        end = seq[i + 1][0] if i + 1 < len(seq) else t_end
        per_node[n] = round(end - t, 2)

    stage = {}
    for name, ids in STAGES.items():
        got = {n: d for n, d in per_node.items() if n in ids}
        stage[name] = {"nodes": got, "total_s": round(sum(got.values()), 2)}

    covered = set()
    for ids in STAGES.values():
        covered |= ids
    other = {n: d for n, d in per_node.items() if n not in covered}
    cached = []
    for e in events:
        if e["type"] == "execution_cached":
            cached.extend(str(x) for x in (e["data"].get("nodes") or []))
    return {
        "stage": stage,
        "other_nodes": other,
        "per_node": per_node,
        "cached_nodes": sorted(set(cached), key=lambda x: (len(x), x)),
        "executed_order": [n for _, n in seq],
        "total_s": round(t_end - t_submit, 1),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--duration", type=float, default=5)
    ap.add_argument("--seed", type=int, default=4242)
    ap.add_argument("--turbo", dest="turbo", action="store_true", default=True)
    ap.add_argument("--base", dest="turbo", action="store_false")
    ap.add_argument("--label")
    ap.add_argument("--fresh", action="store_true",
                    help="prompt 加唯一尾注，强制 TE 节点真跑（否则命中缓存，TE 测为 0）")
    ap.add_argument("--timeout", type=int, default=2400)
    args = ap.parse_args()
    label = args.label or f"probe_{'turbo' if args.turbo else 'base'}{args.duration:g}"
    prompt = PROMPT
    if args.fresh:
        nonce = f"第{int(time.time()) % 100000:05d}号镜头"
        prompt = PROMPT.rstrip() + f"，{nonce}\n"
        print(f"[fresh] prompt 尾注={nonce}（强制 TE 重新编码）", flush=True)

    q = get("/queue")
    busy = len(q.get("queue_running") or []) + len(q.get("queue_pending") or [])
    if busy:
        raise SystemExit(f"[abort] 队列不空（{busy} 项），等跑完再测")

    graph = build_graph(args.turbo, args.duration, args.seed, prompt)
    pid, t_submit, events = asyncio.run(run(graph, label, args.timeout))
    t_end = max(e["t"] for e in events) if events else time.time()
    res = analyse(events, t_submit, t_end)
    res.update({"label": label, "prompt_id": pid, "duration": args.duration,
                "turbo": args.turbo, "seed": args.seed})

    path = os.path.join(OUT_DIR, f"{label}.json")
    json.dump(res, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

    print(f"\n=== {label} 总 {res['total_s']}s ===", flush=True)
    for name, v in res["stage"].items():
        print(f"  {name:<22} {v['total_s']:>8.2f}s   {json.dumps(v['nodes'], ensure_ascii=False)}", flush=True)
    if res["other_nodes"]:
        print(f"  其他节点               {json.dumps(res['other_nodes'], ensure_ascii=False)}", flush=True)
    print(f"[json] {path}", flush=True)


if __name__ == "__main__":
    main()
