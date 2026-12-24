# QA 审计意见 · TK-FEAT-REGISTRY-SYNC-20261225-1（注册表同步接口）

- 审计席：registry-sync-qa（QA 审计席，只审票席）
- 审计日期：2026-12-25
- 审票对象：① 票件 `.collab/tickets/TK-FEAT-REGISTRY-SYNC-20261225-1-registry-sync-endpoint.md`（14794 字节，182 行）；② 设计件 `.collab/architect/设计-注册表同步接口-20261225.md`（31338 字节，362 行）；③ 需求件 `.collab/product/2026-12-25-REGISTRY-SYNC-需求解析-v1.md`（13143 字节，78 行）
- 开端读数：`git rev-parse --short HEAD` = `e8f6e5b`（与票头/设计件 ANCHOR 一致）
- 审计方式：三件全文现读＋六项逐项独立现读核对（collector_proxy.py／keyauth.py／gate_registry.py／split_gateway.py／registry_face.py／plugin_declaration.py（插件侧）／plugin_declaration.json／plugin_registry.py／config.json／tests 册）。全部结论独立现读，禁止转述架构席回执；审计中实跑 `git grep` 两发核 V-7 判据面。
- 纪律：只审、不改票件/设计件、不施工、不 commit；本审计意见不构成验收结论（判词归签字席，QA 不自写自判——本件为审票意见，非验收签）。

## 总体结论：带条件通过

接口契约主体、顶闸零改、读腿复用、O-1~O-6 裁定闭合、划界与写域大体成立；但发现 **2 项必补**（放行前必补：client_ip 无 handler 载体、申报顶层闭集未扩）与 **5 项建议补**（可带条件放行、施工时闭合）。必补项不修则第二层合取硬门在活体不可实现或申报形状闸必红，属放行阻断面。

## 逐项判定

### 1. 接口契约与现码一致性 — 通过（附 2 条细注）

- `POST /comfy/admin/registry-sync` 落点 handler 面属实：`split_gateway.py:7048-7122` `_build_app()` 路由册现为 17 枚（`tests/selftest_termdom_rename.py:203-204` expect_off 集合逐枚对齐），`add_post("/comfy/admin/split-switch", h_admin_switch)` 在 :7112，紧邻注册一行形制成立；新增 handler 命名 `h_admin_registry_sync` 沿 `h_admin_*` 族惯例（:6962、:7023）。
- 顶闸零新代码属实：`collector_proxy.py:2690` `if path not in _AUTH_ALLOW and not _auth_ok(authv, cfg)` 为 POST 顶闸单点；`_AUTH_ALLOW`（:1501-1503）与 `_PROBE_ALLOW_ROUTES`（:1517-1518）均为代码钉死闭集，`/comfy/admin/registry-sync` 不在任一闭集中，故无 key/错 key 在门分流前即 401，拒行落 `rejects-<day>.jsonl`（:2703-2709），`_AUTH_401_BODY` 字节零动。票 §③ V-2 活体格口径与现码一致。
- `/comfy` 门前缀覆盖、申报零改属实：`gate_registry.py:602-620` `door_hit()` 前缀命中（`path == p or startswith(p.rstrip("/")+"/")`）；`plugin_declaration.json:7-11` `route_prefixes` 已含 `"/comfy"`；`collector_proxy.py:131-144` `_gate_query` 调 `door_hit`；`do_POST` :2719-2726 顶闸后 `_gate_query` 命中走 `_gate_account` 分发，内核零改成立。
- GET 同路径 405 折形制属实：`handle_request` :7466-7504 捕获 `web.HTTPException`，`code = "http_error_%d" % he.status`，GET 打 POST 路由落 405 `http_error_405`。
- 细注 A：设计 §2.1 称路由注册"紧邻 :7112-7113 两行"，实读 :7112 为 split-switch 行、:7113 为 `add_get("/comfy/admin", h_admin_page)`——落点无误（路由册内一行），行号注记差一枚，不构成问题。
- 细注 B：现码中 `registry-sync`／`sync_caller_ips`／`_SYNC_HIGHEST_VERSION`／`h_admin_registry_sync` 全仓零命中（grep 复核），证实新面未落码、票为纯起草态，无既有实现与票面冲突。

