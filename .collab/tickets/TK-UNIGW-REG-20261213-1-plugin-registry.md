# TK-UNIGW-REG-20261213-1 开发票（开发·内核票一）：插件注册地基＝注册表声明件载体＋注册校验器（K-6 主钉）＋装载形状预检＋last-good 保旧

- Status: **正式**（QA 票前复核黄0放行→四候裁主理直裁 DEC-HOST-20261213-KERNEL4-ADJ→黄四枚随修注落票→主理转正 2026-12-13·沿 TK-UNIGW-WATCH-20261213-1 先例）；不落代码＝本票只开票面，施工归工程席候派发。
- 票型＝开发（九类取一·施工票通道）
- 起草席位＝architect（修票权＝架构）
- 开端读数：ANCHOR＝`480a131`（起笔当轮现读 `git rev-parse --short HEAD` 回执）
- 前置票＝无（CONTRACT-FINAL 白纸「§六 分刀路线禁排施工刀口径已解除＝按票链放行」；本票＝内核五件票链首票）
- 编号自查＝tickets 桶＋tickets/drafts＋ledger＋全 `.collab/` grep "TK-UNIGW-REG" 当轮现读零命中＝票号可用
- countersign 呈报值＝族体 `sha256("TK-UNIGW-REG-20261213")[:16]`＝**`60f48484ac73929f`**；含顺位后缀现算 `sha256("TK-UNIGW-REG-20261213-1")[:16]`＝`fd133598cfcfdb5e`——两值并存照登沿 METEREXIT/WATCH 勘正先例
- 候裁点＝一枚＝**终裁在册**见 §六（裁甲＝`backend_plugins`·主理裁定随黄线放行落笔）
- 候处置完成条件＝无此类登记
- 止痛归因声明＝不适用
- 回执收口并笔＝候裁一枚落定后随回执尾段
- 放行登记落位＝票面尾段 append
- 三问可答字段＝豁免申报一行＝机制本体真源＝契约书 §一/§五＋架构书 §六（已裁面），本票＝实装笔非立项票
- 三域归属＝仓机制层
- 威胁实例背书＝推演标＋禁入排程重档＝畸形/漂移插件声明喂入注册面＝单条 drop 永不 raise 的形状闸（真源形制先例＝`_validate_guard_item` drop 制 :271-341＋`load_keybook` 脏行跳过 :186-218）；零实发实例，如实标注
- 产品闸状态＝判定件指向＝`docs/unigw-architecture.md`（blob `185b1fc3…`／48 行）§六 施工路线＋`docs/backend-plugin-contract.md`（blob `878c3212…`／88 行）§一/§五＋DECISIONS `DEC-HOST-20261213-CONTRACT-FINAL`（blob `b30284a5…`／388 行）——判定件一票多指合法
- 产品符合性确认＝零用户可见行为变化（新键缺省空＝零注册＝现势逐字节对等）·槽申报一行
- 前端三闸输入声明＝不适用（非前端类·申报一行）

## 引用真源（现读坐实·引用不回放）

- 契约书＝`docs/backend-plugin-contract.md`（blob `878c321279ce1d5ce7fb4eba666006accd073c3d`／88 行）——§一 申报最小集（plugin_id/domain/engine/business_gate/observability/metering/guard_entries 复数 16 键引用制/env_profile_deps）；§五 :73 装载形状律（形状预检＋装载＋last-good 保旧＝F-4 族·漂移降格不阻塞服务）、:75 K-6 校验落点（主钉＝内核注册校验器＝**engine == guard_entries[i].model 字符串等同＋非空＋闭集形状，禁查引擎词表合法性**；词表自洽归插件自持＝内核持词表违「内核不解释语义册内容」律 :48）。
- 架构书＝`docs/unigw-architecture.md`（blob `185b1fc354963c07d78a6a76a4a5fe18aaeaf0f1`／48 行）——§三 Q5 甲＝config 键热读缺省律；§六 票链首票＝注册地基；§七 红线＝内核永不 import 插件代码。
- 裁决链＝`.collab/decisions/DECISIONS.md`（blob `b30284a5875cb6df15d57194ea6b82c496d7e6c3`／388 行）——DEC-HOST-20261213-CONTRACT-FINAL（施工放行笔＋「剩余未定项」白纸：注册表载体形制/注册校验器规格＝本票射程）；DEC-HOST-20261213-CHECKOUT-ACK（K-6 主钉＋禁词表消费笔）。
- 底账设计书＝`.collab/designs/TK-UNIGW-20261213-design.md`（blob `64e2068d76ce47b8413317e3c4c3dcfa346388db`／292 行）——§二 A9 装载器形状律行钉（C1 册装载器形状检查嵌装载器内＝`load_keybook` :186 直证）；§七 Q6 甲（形状律成族＝族名对称＝本票新件命名沿「形状预检＋装载＋last-good」族形制）。
- 形状闸先例码面（当轮现读）＝`gateway/keyauth.py`（blob `148bc0d3…`／311 行）`load_keybook` :186-218（顶层非映射＝None 逐册 fail-closed＋脏行跳过永不 raise）；`gateway/ledger_watchdog.py`（blob `d37e1fb2…`／1024 行）`_validate_guard_item` :271-341（drop 单条永不 raise）＋`read_guard_services` :344-373（config 键热读先例）；`gateway/paths.py`（blob `b5047fc3…`／114 行）`load_config` :57。
- 样例面＝`config.json.example`（blob `db4359f45cad83de69a0d21a4c3c122fb0a1dae4`／85 行）——当轮现读现无插件注册键＝本票 S-2 补键位。
- 仓根规范＝`docs/STRUCTURE.md`（blob `fbfeed52…`／64 行）§四 仓根白名单**十件**机检口径沿册（任务单所称「九件」与 STRUCTURE §四 现读「十件」不符＝如实沿真源十件，登记级）；`data-defs/`＝随包分发数据定义区（guard-services-note.md 先例）。

