# TK-UNIGW-GATE-20261214-1 开发票草稿（开发·内核五件②路由门禁＝门机制族吸收·K-7 抽取枝）：内核新增门机制容器（门注册/开闭差分/探活/TTL/门亡账亡五段骨架）＋collector_proxy 路由门挂容器问讯腿（insert-only·缺省零注册＝现势逐字节对等）＋挂腿经参注入

- Status: **正式**（主理转正 2026-12-14·搬桶 tickets/ 随转正笔·候裁三枚主理直裁见文末终裁笔〔C2 会签＝知会级·异议走修票〕；**施工硬前置不变＝候 C2 S-3 抽取供物体落账**＝租约前 S-3 不落＝不施工＝真闸点名在册）。
- 票型＝开发（九类取一·施工票通道）
- 起草席位＝architect（修票权＝架构）
- 开端读数（起笔当轮现读·施工笔起笔另现读覆写）：ANCHOR＝`55570b7`（main＝origin 齐平）；`git status --porcelain`＝空＝跟踪面零脏。GS4NAME 在飞验收＝写集与本票零交集登记（其写枚＝tests 两枚·本票写集见 §②）。
- 现场码 blob／行数（当轮 hash-object 现钉）：`gateway/collector_proxy.py` `817bbc6e09dde2c5f0eba73e283b2da725482c6b`／**2613**（rev17w）。
- 前置票登记＝票链前置均已完工在岗：REG（注册/校验/装载三原语先例＝`gateway/plugin_registry.py` `324e91c5…`/212）＋HOOK（挂点/fail-soft/注册来源载体①先例＝`gateway/hook_registry.py` `d66a46bd…`/111＋collector_proxy `_hook_query` :109-133）；**跨面供物体前置**＝C2 抽取刀供物体（S-3·未落＝见 §④ 施工前置点名）＝本件非票＝不落则租约不发。
- 编号自查＝tickets 桶＋drafts＋`.collab/ledger/`＋全 `.collab/` grep "TK-UNIGW-GATE"＋`git log --oneline --all` grep "GATE-202612" 当轮现读＝唯一命中＝供单 v2 :43「C1 起草件＝TK-UNIGW-GATE-20261213-1 **族**」一行＝该行为起草窗**预指**（v2 白纸「本件不预钉」）＝非落件非占号；本票取 **20261214** 顺开票日惯例（开票点名笔＝DEC-HOST-20261214-GATEK7-START）＝v2 预指措辞勘正归主理面随动账一行登记。票号可用。
- countersign 呈报值＝族体 `sha256("TK-UNIGW-GATE-20261214")[:16]`＝**`a1d653f89bd02c6a`**；含顺位后缀现算 `sha256("TK-UNIGW-GATE-20261214-1")[:16]`＝`187c6db121cd780f`
- 候裁点＝三枚（G-1 门注册形状／G-2 差分事件语义／TTL 载体＝G-3）＝S-4 接口面会签未出（供单 v2 R-3 邀约维持）＝起草席不自拍＝见 §六 候裁单列（终值＝主理裁＋两域各一笔落字会签即闭）。
- 止痛归因声明＝不适用
- 三问可答字段＝豁免申报一行＝机制语义真源＝契约 §二 :53-54 门机制族点名＋§五 :76 K-7 抽取枝（已裁面）＋DECISIONS GATEK7 三笔（START/RECEIPT/SUPPLY-V2）＋C2 DOORLIFT 件 A/B/C 料（S-1 基本落账半销＝起草径取为真源·残余细节以函数名现读补齐＝C2 白纸「以函数名为准」在册）。
- 三域归属＝仓机制层
- 威胁实例背书＝推演标：门机制现行载体在 C2（契约 §二 :54 白纸「机制层现行载体在 C2」）＝内核不吸收则①C2 插件重构刀后机制段悬空（上交链断）②内核路由门只能单径透传＝插件门（business_gate.route_prefixes）无承接面＝三件制③闭环落空；零实发，如实标注。真源先例＝DEC-HOST-20261214-GATEK7-RECEIPT 净判定「起草前置已齐可开票起草」。
- 产品闸状态＝判定件指向＝`docs/unigw-architecture.md`（blob `881aa6f8…`/60）§一 :13 内核五件②「路由门禁（纪律 C1 自持＋门机制族吸收——内核五件唯一非 C1 自持件，K-7 采抽取枝）」＋§五 :34 C2 面③门机制上交＋§六 :47 唯一未开件行；`docs/backend-plugin-contract.md`（blob `878c3212…`/88）§二 :52-55（业务门口径＋门机制族五列举＋「回环谓词留内核、报文形状策略随插件申报走」）＋§五 :76 K-7；DECISIONS（blob `9bfe4da5…`/462）GATEK7-START/RECEIPT/SUPPLY-V2 三笔在册。
- 产品符合性确认＝对外零可见行为变＝申报一行：缺省零注册＝问讯腿恒缺位＝现势逐字节对等（REG/HOOK 同款律）；门转发腿只在 C2 插件门注册在岗后生效＝本票落码窗 A 侧（NAS）零触；401 报文/unified-status/v0 零触碰沿册。
- 前端三闸输入声明＝不适用（零前端改动＝申报一行）。

