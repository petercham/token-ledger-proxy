#!/usr/bin/env python3
r"""condcache_purge_tool.py — cond 缓存存量毒条目点名清理工具
（TK-MAINT-CONDCACHE-EMPTYTEXT-20261222-1 §②-4＝工具化一次清·主理人裁）。

行为规格（票面白纸）：
- 读 CONDCACHE_ROOT（comfy_gateway.py:2921＝env.work_dir()/cache/cond_cache/
  同款解析制＝env 回落层单源零第二源）index.json；
- 筛 fp ∈ 显式点名清单 POISON_FP_LIST（在册＝e0d8c7215f43e47ae819ed88＝
  裁决件 §〇-8 离线重算实证毒条目；判据面值＝fp 值 ∈ 点名清单＝**禁模式
  猜删**（沿缺位不猜律·§⑤ 只点名不猜删））；
- 点名删除对应条目件（keys 值具名点删＝index 形制 {fp: {keys, bytes, ts, sig}}
  ＝落盘件路径居 keys 值＝与 _condcache_sweep_locked 删除臂同款形制）＋
  index.json 摘行（tmp＋os.replace 原子写＝_condcache_index_save 先例）＋
  一行归因 print；
- **默认 dry-run**＝只列出待删清单零删除；实删须显式旗标 --apply；
- 锁纪律＝实删经 _CONDCACHE_LOCK 同锁语义（threading.Lock 独占临界区＝
  工具独立进程＝锁仅约束本工具进程内并发；**运维约束＝运行窗须在缓存
  开关关态或网关停态**＝票面白纸＝工具启动时提示）；
- index 形制零改＝{"__v__": 1, "entries": {...}}（CONDCACHE_VERSION=1 沿册）。

落位＝gateway/plugins/comfy_split/ 插件目录内独立工具件非网关运行时腿
（沿 gateway/keybook_tool.py 工具先例）；comfy_gateway.py 本体零触。
退出码闭集＝0 成（含零命中）／2 具名败（含用法错·index 不可读）。
钉册＝tests/selftest_condcache_purge_tool.py。
"""
import argparse
import json
import os
import sys
import threading

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import env  # noqa: E402  兄弟叶名＝env 回落层（P2 import 闭集内）

# CONDCACHE_ROOT 同款解析（comfy_gateway.py:2921＝env.work_dir()/cache/
# cond_cache/＝运行时缓存面专属目录＝零第二源）
CONDCACHE_ROOT = os.path.join(env.work_dir(), "cache", "cond_cache")
CONDCACHE_INDEX_FILE = os.path.join(CONDCACHE_ROOT, "index.json")
CONDCACHE_VERSION = 1        # 索引版本键 {"__v__":1}＝不合＝零命中如实呈
# 显式点名清单（在册毒条目面值＝裁决件 §〇-8 实证；禁模式猜删＝只点名）
POISON_FP_LIST = ["e0d8c7215f43e47ae819ed88"]
# _CONDCACHE_LOCK 同锁语义（工具独立进程＝threading.Lock 独占临界区＝
# 与网关 _CONDCACHE_LOCK 同款形制；跨进程互斥靠运维约束＝开关关态窗）
_PURGE_LOCK = threading.Lock()

LOCK_ADVISORY = ("运维约束：实删窗须在 cond_cache 开关关态或网关停态运行"
                 "（避免与网关进程索引写竞态＝票面 §②-4 白纸）")


def load_index():
    """索引读腿＝(dict entries) 或异常族：
    None＝文件缺／False＝不可读或 JSON 破／版本键不合＝空索引如实呈。"""
    try:
        with open(CONDCACHE_INDEX_FILE, encoding="utf-8") as f:
            doc = json.load(f)
    except FileNotFoundError:
        return None
    except (OSError, ValueError):
        return False
    if not isinstance(doc, dict) or doc.get("__v__") != CONDCACHE_VERSION:
        return {}
    entries = doc.get("entries")
    return entries if isinstance(entries, dict) else {}


def atomic_write_index(entries):
    """索引写腿＝tmp＋os.replace 原子形制（_condcache_index_save 先例逐字）。"""
    doc = {"__v__": CONDCACHE_VERSION, "entries": entries}
    tmp = CONDCACHE_INDEX_FILE + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(doc, f, ensure_ascii=False)
    os.replace(tmp, CONDCACHE_INDEX_FILE)


def select_poison(entries):
    """筛 fp ∈ 显式点名清单（零模式猜删＝面值全等比对）。"""
    named = set(POISON_FP_LIST)
    return sorted(fp for fp in entries if fp in named)


def purge(apply=False):
    """主腿＝dry-run 默认／--apply 实删。返回 (rc, report)：
    rc∈{0,2}；report＝dict{state, targets, removed, kept, reason}。"""
    report = {"state": "ok", "targets": [], "removed": [],
              "kept": [], "reason": ""}
    print("[condcache-purge] %s" % LOCK_ADVISORY, flush=True)
    print("[condcache-purge] 点名清单 fp=%s" % (POISON_FP_LIST,), flush=True)
    entries = load_index()
    if entries is False or entries is None:
        report["state"] = "fail"
        report["reason"] = ("index-unreadable" if entries is False
                            else "index-absent")
        print("[condcache-purge] index 不可读/缺位（%s）＝零删面"
              % report["reason"], flush=True)
        return 2, report
    targets = select_poison(entries)
    report["targets"] = targets
    if not targets:
        print("[condcache-purge] 零毒条目现势＝目标清单为空（清理目标零态即达成）",
              flush=True)
        return 0, report
    if not apply:
        for fp in targets:
            print("[condcache-purge] DRY-RUN 待删 fp=%s" % fp, flush=True)
        print("[condcache-purge] dry-run 零删＝实删须显式旗标 --apply",
              flush=True)
        return 0, report
    with _PURGE_LOCK:
        for fp in targets:
            ent = entries.get(fp) or {}
            keys = ent.get("keys") or {}
            for p in sorted(keys.values()):
                if os.path.isfile(p):
                    try:
                        os.remove(p)
                        report["removed"].append(p)
                    except OSError as e:
                        report["kept"].append(p)
                        report["reason"] = "os-error:%s" % e
                else:
                    report["kept"].append(p)     # 缺位如实登＝不猜
            entries.pop(fp, None)                # index 摘行
            print("[condcache-purge] purged fp=%s（条目件具名点删＋index 摘行）"
                  % fp, flush=True)
        atomic_write_index(entries)
    print("[condcache-purge] 实删完成：fp=%s" % (targets,), flush=True)
    return 0, report


def main(argv=None):
    ap = argparse.ArgumentParser(
        description="cond 缓存存量毒条目点名清理（默认 dry-run；实删须 --apply）")
    ap.add_argument("--apply", action="store_true",
                    help="实删点名条目（缺省＝dry-run 只列清单零删）")
    args = ap.parse_args(argv)
    rc, _report = purge(apply=args.apply)
    return rc


if __name__ == "__main__":
    sys.exit(main())