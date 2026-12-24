# QA 验收签 · TK-FEAT-REGISTRY-SYNC-20261225-1（注册表同步接口）

- 验收席：registry-sync-verify（QA 独立验收席，未参与本票实现）
- 验收日期：2026-12-25
- 验收对象：票 `.collab/tickets/TK-FEAT-REGISTRY-SYNC-20261225-1-registry-sync-endpoint.md`（订正 v2，§③ 验收格＝判据权威源）；设计 `.collab/architect/设计-注册表同步接口-20261225.md`（订正 v2）；审计意见 `.collab/audits/QA审计-TK-FEAT-REGISTRY-SYNC-20261225-1-20261225.md`（必补①②＋建议补 5 项闭合口径）；回流件 `.collab/returns/engineer/RTN-TK-FEAT-REGISTRY-SYNC-20261225-1-v1.md`（8167 字节）
- 开端读数：`git rev-parse --short HEAD` = `e8f6e5b`（与票头 ANCHOR 一致）；工作区 6 枚修改（split_gateway.py／plugin_declaration.py／plugin_declaration.json／selftest_comfy_split_parity.py／selftest_registry_consume.py／selftest_termdom_rename.py）＋新套 `tests/selftest_registry_sync.py`（未跟踪）；`plugin_declaration.json` 含他人在途格式化改动（纯空白重排，`sync_caller_ips` 段为本票增量，语义值零动，现读 diff 区分确认）
- 验收方式：四件全文现读＋diff 全文现读（split_gateway.diff 16762 字节、decl.diff 11530 字节）＋读腿 `registry_face.py:85-287` 现读核两处勘正事实面＋六册独立复跑（与工程师同谱系解释器 `C:/Work/ComfyUI-cu130/python/python.exe` 3.13.11／aiohttp 3.13.3）＋HEAD `e8f6e5b` 基线 worktree 对照复跑三册（基线 worktree 已拆除）。全部结论独立现读，禁止转述施工回执；零杀零启零重启现网进程；除本验收签外未写任何文件。
- 纪律：验收判词本件为 QA 独立验收签（节点 4），不构成签字席终签；未 commit。

## 总体结论：带条件通过

两处施工勘正均判**等价改进**（理由见 §1、§2，事实面独立复核成立）；必补①②与建议补 5 项均闭合；六册独立复跑全绿（499 格）；V-7 双面核、V-8 五键钉、V-5 计数直证独立复跑直证。**带条件**理由：① 活体格 V-2/V-3 挂账未直证（部署侧工序，票 §③ 本身前置声明，须部署后补验）；② `tests/selftest_registry_consume.py` R12 注释称 handler 内 `invalidate()`，与勘正后实际行为（守卫换代重读）不符——读数本身经守卫换代成立、非行为缺陷，须改注释防误导（观察项）；③ `plugin_declaration.json` 他人格式化在途改动与本票 `sync_caller_ips` 段同文件在途，提交时须分笔区分（回流件与 parity 注释已登记，验收侧确认）。

## 逐项判定

### 1. 两处施工勘正判读（最高优先）——均判等价改进

**勘正① 同步臂不调 `invalidate()`，改走守卫换代重读 —— 等价改进，通过。**

事实面独立复核：
- `registry_face.py:272-274` last-good 保旧臂：`if state is None and cache is not None and cache[1] is not None: state = cache[1]`——依赖入口 `_CACHE` 非空；`invalidate()`（:284-287）清 `_CACHE = None` 后坏形重读无保旧对象，`state` 保持 `None`，回执只能是 `unavailable`。工程师「会被 invalidate 摧毁」之称**属实**，票 §②-1 原写 `invalidate() → registry_load()` 与 §②-1/S5 `last_good_kept` 语义互斥。
- 守卫换代是否真实现强制重读：`registry_load()`（:225-228）guard 由 `_guard_key(paths)` 按每实例文件 `(mtime_ns, size)` 计算；文件已落位（mtime/size 换代）时 guard 变更 → 命中臂不触发 → 重装载；文件未变时命中零开零解析（热读已感知、同内容终态等价）。**属实**。S4a/S4b（改文件、夹具外零手动 invalidate → `reload: "ok"`＋新名命中）与 R12（guard 换代直证）独立复跑 PASS。
- V5 计数口径订正：同步臂 1 次 `registry_load`、幂等臂各 1 次缓存命中、旧版本 0 次——与票 §③「单次同步臂恰 1 次、幂等臂 0 次」**不冲突**：票面「幂等臂 0 次」系指 0 次重解析（命中缓存），夹具计数的是 `registry_load()` 调用次数（幂等臂调用 1 次、命中零重解析）。V5a 独立复跑 PASS（首发 1 次、首发后累计 4 次＝首发＋3 幂等臂命中）。**判等价改进**：票 §②-1 的 `invalidate()` 句与 S5 语义互斥，勘正不降判据强度（S5a `last_good_kept` 反而因此可达），V5 口径澄清为调用/重解析两义，不构成放行障碍。

