# 回流件 · TK-FEAT-REGISTRY-SYNC-20261225-1（注册表同步受理面）

- 回流类型：完成
- 回流席位／实例：registry-sync-eng（本票唯一新鲜实例）
- 施工日期：2026-12-25
- 开端读数：HEAD `e8f6e5b`（`git log --oneline -1` 实跑）；工作区 `plugin_declaration.json` 的 M 为他人在途格式化改动——只动租约内文件、未回滚/未顺带提交他人改动。
- 落盘声明：不 commit、不触现网进程（8080/1101/2001/3001 零杀零启零重启）、未派发他人。部署动作独立票闸，本票施工不含部署。

## 一、改动文件清单（租约内六枚＋新套一枚）

| 文件 | 改动 |
|---|---|
| `gateway/plugins/comfy_split/split_gateway.py` | `_sync_caller_ips_face`（:6952，(mtime_ns,size) 守卫缓存）＋`_sync_key_fp`（:7020）＋`h_admin_registry_sync`（:7126）＋`_sync_reload_state`/`_sync_effective_names`＋`_build_app` 路由注册一行（:7374 邻域）＋`_runtime_fixed_async` 注入行 `mr["client_ip"] = req.get("client_ip")`（:7689） |
| `gateway/plugins/comfy_split/plugin_declaration.py` | `DECLARATION_ATTACHMENTS` 扩 `sync_caller_ips`（必补②）＋`check_shape` 精确 IPv4 形状臂 |
| `gateway/plugins/comfy_split/plugin_declaration.json` | 顶层新增 `sync_caller_ips: ["192.168.31.230"]`（与内核 config `key_snapshot_source_ips` 同面值、两本账分立） |
| `tests/selftest_registry_sync.py` | 新套 S1~S8＋V-5/V-7/V-8 计数直证＋申报形状臂 PD1/PD2 |
| `tests/selftest_termdom_rename.py` | 路由册闭集 `REGISTRY_SYNC_LEG`（17→18） |
| `tests/selftest_registry_consume.py` | R12 随滚钉（同步受理后守卫换代直证一格） |
| `tests/selftest_comfy_split_parity.py` | P1 三枚 blob 钉现值现算滚更（split_gateway.py/plugin_declaration.py/plugin_declaration.json，含随修注释） |

