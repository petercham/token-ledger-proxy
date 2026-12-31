# EXT · C 网关 8080 · 生成域查询面 status_exposure.expose白名单启用需求（2026-12-16）

体例＝百工他域工单规范卷八字段（沿本仓 EXT 惯例）。发起域=A（NAS 算力池网关侧，本仓会话）；领办域=C（终端统一网关维护方）。输入源=A 侧 2026-12-16当轮驻窗监测三 FAIL 取证读数 +API-DOC v4§2.9/§7条款引用 + backend-plugin-contract.md rev-EXPVIZ节原文照录于字段四不依赖外部件。

## 字段一：编号族

件号=EXT-2026-12-16-C-A-CGW-COMFYSTATUS-EXPOSE-WHITELIST-v1（append-only，修订走件尾 rev段滚版）。一号一单诉求项 R-1/R-2同领办域同响应面=并单合规逐项销账。落盘面名=EXT-2026-12-16-C-A-CGW-COMFYSTATUS-EXPOSE-WHITELIST-v1.md与件号同形制。

## 字段二：领办域具名

领办域=C侧ComfyUI分段网关8080对外服务提供方（贵方面前API-DOC v4§2.9的/query/status接口的schema定义与实现方）。判定依据=A侧需逐实例身份三元组用于候选节点寻址而默认缺省态零身份外露致解析断链。

## 字段三：效力域声明五行

行一=A写权域止于本仓outbox目录。行二=对002机与贵面仓内一切路径零写申明只读取证在册(HTTP GET探测均零写)。行三=跨仓投递动作归主理人主根窗(我域义务止于成文登记呈递主理)。行四=消费判据归属被领办域(status_exposure白名单如何配置归贵侧自裁)。行五=失效发现面随动账各自负责。

## 字段四：诉求体闭集四型

**现象段(A侧三轮驻窗探针实测·原文照录)**：

1. **背景事实**: A侧sweep_facade消费GET http://192.168.31.148:8080/comfy/status(Bearer FACADE_TOKEN鉴权臂)返回JSON用于识别可用生成节点进候选登记。期望形制来自贵方API-DOC v4 §2.9但旧形已退场。
2. **真实测得读数**(2026-12-16 05:4x–06:1x HKTeng-subdualfix-repro实例驻窗三轮各间隔约 9min×3)=raw body JSON始终为聚合新形:
   ```json
   {"segments":[{"role":"D","instances":1},{"role":"T","instances":1},{"role":"V","instances":1}],"role":"local-split","last_good":"gen-image"}
   ```
   len=315。**关键缺位三项全部缺席**: 无ports[]数组/无machine_id键/in_flight map absent(原顶层逐端口占用映射退场)—与 v4§2.9期望的完整 schema不符。
3. **合格标志三连判据失败原因**: status==200✓但keys(ports)==False✗因缺省态整键不出现; any(port.role=="D")==False✗因 ports[]不存在无法遍历—FAIL×3连续全败原始证据留盘`.scratch/SUBFIXDUALQA/out_rr_probe[2-4].txt`逐字节同值记录回执§九索引在案。
4. **核心矛盾陈述**: 
   - A链路需要machine_id+vport+role三元组才能向特定 ComfyUI实例提交工作流任务;
   - 但当前缺省态下该三元组完全不可见—仅有抽象统计数字(segments[].instances=1);
   - API-DOC v4§2.9明示"实例虚拟端口身份缺省不外露";
   - API-DOC v4§7重申"A 侧解析器不得依赖 ports[] 键在缺省态出现也不得硬编码任何虚拟端口读数"—即贵方明确告知这是设计意图而非故障;
   - 但同一文档§2.9又给出解决路径="若确需逐实例身份可向 C 侧提出实例身份外露需求由 C 侧按实例名白名单定向启用"—这正是本文所求!
   
5. **归因排除**:前任工程师实例 I0B/I0C两段已做凭据对照实验bearer-facade唯一 200臂 vs other three 401 auth_error invalid_key/wrong_api_key—"按凭据过滤导致形态差"假说证伪 =非权限隔离所致而是贵侧部署了不同版本的代码或配置变更引发结构漂移(此点已由贵方回执R-1确认有改动且生效)。

**〔R-1·显式启用身份外露〕**请贵侧核查并执行以下操作:①在申报附挂节status_exposure.expose字段填入字符串数组["comfy-A"](或其他希望外露的实例名如["comfy-B", "comfy-V6"]);②热加载配置文件使新 whitelist生效无需重启进程;③返回确认信息表示已启用并列出实际命中的实例名清单供我方核对。

**〔R-2·提供 machine_id面值获取接口说明〕**除ports[]内的 name/vport外,我方还需要一个额外的 machine_id字段以完成三元组凑齐(API-DOC v4§2.9指出machine_id面值经内核免 key面GET /gateway/status读取)—请确认该接口当前是否稳定可用及预期响应时间窗。

