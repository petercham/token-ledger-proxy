# 更正版续查：当事 key = 指纹 `514c6a7e`（label「机主」）——被拒记录核查（2026-12-27）

- 续查席：auth-samekey-retrospect（只读调查，零改文件、零进程/HTTP/重启）
- **前提更正（主理人 2026-12-27 亲进程内复核）**：用户刚提供的 key 指纹 = `514c6a7e`（label「机主」），在 `data/auth-keys.json` 指纹册与 `data/direct-keys.json` 直通册均在册；实时测试 8080 带 key `/ledger-recent` 与 `/comfy/ports` 均 200、无 key 均 401。`cb34e937` 是另一枚 key 的拒行，与用户这枚无关。
- **错位更正标注**：上一轮报告（含 `.collab/evidence/AUTH-SAMEKEY-LLM-OK-COMFY-REJECTED-RETROSPECT-20261227.md` 首行）以 `cb34e937`（12-24 20:51:25 `data/rejects-2026-12-24.jsonl:55-56`）为“当时被拒”的当事笔——**对用户这枚 key 不成立**。`cb34e937` 当时被拒的事实本身属实，但当事 key 不是 `514c6a7e`。本更正版只核 `514c6a7e`，不推翻 `cb34e937` 被拒笔的记录事实。
- 凭据纪律：全程仅输出 `sha256(raw)[:8]` 指纹、条数、label 与在册状态；未打印/落盘任何明文 key 值；未读 Basalt `api-key.txt` / `team-keys.txt`。

## 首行结论

**无证据支持“用户这枚 key（指纹 `514c6a7e`）当时被拒”**：全仓 14 册 `data/rejects-*.jsonl`（2026-12-14 至 12-27）中 `514c6a7e` 拒行仅 1 行——`data/rejects-2026-12-14.jsonl:1`（2026-12-14 11:21:31，`POST /v1/chat/completions`，ip `127.0.0.1`）；12-24 全日与 12-25 全日拒行计数均为 0。`data/gate-events-2026-12-24.jsonl` 与 `data/gate-events-2026-12-25.jsonl` 中 `514c6a7e` 全部为 `admitted`（3500 与 3808 行，无一非 admitted），12-24 20:40–21:10 窗口 130 行 admitted 含 20:51:25 前后，12-25 上午 08:00–12:06 窗口 948 行 admitted（首行 08:36:11、尾行 12:55:26）。`514c6a7e` 在 `data/auth-keys.json`（mtime 2026-12-21 09:18:30）自始在册，`key_ring` mtime+size 守卫热读（`gateway/keyauth.py:233-259`，无需重启），12-24/12-25 旧进程均可读该册——无证据表明旧进程未装载指纹册/顶闸（见 §三）。

## 一、12-24 20:51 前后：`514c6a7e` 无拒行、持续放行

- `data/rejects-2026-12-24.jsonl` 20:30–21:30 窗口共 3 行：20:48:29 `GET /comfy/status`（fp `none`，seq 72259）；20:51:25 `POST /comfy/admin/split-switch` 与 `POST /comfy/prompt`（fp `cb34e937`，seq 72260-72261）。**无一行为 `514c6a7e`**。
- `data/gate-events-2026-12-24.jsonl`：`514c6a7e` 全日 3500 行，全部 `"event": "admitted"`、route 全部 `/v1/chat/completions`；20:40–21:10 窗口 130 行 admitted（首行 20:41:56 seq 56653，含被拒笔时刻 20:51:25 前后连续放行，尾行 20:58:53 seq 56932）。grep 非 admitted 行：零命中。
- 结论：12-24 20:51 前后顶闸对 `514c6a7e` 持续放行；当时被拒的是另一指纹 `cb34e937`。

## 二、12-25 上午：`514c6a7e` 无拒行、持续放行

- `data/rejects-2026-12-25.jsonl` 08:00–12:06 窗口共 40 行，fp 分布：`none` 36 行、`b0dd1e95` 3 行、`1d0bf146` 1 行。**`514c6a7e` 零命中**；该窗口无 `/comfy/prompt` 拒行（仅 `/comfy/admin/registry-sync` 5 行、`/comfy/history/<id>` 28 行无头轮询、`/v1/models` 3 行、`/v1/chat/completions/control` 3 行、`/` 1 行）。
- `data/gate-events-2026-12-25.jsonl`：`514c6a7e` 全日 3808 行，全部 `admitted`、route 全部 `/v1/chat/completions`；08:00–12:06 窗口 948 行 admitted（首行 08:36:11 seq 63356，尾行 12:55:26 seq 67400，与 `MUSIC3-SPLIT-WINDOW-VERIFY5-20261225.md:24` 的 `514c6a7e` 经 8080 `POST /comfy/prompt` HTTP 200 提交同窗）。
- 结论：12-25 上午（8080 旧进程 PID 59456，09:25:07 启动）顶闸对 `514c6a7e` 持续放行，无任何被拒记录。

## 三、旧进程（09:25 启动）是否可能未装载指纹册/顶闸：未证（且代码面证据指向可装载）

