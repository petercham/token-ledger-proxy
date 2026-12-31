# REGISTRY-STATUS-POST-RESTART-20261230 — 8080 重启后 registry-status 验活证据件

- 验活席：regsync-v2-deploy-verify（只读验活，零改生产代码/配置，零 git 写，零外发，零提交真实生成任务）
- 验活日期：2026-12-30（会话内时钟）
- 任务：TK-FEAT-REGISTRY-HASH-CONTENT-SYNC-20261229-1 部署后独立验活（用户已重启 8080，主理人回 A 侧 #12 前验活）

## 1. 8080 监听进程

| 项 | 值 |
|---|---|
| 监听 | 0.0.0.0:8080 Listen |
| PID | 81588 |
| 启动时间 | 2026-12-29 16:05:09 |
| 可执行 | C:\ProgramData\anaconda3\python.exe |
| 命令行 | `python.exe gateway\collector_proxy.py --config "C:\Work\Projects\token-ledger-proxy\config.json"` |
| 施工源 mtime | split_gateway.py 2026-12-29 15:26:36；registry_face.py 2026-12-29 15:20:27 |
| 判定 | 进程启动时间晚于施工源文件 mtime（16:05:09 > 15:26:36），不是旧进程残留；但此为 mtime 间接证据，未拿到进程内新代码的直接读数（见 §5）。 |

宿主 1101/2001/3001 未被触碰（本席未做任何杀进程/重启动作）。

## 2. 接口定义现读（split_gateway.py）

- 路由注册：:8554 `app.router.add_get("/comfy/admin/registry-status", h_admin_registry_status)`；:8555 `app.router.add_post("/comfy/admin/registry-content-sync", ...)`。
- handler：`h_admin_registry_status` :7804。响应字段定义见 :7863–7879（`ok` / `hash_algorithm` / `registry_version` / `load_state` / `last_good` / `detail` / `guard_generation` / `guard` / `declared_paths` / `single_source_file` / `current_registry_sha256` / `effective_semantic_sha256` / `effective_from` / `entry_count` / `per_instance_entry_count` / `entry_names` / `rejection_count` / `entry_rejections` / `content_hashes` / `computed_at` / `effective_by_s`）。
- 鉴权两层 AND：内核 key 闸 401 先于路由（collector_proxy 层）→ handler 内 `_content_sync_caller_ok`（:7665–7678）UA 以 `NASGateway/`（`_SYNC_UA_PREFIX` :7308）开头 ∧ `request.get("client_ip")` ∈ `_sync_caller_ips_face()` 读自 `plugin_declaration.json` 的 `sync_caller_ips`；不合 → 403 `caller_not_pool_gateway`（:7681–7689）。
- `client_ip`（collector_proxy.py :308–312）只取 TCP 对端地址（`::ffff:` 归一），无 XFF 兜底。

## 3. 鉴权面现场读数（脱敏）

- `plugin_declaration.json` 现读 `sync_caller_ips = ["192.168.31.230"]`。
- 本机 IPv4 = 192.168.31.148（`ipconfig` + `gethostbyname` 一致）。→ 本机不在白名单内：经本机直连调用时，UA∧IP 合取的 IP 腿按代码必然不通过（预期 403，若先过 key 闸）。
- key 册路径（config.json，只报键名/路径，不打印明文）：`auth_key_files=['data/auth-keys.json']`，`direct_key_files=['data/direct-keys.json']`。**本席在尝试只读 key 册结构时被用户拒绝共享敏感内容（REJECTED_SENSITIVE_SHARING），未查看、未记录任何 key 明文或条目内容，此后未重试。**

## 4. HTTP 探测（全部只读 / 空 body / 假 key，不带真实凭据）

| # | 请求 | 结果 |
|---|---|---|
| R1 | `GET /comfy/admin/registry-status`（无 key、无 NASGateway UA） | **401** `{"error": {"type": "authentication_error", "message": "missing or wrong API key"}}` |
| R2 | `GET`（User-Agent: NASGateway/1.0，无 key） | **401** 同上 |
| R3 | `GET`（NASGateway/1.0 + x-api-key: dummy-invalid-probe-key） | **401** 同上 |
| P1 | `POST /comfy/admin/registry-content-sync`（空 body + NASGateway/1.0 + 假 key） | **401** 同上 |
| P2 | `POST /comfy/admin/registry-content-sync`（空 body、无 key） | **401** 同上 |

