# 统一网关架构书（unigw-architecture·定案地图）

- Status＝**正式**（2026-12-13 用户令 DEC-HOST-20261213-CONTRACT-FINAL 放行定稿）。
- 维护刷新＝OPS-1213-ARCHREFRESH（2026-12-13·维护票·施工票通道·文档面·准入四判据自查一行＝零 API 变更∧零契约变更∧文档面∧沿册裁定汇编 ✓）。刷新前钉＝`185b1fc3…`／48 行；刷新后钉＝新 blob／行数入刷新笔 commit subject 照登（文件自含自身哈希不可＝沿 CONTRACT-FINAL「钉入记账笔 subject」先例；countersign 族体 `755a76594adc11a9`／含后缀照登 `eccc594786361b8e`）。
- 文档性质＝**定案地图（汇编件）**——只汇编已裁在册件、以指针指真源，不复写裁定本体；一切细节以所指件为准，冲突时以所指真源为准。
- 底账真源（设计书＝保留原位不搬）＝`.collab/designs/TK-UNIGW-20261213-design.md`（blob 64e2068d…／292 行）＝§〇 用户裁定引用／§一 现状底账／§二 三区分模块地图／§三 看护边界／§四 LLM 耦合度审计／§五 共性清单／§六 分刀路线／§七 Q1-Q7 候裁表（历史段）／§八 SKELETON 定案／§九 分工三件制。本架构书＝§八＋§九＋DECISIONS 口径链的当前态投影。
- 裁决链（append-only 真源＝`.collab/decisions/DECISIONS.md`）＝UNI-GATEWAY→MATRIX-C2-ACK→MONITOR-ZONE→WATCH-ZONE→PLUGIN-FACE→ENVPROF 系→SKELETON→DIVISION→SKELETON-ACK→LEVELS①②③→CHECKOUT-ACK→CONTRACT-FINAL。

## 〇、术语与命名域（本仓术语真源）

- **命名域两条**：`/comfy/*`＝生成域（多模态生成类后端接口命名空间）——ComfyUI 分段类插件的对外接口统一经生成域暴露，入列规范＝`{插件别名}/*`，每插件占自己的前缀、互不越界；`/v1/*`＝LLM 域专属命名空间，且 LLM 类后端同时只允许一个存活实例（后端单活律），多 LLM 后端并存＝违此律。
- **退役术语登记**：`facade` 及其旧面值族（旧插件身份面值、旧台账册名、「遮位面」旧称）＝退役术语，现态面禁用，仅许出现于历史记录面；其中 `GET /facade/status` 现为 `GET /comfy/status` 的兼容别名（在岗·将退役）。
- **核心名词**：
  - **T/D/V 角色**＝生成链三腿岗位：T＝文本理解/条件编码腿，D＝DiT 采样主干腿，V＝解码压片腿；看护与账本经 `role` 字段携带该岗位标签（语义在字段，不从名字解析）。
  - **`vport`**＝虚拟口身份端口＝对外承载口的身份键（网关门面口/插件虚拟管理口），与后端真实回环监听口分立（真实口在申报 `gate_serve`/服务侧字段；两者可重合可分立）。
  - **`in_flight`**＝在飞请求数＝网关临界区内核实的「已转发未收口」请求计数，排队闸并发判据（闸决策行的 `inflight_at_decision` 读数即此量）。
  - **门/闸两层语义**：「门」＝流量交接载体——接口①业务门（`business_gate`/`route_prefixes`）＋default-deny 路由门禁；「闸」＝控制载体两义——数据面＝排队闸（`max_inflight` 限在飞＋`gate-events` 事件册），流程面＝真闸（节点3 双签／串行闸／判词红／候裁未裁／用户明示靠停＝交付停候判据，清单外等待＝自设闸）。

## 一、骨架一句话（SKELETON 定案·双侧确认）

**容器/形制/原语统一归内核；语义/数值/策略归插件；依赖图单向（观察在内·守护在外）。**

