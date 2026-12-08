# QA 独立验收结论件：rev17q 鉴权闸 + 契约吸收（DEPLOY-QA-GATE 闸）

- 工单：.collab/tickets/QA-ACCEPT-REV17Q-20261208.md
- 验收席位：qa-5
- 验收对象：在岗 8080（PID 624）= gateway/collector_proxy.py，GATEWAY_VERSION=rev17q（:90）
- 日期：2026-12-08
- 方式：对在岗 8080 实况黑盒（urllib + raw socket 双通道）；未改代码、未动 config、未重启 8080
- 探针件：.scratch/QA-ACCEPT-REV17Q-20261208/probe.py（只读；输出只打 key 指纹/label，绝不打明文）

## 判词

**可放行。**

六项验收全部通过；401 报文字节对等全部成立；真 key 面 4 把生产 key（含无 label 那把）× 双 header × 三径共 24 组请求零 401；回归 68/68 与 15/18 均与基线吻合、无新增恶化；全程零断连。附 4 项 P3 级观察（非阻塞，见「观察项」），不构成换窗障碍。

## 逐项证据

### 0. 在岗态基线 ✅

- `netstat`：`TCP 0.0.0.0:8080 LISTENING 624`
- `GET /capabilities` → 200，`"version": "rev17q", "listen": "0.0.0.0:8080", "upstream": "http://127.0.0.1:8787"`（GATEWAY_VERSION 自报面在 /capabilities；/gateway/status 载荷为 unified-status schema，不含版本字符串，属设计）
- config.json（只读）：`auth_key_files=["data/auth-keys.json"]`；**无 absorb_engine_contract 键 → 缺省 false**（代码 :1162/:1235 读 `cfg.get("absorb_engine_contract")` 缺省假）
- 键册装载确认（经探针读生产 data/auth-keys.json 原文件）：4 条全 ASCII key（len=42），label 三条中文（华成炀/陈翯/张春生）＋一条无 label；指纹 9eb6250d/31acd3ee/b21d2552/514c6a7e，与 config key_labels 映射一致

### 1. default-deny 面 ✅

白名单十径免 key GET 全 200：
`/capabilities /v1/capabilities /gateway/status /ext.json /monitor /monitor.js /monitor.css /monitor-sprite.svg /ext.js /health` → 10/10 = 200

非白名单免 key GET（urllib，body 与常量**逐字节相等**判定）：

| 路径 | 状态 | body 字节对等 401 |
|---|---|---|
| /metrics | 401 | True |
| /unload | 401 | True |
| /v1、/v1/、/v1/chat、/v1/completions | 401 | True |
| /v1/models/xxx、/v1/chat/completions/ | 401 | True |
| /v1/../../（怪异） | 401 | True |
| /V1/MODELS、/Health（大小写变体） | 401 | True |
| /monitor/../metrics | 401 | True |
| /prompt /history /api /v1beta/models | 401 | True |
| /health/、/monitor/ | 401 | True |
| //health | 200 | —（见观察项②） |

raw socket 补测（路径归一化面）：`//v1/models`、`//metrics`、`/./metrics`、`/./health`、`/%68ealth`、`/upstream/secret`、`/v1/models/key` → 全部 401 字节对等。

免 key POST：/v1/chat/completions、/v1/messages、/v1/models、/unload、/prompt、/queue_prompt、/history → 全部 401 字节对等。

key 形态试探（GET /v1/models 免 key 面）全部 401 字节对等：
- 假 Bearer、`"Bearer "`（空）、裸 `Bearer`、`Basic dXNlcjpwYXNz`
- 假 x-api-key、空 x-api-key
- 超长 key（sk-+4096 个 a）
- 双 header 冲突（假 Bearer＋假 x-api-key）

**rev17o P0 回归点（非 ASCII key）**：urllib 客户端拒发非 ASCII header（UnicodeEncodeError 在客户端），改 raw socket 直发 UTF-8 字节 `Authorization: Bearer sk-中文键不存在` → **HTTP/1.1 401 Unauthorized，body 字节对等，连接干净关闭**——auth 路径异常不落连接层（rev17p fail-closed 契约成立，对在岗真身验证）。

401 报文常量比对：`{"error": {"type": "authentication_error", "message": "missing or wrong API key"}}`——全部 401 响应的 body 与该常量 `bytes ==` 判等通过（urllib 面）/包含判等（raw 面）。

### 2. 真 key 面 ✅（红线：直接用生产键册原文件）

