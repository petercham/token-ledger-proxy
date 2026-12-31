# 施工票：插件 key 闸收归治理（维护·架构变更）

状态：**draft**（开票轮＝只写票面；不动代码不动租约不动账本；租约候主理排程后经 B2 lease-issuer 实例化）

## 票头（登记区）

- 票 ID：`TK-MAINT-KEYGATE-20261222-1`
- 票型：维护（轻量工作分支·架构变更载体）
- 起草席位／修票权席位：架构席 `software-team-architect-3`（开票实例·零施工）
- 开端读数：ANCHOR＝`27f24a1`（起草轮实跑 `git rev-parse --short HEAD`）
- 前置票：无（本票为独立治理票，与 CARDMUTEX/LLMCOCAP 零互斥；在途过渡件 admin.js/admin.html/selftest_switchctrl.py S6b 未提交改动＝开工前置见 §⑤）
- 候裁点：零枚（裁决件已定调；用户主理裁定明确方向）
- 候处置完成条件：无
- 止痛归因声明：不适用（架构治理票非缺陷兜底；既有双册并存系结构性必然非临时止血）
- 回执收口并笔：回执收口并笔
- 放行登记落位：本票放行登记＝票面尾段 append＝不单落放行登记文件
- 三问可答字段（机制类·三答必填）：
  - ① 执行点问＝**判定腿零新造**＝内核闸恒等复用现势 `_auth_ok(authv, cfg)`（collector_proxy.py:2689/3011）＋插件闸退役＝零外部 harness、零新探测；
  - ② 状态持有问＝**零新盘上状态面**＝判定结果沿用既有内核闸的进程内当拍即用即弃＋既有 key 册 mtime 守卫缓存；归因行落既有内核审计面（rejects-<day>.jsonl）＝**禁第二本账**（QA-GA-1 沿册）；
  - ③ 失效归属问＝内核闸失效语义恒等沿用（fail-closed；册不可读＝拒发不拒启动）；本票新增面**零失效路径**（零码即零新故障面）＝如实登。
- 三域归属：运行时声明位（插件构面退役＋内核聚合腿改进程内直调）＋治理域（PRD 条文改写）；**零代码域新增**
- 威胁实例背书＝用户主理裁定原话（票源锚）＋裁决件 §一-1 双册分叉结构性必然直证
- 产品闸状态＝用户 L2 直拍面值即产品闸在场（「插件为什么关心 key？key 鉴权本来就是网关本体的职责」「后端的归后端，网关的归网关」）；零对外报文新增＝零对外词汇新增
- 产品符合性确认＝验收格全机械可判（D 系声明面直证＋F 系夹具沿既有册）；关键例子＝见 §③
- 灰度判据＝见 §④（票内声明字段·机械比对·不得现场裁量）
- 投递前对账槽行＝本票零引用 claim 登记表内主张（主张面全指裁决件在册裁定＋本仓现码现读＋起草轮实跑读数）＝槽行义务不适用＝如实申报沿 LLMCOCAP/REFWIRE/REGCONSUME 先例句式

## ① 目标（需求面值全誊·用户裁定原话照誊）

**「插件为什么关心 key？key 鉴权本来就是网关本体的职责」「后端的归后端，网关的归网关」**

1. **插件闸退役**＝内嵌形制下插件侧 `auth_key_middleware` 整挂退役（零豁免缝）；独立形制残壳 `main()` 加一行归因横幅（服务面不保留但代码缓拆另刀）；
2. **内核聚合腿改进程内免 key 直调**＝`_agg_credentials`/`_agg_plugin_ledger`/`plugin_agg_key_file`/`GATEWAY_RAW_KEYS` 三件套退役；内核以自身名义读插件申报 `source_face`（零凭证腿）；
3. **key_fp 记账身份源迁移**＝原插件闸 `_KEY_ATTR` 记账链改由本体闸承载或退役（行键闭集零扰动＝验收判据）；
4. **PRD 第 23 条整条改写**＝鉴权整体上移内核侧表述（docs/product-requirements.md:47）；第 59 条不动；
5. **测试连带滚值**＝parity 哈希钉滚值＋key 闸相关测试册随动（selftest_switchctrl S3 系「无 key 401」判据须随闸退役滚新或改写为内嵌形制语义）；
6. **插件册退役标注**＝data/comfy-split-leg/gateway_keys.json 数据面登记（删除与否候用户）；
7. **过渡件随动说明**＝管控页 key 校验按钮 admin.js、S6b 闭集钉在收归后的语义随动（校验对象随主册，或随施工一并调整）。

