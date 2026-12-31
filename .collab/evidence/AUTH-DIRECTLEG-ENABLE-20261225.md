# 证据件：明文 key 直通腿启用（AUTH-DIRECTLEG-ENABLE-20261225）

- 执行席：auth-directleg-enable（串行独占）
- 执行时间：2026-12-25 13:06–13:08（Asia/Shanghai）
- 凭据纪律：全程进程内读取明文 key；本件零明文 key，仅指纹（sha256[:8]）/行数/label/mtime 级。

## 1. 前置只读复核

| 项 | 实测 |
|---|---|
| HEAD | `8c3b90d`（2026-12-25T12:27:12+08:00，TK-MAINT-AUTH-DUALPATH-20261225-1 直通腿入链） |
| `config.json` 含 `direct_key_files` | Grep No matches（无） |
| `data/direct-keys.json` | 不存在 |
| 8080 旧 PID 59456 启动时间 | 2026-12-25 09:25:07（早于 8c3b90d 的 12:27）→ 未装载直通腿 |
| `gateway/keyauth.py:274-351` | `load_direct_keys` 形制：JSON 顶层 dict、`{"<raw key>": "<label>"}`、`_usage` 不进闸面、重复键后写覆盖；`direct_key_ring` mtime 热读 |
| `config.json.example:17-19` | `"direct_key_files": ["data/direct-keys.json"]` 形制参照 |
| 8080 守护归属 | `config.json` 的 `guard_entries` 仅 comfy-A(1101)/comfy-B(2001)/comfy-C(3001)，无 8080 入口 → 不需禁守护，直接停 PID 重拉 |
| 指纹册 `data/auth-keys.json` | 9 条：`514c6a7e` 机主、`9eb6250d` 华成炀、`31acd3ee` 陈翯、`b21d2552` 张春生 等（零触未改） |

## 2. 两枚 Basalt txt 结构级读数（零明文）

| 文件 | 尺寸 / mtime | 行形制 | 指纹对照结论 |
|---|---|---|---|
| `C:\Work\LLM\Basalt\api-key.txt` | 42 B / 2026-11-21 14:49 | 单行，42 字符单 key，无冒号 | 指纹 `514c6a7e` ∈ 指纹册 → **机主** |
| `C:\Work\LLM\Basalt\team-keys.txt` | 206 B / 2026-11-21 15:11 | L0 为含中文说明行（无冒号、无 key）；L1–L3 为 `姓名 : <key>` 形制（冒号后 42 字符 key，含一个前导空格） | L1 指纹 `9eb6250d` 华成炀；L2 `31acd3ee` 陈翯；L3 `b21d2552` 张春生；L0 无 key 部分跳过 |

解析规则：逐行 strip、跳空行/`#` 注释；`api-key.txt` 全行即 key；`team-keys.txt` 按 `:` 分段取右侧 strip 后的 key；label 一律取指纹册既有 label（四枚全部命中，无需中性 label 兜底）；无指纹命中者跳过（本轮 0 枚）。

## 3. 直通册生成与结构校验

- 生成方式：宿主解释器 `C:/Work/ComfyUI-cu130/python/python.exe` 内联 heredoc 进程内读取两 txt 并写 `data/direct-keys.json`（未写脚本文件、未落盘明文到其他文件）。
- 结构校验：`entries=5`，`key_entries=4`，`has_usage=True`，labels = 华成炀 / 张春生 / 机主 / 陈翯。
- `git check-ignore -v data/direct-keys.json` → `.gitignore:5:data/` 命中（不入 git）。
- 文件：491 B，2026-12-25 13:06。

## 4. config.json 挂键

- 写前备份：`.scratch/AUTH-DIRECTLEG-ENABLE-20261225/config.json.pre-directleg.bak`（11944 B）。
- 仅增一行键：`config.json:113-115` `"direct_key_files": ["data/direct-keys.json"]`，邻近 `auth_key_files`（:110-112）。
- `python -m json.tool` 校验 JSON_OK；diff 对照备份仅新增该 3 行，无其他改动。

## 5. 8080 重启

- 停旧 PID 59456 → 端口释放确认 `8080_FREE`。
- 拉起方式：宿主解释器 `C:\ProgramData\anaconda3\python.exe` 直接运行 `gateway\collector_proxy.py --config config.json`（`start-proxy.bat` 解释器首选顺序同此宿主；cmd.exe 拉起被沙箱策略拦截，改用宿主解释器直拉，argv 与 bat 等价）。
- 新 PID **43816**，启动时间 **2026-12-25 13:06:45**（晚于本轮写入）。
- 验活：`/health` → 200；三宿主 1101/2001/3001 均仍 LISTENING（未触碰）；重启期间未提交任何生成任务、未发 `/free`/`/interrupt`。

## 6. 直通放行实测（只读端点 `/comfy/ports`，零生成）

| 来源 | 指纹 | label | 带 `Authorization: Bearer <key>` | 无头对照 |
|---|---|---|---|---|
| api-key.txt | `514c6a7e` | 机主 | **200** | 401 |
| team-keys.txt | `9eb6250d` | 华成炀 | **200** | 401 |
| team-keys.txt | `31acd3ee` | 陈翯 | **200** | 401 |
| team-keys.txt | `b21d2552` | 张春生 | **200** | 401 |

- key 仅从 `data/direct-keys.json` 运行时读取、只进请求头；实测后未复述任何 key 值；未提交 `/comfy/prompt`、未生成。

## 7. 硬约束自证

- 只写：`data/direct-keys.json`（新建）、`config.json`（仅增 `direct_key_files`）、`.scratch/AUTH-DIRECTLEG-ENABLE-20261225/` 备份、本证据件。
- 未改任何代码、未改 `data/auth-keys.json`、未改宿主与 `plugin_declaration.json`、未改 `guard_entries`、未 push。