**勘正② 实例名册整体缺位落 `unavailable`＋`registry_path_unset` 而非 400 —— 等价改进，通过。**

事实面独立复核：
- `declared_paths()`（`registry_face.py:102-129`）节缺位/instances 缺位/全剔后为空 → `([], "registry_path_unset")`，handler 现读 `paths, pwhy = _registry_face.declared_paths()`（split_gateway.py:180）后 `if paths:` 才做未知名比对——名册在场且含未知名 → 400 `unknown_instance`（S2c PASS）；名册整体缺位 → 续行合取/版本后同步臂 `registry_load()` 返 `registry_path_unset` → `_sync_reload_state`（state 空 → `unavailable`，detail 截 240 字）→ 200 回执（S5b 独立复跑 PASS，detail 恰 `registry_path_unset`）。
- 按字面 400 确会使 §②-1 同样规定的 `unavailable`/`registry_path_unset` 回执永不可达；勘正使该回执可达且名册在场时未知名 400 语义零变。**判等价改进**。

两处勘正均落回流件 §四注记、handler docstring 与 `_sync_reload_state` 均有落笔；票面 §②-1 的 `invalidate()` 一句与计数口径建议施工/架构席后续勘正注记同步（观察项，不阻塞）。

### 2. 必补① client_ip 注入通道 —— 通过

- 注入行现读在位：`_runtime_fixed_async`（split_gateway.py:7680-7689 区段）`make_mocked_request(...)` 之后、`_handle` 之前 `mr["client_ip"] = req.get("client_ip")`；handler 取 `request.get("client_ip")`（try 兜底），缺位/非字符串 fail-closed 恒 403，零 X-Forwarded-For 兜底（handler 代码面 `X-Forwarded-For` 零命中，V7f 静态钉 PASS）。
- 禁直调 `face_of`：handler 代码面 `face_of(` 零命中、`key_snapshot_source_ips` 零命中（V7c PASS）；合取自写 UA 前缀 ∧ 申报段 `sync_caller_ips` 精确匹配，`ips` 为 `None`/空 → 恒拒。
- S3 夹具经 `handle_request(req)` 带 `req["client_ip"]` 注入（无直调 handler）；S3a~S3h 独立复跑全 PASS：UA 不合 403、IP 不合 403、缺键 403、None 403、XFF 自报在册仍 403、申报缺位 fail-closed 403、UA∧IP 全合 200 `applied: true`、合取先于版本比对（旧版本＋坏 UA → 403 非 409）。

### 3. 必补② 申报闭集 —— 通过

- `DECLARATION_ATTACHMENTS` 扩 `"sync_caller_ips"`（plugin_declaration.py:276）；`check_shape` 形状臂在位：节在场应非空字符串数组，逐元素 `isinstance(x, str)` 先行＋`ipaddress.ip_address` 判 IPv4、禁 `/` 与 `*`；节缺位合法（缺省态）。
- `selftest_plugin_registry.py` G-C2/G-C2b/G-C2c 独立复跑全 PASS（内核 `validate` 与插件 `check_shape` 对现网申报双 PASS，`plugin_errors=[]`）；新套 PD1/PD2 PASS；现网申报 `sync_caller_ips: ["192.168.31.230"]` 在位（与内核 `key_snapshot_source_ips` 同面值、两本账分立，代码面零互相引用）。

### 4. 接口与同步语义 —— 通过

- 路由：`_build_app()` 紧邻 `POST /comfy/admin/split-switch` 注册 `POST /comfy/admin/registry-sync` 一行（T0a 闭集 17→18 独立复跑 PASS）；顶闸 401 零新代码（`_AUTH_ALLOW` 闭集未动，本席只读核 `collector_proxy.py` 未入 diff 面，`git status` 内核六件零修改）。
- 校验序现读：体形制（非 JSON/非 dict/内容键优先 `content_not_accepted`/闭集/版本与 instances 形制）→ 实例名册 → UA∧IP 合取（403 落审计行）→ 版本单调（低于 409 落审计行、等于幂等臂）→ 同步臂；S1/S2/S3/S6 独立复跑全 PASS。
- 回包形制：`{"ok", "registry_version", "applied", "reload", "detail", "instances", "names", "effective_by_s": 0}`，`_sync_reload_state` 三态判定与票 §②-1 对位；审计行先落、后更新最高版、后回包（handler 现读 244-249 行序属实），`_admin_audit_row` 五键形制零改（7048-7063 现读）。
- `fp_of` 异常兜底：`_sync_key_fp` try 兜底（头缺位/非字符串/抛错 → `null`），S7c 抛错桩直证行照落 PASS。
- 零写注册表文件：S8a mtime_ns/size 同步前后不变 PASS；handler 代码面零 `open(`／零 `json.dump`／零 `os.replace`／零 `os.remove`（V7a PASS）。

