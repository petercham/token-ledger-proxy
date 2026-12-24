# TK-FEAT-REGISTRY-SYNC-20261225-1 · 注册表同步接口（C 网关 8080 对外暴露 B 注册表同步受理面）

> 订正 v2（2026-12-25，闭审计必补①②）：① client_ip 注入通道定稿——`_runtime_fixed_async`（split_gateway.py:7414-7417）构 `make_mocked_request` 后挂 `mr["client_ip"] = req.get("client_ip")`，handler 取 `request.get("client_ip")` 缺位 fail-closed；§②-1 合取段区分内核 req 字典与 handler 层 aiohttp request 两载体，`face_of` 直调禁令落笔，S3 夹具改经 `handle_request` 带 `client_ip` 注入形制。② 申报顶层闭集扩 `sync_caller_ips`：声明闭集增 `plugin_declaration.py`（`DECLARATION_ATTACHMENTS` 扩目＋`check_shape` 精确 IPv4 形状臂），租约 path_globs 增该文件，§③ 增 `selftest_plugin_registry.py` G-C2 双 PASS 验收格。建议补 5 项（V-7 双面核、校验序勘正、同步臂重读收口、fp_of 异常兜底 null、V-2 活体格前置声明）一并闭合。原位订正，版本轨迹保留。
状态：draft（架构席起草，待主理放行）

## 票头（登记区）

- 票 ID：`TK-FEAT-REGISTRY-SYNC-20261225-1`
- 票型：开发
- 起草席位／修票权席位：架构席
- 开端读数：ANCHOR＝`e8f6e5b`（起草当拍 `git log --oneline -1` 实跑）
- 需求权威源：`.collab/product/2026-12-25-REGISTRY-SYNC-需求解析-v1.md`（13143 字节，78 行）
- 设计真源：`.collab/architect/设计-注册表同步接口-20261225.md`（O-1~O-6 裁定＋接口契约＋边界约束）
- 前置票：无（读腿 `registry_face.invalidate()`／`registry_load()` 已在岗，REGCONSUME 收口在册；
  控制链形制 SWITCHCTRL 收口在册；插件闸退役 KEYGATE 收口在册）
- 候裁点：**无**——O-1~O-6 全部由架构席收敛落值（设计件第九节汇总），均有现网定谳支撑，不列候决策者
- 候处置完成条件：无。
- 止痛归因声明：不适用。
- 回执收口并笔：不适用（起草席无放行登记字段）。
- 放行登记落位：票面尾段 append。
- 三问可答字段（机制类·三答必填）：
  ① 执行点问＝C 网关 8080 内核进程内 handler 门分发 → 分段插件 `split_gateway.handle_request`
     → `h_admin_registry_sync`；无平台外 harness、无新监听套接字、无后台任务（作废＋重读在请求内同步完成）；
  ② 状态持有问＝仓内只持进程内单值 `_SYNC_HIGHEST_VERSION`（单调守卫 best-effort 层，重启复位）
     ＋申报段 `sync_caller_ips`（IP 名单，非注册数据）；跨会话真状态全在实例侧注册表文件，
     守卫缓存沿读腿既有机制＝不转存硬闸的状态面零变；
  ③ 失效归属问＝接口受理/拒放/重读失败均具名回执（400/403/409/`reload` 态），失效可修面在
     本仓工程师（路由/形制/审计）与 A 侧（版本生成/落位通道/重发责任）分立归属。
- 三域归属：仓机制层。
- 威胁实例背书：不适用（非威胁前提立项）。
- 产品闸状态：已过产品闸＝需求解析件 v1（V-1~V-8 验收标准在册）。
- 产品符合性确认：票内可测验收③节（V-1~V-8 具名引用＋设计裁定落点）；关键例子＝
  V-3「A 下达同步指令后，C 侧注册面反映更新——新注册名可提交、被摘名具名拒放、查询面回显更新，
  零重启、零换码」。
- 前端三闸输入声明＝不适用（本票零前端面；管控页资产 `admin/` 零改）。

## 票体四字段（自包含）

### ① 目标

