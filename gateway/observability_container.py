#!/usr/bin/env python3
"""Observability container kernel (TK-UNIGW-OBS-20261213-1 S-1).

内核观察容器＝架构书 §六「观察容器（render_hint 组件枚举真源＋插入段装载）」
的码面本体＝两腿：

  腿一＝组件枚举真源：`COMPONENTS`（本码面＝唯一真源；注记
        data-defs/render-hint-components.md 只指不搬＝防三源漂移）。
        终裁甲在册（票 §六）＝开放组件名集＝metric-card（opts 旗标子集
        sparkline/speed/split-value＝前端工厂 monitor.js cardHtml :118-142
        现读取证）＋multi-sparkline（:171-178 现制）；壳内业务卡族
        （monitor.html 内 state/ctx/req/cc 诸卡）＝内核自有卡不开放＝
        不列值（白纸沿票面）。
        `render_hint`＝内核 UI 组件名枚举＝内核自身词汇面＝合法闭集形状查；
        与 K-6「禁查引擎词表」两立不互侵＝引擎/域语义词表零入本件。

  腿二＝申报段装配器：`assemble_sections(cfg_path)`＝消费 REG 有效集
        （gateway/plugin_registry.py::load_declarations＝同内核族装载器，
        非插件代码）→ 汇集各插件 `observability` 申报段 → 校验
        （render_hint ∈ COMPONENTS；section_id 跨插件去重＝撞名后到 drop
        一行归因）→ 段内业务字段透传不解释（容器只持指针与展示元数据
        ＝切缝④＝码面禁硬编码域字段）。

切缝①负锁＝装配器数据源＝申报段内存实时读数（source 字段沿契约 §一 注释）；
本码面零账本文件路径引用、零记账读函数引用、零文件读取调用＝配置读必经
REG 装载器（守卫册 T4 机检钉）。

fail-soft＝申报读不到/坏＝空段＋一行归因＝观察缺失不阻塞任何面（last-good
保旧沿 F-4 族＝由 REG 装载器承载；本容器再包一层＝永不 raise）。

import 面＝stdlib ∪ {plugin_registry}（禁 import collector_proxy/keyauth/
ledger_watchdog＝沿 REG 同款 import 纯净律；架构书 §七 红线）。
"""
from __future__ import annotations

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))          # gateway/
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from plugin_registry import load_declarations              # noqa: E402

# 组件枚举真源（票 §六 终裁甲在册）＝键＝开放组件名；值＝opts 旗标子集。
# 取证锚＝monitor.js 现码面：metric-card 骨架工厂 cardHtml :118-142
# （sparkline svg 骨架＋o.speed/o.splitValue 两旗标）、multi-sparkline
# 多序列骨架 drawMultiSpark :171-178（无 opts）。壳内业务卡族不开放＝不列值。
COMPONENTS = {
    "metric-card": frozenset(("sparkline", "speed", "split-value")),
    "multi-sparkline": frozenset(),
}

# 段元数据键闭集（契约 §一 接口②申报段的展示元数据面＝切缝④之下唯一允许
# 硬编码的键族）。段内其余键＝插件业务字段＝只透传、容器不读不解释。
SECTION_META_KEYS = ("plugin_id", "section_id", "render_hint",
                     "source", "shape_policy_ref")


def _attribute(msg):
    """一行归因（状态变更才一行＝沿 REG 归因不刷屏口径）；永不 raise。"""
    print("[obs-container] %s" % msg, flush=True)


def assemble_sections(cfg_path=None):
    """申报段装配器（票 §S-1.2/§S-1.4）→ plugin_sections 列表·永不 raise.

    步骤＝REG 有效集现读（cfg_path 缺省＝REG DEFAULT_CONFIG_PATH）→ 按
    plugin_id 排序确定性遍历各插件 `observability` 段 → 两道校验：
    render_hint ∈ COMPONENTS（组件枚举＝内核自身词汇面）；section_id 跨插件
    去重（撞名＝后到 drop 一行归因）。段输出＝plugin_id（注册表主键注入）
    ＋在场元数据键＋业务字段原样透传（缺位不猜＝在场才随段）。
    申报读不到/任何异常＝空列表＋一行归因（观察缺失不阻塞观察面自身）。
    """
    try:
        valid = load_declarations(cfg_path)
    except Exception:
        # 防御层：装载器自身已 last-good 永不 raise；此处兜任何意外＝空段
        _attribute("declaration source failed -> zero sections "
                   "(observation gap never blocks anything)")
        return []
    sections = []
    seen = set()
    for pid in sorted(valid):
        decl = valid[pid]
        for sec in (decl.get("observability") or []):
            if not isinstance(sec, dict):
                continue                    # REG 形状预检已收口；防御性跳过
            hint = sec.get("render_hint")
            if hint not in COMPONENTS:
                _attribute("plugin %s: render_hint %r outside kernel "
                           "component set -> section %r dropped"
                           % (pid, hint, sec.get("section_id")))
                continue
            sid = sec.get("section_id")
            if sid in seen:
                _attribute("plugin %s: section_id %r collides with an "
                           "earlier plugin -> the later one dropped"
                           % (pid, sid))
                continue
            seen.add(sid)
            out = {"plugin_id": pid}
            for key in SECTION_META_KEYS:
                if key != "plugin_id" and key in sec:
                    out[key] = sec[key]     # 展示元数据（契约 §一 指针制）
            for key, val in sec.items():
                if key not in SECTION_META_KEYS:
                    out[key] = val          # 业务字段透传＝不解释（切缝④）
            sections.append(out)
    return sections