### 缺口盘点（裁决件 §二-§五实证表·本票修哪条）

| # | 缺口 | 本票处置 |
|---|---|---|
| G-1 | 双册分叉＝结构性必然故障源（机主 key 401、`.agg_key` 消失聚合面死锁） | **本票主修面**＝内核闸统一鉴权 |
| G-2 | 插件闸独立价值＝零（内嵌形制下与内核闸语义重复、冗余闸非防线是故障点） | **本票主修面**＝整挂退役 |
| G-3 | 聚合取数链「裸 key 命中插件册」自证式死结（`.agg_key` 不可恢复时内核对自己插件都无计可施） | **本票主修面**＝进程内免 key 直调 |
| G-4 | PRD 第 23 条与第 59 条文本矛盾（插件侧 key 闸 vs 内核负责 key 闸） | **本票主修面**＝第 23 条整条改写 |
| G-5 | 独立形制残壳（main()/TCPSite 8189）服务面已退役但代码未拆 | **本票登记级**＝横幅缓解（代码缓拆另刀） |

## ② 规格（声明闭集＝本票唯一可写面·写域级）

1. `gateway/plugins/comfy_split/comfy_gateway.py`（插件闸退役腿）
   - **移除** `auth_key_middleware` 函数定义（:4715-4761）与 `_build_app()` middlewares 注册序中的挂点（:6726）；middlewares 序余两枚（profile_refresh/door_routing）注册序零动（4-C g 序白纸在册）；
   - **保留** `_KEY_ATTR` 常量与 `_key_denial`/`_key_reject_row`（缓拆另刀；独立形制残壳缓拆期保留代码面）；
   - **增补** `main()` 段（:7158+）启动横幅一行＝归因「standalone form is legacy, key gate retired with consolidation」（裁决件 §六-1 缓解措施）；
   - **行键闭集零扰动**＝`_metering_submit_row`/`_metering_close_row` 两函数体哈希恒等（termdom 册 :3695-3698 现值 `4144bf13…`/`b840c89b…` 零滚）＝三处 `_KEY_ATTR` 消费点（:836/:4409/:6641）缺位语义零变（挂值缺位＝None＝行键缺位不猜沿制）；
   - **禁动面**：计量/审计行形制零改；`h_prompt`/`h_admin_switch`/`_registry_h_generate` 三 handler 体零触。
2. `gateway/collector_proxy.py`（内核聚合腿改进程内直调）
   - **移除** `_agg_plugin_ledger`（:1268-1289）与 `_agg_credentials`（:1292-1336）两函数定义（含 docstring 内 `GATEWAY_RAW_KEYS`/`plugin_agg_key_file` 字样随退役消解）；
   - **改写** `_aggregate_plugin_domains`（:1364-1417）：删 `cred = _agg_credentials(cfg)` 取数腿（:1381）；req headers 零凭证注入（:1396 `dict(cred)` 改 `{}` 或等价零凭证形制）；
   - **登记** config 键 `plugin_agg_key_file`（config.json:312）退役标注（数据面登记即可，删除与否候用户）；`GATEWAY_RAW_KEYS` env 注入面随 `_agg_credentials` 退役自然消解（零代码删除＝函数退役后无消费者）；
   - **禁动面**：内核闸 `_auth_ok(authv, cfg)`（:2689/:3011）零触；`_AUTH_ALLOW`/`_PROBE_ALLOW_ROUTES` 两闭集零扩；`key_identity` 族零改；门实体 `register_gate`/`door_hit` 零触；`_gate_dispatch`/`_gate_account` 零触（`key_identity(authv, cfg, client_ip(self))` 四枚调用点零滚＝selftest_proxy.py:2586 族针恒等判据）。
3. `gateway/plugins/comfy_split/keyauth.py`（插件侧 key 三件套）
   - **零改**＝函数体恒等保留（裁决件 §三-2 判：fp 律与册形制在收归后仍被 keybook_tool、聚合面历史逻辑消费；退役的只是「插件自持查集源」挂点＝挂点退役归 `auth_key_middleware` 移除腿，非本件函数退役）；
   - **登记** 插件册 `data/comfy-split-leg/gateway_keys.json`（6 枚 fp8，全为联调窗/配供 key）退役标注（数据面登记即可，删除与否候用户）。