C 网关 8080 对外暴露唯一新路由 `POST /comfy/admin/registry-sync`：全域算力池网关（A 侧）
在更新 B 注册表（实例侧 RoundAbout `models.yaml ∪ models.local.yaml`）之后，逐台向终端 C 下达
同步指令（版本标识＋目标实例范围），C 受理后作废注册表守卫缓存、强制重读申报路径指向的注册表文件、
以回执确认重读结果（ok／last-good 保旧／不可用）。接口是同步指令受理腿，不是注册表管理腿：
**不携带注册表内容、不写注册表文件、不代管内容**（AC-3 不转存／只读不写定谳零触）。
鉴权两层：内核 key 闸（唯一真源，顶闸）＋ handler 内 NASGateway UA ∧ 申报 IP 名单合取硬门。

### ② 规格

**声明闭集＝本票唯一可写面（六枚）**：

1. `gateway/plugins/comfy_split/split_gateway.py`
   - 新增 handler `h_admin_registry_sync(request)`，在 `_build_app()` 路由册 `app.router.add_post(
     "/comfy/admin/registry-sync", h_admin_registry_sync)` 紧邻 `POST /comfy/admin/split-switch`
     注册一行；其余路由注册零动。
   - 请求体闭集 `{"registry_version": 非空字符串（≤256 字符）, "instances": 非空字符串数组}`：
     非 JSON／缺键／错型／空串／空数组／多余键 → 400 具名 `bad_sync_body`（`type: "shape_error"`，
     沿 `bad_switch_body` 形制）；体中出现注册表数据键（`models`／`workflow`／`bindings`／
     `params`／`entries`）→ 400 具名 `content_not_accepted`；实例名不在申报 `registry_paths` 名册内
     → 400 具名 `unknown_instance`。400 臂不触读腿、不落同步审计行。
   - **client_ip 注入通道（订正 v2 必补①，定稿）**：内核 `req` 字典键 `client_ip`
     （`collector_proxy.py:2379-2381`，`client_ip(self)` 单点 `::ffff:` 归一）与 handler 层
     aiohttp `request` 对象是**两层不同载体**——`_runtime_fixed_async`（`split_gateway.py:7414-7417`）
     构 `make_mocked_request` 只喂 `method/path/headers/payload/app/loop` 六项，`mr` 上无
     `client_ip`、无 `remote` 挂值。施工须在 `make_mocked_request(...)` 之后、`_handle` 之前
     增一行挂值：`mr["client_ip"] = req.get("client_ip")`（`req` 缺键挂 `None`）；handler 内取
     `request.get("client_ip")`。**禁止 `remote=` 形制**：实证 aiohttp 3.13.3
     `make_mocked_request` 签名无 `remote` 关键字（传参抛 `TypeError`）。**缺位 fail-closed**：
     `request.get("client_ip")` 为 `None`／非字符串 → 合取恒拒 403；**禁止**取
     `X-Forwarded-For` 兜底（客户端自报面，与内核单点可信律冲突）。注入行在 `split_gateway.py`
     内、写域已含。
   - UA∧IP 合取硬门（校验序第 3 步，体形制与名册之后、版本比对之前）：`User-Agent` 以
     `NASGateway/` 开头 **且** 经上述注入通道取到的 `request.get("client_ip")` ∈ 申报段
     `sync_caller_ips` 精确 IPv4 名单 → 通过；任一不合 → 403 具名 `caller_not_pool_gateway`
     （`type: "forbidden"`），落同步审计行。`sync_caller_ips` 缺位／空数组／非数组 → fail-closed
     恒拒 403（一行归因 print-once）。
     **禁止**在 handler 内复用内核 `key_snapshot_source_ips`（两本账分立，见设计 §5.1）；
     **禁止**直接调 `keyauth.face_of(ua, ip, cfg)`（其 `cfg.get("key_snapshot_source_ips")`
     读内核 cfg 对象、插件侧无此对象，且 `face_of` 为 ATTRIBUTION ONLY——合取须自写同形制判定，
     不得构造伪 cfg 绕行）；**禁止**插件侧 key 册查集/二次 key 闸（KEYGATE 定谳）。
   - 版本单调守卫：模块级 `_SYNC_HIGHEST_VERSION`（初始 `None`，进程内内存态）。请求版本
     **低于**最高版 → 409 具名 `stale_version`（`type: "conflict"`），不触读腿、不作废缓存；
     **等于**最高版 → 200 幂等臂（`applied: false`，不作废缓存、不重读文件、只
     `registry_load()` 命中缓存回执，不落同步审计行）；**高于**（或最高版为 `None`）→ 同步臂：
     `_registry_face.invalidate()` → 同步 `_registry_face.registry_load()` 强制重读 → 按结果定回执
     → 审计行先落、后回包 → 更新 `_SYNC_HIGHEST_VERSION`。版本比较为字符串词典序（Unicode 码点序），
     不解析内部结构；生成方与单调保证责任归 A 侧。
     **重读耗时收口（订正 v2 建议补 3）**：单次重读为同步 IO，沿 `h_admin_switch` 同步 `open`
     先例在 handler 内直调，零后台任务、零超时处置——读腿 `(mtime_ns,size)` 守卫命中零开零解析、
     换代至多三实例文件解析，秒级内完成；不发明超时/异步腿。
   - 回包形制（200）：`{"ok": true, "registry_version": <回显>, "applied": true|false,
     "reload": "ok"|"last_good_kept"|"unavailable", "detail": <具名拒因或空串>,
     "instances": <请求原序回显>, "names": <生效面注册名并集排序（仅 ok/last_good_kept）或 []>,
     "effective_by_s": 0}`。`reload` 判定：state 非空且 `why` 为空 → `"ok"`；state 非空且
     `why` 含 `last-good` → `"last_good_kept"`；state 为空 → `"unavailable"`；`detail` 载读腿
     `why`（截 240 字）。`names` 只回显注册名字符串清单，零条目内容回显。
   - 审计行：受理（200 同步臂）与拒放（403／409）各落 `out_dir/comfy-admin-audit.jsonl` 一行，
     沿 `_admin_audit_row` 五键形制 `{"ts", "key_fp", "object", "old", "new"}` 零改：`object:
     "registry_sync"`，`old: <上轮最高版或 null>`，`new: <受理版本或拒绝版本>`；`key_fp` 由
     请求头 `x-api-key`／`Authorization` 经 `_keyauth.fp_of` 现算（头缺位 → `null`，**不得依赖
     `_KEY_ATTR` 挂值**——runtime 形制缺位为 None）；**`fp_of` 现算异常亦 → `null`（订正 v2
     建议补 4）**——`fp_of` 裸 `encode()` 对非 ASCII 头值抛错，须 `try` 兜底，头缺位／非字符串／
     抛错一律 `null`，审计行照落（fail-open，不拦控制动作）。审计写炸 fail-open 壳沿
     `_admin_audit_row` 先例（最高版照更新）。
   - stdout 归因行：受理一行（版本／重读态／fp），沿 `h_admin_switch` 先例；坏形重读沿读腿
     print-once 归因。
   - **禁止**：写/改/删除任何注册表文件；保存/镜像/转存注册表内容进任何 yaml/json 册；
     直接清 `_REG_FACE`／`_TPL_CACHE`（guard 键自愈）；起后台任务/轮询；拉取/回推/重试；
     引用内核 config；新增监听套接字。
