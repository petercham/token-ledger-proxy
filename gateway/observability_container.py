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
# rev-OBSFACE（TK-UNIGW-OBSFACE-20261215-1 S-1）＝组件枚举扩一枚通用组件
# fetch-frame（opts 旗标子集＝frozenset() 缺省）＝语义＝该段声明一条门内
# 只读路，渲染侧经 8080 同口自取 JSON 按通用骨架渲染＝骨架通用、零域字段名
# 硬编码（切缝④前端镜像钉）＝三处一体随登 data-defs/render-hint-components.md
# 名册（该面随票走主理代写通道＝租约射程白纸）。七枚旧 hint 名不入枚举＝
# 域词汇零入内核词汇面（K-6 镜像律）。
COMPONENTS = {
    "metric-card": frozenset(("sparkline", "speed", "split-value")),
    "multi-sparkline": frozenset(),
    "fetch-frame": frozenset(),
}

# 段元数据键闭集（契约 §一 接口②申报段的展示元数据面＝切缝④之下唯一允许
# 硬编码的键族）。段内其余键＝插件业务字段＝只透传、容器不读不解释。
# rev-OBSFACE＝契约 v3 可选键 source_face 入元数据闭集（门内路路径面值指针
# ＝内核只随段透传零解释＝缺位＝段渲染退化为纯元数据卡＝现势合法）。
# rev-PLUGSEM（TK-MON-PLUGSEM-20261222-1）＝再入两枚 fetch-frame 主数值位
# 声明指针键 value_key／value_unit（键名面值与单位面值皆申报面词汇＝内核零
# 解释＝入元数据族不当值列渲染＝与前端 PLUGIN_META 同势）。
SECTION_META_KEYS = ("plugin_id", "section_id", "render_hint",
                     "source", "shape_policy_ref", "source_face",
                     "value_key", "value_unit")


# 归因去重记忆面（TK-UNIGW-OBSFIX-20261214-1 S-1.2·J-1 采甲）＝当拍在报的
# 归因签名集（签名＝格式化后消息全文）；每拍装配尾以当拍集**整体替换**＝
# 首见/状态变更才打一行、消失签名自动摘除（修复后再犯重新可打＝transition
# 天然零老化）。属性直触清集沿 plugin_registry._DECL_CACHE 先例（守卫册
# reset_state 调用面）；记忆面只在装配拍内读写＝集合替换为原子赋值＝
# 并发最坏多打一行＝永不 raise 不破 fail-soft。
_ATTR_SEEN = set()


def _flush_attributions(msgs):
    """去重闸门（S-1.2）：当拍新现签名才打一行→当拍集整体替换记忆。"""
    global _ATTR_SEEN
    current = set(msgs)
    for msg in msgs:
        if msg not in _ATTR_SEEN:
            print("[obs-container] %s" % msg, flush=True)
    _ATTR_SEEN = current


def assemble_sections(cfg_path=None):
    """申报段装配器（票 §S-1.2/§S-1.4）→ plugin_sections 列表·永不 raise.

    步骤＝REG 有效集现读（cfg_path 缺省＝REG DEFAULT_CONFIG_PATH）→ 按
    plugin_id 排序确定性遍历各插件 `observability` 段 → 两道校验：
    render_hint ∈ COMPONENTS（组件枚举＝内核自身词汇面）；section_id 跨插件
    去重（撞名＝后到 drop 一行归因）。段输出＝plugin_id（注册表主键注入）
    ＋在场元数据键＋业务字段原样透传（缺位不猜＝在场才随段）。
    申报读不到/任何异常＝空列表＋一行归因（观察缺失不阻塞观察面自身）。
    归因先攒后发（S-1.1）＝段循环内只收集消息，循环尾/异常路径单点经去重
    闸门发出＝同款签名只在首见/状态变更时打一行。
    """
    try:
        valid = load_declarations(cfg_path)
    except Exception:
        # 防御层：装载器自身已 last-good 永不 raise；此处兜任何意外＝空段
        # （异常路径单点＝当拍只有这一枚归因）
        _flush_attributions(["declaration source failed -> zero sections "
                             "(observation gap never blocks anything)"])
        return []
    sections = []
    attrs = []
    seen = set()
    for pid in sorted(valid):
        decl = valid[pid]
        for sec in (decl.get("observability") or []):
            if not isinstance(sec, dict):
                continue                    # REG 形状预检已收口；防御性跳过
            hint = sec.get("render_hint")
            if hint not in COMPONENTS:
                attrs.append("plugin %s: render_hint %r outside kernel "
                             "component set -> section %r dropped"
                             % (pid, hint, sec.get("section_id")))
                continue
            sid = sec.get("section_id")
            if sid in seen:
                attrs.append("plugin %s: section_id %r collides with an "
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
    _flush_attributions(attrs)              # 循环尾统一发（S-1.1 先攒后发）
    return sections