4. `gateway/plugins/comfy_split/plugin_declaration.py`（RUNTIME_ENV 键评估）
   - **评估** `RUNTIME_ENV` 的 `GATEWAY_WORK` 键（:107）：裁决件 §三-1 判「收归后若插件侧不再自持 key 册，该键仅剩 profile 等消费面，可随票评估摘除」。**起草轮现读实证＝GATEWAY_WORK 消费面远超 key 册**＝env.work_dir()（env.py:100-103）为计量账（facade_task_metering.jsonl）/审计行（comfy-admin-audit.jsonl）/profile_events/三缓存根（cond_cache/ditout_cache/reflatent_cache）/bench_out/split_recipes 共同载体＝**本票判定不摘除**（摘除即断计量与审计落盘面＝违行键闭集零扰动）＝GATEWAY_WORK 键恒等保留。
5. `docs/product-requirements.md`（PRD 条文改写）
   - **改写** 第 23 条（:47）＝原「插件侧 key 闸：method×path 全矩阵 default-deny，域内 key 指纹账本为唯一凭证源」整条替换为＝「**生成域路由与鉴权分界**：`/comfy/*` 全矩阵请求由内核 key 闸统一鉴权（域内 key 指纹账本＝唯一凭证源，热改账本＝轮换/吊销数秒内生效）；插件不另设 key 闸。聚合取数＝内核进程内直调插件申报 source_face，不经鉴权面。」（裁决件 §五-2 建议口径照誊）；旁注记票号 `rev-TK-MAINT-KEYGATE-20261222-1`；
   - **禁动面**：第 59 条（:59）恒等零触（裁决件 §五-1 判：它是终局语义，收归后条文与实现恒等）。
6. `tests/selftest_switchctrl.py`（S3 系「无 key 401」判据随动）
   - **改写** S3a（:218-227）与 S3h（:292-293）＝原「无 key POST admin → 401 byte-identical with submit face」/「GET /comfy/admin 无 key → 401」判据随插件闸退役滚新：内嵌形制下 `/comfy/*` 鉴权归内核闸，插件进程内 `handle_request` 零闸语义＝无 key 调用不再 401 而是直通到 handler（或路由错误）；新判据面值候工程师席勘细面（如「无 key → 200/400/404 具名，零 401」）；
   - **随动** S3e 审计行 `key_fp` 判据（:266-272）＝原取插件闸挂值 `fp = cg._keyauth.fp_of(key_raw)`；收归后 `key_fp` 源改内核闸承载或退役（缺位不猜）＝判据随动；
   - **禁动面**：S1/S2/S4/S5/S6 其余格零触；夹具形制零改（start_runtime 装载面拉起沿册）。
7. `tests/selftest_comfy_split_parity.py`（parity 哈希钉滚值）
   - **随动** PINNED 册 `keyauth.py`（:285）哈希钉＝原值 `e5e7468c…` 随施工后现值现算滚更（本票合法改码＝载荷后现值现算滚更＝沿先例口径）；
   - **随动** PINNED 册 `comfy_gateway.py`（:520）哈希钉＝原值 `9af97f36…` 同上；
   - **随动** PINNED 册 `plugin_declaration.py`（:202）哈希钉＝若 §②-4 评估动及该件则随滚；本票判定 GATEWAY_WORK 不摘除则该钉零触；
   - **禁动面**：其余 PINNED 枚零触；P0/P2/P3 其余判据零改。
8. `tests/selftest_termdom_rename.py`（T5 auth 零扰动格随动）
   - **随动** T5 格（:540-545）＝原「无 key GET /comfy/status → 401 key_unset」判据随插件闸退役滚新（同 S3a 口径）；
   - **随动** t27_visquery_face 夹具（:3483-3487）＝若 S3 系判据滚新涉及夹具 key 册写面则随动；本票判定夹具形制零改则该段零触；
   - **禁动面**：`_metering_submit_row`/`_metering_close_row` 函数体哈希钉（:3695-3698）恒等零滚（行键闭集零扰动判据对面）；其余格零触。
9. `tests/selftest_facade_route_arm.py`（F4 auth 零扰动格随动）
   - **随动** F4 格（:148-158）＝原「无 key GET /view/<pid> → 401 key_unset」判据随插件闸退役滚新（同 S3a 口径）；
   - **禁动面**：F1/F2/F3 其余格零触；夹具形制零改。
