#!/usr/bin/env python3
r"""condcache_purge_tool.py — cond 缓存存量毒条目点名清理工具
（TK-MAINT-CONDCACHE-EMPTYTEXT-20261222-1 §②-4＝工具化一次清·主理人裁）。

行为规格（票面白纸）：
- 读 CONDCACHE_ROOT（split_gateway.py：env.work_dir()/cache/cond_cache/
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
- index 形制零改＝{"__v__": 1, "entries": {...}}（CONDCACHE_VERSION=1 沿册）；
- **--fp 按指纹点删模式（并列模式）**：显式 --fp <fingerprint> 时待删面
  ＝index 中该指纹条目（恰 1 条）＋其 keys 保温件文件，**与毒清单模式
  不合并删面**（给 --fp 时只删该指纹，禁连带删毒清单条目；未给 --fp 时
  行为与毒清单模式逐字一致）；--fp 形制须为 24 位小写 hex（与
  split_rules.cond_fingerprint 的 sha256 hexdigest()[:24] 形制一致），非法
  形制报错退出 2、零删；--fp 指纹不在 index → dry-run 与 --apply 均零删
  退出 2（零命中具名败，禁误删）；保温件缺位但 index 行在 → --apply 仍
  摘行并打印具名告警（不崩）；实删后经 load_index 复核读数打印（条目
  消失、entries 数减 1）。

落位＝gateway/plugins/comfy_split/ 插件目录内独立工具件非网关运行时腿
（沿 gateway/keybook_tool.py 工具先例）；split_gateway.py 本体零触。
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

# CONDCACHE_ROOT 同款解析（split_gateway.py：env.work_dir()/cache/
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


def is_valid_fp(fp):
    """--fp 形制校验＝24 位小写 hex（cond_fingerprint 形制 sha256[:24]）。"""
    return (isinstance(fp, str) and len(fp) == 24
            and all(c in "0123456789abcdef" for c in fp))


def _purge_apply(entries, targets, report):
    """实删腿＝锁内具名点删保温件＋摘 index 行＋atomic_write_index 写回。
    保温件缺位但行在 → 仍摘行、打印具名告警、不崩；删后复核读数打印
    （条目消失、其余 entries 数减 1）。返回 rc∈{0,2}（os-error 时 2）。"""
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
                    print("[condcache-purge] 具名告警：保温件缺位 fp=%s "
                          "path=%s＝仍摘 index 行" % (fp, p), flush=True)
            entries.pop(fp, None)                # index 摘行
            print("[condcache-purge] purged fp=%s（条目件具名点删＋index 摘行）"
                  % fp, flush=True)
        atomic_write_index(entries)
    before = len(targets)
    after_entries = load_index()
    after_n = len(after_entries) if isinstance(after_entries, dict) else None
    print("[condcache-purge] 实删复核：删除 %d 条、复核 entries=%s（减 %s）"
          % (before, after_n, (before if after_n is not None
                               else "复核不可读")), flush=True)
    for fp in targets:
        if isinstance(after_entries, dict) and fp in after_entries:
            print("[condcache-purge] 具名告警：复核仍见 fp=%s 未消失"
                  % fp, flush=True)
    print("[condcache-purge] 实删完成：fp=%s" % (targets,), flush=True)
    return 2 if report["reason"] else 0


def purge(apply=False, fp=None):
    """主腿＝dry-run 默认／--apply 实删。返回 (rc, report)：
    rc∈{0,2}；report＝dict{state, targets, removed, kept, reason}。
    fp=None → 毒清单模式（行为与改前逐字一致）；fp 给定 → 按指纹点删
    并列模式（待删面只含该指纹，禁连带毒清单条目；非法形制/不在册
    → 零删退出 2）。"""
    report = {"state": "ok", "targets": [], "removed": [],
              "kept": [], "reason": ""}
    print("[condcache-purge] %s" % LOCK_ADVISORY, flush=True)
    if fp is not None:
        if not is_valid_fp(fp):
            report["state"] = "fail"
            report["reason"] = "invalid-fp-format"
            print("[condcache-purge] --fp 形制非法（须 24 位小写 hex）fp=%r"
                  "＝零删面" % (fp,), flush=True)
            return 2, report
        print("[condcache-purge] --fp 按指纹点删模式 fp=%s（不连带毒清单）"
              % fp, flush=True)
    else:
        print("[condcache-purge] 点名清单 fp=%s" % (POISON_FP_LIST,), flush=True)
    entries = load_index()
    if entries is False or entries is None:
        report["state"] = "fail"
        report["reason"] = ("index-unreadable" if entries is False
                            else "index-absent")
        print("[condcache-purge] index 不可读/缺位（%s）＝零删面"
              % report["reason"], flush=True)
        return 2, report
    if fp is not None:
        if fp not in entries:
            report["state"] = "fail"
            report["reason"] = "fp-not-in-index"
            print("[condcache-purge] --fp 指纹不在 index＝零命中，零删面"
                  " fp=%s" % fp, flush=True)
            return 2, report
        targets = [fp]
        report["targets"] = targets
        ent = entries.get(fp) or {}
        keys = ent.get("keys") or {}
        if not apply:
            print("[condcache-purge] DRY-RUN 待删 fp=%s keys=%s ts=%s"
                  % (fp, sorted(keys.items()), ent.get("ts")), flush=True)
            print("[condcache-purge] dry-run 零删＝实删须显式旗标 --apply",
                  flush=True)
            return 0, report
        return _purge_apply(entries, targets, report), report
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
    return _purge_apply(entries, targets, report), report


def main(argv=None):
    ap = argparse.ArgumentParser(
        description="cond 缓存存量毒条目点名清理（默认 dry-run；实删须 --apply）")
    ap.add_argument("--apply", action="store_true",
                    help="实删点名条目（缺省＝dry-run 只列清单零删）")
    ap.add_argument("--fp", default=None, metavar="FINGERPRINT",
                    help="按指纹点删：待删面＝该指纹条目＋其保温件文件"
                         "（24 位小写 hex；与毒清单模式并列，不连带）")
    args = ap.parse_args(argv)
    rc, _report = purge(apply=args.apply, fp=args.fp)
    return rc


if __name__ == "__main__":
    sys.exit(main())