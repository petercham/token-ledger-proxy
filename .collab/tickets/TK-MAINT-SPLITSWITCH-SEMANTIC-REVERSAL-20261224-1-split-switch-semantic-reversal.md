# 施工票：split_switch 语义反转（维护·功能变更）

状态：**draft**（开票轮＝只写票面；不动代码不动租约不动账本；租约候主理排程后经 B2 lease-issuer 实例化）

## 票头（登记区）

- 票 ID：`TK-MAINT-SPLITSWITCH-SEMANTIC-REVERSAL-20261224-1`
- 补目登记：2026-12-24 补目（body 形制不变——见文末「补目：body 形制不变（2026-12-24）」节；四字段结构零改，仅追加补目节）
- 票型：维护·功能变更（轻量工作分支）
- 起草席位／修票权席位：架构席（链条设计实例·零施工）
- 开端读数：ANCHOR＝`025f4ce`（起草轮实跑 `git rev-parse --short HEAD`·2026-12-24）
- 前置票：`TK-MAINT-HISTORY-ORIGINAL-GRAPH-20261223-1`（第二刀，链条序 2；本票为链条序 3，解锁条件＝第二刀 QA 签）
- 候裁点：零枚（用户设计语义已定：`false = 不分段跑串行基线（整图直投 D 段宿主）、true = 按分段调度重编译成三段投送`；本票只细化落点不改方向）
- 设计件真源＝`.collab/architect/设计-三刀任务链-20261224.md` §1.3、§2.3（本票四字段与设计逐节对应：①↔§1.3、②↔§1.3 消费腿清单、③↔§四验收门、④↔§1.3 缺省态、⑤↔§六）
- 裁定来源：用户设计语义（主理人转达·不得重新征询）——`false` 不分段跑串行基线（整图直投 D 段宿主）、`true` 按分段调度重编译成三段投送；现码 `true→passthrough`／`false→classify` 与设计语义恰好相反，须反转消费真值
- 回执收口并笔：回执收口并笔
- 放行登记落位：本票放行登记＝票面尾段 append＝不单落放行登记文件
- 三问可答字段（机制类·三答必填）：
  - ① 执行点问＝**消费真值取反＋申报现值同步翻**＝`h_prompt`（:4483）／`_intake_submit`（:951）／`_weights_gate`（:708）三消费腿条件取反（`if not _split_switch_face()`）；`plugin_declaration.json` `split_switch.value` `false→true` 保在岗分段行为；零新机制零新开关；
  - ② 状态持有问＝**零新盘上状态面**＝申报面一枚布尔值翻转；缺省态由 `False`（直通模须显式开启）改为 `False`（直投安全缺省）——缺省真值不变、语义标签翻转（缺省 `False` 现为直投基线）；`_split_switch_face` 装载腿（mtime 守卫缓存）零动；
  - ③ 失效归属问＝失效方向为「申报现值未同步翻时的在岗行为翻转」（`value` 仍 `false` 而消费腿已取反＝分段停摆、整图直投）——须以「申报现值翻转与消费腿取反同提交」机械闭合（验收①行为保全钉）；非「误杀正常请求」——kind 判定与闸派发结构零变、仅真值标签翻转。
- 三域归属：插件代码域（`gateway/plugins/comfy_split/comfy_gateway.py`＋`admin/`）＋申报域（`plugin_declaration.json`）＋测试域（`tests/` 册滚更）；零契约域零宿主域；`docs/` 为产品席随动面（架构席禁写，见 §②-4）
- 威胁实例背书＝用户语义裁定实证：现码注释 :4477-4480 白纸写 `True＝直通模` 与用户设计语义 `true=分段调度` 相反——开关现值与语义标签错位，运维按语义翻开关会反向操作（按设计开 `true` 期望分段，实际直投；按设计关 `false` 期望直投，实际分段）
- 产品闸状态＝用户 L0 直拍（开关语义反转）＝产品闸在场；零对外报文新增（kind 判定与闸派发结构零变，对外面值 `passthrough`／`split` 零变）
- 产品符合性确认＝验收格全机械可判（③ 判据皆 grep 计数＋夹具行为钉＋自测复跑）；关键例子＝见 §③ 验收①②④
- 灰度判据＝见 §④（票内声明字段·机械比对·不得现场裁量）
- 投递前对账槽行＝本票零引用 claim 登记表内主张（主张面全指设计件在册裁定＋本仓现码现读＋起草轮实跑读数）＝槽行义务不适用＝如实申报沿先例