## 引用真源（现读坐实·只指不搬）

- C2 拆刀料＝`.collab/inbox/EXT-2026-12-14-C1-DOORLIFT-SPLITMATERIAL-v1.md`（blob `7dcae3dc…`/71）＝**A 清单**（门机制段现位具名＝五列举全覆盖：多门听受 `_doors_of`/`_ensure_doors`·开闭差分 `_door_open`/`_door_close`＋`_QUEUE_READS.pop` 门亡账亡摘除点·探活 `_probe_tcp` :2759·TTL `_queue_read_*` 族·门路由中间件段/控制腿/挂环点行锚在册·载体 `gateway/comfy_gateway.py` HEAD ad52a7d 快照）＋**B 抽取枝口径**（F1-C 外提缝注释面线索＝机制段已带外提缝）＋**C 前置拆刀料**（唯一环 `_door_patrol` 1s 既有节拍＝零新环零新线程律在册；挂腿＝`_queue_read_refresh`＋`_evict_*` 四枚＋门亡账亡摘除点＝改「经环挂点参数注入」）。
- 我方供单现势＝`.collab/outbox/EXT-2026-12-14-GATEMECH-K7-SUPPLY-v2.md`（blob `92d79c5a…`/57）＝S-1 半销/S-2 清单销排期未销/R-2a 前置拆刀点名在册/R-2b 抽取供物体残欠/R-3 会签邀约维持。
- 契约 §二 :53-54＝「内核鉴权（唯一真源 keyauth 族）→ default-deny 路由门禁 → 按 route_prefixes 交插件门」＋门机制族五列举（多门听受/开闭差分/探活门/TTL/门亡账亡）＋「回环谓词留内核、报文形状策略随插件申报走」；§一 :22-23 business_gate 两键（route_prefixes 闭集/method_scope 透传形状声明＝内核不改字节）；§五 :76 K-7 抽取枝形式意向。
- 现码路由门锚（collector_proxy blob `817bbc6e…`/2613 当轮现读）：`_AUTH_ALLOW` :1026-1028（代码硬钉闭集）／`_PROBE_ALLOW_ROUTES` :1037＋`_probe_ip_ok` :1039-1060／`_basic_key_view` 取头改写腿／do_POST 顶闸 :1938-1942（闸后 :1963 `path not in ("/v1/chat/completions","/v1/messages") → _pass_post`＝透传分流点）／do_GET 兜底闸 :2263-2266＋透传腿（local 答完→闸→本地账页插段→relay）。**挂问讯腿位＝两闸之后、透传分流之前**（POST :1963 分流点前／GET 兜底闸后 relay 前）。
- **防混登记（纪律①同名异实镜像）**＝本票「门机制族」≠ collector_proxy 既有 `Gate` 族 :464-612（FIFO 排队闸＝admission 面＝架构书 §四-1 YAGNI 只登记件）≠ 鉴权 key 闸（keyauth 族＝①号内核既产物）＝三门语义各归其面；本票零触 Gate 族零触 keyauth 族。
- HOOK 先例面＝注册来源载体①＝内核族显式调用（hook_registry docstring 白纸）＋挂点回读语义写死（返回值在场含假值即终值；仅 None＝缺位/异常→内核默认；`or` 回退禁用判缺 `is None`＝HOOK 随修注①效力面值滚用）＋insert-only 缺省零注册＝现势逐字节对等（G4 字节对等组先例）。
- 架构书 §六 :49 未定项现势＝「残存未定项＝路由门禁门机制接口面一枚」＝本票 §六 候裁三枚＝该残存的裁面（经 S-4 会签程序收口）。

