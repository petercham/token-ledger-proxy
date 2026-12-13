#!/usr/bin/env python3
"""内核族装载腿（TK-UNIGW-LLMPROBE-20261214-1 S-2·候裁 P-2 终裁＝①甲在册）.

形制＝对具名插件模块**静态显式 import＋register_hook 显式调用**＝零动态发现／
零名册查表／动态装载字样（builtin import 函数与装载库两枚＝字样本身不落本件＝
针撞字样防犯沿 DAYPROC 登记口径）零出现（守卫册 T4 ast 钉＝静态显式 import
白名单枚举在场）。

红线共存白纸（DEC-HOST-20261214-LLMPROBE-ADJ P-2 ①甲）＝架构书 §七「内核永不
import 插件代码」射程＝主链内核件（collector_proxy／hook_registry）永不动态探
插件＝本装载腿属内核族装载面＝静态白名单指名单一插件＝单一装载收口＝fail-soft。
装载方向＝本件 import 插件模块并把其函数递给内核注册原语＝依赖图单向（插件本体
对内核零 import＝llm_probe.py 册头白纸）。

插件 import 落 bootstrap_hooks 函数体内＝装载失败（ImportError 族）整体落
fail-soft 兜＝挂载方（collector_proxy main 挂载段一问讯行）零中断＝一行归因＋
零注册现势＝缺位＝内核 adapters 现势逐字节对等（P-1 甲双轨保留＝回退载体在场）。

注册归因＝source 字符串 "plugin:llm-probe"（守卫册 T6 钉＝注册面唯一归因值＝
零装载态 get_hook 恒 None 对等钉同册）。

挂载点＝collector_proxy main 启动段一问讯行（insert-only 沿 GWABSORB/HOOK
先例＝缺省即注册插件本体＝装载腿 fail-soft＋挂点问讯在 adapters 前＝注册后
provider 在岗但输出经 T1 逐字节对等钉＝行为等价＝缺省零换窗需求沿 HOOK 先例＝
config.json 零改＝backend_plugins 键零在场＝完整申报流归契约另票）。

import 面＝stdlib ∪ {hook_registry（内核挂点内核件）} ∪ 函数体内静态显式
plugins.llm_probe（白名单唯一一枚＝P-2 ①甲射程具名＝包内 import 形制＝gateway/
在 sys.path 上＝票 §②S-2「或等价包内 import」在册）。
"""
from __future__ import annotations

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))          # gateway/
if HERE not in sys.path:
    sys.path.insert(0, HERE)                               # 同目录小件装载形制（沿 plugin_registry HERE 插入先例）

import hook_registry as _hook_registry                     # noqa: E402  内核族 import 内核族＝合规


def bootstrap_hooks():
    """装载腿主体（票 §②S-2）→ 注册数（0/1）；永不 raise.

    静态显式 import＝白名单枚举唯一一枚（守卫册 T4 白名单钉在场直证）；装载
    失败＝此处 try 一行归因＋零注册现势（fail-soft＝F-4 族滚用＝挂载方零中断）。
    register_hook 自带永不 raise＝此处再兜一层＝装载腿整体永不 raise 硬钉。
    """
    try:
        import plugins.llm_probe as _llm_probe             # 静态显式＝白名单枚举唯一一枚
        ok = _hook_registry.register_hook(
            "engine_live_provider", _llm_probe.provide_engine_live,
            source="plugin:llm-probe")
        return 1 if ok else 0
    except Exception as e:
        print("[plugin-bootstrap] load failed (%s: %s) -> zero registration, "
              "kernel default path (fail-soft, never raises)"
              % (type(e).__name__, e), flush=True)
        return 0