2. `gateway/plugins/comfy_split/plugin_declaration.json`
   - 顶层新增段 `"sync_caller_ips": ["<NAS 算力池网关源 IPv4>"]`（非空字符串数组，精确 IPv4）。
     仅新增本段，其余段零动（`registry_paths`／`business_gate`／`split_switch` 等零改）。
   - 新增加载腿在 `split_gateway.py` 内（`(mtime_ns,size)` 守卫缓存，独立模块级变量
     `_SYNC_CALLER_IPS_CACHE`，沿 `_split_switch_face` 形制，命中零开零解析、热改 ≤5s 生效）。
3. `gateway/plugins/comfy_split/plugin_declaration.py`（订正 v2 必补②）
   - `DECLARATION_ATTACHMENTS`（:71-78）增 `"sync_caller_ips"`——新顶层键不扩目则
     `check_shape` :139-142 顶层野键闸报错，现网申报双 PASS 必红。扩目按 `registry_paths`／
     `split_switch` 同形制附挂节先例（内核 `plugin_registry.validate` 零顶层野键闸零触）。
   - `check_shape` 增形状臂：节在场应**非空字符串数组**，逐元素应精确 IPv4 形制（字符串、非空、
     点分四段数值 0-255、禁 CIDR `/`、禁通配；可用 `ipaddress.ip_address` 判 IPv4 且须先守
     `isinstance(x, str)`）；节缺位＝缺省态合法（消费腿 fail-closed 恒拒，缺位不猜）。
