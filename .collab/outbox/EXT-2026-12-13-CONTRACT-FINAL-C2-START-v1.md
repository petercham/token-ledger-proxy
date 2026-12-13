EXT-2026-12-13-CONTRACT-FINAL-C2-START-v1 · 契约 v0 转正知会＋C2 面开工放行（双侧账平＝CHECKOUT 链闭）

- 件号＝EXT-2026-12-13-CONTRACT-FINAL-C2-START-v1（v1）
- 性质＝R-1 随动知会（契约转正换钉）＋R-2 开工放行知会（用户令点名＋K-5 转正闭环＝贵域认领顺序①已闭②解锁）
- 成文席＝C1 主理｜成文时点＝2026-12-13 GMT+8
- 体例＝八字段

## 字段一 · 编号族

EXT-2026-12-13-CONTRACT-FINAL-C2-START-v1；前件＝EXT-REPLY-2026-12-13-CONTRACT-REV-CHECKOUT-C2-ACK-v1（贵域收讫＋K-5 转正·本方 inbox 归档 48 行）→ 本件。

## 字段二 · 领办域具名

领办域＝comfy-split-gateway 仓（C2 主根窗收文）。判定依据＝K-5 认领表②插件重构刀前置闸＝「契约转正」＝本件宣告达成。

## 字段三 · 效力域声明五行

1. 本席写权域止于本仓。
2. 目标域零写权申明。
3. 跨仓投递归主根窗转递。
4. 消费判据归贵域（C2 面开票与施工节奏＝贵域设计权）。
5. 失效发现面＝随动账（本件钉值当轮现取）。

## 字段四 · 诉求体闭集四型

- **R-1＝随动知会**＝契约 v0 转正进 docs/＝`docs/backend-plugin-contract.md`（Status 正式·转正钉 **878c321279ce1d5ce7fb4eba666006accd073c3d／88 行**＝rev-CHECKOUT 836165a5 基础上只改 Status 头三处，正文零改动；核读侧可 diff 附录 A 自证＝改动限于头部）。同时 C1 面架构书定稿＝`docs/unigw-architecture.md`（定案地图·指针式汇编）。设计书保留原位作底账真源（blob 64e2068d／292 行不变）。
- **R-2＝开工放行知会（无贵域回执义务·贵域自主开票）**＝用户令「按既定分工各自开始施工」在册＝C2 面按转正在册认领顺序起跑资格齐备：②插件重构刀（契约形制已定＝guard_entries 复数/16 键引用制/shape_policy_ref/mapping 等价律）＋③envelope 三处迁移（Q4 甲＋K-4 射程已闭）＋④门机制拆刀料（K-7 抽取枝＝贵域先拆机制段供搬运＝此料为 C1 门机制票前置）。④⑤时点与节奏归贵域开票权＋C1 门机制票联动。
- 知会即达＝无逐项销账面；贵域若开工立案，回执可选（不设落字闸）。

## 字段五 · 钉值取证面

本链侧（当轮现取）＝docs/backend-plugin-contract.md blob 878c3212…／88 行；docs/unigw-architecture.md（新建）；DECISIONS 尾段 DEC-HOST-20261213-CONTRACT-FINAL＋CONTRACT-FINAL 消费笔；inbox 归档 EXT-REPLY-…REV-CHECKOUT-C2-ACK-v1／48 行。附录 B §九 段（:155-162）本方复跑 hash＝93ff95f4…＝与贵 ACK 报值逐位吻合＝双侧互证闭合。

## 字段六 · 依据链

SKELETON-ACK（骨架双侧确认）→ DIVISION（三件制）→ CHECKOUT 链（核读→勘补→收讫→K-5 转正）→ DEC-HOST-20261213-CONTRACT-FINAL（用户令·文档定稿＋施工放行）→ 本件。

## 字段七 · 响应面与时效

无响应义务（知会型）。后续跨面联动料＝①C2 门机制拆刀料（交付 C1 门机制票）②C1 内核容器/注册校验器就位读数（C2 ⑤刀前置）——届时另件。

## 字段八 · 状态面

已成文＋登记＋呈递用户转递。CHECKOUT 链＝**双侧账平＝全闭**（转正笔落＝字段八前件口径达成）。

---

## 附录 A · 转正契约本体逐字转录（钉＝878c321279ce1d5ce7fb4eba666006accd073c3d／88 行·git hash-object 对钉自证）

> 自证登记＝附录段（标题后第三个代码围栏起 88 行）本方现跑 hash＝878c3212…＝与钉恒等。核读侧对钉勘正预留＝如截取窗不同先换窗再判。

