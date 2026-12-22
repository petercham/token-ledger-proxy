# 插件注册契约 v3（backend-plugin/v3·正式文档）

- Status＝**正式**（转正笔 2026-12-13·用户令 DEC-HOST-20261213-CONTRACT-FINAL＝落字闸达成＋双侧账平点名转正）。落位说明＝本稿经主理「docs/转正代写」通道自 `.collab/designs/TK-UNIGW-PLUGIN-CONTRACT-20261213-draft.md` 转正落位（沿 watch-guard/v0 先例）；转正前钉 836165a5…／85 行＝rev-CHECKOUT 现势。**rev-CTKEYS 滚更（2026-12-14·票＝TK-UNIGW-CTKEYS-20261214-1·J-两模式/J-gate_target 已裁在册）**＝§一 business_gate 闭集扩 `gate_target`＋`gate_serve` 两**可选键**＋§二 增接线腿 target 派生律一行＋§五 版本行滚＝**版本 v0→v1**（向后兼容超集＝只增可选键·零删改·v0 形制申报继续合法）；三处一体随动＝本契约＋`gateway/plugin_registry.py` 校验器（S-1）＋守卫册两枚（S-4 plugreg／S-5 consume_legs）＝落形经主理代写通道随转正笔。
- **rev-BHANDLER 滚更（2026-12-15·票＝B-UNIGW-8188-HANDLER-20261215 S-2·架构票面 §二 契约判词已裁在册）**＝§一 business_gate 闭集扩第五**可选键** `gate_kind: "url" | "handler"`（缺省 "url"＝v1 形制申报逐字继续合法）＋handler 模式申报件**删除 gate_serve 键**（gate_target 保留＝虚拟口身份不变；回退链现契约 :26/:60 已合法＝gate_serve 缺位即终态＝语义不另解释不保留历史面值）＋§二 增「门载体按 gate_kind 分派」律一行＋§五 版本行滚＝**版本 v1→v2**（向后兼容超集＝只增可选键·零删改·沿 CTKEYS v0→v1 先例形制）；三处一体＝本契约＋`gateway/plugin_registry.py` 校验器（BG_KEYS_CLOSED 扩 gate_kind＋面值闭集二值形状闸＋gate_serve 伴随律随滚：kind=handler 时 gate_serve 在场＝drop）＋插件侧自校验器 `plugins/comfy_split/plugin_declaration.py`（CONTRACT_ID v2＋BG_KEYS_CLOSED 同势＋gate_kind 二值自辅钉）＝三钉禁漏第三钉（CONTRACTID C-1 三钉同源机检入 tests/＝OPS-1215-CONTRACTID-RETRO 整改腿随本票并入）。
- 核读链（落字闸＝已达成）＝委托件 EXT-2026-12-13-PLUGIN-CONTRACT-C2-CHECKOUT-v1 → C2 核读回执（inbox／81 行·七枚判定）→ 勘补全采 rev-CHECKOUT → 修订知会 EXT-2026-12-13-CONTRACT-REV-CHECKOUT-C2-v1（附录 A/B 转录 hash 双侧互证）→ C2 收讫＋K-5 转正 ACK（inbox／48 行）＝CHECKOUT 链双侧账平闭。
- rev-CTKEYS 核读面＝C2 ONBOARD ACK（blob 钉 `151117ad`／106）白纸受扩两键＝申报件冻结枚（`aebab42d`）不擅改＝候本契约知会对位滚键＝C2 侧一票快刀＝时序全归 C 主链（接点白纸在册＝见 §七）。