## 〇、四字段自包含

### ① 目标

一句话终态＝插件注册地基落一枚内核新件 `gateway/plugin_registry.py`（声明读取＋校验器 K-6 主钉＋形状预检＋last-good 保旧四腿）＋`config.json.example` 补注册键缺省空位＋`data-defs/` 注记一枚＋`tests/` 机检守卫一枚——**新文件＋新键＝零现网扰：`gateway/collector_proxy.py` 主链零触碰（消费腿后接另票）、A 契约面零触碰、本机 config.json 零触碰**。

### ② 规格

**写集闭集（本票唯一可写面·exact 枚举·禁通配扩面）：**

```
gateway/plugin_registry.py                ← S-1 新建：注册地基内核件
config.json.example                       ← S-2 修改：追加注册键（缺省 []＝零注册）
data-defs/backend-plugins-note.md         ← S-3 新建：条目形制注记（只指不搬）
tests/selftest_plugin_registry.py         ← S-4 新建：注册机检守卫册（selftest_*.py 族先例）
```

**S-1 注册地基内核件**（纯 stdlib＋`paths.py` 小件允许，沿 watchdog import 清单纯制 :78-87；**禁 import `collector_proxy`/`keyauth`/任何插件代码**＝§七 红线）：

1. `read_plugin_declarations(config_path)`＝config 键 `backend_plugins`（键名候裁①＝终裁甲在册）热读（mtime 守卫沿 `read_guard_services` :344-373 先例）；键缺省/缺位＝空列表＝零注册＝现势逐字节对等（Q5 甲载体律＝config 键热读，已裁沿册）。
2. `validate_plugin_declaration(decl)`＝申报最小集闭集形状校验，逐字段按契约 §一 引用制照登（不复写契约正文＝只指不搬）：顶层映射／`plugin_id` 非空字符串小写连字符形状（`^[a-z0-9][a-z0-9-]*$`＝形状非词表）／`domain` ∈ 闭集 `{llm, mmd}`（契约枚举＝形状闭集）／`engine` 非空字符串／`business_gate.route_prefixes` 非空字符串数组／`observability` 数组（元素＝section_id/source/render_hint 非空字符串＋`shape_policy_ref` 可选字符串——**render_hint 值域枚举校验归 OBS 票容器＝本票只查形状**）／`metering.row_schema_id` 非空字符串／`guard_entries` 数组（元素＝存在级形状：对象＋name/port/launch{cmd,cwd} 在场形制；**深度合法性归看护侧 `_validate_guard_item`＝两层各持不互侵**）／`env_profile_deps` 字符串数组（键名存在性归 ENVFACT 键名册在场钉）。
3. **K-6 主钉（契约 §五 :75）**＝对每条申报：`engine` 非空＋对 `guard_entries` 每一元素 `engine == entry.model` 字符串等同；guard_entries 空数组＝只查 engine 非空；异值＝该申报 drop。**禁查引擎词表合法性**——任何 `"engine in {...}"` 白名单式判定＝违例（S-4 T2 负格钉）。
4. `load_declarations()`＝形状预检＋装载＋**last-good 保旧**（F-4 族）：每轮热读，config 读失败/JSON 坏/顶层非列表＝**保留上一有效申报集＋stdout 一行归因，永不 raise 永不退出＝漂移降格不阻塞服务**；单条坏申报＝drop 单条（`_validate_guard_item` drop 制滚用）；产物＝`{plugin_id: decl}` 有效集。
5. 文件头 docstring 白纸＝本件是注册收口点＝三处一体之校验器处（契约文档＋本件＋S-4 守卫册，沿契约 §五 :74 变更纪律）；本票**零改契约文档**＝字段集不变＝三处一体自动维持。

