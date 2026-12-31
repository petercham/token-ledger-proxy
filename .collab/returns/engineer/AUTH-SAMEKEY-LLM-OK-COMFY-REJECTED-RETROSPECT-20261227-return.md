# 回流件：AUTH-SAMEKEY-LLM-OK-COMFY-REJECTED 复盘（2026-12-27）

- 席位：auth-samekey-retrospect（工程师席·只读调查）
- 证据件：`.collab/evidence/AUTH-SAMEKEY-LLM-OK-COMFY-REJECTED-RETROSPECT-20261227.md`
- 类型：完成（只读定谳；未改代码/配置/册，零进程/零 HTTP/零重启）

## 首行结论

当时被拒的真正原因是 **8080 内核顶闸的指纹腿查 `data/auth-keys.json` 未命中**（已证笔：12-24 20:51:25 指纹 `cb34e937` 的 `POST /comfy/admin/split-switch` 与 `POST /comfy/prompt` 均 401，`data/rejects-2026-12-24.jsonl:55-56`），且当时**不存在直通腿**（代码 `8c3b90d` 12-25 12:27 入链、册 `data/direct-keys.json` 与 `config.json` 挂载 13:06 才启用、8080 09:25 旧进程未装载）；现在双腿已闭合：`keyauth.py:407-413` 指纹腿先、直通腿后，任一命中放行，同一 key 经 LLM（`/v1/*`）与 ComfyUI（`/comfy/*`）共用同一顶闸均放行；**127.0.0.1 不豁免**（probe 白名单仅 GET 五条只读路由 ∧ IP ∈ `probe_allow_ips`，现行仅 `192.168.31.230`）；主理人 LLM 调用**经 8080 顶闸转发 8787**（`collector_proxy.py:2690` 顶闸在分流前、`:2738-2747` 转发），能通 = 顶闸指纹放行，非绕过。

## 定谳摘要（文件:行号 / 提交 / 时间锚点）

| 问题 | 定谳 | 锚点 |
|---|---|---|
| 被拒层级 | 内核顶闸指纹未命中；插件侧第二闸 12-22 `559baaa` 已退役，`split_gateway.py` 零在位（仅 `:5430-5435`、`:7654-7661` 注释残壳）；头形制排除（拒行 fp 已算出） | `collector_proxy.py:2690`；`keyauth.py:384-409`；`data/rejects-2026-12-24.jsonl:55-56` |
| 时间线 | 直通腿代码 12-25 12:27 入链；册 mtime 13:06:34；`config.json` 挂载 13:06:36；8080 13:06:45 重启。上午四缺其四 | `git show 8c3b90d`；`stat`；`AUTH-DIRECTLEG-ENABLE-20261225.md:12-14,46` |
| 127.0.0.1 豁免 | **否**。`_AUTH_ALLOW`（`:1501-1503`）按路径豁免与 IP 无关；`_PROBE_ALLOW_ROUTES`（`:1517-1518`）GET-only ∧ `probe_allow_ips`（`config.json:117-119` 仅 192.168.31.230）。`client_ip`（`:304-308`）仅审计/白名单输入 | `collector_proxy.py:304-308,1501-1535,2690,3012-3015` |
| 校验链顺序 | `raw_key`：`Authorization` 优先（剥 `bearer `）→ `x-api-key` 次之（`keyauth.py:51-62`）；指纹腿 `sha256(raw)[:8]` 查集（`:407-409`）→ 直通腿 `_direct_key_hit` 逐枚 `hmac.compare_digest` 全比（`:354-368,410-413`）；`auth_ok` fail-closed（`:371-381` 异常→False）。明文零落盘/落日志：拒行只记 tag/fp/ip/route（`:2703-2707`） | `keyauth.py:51-62,354-413` |
| LLM 真实路径 | 经 8080 顶闸 → `urlopen(upstream + path)` 转发 8787，`Authorization` 原样透传；`gate-events-2026-12-25.jsonl` 中 `514c6a7e` admitted 3808 次证实经 8080 | `config.json:6-7`；`collector_proxy.py:2690,2738-2747` |
| 现行兼容 | 双腿析取 + 两册在盘：`data/auth-keys.json` 9 枚（含 `514c6a7e`）+ `data/direct-keys.json` 4 枚（含 `514c6a7e`）；13:06 启用实测四枚 `/comfy/ports` 带 key 均 200 | `keyauth.py:407-413`；`config.json:110-115`；`AUTH-DIRECTLEG-ENABLE-20261225.md:49-58` |

## 未证项（禁止粉饰）

1. 12-25 上午“ComfyUI 流程测试被拒”那一笔的当事 key/路由/时刻：上午 rejects 无 `/comfy/prompt` 拒行、`514c6a7e` 全日零拒行；已证拒绝笔为 12-24 `cb34e937`。
2. 截图 key 与 `514c6a7e` 的同一性：用户原话称相同，本席未读截图明文（凭据纪律），仅以两册在册作代码级论证。
3. 12-25 上午 8080 旧进程（PID 59456，09:25 启动）是否装载了 12-22 插件闸退役代码——零进程约束下未核；不影响已证拒绝笔的定谳（上午 rejects 无 fp 在册的 `/comfy/*` 401 行）。
4. `cb34e937` 为何从指纹册消失（12-12 在册 → 12-14 滚册丢失，删除动作记录未见）。

## 交付

- 证据件：`.collab/evidence/AUTH-SAMEKEY-LLM-OK-COMFY-REJECTED-RETROSPECT-20261227.md`
- 本回流件
- 自证：全程只读；册面仅输出指纹/计数/label/mtime/字节数；零明文 key 入任何文件；未触 `docs/`、未改代码。
