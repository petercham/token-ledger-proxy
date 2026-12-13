# QA 票前复核判词回执 · TK-UNIGW-GUARDPRIO-20261214-1（族内看护显式优先级·草稿票）

- 复核席＝QA（沈得严）·当轮现读（HEAD=`deb1bc8`·ANCHOR 面＝`8093887`）
- 复核对象＝`.collab/tickets/drafts/TK-UNIGW-GUARDPRIO-20261214-1-intrafamily-priority.md`（118 行）
- 裁定真源对照＝DECISIONS `DEC-HOST-20261214-GUARDPRIO-DIR`（:505 起·现读命中）
- 工作树在飞件（`gateway/collector_proxy.py` 脏＋`gateway/plugin_bootstrap.py`／`gateway/plugins/`／`tests/selftest_llm_probe.py` 未跟踪＝LLMPROBE 开发面在产）＝只读未动未判违规。

## 总结论

**红 0 · 黄 2 · 绿放行（随修注两枚落字后可转正）**＋观察 5 枚（不阻断）。

- 黄计数＝2（Y1／Y2）
- 绿计数＝14（逐枚见下 G-1…G-14）
- 观察计数＝5（O1…O5）

## 黄（随修注可放行）

- **Y1 主环 merge 行锚差一**＝票面 :22/:51 写「主环 `services = services + extra`（:997）」——当轮现读该行在 **:996**（:997 为 type-level gate 注释行首行）。插入位本身在场且语义正确（merge 之后、`apply_type_gate(services)` :1002 之前——:1002 现读命中；排序在闸前、guard_cycle :1012 列表序消费之后语义链自洽）。随修注：行锚 :997→:996。连带：票面 :26 引用 DECISIONS 节「:505-512」，文件现长 :511，节尾应作 :511。
- **Y2 排序键字面值在 family=None 条目上不成立（会崩）**＝票面 :51 排序键＝`(family 值, priority is None, priority, 到达序)`，且同句自称「None 自成一组」。当轮现读＋现跑直证：`family` 缺省可为 `None`（码面 :321-322 非 str→None；`config.json.example` 第三样本 `gate-comfy-split` 现读无 `family` 键），Python 元组比较在首个差异位 `None < str` 抛 `TypeError`（本席最小现跑复现：`TypeError: '<' not supported between instances of 'NoneType' and 'str'`）。＝按字面实现的排序腿在含缺 family 条目的真实样本上即崩（T6 缺省样本面含该样本＝首跑即撞），与「None 自成一组」的设计意图自相矛盾。随修注：排序键改 None 安全形制（如 `(family is None, family or "", priority is None, priority, 到达序号)` 或分组稳定合并＝语义＝缺 family 自成一组、组间组内仍按票面意图）；T6/T7 夹具须含缺 family 条目一枚以钉该面。＝规格自包含缺口一枚，机械检（G-T1）会当场兜住，不阻断转正。
  - 附带现跑直证（不构成新黄）：键中 `priority is None` 前置位使双 None 组内比较落入到达序号＝`None==None` 过等价检查后无崩＝该子面自洽。

## 绿（逐枚·当轮现读／现跑对钉）