- **内核五件**＝①鉴权唯一真源（keyauth 族·default-deny）②路由门禁（纪律 C1 自持＋门机制族吸收——内核五件唯一非 C1 自持件，K-7 采抽取枝）③账本容器＋行契约（Recorder 族锁+append+jsonl+fail-open；信封公共键 ts/plugin_id/row_schema_id/seq；seq 两律见契约 §三）④状态观察容器＋UI 组件（unified-status/v0 壳＋插件插入段；观察窗禁兼收账本读出口）⑤环境事实档案（CPU/GPU/VRAM/RAM/快慢 SSD 全量+可用量＝事实面归内核；优化策略＝插件自带 skill 或不采）。
- 记账扩面现势（TK-UNIGW-GATEACCT-20261215-1·2026-12-15 随修一行·重做窗现势＝cad991b 载荷在岗）＝**门命中流量入 requests 册＝kind 行制**（内核 HTTP 层每门命中请求一行 `kind:"gate"`＋method/route/fp/ip/plugin_id/gate_kind/status/gen_ms；新键只四枚；带 kind 行天然归 daily_report events 面＝token 用度统计构造性零污染）；**任务级计量真源＝服务腿册不变**（prompt_id/wf_sig/outcome/legs/lat_s＝内核看不见不猜＝禁第二本账律沿册）；`/ws` 升级零记＋白纸；401 拒行仍 rejects 册现律。
- **体外两件**＝看护 watch-guard（独立进程·watch-guard/v0 契约已正式＝docs/watch-guard-contract.md）＋环境探测编译腿（外部工具形）。
- **插件 N 件**＝按 backend-plugin/v0 注册（契约正式＝docs/backend-plugin-contract.md）；三接口＝业务门／观察窗插入段／记账行制语义＋守护条目申报（guard_entries 复数）。

## 二、层级与命名纪律（LEVELS 普查闭环）

- 两层制＝类级 `domain = llm | mmd`（mmd＝multimodal-generation，缩写对称律）；引擎级 `engine`（basalt/strata/vllm/sglang/llamacpp ｜ comfyui/tela…）——ComfyUI＝通用多模态生成类后端引擎，与 Basalt 对位同级。
- 字段命名纪律四条（契约头白纸）＝异名同实禁＋同名异实禁（双向）／同域同后缀 `_id` 制／分层三字段制 use·role·model 沿册不重开／版本号族 `域/vN`。
- 两册各面＝花名册 use=comfyui（运维册词汇）与契约 domain=mmd（申报册）不互译不混用，翻译只在对位表白纸；报文面 domain:"comfy"（A 契约面零触碰）同款处理。

## 三、Q1-Q7 终裁（全甲枝·随引不回放）

Q1 C1 就地演进宿主／Q2 看护独立进程／Q3 计量契约统一双仓各实现（禁跨仓 import）／Q4 envelope 统一 C1 命名（machine_id/listen_port；只辖顶层身份键，行键 vport 不动、改名另票）／Q5 config 键热读缺省律（C2 env 族降兼容回落层）／Q6 装载形状律两仓各自补族名对称／Q7 C2 注册进 guard_services（受守启用＝用户口令，样例 enabled:0）。

## 四、切缝四枚（既入册不重议）

①观察窗不兼收账本读出口；②/watchlist 归看护申报面；③metering 读腿随 F-5；④内核容器禁硬编码域字段。

## 五、分工三件制（§九＋K-5 认领转正·双侧账平）

- **C1 面（本仓）**＝契约文档＋两仓对位表＋内核五件按票递进。
- **C2 面（comfy-split-gateway 仓）**＝①ComfyUI 分段插件重构（按契约申报形制重排 guard_entries/observability/metering schema/形状策略申报）②内核职能降消费者搬迁四刀（Q4 身份键三处＋A 映射一次→Q5 env 降回落层→F-2 keys_pull＋F-5 三本账换挂→Q7 受守注册动作）③门机制上交内核（K-7 抽取枝＝C2 先拆机制段供搬运＋挂腿参数化前置拆刀；时点归 C1 该件开票）。
- C2 认领顺序（转正在册）＝①契约转正（已闭）→②插件重构刀→③envelope 迁移→④门机制上交刀→⑤消费者搬迁刀；顺序澄清注一条登记性（三件制＝责任列举非时序）。

## 六、施工路线（分刀×票链·现势＝OPS-1213-ARCHREFRESH 刷新笔·只汇编已裁在册件＝收口登记＋链笔只指不搬）