**S-2 样例键位**＝`config.json.example` 追加顶层键 `"backend_plugins": []`（缺省空＝零注册＝零行为变）；样例申报形制**不落 example**（example 无注释位且申报含路径/前缀面＝防单机值入随包分发面），形制教学落 S-3 注记（占位形制书写沿 guard-services 样例先例）。

**S-3 注记**＝`data-defs/backend-plugins-note.md`：申报最小集＝契约 §一 只指不搬；字段增删必经票＝三处一体沿契约 §五；键名＝终裁甲 `backend_plugins`（已落定）＝注记按此键名书写；样例申报一条（全占位路径）教形制。

**S-4 机检守卫**（免真机 in-process·临时 config 夹具落系统临时目录·禁触 8080/43176/43177）：
- T1 形状正负格＝一条良申报过闸入有效集；逐字段坏形（缺 plugin_id／domain 非枚举／route_prefixes 空数组／guard_entries 元素缺 launch）＝drop 单条＋永不 raise；
- T2 **K-6 主钉格**＝engine 与 model 异值＝drop；双空＝drop；engine="totally-unknown-engine" 且 model 同值＝**过闸**（禁词表负格＝合法性不查）；
- T3 热读＋last-good＝临时 config 改申报 → 重读生效；写坏 JSON → 上一有效集保留＋归因行在场；
- T4 零越界 import 静态钉＝ast 解析 `plugin_registry.py` import 行 ⊆ stdlib ∪ {paths}，零 `collector_proxy`/`keyauth`/`ledger_watchdog`/`monitor`；
- T5 三处一体在场钉＝契约 §五「注册校验器」字样 grep≥1＋note 在场＋example 键位 `json.load` 后 `"backend_plugins" in d and d["backend_plugins"] == []`。
- 运行读数＝`python tests/selftest_plugin_registry.py` 退出 0。

**禁动面（零触碰清单·点名勿并）**：`gateway/collector_proxy.py`（消费腿后接＝另票）／`gateway/keyauth.py`·`ledger_watchdog.py`·`switch_proxy.py`·`paths.py`／`config.json`·`data/**`·`logs/**`（运行时 ignore 域）／`monitor/**`·`reporting/**`／`.collab/designs/**`·`.collab/decisions/DECISIONS.md`／`docs/**`（本票零新 docs 件零改 docs 件）／A 契约面（unified-status/v0·/ledger-metering·chat/messages·401 报文）零触碰＝回归硬钉（G4）；CHANGELOG.md／MANIFEST.md 零触（新内核件未接主链＝无功能行为变＝无 rev/bump 义务，沿 METEREXIT 随修注①版本针逻辑，如 QA 判需随记另笔呈报不扩写集）。

### ③ 验收标准（全机械可判）

- G1 `python tests/selftest_plugin_registry.py` 退出 0（T1–T5 全绿）；
- G2 `python -c "import json;d=json.load(open('config.json.example',encoding='utf-8-sig'));assert d['backend_plugins']==[]"` 退出 0；
- G3 `git diff --name-only 480a131..HEAD -- gateway/collector_proxy.py gateway/keyauth.py gateway/ledger_watchdog.py gateway/paths.py config.json monitor/ reporting/ docs/` 输出**空**；
- G4 回归沿册：`python tests/selftest_proxy.py`、`tests/selftest_gateway_status.py`、`tests/selftest_meter_exit.py`、`tests/selftest_watch_guard_contract.py` 各退出 0（A 契约面＋既有闸不回归）；
- G5 `git ls-files | grep -v / | grep -v '^config.json.example$' | sort | wc -l` ＝ **10**（仓根白名单十件不涨＝STRUCTURE §四现读口径）；
- G6 `git ls-files gateway/*.py | wc -l` ＝ ANCHOR 读数＋1；`git ls-files tests/*.py | wc -l` ＝ ANCHOR 读数＋1；`git ls-files data-defs/*.md | wc -l` ＝ ANCHOR 读数＋1；
- G7 `grep -c '词表' gateway/plugin_registry.py` ＝ 0（禁词表钉的码面直读＝校验器零词表字样；docstring 注解除外＝以 ast 判定为准：S-4 T4 同族腿扫字符串常量禁含 `basalt|strata|vllm|sglang|llamacpp|comfyui|tela` 任一＝G7 以 T4 输出替代读数）；
- G8 `python -c "import ast;t=ast.parse(open('gateway/collector_proxy.py',encoding='utf-8').read());print(sum(1 for n in ast.walk(t) if isinstance(n,(ast.Import,ast.ImportFrom))))"` 读数对 ANCHOR 面同命令读数**恒等**（主链零改直证）。

