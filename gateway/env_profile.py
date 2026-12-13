#!/usr/bin/env python3
r"""环境事实档案装配（TK-UNIGW-ENVFACT-20261213-1 S-2·只出事实·两册分立）.

架构书 §一 内核五件⑤＋DEC-HOST-20261213-ENVPROF-SPLIT 收束口径在册＝
「网关管事实不管优化·插件供策略不碰事实·中间只隔一张档案形制契约」。

两册分立禁并册钉（ENVPROF-ZONE 注记＋票 §② S-2.3）＝
  * 全量册 `full_profile()`＝注册期档案语义（CPU 型号／GPU 卡列表／RAM 总量／
    盘清单）；
  * 可用量册 `avail_profile()`＝运行时门语义（F-8 三分割既裁＝RAM 可用／
    GPU 显存派生可用／盘 IO 速率瞬时值）；
  * 两个独立产出函数＋两独立顶层键根（名册 data-defs/env-profile-keys.md 分立
    两节）＝码面零合并产出＝消费方各取一册互不并读。

指纹＋漂移降格律（ENVPROF-ZONE :266 白纸「指纹漂移降格律吸收时随模块带入」
＝与 F-4 last-good 同源）＝档案携机器指纹段（GPU uuid 集＋RAM 总量＋CPU 型号）；
调用方传入比对基准（baseline＝其上一次登记指纹）时：不符＝指纹降格入 `drifts`
段、档案其余键照常产出、永不阻塞任何面（永不 raise）。

零策略硬钉（票 §② S-2.5）＝产物＝读数 JSON 无判定字段；码面禁策略/建议语义
字样与任何阈值判定（守卫册 tests/selftest_env_profile.py T2 机检钉＝G6）。

读数腿＝import gateway/env_probe.py 原语（终裁乙＝单一实现零重复）；本件
经模块全局名调用＝测试夹具可换腿（T3/T4），与 monitor 采样器同款打桩纪律。
import 面＝stdlib ∪ {env_probe}＝禁 import collector_proxy / keyauth /
ledger_watchdog / plugin_registry（沿 REG 同款 import 纯净律）。
"""
from __future__ import annotations

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))          # gateway/
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from env_probe import (                                    # noqa: E402
    read_cpu_name,
    read_disk_io,
    read_disks,
    read_gpus,
    read_ram,
)

# 两册顶层键根（＝名册 data-defs/env-profile-keys.md 两节逐枚对读真源＝三处一体
# ＝守卫册 T1 漂移即红）。交集必须为空＝禁并册机械读数（G7）。
FULL_KEYS = frozenset({"cpu_model", "gpu_cards", "ram_total_bytes",
                       "disk_inventory", "machine_fingerprint", "drifts"})
AVAIL_KEYS = frozenset({"ram_available_bytes", "gpu_mem_available_mib",
                        "disk_io_rate_mbs"})


def _fingerprint(cpu_model, ram_total, gpu_uuids):
    """机器指纹段＝GPU uuid 集＋RAM 总量＋CPU 型号（在场才入段＝缺位不猜）。"""
    fp = {}
    if cpu_model:
        fp["cpu_model"] = cpu_model
    if ram_total is not None:
        fp["ram_total_bytes"] = ram_total
    if gpu_uuids:
        fp["gpu_uuids"] = gpu_uuids
    return fp


def _drift_lines(baseline, current):
    """比对基准 vs 现指纹 → 事实性差异条目（描述读数差＝零处置建议）；永不 raise。"""
    try:
        if not isinstance(baseline, dict):
            return ["baseline not a fingerprint mapping -> comparison skipped"]
        lines = []
        for field in ("cpu_model", "ram_total_bytes", "gpu_uuids"):
            if field in baseline and baseline[field] != current.get(field):
                lines.append("fingerprint field %s differs from baseline" % field)
        return lines
    except Exception:
        return ["fingerprint comparison failed (profile still produced)"]


def full_profile(baseline=None):
    """全量册（注册期档案语义）→ 读数 dict·永不 raise·读数失败键缺席不猜.

    baseline＝消费方持有的上一次登记指纹段（可选）；比对不符＝差异事实入
    `drifts` 段、档案照常产出（降格律＝永不阻塞＝F-4 同族）。
    """
    try:
        prof = {}
        cpu = read_cpu_name()
        ram = read_ram()
        gpus = read_gpus() or []
        cards = []
        for g in gpus:
            card = {"uuid": g["uuid"]}                     # uuid＝身份律（index 不入册）
            if g.get("name"):
                card["name"] = g["name"]
            if g.get("mem_total_mib") is not None:
                card["mem_total_mib"] = g["mem_total_mib"]
            if g.get("mode"):
                card["driver_model"] = g["mode"]
            cards.append(card)
        disks, _letters = read_disks()
        inventory = []
        for d in disks:
            row = {"number": d["number"]}
            if d.get("bus"):
                row["bus"] = d["bus"]
            if d.get("media"):
                row["media"] = d["media"]
            if d.get("model"):
                row["model"] = d["model"]
            if d.get("size"):
                row["size_bytes"] = d["size"]
            if d.get("drives"):
                row["drive_letters"] = d["drives"]
            inventory.append(row)
        if cpu:
            prof["cpu_model"] = cpu
        ram_total = ram.get("total") if ram else None
        if ram_total is not None:
            prof["ram_total_bytes"] = ram_total
        if cards:
            prof["gpu_cards"] = cards
        if inventory:
            prof["disk_inventory"] = inventory
        fp = _fingerprint(cpu, ram_total, sorted({c["uuid"] for c in cards}))
        if fp:
            prof["machine_fingerprint"] = fp
        if baseline is not None:
            drifts = _drift_lines(baseline, fp)
            if drifts:
                prof["drifts"] = drifts
        return prof
    except Exception:
        return {}


def avail_profile():
    """可用量册（运行时门语义）→ 读数 dict·永不 raise·读数失败键缺席不猜.

    GPU 可用显存＝mem_total - mem_used 派生（两读数在场才派生＝缺位不猜）；
    盘 IO 速率＝env_probe 短窗读数的瞬时值（MB/s）。与全量册零键根交集。
    """
    try:
        prof = {}
        ram = read_ram()
        if ram and ram.get("available") is not None:
            prof["ram_available_bytes"] = ram["available"]
        rows = []
        for g in (read_gpus() or []):
            total, used = g.get("mem_total_mib"), g.get("mem_used_mib")
            if total is not None and used is not None:
                rows.append({"uuid": g["uuid"],
                             "mem_available_mib": total - used})
        if rows:
            prof["gpu_mem_available_mib"] = rows
        io_rate = read_disk_io()
        if io_rate:
            prof["disk_io_rate_mbs"] = io_rate
        return prof
    except Exception:
        return {}