- **G-1 blob/行数九枚全中**＝`ledger_watchdog.py` `d37e1fb2…`/1024、`plugin_registry.py` `324e91c5…`/212、`watchdog-launcher.py` `d78e9de4…`、`watch-guard-contract.md` `4f179bc9…`/85、`backend-plugin-contract.md` `878c3212…`/88、`selftest_watch_guard_contract.py` `f92b0ef4…`/191、`selftest_plugin_registry.py` `814c94a2…`/243、`selftest_watchdog.py` `1a3f6991…`、`config.json.example` `3cf927f2…`/86——九 blob 哈希与行数逐枚现读同值。
- **G-2 `_validate_guard_item` 锚面**＝def :271 命中；返回 dict 闭集 :300-341（`return {` :299、收尾 `}` :342）＝16 键 materialise 现数＝name/port/cmd/cwd/grace_s/cooldown_s/wait_for/stabilize_s/wait_timeout_s/dep_timeout_action/family/watch_url/enabled/use/role/model。
- **G-3 `_bounded_range` 先例锚**＝def :261-268 命中（越界/非数回退缺省不 drop）＝S-3 非法值回落缺省枝的先例锚在场。
- **G-4 `read_guard_services`/`fetch_watchlist` 锚面**＝def :344/:379 命中；docstring 「type-level safe-boot gate … ONLY sequencing」句在 :350-353 区；fetch_watchlist docstring ADVISORY-and-stripped 句 :382-385 命中；strip 腿 `ent["wait_for"] = None` :410 命中（交棒腿零新增剥离＝白纸可守）。
- **G-5 `guard_cycle`/`apply_type_gate` 锚面**＝def :491/:760 命中；逐条目按 services 列表序迭代（`for svc in services` :510）＝「起序现势＝列表到达序」票面断言属实；「members within a family carry no order at all」:767 命中＝码面镜像勘废句在场；`guard_cycle(services…)` 调用 :1012-1013 命中；`port_gens`/`synced_gen`/stabilize 窗段（:517-:576 区）在场＝禁动面白纸语义正确。
- **G-6 watch-guard 契约文书面**＝§2 闭集表 :18-35（16 行字段）＋三条件白纸 :37-41；**§7-1「同族成员之间零序」子句现文在 :63 命中**（票面勘废对象定位属实·上层射程保留句在场）；②:64/③:65/④:66；§10 三处一体真源正文 :85 命中。
- **G-7 backend-plugin 引用面**＝§一 guard_entries 段 :34-45 命中；「字段闭集＝watch-guard/v0 §2 全 **16 键**引用制照登」列举行 :36-37 命中（增键必触该面＝票面联动断言属实）；§五 :74「契约版本＝backend-plugin/v0＋字段增删必经票三处一体沿 watch-guard 先例」命中。
- **G-8 plugin_registry 引用锚**＝`validate_plugin_declaration` def :63；docstring「深度合法性归看护侧 `_validate_guard_item`＝两层各持不互侵」:71-72 命中；guard_entries 存在级形状段 :107-131 命中；该段对可选键零敏感＝S-5「缺省零改动」预期成立（G-T4 自证格语义自洽）。
- **G-9 守卫册**＝`GUARD_ITEM_KEYS` **16 键闭集钉 :63-68 现值命中**（与码面 materialise 16 键逐一同名）；T1-T5 现面命中。
- **G-10 写集＋禁动面自洽**＝写集 exact 七枚（三必枚＋四条件枚）无通配扩面；禁动面白纸（`apply_type_gate`/`guard_cycle`/`port_gens` 函数体零触）与 G-T2「diff hunk 定位直证」＋G3 禁动清单自洽；租约 deny_globs 含 `plugin_registry.py`（S-5 乙/丙才解禁）与写集条件枚互锁一致。
- **G-11 G-T3 三处一体核验格**＝T8 四读对象（码面 GUARD_ITEM_KEYS ↔ watch-guard §2 表 ↔ backend-plugin §一 引用行 ↔ config.json.example 样本）现读全部在场；G-T3 diff 三件必含＝可机械检。
- **G-12 G-T1 可机械检性＋fail-soft 相容**＝T6「无 priority 键输入→序逐位相同＋除 `priority: None` 外逐字段对等」＝纯 in-process 机检可判；「非法值回落缺省不 drop」与既有 `_bounded_range` 回退律＋per-item drop 制（缺件才 drop）相容自洽。
- **G-13 候裁三枚＋countersign＋编号唯一**＝H-1/H-2/H-3 单列未自拍（起草缺省＝预占非裁定）；与裁定登记面无冲突＝H-1 甲＝裁定缺省枝、H-1 乙＝驳回枝「列出仅随册」不复活白纸、H-2 归架构席裁沿裁定「v0→v1 形制归架构席裁」原文；countersign 双值本席独立复算＝`000ccf1357b1c098`／`e3451ac9fa0a8203` 同值；编号唯一性独立复查＝全 `.collab/` grep GUARDPRIO 仅 DECISIONS＋草稿票自身、`git log --all --grep GUARDPRIO` 仅裁定笔 `8093887`＋开票笔 `deb1bc8`＝票号体唯一。
- **G-14 G6 仓根恒等面值现跑实钉**＝现数 `git ls-files` 仓根受版本文件＝12 枚＝STRUCTURE §四白名单恰十一件（CHANGELOG/INSTALL/MANIFEST/README/bootstrap.py/requirements.txt/start-daily-report.bat/start-proxy.bat/start.sh/start.bat/.gitignore）**＋config.json.example 模板例外不计入**＝§四 机检期望 **11** 现势成立＝票面 G6=11 与真源现读对钉（面值 10/11 两票同源错之先例不复现）。