**灰度判据（票内声明字段）**＝§③ G1–G8 免真机全绿＝施工收口；本票零行为变化零换窗需求（新键缺省空＝注册面在场而空＝现势对等）；消费腿接线属后续票，接线票另立灰度判据。

**证伪条件（票级）**＝G3/G8 非空/非恒等＝越界改动＝收口门回退修票；G4 任一红＝A 契约回归＝按缺陷票回流。

### ④ 边界约束

- 票间关系＝本票＝架构书 §六 票链「注册地基」正票；OBS 票（插入段装载）以本票为前置（消费申报源）；ENVFACT/SUBLEG 与本票无前置关系；本票不预接任何消费腿＝主链接线另票。
- 投产换窗权属＝用户口令专属；本票零排换窗零运维笔（沿册）。
- 同源与引用纪律＝校验器字段闭集对契约 §一 只指不搬（单真源＝契约文档＋码面）；不消费未落盘件＝引用全部 blob 钉在册。
- 回执与 commit 纪律＝转正 commit subject 带 `[TK-UNIGW-REG-20261213-1]`＋Refs 三钉（契约 blob `878c3212…` · DECISIONS CONTRACT-FINAL 节名 · countersign 对钉行）；施工笔起笔现读 leases.jsonl 尾＋`.collab/config/seat-permissions.json` 现势为准；当轮现读＝leases 尾枚 `TK-UNIGW-WATCH-20261213-1`（2026-12-13T07:46:53Z·收口出飞态）＝无在途冲突直证。

## 五、租约＋countersign（呈报字段·不手写账本）

- 仓内腿呈报：seat=engineer；path_globs＝§②写集四枚 exact（`gateway/plugin_registry.py`／`config.json.example`／`data-defs/backend-plugins-note.md`／`tests/**`〔tests 枚沿 METEREXIT/WATCH 先例通配形制·写集效力仍以票面 exact 为准〕）；
- deny_globs＝`gateway/collector_proxy.py`·`gateway/keyauth.py`·`gateway/ledger_watchdog.py`·`gateway/switch_proxy.py`·`config.json`·`data/**`·`logs/**`·`monitor/**`·`reporting/**`·`CHANGELOG.md`·`MANIFEST.md`·`docs/**`·`.collab/designs/**`·`.collab/decisions/**`；
- countersign 呈报＝`60f48484ac73929f`（族体）／`fd133598cfcfdb5e`（含后缀照登）——本席开票笔不请租约不签注＝租约行候架构签注后由 lease-issuer.py 实例化；
- 架构席本票笔写域＝`.collab/tickets/` 票面一枚（表2-1 架构行票面文档权）＝零越界。
- claim 登记表零引用＝投递前对账槽行不适用＝如实申报（全数出处＝仓内现读行锚＋blob 钉＋链上裁定名＝无 claim 实例件被引）。

## 六、终裁在册（原候裁一枚·主理已裁·随黄线放行落笔）

1. **注册表 config 键名**＝Q5 甲已裁载体＝config 键热读缺省律（已裁勿再呈）＝**终裁＝甲**：键名＝`backend_plugins`（与契约名族 `backend-plugin/v0` 对称）；乙＝`plugin_registry`／丙＝主理另具名＝驳回登记。票内键名字面统一随甲＝现面通篇已用 `backend_plugins`＝零迁移。

**不挂候裁面（点名勿呈）**＝载体律（Q5 甲）／guard_entries 复数与 16 键闭集（契约转正面已闭）／K-6 主钉与禁词表（CHECKOUT-ACK 已消费）／drop 永不 raise 制（现制沿册）。

**随修注（QA 票前复核黄线随修·append 段·正文不回改·本注为效力载体）**

- 随修注①（G7 格拆分·原票面 :79）＝删 `grep -c '词表'` 字面命令腿＝G7 改以单一 ast 字符串常量禁含引擎词族判格（族＝`basalt|strata|vllm|sglang|llamacpp|comfyui|tela`）＝与 S-4 T4 输出读数衔接：G7 读数即 T4 禁含腿输出违规集为空。正文 :79 不回改。

（票体完）