探针直接 `json.load` 生产 `C:/Work/Projects/token-ledger-proxy/data/auth-keys.json`（中文 label 原形态，未自造任何夹具、未打印 key 明文）。

4 把 key（含无 label 的 fp=514c6a7e）× {Bearer, x-api-key} × {GET /v1/models, POST /v1/chat/completions, POST /v1/messages} = 24 组 → **全部 200，401 计数 = 0**。
（chat/messages 用小请求 model=qwen3.8-flash-next-iq3_s、content="ping"、max_tokens=1）

header 冲突语义：假 Bearer＋真 x-api-key → 401；真 Bearer＋假 x-api-key → 200。与 `_raw_key`（:675 `Authorization or x-api-key`，先 Authorization）实现一致，见观察项④。

### 3. NAS 契约面不回归 ✅

- config.json 无 `absorb_engine_contract` 键 → 缺省 false（代码注释 :888「default false = pure passthrough, zero behaviour change」与 :1235 读法一致）
- chat 小请求 200：响应体无 `"code"`、无 `"param"` 注入字段（body 头部为标准 chat.completion）
- 溢出形态观察（小 prompt＋max_tokens=300000 > n_ctx 262144，不做大 prefill）→ 400：
  `{"error": {"type": "invalid_request_error", "message": "request exceeds the context window: prompt (53 tokens) + max tokens (300000) exceeds the context (262144); requests are never truncated. Send a ...`
  ——透传引擎现态措辞，无合成包壳、无额外字段，与 fork 现态一致
- 主套 INTK-0080 C/C2 静态＋行为锁（closed-set 字段集）本次 68/68 内全绿，交叉印证

### 4. 回归 ✅

- `python tests/selftest_proxy.py` → **68/68 PASS**
- `python tests/selftest_gateway_status.py` → **15/18 PASS**；失败三项＝GS-2 row keys（多出 engine_live）、GS-4「gate off + engine slots 4 -> available 3」、GS-5 declared row keys closed set——**与工单挂账基线（rev17m engine_live）逐项吻合，无新增恶化**

### 5. 零断连红线 ✅

全部试探（含非 ASCII raw socket、超长 key、怪异路径）后：
- `netstat`：`0.0.0.0:8080 LISTENING 624`（PID 未变＝未重启）
- `GET /capabilities` → 200 `"version": "rev17q"`
- 结束前后 /gateway/status、/health 均正常应答

## 观察项（P3·非阻塞·供工程席知悉，不影响放行）

① **HEAD/OPTIONS → 501 而非 401**：BaseHTTPRequestHandler 无 do_HEAD/do_OPTIONS，501 在派发到 auth 闸之前发生；不转发上游、不暴露数据、连接干净。若要求「仅 OPTIONS/HEAD 也须 401 字节对等」则形式未达——实质无泄露，定为观察。

② **`//health`、`//ext.json`、`//monitor` 免 key → 200**：本地 monitor 处理器在 auth 闸之前应答且归一化前导双斜杠，body 与白名单公开路由完全一致（`{"ok":true}` 等）。暴露内容＝白名单公开内容，无白名单外数据泄露（`//metrics`、`/./metrics` 均正确 401）；但闸的字符串精确匹配与本地路由归一化不完全同轨，建议工程席知悉。

③ **白名单径免 key POST 被透传上游**：`POST /ext.json`、`POST /monitor` 过闸（白名单不分方法）后转发上游，上游回 404。面极小（十径皆公开路由），无副作用迹象；记录知悉。

④ **双 header 语义**：Authorization 在场时优先、x-api-key 被忽略（假 Bearer＋真 x-api-key＝401）。与实现及自测一致，属既定语义，记录以防接入方误配。

## 阻塞项清单

无。

## 过程记录

- 12:0x 落盘骨架 → 基线（netstat/config/键册装载）→ urllib 探针全量（.scratch/QA-ACCEPT-REV17Q-20261208/probe.py）→ raw socket 补测（非 ASCII key、路径变体、HEAD/OPTIONS 原始响应、//health body 对比）→ POST 免 key 补测 → 两套回归 → 终检 netstat＋/capabilities。
- 探针输出全程不含 key 明文（只 fp8＋label）。
- 未触碰 gateway/、tests/、config.json、data/auth-keys.json 的写操作；未重启 8080（PID 624 全程未变）。

## 投递前对账

本件不引用 claim 登记表（claim-commitment-governance templates/claim-register.md）内主张——槽行义务不适用，如实登记：不适用（非引用面投递）。
