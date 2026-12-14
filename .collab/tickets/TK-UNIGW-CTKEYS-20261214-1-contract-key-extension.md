# TK-UNIGW-CTKEYS-20261214-1 CT 契约扩键整改票（backend-plugin/v0→v1·business_gate 闭集扩 gate_target/gate_serve 两可选键）＝契约本体落字（代写通道件随票）＋S-1/S-2 接线码写面白纸（施工归工程席租约）＋G 格验收＝MMDINT 工序② CT 前置兑现

- Status: **draft**（架构席 arch-ctkeys 开票 2026-12-14·候票前复核＋主理转正）。
- 票型＝**契约整改票（CT 系）**＋随票接线码面（S-1/S-2 属本票码面·施工归工程席租约·票内白纸其写集＝沿 GUARDPRIO「契约修订＋施工票面」先例形制）。
- 起草席位／修票权席位＝architect。
- 判定件指向＝MMDINT 主票（`.collab/tickets/TK-UNIGW-MMDINT-20261214-1-mmd-kernel-integration.md` 现读 blob `531611bc`/167）§①′ 注册两模式＋看护两级契约白纸（条 4 虚拟→真实解析腿＝「本席设计字段·契约落形归 CT 票」）＋§六 候裁① 落裁登记（b1＋L2）／候裁② 落裁登记（J-gate_target＝申报扩键路线兑现）＋§②「契约整改面＝CT 系契约整改票前置·CT 落笔先于/同窗于 S-1 施工」＋DECISIONS DEC-HOST-2026-12-14-CONSUME-ADJ 节（G-C2 甲-1＝target 单源 config upstream 现势）＋DEC-DISP-2026-12-14-CTMF 节（派工＝arch-ctkeys CT 契约扩键票）＋`D-20261214-mmdint-duty-split.md` §三（内核席一票＝CT 扩键票＋S-1/S-2 接线码·写集＝contract 文档＋门腿）。
- 止痛归因声明＝**不适用**（非缺陷票＝契约整改票；现网 MMD 经 8188 独立进程服务正常＝本票收架构债＝MMDINT 主票三债之「target 单源错指」的契约面前置刀）。
- 编号自查＝**当轮现跑登记**：tickets／drafts／DECISIONS／MANIFEST＋docs 四路 grep `CTKEYS`＝零命中；`TK-UNIGW-CT`＝零命中；`git log --all --grep=CTKEYS`／`--grep=TK-UNIGW-CT`＝零命中；`gate_target`/`gate_serve` 落码面（gateway/ tests/ config.example）＝零命中（现势＝两键只在治理面文档在册）＝票号可用、无占号。
- 开端读数（起笔当轮现读·施工笔起笔另现读覆写）：
  - ANCHOR＝**`650d1dba3a0ef301c3f7c7636403d6015e3746f7`**（HEAD 现读＝CTMF 派工登记笔；主理预核值 `9519382` 已被派工笔推进＝现读更正）；
  - `docs/backend-plugin-contract.md` blob `878c321279ce1d5ce7fb4eba666006accd073c3d`／**88 行**（契约 v0 本体＝本票写权主域·落形经主理代写通道见 §②）；
  - `gateway/plugin_registry.py` `324e91c515b3ea38e4d98ddb6ced1fef245d83fd`／**212**（S-1 落点＝business_gate 形状闸现只查 route_prefixes 非空字符串数组＝两键现势**额外键容忍**（内核面非严格闭集）＝K-6 主钉载体＝三处一体校验器处）；
  - `gateway/plugin_bootstrap.py` `c6dad5dc980fe404ffa148cd27b7013f5a6bb7cd`／**209**（S-2 落点＝`_config_target_face` :119-139 target 单源自 config `upstream` 腿＋`bootstrap_gates` :176-209 逐申报灌同一 target）；
  - `tests/selftest_plugin_registry.py` `814c94a2607cfb5aea325c143fed5d25c8c85aa9`／**243**（S-4 随钉册）；`tests/selftest_consume_legs.py` `20c58c668d01b46ed32f4c9d1d968693049f8dde`／**489**（S-5 随钉册·C1-C8 在册）；
  - 禁动面：`gateway/gate_registry.py` `bdf90652`／567；`gateway/collector_proxy.py` `86995707`／2651（rev17z）；转递副本 `gateway/plugins/comfy_split/plugin_declaration.py` `9dba5a81`／434（插件席写域＝本票零写·其 :92 business_gate 两键严格闭集＝「未知键拒斥律沿册」现码在岗直证）＋`plugin_declaration.json` `aebab42d`／137（＝C2 申报件冻结枚同 blob＝候本票落形知会对位滚键＝两键滚归插件席票）；
  - 运行态面现读（`config.json` gitignore 域只读具名·零明文）：`upstream`＝`http://127.0.0.1:8787`（target 单源现值）；`backend_plugins[0]` business_gate 键集＝`{method_scope, route_prefixes}`＝**零两键承载键**（v0 形制）；`contract` 附挂节面值＝`backend-plugin/v0`；顶层 `guard_services` 现读**六枚**（llm-basalt/llm-strata/comfy-1101/comfy-2001/comfy-1001/comfy-3001）＝`gate-comfy-split` 零命中≠MMDINT 开端读数七枚面＝窗内已有一笔摘除（归位登记不属本票射程＝如实呈差候主理对表）。
