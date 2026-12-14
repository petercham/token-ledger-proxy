# QA 票前复核判词回执 · TK-UNIGW-OBSFIX-20261214-1（观察容器归因去重·缺陷票·薄票·draft）

- 复核席＝QA 分票席位（沈得严）·当轮现读（HEAD＝`ab7a9ef`·ANCHOR 票面值＝`4b2c1a1`＝draft 笔父笔现读对钉成立）
- 复核对象＝`.collab/tickets/drafts/TK-UNIGW-OBSFIX-20261214-1-attr-dedup.md`（75 行·blob `d64e226baaea67eaae039884c433950468911199` 现跑对钉成立）
- 背景账对照＝DECISIONS `DEC-HOST-2026-12-14-CONSUME-CLOSED` 节后继点名行现读命中（:660＝OBSFIX 点名白纸）＝DUALPATH-AUTH 零混线确认
- 纪律自报＝全程只读复核＋只读现跑（selftest 不写仓）；唯一落盘物＝本件（不 commit·随回执入仓由 host 转正笔带＝沿先例）；不 push。

## 总结论

**红 0 · 黄 1 · 绿放行（随修注一枚落字后可转正）**＋观察 4 枚（不阻断）。

- 黄计数＝1（Y1）
- 绿计数＝14（G-1…G-14）
- 观察计数＝4（O1…O4）

## 黄（随修注可放行）

- **Y1 G5 点名册含不存在册名**＝票面 :44 G5 邻面列 `selftest_plugin_bootstrap（INTK 在册册）`——当轮现读 `tests/` 全列 17 册＋全仓检索＝**无 `tests/selftest_plugin_bootstrap.py` 该册**。plugin_bootstrap 面现势覆盖实为 `tests/selftest_llm_probe.py`（其 :51 `import plugin_bootstrap`＋:311/:320/:330 import 根闭集/静态白名单格＝plugin_bootstrap 守卫本体）。CONSUME 票面 G5 名册亦无该名册（其列 gate_registry/plugin_registry/observability_container/llm_probe/bzone_hooks/gateway_status/meter_exit/seq_leg/daily_report/keys_pull/env_profile＋白纸排除 watchdog）。随修注：G5 名册行 `selftest_plugin_bootstrap（INTK 在册册）`→`selftest_llm_probe`（CONSUME 票随修枚 6 格在册＝可判读数在场）。G5 其余三点名册当轮现跑全绿在场（见基线段）＝非规格本体缺陷＝点名精度缺口，不阻断转正。

## 绿（逐枚·当轮现读／现跑对钉）