## ① 目标（需求面值全誊·裁定在册）

用户设计语义：**`false` = 不分段跑串行基线（整图直投 D 段宿主，跳过 classify）；`true` = 按分段调度重编译成三段投送（`classify` 分段判定）**。现码语义恰好相反（`true→passthrough` 整图直投 D 段宿主、`false→classify` 分段），且现值 `false` 正在分段在岗。反转须同时完成四件事，缺一即行为翻转：

1. **消费真值取反**：`h_prompt`（:4483-4486）、`_intake_submit`（:951-954）、`_weights_gate`（:708-709）三处 `if _split_switch_face():` 改为 `if not _split_switch_face():`——`false` 时 `kind="passthrough"`（整图直投 D 段宿主 `run_passthrough`，`classify` 零触）；`true` 时 `kind=split_rules.classify(graph)` 分段判定；`_weights_gate` 在 `false`（直投基线）时全闸旁路返 `None`、`true`（分段）时走注册表闸（册外 `not_in_registry` 具名拒）；
2. **申报现值同步翻**：`plugin_declaration.json` 136-138 行 `split_switch.value` 由 `false` 改 `true`——与消费腿取反同提交，保在岗分段行为逐字节恒等（翻转前 `false→classify`，翻转后 `true→classify`，kind 判定结果恒等）；
3. **缺省态改 False（直投安全缺省）**：`_split_switch_face` 的「无 good face」缺省真值维持 `False`（:6623 `return good if good is not None else False`、:6592 缓存命中缺省臂），但语义标签由「直通模须显式开启」改为「直投安全缺省（缺省不分段、整图直投 D 段宿主）」——缺省真值不变、标签翻转；`h_admin_switch` 的 `old_v` 缺省 `False`（:6683）同理只改注释；
4. **文案滚更**：`h_prompt` 注释 :4477-4480（`True＝直通模`／`False＝在册模` 白纸）、`_weights_gate` 注释 :699-704（直通模/在册模标签）、`_split_switch_face` 注释 :6579-6581、admin `admin.html` 警示条（:60-62）与 `admin.js` 状态标签/二次确认文案（:22-25、:96-98）全部改写为新语义（`true＝分段模`、`false＝直投（串行基线）模`；警示条触发条件由 `current` 改 `!current`——警示的是直投态）；`docs/product-requirements.md` 条目 33/35、AC-7/AC-8、裁定记录 :139-140 为产品席随动面（见 §②-4）。

### 缺口盘点（设计在册·本票修哪条）

| # | 缺口 | 本票处置 |
|---|---|---|
| G-1 | `h_prompt` 消费真值与用户语义相反（:4483） | **本票主修面**＝条件取反＋注释改写 |
| G-2 | `_intake_submit` 消费真值与用户语义相反（:951） | **本票主修面**＝条件取反 |
| G-3 | `_weights_gate` 旁路真值与 passthrough 形态脱钩（:708，旁路须随 `false` 直投态走） | **本票主修面**＝条件取反（`if not _split_switch_face(): return None`），闸体零动 |
| G-4 | 申报现值 `false` 与反转后消费腿错位（翻转后 `false→passthrough`） | **本票主修面**＝`value` 同提交翻 `true` 保在岗分段行为 |
| G-5 | 缺省态语义标签「直通模须显式开启」与新语义不符（:6580） | **本票主修面**＝缺省真值维持 `False`、标签改「直投安全缺省」 |
| G-6 | admin 文案与注释白纸（`True＝直通模`） | **本票随动面**＝`admin.html`／`admin.js`／三处函数注释改写 |
| G-7 | `docs/product-requirements.md` 双模语义段（条目 33/35、AC-7/AC-8、:139-140） | **票外面随动**＝产品席执行（架构席禁写 `docs/`），本票 §②-4 列滚更条目、验收以呈报在位为判据 |
| G-8 | `plugin_declaration.py` 形状闸（:413-423） | **零触**＝形状闸只判节在场应对象／`value` 应布尔，与真值语义无关 |

## ② 规格（声明闭集＝本票唯一可写面·写域级）

### ②-1 `gateway/plugins/comfy_split/comfy_gateway.py`（消费真值取反主面）