- countersign 呈报值＝族体 `sha256("TK-UNIGW-CTKEYS")[:16]`＝**`1dff8d9d06e45960`**；含顺位后缀现算 `sha256("TK-UNIGW-CTKEYS-20261214-1")[:16]`＝**`9525f5319e00e238`**（两枚当轮现跑）。
- C2 到料引用＝`EXT-2026-12-14-C3PICKET-CONSOLIDATED-v1.md`（inbox 镜像）三附件以 blob 钉指认**不复写正文**：`151117ad`/106＝ONBOARD ACK／`64ee20c6`/104＝MFLAUNCH 供料／`0389674b`/72＝BODYMAP 挂起通报；申报件冻结枚 `aebab42d` 不擅改＝候 CT 知会对位滚键（C2 侧一票快刀·时序全归 C 主链＝接点白纸在册）。
- 候裁点＝三枚（起草席不自拍＝见 §六；终值＝主理裁）。
- claim 登记表零引用＝投递前对账槽行不适用＝如实申报。

## ① 目标

一句话终态＝**契约本体 v0→v1**：`business_gate` 段闭集扩两可选键 `gate_target`（插件虚拟管理口身份 URL＝记账/路由语义挂点）＋`gate_serve`（服务腿真实回环监听口 URL），落 JSON 形状闸规格（类型/缺省/未知键拒斥律沿册）＋**缺 gate_serve 回退 gate_target 直用**（现势对等律变体）＋**两键皆缺回退 config upstream**（现势逐字节对等）＋**引擎模式条目零两键合法**（llm-basalt 现形制不破）；随票白纸 S-1/S-2 接线码写面与边界约束清单（施工归工程席租约）＝两键在申报面滚更后，8080 门 target 经解析链指主仓服务腿实回环口；申报面零两键现势＝逐字节现势不变。

## ①′ 契约 v1 形状规格摘要（落字全文＝draft 件随票·见 §②）

1. **两键定义**（business_gate 段可选键）：
   - `gate_target`：可选；在场＝**非空字符串**（strip 后非空）·URL 面值带 scheme；语义＝插件**虚拟管理口身份**（插件模式＝裁三＝虚拟口无真实监听口断言）＝记账/路由语义挂点；
   - `gate_serve`：可选；在场＝**非空字符串** URL 面值；语义＝服务腿**真实回环监听口**；**伴随律＝gate_serve 在场要求 gate_target 在场**（身份锚缺位＝孤立承载键无语义＝形状违规＝drop 单条申报）；
   - 两键 URL 之外内核**零解释**：不查端口号值域、不查 host 白名单、不解析端口语义（K-6「禁查词表」同款律镜像＝内核不持端口名册）；
   - 坏形（在场但非字符串/空串/纯空白）＝注册校验器 **drop 单条申报**（K-6 主钉同面＝校验器＝唯一收口闸＝接线腿无需二次防御）。