4. `tests/selftest_registry_sync.py`（新套）
   - S1 接口存在性：`start_runtime` 后 `POST /comfy/admin/registry-sync` 经 `handle_request`
     可达（200/400/403/409 之一，零 502/404）；GET 同路径 → 405 折形制 `http_error_405`。
   - S2 体形制：空体/非 JSON/缺键/错型/空串/空数组/多余键 → 400 `bad_sync_body`；
     含 `models` 等注册表数据键 → 400 `content_not_accepted`；未知实例名 → 400 `unknown_instance`。
   - S3 鉴权面（进程内零闸语义下测 handler 层合取，内核顶闸 401 由 §③ V-2 活体格直证）：
     **夹具注入形制（订正 v2 必补①）**——夹具一律经 `handle_request(req)` 带 `req["client_ip"]`
     注入（与 `_gate_dispatch` 透传同源），经 `_runtime_fixed_async` 的 `mr["client_ip"]`
     挂值到达 handler；**禁止**直调 handler 绕过注入（直调测不到注入通道）；`req` 缺
     `client_ip` 键 → handler 取 `request.get("client_ip")` 缺位恒 403（fail-closed 格）。
     UA 不合/IP 不合/IP 名单缺位/缺 `client_ip` 键 → 403 `caller_not_pool_gateway`；
     UA∧IP 全合 → 不落 403。
   - S4 同步生效：夹具注册表文件改动（增名）→ 下达同步指令 → 回包 `reload: "ok"`、`names`
     含新名；`resolve_entry` 新名命中（零重启、零手动 invalidate 之外的缓存操作）。
     **夹具纪律（订正 v2 建议补 5）**：夹具外手动 `invalidate()` 禁止——同步臂 handler 内
     `invalidate()` 为合法动作，夹具不得在 handler 之外另行作废缓存，否则 S4 读数无法区分
     handler 内作废与夹具外作废。
   - S5 回执与失败态：坏形文件 → `reload: "last_good_kept"`＋具名 `detail`；申报缺位 →
     `reload: "unavailable"`＋`detail: "registry_path_unset"`；不谎报 `ok`。
   - S6 幂等与单调：同版本重复 3 次 → 终态一致、`applied: false`、审计行只落 1 行；
     旧版本 → 409 `stale_version` 且不作废缓存（重读计数不变）。
   - S7 审计行：受理/403/409 各一行五键形制；400 体形制拒不落行；`object == "registry_sync"`。
   - S8 不转存：请求带内容键被拒（S2 覆盖）＋接口零写注册表文件（文件 mtime/size 同步前后不变）。
5. `tests/selftest_termdom_rename.py`
   - 路由册静态闭集钉随滚（在册枚数 +1，含 `POST /comfy/admin/registry-sync`；现算基线，
     相对式＋1 成立为准，面值差以回执注记消解——沿 REGCONSUME 勘正注记先例）。
6. `tests/selftest_registry_consume.py`
   - 随滚钉：同步受理后读腿守卫换代（`registry_load()` guard 变更）直证一格；
     既有 R1~R10 臂零回改。

**禁动面（零触碰清单）**：`gateway/collector_proxy.py`、`gateway/keyauth.py`、
`gateway/gate_registry.py`、`gateway/plugin_bootstrap.py`、`gateway/plugin_registry.py`、
`gateway/hook_registry.py`（内核本体零改）；`gateway/plugins/comfy_split/registry_face.py`
（读腿零改）；`gateway/plugins/comfy_split/admin/`（管控页资产）；任何注册表文件
（`models.yaml`／`models.local.yaml`／`device_weights.yaml`）；`docs/**`；`config.json`；
`gateway/plugins/comfy_split/split_rules.py`。