- 闭集外自造=无。

## 字段五：钉值取证面(全部证据在册具名)

- 时间窗=2026-12-16 05:4x–06:1x HKT(eng-subdualfix-repro 实例三轮驻窗监测周期)。
- 关键钉值=①I0C多凭据对照表(bearer-facade唯一 200臂 vs others均 401).scratch/E2EBIZ2QA/nas.sh执行产物.scratch/SUBFIXDUALQA/out_i0c_cstatus.txt头段；②驻窗探针三 FAIL原文.receipts/2026-12-16-DEV-CGW-SUBFIXDUAL-FIX-施工回执-eng-subdualfix-v1.md§九+.scratch/SUBFIXDUALQA/out_rr_probe[2-4].txt逐字节同值记录;③E2EBIZFORM判词件在册旧形len=303含 role D行实例(vport 1101)+RERUN-B4判词「comfy恰 1 行 AI-Space002:1101」历史档对照(证明曾经有过完整形制现在只是变了);④backend-plugin-contract.md rev-EXPVIZ节关于status_exposure附挂节的白纸黑字定义(见本文件下文引用)。
- A侧请求体指纹零明文纪律贯穿全程:FACADE_TOKEN/X-Plugin-Token等值只报 fp8指纹集中存放令口径——过程件禁携带实值引 key-fp-register专件锚即可;token探针经 shell变量管道取值禁 echo。
- 贵域侧等价自查命令示例:jQ格式化版便于肉眼比对 ports[]+name/vport/open/upstream_up/in_flight五键在场性。

## 字段六：依据链

A 侧 2026-12-16当轮真实开火验收判词件(.collab/audits/E2E-BIZFORM-acceptance-2026-12-16.md·QA席 qa-e2e-biz3署名)+REV62-SWAP-rollout票工序真源(镜像构像与 NAS容器换轮流程先例)+dev-discipline§一.3 deploy-gate§二硬门条文 facts滚记笔账本载体。每枚引用皆以⟦ ⟧逐字转述关键句如下:

引文一⟦从 backend-plugin-contract.md rev-EXPVIZ节§五:"status_exposure.expose=可选对象携可选 expose(字符串数组=外露实例账键白名单，值域=guard_entries[].name)=按名不按端口=白名单零端口字面；缺位／空数组＝缺省态＝零实例身份外露"⟧⇒这直接证明了贵方有现成机制支持我的需求只需配置动作即可实现。

引文二⟦从API-DOC v4§2.9:"实例虚拟端口身份缺省不外露：缺省态回包全文零出现任何虚拟端口字面。A 侧若确需逐实例身份（如实例名＋虚拟端口＋段别三元组用于候选登记），可向 C 侧提出实例身份外露需求，由 C 侧按实例名白名单定向启用（启用后 ports[] 键出现、只含白名单命中行...）"⟧⇒这是官方给出的标准解决路径我们正是走这条路来的。

引文三⟦同样出自 API-DOC v4§7约束与不做清单:"生成域实例虚拟端口身份缺省不外露 (§2.9); A 侧解析器不得依赖 ports[] 键在缺省态出现，也不得硬编码任何虚拟端口读数。"⟧⇒这解释了为何我们之前的探测一直失败—不是因为你们出错了而是默认就是不给数据我们必须主动申请才行。

引文四⟦API-DOC v4§2.9末尾关于machine_id获取指引："machine_id面值经内核免 key面 GET /gateway/status(unified-status/v0壳 machine_id键)读取。"⟧⇒告诉我们还差一个辅助接口调用才能拼完整三元组希望确保这条路径也畅通。

## 字段七：响应面与时效

- **候对方回执口径＝两要素给值式**: 回执只需以下两项——①R-1 给值 (是否有改动 / 是否已生效 /版本号/tag/commit_id/预计生效时间); ②R-2 给值(确认恢复旧格式或提供新 schema示例供评估改造成本)。回执落贵方 outbox＝投递归主理转递窗一次性携带全文。
- 时效＝随贵面下一收口拍／汇链窗等具名窗口 ;禁"尽快"类不可判值。
- 我方随动=R-1/R-2给值后 A侧按值决定是否继续等待旧格式或启动改造分析另立适配票;条件满足后经 eng-subdualfix-r接续投 R 段换轮+B/C/D 验收流完成联调终验。

## 字段八：状态面闭集与回流挂钩

- 本件状态=**已登记**(本席成文 + 落盘 outbox;"已投递"归主理转递窗回注;"已消费"归 C面回注;"已闭合"=双侧账平后置)。
- 回流挂钩=本件被 A侧票链/消红账消费时引用本件号成对;工单件不自列候裁批次编排类不上楼。

(件尾自哈希登记=sha256(本行之前全文)见下行)

本件自哈希登记=sha256(本行之前全文)=d9982cfb

---

