# 施工票：MMD 权重族册改名 gateway_weights.yaml → mmd_weights.yaml（维护·架构变更）

状态：**draft**（开票轮＝只写票面；不动代码不动租约不动账本；租约候主理排程后经 B2 lease-issuer 实例化）

## 票头（登记区）

- 票 ID：`TK-MAINT-MMDWEIGHTS-RENAME-20261222-1`
- 票型：维护（轻量工作分支·架构变更载体）
- 起草席位／修票权席位：架构席 `mmdlayout-arch`（开票实例·零施工）
- 开端读数：ANCHOR＝`a11a89b`（起草轮实跑 `git rev-parse --short HEAD`）
- 前置票：无（独立治理票；与刀二 `TK-MAINT-MMDMODELS-CENTRAL-20261222-1` 写域零交集＝可并行无互斥；刀二迁移窗停宿主时本票若未施工完＝天然隔离）
- 候裁点：**1 枚**（C-1 env 名改否·见 §③-1＝呈裁不自拍；余零枚＝用户裁定原话已定调文件名）
- 候处置完成条件：C-1 候裁（不改＝零前置；改＝前置现网零注入实证）
- 止痛归因声明：不适用（架构治理票非缺陷兜底；命名失准系结构性命名债非临时止血）
- 回执收口并笔：回执收口并笔
- 放行登记落位：本票放行登记＝票面尾段 append＝不单落放行登记文件
- 三问可答字段（机制类·三答必填）：
  - ① 执行点问＝**git mv 原语＋字面随改**＝零新造执行点、零外部 harness、零新探测；
  - ② 状态持有问＝**零新盘上状态面**＝族册文件 git-tracked 恒等（git mv 保历史）；env 名不改则 GATEWAY_WEIGHTS 注入缝恒等＝零状态迁移＝**禁第二本账**（沿 QA-GA-1）；
  - ③ 失效归属问＝改名后缺省字面指向失准＝WEIGHTS_PATH 解析失败＝**拒准入不拒启动**（沿族册缺席律追加裁定五·fail-closed）＝本票零新失效路径（纯命名面零行为改动）。
- 三域归属：代码域（env.py/comfy_gateway.py 注释面）＋声明域（plugin_declaration.json policy_books＋族册头注）＋测试域（parity 钉滚更）；**零运行时行为新增**
- 威胁实例背书＝用户主理裁定原话（票源锚·§① 照誊）＋起草轮现读穷尽影响面六处直证（设计稿 §1.2 表）
- 产品闸状态＝用户 L2 直拍面值即产品闸在场（「gateway_weights.yaml 命名失准，应该叫 mmd_weights.yaml」）；零对外报文新增＝零对外词汇新增
- 产品符合性确认＝验收格全机械可判（grep 零命中＋parity 全绿＋git log --follow 在册）；关键例子＝见 §④
- 灰度判据＝零（纯命名改动无行为变化无开关＝沿 KEYGATE 先例「灰度判据＝零」）
- 投递前对账槽行＝本票零引用 claim 登记表内主张（主张面全指用户裁定原话＋本仓现码现读＋设计稿 §1 在册表）＝槽行义务不适用＝如实申报沿 KEYGATE/REFWIRE/REGCONSUME 先例句式

## ① 目标（需求面值全誊·用户裁定原话照誊）

**「gateway_weights.yaml 命名失准，应该叫 mmd_weights.yaml」**（2026-12-22 23:34 用户裁定·方向权威源）

1. **族册改名**＝`gateway/plugins/comfy_split/gateway_weights.yaml` → `gateway/plugins/comfy_split/mmd_weights.yaml`（git mv 形制保历史）；
2. **活引用六处随改**＝env.py 缺省字面＋comfy_gateway.py 注释两处＋plugin_declaration.json policy_books 数组元素＋parity 册钉键名＋yaml 头注自指（影响面穷尽表＝设计稿 §1.2）；
3. **热改即生效语义零变**＝os.environ.get 取档腿、os.stat guard 形制、print-once、拒热载保旧面全沿 `_tier_load` 族逐字＝**零行为改动**（纯命名面）；
4. **登记级命中零触**＝.collab/ 历史文档（DECISIONS:265 等）／archive/config-bak/ 十枚／.scratch/ 四枚临时锚件＝不改（沿 OPS-1213-DOCSRENAME 先例：改名票只动活引用不动历史文档）。