- `h_prompt`（:4483-4486）：`if _split_switch_face():` → `if not _split_switch_face():`；注释 :4475-4482 整段改写为新语义（`False＝直投基线模＝跳过三段拆分判定（classify 零触＝编排判定腿零触），kind 面值＝"passthrough"＝整图直投 D 段现腿（run_passthrough＝主生产段宿主）；True＝分段模＝现行分段链路逐字零动`）；注释中「在册模」词汇改「分段模」、「直通模」改「直投（串行基线）模」。
- `_intake_submit`（:951-954）：`if _split_switch_face():` → `if not _split_switch_face():`；函数头注释 :936「双模开关消费腿」语义随动改写（如有真值标签）。
- `_weights_gate`（:695-712）：`if _split_switch_face():`（:708）→ `if not _split_switch_face():`；注释 :696-707 改写（`· 直投基线模（split_switch=False）＝全闸旁路返 None`；`· 分段模（True）＝能力准入闸源归一＝判定读注册表`）；闸体 `_registry_gate`／`_family_book_gate(observe=True)` 调用零动。
- `_split_switch_face`（:6575-6623）：缺省臂真值零动（:6592、:6623 维持 `False`）；注释 :6579-6581 改写：缺省 `False` 标签由「直通模须显式开启＝呈拍五裁」改为「直投安全缺省（缺省不分段、整图直投 D 段宿主；分段须显式开启）」；降格归因 print 文案（:6615-6618 `"no good face = default False"`）保持真值、语义标签随动（「default False（直投基线）」）。
- `h_admin_switch`（:6643-6701）：写面逻辑零动；`old_v` 缺省 `False`（:6683）真值零动，注释「呈拍五裁 False 白纸」改写为「缺省态面值（直投安全缺省 False＝非猜值）」；回包 `{ok, value, effective_by_s: 5}` 形制零动。
- **禁动面（本文件内）**：`_split_switch_face` 装载腿（mtime 守卫缓存、last-good 保旧、归因 print-once）函数体零动（仅注释）；`run_passthrough`／`run_split`／`classify` 调用结构零动；`_registry_gate`／`_family_book_gate`／`_weights_extract` 闸体零动；`h_admin_page` BOOT 注入（:6723）零动；`_admin_audit_row` 零动。

### ②-2 `gateway/plugins/comfy_split/plugin_declaration.json`（申报现值翻转）

- `split_switch.value`（:137）`false→true`——**与 §②-1 消费腿取反同提交**；`cap`／其余申报节（`cond_cache`／`reflatent_cache`／`ditout_cache`／`samecard_gate`）字节零动。

### ②-3 `gateway/plugins/comfy_split/admin/`（文案取反）

- `admin.html`：警示条（:60-62）改写——触发态由「split-switch = True」改为「split-switch = False」；文案改「直投基线模（split-switch = False）正在生效：整图直投 D 段宿主执行，不做三段拆分编排；能力闸旁路＝串行基线模定位。关闭请回本卡操作。」；卡片副标题（:66-68）如有真值标签随动。
- `admin.js`：`render()`（:22-25）状态标签 `current ? "分段模（True）" : "直投基线模（False）"`；按钮 `current ? "切换为直投基线模" : "切换为分段模"`；警示条 `warnbar.classList.toggle("show", !current)`（:25，警示直投态）；二次确认文案（:96-98）`target` 为 `true` 时「分段模＝按分段调度重编译成三段投送。确认开启？」，`false` 时「直投基线模＝整图直投 D 段宿主、能力闸旁路（串行基线）。确认切换？」；回显消息（:121-122）标签随动。

### ②-4 `docs/product-requirements.md`（产品席随动面·架构席禁写）

- 滚更条目（产品席执行，本票不写）：条目 33（:108-110）直通模/在册模真值标签翻转（`True＝分段模`、`False＝直投基线模（缺省）`）；条目 35（:112）控制面描述如含真值标签随动；AC-7（:115）「直通模零编排」改「直投基线模零编排」；AC-8（:116）「在册模闸语义」改「分段模闸语义」；裁定记录 :139-140（「直通模安全面」「开关粒度与缺省：缺省 False（在册模）」）改写为新语义。
- 本票验收以「滚更条目已列入回执呈报清单」为判据（验收⑦），`docs/` 文件本体由产品席随动票执行——架构席施工席禁写 `docs/`（权限四行）。

### ②-5 `tests/`（钉滚更）