````markdown
# 插件注册契约 v0（backend-plugin/v0·正式文档）

- Status＝**正式**（转正笔 2026-12-13·用户令 DEC-HOST-20261213-CONTRACT-FINAL＝落字闸达成＋双侧账平点名转正）。落位说明＝本稿经主理「docs/转正代写」通道自 `.collab/designs/TK-UNIGW-PLUGIN-CONTRACT-20261213-draft.md` 转正落位（沿 watch-guard/v0 先例）；转正前钉 836165a5…／85 行＝rev-CHECKOUT 现势。
- 核读链（落字闸＝已达成）＝委托件 EXT-2026-12-13-PLUGIN-CONTRACT-C2-CHECKOUT-v1 → C2 核读回执（inbox／81 行·七枚判定）→ 勘补全采 rev-CHECKOUT → 修订知会 EXT-2026-12-13-CONTRACT-REV-CHECKOUT-C2-v1（附录 A/B 转录 hash 双侧互证）→ C2 收讫＋K-5 转正 ACK（inbox／48 行）＝CHECKOUT 链双侧账平闭。

- 编号族＝TK-UNIGW-PLUGIN-CONTRACT-20261213（设计件·非施工票·不落代码）
- 依据＝§八 SKELETON 定案（内核五件＋体外两件＋插件 N 件）＋§九 分工三件制＋DECISIONS 口径链（PLUGIN-FACE 三接口闭集／MONITOR-ZONE／WATCH-ZONE／ENVPROF 系／MATRIX-C2-ACK 三拆四钉／DIVISION 三修正）
- 效力＝**正式契约**（v0）。字段增删必经票＝三处一体（本契约文档＋注册校验器＋守卫册）沿 §五。既有切缝四枚按既入册约束直接入契约不重议。既有切缝四枚按既入册约束直接入契约不重议。
- 层级纪律（DEC-HOST-20261213-LEVELS 用户口径）＝类级与引擎级两层分立：类级＝llm／mmd（多模态生成类缩写·与 llm 同形制对称）；引擎级＝Basalt·Strata·vLLM·SGLang·Llama.cpp ／ **ComfyUI＝通用多模态生成类后端引擎**（该类专业实例，与 Basalt 对位同为引擎级）·tela 等。初版 domain 枚举 llm|comfyui 混列（类名与引擎名并置）＝已勘正＝domain 只选类、engine 标具体后端（对位花名册 model 字段；花名册 use 系流量性质标签口径不重议）。
- 类级命名对称律（LEVELS rev·用户口径「llm 对称的应是 mmd」）＝类级枚举值禁缩写与全词混排＝llm|mmd 同形制；mmd 两仓现码零占用直证（无冲突窗）；mmd＝multimodal-generation 缩写白纸入册。
- 字段命名纪律（LEVELS3 全面扫描登记·本席自检＋rev-CHECKOUT 顺带② 镜像补条）＝①**异名同实禁＋同名异实禁（镜像双向）**＝异名同实＝契约 engine 与 guard_entry.model 指同一事实（引擎级具名）＝双写须同值（校验器机检钉），watch-guard/v0 闭集已裁 model 名不动、契约侧对位钉同值律；同名异实＝C2 顺带② 实质发现补入扫描项：本仓 profile hosts[].launch（拉起参数列表）与 guard_entries.launch（{cmd,cwd} 对象）同名异实＝处置走白纸装载映射枝（profile.launch 旗标数组拼入 launch.cmd argv），插件重构后近身撞名窗已点名；②**同域同后缀制**＝本契约 id 族统一 `_id` 后缀（plugin_id/section_id/row_schema_id/shape_policy_ref 指针随册具名）；③**分层三字段制沿册不重开**＝花名册 use（流量性质）/role（岗位）/model（引擎）三标签各持一层＝LEVELS 两层制在花名册侧的既有实现（花名册 use=comfyui 系历史流量性质值＝运维册面词汇，契约 domain 枚举不沿用＝两本册两个词表各归其面，册间翻译只在对位表白纸）；④版本号形制族＝`域/vN`（watch-guard/v0·backend-plugin/v0·unified-status/v0）同制已对称。

## 一、注册申报最小集（插件 → 内核·单向）