## 〇、四字段自包含

### ① 目标

一句话终态＝内核新增门机制容器 `gateway/gate_registry.py`——**五段语义骨架吸收**：门注册（多门听受＝门键→门实体）／开闭差分（名单对表→开新门·撤亡门）／探活（raw TCP connect_ex 级＝沿 watch-guard §3 L1 同法）／TTL（门伴读数带时效）／门亡账亡（门闭或重指定→其伴读数账同摘）——**容器只持骨架与挂点，门语义与数值策略留插件/申报面**（K-7 抽取枝口径＝机制体自 C2 抽取供物体搬运，C1 独立重写＝违裁禁行）；collector_proxy 路由门增**门问讯/转发腿**（insert-only，缺省零注册＝现势逐字节对等，命中门前缀＝按申报 method_scope 透传转发＝内核不改字节）；挂腿（TTL 读数/清退观察/门亡账亡摘除）一律经容器**参注入挂点**（沿 HOOK 载体①内核族显式调用＋C2 C 段拆刀取向＝机制段自足、观察腿留消费侧按需重挂）；守卫册随码。

### ② 规格

**写集闭集（exact 枚举·禁通配扩面）：**

```
gateway/gate_registry.py            ← S-1 新建：门机制容器（五段骨架原语＋挂腿注册面＋词表纯度）
gateway/collector_proxy.py          ← S-2 修改：路由门问讯/转发腿（insert-only·两闸后分流前）＋版本针随册
tests/selftest_gate_registry.py     ← S-3 新建：机检守卫册（免真机 in-process 夹具）
data-defs/gate-mechanism-note.md    ← S-4 新建：机制面注记（data-defs 随册面·描述只指不搬）
CHANGELOG.md                        ← S-5 随册登记（若主理裁不 bump＝闭集内允许空触）
```

**S-1 门机制容器（五段语义＝A 清单五列举的对位吸收·码体＝S-3 供物体搬运落点）**：

1. **门注册段**＝门实体注册/注销/对表三原语（`_doors_of`/`_ensure_doors` 等价语义＝现名只作料锚）；注册来源＝载体①内核族显式调用（沿 HOOK；申报驱动载体＝三处一体随插件重构刀另票＝不入）。注册形状签名闭集＝候裁 G-1。
2. **开闭差分段**＝名单对表→差分驱动开/闭（`_door_open`/`_door_close` 等价语义）；差分事件消费形制＝候裁 G-2；任何状态变更一行归因（沿 REG/OBS 归因不刷屏口径）永不 raise。
3. **探活段**＝raw TCP `connect_ex` 级（`_probe_tcp` 等价语义；端口/节拍＝注入参数＝数值策略不归容器）；回环谓词沿「留内核」点名（契约 §二 :54）＝该谓词入容器或复用现码归施工窗按供物体定。
4. **TTL 段**＝门伴读数 dict＋时效戳（`_QUEUE_READS`/`_QUEUE_READ_TTL_S` 等价语义）；TTL 秒数＝注入参数；读数刷新腿/清退观察腿**不直呼**＝经挂点参注入（G-3 射程）。
5. **门亡账亡段**＝门闭/重指定→其伴读数账同摘（`_QUEUE_READS.pop` 三挂点等价语义）；摘除点由容器差分段内联触发（门实体亡＝伴账亡＝原子）。
6. **词表纯度＋import 纯度**＝容器零门语义词汇（want-face/梯级/门语义算式零入件＝守卫 AST 字符串常量钉＝K-6 禁查词表镜像）；import 面＝stdlib（零 gateway 互 import＝守卫钉）；永不 import 插件代码（架构书 §七）。

**S-2 collector_proxy 挂腿（insert-only·施工窗现读线锚为准）**：