- `tests/selftest_switchctrl.py`：夹具 `_decl_live["split_switch"] = {"value": False}`（:77）改为 `True`（保分段在岗语义）；S1 缺省钉（:128 起）语义改写为「缺省 False＝直投基线」；S4 直通模提交面钉（:27-28）改写为「直投基线模提交面＝classify 零触＋kind passthrough」且以 `value=False` 夹具触发、S4 的「分段模」臂以 `value=True` 触发；S2 热翻钉两态标签随动；`_write_decl` 辅助函数（:108-124）零动。
- `tests/selftest_comfy_split_parity.py`：259 行钉 `split_switch` 附挂节 `{"value": false}` 改为 `{"value": true}`（旧→新对注）；412-415 行注释消费腿语义改写（直通模/在册模标签翻转）；PINNED 哈希钉随 `comfy_gateway.py` 字节变化现值现算滚更（旧→新对注，沿册形制）。
- `tests/selftest_registry_consume.py`：复核其 `_intake_submit`／`h_prompt` kind 判定相关格（:423 起 R3 族）是否以 `split_switch` 真值夹具为前提——以现读为准，引用则随动改写为新语义、零动优先（回执登记）。
- `tests/selftest_bridgecid_gateface.py`、`tests/selftest_termdom_rename.py`：`split_switch` 零引用，本票零动（施工时复核 grep）。

### ②-6 禁动面（全票）

- `gateway/plugins/comfy_split/plugin_declaration.py`（形状闸零动）、`split_rules.py`／`cond_split.py`／`split_graphs.py`（整文件零动）；`gateway/plugins/comfy_split/admin/` 之外前端文件零动；`docs/`、`config.json`、宿主 ComfyUI 实例零触。

## ③ 验收标准（全部机械可判·QA 独立跑·逐条可独立验证）

- **验收①（行为保全钉）**＝申报现值翻 `true` 后，入界族合法图提交 `kind` 判定结果与翻转前（`value=false`＋旧消费腿）逐字节恒等：夹具以 `value=true` 调 `h_prompt`／`_intake_submit`，入界图 `kind` 命中分段判定（`split_rules.classify` 被触、`kind != "passthrough"` 或 classify 判定结果）；以 `value=false` 调，`kind == "passthrough"` 且 `classify` 零触。机械判据：`grep -n 'if not _split_switch_face():' comfy_gateway.py` 计数＝3（h_prompt／_intake_submit／_weights_gate）；`plugin_declaration.json` `split_switch.value`＝`true`。
- **验收②（缺省态钉）**＝`_split_switch_face` 在节缺位／`value` 缺位／非布尔／申报文件缺位四态下均返 `False`（直投安全缺省），且归因 print-once 在位（switchctrl S1 钉滚更后全绿）；机械判据：switchctrl S1 钉独立复跑全绿。
- **验收③（`_weights_gate` 旁路跟随钉）**＝`value=false` 时 `_weights_gate` 返 `None`（全闸旁路，`_registry_gate` 零触）；`value=true` 时 `_weights_gate` 走 `_registry_gate`（册外权重具名拒 `not_in_registry`）；机械判据：夹具两态调用 `_weights_gate`，`false` 臂返 `None` 且 `_registry_gate` 桩计数＝0、`true` 臂 `_registry_gate` 桩计数＝1。
- **验收④（消费真值钉）**＝`h_prompt`（:4483）与 `_intake_submit`（:951）两处 `if not _split_switch_face():` 在位；`grep -n 'if _split_switch_face():' comfy_gateway.py` 计数＝0（旧真值消费点全灭）；`run_passthrough`／`classify` 调用结构零 diff。
- **验收⑤（admin 文案对拍钉）**＝`admin.html` 警示条触发态字面 `split-switch = False` 在位、`True` 字面计数＝0；`admin.js` 状态标签 `分段模（True）`／`直投基线模（False）` 在位、`直通模`／`在册模` 字面计数＝0；`warnbar.classList.toggle("show", !current)` 在位。
- **验收⑥（申报现值对拍钉）**＝`git diff gateway/plugins/comfy_split/plugin_declaration.json` 仅 `split_switch.value` `false→true` 一行，其余节字节零 diff；`git diff --stat` 仅 `comfy_gateway.py`／`plugin_declaration.json`／`admin/admin.html`／`admin/admin.js`／`tests/*` 五类文件。
- **验收⑦（文档滚更呈报钉）**＝回执呈报清单含 `docs/product-requirements.md` 条目 33/35、AC-7/AC-8、裁定记录 :139-140 滚更条目（产品席随动）；施工席 `git diff docs/` 零行（架构席禁写）。
- **验收⑧（自测全绿）**＝`python tests/selftest_switchctrl.py` 与 `python tests/selftest_comfy_split_parity.py` 独立复跑全绿（PINNED 钉滚值与施工后码面现值一致）；`python tests/selftest_bridgecid_gateface.py` 与 `python tests/selftest_termdom_rename.py` 独立复跑全绿（零动直证）。
- **D-7 现网零扰动（QA 验收当拍现读）**＝watchdog pid 恒等＋五业务端口 pid 恒等＋`nvidia-smi --query-compute-apps` 只 query 子命令零写参（换码装载＝四段部署另闸＝本票只落声明不现效）。
- **G-4 硬门**＝全程零真网进程操作＝零 taskkill／零杀 pid／零启现网 bat／零重启宿主。