10. `tests/selftest_registry_consume.py`（R4a no-key 格随动）
    - **随动** R4a 格（:474-481）＝原「无 key POST /comfy/generate → 401 key_unset」判据随插件闸退役滚新（同 S3a 口径）；
    - **禁动面**：R4b/R4c 其余格零触；夹具形制零改。
11. `tests/selftest_consume_legs.py`（C8 零回改钉滚值）
    - **随动** ZERO_TOUCH 册 `gateway/collector_proxy.py` 钉（:145）＝原值 `37d9dc50…/3376` 随施工后现值现算滚更（本票合法改码＝载荷后现值现算滚更＝沿 GWFACADE/BRIDGECID 随修注同款形制）；
    - **禁动面**：其余四枚钉（gate_registry/plugin_registry/hook_registry/observability_container）恒等零触。
12. `gateway/plugins/comfy_split/admin/admin.js`＋`admin.html`（过渡件随动）
    - **登记** 管控页 key 校验按钮（admin.js:44-74 rev-AGGKEY 过渡件）＝收归后校验对象随主册（原校验 `/comfy/ports` 带 key 验插件册，收归后 `/comfy/*` 鉴权归内核闸＝校验语义随动）；或随施工一并调整（候工程师席勘细面：保留按钮改校验内核册，或退役按钮零校验）；
    - **登记** S6b 闭集钉（selftest_switchctrl.py:403-413）＝原 fetch 调用位闭集 `admin/split-switch`（POST）+ `/comfy/ports`（GET）；收归后 `/comfy/ports` 仍属内核闸内 GET 面（零改）；若校验按钮退役则该钉随动。
13. `.collab/tickets/`＝本票票面（已落件）；`.collab/returns/engineer/`＝施工回执落位；`.scratch/TK-MAINT-KEYGATE-20261222-1/`＝取证目录。

**禁动面（零触碰清单）**：
- `gateway/keyauth.py`（内核件·fp 律与册形制零改＝keybook_tool/聚合面历史逻辑消费面）；
- `gateway/ledger_watchdog.py`/`gateway/gate_registry.py`/`gateway/plugin_registry.py`/`gateway/plugin_bootstrap.py`（零触）；
- `gateway/collector_proxy.py` 内核闸族（`_auth_ok`/`key_identity`/`_AUTH_ALLOW`/`_PROBE_ALLOW_ROUTES` 零改）；
- `gateway/plugins/comfy_split/keyauth.py`（插件件函数体恒等保留＝裁决件 §三-2）；
- `gateway/plugins/comfy_split/env.py`/`profile.py`/`split_rules.py` 等其余插件叶（零触）；
- `GATEWAY_WORK` env 键（§②-4 判定不摘除＝计量/审计/缓存共同载体）；
- 现网进程零触（**禁杀禁启禁重启**；重启网关窗归用户排＝生产环境动作）；
- 链上史件零回改、账本零手写、DECISIONS 前文零改写（append-only）；
- `data/comfy-split-leg/gateway_keys.json`/`config.json` 数据面零删（登记即可，删除候用户）；
- `C:\Work\ComfyUI-cu130\**`（仓外件·零改）。

## ③ 验收标准（全部机械可判·QA 独立跑·D 系声明面直证）