- **G-1 体例硬钉三枚**＝票面 at-sign 计数现跑 **0**；反引号计数现跑 **0**；缩进段现跑 **2 行**＝:24-25 写集闭集 exact 枚举块（＝命令缩进段位制沿 G4PRIORRED 先例同形制 2 行对钉）。
- **G-2 现钉表六枚逐枚复算全中**＝现跑 `git hash-object`＋`wc -l`：`observability_container.py` `a7a86fda`/110 ✓；`selftest_observability_container.py` `f23e853e`/337 ✓；`monitor_ext.py` `01e475ef`/539 ✓；`gate_registry.py` `bdf90652`/567 ✓；`plugin_bootstrap.py` `c6dad5dc`/209 ✓；`collector_proxy.py` `feb2e9c9`/2651 ✓。连带 G3 五枚 blob 恒等面值含 `plugin_registry 324e91c5` 现跑同值（212 行）。
- **G-3 根因断言（归因侧）独立复核成立**＝`observability_container.py` :60-62 现读＝`def _attribute(msg)` docstring 自声明「一行归因（状态变更才一行＝沿 REG 归因不刷屏口径）」＋函数体裸 `print` 零去重零记忆面＝**违自声明契约**断言属实；三处归因调用点现读 :79-80（装载失败兜底）/:91-93（render_hint 越集）/:97-99（section_id 撞名）与票面 S-1.1 枚数行锚全对位。
- **G-4 调用频度断言独立复核成立**＝`assemble_sections` 全仓调用点检索＝除守卫册外**恰一枚**＝`monitor/monitor_ext.py:483`（`out["plugin_sections"] = _obs_container.assemble_sections()`）；Sampler 节拍现读＝`run()` `while True` :305／`time.sleep(1.0)` :312＝每秒一拍属实（票面 :483 唯一节拍调用点＋采样拍 :305 附近两锚现读命中）。
- **G-5「每拍 7 行」两段现读直证**＝①`config.json`（未受版本·运行树现势）`backend_plugins` 现读＝列表恰一枚 `comfy-split-facade` 携 `observability` **七段**（sid＝status-ports/status-capability/status-unified/status-hosts/lanes-diag/report-tenants/ws-events；hint＝ports_table/capability_cards/unified_ports_table/hosts_table/lanes_panel/report_rows/event_stream——七枚 hint 互不相同＝sid 无撞名＝七行全部落 render_hint 越集枝）；②`COMPONENTS` 码面现读＝闭集恰两枚 {metric-card, multi-sparkline}＝七枚申报面值全部集外＝每拍七行 drop 归因＝症状链逐环直证。
- **G-6 写集对等性**＝§② 写集 exact 两枚（observability_container.py＋selftest_observability_container.py）＝§五 租约 path_globs exact 两枚逐字对等；deny_globs 含 collector_proxy/gate_registry/plugin_bootstrap/plugin_registry/monitor/**/config.json*/data**/CHANGELOG/MANIFEST/docs/selftest_proxy/decisions**＝禁动面枚举在场且含 collector_proxy（rev17y 零 bump）。
- **G-7 版本针赋值面点名项（CONSUME-BUMPADJ 落裁入册项）＝互斥零存在直证**＝`GATEWAY_VERSION` 全仓唯一赋值行现读＝`collector_proxy.py:162`（rev17y）∉ 写集两枚；票面白纸「本票零 bump」「版本针归 OPS-1214-NEEDLE 另票」＋§六不挂候裁面点名版本针＝**票面零 bump 指令**＝期望读数成立。
- **G-8 守卫册先验现跑**＝`python tests/selftest_observability_container.py` 当轮现跑＝**21 passed, 0 failed exit 0**＝票面 :15「先验绿在册·无先验红随码义务」对钉成立。
- **G-9 S-2 随钉描述与守卫册现码形制相容**＝`reset_state()` def 现读 :84 命中（现清 `prg._DECL_CACHE/_LAST_GOOD/_LAST_BAD_MARK` 三属性＝增清观察容器记忆面一行形制可嵌）；T6 三断言行锚现读 :303（collides）/:314（outside kernel）/:323（zero sections 支）逐枚命中；去重后相容性推验＝T6 前两格各自 `reset_state()`（现码 :298/:309 在场）先清记忆＝首调＝签名首见＝归因必打＝「in out」断言仍成立；第三格 :316-325 前置无 reset＝走 REG `keeping last-good` 归因支（现跑直证输出即该支）＝该支断言二选一形制（keeping last-good ∨ zero sections）不依赖容器去重记忆＝零触。
- **G-10 countersign 两值独立复算同码**＝现算 sha256("TK-UNIGW-OBSFIX")[:16]＝`dc4e985bf90711fc` ✓／sha256("TK-UNIGW-OBSFIX-20261214-1")[:16]＝`31d05633b505c338` ✓。
- **G-11 编号四路自查复跑同象**＝drafts 目录 OBSFIX 命中＝恰本 draft 一枚；tickets 正桶零命中；DECISIONS 命中＝恰 :660 一处点名（票面「仅 DECISIONS:660 点名」对钉）；MANIFEST 0 命中；CHANGELOG 0 命中＝票号可用成立。
- **G-12 候裁 J-1 三枝＝手段级零契约＋共同硬钉四句在场**＝甲（当拍签名集替换）／乙（SNAP_STATE 式逐签名 dict）／丙（挂 REG 快照版本）三枝均＝码内实现形制＝assemble_sections 签名/返回值/异常面零触＝写域不变＝断言语义不变＝可呈主理直裁不判红；:71 四句硬钉现读在场＝首见必打一行／同款复拍必零打／修复再犯必重新可打／守卫册三拍直证（S-2.2）落同一断言面 ✓。
- **G-13 分档读数复算**＝写集 2 枚 ≤5＝薄票/微档自洽；票型＝缺陷票（止痛归因声明适用＋威胁实例背书现网直证在场）＝体例对位。
- **G-14 七节骨架在场**＝抬头字段块（Status/票型/止痛归因/三问可答/三域归属/威胁实例背书/产品闸/产品符合性/前端三闸/编号自查/开端读数/现钉核验/countersign 全块在位）＋①目标②规格③验收④边界＋五租约countersign＋六候裁面＝节面齐全；灰度判据票内声明字段在位（零行为面变化免灰＋G6 现网对读兜底＝沿 G4PRIORRED 节点6 先例口径白纸）；证伪条件票级三枚在位。

## 基线现跑读数（当轮）

- `selftest_observability_container.py`＝**21 passed, 0 failed** exit 0（先验绿）。
- `selftest_plugin_registry.py`＝**24 passed, 0 failed** exit 0。
- `selftest_gate_registry.py`＝**8 green, 0 red** exit 0。
- `selftest_gateway_status.py`＝**18/18 PASS** exit 0。
- `selftest_proxy.py`＝**94/94 PASS** exit 0＝现针 rev17y 在场（G4 基线零恶化）。
- G5 名册在盘性＝gate_registry/plugin_registry/gateway_status 三册在场现跑全绿；`plugin_bootstrap` 名册不存在＝Y1。

## 观察（不阻断·随施工笔处置）

- **O1** S-1.3 措辞自抵＝「禁新增公开 API＝守卫册经**既有属性名**读取/清集」与同条「记忆面暴露可重置形制（如 _ATTR_SEEN set…）」字面微冲（记忆面属性名必为新名）＝宜读作「守卫册经模块属性直触（沿 prg._DECL_CACHE 先例形制）＝不新设公开函数」＝归施工笔落字沿 prg 三属性同款。
- **O2** S-2.2 加项三拍新格＝须避免在两次连调之间触 `reset_state()`（清记忆即重新可打＝破坏「复拍必零打」直证）＝且新格落位对既有格的记忆面残留次序敏感＝S-2.1 随钉纪律已覆盖＝施工自裁落位＋具名回执即可。
- **O3** 去重闸射程＝仅容器三处归因；REG 装载器自身归因行（`[plugin-registry]` 族）不在本票写集＝现网该族无每拍刷屏（装载正常＝last-good 归因仅异常态打）＝与症状链零冲突＝票面射程白纸自洽。
- **O4** G6 现网对读生效窗＝重启后直证（票面白纸换码窗归 ops 工序另笔）＝节点4 验收窗执行项＝票前零判。

## 席位申报

- 本席全程只读复核＋只读现跑（selftest 只读不写仓·临时日志落系统 /tmp 不落仓根）＝零改码零改票面。
- 判词归签字席＝本回执为票前复核输入件（节点2），转正与否归主理呈拍/直裁。
- claim 登记表零引用＝投递前对账槽行不适用＝如实申报（沿票面 §五 同口径）。
- 判词件落位＝`.collab/audits/`（主理派工令指定）；不 commit＝随回执入仓由 host 转正笔带（沿先例）。
