# QA 独立复核：机主 key HTTP 400 排查件

MASTERKEY-400-QA: FAIL-带必改

- 复核席：QA 席（masterkey400-qa），独立复算，未改任何代码/配置/账本，未重启进程，未回显明文凭据（只用 fp）。
- 复核对象：`.collab/audits/INVEST-MASTERKEY-400-20261231.md`（架构席 masterkey400-arch）。
- 复算口径总则：脚本 `C:/Work/Projects/token-ledger-proxy/.scratch/MASTERKEY-400-QA/recompute.py` 全量 JSON 解析两日账本与 rejects 册（不采信架构席数字）；当日账本已在架构席 12:44 读取后继续追加，故当日计数以文件前 36,801 行前缀快照复现（末行 ts=2026-12-31 12:44:47、seq=1128713）；代码现读 HEAD `9497112`（`git rev-parse` 核实，与声称一致）；对话行判别＝带 `model_alias` 字段（与架构席同口径）；`error` 键缺失视为成功行（见必改 2）。

## 一、逐项复算结果

### 1. 机主当日/前日行数与 400 数 — 一致

| 口径 | 架构席声称 | QA 复算 | 一致 |
|---|---|---|---|
| 12-31 机主全部行 | 2,313 | 前缀快照 2,313（对话 2,313，无 error 键 2,311，error=400 2） | ✅ |
| 12-31 机主 400 明细 | 01:09:17 seq 1095584 原文 386,375、prompt 字段 0；12:42:21 seq 1128595 prompt 字段 408,752＝原文 408,752 | 两行逐字段复读一致；两行 `upstream_error` 均为逐字超窗句式 `request exceeds the context window: prompt (N tokens) leaves no room to answer in the context (262144); requests are never truncated`（`invalid_request_error`），cached=0、gen=0、gen_ms 94 / 1,030；12:42:21 prompt 字段与原文解析值逐值相等 408,752 | ✅ |
| 12-30 机主全部行 | 1,772（对话 1,769，成功 1,762，400 共 10） | 1,772（对话 1,769，非对话 3 行无 error 键；无 error 键 1,762，error=400 10） | ✅ |
| 12-30 机主 400 原文 prompt 范围 | 263,737–449,173 | 10 行逐行复读：401,950 / 305,479 / 263,737 / 310,912 / 306,240 / 291,862 / 270,315 / 266,037 / 297,757 / 449,173，prompt 字段全 0，ts/seq/gen_ms 全吻合 | ✅ |

修复提交 `69a7b49` 现读 `git log`：2026-12-31 08:37:57，与声称一致；提交数 861 与 §四 一致。

### 2. 08:30–08:50 窗口 — 一致（右界粒度未声明，见观察 1）

- 陈翯（`31acd3ee`）：68 行对话，66 行成功（prompt 44,449–153,979），恰 2 行 400：08:40:08 seq 1115928 prompt 475,634、08:40:29 seq 1115953 prompt 475,690，prompt 字段与 upstream_error 原文逐值相等，cached=0、gen=0、gen_ms 61 / 77 — 与声称逐值一致。
- 机主（`514c6a7e`）：error=400 为 0 行，prompt 范围 37,867–238,771 — 与声称一致；行数：含 08:50 整分钟得 196（声称值），闭区间 `<=08:50:00` 得 190；零 400 与 prompt 范围两口径不变。
- 08:38:18 seq 1115807：陈翯行 prompt=151,380（cached 150,151、gen 75）— 与声称逐值一致；08:38:28 seq 1115858 陈翯 prompt=153,979 — 一致。

### 3. 两日 error 分布与 262,144 阈值分界 — 一致

- 两日全部 46 行 error=400（当日 15 + 前日 31），逐行 `upstream_error.message` 全部逐字命中超窗句式，非超窗型 0 行；46 行均无 `synth` 键、均带 `upstream_error`。
- 成功行（无 error 键）prompt 恒 ≤262,144：12-31 机主 max 242,909、陈翯 max 246,519；12-30 机主 max 258,867、陈翯 max 249,035；>262,144 数均为 0。
- 带 `error` 键的行 error 取值仅 400（见必改 2 的表述订正）。

### 4. 网关本地 400 产点 — 功能定谳成立，但架构席漏报（必改 1）

现读 `gateway/collector_proxy.py` 全枚举 `_send_fixed(` 调用点 24 处与全仓 `return 400` / `send_response` 检索：

- 对话中继路径无本地 400 产点 — 成立：do_POST 顶闸鉴权失败 `_send_fixed(401,...)` :2957（rejects 落账 :2955）、do_GET 401 :3387；门处理器/上游不可达 502 :2589/2609/2627/2641/2701/2706；主路异常兜底 502 :3302；GET 兜底 502 :3496。引擎非 200 经 `except urlerr.HTTPError`（:3244）`rec["error"]=e.code`（:3245）原样 `_send_fixed(e.code, e.headers, data)`（:3295），`resp.status != 200` 直接读路径同理（:3228–3241）；记账捕获点 `_capture_upstream_error` :2383、写入点 :3285；`_overflow_prompt_tokens` :2234、写入点 :3233 / :3292–3294 — 行号与声称全部现读吻合。
- **漏报**：网关本地 400 产点实有 8 处，均在鉴权后的只读账本/计量面参数校验：`_ledger_page` :1705 / :1713（`limit`/`before` 非整数）、`_ledger_rejects_page` :1849 / :1857（同）、`_metering_exit_payload` :1983 / :1991 / :1994 / :1997（`stream`/`since`/`file` 校验），经 `_send_fixed(status, ...)` :3419 / :3428 / :3449 发出。架构席 §2.1「`grep _send_fixed\(4` 无任何 400/403/429 本地发送」字面为真（其 grep 模式只覆盖字面量 `_send_fixed(4`），但漏了经变量 `status` 发出的 400 与 `_ledger_page` 族 `return 400`；§1.4「网关本地拒单只产 401（鉴权）与 502（上游不可达/处理器异常），从不产 400」与 §2.3 判据 (b)「网关代码无 400 本地产点」均不成立（绝对表述）。
- 影响面：不改变「对话面 400 ＝ 引擎超窗透传」定谳 — requests 账本 400 行全部带引擎原文且只由对话中继路径落账；本地 400 仅发生在 GET `/ledger-recent`、`/ledger-rejects`、`/ledger-metering` 的畸形查询参数场景，不入 requests 账本。但架构席须收窄表述（见必改 1）。

