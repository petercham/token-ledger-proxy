# EXT · C 侧（002 机 C 网关 8080 维护面）· comfystatus schema 形变致上游消费断链对账工单（2026-12-16）

体例＝百工他域工单规范卷八字段（沿本仓 EXT 惯例）。本件所称「A」＝NAS 算力池网关侧（192.168.31.230·本仓会话）；「C」＝002 机（192.168.31.148）C 网关 8080 维护面。输入源＝A 侧 2026-12-16 当轮驻窗监测三 FAIL 取证读数 + 前任工程师实例 I0C 多凭据对照排除表（全文自包含照录于字段四/五，不依赖任何外部件）。

## 字段一：编号族

件号＝EXT-2026-12-16-C-A-CGW-COMFYSTATUS-SCHEMA-RESTORE-v1（append-only，修订走件尾 rev 段滚版）。一号一单：诉求项 R-1/R-2 同领办域同响应面＝并单合规，逐项可独立销账。落盘面名＝EXT-2026-12-16-C-A-CGW-COMFYSTATUS-SCHEMA-RESTORE-v1.md（与件号同形制）。

## 字段二：领办域具名

领办域＝**C 网关 8080 `/comfy/status` 接口的 JSON schema 契约定义与实现方**（贵侧 API 文档 v3 §2.9 在册口径的 status 活数据主查询面的回包形态）。发起域＝A（NAS 230 侧，本仓会话）。判定依据＝问题落在贵侧 8080 上 `/comfy/*`生成域的 `/comfy/status`端点响应体结构是否符合在册约定上=A 侧对该接口零写权但受其约束需按期望格式解析候选节点。

## 字段三：效力域声明五行

行一＝本席写权域止于本仓（.collab/outbox）。行二＝对 002 机与贵面仓内一切路径零写申明；只读取证在册（HTTP GET/Bearer token探测均零写）。行三＝跨仓投递动作归主理人主根窗（我域义务止于成文＋登记＋呈递主理人）。行四＝消费判据归属被领办域（status面 schema何者应恢复旧格式或新格式是否定态=贵侧给值后 A 侧自决适配策略）。行五＝失效发现面＝随动账各自负责。

## 字段四：诉求体闭集四型

**现象段（A 侧三轮驻窗探针实测·逐字节同值无变化·照录）**：

1. **背景事实**＝A 侧 NAS 算力池网关（容器 cpg-gateway-a）的 comfy 容量供给面依赖贵侧 `GET http://192.168.31.148:8080/comfy/status`(Bearer FACADE_TOKEN鉴权臂)返回的 ports[]逐端口行结构以识别可用生成节点 machine_id+vport+role=="D"三元组在场才能登候选行进入后续代发流程。此口径源于贵侧 API 文档 v3 §2.9 在册定义。
2. **真实测得读数（2026-12-16 05:4x–06:1x HKT 窗·eng-subdualfix-repro 实例驻窗三轮监测各间隔约 9min×3）**＝raw body JSON 始终为变形聚合形：
   ```json
   {"segments": [{"role":"D","instances":1,"in_flight":0}, {"role":"T","instances":1,"in_flight":0}, {"role":"V","instances":1,"in_flight":0}], "role":"local-split","last_good":"gen-image"}
   ```
   len=315。**关键缺位三项全部缺席**：**无 ports[]数组／无 machine_id 键／无 in_flight map（key 为字符串 vport 的结构）**——与 v3 §2.9 期望形完全不符。
3. **合格标志三连判据**＝status==200 ∧ keys(ports)==true ∧ any(port.role=="D") → **FAIL×3 连续全败**。原始证据留盘 `.scratch/SUBFIXDUALQA/out_rr_probe[2-4].txt`（每枚 raw body 逐字节相同），回执§九索引在案。
4. **归因排除（凭据假说证伪）**＝前任工程师实例 I0B/I0C 两段已做凭据对照实验：仅 Bearer FACADE_TOKEN臂（fp8=2818a2b4len53）获 200 有效回包；upstream002-key/subtok-comfy/noauth/apikey-bearer-mismatch四面皆 401 auth_error invalid_key/wrong_api_key。**因此「按凭据过滤导致形态差」假说不成立**——非权限隔离所致而是贵侧部署了不同版本的代码或配置变更引发结构漂移。
5. **定性**＝A 网关自身行为链全程正常（sweep_facade消费端逻辑未改零触碰）；断点在环外 C 侧`/comfy/status`响应体 schema已偏离 v3 §2.9 口径至无法被 A 侧解析的程度 = 端到端链路阻断坐实（candidate rows恒 0→place()pool_full 503前置拒绝而非进入带前缀提交流程验证点）。

