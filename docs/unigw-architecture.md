# 统一网关架构书（unigw-architecture·定案地图）

- Status＝**正式**（2026-12-13 用户令 DEC-HOST-20261213-CONTRACT-FINAL 放行定稿）。
- 文档性质＝**定案地图（汇编件）**——只汇编已裁在册件、以指针指真源，不复写裁定本体；一切细节以所指件为准，冲突时以所指真源为准。
- 底账真源（设计书＝保留原位不搬）＝`.collab/designs/TK-UNIGW-20261213-design.md`（blob 64e2068d…／292 行）＝§〇 用户裁定引用／§一 现状底账／§二 三区分模块地图／§三 看护边界／§四 LLM 耦合度审计／§五 共性清单／§六 分刀路线／§七 Q1-Q7 候裁表（历史段）／§八 SKELETON 定案／§九 分工三件制。本架构书＝§八＋§九＋DECISIONS 口径链的当前态投影。
- 裁决链（append-only 真源＝`.collab/decisions/DECISIONS.md`）＝UNI-GATEWAY→MATRIX-C2-ACK→MONITOR-ZONE→WATCH-ZONE→PLUGIN-FACE→ENVPROF 系→SKELETON→DIVISION→SKELETON-ACK→LEVELS①②③→CHECKOUT-ACK→CONTRACT-FINAL。

## 一、骨架一句话（SKELETON 定案·双侧确认）

**容器/形制/原语统一归内核；语义/数值/策略归插件；依赖图单向（观察在内·守护在外）。**

- **内核五件**＝①鉴权唯一真源（keyauth 族·default-deny）②路由门禁（纪律 C1 自持＋门机制族吸收——内核五件唯一非 C1 自持件，K-7 采抽取枝）③账本容器＋行契约（Recorder 族锁+append+jsonl+fail-open；信封公共键 ts/plugin_id/row_schema_id/seq；seq 两律见契约 §三）④状态观察容器＋UI 组件（unified-status/v0 壳＋插件插入段；观察窗禁兼收账本读出口）⑤环境事实档案（CPU/GPU/VRAM/RAM/快慢 SSD 全量+可用量＝事实面归内核；优化策略＝插件自带 skill 或不采）。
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

## 六、施工路线（分刀×票链）

- **刀一＝看护独立模块契约白纸化＋C2 注册条目＝已完工**（TK-UNIGW-WATCH-20261213-1，节点4 红0黄0，链笔 e556914 冻结）。
- **内核五件后续票（C1 面）**＝注册地基（注册表＋校验器：K-6 主钉＝字符串等同＋非空＋闭集形状禁词表）→观察容器（render_hint 组件枚举真源＋插入段装载）→环境事实档案（档案键名册）→路由门禁吸收门机制（候 C2 拆刀料）→账本容器 seq 腿（last-seq 落位）。
- **刀二＝订阅腿形制并轨（A6）**＝已可开候票。
- 每刀沿册投产硬门＝消费腿持 key 前置闸＋A 契约面零触碰＋append-only＋换窗权属用户口令（开发调试期换码窗主理自主沿长期裁定）。
- 未定项登记（内核票射程内待展开，非分歧）＝注册表载体形制（Q5 甲缺省方向）／校验器规格／render_hint 枚举／env_profile 键名册／seq last-seq 落位。

## 七、红线与闸（沿册）

- 网关禁"调 LLM 做运维决策"（唯一死循环入口）；依赖图单向；内核永不 import 插件代码；两仓零跨仓 import（Q3 甲）。
- 真闸五类＝节点3 双签／串行闸／判词红／候裁未裁／用户明示靠停；清单外等待＝自设闸。
- 交付冻结＝push；B5 日报进程化＝另立候裁；C2 受守启用＝运维笔候口令。