解读：
- 401 先于路由（内核 key 闸在 handler 之前），故 R1–R3 / P1–P2 均未触达 `h_admin_registry_status` / `h_admin_registry_content_sync`：**未取得 registry-status 完整响应 JSON，未能验证 UA∧IP 合取腿（403 腿）与 POST 路由业务码（非 404）**。
- POST 返回 401 而非 404：说明该路径已被内核层识别为受保护路由（401 闸先于 404），但这不是「路由已注册」的充分证明——内核 key 闸对任意路径都先返 401 的话同样成立；本席未做对照路径探测，故 POST 路由存在性只能记为「未独立证实」。
- 排查轮次：3 轮（R1→R2→R3），每轮只改一腿（key / UA / key 组合），401 恒定在 key 腿：**未过腿 = 内核 key 腿（无有效凭据可用）**。按任务边界「最多排查 3 轮，仍未过则停并如实报告，不绕过鉴权」——**停止**。未尝试 XFF、未伪造 IP、未改白名单、未用任何真实 key。

## 5. 达标判据逐项判定

| 判据 | 结果 | 依据 |
|---|---|---|
| 进程为新进程（启动晚于施工） | PASS（mtime 间接） | §1：16:05:09 > 15:26:36 |
| `load_state == "ok"` | **FAIL（未验证）** | 401，未触达 handler |
| `rejection_count == 0` | **FAIL（未验证）** | 401，未触达 handler |
| `entry_rejections == []` | **FAIL（未验证）** | 401，未触达 handler |
| `current_registry_sha256 == 725ab5b3…70ca62`（接口返回值） | **FAIL（未验证）** | 401，未触达 handler |
| 独立重算 models.yaml sha256 | PASS | §6：独立重算 725ab5b35269a21c7ce9d20cb833c5d8fc6a2aa992a54f65d5e239f0fa70ca62，与任务给值一致（独立重算，非抄） |
| `effective_semantic_sha256` 存在 | **FAIL（未验证）** | 401，未触达 handler |
| 条目数与三枚 `mode: music` 在生效面 | **FAIL（未验证）** | 401，未触达 handler；仅能确认 models.yaml 文件层面三枚均在（§6） |
| `POST /comfy/admin/registry-content-sync` 路由存在（业务码而非 404） | **FAIL（未验证）** | 401 先于路由，未证实（§4 P1/P2） |

**总判定：验活未通过（BLOCKED）——阻塞在内核 key 腿，无有效凭据可用；未达标项全部是「未验证」而非「已验证不合」。** 在补齐凭据与合规调用者（`sync_caller_ips` 内 IP）之前，不得向 A 侧宣称新接口已验活生效。

## 6. 独立重算（models.yaml：C:/Work/ComfyUI-cu130/ComfyUI/custom_nodes/ComfyUI-RoundAbout/models.yaml）

- 字节数：42763；sha256：`725ab5b35269a21c7ce9d20cb833c5d8fc6a2aa992a54f65d5e239f0fa70ca62`（与任务预期值一致）。
- `mode: music` 命中行：:801、:901、:990 共 **3 行**（另 :797 一处注释含 `mode: music` 文本，非条目行）。
- 三枚条目均在文件内：ace-step-1.5-turbo ✓、ace-step-1.5-turbo-ref ✓、yue2-3b ✓。
- 注：文件层面核对不等于「生效面」核对（生效面以 `entry_names` 为准，未取到）。

## 7. 下一步建议（交主理人裁，不由本席执行）

1. 由主理人/持凭席位在 `sync_caller_ips` 内 IP（当前仅 192.168.31.230，即 A 侧/NAS 网关）上，用真实内核 key + `User-Agent: NASGateway/<ver>` + `x-api-key` 头，复打 `GET /comfy/admin/registry-status`，取完整响应 JSON 对表 §5 五项。
2. 同一调用者发空 body `POST /comfy/admin/registry-content-sync`（仅验证路由与业务码，勿发真实内容），确认非 404。
3. 若 192.168.31.230 不便，则由主理人决定是否临时把本机 192.168.31.148 加入 `sync_caller_ips`（改动申报面属主理人/工程师权限，非本席）后复验。
4. 在上述复验 PASS 前，A 侧 #12 回执不宣称「接口已验活」；可宣称的仅为：进程已重启（16:05:09）且源 mtime 在进程启动之前、models.yaml 文件 sha256 与预期一致。