### 5. `keyauth.py` 鉴权无 fp/标签分支 — 一致

- `auth_ok_decide` :384–413 现读：`ring and fp in ring` → True，否则 `_direct_key_hit(raw, cfg)` 逐枚 compare_digest；无任何 fp/标签条件分支。
- `key_identity` :65–108（标签优先 key 册内嵌 label、回落 `cfg.key_labels[fp]`，仅归因）、`face_of` :116–139（indirect 判定，注释明示 never feeds a gate decision）、`direct_key_ring` :310 — 行号与功能描述一致。
- `collector_proxy.py` 转发/改写/重试谓词现读：别名改写 :3002–3008（`kind=="openai" and _retry_config(cfg)` + `_rewrite_predicates`）、补键 :3024–3029、兜底重试 :3128–3168 与 `_retry_predicates` :2338–2359（code/path/已发字节/开关/canonical/req_model/retried/fit_hit）、`_forward_headers` :2478–2485 — 均无 fp/标签分支，与声称一致。
- `config.json` 现读：`key_labels = {514c6a7e: 机主, 9eb6250d: 华成炀, 31acd3ee: 陈翯, b21d2552: 张春生}`、`auth_key_files = [".keys/auth-keys.json"]`、`direct_key_files = [".keys/direct-keys.json"]`、`upstream = "http://127.0.0.1:8787"`、`alias400_retry = true`、`absorb_engine_contract = null`、`upstream_error_capture = true`、`upstream_error_max_bytes = 512` — 与声称一致（`.keys/` 未读）。

### 6. rejects 册 — 一致

- 12-31 前缀快照 35 行全部 `fp:"none"`、`error:401`、`auth_reject:true`；12-30 共 190 行全部 401，其中机主 2 行、陈翯 3 行，ts 13:00:28–13:04:12、route `/v1/chat/completions` — 与声称一致（现文件已追加至 36 行，新增一行 12:47:14，与快照时点差一致）。

## 二、必改项（架构席应订正处，共 2 条）

1. **§2.1 / §1.4 / §2.3(b)「网关本地从不产 400」漏报订正（判据级）**：现读发现 8 处本地 400 产点（`_ledger_page` :1705/:1713、`_ledger_rejects_page` :1849/:1857、`_metering_exit_payload` :1983/:1991/:1994/:1997），经 `_send_fixed(status, ...)` :3419/:3428/:3449 发出；另 `_send_fixed` 变量 status 点（:2574/:2581/:2631/:2648/:2857/:2905/:2914/:2917/:3193/:3295/:3482/:3489）系上游/门 handler 声明状态透传，未在架构席枚举内。须订正为「对话中继路径（do_POST 主路）无本地 400 产点；网关本地 400 仅存在于鉴权后只读账本/计量面参数校验」，并将 §2.3 判据 (b) 相应收窄；「截图 400 = 引擎透传」定谳不受影响（requests 账本 400 行全带引擎 `upstream_error`，本地 400 不入 requests 账本）。
2. **§1.1 表头与 §1.1 注「error==None（成功）/error 取值只有 None 与 400」表述订正**：成功行无 `error` 键（显式 `error:null` 行数为 0）；带 `error` 键的行 error 取值仅 400。计数数值不受影响（架构席实际按「无 error 键」计数），但表头定义应改为「无 error 键（成功）」，§1.1 注改为「带 error 键的行 error 取值仅 400」。

## 三、观察（不判必改）

1. 08:30–08:50 窗口右界粒度未声明：含 08:50 整分钟得机主 196 行、闭区间 `<=08:50:00` 得 190 行；零 400 与 prompt 范围（37,867–238,771）两口径一致。
2. 当日账本为 12:44 前缀快照（36,801 行，末行 12:44:47）；现文件已继续追加（复算时 37,026+ 行、机主 2,348 行、rejects 36 行），架构席已声明快照时点，复算以前缀复现无差异。
3. §5.1 链中 141,522 起始值与「首行 prompt 34,206 cached 基线」未复算（非判据面）；151,380 与 153,979 两关键值已逐值复核。

## 四、结论

账本数字（机主当日 2,313 行 / 400 共 2 行、前日 1,772 行 / 400 共 10 行、08:40 窗口陈翯恰 2 行 400、46 行全超窗同型、成功行 prompt 恒 ≤262,144）与代码行号（透传 :3295、捕获 :2383/:3285、解析 :2234、鉴权 :384）经 QA 独立复算全部成立；「机主 key 无特殊分支」「截图 400 = 引擎超窗透传」功能定谳成立。唯一实质缺陷为架构席 §2.1/§1.4/§2.3(b) 漏报本地只读面 400 产点（必改 1）与 error 取值表述不严（必改 2），订正后方可 PASS。