1. import 腿＋问讯腿一枚（形制滚用 `_hook_query`＝fail-soft：容器侧任何异常吞一行归因→现路径＝内核默认）；问讯只在两闸后分流前单点（POST :1963 分流点前／GET 兜底闸后 relay 前）＝单 dict 查表缺位零额外开销＝永不入 relay 转发热路径加算。
2. 命中腿＝门实体 target 转发（透传形状声明＝内核不改字节＝契约 §一 :23 method_scope 语义；转发宿主形制＝BaseHTTPRequestHandler 侧＝C1 实现权＝K-7「接收形制候裁归 C1」白纸在册＝搬运体细节候 S-3 供物体）。
3. 缺省/未命中＝现路径逐字节现势（G4/G5 字节对等组钉）；`GATEWAY_VERSION` 版本针随册 bump（族针一枚＋旧值零锁＝目标值施工窗现读顺位＝rev17w 后顺位不预写死）。
4. **零触碰清单**：Gate 排队闸族 :464-612 零动；keyauth 族/`_AUTH_ALLOW`/`_PROBE_ALLOW_ROUTES`/`_probe_ip_ok`/`_basic_key_view`/`_AUTH_401_BODY` 字节零动（A 契约四键零触碰沿册＝WLRETIRE 刀笔受 S-5 时序硬门归另票）；鉴权顶闸/兜底闸位置与短路语义零动（门问讯在闸**后**＝default-deny 构造不破）；401 记账/ledger 出口/monitor/status 面零动；`backend_plugins` 装载器（plugin_registry）零改（申报→门实体的接线腿＝插件在岗时另段＝若需＝随会签终值裁入 S-1/S-2 面＝不开新写枚）。

**S-3 守卫册**（免真机 in-process·容器直实例化＋loopback 探活端口夹具）：

- T1 注册/对表正格＝注册 N 门→对表名单变→开新/撤亡差分正确＋一行归因；
- T2 探活夹具格＝本地 listen 端口＝活／关闭端口＝亡（connect_ex 级直证）；
- T3 TTL 时效格＝读数置入→过 TTL→读数失效语义正确（TTL 秒＝夹具注入参数）；
- T4 门亡账亡格＝门闭/重指定→伴读数账同摘（三挂点等价态各一格）；
- T5 fail-soft 钉＝容器任何原语异常→调用腿吞一行归因→内核默认路径＝永不 raise 永不破面；
- T6 缺省零注册钉＝未注册＝问讯恒缺位＝现势对等（G4 组互锁）；
- T7 词表纯度＋import 纯度 AST 钉＝容器件字符串常量零门语义词族＋import 根 ⊆ stdlib（REG T4/G7 先例滚用）；
- T8 路由门不破钉＝问讯腿插入后 default-deny 构造直证（闸后位置＝ast/行位判）＋401 报文字节对等组零反转销。
- 运行读数＝`python tests/selftest_gate_registry.py` 退出 0。

### ③ 验收标准（全机械可判）

- G1 `python tests/selftest_gate_registry.py` 退出 0（T1–T8 全绿）；
- G2 `git diff --name-only <ANCHOR>..HEAD` 输出 ⊆ S-1..S-5 五枚（写集闭集直证）；
- G3 `git diff --name-only <ANCHOR>..HEAD -- docs/ config.json data/ monitor/ reporting/ gateway/plugin_registry.py gateway/observability_container.py gateway/hook_registry.py gateway/keyauth.py gateway/env_profile.py gateway/env_probe.py gateway/ledger_watchdog.py` 输出**空**（契约面＋内核他件零回改）；
- G4 `python tests/selftest_proxy.py` 退出 0（现势面零回归＝缺省零注册字节对等组不反转＝HOOK G4 先例滚用）；
- G5 邻面回归各退出 0：`selftest_plugin_registry`（24 格）·`selftest_meter_exit`·`selftest_gateway_status`·`selftest_monitor`；
- G6 `git ls-files | grep -v / | grep -v '^config.json.example$' | sort | wc -l` ＝ **10** 恒等（当轮现跑＝10 直证；新落件全在 gateway/tests/data-defs 子目录＝仓根零增减）；
- G7 A 契约四键零触碰直证＝`git diff <ANCHOR>..HEAD -- gateway/collector_proxy.py` 中 `_AUTH_ALLOW`/`_PROBE_ALLOW_ROUTES`/`probe_allow_ips`/`_AUTH_401_BODY` 四词号差分行数＝0（WLRETIRE 刀面零触）；
- G8 import 面差分钉＝collector_proxy import 根集合差分 ⊆ {`gate_registry`} 一枚＋gate_registry 自身 import ⊆ stdlib（AST 制）。