- 编号族＝TK-UNIGW-PLUGIN-CONTRACT-20261213（设计件·非施工票·不落代码）；rev-CTKEYS 契约整改票＝TK-UNIGW-CTKEYS-20261214-1（CT 系＝契约面整改＋随票接线码面白纸）
- 依据＝§八 SKELETON 定案（内核五件＋体外两件＋插件 N 件）＋§九 分工三件制＋DECISIONS 口径链（PLUGIN-FACE 三接口闭集／MONITOR-ZONE／WATCH-ZONE／ENVPROF 系／MATRIX-C2-ACK 三拆四钉／DIVISION 三修正）＋rev-CTKEYS 增＝DECISIONS DEC-HOST-2026-12-14-MMDINT-ADJ 裁三（注册两模式＋看护两级）＋DEC-HOST-2026-12-14-CONSUME-ADJ（G-C2 甲-1 target 单源现势）＋DEC-DISP-2026-12-14-CTMF（内核席 CT 票派工）
- 效力＝**正式契约**（v2）。字段增删必经票＝三处一体（本契约文档＋注册校验器＋守卫册）沿 §五。既有切缝四枚按既入册约束直接入契约不重议。既有切缝四枚按既入册约束直接入契约不重议。
- 层级纪律（DEC-HOST-20261213-LEVELS 用户口径）＝类级与引擎级两层分立：类级＝llm／mmd（多模态生成类缩写·与 llm 同形制对称）；引擎级＝Basalt·Strata·vLLM·SGLang·Llama.cpp ／ **ComfyUI＝通用多模态生成类后端引擎**（该类专业实例，与 Basalt 对位同为引擎级）·tela 等。初版 domain 枚举 llm|comfyui 混列（类名与引擎名并置）＝已勘正＝domain 只选类、engine 标具体后端（对位花名册 model 字段；花名册 use 系流量性质标签口径不重议）。
- 类级命名对称律（LEVELS rev·用户口径「llm 对称的应是 mmd」）＝类级枚举值禁缩写与全词混排＝llm|mmd 同形制；mmd 两仓现码零占用直证（无冲突窗）；mmd＝multimodal-generation 缩写白纸入册。
- 字段命名纪律（LEVELS3 全面扫描登记·本席自检＋rev-CHECKOUT 顺带② 镜像补条）＝①**异名同实禁＋同名异实禁（镜像双向）**＝异名同实＝契约 engine 与 guard_entry.model 指同一事实（引擎级具名）＝双写须同值（校验器机检钉），watch-guard/v0 闭集已裁 model 名不动、契约侧对位钉同值律；同名异实＝C2 顺带② 实质发现补入扫描项：本仓 profile hosts[].launch（拉起参数列表）与 guard_entries.launch（{cmd,cwd} 对象）同名异实＝处置走白纸装载映射枝（profile.launch 旗标数组拼入 launch.cmd argv），插件重构后近身撞名窗已点名；②**同域同后缀制**＝本契约 id 族统一 `_id` 后缀（plugin_id/section_id/row_schema_id/shape_policy_ref 指针随册具名）；③**分层三字段制沿册不重开**＝花名册 use（流量性质）/role（岗位）/model（引擎）三标签各持一层＝LEVELS 两层制在花名册侧的既有实现（花名册 use=comfyui 系历史流量性质值＝运维册面词汇，契约 domain 枚举不沿用＝两本册两个词表各归其面，册间翻译只在对位表白纸）；④版本号形制族＝`域/vN`（watch-guard/v0·backend-plugin/v1·unified-status/v0）同制已对称。

## 一、注册申报最小集（插件 → 内核·单向）

