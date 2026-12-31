#!/usr/bin/env python3
"""gateway/ ＝服务主链包（反代＋看护＋换载闸＋内核族）.

包标记仅作 import 归一落位（TK-STRUCT-IMPORT-NORMALIZE-G10-20261231-1·设计
G-10-import-normalize-design-20261231.md §二）＝零 import 语句＝import gateway
零副作用（不拉 collector_proxy 服务面／看护线程／换载闸装载链）。

包域＝服务主链：collector_proxy（8080 反代账本主路）＋ ledger_watchdog（看护）
＋ switch_proxy（换载闸）＋ 内核族（paths/keyauth/hook_registry/plugin_registry/
gate_registry/env_probe/env_profile/plugin_bootstrap）。

依赖单向红线＝内核族不 import 插件代码：插件域 plugins/ 经
gateway/plugin_bootstrap.py 静态显式装载（装载方向＝内核→插件），反向零依赖
（对位 plugins/__init__.py 包域声明）。
"""