## ④ 灰度判据（票内声明字段·机械比对·不得现场裁量）

- 灰度形式＝**同提交原子翻转**：消费腿取反与申报现值翻 `true` 同一提交落盘，换码装载后在岗分段行为零变化（验收①）。判据＝验收①②③④⑥机械读数全过。
- **回滚触发项**：验收①（行为保全）与验收③（闸旁路跟随）任一不符＝整票 `git revert` 回滚（无数据迁移、申报面一枚布尔回滚，消费腿与申报值同时回滚）。
- **热改姿势**：换码装载后运维经 `POST /comfy/admin/split-switch` 热改 `value`（≤5s 生效，写面逻辑零动）——`false` 切直投基线（能力闸旁路）、`true` 切分段（注册表闸）；审计行照旧落链。

## ⑤ 边界约束

1. **射程闭集**＝三处消费腿取反＋申报现值翻转＋缺省态标签改写＋admin 文案与注释滚更；`_split_switch_face` 装载腿（mtime 守卫、last-good、归因）函数体零动；
2. **闸体零动**：`_registry_gate`／`_family_book_gate`／`_weights_extract` 函数体零触，`_weights_gate` 只取反条件与改注释；
3. **kind 面值零变**：对外 `kind` 面值（`passthrough`／`split`）与计量行 `kind_task` 词汇零变；`run_passthrough`／`run_split`／`classify` 调用结构零动；
4. **文档随动面**：`docs/product-requirements.md` 滚更由产品席执行，本票不写 `docs/`（架构席写域禁）；
5. **写域闭集**：`gateway/plugins/comfy_split/comfy_gateway.py`、`gateway/plugins/comfy_split/plugin_declaration.json`、`gateway/plugins/comfy_split/admin/admin.html`、`gateway/plugins/comfy_split/admin/admin.js`、`tests/selftest_switchctrl.py`、`tests/selftest_comfy_split_parity.py`（`tests/selftest_registry_consume.py` 仅复核引用时随动）；写域外零文件；
6. **零现网操作**：G-4 硬门全程在岗，换码装载走四段部署另闸，本票施工不现效；
7. **前置件只读承继**：第一/二刀设计与票零改动；本票施工中现读发现行号锚点漂移须停手上报，禁自行改写锚点。

## 租约段（票内·经架构签注由 B2 lease-issuer 实例化·本 draft 未实例化）

- 票 ID：`TK-MAINT-SPLITSWITCH-SEMANTIC-REVERSAL-20261224-1`
- 路径集（glob）：`gateway/plugins/comfy_split/comfy_gateway.py`、`gateway/plugins/comfy_split/plugin_declaration.json`、`gateway/plugins/comfy_split/admin/admin.html`、`gateway/plugins/comfy_split/admin/admin.js`、`tests/selftest_switchctrl.py`、`tests/selftest_comfy_split_parity.py`
- 席位 ID：工程师席（施工）／QA 席（验收）——租约实例化时由主理人排程
- 哈希：实例化时由 lease-issuer 计算（本 draft 未实例化）

## 状态机与串行闸注

- 维护票轻量工作分支：节点 1–3 合并为轻签点（产品＋架构合签），节点 4–6 全保；串行执行纪律＝一票活跃，本票施工与验收在位期间不并行其他写票。
- 前置解锁：第二刀 `TK-MAINT-HISTORY-ORIGINAL-GRAPH-20261223-1` QA 签件在位才施工（链条序 3）。
- ANCHOR `025f4ce` 与施工时 HEAD 不一致时，工程师席须先复核 §② 行号锚点（行号以施工时现读为准，漂移即停手上报）。

## 候裁单列（零枚·呈裁不自拍）