### 2. 鉴权双门 — 不通过（必补 2）

**必补一：`client_ip` 无 handler 可达载体——设计 §5.1 与票 §②-1 的核心前提现码不成立。**

- 内核 `_gate_dispatch`（`collector_proxy.py:2379-2381`）确将 `client_ip` 透传进 `req` 字典，`client_ip(handler)`（:304-308）`::ffff:` 归一属实；`_forward_headers()`（:2237-2244）经 `_clean_headers`（:2226-2235）保留 `User-Agent`（Title-Case 归一），UA 透传面属实。
- **但 handler 拿到的不是 `req` 字典。** `handle_request`（`split_gateway.py:7439`）经 `_runtime_fixed_async`（:7403-7418）用 `make_mocked_request` 构 aiohttp `request`，只喂 `method/path/headers/payload/app/loop` 六项——全仓 grep `client_ip` 在 `split_gateway.py` 仅命中注释（:7479）与 `handle_request` 的 `req.get("client_ip")`（:7487，折回响应归因打印处），**aiohttp request 对象上无 `client_ip` 属性、无 `remote` 挂值**（`remote` grep 零命中）。设计 §5.1"handler 可信（内核透传）"、票 §②-1"`request` 透传的 `client_ip`（req 字典键）"的表述把两层载体混为一谈：`req` 字典键在 `handle_request` 折回臂可用，但 `h_admin_registry_sync(request)` 收到的 `request` 是 aiohttp 伪造请求，取不到 IP。
- 后果：第二层合取硬门的 IP 面无取数点；若按字面施工，handler 只能恒拒（fail-closed）或只能拿 UA 单面——硬门要么失效要么不可用。须在放行前裁定并落定取数通道：①`_runtime_fixed_async` 构 `make_mocked_request` 时注入 IP（`remote=` 或 `request["client_ip"]` 挂值，随 `req.get("client_ip")` 透传），或 ②handler 改由 `handle_request` 层先行合取校验再进路由——两路均触 `split_gateway.py` 已在写域内，无需扩域，但须落票面规格（注入点、缺位 fail-closed 语义、与 `handle_request` 现有 404 臂 fp 现算的边界），并补 S3 夹具直证"带 client_ip 的合取通过／缺位恒 403"。
- 设计 §5.1 另一处表述亦须订正："`face_of(ua, ip, cfg)`（keyauth.py:104-127）现读"——`face_of` 的 `cfg.get("key_snapshot_source_ips")` 读的是内核 cfg 列表（:120），插件侧无 cfg 对象；票/设计已裁定改读申报段 `sync_caller_ips`（§5.1 cfg 来源段、票 §②-2），**不得直接调 `face_of(ua, ip, cfg)`**，须自写同形制合取（UA 前缀 ∧ 申报 IP 精确匹配）或给 `face_of` 传构造 cfg。票 §②-1 未明示"禁止直接调 face_of"，建议补一句防施工误用；`split_gateway.py` 现无 `face_of` 调用（grep 零命中）、无 `key_snapshot_source_ips` 引用（grep 零命中），插件侧当前不消费该归因面，"升格"为新代码，非"复用"。

**必补二：申报顶层闭集未扩——`sync_caller_ips` 新键会打挂插件侧形状闸。**