禁动面零触：内核六件、registry_face.py、admin/、注册表文件、docs/**、config.json、split_rules.py 零写（`git status --porcelain` 施工面六枚＋新套一枚核对）。

## 二、自测读数（基座 anaconda aiohttp 3.8.5，exit 均 0）

| 册 | 读数 |
|---|---|
| `tests/selftest_registry_sync.py` | **34 passed, 0 failed**（S1a/b、S2a~d、S3a~h、S4a/b、S5a/b、S6a/b、V5a/b、S7a/b/c、S8a、V7a~f、PD1/PD2） |
| `tests/selftest_registry_consume.py` | **53 passed, 0 failed**（既有臂零回改＋R12 绿） |
| `tests/selftest_termdom_rename.py` | **233 passed, 0 failed**（T0a 18 枚闭集） |
| `tests/selftest_switchctrl.py` | **24 passed, 0 failed**（控制链形制零回归） |
| `tests/selftest_plugin_registry.py` | **77 passed, 0 failed**（含 G-C2/G-C2b/G-C2c 双 PASS） |
| `tests/selftest_comfy_split_parity.py` | **78 passed, 0 failed**（P1 三钉滚更后绿） |

V-7 静态册 grep 实跑：`git grep -l -E '"?(workflow_template|node_id_path|bindings)"?' -- '*.yaml' '*.json' ':!gateway/plugins/comfy_split/plugin_declaration.json'` 零命中（exit 1）；运行时零落盘由 S8a mtime_ns/size 直证＋代码面 grep V7a~f 双面核齐备。

## 三、必补①②闭合自证

### 必补① client_ip 注入通道

- 注入行：`_runtime_fixed_async`（split_gateway.py:7689）`make_mocked_request(...)` 之后、`_handle` 之前 `mr["client_ip"] = req.get("client_ip")`；handler 取 `request.get("client_ip")`。`remote=` 形制未用——双谱系实证（aiohttp 3.8.5 与 3.14.5）`remote=` 关键字抛 `TypeError`，`mr["client_ip"]` 挂值与 `mr.get` 取值两谱系均绿。
- 禁直调 `face_of` 落笔：handler 自写 UA 前缀 ∧ 申报段 `sync_caller_ips` 精确 IPv4 合取；静态钉 V7c（代码面 `face_of(` 零命中＋`key_snapshot_source_ips` 零命中）。
- 缺位 fail-closed：`request.get("client_ip")` 为 None/非字符串 → 恒 403；禁 X-Forwarded-For 兜底（S3c 缺键/S3d None/S3e XFF 自报在册仍 403 三格直证）。
- S3 夹具经 `handle_request(req)` 带 `req["client_ip"]` 注入形制（禁止直调 handler）；S3g UA∧IP 全合正例不落 403；S3h 合取在版本比对之前（旧版本＋坏 UA → 403 非 409）。

### 必补② 申报顶层闭集扩 sync_caller_ips

- `DECLARATION_ATTACHMENTS` 增 `"sync_caller_ips"`；`check_shape` 形状臂：节在场应非空字符串数组，逐元素 `isinstance(x, str)` 守卫先行＋`ipaddress.ip_address` 判 IPv4（禁 CIDR `/`、禁通配）；节缺位＝缺省态合法。
- 形状臂单测现算：合法 `["192.168.31.230","10.0.0.1"]` 过；空数组/CIDR/IPv6/整数/段越界/通配/非数组全拒；缺位过。
- `selftest_plugin_registry.py` G-C2 双 PASS 绿（77 册全绿）；新套 PD1/PD2 双绿。

### 建议补 5 项闭合

1. V-7 双面核：静态册 grep（实跑零命中）＋ S8a mtime/size 直证＋代码面 grep V7a~f 齐备。
2. 校验序勘正：handler 序＝体形制 → 实例名册 → UA∧IP 合取 → 版本单调 → 守卫换代重读（S3h 直证合取先于版本）。
3. 同步臂重读收口：同步 IO 沿 `h_admin_switch` 同步 `open` 先例在 handler 内直调，零后台任务、零超时处置（docstring 落笔）。
4. `fp_of` 异常兜底 null：`_sync_key_fp` try 兜底，头缺位/非字符串/抛错一律 null；S7c 以抛错桩直证行照落。
5. V-2 活体格前置声明：申报段 `sync_caller_ips` 已填 `192.168.31.230`（NAS 源 IP，§③ 声明）；S4 夹具纪律——夹具外手动 `invalidate()` 禁止（S4a/b 只改文件、handler 内动作合法）。

## 四、与票面的两处施工勘正（回流注记，判据真源仍为票面）

1. **同步臂不调 `invalidate()`，以守卫换代重读实现强制重读**：票 §②-1 原写 `invalidate() → registry_load()`。现读读腿 `registry_load()`（registry_face.py:272-274）：last-good 保旧臂依赖入口 `_CACHE` 非空；`invalidate()` 清 `_CACHE = None` 后坏形重读无保旧对象 → 回执 `unavailable`，与票 §②-1/S5 `last_good_kept` 语义互斥（夹具实跑 S5a 首跑直证此冲突）。故同步臂直调 `registry_load()`：文件已落位（mtime/size 换代）必重读，坏形 last-good 保旧，文件未变守卫命中零开零解析（热读兜底已感知、同内容终态等价）。重读计数语义随之订正为 V5a：同步臂恰 1 次 `registry_load`，幂等臂恰 1 次缓存命中（零重解析）、旧版本 0 次。`effective_by_s: 0` 语义不变。
2. **实例名册整体缺位（申报 `registry_paths` 缺节）不 400 unknown_instance，落同步臂如实回执 `unavailable`＋`detail: "registry_path_unset"`**：票 §②-1 只列「实例名不在申报 `registry_paths` 名册内 → 400 unknown_instance」，未覆盖名册整体缺位。现码 `declared_paths()` 缺节返 `([], "registry_path_unset")`；按字面 400 会使 §②-1 同样规定的 `unavailable`/`registry_path_unset` 回执永不可达。施工口径：名册在场且含未知名 → 400；名册整体缺位 → 续行合取/版本后同步臂回执 `unavailable`（S5b 直证）。名册在场时未知名 400 语义零变（S2c）。

## 五、活体格挂账（本票不自证）

- V-2 活体格（8080 顶闸 401＋403/200/409）：进程内零闸语义下 handler 层合取已由 S3 直证；顶闸 401 归内核 `do_POST` 既有面（新路由未入 `_AUTH_ALLOW`/`_PROBE_ALLOW_ROUTES`），活体直证须部署侧工序（换码上线独立票闸），本回流不含。
- V-3 活体格（文件增名 → 同步指令 → `reload: "ok"` → 新名可提交/摘名具名拒放/pid 零变）：S4/S4b 进程内直证同步生效腿；活体冒烟归部署后验收。

## 六、diff 面

- 载荷 `split_gateway.py`：`@@ -6942,6 +6942,109`（同步装载腿＋fp 现算）、`@@ -7020,6 +7123,164`（handler＋辅函数）、`@@ -7110,6 +7371,10`（路由注册）、`@@ -7415,6 +7680,13`（注入行）。
- 申报：`plugin_declaration.py` 扩目＋形状臂；`plugin_declaration.json` 顶层 `sync_caller_ips` 段（他人在途格式化改动原样保留、未回滚）。
- 测试：新套 `selftest_registry_sync.py`（34 格）＋termdom 闭集 +1、registry_consume R12、parity P1 三钉现算滚更。