2. **闭集未知键拒斥律（沿册滚四键）**：business_gate 段键闭集＝`{route_prefixes, method_scope, gate_target, gate_serve}`；集外键＝拒斥——沿册直证＝插件侧严格闸现码在岗（`plugin_declaration.py` :92 `set(bg) != {两键}` 整拒）＝v1 滚四键后插件侧闭集随滚＝**插件席滚键票射程**；内核侧现势对额外键容忍（现读直证）＝内核面是否同步严格化＝候裁 J-1。
3. **派生/回退律（三级链＝MMDINT §①′ 条 4 兑现）**：`gate_target` 在场→解析 `gate_serve` 面值；缺 `gate_serve`→回退 `gate_target` 面值直用（现势对等律变体）；两键俱缺→回退内核 config `upstream` 面值（`_config_target_face` 现腿零改＝现势逐字节对等）。
4. **引擎模式零两键合法**：顶层 `guard_services` 条目制（引擎模式＝llm-basalt 8787 现形制）零触碰零滚更义务；插件申报 v0 形制（business_gate 零两键）在 v1 下**继续合法**＝v1＝向后兼容超集（只增可选键·零删改）。
5. **版本面**：契约版本滚 `backend-plugin/v1`；申报附挂节 `contract` 键值内核**零消费**（现码零读＝plugin_registry 直证）＝其面值滚否归插件侧自洽（插件席票）＝本票零辖；版本号形制族 `域/vN` 沿册不破。

## ② 规格（写集闭集 exact·禁通配扩面）

**本票自写面（架构席写域）：**

```
.collab/tickets/TK-UNIGW-CTKEYS-20261214-1-contract-key-extension.md
                                ← 票面本体（起草＋修票权）
.collab/drafts/TK-UNIGW-CTKEYS-20261214-1-contract-v1-draft.md
                                ← 契约 v1 全文替代稿（落字闸文本）
```

**契约本体面（写权主域·落形通道白纸）：**

```
docs/backend-plugin-contract.md ← v0→v1 落字：§一 business_gate 段扩两可选键＋§二 接线腿语义一行＋§五 版本行滚＋§七 rev-CTKEYS 消费笔（append-only＝§六及既有历史段核读链/消费笔零回改＝Status 滚更沿册）
                                  落形＝主理「docs/转正代写」通道按 draft 稿誊入（架构席 docs 零写域＝v0 转正沿 watch-guard/v0 先例同款）＝时序硬钉＝契约落笔先于/同窗于 S-1 施工（MMDINT §② 白纸滚用）
```

**码面（属本票写面白纸·施工归工程席租约·非架构席自写）：**

```
gateway/plugin_registry.py      ← S-1 形状闸滚更＝business_gate 扩键腿（两键＝非空字符串或键缺位＝缺省律沿 REG/GATE/CONSUME 三先例）＋闭集严格度随候裁 J-1 落值＝其余闭集腿零触
gateway/plugin_bootstrap.py     ← S-2 target 派生链＝逐申报三级回退（§①′ 条 3）＝`_config_target_face` 本体零改＝只作回退源
tests/selftest_plugin_registry.py ← S-4 扩键形状格随钉（X1-X5＝§③）
tests/selftest_consume_legs.py  ← S-5 接线腿格随钉（W1-W4＝§③）
```

**写面重叠呈清（append-only 不回改 MMDINT 票）**＝MMDINT 主票 §② 主仓写面已含 S-1/S-2/S-4/S-5 四枚＝本票按派工登记（CTMF 笔）与席位分界（DUTY-SPLIT §三）承接该段＝同一写面双票在册＝租约归本票单发＝归因呈候裁 J-2。

