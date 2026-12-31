#!/usr/bin/env python3
"""plugins/comfy_split/ ＝ComfyUI 分段插件本体（包标记·G-10 归一）.

包标记仅作 import 归一落位（TK-STRUCT-IMPORT-NORMALIZE-G10-20261231-1·设计
G-10-import-normalize-design-20261231.md §二）＝零 import 语句＝import
plugins.comfy_split 零副作用（不拉 split_gateway 的 aiohttp/服务面链）。

包域＝ComfyUI 分段插件本体：split_gateway（分段网关本体）＋兄弟叶族
（env/profile/cond_split/split_rules/split_graphs/safety_lines/
plugin_declaration/registry_face/registry_status/shape_gate/weights/
media_profile/stage_timing）＋工具件（condcache_purge_tool/offline_derive）。

import 闭集红线（对位 parity P2）＝stdlib ∪ {aiohttp, yaml} ∪ 兄弟叶 ∪
keyauth（内核 A 叶·唯一跨包引用）＝禁 import 内核族他件（collector_proxy /
plugin_registry / plugin_bootstrap / gate_registry / hook_registry /
ledger_watchdog / observability_container / keys_pull / switch_proxy / paths /
env_probe / env_profile / monitor*）防循环与装载反向。兄弟叶保留扁平 import
形制（G-10 §四.1 双重装载裁定：包上下文与直跑/顶层夹具非包上下文并存，
相对 import 只在包上下文成立＝零转换）。
"""