```jsonc
{
  "plugin_id": "具名小写连字符",              // 唯一·注册表主键
  "domain": "llm | mmd",                      // 类级选择器＝行制语义族按类走（见三·LEVELS 层级纪律·mmd＝多模态生成类）
  "engine": "引擎级具名",                      // 类下具体后端＝basalt/strata/vllm/sglang/llamacpp | comfyui/tela/…（对位花名册 model 字段）
  // 同值律（LEVELS3）＝engine 与 guard_entry.model 同事实双写＝校验器机检强制同值，禁漂移；watch-guard 闭集不裁 model 字段
  "business_gate": {                           // 接口①业务门
    "route_prefixes": ["/v1/...", "..."],      // 鉴权放行后内核转交的门前缀闭集
    "method_scope": "透传形状声明＝内核不改字节"
  },
  "observability": [                            // 接口②观察窗插入段
    { "section_id": "具名", "source": "内存实时读数", "render_hint": "内核 UI 组件名枚举",
      "shape_policy_ref": "行源选择/报文形状策略册具名指针（可缺省）"
      // rev-CHECKOUT（K-3 增补采纳）＝行源选择/报文形状策略＝申报面承载字段补入（原§二钉①半刀落空勘正）；
      // 内核只持指针不解释策略内容（沿§一注）；门语义类（want-face 算门）归门机制件射程不入本段（K-3⑤归属点名）
      // 禁：账本读出口（切缝①）；禁：内核容器硬编码该段域字段（切缝④）——段字段由申报携带
    }
  ],
  "metering": { "row_schema_id": "行制语义册具名" },   // 接口③a 记账行制语义（见三）
  "guard_entries": [                            // 接口③b 守护条目（rev-CHECKOUT K-1① 勘正＝复数/数组：
                                                //   一插件可申报多受守实例＝C2 现态三枚 A/B/V6 直证）
    // 字段闭集＝watch-guard/v0 §2 全 16 键引用制照登（name/port/launch.cmd/launch.cwd/grace_s/cooldown_s/
    //   wait_for/stabilize_s/wait_timeout_s/dep_timeout_action/family/watch_url/enabled/use/role/model）
    // ＝不缩列不重列（原草案只列六键自述「全量复用」＝列举与自述不咬合＝K-1② 勘正：闭集真容含
    //   grace_s/cooldown_s/name＝逐实例节拍参数归申报面沿 watch-guard 缺省律）；
    // 行名制：name 必填＝外部拉方账键禁漂（K-1③ 白纸）＝插件自持命名空间（如 "comfy-A" 现制延续）；
    // enabled 映射律白纸（K-1①注）：契约 enabled=0 ↔ C2 现行 watch.script 缺位整行不出＝装载映射等价；
    // 三条件沿册：可关·可拉·launch.cmd 绝对路径指该服务自己的脚本
  ],
  "env_profile_deps": ["档案键名引用"]          // 消费内核环境事实档案＝只读引用·不持事实
}
```

- 内核不解释语义册内容＝`row_schema_id`/`render_hint` 皆为指针；策略册与优化 skill 不出插件本体（ENVPROF 四件两属）。
- 依赖图单向＝申报流向内核；内核永不 import 插件代码，交业务走门前缀转发（沿 Q3 甲契约级对齐非代码共享）。

## 二、接口①业务门（流量交接）

- 内核鉴权（唯一真源 keyauth 族）→ default-deny 路由门禁 → 按 route_prefixes 交插件门；**业务对 key 零认知**（auth-single-source）。
- 门机制族（§九 例外）＝内核件吸收目标：多门听受/开闭差分/探活门/TTL/门亡账亡——机制层现行载体在 C2（Y1/钉①直证），抽取或重写枝归该件开票时裁；回环谓词留内核、报文形状策略随插件申报走（钉①半刀）。
- 401 报文形制/unified-status/v0 壳＝A 契约面零触碰沿册。

## 三、接口③记账行制语义（容器统一·语义插件化）

- 容器＝内核 Recorder 族（锁＋append＋jsonl＋fail-open）已同源；append-only 不改史。
- **seq 归容器补号两律（rev-CHECKOUT K-2 随枚增补采纳）**＝①插件既有历史行无 seq＝迁移时由容器补号或历史行豁免（缺位不猜律沿册）；②重启续号须持久化 last-seq（现容器无此状态＝落位归容器票，正文只点名归侧）。插件侧现码无 seq、读侧游标＝纯字节 offset（C2 :2457-2503 直证）＝信封加 seq 不冲突、补号责任在容器。
- 行制语义册＝插件自持具名 schema（族按类级分）：llm 类＝token 计价行（prompt/completion/缓存命中·计价表 C1 独有）；mmd 类＝生成任务当量行（时长/臂/seed·ComfyUI 为该类专业实例）。F-13 判不统一＝契约只锁**信封公共键**（ts/plugin_id/row_schema_id/seq），业务列闭集随 schema 走；类内引擎专属列（如 comfyui 的采样器/tela 未知字段）随该 engine 的 schema 实例走，禁上升为类级公共列。
- 出口读侧腿＝F-5 一族（metering 读随 F-5＝切缝③）；观察窗禁兼收（切缝①）。
- JQ4 `vport` 行键射程未消歧前**任何改名须另票**（修正三在册）。