- **D-1 插件闸退役在位**：`gateway/plugins/comfy_split/comfy_gateway.py` 现读 `def auth_key_middleware` 零命中（`grep -c` == 0）＋`_build_app()` middlewares 注册序零 `auth_key_middleware` 字样；
- **D-2 横幅归因在位**：同件 `main()` 段现读含「standalone form is legacy, key gate retired with consolidation」字面（`grep -c` ≥ 1）；
- **D-3 聚合腿零凭证直证**：`gateway/collector_proxy.py` 现读 `def _agg_plugin_ledger`/`def _agg_credentials` 零命中＋`_aggregate_plugin_domains` 内 `cred = _agg_credentials(cfg)` 零命中；
- **D-4 PRD 条文改写在位**：`docs/product-requirements.md:47` 现读含「生成域路由与鉴权分界」字样＋「插件不另设 key 闸」字样＋旁注票号 `rev-TK-MAINT-KEYGATE-20261222-1`；第 59 条（:59）恒等零触（`git diff` 零命中 :59 行）；
- **D-5 行键闭集零扰动（主格）**：`gateway/plugins/comfy_split/comfy_gateway.py` 函数体哈希恒等两枚点名（`_metering_submit_row`/`_metering_close_row`＝termdom 册 :3695-3698 现值 `4144bf13…`/`b840c89b…` 零滚）＝三处 `_KEY_ATTR` 消费点（:836/:4409/:6641）缺位语义零变；
- **D-6 测试全绿**：`tests/selftest_switchctrl.py`/`tests/selftest_comfy_split_parity.py`/`tests/selftest_termdom_rename.py`/`tests/selftest_facade_route_arm.py`/`tests/selftest_registry_consume.py`/`tests/selftest_consume_legs.py` 六册独立复跑全绿＋随动格（S3a/S3h/S3e/T5/F4/R4a/PINNED 滚值/C8 钉滚值）面值与施工后码面一致；
- **D-7 现网零扰动（QA 验收当拍现读）**：watchdog pid 恒等＋五业务端口（8080/8787/1101/2001/3001）pid 恒等＋`nvidia-smi --query-compute-apps` 在场集与票头起草轮读数对拍不增业务进程（换码装载＝四段部署另闸＝本票只落声明不现效）；
- **F-1 内嵌形制验收**：带主册机主 key（fp 514c6a7e）GET `http://127.0.0.1:8080/comfy/ports` → 200 JSON（内核闸统一鉴权生效）；无 key 同径 → 401 `_AUTH_401_BODY` 字节对等（内核闸 fail-closed 恒等）；
- **F-2 聚合面验收**：GET `http://127.0.0.1:8080/gateway/status` → 200 JSON envelope，`domains` 内 comfy 域两节出 JSON 非 `error`（免 key 直调生效＝裁决件 §四判据直证）；
- **G-4 硬门**：全程零真网进程操作＝零 `taskkill`／零杀 pid／零启现网 bat／零重启宿主／`nvidia-smi` 只 `--query-*` 子命令零写参；`config.json` 改动**零触现网生效面**（运行时重读仅影响聚合腿语义＝D-3 已钉函数退役）。

## ④ 灰度判据（票内声明字段·机械比对·不得现场裁量）

- 载体＝**无流量开关**（零新开关面）＝灰度载体＝**换码装载时点本身**（四段部署流程＋人类闸沿册＝L2 用户专属）；
- **GR-1 放行向**＝合规请求（带主册机主 key）`/comfy/*` 全矩阵放行，响应字节与改动前对拍恒等＝零扰动（内核闸语义恒等沿用）；
- **GR-2 拒启向**＝违规请求（无 key/错 key）`/comfy/*` 全矩阵拒发＋恰一行具名归因（内核 rejects-<day>.jsonl 在册）＋响应 `_AUTH_401_BODY` 字节对等（恒等沿用）；
- **GR-3 聚合面向**＝内核聚合腿进程内直调插件 `source_face`，零凭证注入，comfy 域两节出 JSON 非 `error`（裁决件 §四判据直证）；
- GR-1/GR-2/GR-3 的机械判据面＝既有夹具 F 系（`tests/selftest_gateway_status.py`/`tests/selftest_consume_legs.py` 等沿 GWFACADE 先例）＝**本票零新夹具**，只验其恒绿或随动滚值；
- **重启网关窗归用户排**＝生产环境动作（票面白纸：本票零现网动作，换码装载另票闸）。

## ⑤ 边界约束

- **判定码零新造白纸**＝本律执行主体已由用户 2026-12-22 裁为「内核统一鉴权，插件零闸」（票源锚原话）＝本轮系同一律的判据补充非新落点；
- **不禁面白字点名**＝独立形制残壳 `main()`/TCPSite 8189 保留代码面缓拆另刀（裁决件 §三-2 判）；`keyauth.py` 插件件函数体恒等保留（fp 律/册形制消费面）；
- **处置三禁沿册**＝不自动挪卡、不扩告警面（零新告警通道零 monitor 面）、不杀在场者；
- **残余面如实登**＝①独立形制残壳（main()/TCPSite）服务面已退役但代码未拆＝登记级（横幅缓解，裁决件 §六-1）；②插件册 `gateway_keys.json` 6 枚 key 退役标注（数据面登记，删除候用户）；③管控页 key 校验按钮过渡件随动（裁决件 §六-5：双册既亡，止血件不留＝候工程师席勘细面或退役或改校验内核册）；
- **登记面判断白纸**＝不入 `gateway_safety_lines.yaml`（该单头注纪律 2 要求 docs 裁决先行，而 `docs/architecture/**` 本仓不存在＝起草轮 `ls` 实证＝入则断锚；且本律零数值）；规范真源＝PRD 第 23/59 条；
- **与既有闸三层分账**＝内核闸（鉴权层·现效恒等沿用）／插件闸（退役层·本轮退役）／看护闸（拉起层·零触）＝互不替＝收口话术禁「本律替代顺延闸」；
- **与 `launch_flags_mirror` 零交集**＝`config.json`:279-301 现值为性能/显存旗标面＝与鉴权无关＝零触；
- **回退判据**＝本变更无生产数据迁移，回退＝代码 revert（`git revert` 本票 commit 链）；但须注明重启网关窗归用户排（生产环境动作）；
- **开工前置**＝在途过渡件 admin.js/admin.html/selftest_switchctrl.py S6b 未提交改动（起草轮 `git status` 现读）＝开工前候主理人处置（提交或 stash）＝避免与本票写域冲突；
- 回执落 `.collab/returns/engineer/`；完工 commit 前缀〔KEYGATE〕；MANIFEST 版本针随滚；换码上线＝四段部署流程沿册＝部署动作独立票闸；**无开闸动作**；push 冻结沿主理。