### ③ 验收标准（全部机械可判）

- `python tests/selftest_registry_sync.py` 退出 0 全绿（S1~S8 全格，含 S3 注入形制夹具）；
- `python tests/selftest_termdom_rename.py` 全绿且路由册钉相对式＋1 成立；
- `python tests/selftest_registry_consume.py` 全绿（既有臂零回改＋随滚钉绿）；
- `python tests/selftest_switchctrl.py` 全绿（控制链形制零回归，含审计行五键钉）；
- `python tests/selftest_comfy_split_parity.py` 全绿（AC-5 整图路零回归面）；
- `python tests/selftest_plugin_registry.py` 全绿，含 G-C2（:373-381 内核 `validate` 与插件
  `check_shape` 对现网申报双 PASS）随滚绿——`sync_caller_ips` 扩目＋形状臂未闭合则本格必红；
- **V-2 活体格**：8080 活体进程上 `POST /comfy/admin/registry-sync` 无 key／错 key → 401
  （`_AUTH_401_BODY` 字节零动，`rejects-<day>.jsonl` 落一行）；带有效域内 key 但 UA/IP 不合 →
  403 `caller_not_pool_gateway`；UA∧IP 全合且带 key → 200/409（非 401/403）。
  **活体格前置（订正 v2 建议补 5）**：UA∧IP 全合正例须在申报段 `sync_caller_ips` 已填
  NAS 源 IP 后才有确定读数——申报段缺位时合取 fail-closed 恒 403，正例测不到；前置动作属
  部署侧工序（挂账②凭证/落位工序的活体前置），放行前在 §③ 声明；缺位时活体格只判
  401/403 臂、正例挂账待部署前置闭合。
- **V-3 活体格**：活体进程上注册表文件增名 → 下达同步指令 → 回包 `reload: "ok"` 且 `names`
  含新名 → 下一提交新名可受理、被摘名 `not_in_registry` 具名拒放、查询面回显更新；
  全程 8080 pid 零变、零换码。
- **V-7 硬闸（双面核，订正 v2 建议补 1）**：`git grep -l -E '"?(workflow_template|node_id_path|bindings)"?' -- '*.yaml' '*.json'
  ':!gateway/plugins/comfy_split/plugin_declaration.json'` 对注册数据字段零命中（AC-3 口径随码细化具名入回执）；
  同步前后注册表文件 `mtime_ns`/`size` 零变（S8 直证）。**静态册 grep 只覆盖 `*.yaml`/`*.json`
  册，不覆盖 handler 运行时落盘与 `*.py` 代码面——双面核须并判：** 运行时零落盘由 S8
  mtime/size 直证＋代码面 grep（handler 内零 `open(...,'w')` 指向注册表文件、零
  `json.dump` 写入注册数据册）双面齐备才判 V-7 通过。
- **V-8 直证**：`comfy-admin-audit.jsonl` 中 `object == "registry_sync"` 行五键齐备
  （`set(row) == {"ts", "key_fp", "object", "old", "new"}`），受理/403/409 各落一行。
- **V-6 零冲突**：基线六册只增不减（parity／registry_consume／switchctrl／termdom 随滚值／
  monitor／obs）＋既有整图提交活体冒烟一轮零变（沿 AC-5 口径）。
- **V-5 计数直证**：同版本重复 N 次后 `comfy-admin-audit.jsonl` 中该版本审计行恰 1 行；
  `registry_load()` 重读计数（夹具内计数器）单次同步臂恰 1 次、幂等臂 0 次。
- 回执落 `.collab/returns/`；完工 commit 前缀〔REGISTRY-SYNC〕。

### ④ 边界约束

- 施工前置：无（读腿/控制链/闸退役均已收口）；与同文件写域（`split_gateway.py`）并行票串行闸
  沿主理排程——施工当拍现读确认无并行写域冲突。
- 划界白纸：C 只接收同步指令触发刷新，不代管内容（设计 §1.3 表格为硬边界）；
  接口不携带注册表内容（O-1）、不写注册表文件、不转存、不校验内容质量。