```jsonc
{
  "plugin_id": "具名小写连字符",              // 唯一·注册表主键
  "domain": "llm | mmd",                      // 类级选择器＝行制语义族按类走（见三·LEVELS 层级纪律·mmd＝多模态生成类）
  "engine": "引擎级具名",                      // 类下具体后端＝basalt/strata/vllm/sglang/llamacpp | comfyui/tela/…（对位花名册 model 字段）
  // 同值律（LEVELS3）＝engine 与 guard_entry.model 同事实双写＝校验器机检强制同值，禁漂移；watch-guard 闭集不裁 model 字段
  "business_gate": {                           // 接口①业务门（rev-CTKEYS＝四键；rev-BHANDLER 滚五键闭集＝{route_prefixes, method_scope, gate_target, gate_serve, gate_kind}）
    "route_prefixes": ["/comfy/...", "..."],   // 鉴权放行后内核转交的门前缀闭集
    "method_scope": "透传形状声明＝内核不改字节",
    "gate_kind": "url | handler",              // 可选（rev-BHANDLER）＝门载体判别键＝缺省 "url"（＝v1 形制逐字合法）；面值闭集二值＝出集＝该申报条目 drop（形状闸沿 gate_target 同势＝内核零解释＝只查 ∈ {url,handler}）；"handler"＝门承载＝内核装载腿启动的插件进程内运行时（零真实回环监听口＝零新监听套接字＝gate_registry C1 宿主形制白纸兑现）
    "gate_target": "http://127.0.0.1:<虚拟口>", // 可选（rev-CTKEYS）＝插件虚拟管理口身份 URL＝记账/路由语义挂点（插件模式·裁三＝虚拟口无真实监听口断言）；在场＝非空字符串（strip 后非空）·URL 面值带 scheme；内核零解释（不查端口值域/不查 host 白名单/不解析端口语义＝K-6 禁词表律镜像＝内核不持端口名册）；坏形（非字符串/空串/纯空白）＝drop 单条（K-6 主钉同面＝永不 raise）
    "gate_serve": "http://127.0.0.1:<实回环口>" // 可选（rev-CTKEYS）＝服务腿真实回环监听口 URL；形状律同 gate_target；**伴随律（rev-BHANDLER 随滚）＝gate_serve 在场要求 gate_target 在场 AND gate_kind ≠ "handler"**（handler 模式下该键缺位即终态＝出现＝孤立承载键无语义＝形状违规＝drop 单条；url 模式伴随律不变）
    // 未知键拒斥律（rev-BHANDLER 滚五键＝J-1 甲落值不变）＝集外键＝拒斥＝插件侧严格闸现码在岗沿册（plugin_declaration.py :92）＝内核侧同势严格（三处一体＝校验器收口）
  },
  "observability": [                            // 接口②观察窗插入段
    { "section_id": "具名", "source": "内存实时读数", "render_hint": "内核 UI 组件名枚举",
      "shape_policy_ref": "行源选择/报文形状策略册具名指针（可缺省）",
      "source_face": "门内只读路路径面值（可选·rev-OBSFACE＝非空 URL 面值字符串如 \"/comfy/status\"＝渲染侧经 8080 自取 JSON 按 fetch-frame 通用骨架渲染；内核零解释＝只查非空字符串形状＝K-6 律；缺位＝不携键＝段退化为纯元数据卡＝现势合法；该路必经申报门闭集只读前缀＝default-deny 零放宽）",
      "value_key": "主数值位取数键名（可选·rev-PLUGSEM＝非空字符串＝fetch-frame 腿主数值位按名直读的键名面值＝申报面词汇＝内核零解释；**伴随律**＝source_face 缺位即孤立承载键＝drop 单条；缺位＝不携键＝渲染侧走现势取值序＝向后兼容超集；键在场但响应值缺位/非有限/结构化对象＝主数值位 en-dash 缺位律＝**禁降级嗅探**他键）",
      "value_unit": "主数值位单位语义（可选·rev-PLUGSEM＝非空字符串＝面值闭集三枚内核词汇 rate／count／none＋开集其余面值原样透出为小字＝渲染侧零语义解释＝K-6 律；缺位＝不携键＝渲染侧按无单位原样数呈现）"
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
- 命名域入列律＝生成类插件的 route_prefixes 按 `{插件别名}/*` 统一入列生成命名空间（如 `/comfy/...`＝每插件占自己的前缀互不越界）；`/v1/*` 命名空间＝LLM 域专属（LLM 类后端同时只允许一个存活实例），生成类申报不得占用。
- 门机制族（§九 例外）＝内核件吸收目标：多门听受/开闭差分/探活门/TTL/门亡账亡——机制层现行载体在 C2（Y1/钉①直证），抽取或重写枝归该件开票时裁；回环谓词留内核、报文形状策略随插件申报走（钉①半刀）。
- 401 报文形制/unified-status/v0 壳＝A 契约面零触碰沿册。
- **门 target 派生三级链（rev-CTKEYS 落字）**＝逐申报：`gate_target` 在场→解析至 `gate_serve` 面值（缺 `gate_serve` 则回退 `gate_target` 面值直用＝现势对等律变体）→两键俱缺→回退内核 config `upstream` 面值（现腿 `_config_target_face` 零改＝现势逐字节对等）＝**target 单源律升级不扩源**＝回退源唯一＝config `upstream`＝内核只「读键解键」＝零 MMD 端口名册零端口字面入码面（守卫钉＝写面 grep 数字字面零命中）＝虚拟→真实解析腿语义真源＝DECISIONS MMDINT-ADJ 裁三＋MMDINT 票 §①′ 条 4。
- **门载体按 `gate_kind` 分派（rev-BHANDLER 落字）**＝缺省/`"url"`＝三级链派生 target＋TCP 探活＋relay 转发＝上述全部现腿逐字零变；`"handler"`＝target 沿上述三级链自然派生（handler 申报件零 gate_serve＝回退臂生效＝target＝`gate_target` 面值＝虚拟口身份载体＝无真实监听口解析）＋TCP 探活退场＝开态判定＝门实体 `alive` 零参 callable 探针（gate_registry S-1 形状闸白纸＝缺 alive＝坏形 drop）＋转发退场＝命中走内核 `_gate_dispatch` 进程内分发（S-1 响应闭集三形状＝fixed/stream/upgrade）；装载腿＝`plugin_bootstrap`＝申报 kind=handler 时 import 插件运行时＋`start_runtime`（随册挂 alive/handler/loop 三门键）＝插件独立进程退场。default-deny 闭态零委托律随迁不变（kind 两值同律）。

## 三、接口③记账行制语义（容器统一·语义插件化）

- 容器＝内核 Recorder 族（锁＋append＋jsonl＋fail-open）已同源；append-only 不改史。
- **seq 归容器补号两律（rev-CHECKOUT K-2 随枚增补采纳）**＝①插件既有历史行无 seq＝迁移时由容器补号或历史行豁免（缺位不猜律沿册）；②重启续号须持久化 last-seq（现容器无此状态＝落位归容器票，正文只点名归侧）。插件侧现码无 seq、读侧游标＝纯字节 offset（C2 :2457-2503 直证）＝信封加 seq 不冲突、补号责任在容器。
- 行制语义册＝插件自持具名 schema（族按类级分）：llm 类＝token 计价行（prompt/completion/缓存命中·计价表 C1 独有）；mmd 类＝生成任务当量行（时长/臂/seed·ComfyUI 为该类专业实例）。F-13 判不统一＝契约只锁**信封公共键**（ts/plugin_id/row_schema_id/seq），业务列闭集随 schema 走；类内引擎专属列（如 comfyui 的采样器/tela 未知字段）随该 engine 的 schema 实例走，禁上升为类级公共列。
- 出口读侧腿＝F-5 一族（metering 读随 F-5＝切缝③）；观察窗禁兼收（切缝①）。
- JQ4 `vport` 行键射程消歧闭环（rev-EXPVIZ 消费笔 2026-12-16·另票已立已上线）＝射程定态：①**内核 unified-status/v0 壳 `ports[].vport` 行键**（LLM 域门面）＝名分保留、形制零动（本笔零触零滚）；②**生成域查询面 `/comfy/status` 回包**＝逐实例 `ports[]` 全量行制与顶层逐 vport `in_flight` map 退场，换代角色聚合行制 `segments[]`（每段别一行：`role`/`instances`/`instances_up`/`all_open`/`in_flight`＝每请求实时计算）；`ports` 名分保留给「已申报外露实例」身份行（缺位＝整键不出现）。vport 身份值域缺省不进生成域对外回包（最小暴露）＝插件侧构造腿零端口字面/零段别词入码（契约 §二「零端口名册」硬律镜像延伸到出包面）。禁改名律沿册不变。
- 生成域查询面消费语义定态：对外两问（主生成段数量／占用）机答判据＝`segments[]` 中 `role=="D"` 行 `instances`／`in_flight` 之和；逐实例身份外露＝申报侧显式动作（§五 `status_exposure` 附挂节），闸仍两层（内核 key 闸＋门闸）零变；对外契约面值随对外接口文档随滚（旧读法 `in_flight["<vport>"]` 与逐实例 `ports[]` 筛选退场）。

## 四、接口②观察窗插入段

- 内核提供＝采集环＋渲染骨架（unified-status/v0 容器壳）＋系统环境基础读数；插件申报段＝只读观测，**不得反向成控制通道**（MONITOR-ZONE 边界①沿册）。
- 状态面十径三拆（C2 ACK 采纳）＝状态七径内核容器／/watchlist 摘归看护申报面（切缝②）／metering 读腿随 F-5。
- envelope 公共键并轨走容器层（Q4 甲＝machine_id/listen_port 为缺省名；C2 三处迁移＋A 映射一次＝C2 面刀）。
- **门内自渲染路（rev-OBSFACE v3）**＝observability 段可选键 `source_face`（非空 URL 面值字符串＝门内只读路路径面值＝内核零解释只查形状＝K-6 律）＋组件枚举扩 `fetch-frame`（通用骨架＝渲染侧经 8080 自取 JSON＝零域字段硬编码＝切缝④前端镜像钉）；数据路必经申报门闭集只读前缀（default-deny＝不入豁免闭集）；缺位＝纯元数据卡＝向后兼容超集（沿 CTKEYS v0→v1／BHANDLER v1→v2 先例）。
- **主数值位声明驱动（rev-PLUGSEM 登记·2026-12-22）**＝observability 段再扩两枚可选键 `value_key`／`value_unit`（fetch-frame 腿主数值位的取数指针与单位语义＝修「首数值标量被当速率渲染」的语义误读缺陷＝用户截图面值 server_time→「1755777.27 GB/s」／instances_total→「3.0 MB/s」直修）。**契约版本零滚**（v3 维持＝两键皆可选键＋缺位即现势合法＝向后兼容超集·零滚更义务，沿 rev-OBSFACE source_face 同势）。形状闸规格：

| 键 | 必填性 | 类型/形状 | 缺省与回退 | 坏形处置 |
|---|---|---|---|---|
| `value_key` | 可选（**伴随 source_face**） | 非空字符串＝响应键名面值（内核零解释＝只查形状＝K-6 律镜像） | 缺位＝不携键＝渲染侧走现势取值序（首个有限数值标量→数值数组降级计数→en-dash）＝向后兼容臂 | 空串/纯空白/非字符串＝drop 单条；source_face 缺位（孤立承载键）＝drop 单条 |
| `value_unit` | 可选 | 非空字符串＝单位语义面值（内核零解释＝只查形状） | 缺位＝不携键＝渲染侧按无单位原样数呈现 | 空串/纯空白/非字符串＝drop 单条 |

  **`value_unit` 面值闭集（渲染侧词汇·三枚内核词汇＋开集）**＝`rate`＝MB/s 速率（沿用前端 `rateParts` 千进位格式化＝≥1024 转 GB/s）／`count`＝计数（小字「个」）／`none`＝原样数无单位；**其余面值＝原样透出的单位小字**（渲染侧零语义解释＝内核不持单位名册＝K-6 禁词表律镜像）。布尔例外＝声明键命中布尔标量时直出真面字面值（布尔无速率量纲＝零误读风险）；字符串标量永不入主数值位（沿 rev-FRAMENAN 判词1＝只入 sub 明细行）。**零嗅探律**＝`value_key` 在场时只按声明键名直读，值缺位/非有限/结构化对象＝主数值位 en-dash，**禁**回落嗅探「首个有限数值标量」（防声明键写错悄悄退回旧病）。两腿同规则（fetch-frame 腿与元数据腿同经单点函数＝禁语义分叉）。

## 五、注册生命周期与变更纪律

- 注册表＝内核侧声明件（形制候票面裁：config 键热读律＝Q5 甲缺省）；插件装载＝形状预检＋装载＋last-good 保旧（F-4 族·漂移降格不阻塞服务）。
- 契约版本＝**backend-plugin/v3**（v0→v1＝rev-CTKEYS＝business_gate 扩两可选键；v1→v2＝rev-BHANDLER＝business_gate 扩一可选键 gate_kind＋handler 模式申报件 gate_serve 缺位律；v2→v3＝rev-OBSFACE＝observability 段扩一可选键 source_face＋组件枚举扩 fetch-frame（门内自渲染路＝§四）＝向后兼容超集＝v0/v1/v2 形制申报继续合法·零滚更义务；**rev-PLUGSEM（2026-12-22）零版本滚**＝observability 段再扩两可选键 value_key／value_unit（主数值位声明驱动＝§四）＝同属向后兼容超集·v3 维持）；字段增删必经票＝三处一体（契约文档＋注册校验器＋守卫册），沿 watch-guard/v0 先例形制。
- **申报附挂节 `contract` 键值＝内核零消费**（现码零读直证＝plugin_registry 面）＝其面值随契约版本滚否＝插件侧自洽动作（插件席票射程）＝本契约零辖·不列必填。
- **申报附挂节 `status_exposure`（rev-EXPVIZ 2026-12-16）＝内核零消费**（plugin_registry 面零读直证＝沿 `contract`/`face_values` 白纸附挂节先例）＝插件自持装载面消费：节可选、形状＝对象携可选 `expose`（字符串数组＝外露实例账键白名单，值域＝`guard_entries[].name`＝按名不按端口＝白名单零端口字面）；缺位／空数组＝缺省态＝零实例身份外露；插件自校验器形状闸＋name 命中校验（未命中＝该元素降格不采＋归因 print-once＝fail-open 族不整件拒）。该节不入注册最小集、不入 business_gate 闭集＝零契约版本滚更义务（v3 维持）。
- **两模式注册面白纸（rev-CTKEYS 引裁三）**＝引擎模式＝顶层 `guard_services` 条目制（唯一端口·看护优先级排序归网关＝GUARDPRIO priority 键在岗）＝**零 gate_target/gate_serve 合法**（llm-basalt 现形制不破·零触零滚更义务）；插件模式＝一组端口打包注册（申报面 `guard_entries` 承载）＋虚拟管理口身份（`gate_target`）＋服务腿真实回环口（`gate_serve`）＝不存在真实虚拟口服务端口；看护两级排序（插件级之间归网关·插件内部级归插件＝申报顺序钉）真源＝DECISIONS MMDINT-ADJ 裁三＋MMDINT 票 §①′＝消费腿归该票 S-6/S-7 射程不入本契约正文。
- **同值律校验落点（rev-CHECKOUT K-6 采纳 C2 点名）**＝主钉＝**内核注册校验器**（申报流向上唯一收口点；插件自检＝可选 fail-early 辅钉，不改变权威钉位置）。**校验器只查字符串等同（engine == guard_entries[i].model）＋非空＋闭集形状，禁查引擎词表合法性**——内核持引擎词表＝违「内核不解释语义册内容」律（§一 注沿册）；词表自洽归插件自持。**rev-CTKEYS 镜像律**＝两键形状合法性同样只在校验器收口（坏形＝整条 drop）＝接线腿（消费侧）禁二次防御＝双闸漂移＝两真源违例。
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

## 七、rev-CTKEYS 落笔登记（2026-12-14·append 节·TK-UNIGW-CTKEYS-20261214-1）

> **契约扩键两枚＝gate_target/gate_serve（business_gate 段可选键）**＝MMDINT 主票 §①′ 条 4 设计字段落形兑现（J-gate_target 已裁）＋C2 三格到料接点兑现。判定件＝MMDINT 票（blob `531611bc`/167）§①′/§六 候裁①② 落裁登记＋DECISIONS DEC-HOST-2026-12-14-MMDINT-ADJ 裁三／DEC-DISP-2026-12-14-CTMF＋D-20261214-mmdint-duty-split §三（内核席一票＝CT 扩键＋S-1/S-2 接线码）。

**形状闸规格表（三处一体＝契约本节＋plugin_registry 校验器＋守卫册两枚）**：

| 键 | 必填性 | 类型/形状 | 缺省与回退 | 坏形处置 |
|---|---|---|---|---|
| `gate_target` | 可选 | 非空字符串（strip 后非空）·URL 面值带 scheme·内核零解释（不查端口值域/host/端口语义） | 缺位＝门 target 回退 config `upstream` 面值（现势逐字节对等） | drop 单条申报·永不 raise |
| `gate_serve` | 可选（**伴随 gate_target**） | 同上 | 缺位＝回退 `gate_target` 面值直用（现势对等律变体） | drop 单条·伴随律违反（孤立 serve）＝drop 单条 |

**验收格对照（守卫册加项具名）**＝X1 两键在场过闸／X2 仅 gate_target 过闸／X3 两键坏形 drop（两臂＝gate_target 值形两臂＋gate_serve 坏形臂同入＝S-4 落码口径）／X4 仅 gate_serve drop（伴随律）／X5 零两键 v0 形制过闸（向后兼容＝现势对等）／X6 未知键格（J-1 甲落值＝drop）；接线腿 W1 两键在场→target==gate_serve／W2 仅 gate_target→target==gate_target／W3 两键俱缺→target==upstream 逐字节恒等／W4 坏形→装载器 drop→接线腿零注册（K-6 链路贯穿）。

**现势对等硬钉**＝现网申报面（business_gate 键集＝`{method_scope, route_prefixes}`·零两键）＋config `upstream` 单源＝三级链末臂＝装载链逐字节现势＝G4 格（现网对等不破＋`selftest_proxy` 全册 exit 0＋引擎模式 guard_services 面零触）。

**C2 接点账**＝ONBOARD ACK（`151117ad`/106）白纸「扩两键＝申报件冻结枚不擅改·候 CT 知会对位滚键」＝本契约落形＝知会触发点＝C2 其仓申报面滚两键＝一票快刀·零等待项；仓内转递副本（`plugin_declaration.py` `9dba5a81`/434＋`plugin_declaration.json` `aebab42d`/137）两键对位滚＋config 运行态滚键＝**分段业务插件席票射程**（内核席本票零写＝两票并行＝接口＝本节形状＝内核出形制·插件填值）；M-F 供料（`64ee20c6`/104）与 BODYMAP 挂起（`0389674b`/72）以 blob 钉指认·不复写正文。

（v1 全文完·转正笔 2026-12-14＝主理代写通道＝票前复核 qa-ctkeys 五格绿绿黄绿绿＋黄点闭合笔随本转正＝§六 消费笔引文按 v0 钉 878c3212 原文逐字复原）

## 八、rev-BHANDLER 落笔登记（2026-12-15·append 节·B-UNIGW-8188-HANDLER-20261215 S-2）

> **契约扩键一枚＝gate_kind（business_gate 段可选键）＋handler 模式 gate_serve 缺位律**＝B 案票面 §二「契约判词（架构席裁）」落形兑现（三处一体＝禁再漏第三钉＝OPS-1215-CONTRACTID-RETRO C-1 三钉同源机检随本票并入 tests/）。§七 为 v0→v1 历史登记节原文零改（append 节制沿先例）；§一 闭集行／§二 分派律／§五 版本行＝现行面值已随滚。

**形状闸规格表（三处一体＝契约本节＋plugin_registry 校验器＋插件自校验器＋守卫册）**：

| 键 | 必填性 | 类型/形状 | 缺省与回退 | 坏形处置 |
|---|---|---|---|---|
| `gate_kind` | 可选 | 面值闭集二值 ∈ {"url","handler"}（内核只查 ∈ 集＝零解释） | 缺省＝"url"＝v1 形制逐字合法（TCP 探活＋relay 现腿零变） | 出集值＝drop 单条申报·永不 raise |
| `gate_serve` | 可选（rev-BHANDLER 伴随律随滚＝伴随 gate_target AND kind≠"handler"） | 形状律不变（非空字符串·URL 面值带 scheme） | 缺位＝回退 gate_target 面值（url 模式现势对等律不变）；handler 模式缺位＝终态（无回退臂需求） | handler 模式在场＝drop 单条（孤立承载键＝形状违规）；url 模式伴随律沿 v1 不变 |

**验收格对照（守卫册加项具名）**＝Y1 两键在场 kind=url 过闸（＝X1 现势对等）／Y2 kind=handler 零 gate_serve 过闸（虚拟口身份保留＝gate_target 在场）／Y3 kind=handler 携 gate_serve drop（缺位律）／Y4 gate_kind 出集值 drop（" Handler"/"inproc" 两臂）／Y5 零 gate_kind v1 形制过闸（向后兼容＝现势对等）；装载腿 W5 kind=handler→register_gate 实体携 kind/alive/handler/loop 四键＋target＝三级链自然派生（handler 申报件零 serve＝回退臂生效＝gate_target 面值＝虚拟口身份载体）／W6 装载 fail-soft＝import/start_runtime 失败＝零注册零门＝内核现势对等。gate_kind 两值＝形状闸只查 ∈ 闭集＝内核零解释（kind=handler 缺 gate_target＝形状面合法＝派生落 config upstream 面值＝载体语义归装载腿＝校验器禁二次防御沿 K-6 镜像律）。

**现势对等硬钉**＝引擎模式条目＋url 形制插件申报（零 gate_kind）＝缺省派生＝装载链逐字节现势＝gate_registry/collector_proxy 两命中位 kind 分派支 url 臂逐字零改（S-1 已验收）。

（v2 全文完·落笔 2026-12-15＝B-UNIGW-8188-HANDLER-20261215 S-2 租约面＝工程席施工笔＝三钉＝本契约＋plugin_registry＋plugin_declaration.py＋守卫册 tests/selftest_plugin_registry.py X/Y 臂）

## 九、rev-EXPVIZ 落笔登记（2026-12-16·append 节·TK-UNIGW-EXPVIZ-20261216-2/3）

> **JQ4 消费笔＝vport 行键射程消歧闭环＋申报附挂节 `status_exposure` 名分白纸**＝ADR-EXPVIZ-vport暴露面裁定（采甲案＝暴露面收口权归插件申报面·缺省零实例身份外露·segments[] 角色聚合行制·双形不留）落形兑现。刀一（查询面构造换代＋申报节＋自校验器形状闸/降格臂＋热更守卫挂点＋镜像随滚）已上线；本笔＝刀二文档面（契约消费笔＋对外接口文档 v4＋对侧回执）。**契约版本零滚**＝附挂节不入闭集不入最小集＝内核装载链天然兼容（内核顶层零野键闸不在岗现读在册＝插件自校验器两侧闸势不对称沿册＝该节内核零消费）。§八 为 v1→v2 历史登记节原文零改（append 节制沿先例）。

**形状闸规格（插件自校验器收口＝非内核三处一体＝本笔不触 plugin_registry）**：

| 键 | 必填性 | 类型/形状 | 缺省与回退 | 坏形处置 |
|---|---|---|---|---|
| `status_exposure` | 可选 | 对象（携可选 `expose`） | 缺位＝缺省态＝零实例身份外露（`ports` 键整键不出现） | 节非对象＝形状闸报错（装载器 fail-open 族归因） |
| `status_exposure.expose` | 可选 | 字符串数组（携则非空元素）；值域＝`guard_entries[].name` | 缺位/空数组＝缺省态 | 非字符串数组＝形状闸报错；未命中 name 元素＝降格不采＋print-once 归因（不整件拒） |

**验收格对照（守卫册加项具名·已随刀一落码随钉）**＝T3a 段行数＝申报段别基数（D/T/V 三行）／T3b 段行五键形状（instances/instances_up/in_flight int＋all_open bool）／T3c 两问机答对等（role=="D" instances 之和恒等）／T3d 双形不留（顶层 in_flight map 退场＋缺省态 ports 整键不出现）／T3e 空窗逐段 in_flight 恒等 0／T3f queued 缺位如实沿册／T3g 缺省态回包文本级零 vport 身份（全 vport 字面零出现）／T3h 校验器形状闸收 status_exposure 附挂节／T3i 降格臂＝未命中 name 归因不整拒／T3j expose 臂 ports[] 恰含白名单命中行（六键＝name/vport/role/open/upstream_up/in_flight，role 随 rev-EXPWLIST 滚钉）／T3k expose 臂 segments 面照在＋降格 name 零行。

**现势对等硬钉**＝落笔时点现网申报本体零 `status_exposure` 节＝缺省态＝查询面回包零实例身份外露＝G4 格（现网对等不破＋守卫全册 exit 0＋内核 plugin_registry 零触碰直证）。rev-EXPWLIST 随滚注（2026-12-16·TK-UNIGW-EXPWLIST-20261216-1）＝申报本体已按对侧申领挂 `status_exposure.expose=["comfy-A"]`（D 段一行外露）＝白名单启用态在岗；同笔 expose 臂命中行五键→六键滚钉（新增 `role` 段别键＝name+vport+role 三元组凑齐＝缺位不猜律沿册）；缺省态语义（节缺位＝`ports` 整键不出现）与守卫面零变（守卫册缺省态钉已夹具隔离＝运行申报件挂白名单不连带缺省态钉）。

**JQ4 射程闭合确认**＝①内核 unified-status/v0 壳（`/gateway/status`）`ports[].vport` 行键＝LLM/内核域门面零触在册；②生成域查询面＝新形制定态；两域分立＝「任何改名须另票」律对两域继续有效。

**rev-UPLOADROUTE 登记（2026-12-16·TK-UNIGW-UPLOADR-20261216-1）**＝生成域路由册补注册 `POST /comfy/upload/image`（在册 12 路）＝ComfyUI 原生 multipart 上载 verbatim 透传臂：转发受管 A 段宿主（宿主与 LoadImage 祖先落点同源律＝A_URL 对表值流转零端口字面）、上游 status/body 零改写（应答 `name` 字段＝对侧提交载荷回填契约位）、非 multipart→400 `missing_multipart_body`／宿主不可达→502 `upstream_unreachable`；裸 `/upload/image` 维持不注册＝命名空间纪律（default-deny 沿册）。守卫册随滚＝T0a 闭集等式 14 值／T0f 注册存在性＋裸径零注册／T10a×2 校验臂具名／T10b 上游 stub 透传恒等（path/字节/CT boundary 三恒等）。

**rev-REGCONSUME 登记（2026-12-17·TK-UNIGW-REGCONSUME-20261217-1）**＝生成域语义提交路补注册 `POST /comfy/generate`（路由册现读 17 枚闭集内·/comfy 门前缀零扩）＝注册名＋语义参数→RoundAbout 注册表直读腿（registry_face.py 单一读腿＝models.yaml∪models.local.yaml 现读＋(mtime_ns,size) 守卫＋last-good＋registry_paths 申报零硬编码）取图/bindings/defaults/params 渲染整图→进既有受理链（shape_gate→双模开关消费腿→闸派发→size 窄注入→Job 入栈→计量＝与 h_prompt 共用一套词汇与编排，h_prompt 字节零动）。请求体闭集＝`{"model": 注册名或别名, "params": {}, "client_id"?: str, "seed"?: int}`；拒面具名＝400 `bad_generate_body`（shape_error 族）／403 `registry_path_unset`（申报段缺位禁猜路径）／403 `not_in_registry`（册外名＝在册模闸源归一注册表）／403 `references_unsupplied`（带 `references` 参考图族条目＝语义路渲染腿缺参考图供给臂＝提交前拒放不落计量＝rev-REFWIRE 登记段）／500 `generate_render_failed`（条目内容质量归注册表维护方＝「取到就能用、取不到就拒放」）；成功回包与 h_prompt 同形制 `{prompt_id, node_id}`＋计量提交行带 `reg_name` 注册名维度（family 词汇零改＝两维分立）。查询面词汇贯通＝`/comfy/ports` 与 `/comfy/status` 各并一顶层 `registry` 键（同一行源 `_registry_rows()`＝单一读腿零第二套回显＝只加键沿超集律；读腿缺位＝整键缺位不猜）。热改语义＝注册表增/摘名 ≤5s 生效零重启（HOTWIRE 巡检拍 mtime 守卫；活体两臂证成＝增名回显随动＋新名可提交／摘名旧名＋别名双拒＋回显回落）。已知覆盖缺口随宣＝参考图族条目（合并面 20/36）的语义路渲染腿缺参考图供给/剪枝臂；rev-REFWIRE 登记（2026-12-18·TK-DEFECT-REFWIRE-20261217-1·已完结）＝该缺口最小刀已收口＝带 `references` 条目提交前 403 `references_unsupplied` 具名拒放（不落计量）＋序列化面占位守卫具名归因；参考图正刀（渲染腿供给/剪枝实装）＝REFPRUNE 另票候名；「参考图族已支持」仍＝禁语（拒放≠支持）。守卫册随滚＝registry_consume 30 钉新册／parity 51→55／consume_legs 16→17（C9 h_prompt 段哈希恒等钉）／termdom 路由册 17。