**灰度判据（票内声明字段）**＝G1–G8 免真机全绿＝施工收口；缺省零注册＝现势逐字节对等＝A 侧零换窗配套；门转发腿生效＝C2 插件门注册在岗后＝其时点属换码窗工序（权属用户口令·开发调试期换码窗主理自主沿长期裁定＝架构书 §六 :48）。

**证伪条件（票级）**＝G4/G5 任一红＝现势回归＝收口门回退回流缺陷票；G7 非空＝A 契约击穿＝收口门回退；G2/G3 越界＝回退修票；**租约前 S-3 供物体未落＝本票不施工**（§④ 前置点名＝违例＝排刀违规归因面）。

### ④ 边界约束

- **施工前置点名（硬）**＝候 C2 S-3 抽取供物体落账（可搬段闭集＋零 C2 域 import 直证＋行为等价测试面回执＝供单 v2 R-2b）；票可转正候裁，**租约前 S-3 不落＝不施工**；若 C2 随回执白纸「免中间态枝」（C1 从 A 清单直搬＋C1 侧自行挂腿接线），则前置改判随该白纸＝两枝归 C2 拆刀设计权（v2 R-2a 在册）。
- 本票 ≠ C2 前置拆刀（挂腿参数化刀体在 C2 仓＝其另票承接 R-2a＝本票只消费其取向＝零指令权 EXT 制沿册）。
- 门语义类不搬＝want-face 梯级算门 `_want_door_lines`＋`gateway_tiers.yaml`＋申报件 `strategy_refs.door_semantics` 归属钉＝随插件走（A 清单段外沿册＋契约 §一 :29 K-3⑤ 归属点名）。
- 内核不解释语义册＝容器只持门键/前缀形状/探活端口/TTL 数值挂点＝零引擎词表零门语义词（T7 钉）；内核永不 import 插件代码＝两仓零跨仓 import（Q3 甲·架构书 §七）。
- 候裁三枚＝S-4 会签未出＝终值＝主理裁＋两域落字（§六）；起草席不自拍。
- 票间关系＝GS4NAME（在飞验收·tests 两枚）＝写集零交集可并行候刀面；SUBLEGSW＝同文件（collector_proxy）必串行＋其口令硬门在册；HOOK/REG/OBS/ENVFACT/SEQLEG 已完工＝本票对其码面只读（G3 零回改钉）。
- A 面挂账＝门转发腿生效窗＝C2 插件在岗后＝届时随插件重构刀对表知会归主理面（本票落码窗零 A 侧动作＝如实申报）。
- 回执与 commit 纪律＝转正 commit subject 带 `[TK-UNIGW-GATE-20261214-1]`＋Refs 三钉；施工笔起笔现读覆写 ANCHOR＋重钉 blob＋行号现钉（勿沿用本票行号）。

## 五、租约＋countersign（呈报字段·候签注）

- seat=engineer；path_globs＝`gateway/gate_registry.py`·`gateway/collector_proxy.py`·`tests/**`·`data-defs/gate-mechanism-note.md`·`CHANGELOG.md`（tests 通配沿先例·票面 exact 为准）；
- deny_globs＝`gateway/plugin_registry.py`·`gateway/observability_container.py`·`gateway/hook_registry.py`·`gateway/keyauth.py`·`gateway/env_profile.py`·`gateway/env_probe.py`·`gateway/ledger_watchdog.py`·`gateway/keys_pull.py`·`config.json`·`data/**`·`logs/**`·`monitor/**`·`reporting/**`·`docs/**`·`MANIFEST.md`·`.collab/designs/**`·`.collab/decisions/**`；
- countersign 呈报＝`a1d653f89bd02c6a`（族体）／`187c6db121cd780f`（含后缀照登）；租约候架构签注后 lease-issuer.py 实例化＝**签注前置含 S-3 落账判定**（§④ 硬门＝签注时点随供物体到料）；
- 架构席本票笔写域＝`.collab/tickets/drafts/` 票面一枚＝零越界；
- claim 登记表零引用＝投递前对账槽行不适用＝如实申报。