- 挂账（本票不解，见设计 §7.2）：①终端本地注册表落位通道；②A 侧凭证下发工序；
  ③A 侧对账与重发策略；④跨重启单调守卫持久化；⑤`key_snapshot_source_ips` 与
  `sync_caller_ips` 双账同步。挂账未解时接口如实回执，不掩盖缺口。
- 灰度判据（设计 §6.3）：步 1 试点 C `reload: "ok"` 占比 100% 且 403/409 可逐条归因；
  步 2 全域未达终端 5 分钟内归零；回滚判据＝任一终端同步受理后注册面比热读前更旧。
  判据读取＝票内声明字段，机械比对，无现场裁量。
- 同源引用纪律：V-1~V-8 真源＝需求解析件；O-1~O-6 裁定真源＝设计件；本票只指不复写。
- 换码上线＝四段部署流程沿册＝部署动作独立票闸；本票施工不含部署。

## 租约段（票内·经架构签注由 B2 lease-issuer 实例化）

- path_globs：`gateway/plugins/comfy_split/split_gateway.py`、
  `gateway/plugins/comfy_split/plugin_declaration.json`、
  `gateway/plugins/comfy_split/plugin_declaration.py`（订正 v2 必补② 扩目：`DECLARATION_ATTACHMENTS`
  增 `sync_caller_ips`＋`check_shape` 精确 IPv4 形状臂）、
  `tests/selftest_registry_sync.py`、`tests/selftest_termdom_rename.py`、
  `tests/selftest_registry_consume.py`、`tests/selftest_plugin_registry.py`（G-C2 双 PASS
  验收格随滚）
- deny_globs：`gateway/collector_proxy.py`、`gateway/keyauth.py`、`gateway/gate_registry.py`、
  `gateway/plugin_bootstrap.py`、`gateway/plugin_registry.py`、`gateway/hook_registry.py`、
  `gateway/plugins/comfy_split/registry_face.py`、`gateway/plugins/comfy_split/admin/**`、
  `docs/**`、`config.json`、`gateway/plugins/comfy_split/split_rules.py`
- 席位 ID／票 ID／哈希：由状态机签发，非人工填写

## 放行登记（票面尾段 append）

（待放行笔）

## 勘正注记（票面尾段 append·开票席改笔权笔·不改前文）

- 订正 v2（2026-12-25，闭审计必补①②＋建议补 1~5）：必补① client_ip 注入通道定稿
  （`mr["client_ip"]` 挂值、`remote=` 实证不可用、缺位 fail-closed、face_of 直调禁令、S3
  注入形制夹具）；必补② 申报顶层闭集扩 `sync_caller_ips`（`plugin_declaration.py` 扩目＋
  形状臂、租约扩面、G-C2 验收格）；建议补 1~5（V-7 双面核、校验序勘正、同步臂重读收口、
  fp_of 异常兜底 null、V-2 活体格前置声明＋S4 夹具纪律）均已落笔。五项建议补全部闭合，
  无挂账。原位订正不新建并行版本件，版本轨迹保留。
- 勘正 v3（2026-12-25，验收签带条件通过必补②＋观察项·零行为改动·票面四字段本体
  不改）：§②-1 同步臂 `_registry_face.invalidate()` → `registry_load()` 句与 §②-1
  S5 `last_good_kept` 语义互斥——`invalidate()` 清 `_CACHE` 后坏形重读无保旧对象，
  只能得 `unavailable`。实际行为（handler docstring 与 `_sync_reload_state` 落笔）＝
  同步臂守卫换代重读（不调 `invalidate()`，保 last-good 保旧入口：文件已落位时
  `(mtime_ns, size)` 守卫换代必重读、文件未变守卫命中零开零解析）。V-5 计数口径
  注记：票面「单次同步臂恰 1 次、幂等臂 0 次」系重解析计数（幂等臂 0 次重解析），
  夹具计数器测的是 `registry_load()` 调用次数（幂等臂调用 1 次、命中零重解析）——
  两义不冲突。同步勘正：`tests/selftest_registry_consume.py` R12 段与
  `tests/selftest_registry_sync.py` S5a 夹具注释已改守卫换代口径（零行为改动）。
  活体格 V-2/V-3 部署侧挂账（验收签必补①），本笔不解。