**〔R-1·确认部署状态〕** 请贵侧核查：①是否有近期代码提交涉及 `/comfy/status` handler 的实现改动？②若有，是否已重启服务并加载新版本进程？③当前运行的实际版本 tag/commit_id是多少？若未生效则请确认预计生效时间。

**〔R-2·明确期望格式〕** 若贵侧确将 segments 聚合作为新标准长期运行，请提供新版 schema 完整示例供我方评估改造成本（注：此属额外工作量非必须选项）。否则请优先确保恢复 v3 §2.9 旧格式：ports[{vport:int, role:str("D"/"T"/"V"), open:bool, upstream_up:bool, gpu_bind:list?, vram_gb:num?, speed_bias:num?}],machine_id:str,in_flight:{str_vport:num}至少包含 D/T/V 各一行且 role=="D"行存在。等价自查命令（贵机本机可直跑）：

      curl -s -H "Authorization: Bearer $FACADE_TOKEN" http://127.0.0.1:8080/comfy/status | jq .

看输出是否含ports[]与machine_id两顶层键及ports内至少一个 role=="D"条目。

- 闭集外自造＝无。

## 字段五：钉值取证面（全部证据在册具名）

- 时间窗＝2026-12-16 05:4x–06:1x HKT（eng-subdualfix-repro 实例三轮驻窗监测周期）。
- 关键钉值＝①I0C 多凭据对照表（bearer-facade 唯一 200 臂 vs 其他三面均 401）`.scratch/E2EBIZ2QA/nas.sh`执行产物`.scratch/SUBFIXDUALQA/out_i0c_cstatus.txt`头段；②驻窗探针三 FAIL原文`.collab/receipts/2026-12-16-DEV-CGW-SUBFIXDUAL-FIX-施工回执-eng-subdualfix-v1.md`§九 + `.scratch/SUBFIXDUALQA/out_rr_probe[2-4].txt`逐字节同值记录；③E2EBIZFORM判词件在册旧形 len=303含 role D 行实例（vport 1101）＋RERUN-B4判词「comfy恰 1 行 AI-Space002:1101」历史档对照。
- A 侧请求体指纹零明文纪律贯穿全程：FACADE_TOKEN/X-Plugin-Token等值只报 fp8指纹集中存放令口径——过程件禁携带实值引 key-fp-register专件锚即可；token探针经 shell 变量管道取值禁 echo。
- 贵域侧等价自查命令见上文 R-2 字段（jq格式化版便于肉眼比对）。

## 字段六：依据链

A 侧 2026-12-16当轮真实开火验收判词件（.collab/audits/E2E-BIZFORM-acceptance-2026-12-16.md·QA席 qa-e2e-biz3署名·git 链上 blob sha256前 8随证件在盘）＋REV62-SWAP-rollout票§二工序真源（镜像构像与 NAS容器换轮流程先例）＋dev-discipline§一.3 deploy-gate§二硬门条文（派席违例纠偏义务载于 facts滚记笔）。每枚引用皆以⟦ ⟧逐字转述关键句，如「status面定位活数据主查询面」（EXT-LISTEN-GAP rev-2 :79）、「A网关消费契约断链」（本现象段.2/.5）。

## 字段七：响应面与时效

- **候对方回执口径＝两要素给值式**：回执只需以下两项——①R-1给值（是否有改动/是否已生效/版本号/tag/commit_id/预计生效时间）；②R-2给值（确认恢复 v3 §2.9旧格式或提供新格式示例供评估）。回执落贵方 outbox＝投递归主理转递窗一次性携带全文。
- 时效＝随贵面下一收口拍／汇链窗等具名窗口；禁"尽快"类不可判值。
- 我方随动＝R-1/R-2给值后 A 侧按值决定是否继续等待旧格式或启动改造分析另立适配票；条件满足后经 eng-subdualfix-r 接续投 R 段换轮+B/C/D验收流完成联调终验。

## 字段八：状态面闭集与回流挂钩

- 本件状态＝**已登记**（本席成文＋落盘 outbox；「已投递」归主理转递窗回注；「已消费」归 C 面回注；「已闭合」＝双侧账平后置）。
- 回流挂钩＝本件被 A 侧票链/消红账消费时引用本件号成对；工单件不自列候裁批次编排类不上楼。

（件尾自哈希登记＝sha256(本行之前全文)见下行）

本件自哈希登记＝sha256(本行之前全文)＝**0209659a**

---