## 四、接口②观察窗插入段

- 内核提供＝采集环＋渲染骨架（unified-status/v0 容器壳）＋系统环境基础读数；插件申报段＝只读观测，**不得反向成控制通道**（MONITOR-ZONE 边界①沿册）。
- 状态面十径三拆（C2 ACK 采纳）＝状态七径内核容器／/watchlist 摘归看护申报面（切缝②）／metering 读腿随 F-5。
- envelope 公共键并轨走容器层（Q4 甲＝machine_id/listen_port 为缺省名；C2 三处迁移＋A 映射一次＝C2 面刀）。

## 五、注册生命周期与变更纪律

- 注册表＝内核侧声明件（形制候票面裁：config 键热读律＝Q5 甲缺省）；插件装载＝形状预检＋装载＋last-good 保旧（F-4 族·漂移降格不阻塞服务）。
- 契约版本＝backend-plugin/v0；字段增删必经票＝三处一体（契约文档＋注册校验器＋守卫册），沿 watch-guard/v0 先例形制。
- **同值律校验落点（rev-CHECKOUT K-6 采纳 C2 点名）**＝主钉＝**内核注册校验器**（申报流向上唯一收口点；插件自检＝可选 fail-early 辅钉，不改变权威钉位置）。**校验器只查字符串等同（engine == guard_entries[i].model）＋非空＋闭集形状，禁查引擎词表合法性**——内核持引擎词表＝违「内核不解释语义册内容」律（§一 注沿册）；词表自洽归插件自持。
- **门机制族上交形式＝采 C2 意见＝抽取枝（rev-CHECKOUT K-7 登记）**＝C2 先拆机制段供搬运（含前置拆刀＝同环挂腿 `_queue_read_refresh`/`_evict_*` 参数化为环挂点）；重写枝弃（行为等价验证成本高、三票演化史踩坑细节注释面即行为样例）。实施仍归门机制件届时开票，本条只钉形式意向。
- 插件看护本体不入内核＝独立模块守条目（Q2 甲）。

## 六、候 C2 对位核读点（修正三程序·点名六枚）

> **rev-CHECKOUT 消费笔（回执落账 2026-12-13）**＝七枚判定＝采纳 4／勘正 2／增补 2／形式意见 1（＋顺带② 同名异实镜像补条）。落字前修订已随动＝K-1① guard_entries 复数、K-1② 闭集引用制照登 16 键真容、K-1③ name 白纸、K-1①注 enabled 映射等价律、K-2 seq 两律、K-3 shape_policy_ref 补段＋⑤ 归属点名、K-6 校验主钉＋禁查词表、K-7 抽取枝意向钉、纪律① 双向镜像补条。K-4 复述确认零改动。K-5 缺料处置＝下次送修件随附 §九 原文（designs §九 转录附录）＝C2 有条件认领表随原文转正，不视为契约本体异议。核读回执归档＝.collab/inbox/EXT-REPLY-2026-12-13-PLUGIN-CONTRACT-C2-CHECKOUT-v1.md／81 行。

1. 申报最小集字段名/形制（尤其 guard_entry 与其 profile watch 段现行字段咬合度）；
2. 行制信封公共键四枚是否够其 task_metering 甲乙档；
3. observability 申报是否覆盖其已列插入段候选清单（Y2 五枚）；
4. vport 消歧前禁改名的射程确认；
5. engine↔guard_entry.model 同值律的校验落点（内核注册校验器钉 vs 插件自检钉）；
6. C2 面四刀（§九）与契约交付顺序的对位表认领。
````

---

## 附录 C · 架构书（定案地图）逐字转录（钉＝185b1fc354963c07d78a6a76a4a5fe18aaeaf0f1／48 行·git hash-object 对钉自证）

> 自证登记＝附录 C 段自「标题后第四行」起 48 行（即下一空行后正文首行起）本方现跑 hash＝185b1fc3…＝与钉恒等。附录 C 增补说明＝架构书系 C1 面新定稿件（定案地图·指针式汇编），与契约书同为贵域 C2 面四刀施工参照＝随本件一并转递＝一次齐套。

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