- `gateway/plugins/comfy_split/plugin_declaration.py:71-78` `DECLARATION_ATTACHMENTS`＋`TOP_CLOSED_SET` 构成顶层闭集，`check_shape` :139-142 对 `set(decl) - TOP_CLOSED_SET` 判"顶层野键"报错；`sync_caller_ips` 不在闭集中。`plugin_declaration.json` 顶层新增该段后，`tests/selftest_plugin_registry.py:373-379` G-C2（内核 `validate` 与插件 `check_shape` 对现网申报双 PASS）与 `selftest_switchctrl.py`/`selftest_comfy_split_parity.py` 等 `check_shape` 消费册必红。票 §②-2 只写"顶层新增段……仅新增本段"，**未列 `plugin_declaration.py` 的 `DECLARATION_ATTACHMENTS` 扩目＋`sync_caller_ips` 形状闸**，且租约 `path_globs` 未含该文件——施工要么形状闸红，要么越界写。
- 内核 `plugin_registry.validate_plugin_declaration`（`gateway/plugin_registry.py:102-151`）无顶层野键闸（只查 `business_gate` 五键闭集＋各字段形状），附挂节扩目零顶层野键闸零触的先例叙述属实（`plugin_declaration.py:35-70` 多枚注释同口径）；缺口仅在插件侧辅钉。**必补：租约 path_globs 增 `gateway/plugins/comfy_split/plugin_declaration.py`，票 §② 增一枚：`DECLARATION_ATTACHMENTS` 扩 `sync_caller_ips`＋`check_shape` 形状臂（在场应非空字符串数组，逐元素精确 IPv4 形制），并回滚 `selftest_plugin_registry.py` G-C2 现网申报双 PASS 验收格。** 若主理裁"插件辅钉零触"（挂账式例外），须在票面写明豁免理由与 G-C2 随滚处置——默许不接受。
- 其余鉴权面核对属实：`keyauth.py:104-127` `face_of` 归因面 `ATTRIBUTION ONLY`（:113-115）、`auth_ok`/`auth_ok_decide`（:258-288）指纹册查集＋fail-closed 总 catch、票面"插件侧禁止二次 key 闸"与 KEYGATE 退役定谳一致（`split_gateway.py:7114-7121` 注释在册）；`fp_of`（:291-297）裸 `encode()` 与闸面 `surrogateescape` 差异票面已如实注（设计 §5.2 审计 key_fp 现算走 `fp_of`，头缺位 `null`）；`_KEY_ATTR` 挂值 runtime 缺位为 None 属实（:7119-7121）；两本账分立登记充分（设计 §5.1 事实分叉点段＋§7.2 挂账 5、票 §④ 挂账 ⑤，`config.json:328-330` `key_snapshot_source_ips` 现值 `192.168.31.230` 与申报段分立可核）。
- S3 夹具形制缺口（并入必补一）：票 S3"进程内零闸语义下测 handler 层合取"——若 handler 取 IP 走 `_runtime_fixed_async` 注入，则夹具须经 `handle_request` 带 `client_ip` 才能测合取正例；现票未钉夹具注入形制，随必补一规格一并落定。

### 3. 读腿与缓存语义 — 通过