## 基线现跑读数（当轮）

- `selftest_watch_guard_contract.py`＝**22 passed, 0 failed** exit 0。
- `selftest_watchdog.py`＝**48 passed, 0 failed** exit 0＝票面「≥47/48 基线不恶化钉」上界安全成立（见 O1）。
- `selftest_plugin_registry.py`＝**24 passed, 0 failed** exit 0＝G4 基线在场。
- G5 名册文件存在性全核（proxy/bzone_hooks/gateway_status/meter_exit/monitor/observability_container/env_profile/keys_pull/seq_leg/registry/daily_report 十一册均在盘）；bzone 7／gateway_status 18 计数与 HOOK 施工笔登记一致——因 LLM PROBE 在飞件（未跟踪 `plugin_bootstrap.py` 含 `os` 未 import 缺陷致 `collector_proxy` 导入炸）当轮无法完整现跑＝非票面问题（见 O5）。

## 观察（不阻断·随施工笔处置）

- **O1** `selftest_watchdog` 现跑 48/48 全绿＝票面「OPS-1213-WLRETIRE 环境既成红在册」口径的既成红未现势复现；「≥47/48 不恶化」钉上界安全＝口径可沿，无需改票。
- **O2** 票面「16 格现势」／G1「16＋新格全绿」措辞＝现跑 22 格；读作键数（16 键闭集钉）自洽、读作格数则不符＝G1 机械判据实为 exit 0＋各格绿＝不受措辞影响＝措辞可留。
- **O3** G-T3「backend-plugin 引用面随 H-2 落裁必含或必零触」＝按 §10 照录节反向适用律（改码不随文即红），任何 H-2 枝该文件必触（引用行键列举 16→17）＝「必零触」分支实不成立＝建议登记面措辞改「必含」。
- **O4** T8「四读同一」须措辞定义：样例只携闭集子集（现读三样本均无 `watch_url`/`wait_for`/`stabilize_s`/`wait_timeout_s`/`dep_timeout_action`），且 §2 表 `launch.cmd`/`launch.cwd` vs 码面键 `cmd`/`cwd` 名形不同源——对读应定＝「文档/引用两册键列举＝码面闭集全名对等＋样例键集 ⊆ 闭集＋launch 名对应表具名」＝归施工笔落字。
- **O5** G5 计数（bzone 7／gateway_status 18）当轮受在飞件污染未能全数现跑；票面「施工笔起笔现读覆写 ANCHOR＋重钉 blob」条款已覆盖＝排刀现读归执行期。

## 席位申报

- 本席全程只读复核＋只读现跑（selftest 不写仓）＋最小元组比较复现为一次性解释器内联验，零落盘零越域。
- 判词归签字席＝本回执为票前复核输入件，转正与否归主理呈拍/直裁。
- claim 登记表零引用＝投递前对账槽行不适用＝如实申报（沿票面 §五 同口径）。
