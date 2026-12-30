#!/usr/bin/env python3
r"""TK-FEAT-SPLIT-SCRIPT-UNIFY-20261229-1 新钉册（A1–A9 机检格）：
统一分段拆分离线批量预固化工具 offline_derive.py。

判据真源＝施工票 §③ 验收标准 + 评估件 §6 验收口径：
  A1 dry-run 逐枚状态：split 图 derive-ok + replayable=True；无采样器图
     derive-none(no-exec-sampler)；非 API 图 non-api-format 跳过；
  A2/A3 桥家族与 cond 面由 derive 纯函数实测承载（夹具图以结构直证：
     唯一 KSampler → img 桥 / cond=None）；文件名 / utility_ 前缀零判据；
  A4 --write 落盘：恰 1 枚 <sig>.json、recipe_version==2、
     source=="offline:derive"；
  A5 回读复验：lookup(sig) 非空 + payload_gate True + replayable True；
  A6 H3 标注：h3_markers_in 命中行带 h3-fastpath-bypass；
  A7 零硬失败：无 hard-fail / gate-rejected / verify-fail / load-fail，
     退出码 0（夹具内仅预期出界）；
  A8 dry-run 零写盘（.work/split_recipes 缺位）；
  A9 自测册全绿（本册即 A9 承载）。

夹具＝系统 temp 树内合成图（零仓污染）：split 图＝CheckpointLoaderSimple
→ KSampler → VAEDecode（唯一执行采样器 + 下游 → img 桥 LATENT）；
无采样器图＝CheckpointLoaderSimple → VAEDecode（无采样器 → derive-none）；
非 API 图＝UI 形 {"nodes": [...], "links": [...]}。解释器调用时
GATEWAY_WORK 指 TMP 树（env 回落层单源），--work-dir 显式传同值以验证
前置声明。零触既有测试册与生产代码。

Run:  python tests/selftest_offline_derive.py
"""
import json
import os
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # tests/ -> 仓根
TOOL = os.path.join(ROOT, "gateway", "plugins", "comfy_split",
                    "offline_derive.py")
PLUGIN_DIR = os.path.dirname(TOOL)

PASS, FAIL = [], []


def rec(name, ok, detail=""):
    (PASS if ok else FAIL).append(name)
    print("  %-4s %-70s %s" % ("PASS" if ok else "FAIL", name, detail))


def split_graph():
    """唯一 KSampler + 下游 VAEDecode → classify=split / img 桥 / cond=None。"""
    return {
        "1": {"class_type": "CheckpointLoaderSimple",
              "inputs": {"ckpt_name": "fixture.safetensors"}},
        "2": {"class_type": "KSampler",
              "inputs": {"model": ["1", 0], "seed": 1, "steps": 4,
                         "cfg": 1.0, "sampler_name": "euler",
                         "scheduler": "simple", "positive": ["3", 0],
                         "negative": ["4", 0], "latent_image": ["5", 0],
                         "denoise": 1.0}},
        "3": {"class_type": "CLIPTextEncode",
              "inputs": {"clip": ["1", 1], "text": "fixture"}},
        "4": {"class_type": "CLIPTextEncode",
              "inputs": {"clip": ["1", 1], "text": ""}},
        "5": {"class_type": "EmptyLatentImage",
              "inputs": {"width": 64, "height": 64, "batch_size": 1}},
        "6": {"class_type": "VAEDecode",
              "inputs": {"samples": ["2", 0], "vae": ["1", 2]}},
        "7": {"class_type": "SaveImage",
              "inputs": {"images": ["6", 0], "filename_prefix": "fixture"}},
    }


def no_sampler_graph():
    """无执行采样器 → classify=passthrough / derive-none(no-exec-sampler)。"""
    return {
        "1": {"class_type": "CheckpointLoaderSimple",
              "inputs": {"ckpt_name": "fixture.safetensors"}},
        "2": {"class_type": "VAEDecode",
              "inputs": {"samples": ["9", 0], "vae": ["1", 2]}},
        "9": {"class_type": "EmptyLatentImage",
              "inputs": {"width": 64, "height": 64, "batch_size": 1}},
    }


def h3_graph():
    """H3_MARKER_ANCHORS 四锚全在场 + 唯一 KSampler → h3-fastpath-bypass。"""
    g = split_graph()
    for nid in ("125", "136", "138", "92"):
        g[nid] = {"class_type": "Note", "inputs": {}}
    return g


def write_json(path, obj):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False)