- `registry_face.py:284-287` `invalidate()` 仅 `_CACHE = None`，零参零 IO；`registry_load()`（:205-281）`(mtime_ns,size)` 守卫装载器，命中零开零解析（:227-228），坏形 `last-good` 保旧（:272-274，`why` 含 `last-good`），申报缺位具名 `registry_path_unset`（:214-224），`detail` 截断 `:271`（240 字）——票 §②-1 回包判定（`why` 空→`ok`、含 `last-good`→`last_good_kept`、state 空→`unavailable`）与读腿返回三元组 `(guard, state|None, why)` 逐一对得上。设计 §2.4 的 `names` 取"逐实例 `entries` 键并集"与 `state["instances"]` 形制（:259-264）一致。
- 派生缓存自愈属实：`_REG_FACE`（`split_gateway.py:700,724-759`）以读腿 `guard` 为键（:738 命中零重算，:756 换代写），`registry_load()` 换代 guard 后下一拍自动重算——接口零触成立。`_TPL_CACHE` 在 `registry_face.py:52,413-425`（`_template_raw`，键 `(path, mtime_ns, size)`），模板漂移自动换绑；票 §②-1 禁止项"直接清 `_REG_FACE`／`_TPL_CACHE`"准确（票面括注"guard 键自愈"属实）。细注：设计 §三称 `_TPL_CACHE`（模板守卫缓存）以 `(path, mtime_ns, size)` 为键（:416），实读 :416 `guard = (path, st.st_mtime_ns, st.st_size)`，一致；票 §②-1 称 `_TPL_CACHE` 在 `split_gateway.py` 内——实为 `registry_face.py`，措辞小差，不影响禁止项效力（该文件在禁动面内）。
- 热读 ≤5s 与接口并存属实：读腿守卫热改下一读拍生效（`registry_face.py:206`），同步臂同步重读比热读更紧，`effective_by_s: 0` 与 `h_admin_switch` 的 `effective_by_s: 5`（`split_gateway.py:7019-7020`）形制沿用属实；同步重读后消费点 `_registry_rows()`（:802-823）、`_registry_entry_or_none()`（:791-799）、`_registry_gate()`（:762-788）皆经 `registry_load()`，同拍感知成立。
- 建议补（非阻断）：同步臂 handler 内直调同步 `registry_load()`（设计 §2.3-4）须在票面钉"重读耗时上界/超时处置"——现票只称"秒级内"，若单实例文件解析慢，aiohttp handler 阻塞环线程的风险未交代；可接受现状（沿 `h_admin_switch` 同步 `open` 先例），但建议在 §②-1 补"单次重读为同步 IO，沿 h_admin_switch 先例，零后台任务"一句收口（设计已有，票面 §②-1 未逐字收口）。

### 4. O-1~O-6 裁定闭合与 V-1~V-8 覆盖 — 通过（附 2 条建议）

- O-1 通知失效不带内容：票 §②-1 注册表数据键（`models`/`workflow`/`bindings`/`params`/`entries`）→400 `content_not_accepted`，与设计 §2.2 闭集一致；V-7 覆盖。O-2 版本不透明单调字符串：票 §②-1 词典序比较、生成方归 A 侧、进程内 `_SYNC_HIGHEST_VERSION` 重启复位局限登记（设计 §4.1、票三问②/挂账④）闭合。O-3 并存：热读保留（第 3 项已核）。O-4 幂等 200 臂（`applied: false`、不落审计）／旧版本 409 `stale_version`／坏形 `last_good_kept`＋具名 `detail`：与设计 §4.2-4.3 一致，S5/S6 验收格对位。O-5 双门：主体成立，缺口见第 2 项必补一/二。O-6 插件 handler 面：路由册与门前缀已核（第 1 项）。
- V-1~V-8 覆盖关系核对：V-1 接口存在性（S1＋termdom 随滚钉）、V-2 鉴权（S3＋活体格）、V-3 同步生效（S4＋活体格）、V-4 回执（S5）、V-5 幂等（S6＋计数直证）、V-6 零冲突（五册全绿＋活体冒烟）、V-7 不转存（S8＋grep）、V-8 审计（S7＋五键钉）——八格全部有票面验收落点，无遗漏、无越界（票未引入 V 外判据；灰度判据 §④ 设计 §6.3 声明式，属票内声明字段，不越验收边界）。
- 建议补一（V-7 判据需收窄）：票 §③ V-7 的 `git grep -l -E '"?(workflow_template|node_id_path|bindings)"?' -- '*.yaml' '*.json' ':!gateway/plugins/comfy_split/plugin_declaration.json'`——审计实跑两发：`-l` 与 `-n` 均零命中（exit 0），判据面在当前 HEAD 为真，但该面只覆盖仓内 `*.yaml`/`*.json` 静态册，**不覆盖 handler 运行时落盘**（审计行/日志）与 `*.py` 代码面；且 `bindings` 形制已在 `registry_face.py:816`、`split_gateway.py` 消费面在册（读侧引用，非转存），"零命中"成立靠的是 yaml/json 册零注册数据现状。建议在验收格补一句"本 grep 判静态册零注册数据副本，运行时零落盘由 S8 mtime/size 直证＋代码 grep（handler 内零 `open(...,'w')` 指向注册表文件）双面核"，否则 V-7 证据面偏窄。另注：`docs/product-requirements.md` 等 md 面不在 grep 域内属预期（需求文档登记字段名非副本），无误。
- 建议补二（409/幂等校验序一致性）：设计 §2.3 动作序为"体形制→实例名册→指纹单调→作废重读"，§5.1 校验序为"体形制→实例名册→UA∧IP 合取→版本单调→作废重读"——两处序不同（§2.3 未列合取步），票 §②-1 写"校验序第 3 步……体形制与名册之后、版本比对之前"，与 §5.1 一致、与 §2.3 不一致。建议勘正注记统一以 §5.1/票面序为准（合取在版本比对之前防探知最高版的理由在设计 §5.1 末行成立，§2.3 应补一格）。非阻断，施工按票面序执行即可。

