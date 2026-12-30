#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""offline_derive.py — 统一分段拆分离线批量预固化工具
（TK-FEAT-SPLIT-SCRIPT-UNIFY-20261229-1）。

形态：仓内运行面侧离线工具（``__main__`` 壳，网关本体零 import）。只 import
现行 ``split_rules`` 纯函数（``classify`` / ``find_samplers`` / ``derive`` /
``structure_signature`` / ``store`` / ``lookup`` / ``payload_gate`` /
``replayable`` / ``h3_markers_in``）+ 标准库，零新规则代码、零新类名表、
零新桥家族——切点推导、桥选型、校验门一律复用运行面现行口径，禁重新
发明规则（重演 ``derive_probe.py`` 漂移）。不调 ``resolve_recipe``（它会
自己 store 且命中路含失效腿覆写语义，不适合批量离线语义）。

行为：
- 默认 dry-run：只推导 + 校验，不落盘；``--write`` 显式放行才经 ``store``
  落 ``.work/split_recipes/<sig>.json``（``store`` 内含 ``replayable`` 门
  + tmp + ``os.replace`` 原子写 + ``recipe_version=2`` / ``sig`` /
  ``source="offline:derive"`` 形制，与运行面 ``lookup`` / ``resolve_recipe``
  消费形制恒等）。
- ``--write`` 时落盘后回读复验：``lookup(sig)`` 非空 + ``payload_gate`` +
  ``replayable`` 三门复过，任一不过报告 ``verify-fail`` 且退出码非零。
- 逐枚处理序：读 JSON 失败 → ``load-fail``；非 API 形（非 dict 或值非
  ``{..., "class_type"}``）→ ``non-api-format`` 跳过；否则 ``classify`` +
  ``derive``；``derive`` 返 ``(None, reason)`` → ``derive-none(<reason>)``；
  ``ShapeHardFail`` 单独捕获 → ``hard-fail(<code>)``（禁折叠为
  passthrough）；``derive`` ok 后 ``replayable`` 门 → ``--write`` 时
  ``store``；``store`` 返 False → ``gate-rejected``，不落盘（禁半拆图）。
- H3 标记：``h3_markers_in(g)`` 命中行报告带 ``h3-fastpath-bypass``
  （现行主路径走 ``split_gateway.py`` ``_run_h3_three_leg`` 快速通道，
  预固化配方不被消费——报告如实标注，禁宣称「命中」）。
- Utility 定论：维持结构判定，禁显式命名 / 家族枚举——``utility_`` 前缀
  只作展示，不作判据；唯一 ``KSampler`` 的 ``utility_seedvr2_upscale``
  应判 split（结构事实与前缀相反）。
- 退出码：存在 ``hard-fail`` / ``gate-rejected`` / ``verify-fail`` /
  ``load-fail`` → 非零；``derive-none`` / ``non-api-format`` 属预期出界，
  不影响退出码。
- 前置条件：``--work-dir`` 与 8080 进程 ``GATEWAY_WORK`` 必须同值（否则
  配方落错 ``.work``、永不命中）。脚本不重启 8080（``resolve_recipe``
  每次现读 ``lookup`` 文件、无内存缓存，``store`` tmp + ``os.replace``
  原子写，运行中预固化安全）；报告头显式声明实际落点 ``work_dir()``
  供与 8080 进程 ``GATEWAY_WORK`` 对拍。

CLI：
  --workflows <dir>  必填（缺参报错，禁硬编码模板路径）
  --work-dir <dir>   映射 GATEWAY_WORK（缺省走 env.work_dir()）
  --dry-run          默认行为：只推导 + 校验，不落盘
  --write            显式放行落盘，须与 --dry-run 互斥
  --report <path>    可选报告文件（stdout 恒输出逐枚表）