**禁动面白纸**＝`gateway/gate_registry.py`（五段骨架 GATE 票已闭）／`gateway/collector_proxy.py`（rev17z 零触＝本票零版本针）／`gateway/hook_registry.py`／`gateway/plugins/comfy_split/**`（转递副本＝插件席写域＝申报副本两键滚＝插件席另票＝本票零写）／`config.json`*（运行态面＝gate_target/gate_serve 面值滚＝内核运行态腿＋插件申报链两半＝DUTY-SPLIT 白纸＝本票零写只白纸形制）／CHANGELOG.md／MANIFEST.md（登记归主理收口笔）／monitor/**／data/**／data-defs/**／docs/ 其余面／`.collab/decisions/**`／插件仓全仓／tests 其余各册。

**S-2 target 派生解析链规格（边界约束清单·伪码面）**：

```
对每枚有效申报（load_declarations 有效集＝校验器已收口＝两键形状合法或整条已 drop）：
  bg = decl["business_gate"]
  gt = bg.get("gate_target"); sv = bg.get("gate_serve")
  if gt 有效（非空字符串）and sv 有效:  target = sv
  elif gt 有效:                        target = gt            # 缺 serve 回退 target 直用
  else:                                target = _config_target_face()   # 两键俱缺＝现势回退
  逐字节现势钉＝现网 config 零两键 → target == upstream 面值 == http://127.0.0.1:8787（W3/G4 双钉）
```

＝内核只做「读键解键」＝解析链零端口字面零名册（G5 守卫钉）；`register_gate(pid, {target, route_prefixes})` 实体两键形制零改＝门机制族零触；fail-soft／幂等／单节拍线程三腿零改（CONSUME 形制沿册）。

## ③ 验收标准（G 系·全机械可判）

**契约形状闸正/反例格（S-4 plugreg 册加项）**：
- X1 正格＝business_gate 两键在场（合法 URL 字符串）→ 过闸；
- X2 正格＝仅 `gate_target` 在场 → 过闸（gate_serve 缺位合法）；
- X3 反格＝两臂：`gate_target`=非字符串（int/映射）／空串纯空白 → drop 单条（永不 raise）；
- X4 伴随律反格＝仅 `gate_serve` 在场（无 gate_target）→ drop 单条（§①′ 条 1 伴随律）；
- X5 对等格＝零两键 v0 形制 → 过闸（向后兼容＝现势对等）；
- X6 未知键格随候裁 J-1 落值＝甲枝：business_gate 含集外键（如 `gate_addr`）→ drop；乙枝：集外键容忍＝现势逐字节对等钉格（如实登记形制）。

**接线腿格（S-5 consume_legs 册加项）**：
- W1 正格＝两键在场→门实体 target **恰 gate_serve 面值**；
- W2 回退格＝仅 gate_target→target **恰 gate_target 面值**（缺 serve 直用）；
- W3 现势对等钉＝两键俱缺→target == config `upstream` 面值逐字节恒等（现 C1 格语义滚用＋夹具两键臂并存不红）；
- W4 校验贯穿格＝两键坏形申报→装载器 drop→接线腿零注册（K-6 同面链路＝接线腿不二次防御直证）。

**票级 G 格**：
- G1 两守卫册全绿＝`python tests/selftest_plugin_registry.py`／`selftest_consume_legs.py` exit 0（原格零红＋X/W 加项在场＝总格数具名随回执）；
- G2 git diff --name-only ANCHOR..HEAD ⊆ §② 写面 exact（契约一枚＋码面四枚＝契约稿与票面笔另核）；
- G3 禁动面 blob 恒等现跑＝gate_registry `bdf90652`／collector_proxy `86995707`／hook_registry／转递副本 plugin_declaration.py `9dba5a81`＋plugin_declaration.json `aebab42d` 零漂移（两键滚＝插件席票＝本窗零触直证）；
- G4 **现网 config 对等不破格**＝现网面（upstream=8787 单源＋business_gate 零两键）装载链现读/夹具＝门实体 target == `http://127.0.0.1:8787` 逐字节对等＋`selftest_proxy` 全册 exit 0（引擎模式 llm-basalt 现形制不破＝guard_services 面零触随 G3）；
- G5 端口字面零钉＝本票两码面 diff 新增行 grep 四位以上数字字面量**零命中**（豁免集＝空＝65535 限界值现码不在本票改动区＝若 J-1 甲枝扩 guard_entries 段外零触直证）；守卫册夹具端口走 ephemeral free_port 零写死（沿 CONSUME 先例）；
- G6 转递面/申报面零触＝`git diff` 于 `gateway/plugins/comfy_split/` 空＋config 两面 diff 空（面值滚＝插件席+主理两半窗＝不在本票验收窗）。

**灰度判据（票内声明字段）**＝本票码面**现势零行为变化**（现网申报零两键＝三级链末臂＝逐字节现势）＝**免灰度**＝载体钉＝G4 换码窗现势对等臂；config 滚两键后＝行为变（MMD 前缀 404→真通）之灰度归 MMDINT 工序③换码窗（主票已声明＝不重宣）。
**证伪条件（票级）**＝G4 红＝现势破＝回退；G3 漂移＝插件席面被误触＝回退修票；X4/W3 语义歧义＝契约文本随修票滚（append）；G2 越界＝修票。

## ④ 边界约束

1. **target 单源律升级不扩源**＝回退源仍唯一＝config `upstream`（`_config_target_face` 零改）＝两键＝申报面承载数据（C/插件侧）＝内核不新增第三 target 源；
2. **校验器唯一收口闸前置**＝两键形状合法性在 `validate_plugin_declaration` 收口（坏形整条 drop）＝接线腿（S-2）只见合法值＝禁接线腿二次防御（双闸漂移＝两真源违例）；
3. **内核零 MMD 端口名册零端口字面**＝8188 虚拟口面值只存在于 config 申报面（插件席/主理滚键窗）＝码面 G5 钉＝读键不读端口名；gate_target/gate_serve 值域语义（何口何身）归插件自持（「内核不解释语义册内容」律镜像沿册）；
4. **门机制族零变**＝gate_registry 五段骨架逐字节零触＝只滚 target 派生源＝register_gate 实体形状/数值槽/差分语义零触；
5. **缺省律三先例沿册**＝键缺位＝回退＝现势逐字节对等（REG/GATE/CONSUME 同族形制）；fail-soft 永不 raise／挂载点一问讯行零改／节拍单线程幂等零改；
6. **申报副本不滚**＝仓内转递副本两枚（`9dba5a81`/`aebab42d`）与 C2 冻结枚零擅改＝两键对位滚＝插件席票＋C2 一票快刀候知会（blob 钉 `151117ad`/`64ee20c6`/`0389674b` 三附件指认不复写正文）；
7. **零明文 key**＝本票全部工件与守卫格夹具零凭据明文（沿册）；
8. commit subject 前缀〔TK-UNIGW-CTKEYS-20261214-1〕＋禁 at＋**不 push**（主理冻结）＋Refs 三钉（MMDINT 票面 · DECISIONS DEC-DISP-2026-12-14-CTMF 节 · countersign `9525f5319e00e238`）＋施工笔另加段位标沿册。

## 五、租约＋countersign（呈报字段·候架构签注后实例化）

- seat=engineer；path_globs 呈报＝`gateway/plugin_registry.py`·`gateway/plugin_bootstrap.py`·`tests/**`（exact 语义由 G2 验收臂承束＝tests/** 通配沿全链先例形制）；
- deny_globs＝`gateway/gate_registry.py`·`gateway/collector_proxy.py`（全面）·`gateway/plugins/**`·`config.json*`·`docs/**`（契约落笔＝主理代写通道笔＝不入工程席租约）·`CHANGELOG.md`·`MANIFEST.md`·`monitor/**`·`data/**`·`data-defs/**`·`.collab/decisions/**`·插件仓全仓；
- countersign 呈报＝`1dff8d9d06e45960`（族体）／`9525f5319e00e238`（含后缀照登）；
- 架构席本票笔写域＝`.collab/tickets/` 票面一枚＋`.collab/drafts/` 契约稿一枚＝零越界（docs 面经代写通道＝v0 转正先例沿册）；
- claim 登记表零引用＝投递前对账槽行不适用＝如实申报。

## 六、候裁单列（三枚·起草席不自拍＝终值主理裁）

1. **候裁 J-1·内核侧 business_gate 未知键拒斥强度**＝甲枝＝内核校验器同步严格四键闭集（集外键 drop＝与插件侧 :92 严格闸全等＝三处一体对称；现网申报面恰两键＝现势绿不破直证）／乙枝＝内核维持对额外键容忍现势（未知键拒斥钉只居插件侧严格闸＝最小变更面）——**本席倾向甲**（闭集语义单一真源＝契约白纸闭集四处一体兑现＝G-X6 格有家可落），如实呈不擅裁；
2. **候裁 J-2·S-1/S-2 施工租约归属归一**＝本票承接 MMDINT §② 之 S-1/S-2/S-4/S-5（CTMF/DUTY-SPLIT 白纸）＝MMDINT 票面重叠段不滚（append-only）＝租约单发归本票＝请主理点名销 MMDINT 该段排程防同面双租约（OBSFIX-NEEDLE V0 闸互斥先例形制可复用）；
3. **候裁 J-3·版本针**＝本票码面现势零行为变＝rev17z 不 bump（缺省零注册态零换窗需求沿 HOOK 先例）／或归 MMDINT 换码窗 rev18a 族针随册（MMDINT 候裁④在册）＝**本席倾向不 bump**（现势对等＝可见行为零变直证 G4）。

**不挂候裁面（点名勿呈）**＝两键名与语义（MMDINT §①′ 设计字段已裁＋C2 ONBOARD ACK 钉 `151117ad` 已受＝扩两键申报面不擅改候知会滚键白纸在册）／缺 serve 回退 target＋俱缺回退 upstream 三级链（§①′ 条 3 主票白纸）／伴随律（条 1＝孤立承载键无语义＝设计面自明）／guard_entries 两级消费腿（MMDINT S-6/S-7 射程）／看护两级归位与 8188 退役（工序⑤）。

## 七、接点与知会登记

- 本票落形（转正＋契约代写落笔）＝**C2 知会触发点**＝C2 申报面（冻结枚 `aebab42d` 其仓同指纹）对位滚两键＝一票快刀＝时序全归 C 主链＝C2 零等待项（`151117ad` 接点白纸）＝知会件出件候转正笔后随窗（义务面＝CONSUME P5STROKE-ACK 同款＝开票/完工随件通知）；
- 仓内转递副本两键滚＋config 运行态滚键＝插件席票（DUTY-SPLIT §三＝两票可并行＝接口＝本票契约闭集两键形状＝内核票出形制、插件票按形制填值）；
- MMDINT 工序序对位＝本票＝工序②「契约扩键 CT 前置」点名兑现＝先于/同窗于 S-1 施工硬钉沿册。

## rev-0（开票笔·2026-12-14）

开票＝票面一枚＋契约 v1 替代稿一枚（`.collab/drafts/TK-UNIGW-CTKEYS-20261214-1-contract-v1-draft.md`）＝零施工零改码＝Status draft 候票前复核＋主理转正＝契约 docs 面落笔归转正后代写通道笔（v0 转正沿 watch-guard/v0 先例）。开端基线现跑在册＝`selftest_plugin_registry` **24 passed 0 failed exit 0**＋`selftest_consume_legs` **8 green 0 red exit 0**（3.13.14 主链解释器＝X/W 加项前置零先验红直证）。

（票体完）