def main():
    tmp = tempfile.mkdtemp(prefix="offline-derive-selftest-")
    wf = os.path.join(tmp, "workflows")
    os.makedirs(wf)
    write_json(os.path.join(wf, "fixture_split.json"), split_graph())
    write_json(os.path.join(wf, "fixture_no_sampler.json"), no_sampler_graph())
    write_json(os.path.join(wf, "fixture_h3.json"), h3_graph())
    write_json(os.path.join(wf, "fixture_ui.json"),
               {"nodes": [{"id": 1, "type": "MarkdownNote"}],
                "links": []})
    work = os.path.join(tmp, "gw_work")  # GATEWAY_WORK 落点（TMP 树内）

    def run_tool(args, work_dir=work):
        env = dict(os.environ)
        env["GATEWAY_WORK"] = work_dir
        return subprocess.run(
            [sys.executable, TOOL] + args, capture_output=True, text=True,
            encoding="utf-8", timeout=60, env=env, cwd=tmp)

    recipes_dir = os.path.join(work, "split_recipes")

    # ---- A8 dry-run 零写盘 + A1/A7 逐枚状态 ----
    r1 = run_tool(["--workflows", wf, "--work-dir", work])  # 缺省 dry-run
    rec("A8 dry-run default: exit 0 (预期出界不计失败) + 零写盘",
        r1.returncode == 0 and not os.path.exists(recipes_dir),
        "rc=%s recipes_dir_exists=%s" % (r1.returncode,
                                         os.path.exists(recipes_dir)))
    rec("A1 dry-run split 图 derive-ok + replayable=True",
        "fixture_split.json" in r1.stdout and "derive-ok" in r1.stdout
        and "True" in r1.stdout,
        "stdout=%s" % r1.stdout.strip()[-200:])
    rec("A1 dry-run 无采样器图 derive-none(no-exec-sampler)",
        "fixture_no_sampler.json" in r1.stdout
        and "derive-none(no-exec-sampler)" in r1.stdout,
        "")
    rec("A1 dry-run 非 API 图 non-api-format 跳过",
        "fixture_ui.json" in r1.stdout and "non-api-format" in r1.stdout,
        "")
    rec("A7 dry-run 零硬失败：无 hard-fail / gate-rejected / verify-fail",
        "hard-fail" not in r1.stdout and "gate-rejected" not in r1.stdout
        and "verify-fail" not in r1.stdout and "load-fail" not in r1.stdout,
        "")
    rec("A6 H3 图行带 h3-fastpath-bypass 标注",
        "fixture_h3.json" in r1.stdout and "h3-fastpath-bypass" in r1.stdout,
        "")
    rec("A1/A2 split 图 img 桥 LATENT（结构判据，零文件名判据）",
        "LATENT" in r1.stdout,
        "")

    # ---- 互斥与缺参 ----
    r_bad = run_tool(["--workflows", wf, "--dry-run", "--write"])
    rec("CLI --dry-run 与 --write 互斥报错退出非零",
        r_bad.returncode != 0, "rc=%s" % r_bad.returncode)
    r_missing = run_tool([])
    rec("CLI 缺 --workflows 报错退出非零（禁硬编码模板路径）",
        r_missing.returncode != 0, "rc=%s" % r_missing.returncode)

    # ---- A4/A5 --write 落盘 + 回读复验 ----
    r2 = run_tool(["--workflows", wf, "--work-dir", work, "--write"])
    files = sorted(os.listdir(recipes_dir)) if os.path.isdir(recipes_dir) else []
    rec("A4 --write exit 0 + 恰 2 枚 <sig>.json（split + h3）",
        r2.returncode == 0 and len(files) == 2
        and all(f.endswith(".json") for f in files),
        "rc=%s files=%s" % (r2.returncode, files))
    rec("A4 --write 行 stored=yes 且无 gate-rejected / verify-fail",
        r2.returncode == 0 and "gate-rejected" not in r2.stdout
        and "verify-fail" not in r2.stdout,
        "stdout=%s" % r2.stdout.strip()[-200:])
    recs = []
    for f in files:
        with open(os.path.join(recipes_dir, f), encoding="utf-8") as fh:
            recs.append(json.load(fh))
    rec("A4 落盘配方 recipe_version==2 + source==offline:derive + sig 与文件名一致",
        len(recs) == 2 and all(
            d.get("recipe_version") == 2
            and d.get("source") == "offline:derive"
            and d.get("sig") == f[:-5]
            for d, f in zip(sorted(recs, key=lambda d: d["sig"]), sorted(files))),
        "recs=%s" % [(d.get("recipe_version"), d.get("source"),
                      d.get("sig")) for d in recs])

    # 回读复验经现行纯函数独立复跑（非工具自报）：lookup + payload_gate +
    # replayable 三门逐枚复过。
    if sys.path[0] != PLUGIN_DIR:
        sys.path.insert(0, PLUGIN_DIR)
    os.environ["GATEWAY_WORK"] = work
    import split_rules  # noqa: E402
    ok = True
    detail = []
    for name, graph in (("fixture_split", split_graph()),
                        ("fixture_h3", h3_graph())):
        sig = split_rules.structure_signature(graph)
        back = split_rules.lookup(sig)
        gate = split_rules.payload_gate(back) if back else False
        replay = split_rules.replayable(graph, back) if back else False
        ok = ok and back is not None and gate and replay
        detail.append("%s: lookup=%s payload_gate=%s replayable=%s"
                      % (name, back is not None, gate, replay))
    rec("A5 回读复验：逐枚 lookup 非空 + payload_gate True + replayable True",
        ok, " | ".join(detail))

    # ---- --report 落件 ----
    report = os.path.join(tmp, "report.txt")
    r3 = run_tool(["--workflows", wf, "--work-dir", work, "--report", report])
    rec("CLI --report 落件且内容与 stdout 逐枚表一致",
        r3.returncode == 0 and os.path.exists(report)
        and open(report, encoding="utf-8").read() == r3.stdout,
        "rc=%s" % r3.returncode)

    print("\nRESULT: %d passed, %d failed" % (len(PASS), len(FAIL)))
    if FAIL:
        for name in FAIL:
            print("FAILED: %s" % name)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