Run:  python gateway/plugins/comfy_split/offline_derive.py --workflows <dir> [--write]
"""
import argparse
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import env  # noqa: E402  兄弟叶名＝env 回落层（P2 import 闭集内）
import split_rules  # noqa: E402  现行运行面纯函数单源（零新规则）

# 退出码非零的状态闭集（derive-none / non-api-format 属预期出界，不计入）。
FAIL_STATES = ("hard-fail", "gate-rejected", "verify-fail", "load-fail")

# API 形判据：dict 且每个值均为 dict 并带 class_type（UI 形 nodes/links
# 或残缺件不合即 non-api-format，零业务语义、零类名表）。
def is_api_graph(obj):
    if not isinstance(obj, dict) or not obj:
        return False
    return all(isinstance(v, dict) and "class_type" in v
               for v in obj.values())


def _diag_field(recipe, key, default="—"):
    """从配方 ``_diag`` / 配方体取展示面值（缺位记 —）。"""
    diag = recipe.get("_diag") or {}
    if key in diag:
        return diag[key]
    if key in recipe:
        return recipe[key]
    return default


def process_one(path, write):
    """处理一枚模板，返回状态行 dict（零落盘除非 write 且全门通过）。"""
    row = {"file": os.path.basename(path), "format": "?", "classify": "—",
           "samplers": "—", "derive": "—", "bridge": "—",
           "cut_payload": "—", "cond": "—", "shape": "—",
           "replayable": "—", "sig": "—", "stored": "—",
           "h3": "", "state": "?"}
    try:
        with open(path, encoding="utf-8") as f:
            graph = json.load(f)
    except (OSError, ValueError) as exc:
        row["state"] = "load-fail"
        row["detail"] = "%s: %s" % (type(exc).__name__, exc)
        return row
    if not is_api_graph(graph):
        row["format"] = "non-api"
        row["state"] = "non-api-format"
        return row
    row["format"] = "api"
    samplers = split_rules.find_samplers(graph)
    row["samplers"] = ",".join(
        "%s:%s" % (sid, graph[sid].get("class_type", "?"))
        for sid in samplers) or "none"
    row["classify"] = split_rules.classify(graph)
    row["h3"] = "h3-fastpath-bypass" if split_rules.h3_markers_in(graph) else ""
    try:
        recipe, why = split_rules.derive(graph)
    except split_rules.ShapeHardFail as exc:
        row["state"] = "hard-fail(%s)" % getattr(exc, "code", "?")
        return row
    if recipe is None:
        row["derive"] = "derive-none(%s)" % why
        row["state"] = "derive-none(%s)" % why
        return row
    row["derive"] = "ok"
    row["bridge"] = _diag_field(recipe, "bridge")
    row["cut_payload"] = _diag_field(recipe, "cut_payload")
    row["cond"] = "yes" if recipe.get("cond") else "None"
    shape = recipe.get("shape")
    row["shape"] = ("%s·%s" % (shape.get("medium"), shape.get("disposition"))
                    if isinstance(shape, dict) else "—")
    row["sig"] = split_rules.structure_signature(graph)
    ok = split_rules.replayable(graph, recipe)
    row["replayable"] = "True" if ok else "False"
    if not ok:
        row["state"] = "gate-rejected"
        return row
    if not write:
        row["stored"] = "dry-run"
        row["state"] = "derive-ok"
        return row
    # --write：store() 内 replayable 门 + 原子写 + source 形制；须先把
    # source 写入配方体（store 的 source 缺省腿为 runtime:derive）。
    recipe = dict(recipe)
    recipe["source"] = "offline:derive"
    if not split_rules.store(row["sig"], recipe, graph):
        row["stored"] = "no"
        row["state"] = "gate-rejected"
        return row
    # 落盘后回读复验（与 resolve_recipe 命中路同序）：lookup 非空 +
    # payload_gate + replayable 三门复过。
    back = split_rules.lookup(row["sig"])
    if (back is None or not split_rules.payload_gate(back)
            or not split_rules.replayable(graph, back)):
        row["stored"] = "verify-fail"
        row["state"] = "verify-fail"
        return row
    row["stored"] = "yes"
    row["state"] = "derive-ok"
    return row


def run(workflows_dir, write, report_path=None):
    """批量处理目录内 *.json（按文件名排序，逐枚独立，失败不阻断其余）。
    返回退出码：FAIL_STATES 闭集内任一出现 → 1，否则 0。"""
    names = sorted(n for n in os.listdir(workflows_dir)
                   if n.lower().endswith(".json"))
    lines = []
    header = "offline_derive %s workflows=%s work_dir=%s (%s)" % (
        "write" if write else "dry-run", workflows_dir, env.work_dir(),
        "前置条件：--work-dir / GATEWAY_WORK 必须与 8080 进程同值，"
        "否则配方落错 .work 永不命中")
    lines.append(header)
    lines.append("%-44s %-8s %-12s %-42s %-22s %-6s %-24s %-6s %-16s %-12s %-18s %-8s %-10s %s"
                 % ("file", "format", "classify", "samplers", "derive",
                    "bridge", "cut_payload", "cond", "shape", "replayable",
                    "sig", "stored", "state", "note"))
    counts = {}
    for name in names:
        row = process_one(os.path.join(workflows_dir, name), write)
        counts[row["state"]] = counts.get(row["state"], 0) + 1
        note = row["h3"]
        if "detail" in row:
            note = (note + " " if note else "") + row["detail"]
        lines.append("%-44s %-8s %-12s %-42s %-22s %-6s %-24s %-6s %-16s %-12s %-18s %-8s %-10s %s"
                     % (row["file"], row["format"], row["classify"],
                        row["samplers"], row["derive"], row["bridge"],
                        row["cut_payload"], row["cond"], row["shape"],
                        row["replayable"], row["sig"], row["stored"],
                        row["state"], note))
    lines.append("summary: " + " ".join(
        "%s=%d" % (k, counts[k]) for k in sorted(counts)))
    text = "\n".join(lines) + "\n"
    sys.stdout.write(text)
    if report_path:
        with open(report_path, "w", encoding="utf-8") as f:
            f.write(text)
    failed = any(k in FAIL_STATES or k.startswith("hard-fail(")
                 or k.startswith("gate-rejected") for k in counts)
    return 1 if failed else 0


def main(argv=None):
    ap = argparse.ArgumentParser(
        description="统一分段拆分离线批量预固化（import 现行 split_rules，零新规则）")
    ap.add_argument("--workflows", required=True,
                    help="工作流模板目录（必填，缺参报错，禁硬编码）")
    ap.add_argument("--work-dir", default=None,
                    help="映射 GATEWAY_WORK（缺省走 env.work_dir()）")
    ap.add_argument("--dry-run", action="store_true",
                    help="默认行为：只推导 + 校验，不落盘")
    ap.add_argument("--write", action="store_true",
                    help="显式放行落盘（须与 --dry-run 互斥）")
    ap.add_argument("--report", default=None, help="可选报告文件路径")
    args = ap.parse_args(argv)
    if args.dry_run and args.write:
        ap.error("--dry-run 与 --write 互斥")
    if not os.path.isdir(args.workflows):
        ap.error("--workflows 不是目录：%s" % args.workflows)
    if args.work_dir:
        os.environ["GATEWAY_WORK"] = args.work_dir
    return run(args.workflows, write=args.write, report_path=args.report)


if __name__ == "__main__":
    sys.exit(main())