### 5. 测试独立复跑 —— 通过（基线对照已核）

| 册 | 读数（本席独立复跑） | HEAD 基线对照 |
|---|---|---|
| `selftest_registry_sync.py` | 34 passed, 0 failed，exit 0 | 基线无此册（新增） |
| `selftest_registry_consume.py` | 53 passed, 0 failed，exit 0 | 52 passed（+R12 一格） |
| `selftest_termdom_rename.py` | 233 passed, 0 failed，exit 0 | 232 passed, 1 failed（G-V5-b，账簿真源环境依赖，与本票零涉——工作树复跑全绿系环境面，非本票改动） |
| `selftest_switchctrl.py` | 24 passed, 0 failed，exit 0 | 24 passed（零回归） |
| `selftest_plugin_registry.py` | 77 passed, 0 failed，exit 0 | 基线 worktree 缺 `config.json` 无法启动（该文件未跟踪、基线 worktree 不含——非本票红项；工作树全绿） |
| `selftest_comfy_split_parity.py` | 78 passed, 0 failed，exit 0 | 基线 77 passed, 1 failed（P1 blob pin `split_gateway.py`——基线 worktree 解释器/工作面面值差，非本票红项；工作树三枚 P1 钉现算滚更后全绿） |

红项处置：基线出现的 3 处红均非本票引入（G-V5-b 环境账簿、parity P1 基线钉、plugin_registry 基线 worktree 缺未跟踪 config.json），工作树对应册全绿；无红项以「基线同红」放行——凡基线红均已逐一归因并在工作树复绿。

### 6. 边界 —— 通过（活体格诚实挂账）

- 划界零触：接口零写文件（S8a＋V7a 双证）、零转存（内容键 400 拒收 S2b 五键逐枚＋V-7 静态 grep 实跑零命中 exit 1）、零内容校验（handler 不解析注册表内容，只调 `registry_load()` 读腿）；禁动面 `git status` 核：内核六件、registry_face.py、admin/、注册表文件、docs/**、config.json、split_rules.py 零修改。
- 写域闭集：工作区修改面恰为租约六枚＋新套一枚；`plugin_declaration.json` 他人格式化改动为纯空白重排（现读 decl.diff：数组展开换行，无语义值变化），本票 `sync_caller_ips` 段为唯一语义增量，parity 注释已登记提交时分笔。
- 活体格 V-2/V-3 挂账声明诚实：回流件 §五如实声明进程内零闸语义下 handler 层合取由 S3 直证、顶闸 401 归内核既有面、活体直证须部署侧工序；申报段 `sync_caller_ips` 已填 `192.168.31.230`（V-2 正例前置已满足一半——活体执行仍须部署换码后补验，属独立票闸，非本票施工面）。

## 必补项清单（带条件通过的闭合条件）

1. **活体格补验（部署后，独立票闸）**：V-2（8080 活体无 key/错 key → 401、UA/IP 不合 → 403、UA∧IP 全合带 key → 200/409）与 V-3（文件增名 → 同步指令 → `reload: "ok"`＋新名可提交/摘名具名拒放、pid 零变）须在换码上线后实测直证，补验签前本票不得宣称 V-2/V-3 通过。
2. **R12 注释订正**：`tests/selftest_registry_consume.py` R12 注释称「handler 内作废＋重读」，与勘正后实际行为（守卫换代重读、不调 `invalidate()`）不符——改注释为守卫换代口径（读数本身经守卫换代成立，零行为改动）。可随下一次同文件触碰或单笔注记闭合。

## 观察项（不阻塞）

- 票 §②-1 `invalidate() → registry_load()` 一句与 V-5「幂等臂 0 次」口径建议架构席以勘正注记同步（与回流件 §四对位），防后续读者按字面施工。
- S5a 夹具注释仍称「同步臂 invalidate 后坏形重读」——与勘正后行为不符（实际为守卫换代＋last-good 保旧），建议随 R12 注释同笔订正。

## 验收结论

**带条件通过**：施工实现与订正 v2 票面、审计必补①②与建议补 5 项闭合口径一致，两处勘正判读为等价改进（不降判据强度，个别回执可达性反而改善）；六册 499 格独立复跑全绿，基线红项已逐一归因。闭合条件 2 项：活体格 V-2/V-3 部署后补验、R12/S5a 注释订正。结论以本签为准，签字席终签归签字矩阵。