### 5. 边界与写域 — 带条件通过（必补二在此闭合）

- 声明闭集五枚（`split_gateway.py` handler＋`plugin_declaration.json` 申报键＋新测试册＋termdom/registry_consume 随滚）基本覆盖改动面；禁动面清单（内核六件＋读腿＋admin/＋注册表文件＋docs/**＋config.json＋split_rules.py）与设计 §7.1 一致，划界"不接管注册表管理、只读不写、不转存"在票 §①、§④ 与设计 §1.3 表格写死，接口零写文件、零转存、零内容校验成立。
- **缺口即必补二**：`plugin_declaration.py`（顶层闭集＋形状臂）未入声明闭集与租约 path_globs——放行前必补。
- 建议补（写域收口）：`tests/selftest_plugin_registry.py` 随 `check_shape` 扩目与新申报段双 PASS 的验收格应入 §③（或并入必补二勘正）；`tests/selftest_switchctrl.py` 的审计五键钉（:274 `set(tail) == {"ts","key_fp","object","old","new"}`）已在册，票 §③ 要求 switchctrl 全绿已能兜住该钉，无需另列。
- 类比成立性：与 split-switch 同域同形——`h_admin_switch` 体闭集（:6980-6985）、`_admin_audit_row` 五键（:6945-6959，fail-open 壳）、`_split_switch_face` 守卫缓存（:6893-6942，`(mtime_ns,size)`＋last-good＋print-once）、`effective_by_s` 回包、申报面热读 ≤5s，票 §② 逐项沿用，无新形制发明；唯一差异是合取硬门与版本守卫，属接口专属面。审计行"审计先落、后回包"与 `_admin_audit_row` 调用点（:7016-7017）一致。类比成立。
- 细注：票 §②-1 称审计行 `key_fp` 由请求头经 `_keyauth.fp_of` 现算——`fp_of`（`keyauth.py:291-297`）裸 `encode()` 对非 ASCII 头值会抛，handler 须 try 兜底（头缺位/异常→`null`）；票面只写"头缺位 → null"，建议补"fp 现算异常亦 → null（fail-open 审计壳）"一格，非阻断。

### 6. 验收格可施工性 — 带条件通过

- S1~S8、五册全绿、V-2/V-3 活体格、V-5 计数直证、V-8 五键钉均可机械复跑：S2 体形制枚举闭集明确；S4/S5 夹具注册表文件改动＋`reload`/`names`/`detail` 读数口径明确；S6 审计行恰 1 行＋重读计数"夹具内计数器"——`registry_load` 守卫换代可经 `rf._CACHE`/`guard` 读数直证（`selftest_registry_consume.py:218,227` 现有先例），夹具形制可落；S7 五键 `set(row)` 钉与 switchctrl :274 同形制。无主观判据。
- 缺口与第 2 项联动：S3 合取正例夹具需 `client_ip` 注入通道（必补一），否则 S3 只能测恒拒臂；S4"零手动 invalidate 之外的缓存操作"表述——同步臂本就调 `invalidate()`，夹具须区分"handler 内 invalidate（合法）"与"夹具外手动 invalidate（禁止）"，建议补一句夹具纪律。V-5"重读计数单次同步臂恰 1 次、幂等臂 0 次"——计数器须包裹 `registry_face.registry_load` 调用次数，夹具内可 monkeypatch 计数，票面已注"夹具内计数器"，可施工。
- V-3 活体格"被摘名 `not_in_registry` 具名拒放"：`_registry_gate`（`split_gateway.py:762-788`）403 具名 `not_in_registry` 属实（docstring :767-768），活体格可机械判；"8080 pid 零变、零换码"为进程面读数，可判。
- 建议补：V-2 活体格"带有效域内 key 但 UA/IP 不合 → 403"须在活体进程配好 `sync_caller_ips` 后才有确定读数——放行前应在 §③ 补"活体格前置：申报段 `sync_caller_ips` 已填 NAS 源 IP（部署侧动作，属挂账②凭证/落位工序的活体前置）"，否则活体格在缺位时恒 403，UA∧IP 全合正例测不到。非阻断（fail-closed 恒拒本身也是合法读数），但正例须有前置声明。

## 必补项（放行前必补，2 项）

1. **client_ip handler 载体**：`_runtime_fixed_async`（`split_gateway.py:7414-7417`）构 `make_mocked_request` 未透传 `client_ip`，handler 内无 IP 取数点。放行前须在票 §②-1 落定注入通道（`remote=`/`request["client_ip"]` 挂值，缺位 fail-closed）或改分发层合取，同步订正设计 §5.1"req 字典键"表述与 `face_of` 直调禁令，并补 S3 夹具注入形制（合取正例经 `handle_request` 带 `client_ip`）。
2. **申报顶层闭集扩目**：租约 `path_globs` 增 `gateway/plugins/comfy_split/plugin_declaration.py`；票 §② 增 `DECLARATION_ATTACHMENTS` 扩 `sync_caller_ips`＋`check_shape` 形状臂（非空字符串数组、精确 IPv4 逐元素）；§③ 增 `selftest_plugin_registry.py` 现网申报 `check_shape` 双 PASS 验收格。否则新申报键打挂 `check_shape` 顶层野键闸（:139-142），G-C2 必红。

## 建议补项（带条件放行、施工时闭合，5 项）

1. V-7 grep 证据面收窄补注：静态册 grep＋运行时零落盘双面核（S8 mtime/size＋handler 写面 grep）。
2. 校验序勘正注记：以 §5.1/票面序（合取在版本比对之前）为准，设计 §2.3 补合取步。
3. 同步臂重读耗时/阻塞收口：票 §②-1 补"同步 IO 沿 `h_admin_switch` 先例、零后台任务"一句（设计 §2.3-4 已有）。
4. 审计 `key_fp` 现算异常兜底：`fp_of` 抛错亦 → `null`。
5. V-2 活体格前置声明：申报段 `sync_caller_ips` 已填 NAS 源 IP（正例可测前置）；S4 夹具纪律区分 handler 内 `invalidate` 与夹具外手动 `invalidate`。

## 放行口径

结论：**带条件通过**。必补 1、2 须由架构席勘正注记/票面补笔（租约扩目＋规格落定）后方可放行施工；建议补 1~5 可随施工票勘正或在回流件中逐项闭合。放行后施工席按票面校验序执行，QA 节点 4 独立验收时必复跑 S3 合取正例（带 `client_ip` 注入）与 `check_shape` 双 PASS 两格。