## ② 规格（声明闭集＝本票唯一可写面·写域级）

1. `gateway/plugins/comfy_split/gateway_weights.yaml`（git mv 主件）
   - **形制**＝`git mv gateway/plugins/comfy_split/gateway_weights.yaml gateway/plugins/comfy_split/mmd_weights.yaml`（保历史＝rename 记录在册）；
   - **头注自指随改**＝:1 `# gateway_weights.yaml — 权重族册…` → `# mmd_weights.yaml — 权重族册…`（**此改触文件字节**＝§③-3 哈希联动）；
   - **禁动面**：weights: 段 81 枚条目逐字零触（条目内容恒等）；其余头注（裁定链引用/条目闭集/播种源注）零触。
2. `gateway/plugins/comfy_split/env.py`（缺省字面＋注释）
   - **改** :35 缺省字面 `os.path.join(HERE, "gateway_weights.yaml")` → `os.path.join(HERE, "mmd_weights.yaml")`；
   - **改** :31-33 注释块内 `gateway/gateway_weights.yaml` 字样随改（注：:33 注释原文写 `gateway/gateway_weights.yaml` 本身已失准——实际在 plugins/comfy_split/ 下＝随刀一勘正为真实路径或沿原失准形制只改名＝**候工程师席勘细面**：建议勘正为 `gateway/plugins/comfy_split/mmd_weights.yaml`）；
   - **禁动面**：`GATEWAY_WEIGHTS` env 名恒等（C-1 不改前提）；TIERS_PATH/SAFETY_LINES_PATH/PROFILE_PATH 三枚兄弟件零触；`_tier_window_s`/`_profile_raw`/`comfy_root` 等函数体零触；import 面恒等 json/os 两枚零扩。
3. `gateway/plugins/comfy_split/comfy_gateway.py`（注释两处·禁动面零触）
   - **改** :459 注释 `Truth source = git-tracked gateway/gateway_weights.yaml` → 随改名＋路径勘正（同 env.py 注口径）；
   - **改** :664 注释「族册 gateway_weights.yaml」→「族册 mmd_weights.yaml」；
   - **禁动面**：`_WEIGHTS_CACHE`/`_WEIGHTS_REJECT_STAMP`/`_WEIGHTS_ABSENT_STAMP`/`_WEIGHTS_OBSERVE_STAMP` 四枚状态常量零触；`_weights_shape_ok` 及其后准入腿全函数体零触；h_prompt/h_admin_switch/_registry_h_generate 三 handler 零触；计量/审计行形制零改。
4. `gateway/plugins/comfy_split/plugin_declaration.json`（policy_books 数组元素）
   - **改** :114 `"policy_books": ["gateway_tiers.yaml", "gateway_weights.yaml", "gateway_safety_lines.yaml"]` → 数组第二元素 `"mmd_weights.yaml"`；
   - **禁动面**：数组余两元素（gateway_tiers.yaml/gateway_safety_lines.yaml）恒等；strategy_refs 余键（door_semantics/shape_policies）零触；DECLARATION_ATTACHMENTS 白名单零扩。
5. `tests/selftest_comfy_split_parity.py`（parity 册钉键名＋值滚更）
   - **改** :158 钉键名 `"gateway_weights.yaml"` → `"mmd_weights.yaml"`；
   - **滚更** 钉值＝git mv 后现值现算（**预期**：头注自指随改触字节＝哈希必变＝沿 KEYGATE/CONDCACHE 先例「载荷后现值现算滚更」口径；若工程师席现算与预期不符＝勘察头注改动面是否溢出 weights: 段）；
   - **禁动面**：其余 PINNED 枚零触；P0/P2/P3 其余判据零改；夹具形制零改。
6. `.gitignore`＝**零触**（本票无新增 ignore 需求；gateway/models/ 属刀二票域）。

## ③ 验收标准（机械可判）