- 无。缺省真值维持 `False`（直投安全缺省）为架构席裁定并给出理由（§②-1：缺省真值不变只翻标签，`_split_switch_face` 装载腿零动）；`_weights_gate` 旁路跟随 passthrough 形态为任务书裁定（本票执行）。

## 风险登记入票

- R-1 申报现值与消费腿取反不同提交＝在岗行为翻转（分段停摆）＝§②-1/②-2「同提交」白纸＋验收①行为保全钉机械闭合；
- R-2 缺省态标签改写误改真值＝缺省 `False` 若误改 `True`，缺节/缺文件时分段默认开启（能力闸随之开启、直投基线退场）＝验收②四态钉守卫；
- R-3 `_weights_gate` 旁路跟随误判＝`false` 时若闸未旁路，串行基线提交被注册表闸误拒（直投模应不设防）＝验收③两态桩计数钉；
- R-4 admin 文案与代码真值脱钩＝警示条触发态改错（`current` 未取反）＝验收⑤对拍钉；
- R-5 文档随动未执行＝产品书条目 33/35 仍写 `True＝直通模`，与代码新语义错位＝验收⑦呈报钉（产品席随动票跟踪）。

## 补目：body 形制不变（2026-12-24）

- 补目性质：本节为票面补目，**不改四字段结构**（①目标、②规格、③验收标准、④灰度判据、⑤边界约束零改动），只在文末追加本节并在票头登记补目日期。补目内容是对 §②-1 `h_admin_switch` 与 §②-3 admin 调用形制的白纸确认——反转只翻真值语义，不动写面形制。
- **写面形制不变**：`h_admin_switch`（`comfy_gateway.py:6643-6701`）请求体闭集仍为 `{"value": true|false}`，严格布尔判定（`not isinstance(body, dict) or set(body) != {"value"} or not isinstance(body.get("value"), bool)` → 400 具名 `bad_switch_body`，:6661-6666）；非布尔值（`"yes"`／`1`／缺键／多键）一律 400；申报文件重载→只换 `split_switch` 节→原子写（tmp＋`os.replace`）→审计行→回包 `{ok, value, effective_by_s: 5}` 形制零动。`admin.js` 调用形制零改（`fetch("/comfy/admin/split-switch", {method: "POST", body: JSON.stringify({ value: target })})`，:105-110）——本票只改 `admin.js` 的状态标签与二次确认文案（§②-3），POST 形制、二次确认弹窗、回显更新逻辑零动。
- **仅真值语义反转**：翻转后 `value: true` 的语义由「直通模」改为「分段模（按分段调度重编译成三段投送）」；`value: false` 的语义由「在册模」改为「直投基线模（不分段跑串行基线，整图直投 D 段宿主）」；缺省态 `False` 由「直通模须显式开启」改为「直投安全缺省」。写面本身不区分真值语义——`h_admin_switch` 只落布尔值，语义归消费腿（`h_prompt`／`_intake_submit`／`_weights_gate`）与申报现值。
- **文档宣明（产品席随动面·架构席禁写）**：`docs/product-requirements.md` 条目 33（:108-110）与条目 35（:112）、AC-7（:115）与 AC-8（:116）补写两件事——①包裹形制宣明：写面请求体闭集 `{"value": true|false}`（严格布尔、非布尔 400 `bad_switch_body`）与申报面 `split_switch.value` 布尔节为同一真源（`h_admin_switch` 写面与手改申报文件巡检拍恒等，AC-14）；②真值语义宣明：`true`＝分段模（按分段调度重编译成三段投送）、`false`＝串行基线模（整图直投 D 段宿主，缺省）。裁定记录 :139-140（直通模安全面／开关粒度与缺省）随动改写为新语义。本票验收以「补目条目已列入回执呈报清单」为判据（§③ 验收⑦ 承继），`docs/` 文件本体由产品席随动票执行。
- **补目验收钉（QA 增验）**：`h_admin_switch` 形制钉——夹具 POST `{"value": "yes"}`／`{"value": 1}`／`{"value": true, "extra": 1}`／缺 `value` 键均返 400 `bad_switch_body`；`{"value": true}`／`{"value": false}` 返 200 `{ok, value, effective_by_s: 5}` 且申报夹具文件落值、审计行四键 `{ts, key_fp, object, old, new}` 在位（switchctrl S3 钉滚更后全绿，形制部分零改）；`admin.js` grep `JSON.stringify({ value: target })` 在位、`fetch("/comfy/admin/split-switch"` 在位（调用形制零改直证）。
