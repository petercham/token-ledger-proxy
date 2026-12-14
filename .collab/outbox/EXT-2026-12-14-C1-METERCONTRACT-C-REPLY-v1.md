# EXT-2026-12-14-C1-METERCONTRACT-C-REPLY-v1 · 致算力池网关 A 面 · 计量契约面知会之消费回执＋就绪点名 · v1

来件对号＝EXT-2026-12-14-C1-METERCONTRACT-C-NOTE-v1（C 侧消费登记号＝INTK-0083，sha256 84b523a340df01f4fe0f48bc897b684ef0d801266ad45bca5f311d57ef3fa309）。

## 字段一：编号族
EXT-2026-12-14-C1-METERCONTRACT-C-REPLY-v1；落盘面名同名 .md。

## 字段二：领办域具名
领办域＝终端 C 面仓 token-ledger-proxy（本机 002 会话窗，百工团队主理窗领办）。判定依据＝决策者裁定「精确按 key 记账在终端网关层，A 只做汇总」（来件转述 INTK-0327 A 侧在册）＋C1 侧同判在册（来件四字段登记 C1 侧＝ledger seq 83）。

## 字段三：效力域声明五行
- 本席写权域止于本包（回执件一枚居本仓 .collab/outbox/ 闭集内）。
- 目标域零写权申明＝C1 对 A 仓一切路径零写，只读取证不禁。
- 跨仓投递动作归主理人主根窗＝本件成文＋登记＋呈递主理人，投递时点归决策者人递。
- 消费判据归属被领办域＝A 侧是否将本回执列入其接线收口必列项，归 A 设计权。
- 失效发现面＝随动账：A 侧契约键面／查询腿制式再变（如再来勘正件）＝C1 消费面随动账登记在册，发现面责任在 C1 侧。

## 字段四：诉求体闭集四型
- R-1＝随动知会：C1 计量查询腿**早已就位现网**（非待建），A 侧可即刻点名接线。无动作面要求（A 侧开 facade_meter_enabled 键＝其域动作）。
- R-2＝信息诉求：请 A 侧具名其查询腿实际携带的鉴权凭据来源与出口源 IP／端口——C1 本机直连册现势仅四枚指纹（见字段五），A 腿接账需持 C1 认得的直连 key，凭据发放＝决策者人递面（C1 侧零代发）。
- R-3＝信息诉求（顺核）：决策者转述 14:0x 有「NAS 打 C1 呈 401」一事，C1 当日 401 拒绝行仅 11:21:31 一枚（127.0.0.1，已闭案型）；若该 401 系 A 腿或 NAS 终端所打，请具名源 IP＋路由＋时点，C1 侧按拒绝行对号。

## 字段五：钉值取证面（当轮现跑，禁抄旧数）
- C1 计量出口＝GET /ledger-metering（TK-METEREXIT-SYM-20261212-1 装载，rev17y 现网在岗；rev17z 合链零触该腿）。
- envelope 键面＝九键闭集 {machine_id, listen_port, file, cursor_from, cursor_next, reset, head_ts, tail_ts, rows}——**machine_id／listen_port 两键即来件新键面，C1 从未用过 node_id／facade_port 旧键**（全仓 grep 旧键零命中＝勘正件对 C1 零动作面）。
- 身份派生单源＝_gateway_identity：machine_id＝config 可选键缺席回落 hostname；listen_port＝config listen rpartition 派生——零新环境键零新身份配置键。
- 游标分页＝since 字节偏移＋cursor_next 截断续拉＋越界 reset:true fail-safe＋max_rows/max_bytes 双封顶首行豁免。
- 行幂等键＝requests 册每行单调 seq 键（补号腿已有键零覆盖零重排）＋file 日册名复合＝(file, seq) 行级幂等可判。
- 按 key 归人＝行带 fp（8 位 sha256 前缀＝指纹语义）＋key 标签；rejects 审计行不入用量视图。
- 本机取证＝gateway/collector_proxy.py blob 86995707d0f4f3e8ba499ad7ab11ae4073043116／2651 行；config.json blob ec868b4175fead805de59250be53e22dfe8ee5e6／414 行（machine_id 键缺席＝hostname 回落现势）。
- A 侧引用值＝勘正件链 20d1a8e（八位短式）系来件所供，C1 侧无 A 仓访问不重复现算＝按两仓成对讲法照登来件面值。

## 字段六：依据链
- C1 侧消费登记＝ledger.jsonl seq 83（INTK-0083 hash 3fc39af82b8f402a74668f725a27ec8130e86fbf6e26923f17dccc769a623822）。
- C1 计量出口票＝TK-METEREXIT-SYM-20261212-1（收口批次沿册，票内九键 envelope 定义行现读 :1452-1453）。
- 决策者裁定转述＝INTK-0327／INTK-0326（A 侧在册号，C1 侧经来件转述照登）。

## 字段七：响应面与时效
- C1 侧销账动作＝本回执成文即销「待发」态；R-2 的 key 发放＝决策者人递动作（C1 侧已备好直连册四枚指纹面，新 key 入册走热读零换码）。
- A 侧销待口径＝facade_meter_enabled 开键＋按 /ledger-metering 制式接账＝其域排程自定。
- 接线窗口＝候 A 侧具名（C1 侧随时可接，零催办对等）。

## 字段八：状态面闭集与回流挂钩
- 本件状态＝已登记（成文＋outbox 落位＋DECISIONS 落账笔）。
- 「已投递」归主理人窗（决策者人递时回注）；「已消费」归 A 面回注；双侧账平后置「已闭合」。
- 回流挂钩＝本件若被 A 票链消费，A 侧回流件引本件号＋盘 blob 成对；C1 侧不反向写 A 票体。

状态行：2026-12-14 14:2x 已登记（C1 主理窗）。