1. **历史保真**＝`git log --follow -- gateway/plugins/comfy_split/mmd_weights.yaml` 在册（rename 记录可见）；
2. **活引用清零**＝`grep -rn "gateway_weights" gateway/ tests/` 零命中（archive/.scratch/.collab 历史文档登记级除外）；`GATEWAY_WEIGHTS` env 名命中面＝恒等（不改前提）；
3. **parity 全绿**＝`python tests/selftest_comfy_split_parity.py` 零红（钉键名＋滚更值后现跑）；
4. **热改语义零变**＝WEIGHTS_PATH 解析指向新名（env.py 直跑 print 面核）；`GATEWAY_WEIGHTS` env 覆盖语义恒等（设 env 后解析取 env 值＝沿 TIERS_PATH 先例形制）；
5. **条目恒等**＝mmd_weights.yaml weights: 段 81 枚 file 键逐字恒等（git diff 零触 weights: 段直证）；
6. **零行为改动**＝comfy_gateway.py 除注释两处外函数体哈希恒等（termdom 册随动核）；plugin_declaration.json 除 policy_books 元素外键值恒等。

## ④ 边界约束（deny_globs＋写域）

- **写域闭集**＝§② 五件（yaml/env.py/comfy_gateway.py/plugin_declaration.json/parity 册）＝**禁越界**；
- **deny_globs**：
  - `C:\Work\ComfyUI-cu130\**`（仓外件零触＝本票纯仓内改名·零 cu130 触面）；
  - `C:\Work\ComfyUI-cu121\**`（仓外零触）；
  - `C:\Work\ComfyUI-aki-v3.2\**`（仓外零触）；
  - 现网进程（1101/2001/3001 python 宿主）＝**禁杀禁启禁重启**（本票零宿主扰动＝改名属装载面件，装载窗候四段部署另票闸＝沿 CONDCACHE 先例）；
  - `archive/**`、`.scratch/**`、`.collab/decisions|audits|product|inbox|outbox/**`（历史文档与临时域零触）；
  - `gateway/plugins/comfy_split/gateway_tiers.yaml`、`gateway_safety_lines.yaml`（兄弟册零触）；
- **租约段**＝候主理排程后经 B2 lease-issuer 实例化（`architect:` 前缀签注·唯一生产权）；
- **装载面声明**＝改名件（env.py 缺省字面）属网关装载面＝**换码装载候四段部署另票闸**（沿 CONDCACHE-EMPTYTEXT 先例）＝本票施工完成≠现网生效＝生效窗候部署票。

## ⑤ 候裁点（呈裁不自拍）

| # | 候裁点 | 本席建议 | 利害 |
|---|---|---|---|
| C-1 | env 名 `GATEWAY_WEIGHTS` 改否（用户只裁文件名） | **不改（沿 GATEWAY_WEIGHTS）** | ① 改＝断现网注入缝风险（bat/服务环境若已注入则改名即断）＋三 env 前缀族（GATEWAY_TIERS/GATEWAY_SAFETY_LINES/GATEWAY_WEIGHTS）射程外溢；② 不改＝部署面约定与文件名解耦＝白纸登记「env 名沿 GATEWAY_WEIGHTS 制」；③ 若用户欲改＝前置＝工程师席现网核 bat/服务环境零 `GATEWAY_WEIGHTS` 注入实证后随本票同行（零额外开票成本）。**本票默认按不改施工**；若裁改则 §②-2 禁动面解禁 env 名＋§③-2 判据随动。 |

## ⑥ 开票依据与设计稿指针

- 设计稿＝`.collab/architect/设计-mmd权重资源布局-20261222.md` §1（刀一全设计·影响面穷尽表 §1.2／env 名裁量 §1.3／git mv 形制 §1.4／验收 §1.5）；
- 用户裁定原话照誊＝设计稿 §0；
- 影响面穷尽＝起草轮全仓 grep 现读（活引用六处全数在册·登记级命中零触清单在册）。

---

*起草席位落笔＝架构席 mmdlayout-arch·2026-12-22·零代码零文件改动零 commit（本票件为起草轮产出面之一）。*