## 租约段（票内·经架构签注由 B2 lease-issuer 实例化·本 draft 未实例化）

- path_globs（engineer 臂）：`gateway/plugins/comfy_split/comfy_gateway.py`、`gateway/collector_proxy.py`、`docs/product-requirements.md`、`tests/selftest_switchctrl.py`、`tests/selftest_comfy_split_parity.py`、`tests/selftest_termdom_rename.py`、`tests/selftest_facade_route_arm.py`、`tests/selftest_registry_consume.py`、`tests/selftest_consume_legs.py`、`.collab/returns/engineer/`、`.scratch/TK-MAINT-KEYGATE-20261222-1/**`
- path_globs（architect 臂）：`.collab/tickets/TK-MAINT-KEYGATE-20261222-1-key-gate-consolidation.md`（已落件·零改）
- deny_globs：`gateway/keyauth.py`、`gateway/ledger_watchdog.py`、`gateway/gate_registry.py`、`gateway/plugin_registry.py`、`gateway/plugin_bootstrap.py`、`gateway/plugins/comfy_split/keyauth.py`、`gateway/plugins/comfy_split/env.py`、`gateway/plugins/comfy_split/profile.py`、`gateway/plugins/comfy_split/split_rules.py`、`data/**`、`monitor/**`、`config.json.example`、`C:\Work\ComfyUI-cu130\**`（仓外）、现网进程零触
- 席位 ID／票 ID／哈希：由状态机签发，非人工填写

## 状态机与串行闸注

- 前置＝零互斥（本票与 CARDMUTEX/LLMCOCAP 等票零触码面交集）；
- 在途对位（起草轮现读）＝`.collab/decisions/DECISIONS.md` 无在途写票＝本票独占写窗；再现同件票＝天然互斥＝放行前核对义务沿册；
- 现网双 watchdog 进程在岗（起草轮实测 8787/1101/2001/3001 全绿）＝本票**零现网动作**故不涉及换码窗。

## 候裁单列（零枚·呈裁不自拍·裁决件已定调）

零枚（本票为独立治理票，裁决件已定调方向，用户主理裁定明确）。

## 风险登记入票

1. **key_fp 审计行迁移风险**＝原插件闸 `_KEY_ATTR` 记账链改由内核闸承载或退役；行键闭集零扰动＝验收判据（§③ D-5）；
2. **测试滚值清单风险**＝selftest_switchctrl S3 系「无 key 401」判据须随闸退役滚新或改写为内嵌形制语义（§② 规格 6）；selftest_termdom_rename T5/selftest_facade_route_arm F4/selftest_registry_consume R4a 同口径随动（§② 规格 8-10）；parity 哈希钉随件滚值（§② 规格 7）；consume_legs C8 钉滚值（§② 规格 11）；
3. **独立形制残壳真空风险**＝main()/TCPSite 8189 服务面已退役但代码未拆；缓解＝横幅归因（§② 规格 1）；代码缓拆另刀（裁决件 §三-2）；
4. **过渡件随动风险**＝管控页 key 校验按钮 admin.js、S6b 闭集钉在收归后的语义随动（§② 规格 12）；候工程师席勘细面或退役或改校验内核册；
5. **开工前置风险**＝在途过渡件 admin.js/admin.html/selftest_switchctrl.py S6b 未提交改动（§⑤）＝开工前候主理人处置。

（维护票 draft·完·候票前复核＋租约候主理排程）