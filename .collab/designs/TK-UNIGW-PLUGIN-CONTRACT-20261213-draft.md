# 插件注册契约 v0（backend-plugin/v0 草案·C1 起草面·落字前候 C2 对位核读）

- 编号族＝TK-UNIGW-PLUGIN-CONTRACT-20261213（设计件·非施工票·不落代码）
- 依据＝§八 SKELETON 定案（内核五件＋体外两件＋插件 N 件）＋§九 分工三件制＋DECISIONS 口径链（PLUGIN-FACE 三接口闭集／MONITOR-ZONE／WATCH-ZONE／ENVPROF 系／MATRIX-C2-ACK 三拆四钉／DIVISION 三修正）
- 效力＝草案。落字（转正为契约文档进 docs/）前 C2 做一次对位核读＝修正三在册程序。既有切缝四枚按既入册约束直接入契约不重议。
- 层级纪律（DEC-HOST-20261213-LEVELS 用户口径）＝类级与引擎级两层分立：类级＝llm／mmd（多模态生成类缩写·与 llm 同形制对称）；引擎级＝Basalt·Strata·vLLM·SGLang·Llama.cpp ／ **ComfyUI＝通用多模态生成类后端引擎**（该类专业实例，与 Basalt 对位同为引擎级）·tela 等。初版 domain 枚举 llm|comfyui 混列（类名与引擎名并置）＝已勘正＝domain 只选类、engine 标具体后端（对位花名册 model 字段；花名册 use 系流量性质标签口径不重议）。
- 类级命名对称律（LEVELS rev·用户口径「llm 对称的应是 mmd」）＝类级枚举值禁缩写与全词混排＝llm|mmd 同形制；mmd 两仓现码零占用直证（无冲突窗）；mmd＝multimodal-generation 缩写白纸入册。
- 字段命名纪律（LEVELS3 全面扫描登记·本席自检）＝①**异名同实禁**＝契约 engine 与 guard_entry.model 指同一事实（引擎级具名）＝双写须同值（校验器机检钉），watch-guard/v0 闭集已裁 model 名不动、契约侧对位钉同值律＝扫描唯一命中；②**同域同后缀制**＝本契约 id 族统一 `_id` 后缀（plugin_id/section_id/row_schema_id）；③**分层三字段制沿册不重开**＝花名册 use（流量性质）/role（岗位）/model（引擎）三标签各持一层＝LEVELS 两层制在花名册侧的既有实现（花名册 use=comfyui 系历史流量性质值＝运维册面词汇，契约 domain 枚举不沿用＝两本册两个词表各归其面，册间翻译只在对位表白纸）；④版本号形制族＝`域/vN`（watch-guard/v0·backend-plugin/v0·unified-status/v0）同制已对称。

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
    { "section_id": "具名", "source": "内存实时读数", "render_hint": "内核 UI 组件名枚举" }
    // 禁：账本读出口（切缝①）；禁：内核容器硬编码该段域字段（切缝④）——段字段由申报携带
  ],
  "metering": { "row_schema_id": "行制语义册具名" },   // 接口③a 记账行制语义（见三）
  "guard_entry": {                              // 接口③b 守护条目（＝watch-guard/v0 字段闭集全量复用）
    "port": 0, "launch": { "cmd": [], "cwd": "" }, "enabled": 0, "use": "", "role": "", "model": ""
    // 三条件沿册：可关·可拉·launch 绝对路径指该服务自己的脚本
  },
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
- 插件看护本体不入内核＝独立模块守条目（Q2 甲）。

## 六、候 C2 对位核读点（修正三程序·点名六枚）

1. 申报最小集字段名/形制（尤其 guard_entry 与其 profile watch 段现行字段咬合度）；
2. 行制信封公共键四枚是否够其 task_metering 甲乙档；
3. observability 申报是否覆盖其已列插入段候选清单（Y2 五枚）；
4. vport 消歧前禁改名的射程确认；
5. engine↔guard_entry.model 同值律的校验落点（内核注册校验器钉 vs 插件自检钉）；
6. C2 面四刀（§九）与契约交付顺序的对位表认领。