- 指纹册在册时点：`data/auth-keys.json` mtime 2026-12-21 09:18:30，含 `514c6a7e`（9 枚指纹之一）。该册早于 12-24、12-25 旧进程启动，且 `key_ring`（`gateway/keyauth.py:233-259`）按 mtime+size 守卫**逐请求热读**（缓存未命中即重读），不依赖进程启动时装载——旧进程在 09:25 启动后每次请求均可读到 12-21 册面。顶闸代码（`gateway/collector_proxy.py:2690` do_POST、`:3012-3015` do_GET）自 12-08 起在主链，12-25 09:25 进程的源码版本未在本席面前核（零进程约束，未取进程命令行/启动脚本的 commit 锚点）——**该子项未证**；但即便旧进程跑的是 12-22 之前的代码，`auth_ok_decide` 的指纹判定与 `key_ring` 热读形制在 12-11 `1cc01e2` 起已定（`AUTH-DUALPATH-INVEST-20261225.md:92`），`514c6a7e` 在册即放行，与 gate-events 12-24/12-25 全日 admitted 7308 行互证。
- 直通腿装载面：直通腿代码 `8c3b90d`（12-25 12:27:12）与册/挂载（13:06）晚于旧进程——旧进程**未装载直通腿**（已落盘证据 `AUTH-DIRECTLEG-ENABLE-20261225.md:14`）。但 `514c6a7e` 在指纹册在册，直通腿缺席不影响其放行；故“未装载直通腿”不是 `514c6a7e` 被拒的可能解释（且无拒行佐证）。
- 插件侧第二闸装载面：`559baaa`（12-22 11:51:31）退役 `auth_key_middleware`；旧进程 12-25 09:25 启动是否晚于该入链，零进程约束下未取进程启动 commit 锚点——**未证**。但插件侧闸无论在位与否只认插件自持册（`data/comfy-split-leg/gateway_keys.json`，6 枚指纹），与 `514c6a7e` 的顶闸放行证据无关；且 12-25 12:55 `514c6a7e` 经 8080 `POST /comfy/prompt` 获 200（`MUSIC3-SPLIT-WINDOW-VERIFY5-20261225.md:24`），证明旧进程窗口内 `/comfy/*` 对该指纹可达。

## 四、全仓拒行底数（指纹口径）

| 册 | `514c6a7e` 拒行 |
|---|---|
| `data/rejects-2026-12-14.jsonl:1` | 1 行：2026-12-14 11:21:31，`POST /v1/chat/completions`，ip `127.0.0.1`，`key=机主` |
| `data/rejects-2026-12-15` 至 `12-27`（其余 13 册） | 全部 0 |

`514c6a7e` 唯一拒行在 12-14（与 `DECISIONS.md:638-639` 12-14 明文册掩盖欠账/换窗滚册时点同日，`AUTH-DUALPATH-INVEST-20261225.md:95`）；与本任务所指 12-24/12-25 时段无关。

## 五、未证项清单

1. 12-24/12-25 旧进程的启动 commit 锚点（零进程约束，未取进程命令行）——代码面热读证据指向可读册，但进程实际装载版本未证。
2. 用户口述“当时被拒”那一笔的当事指纹/路由/时刻：rejects 全仓无 `514c6a7e` 拒行（12-14 除外），故若属实，其拒行未落 rejects 册（可能经非 8080 入口或未触发拒行写入路径）——本报告未证，不外推；主理人已更正当事 key 为 `514c6a7e`，本报告按更正前提核查完毕。
3. `cb34e937` 被拒笔的当事者身份（拒行无 label）——与用户这枚无关，本报告不再追。
4. 12-14 唯一 `514c6a7e` 拒行（11:21:31）的具体成因（换窗滚册中间态？）——不在本任务时段，未证。

## 自证

- 全程只读：未改代码/配置/册；未发 HTTP；未启停进程；唯一写出本报告（覆盖同名上一轮报告，错位更正已在文首标注）。
- 锚点：`data/rejects-2026-12-14.jsonl:1`；`data/rejects-2026-12-24.jsonl:55-56`；`data/rejects-2026-12-25.jsonl`（08:00–12:06 窗口 fp 分布）；`data/gate-events-2026-12-24.jsonl`（3500 admitted / 20:40–21:10 窗口 130 行）；`data/gate-events-2026-12-25.jsonl`（3808 admitted / 08:00–12:06 窗口 948 行）；`data/auth-keys.json`（mtime 2026-12-21 09:18:30）；`gateway/keyauth.py:233-259`；`gateway/collector_proxy.py:2690,3012-3015`；`559baaa`（2026-12-22 11:51:31）、`8c3b90d`（2026-12-25 12:27:12）；`AUTH-DIRECTLEG-ENABLE-20261225.md:14`（旧 PID 59456 启动 09:25:07）；`MUSIC3-SPLIT-WINDOW-VERIFY5-20261225.md:24`（12:55 `514c6a7e` `/comfy/prompt` 200）。