## 六、候裁单列（起草席不自拍·S-4 会签未出＝终值候两域落字＋主理裁）

- **候裁 G-1＝门注册形状**：
  - 甲＝**门键＋门实体两参注册**（起草缺省＝沿 A 清单 `_doors_of` 等价语义搬运形制：门键＝具名小写连字符形状〔沿 PLUGIN_ID_RE 同族〕；实体＝{target(host:port), route_prefixes, 节拍/超时数值槽}＝数值全注入）；
  - 乙＝申报驱动整批装载（直读 `backend_plugins` business_gate 段＝三处一体扩面＝归插件重构刀载体②届时另票＝本票不预载）；
  - 丙＝主理另定。
  - 推荐＝甲（K-7 抽取枝＝等价语义先搬；乙＝载体②＝HOOK 同款两立律在册）。
- **候裁 G-2＝开闭差分事件语义**：甲＝**容器内联状态迁移＋一行归因＋挂点回调**（起草缺省＝差分即迁移＝观察腿经挂点参注入＝沿 C 段拆刀取向「机制段自足、观察腿留消费侧按需重挂」）；乙＝差分事件队列 pub-sub（现无第二消费者＝YAGNI 倾向）；丙＝主理另定。推荐＝甲。
- **候裁 G-3＝TTL 载体**：甲＝**容器内读数 dict＋时效戳**（起草缺省＝`_QUEUE_READS` 等价语义搬运；门亡账亡＝容器差分段内联触发＝伴账归属性成立）；乙＝读数账归消费侧自持、容器只留门实体（门亡账亡语义悬空＝结构性弱点具名）；丙＝主理另定。推荐＝甲。

**不挂候裁面（点名勿呈）**＝五段语义闭集本体（契约 §二 :54 已列举）／抽取枝 vs 重写枝（K-7 已裁）／门语义归属（K-3⑤ 已点名）／A 契约四键零触碰（已裁沿册）／挂腿参数化刀体（C2 面 R-2a）。

（草稿态：未开票、未签注租约、未施工；转正/放行归主理拍，候裁三枚归主理＋C2 S-4 会签程序。）

## 主理终裁（append·2026-12-14·DEC-HOST-20261214-GATE-ADJ 誊录指针）

呈拍自检＝三枚候裁各枝均不越硬约束（A 契约零触碰／内核不 import 插件代码／词表纯度／写域闭集）＝手段级直裁不呈拍：
- **G-1＝甲**（门键＋门实体两参注册·数值全注入）＝K-7 抽取枝等价语义先搬；乙＝载体②申报驱动＝三处一体扩面＝归插件重构刀另票（HOOK 同款两立律在册）。
- **G-2＝甲**（容器内联状态迁移＋一行归因＋挂点回调）＝沿 C 段拆刀取向「机制段自足、观察腿留消费侧」；乙 pub-sub＝现无第二消费者 YAGNI 驳回。
- **G-3＝甲**（容器内读数 dict＋时效戳·门亡账亡内联原子）＝伴账归属性成立；乙账归消费侧＝门亡账亡语义悬空＝结构性弱点驳回。
- C2 会签面（S-4＝R-3 邀约）改定性＝知会级：三枚终值经主根窗随转正笔知会 C2，异议走修票通道＝不拦转正；**施工硬前置 S-3 不落＝零租约零排刀不变**。
- 转正＝drafting→**正式**（搬桶 tickets/）；与 SUBLEGSW/HOOK 同文件族＝排刀必串行沿册。

**收文随册（主理·2026-12-14·DEC-HOST-20261214-K7REPLY-RECEIPT 在册）**：C2 回执 EXT-2026-12-14-K7-SPLITPLAN-C2-REPLY-v1（inbox 归档 blob 72f1efcf…/106）＝R-2a 甲枝排前置拆刀（排期建议 P3/P4 后）＋R-2b 供物体四格形制确认＋R-3 三枚 C2 笔落字＝本票 §六 三枚候裁终值与之对表语义吻合无冲突＝S-4 知会级会签即闭。留裁项落裁＝门路由中间件段在射程（S-1 命中腿对位）／控制腿族＋挂环点不在射程（归 C2 业务插件域）。施工硬前置不变＝候 S-3 供物体落账。