- **刀一＝看护独立模块契约白纸化＋C2 注册条目＝✓已完工**（TK-UNIGW-WATCH-20261213-1，节点4 红0黄0，收口登记＝`.collab/audits/收口登记-TK-UNIGW-WATCH-20261213-1.md`·链笔＝施工 ab76594＋转正 9490e1f）。
- **内核五件票链（C1 面）＝已收口五票**（编号只按票名不重开序号；§一 内核五件之**路由门禁＝唯一未开件**，见下；鉴权①＝keyauth 族既入产自持件＝无后续票）：
  - 注册地基（五件前置地基）✓＝TK-UNIGW-REG-20261213-1（施工 `ded8b36`·收口登记 `收口登记-TK-UNIGW-REG-20261213-1.md`；K-6 主钉实装＝字符串等同＋非空＋闭集形状禁词表＝码面 gateway/plugin_registry.py）。
  - 内核④状态观察容器✓＝TK-UNIGW-OBS-20261213-1（施工 `682bbfb`·收口登记 `收口登记-TK-UNIGW-OBS-20261213-1.md`；render_hint 组件枚举真源＋插入段装载已落码面 gateway/observability_container.py）。
  - 内核⑤环境事实档案✓＝TK-UNIGW-ENVFACT-20261213-1（施工 `54b70a7`·收口登记 `收口登记-TK-UNIGW-ENVFACT-20261213-1.md`；档案键名册真源＝data-defs/env-profile-keys.md）。
  - 内核③账本 seq 腿✓＝TK-UNIGW-SEQLEG-20261213-1（施工 `d9dd00d`·收口登记 `收口登记-TK-UNIGW-SEQLEG-20261213-1.md`；last-seq 落位＝out_dir/ledger-seq.json sidecar＝H-1 甲已裁已实装）。
  - 刀二订阅腿并轨本体✓＝TK-UNIGW-SUBLEG-20261213-1（施工 `46cbc01`·收口登记 `收口登记-TK-UNIGW-SUBLEG-20261213-1.md`；**换轨动作未做**＝候裁②甲在册＝挂账见下）。
- **HOOK 挂点位先行件✓**＝TK-UNIGW-HOOK-20261213-1（施工 `6d8cbd4`·收口登记 `收口登记-TK-UNIGW-HOOK-20261213-1.md`）＝B 区挂点化四号五腿 insert-only 落位（注＝挂点位先行、语义搬家归 C2 插件重构刀另票；注册载体①＝内核族显式调用在册）。
- **路由门禁吸收门机制＝内核五件②已闭（2026-12-14 GATE 票九节点收口）**＝供物体到料（EXT-2026-12-14-K7-SUPPLYOBJ-C2-v1）→`gateway/gate_registry.py` 五段骨架容器＋collector_proxy 问讯/转发腿（rev17y）＝收口登记册在册；门转发腿生效窗＝C2 插件门注册在岗＝归消费腿接线票下一刀（载体①内核族显式调用接线）。
- 每刀沿册投产硬门＝消费腿持 key 前置闸＋A 契约面零触碰＋append-only＋换窗权属用户口令（开发调试期换码窗主理自主沿长期裁定）。
- 未定项登记（收敛后现势）＝注册表载体形制／校验器规格／render_hint 枚举／env_profile 键名册／seq last-seq 落位＝**五枚全部已闭**（各指上列收口登记＋码面真源，不复写）；残存未定项＝**路由门禁门机制接口面**一枚＝**已闭**（2026-12-14 DEC-HOST-20261214-K7REPLY-RECEIPT＝C2 三枚建议稿与 GATE 票 G-1/G-2/G-3 甲值对表吻合＝知会级会签双向落字）。
- 挂账现势（本刷新笔补行＋沿册不变项）＝
  - SUBLEG 换轨（在岗线程腿停挂＋独立进程腿接启动链）＝已裁甲＝另立薄票＋用户口令窗（DEC-HOST-20261213-KERNEL4-ADJ SUBLEG②）；薄票＝TK-UNIGW-SUBLEGSW-20261213-1（正式票＝`.collab/tickets/TK-UNIGW-SUBLEGSW-20261213-1-switch.md`·候口令窗硬门在册）。
  - gate-events "seq" 撞名债＝H-3 甲补料在册（admitted :214 不带 seq→注入容器 seq＝同流两实并存）＝随 C2 插件重构刀另票（SEQLEG 收口登记白纸在册）。
  - GS-4 弃权臂夹具残留退役键名 engine_launch_config 清算＝**已闭**（OPS-1213-GS4NAME-1 收口登记在册·完工 936491e）。
  - B5 日报进程化＝**已闭**（TK-UNIGW-DAYPROC-20261214-1＝日报调度族整族退役出内核＋daily_report.py --loop 独立常驻进程＋start-daily-report.bat 仓根十一件入册·完工 a376461·版本针 rev17x；DEC-HOST-20261214-DAYPROC-ADJ）。
  - C2 受守启用（enabled:0）＝运维笔候口令不变。

## 七、红线与闸（沿册）

- 网关禁"调 LLM 做运维决策"（唯一死循环入口）；依赖图单向；内核永不 import 插件代码；两仓零跨仓 import（Q3 甲）。
- 真闸五类＝节点3 双签／串行闸／判词红／候裁未裁／用户明示靠停；清单外等待＝自设闸。
- 交付冻结＝push；B5 日报进程化＝已闭（DAYPROC a376461）；C2 受守启用＝运维笔候口令。
