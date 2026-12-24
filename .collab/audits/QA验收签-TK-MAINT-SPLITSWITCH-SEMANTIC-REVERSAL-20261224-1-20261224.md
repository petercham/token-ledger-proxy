# QA验收签-TK-MAINT-SPLITSWITCH-SEMANTIC-REVERSAL-20261224-1 · 工程师回流件独立验收（QA 席·沈得严·splitswitch-qa）

- 日期＝2026-12-24 · 席位＝QA（独立验收·未参与本票实现）· 载体＝租约段＋B5 · 本件居 `.collab/audits/`（本席写域）
- 验收对象＝工作区未提交 diff（8 文件，99+/58-，基线 HEAD `1c083aa`）＋回流件 `.collab/returns/engineer/RTN-TK-MAINT-SPLITSWITCH-SEMANTIC-REVERSAL-20261224-1-v1.md`（112 行，现读全文）
- 票面判据权威源＝`.collab/tickets/TK-MAINT-SPLITSWITCH-SEMANTIC-REVERSAL-20261224-1-split-switch-semantic-reversal.md` §③ 验收①～⑧＋文末补目验收钉（现读全文 147 行）
- 验收方式＝全程只读现读＋六册自测独立复跑＋内存猴补探针（零落盘）；零 commit、零杀零启零重启现网进程；除本签外零文件改动
- 解释器＝`C:/ProgramData/anaconda3/python.exe`（Python 3.11.5）；parity 以 `COMFY_SPLIT_PY` 覆写同解释器（parity 默认 cu130 路径在本席机面不作默认取证）

## 总判定

**通过·签**（附 3 项观察 O-1～O-3，不构成退回输入；验收①～⑧＋补目钉全绿）。

- 行为保全坐实：`grep -cn 'if not _split_switch_face():'`＝3、`if _split_switch_face():` 旧式计数＝0；申报 `split_switch.value`＝`true` 且 diff 恰一行；switchctrl S4b/S4d 双臂独立复跑 PASS（`value=False` classify 计数 0＋kind=`passthrough`；`value=True` classify 计数 1＋提交 200）。
- 六册独立复跑全绿：switchctrl **24/0**、parity **73/0**、bridgecid **11/0**、termdom **233/0**、registry_consume **52/0**、consume_legs **17/17**——退出码全 0，与回流件 §四自报读数逐条吻合。
- PINNED 两枚与两枚函数体哈希钉现算对拍全中；缺省真值四态未误改 `True`；`_weights_gate` 桩级探针直证（册内无此桩，见验收③）。
- 解锁口径：**术语治理票解锁**（链条序 3 验收绿；换码装载走四段部署另闸，签后由主理人验签提交入链）。

## 逐条判定表

| 判据 | 判定 | 关键读数 |
|---|---|---|
| ANCHOR 复核 | 绿 | `git show 8ae4ab5`/`1c083aa` 写面符号 grep 退出码 1 零命中；8ae4ab5 comfy_gateway 仅 `run_generic_ab`/`run_generic_tsplit`，1c083aa 仅 Job/history 门臂 |
| 验收① 行为保全钉 | 绿 | `if not` 计数 3；申报 diff 恰一行 `false→true`（:137）；S4b/S4d 双臂 PASS |
| 验收② 缺省态钉 | 绿 | switchctrl S1a/b/c PASS；缺省臂 :6517/:6548 现读 `else False` 真值零改 |
| 验收③ `_weights_gate` 旁路跟随 | 绿（探针直证） | 册内无 `_weights_gate`/`_registry_gate` 桩；内存猴补探针：False 返 None 且 registry 计数 0，True 走 registry 计数 1 |
| 验收④ 消费真值钉 | 绿 | 旧式计数 0；`git diff -U0` 逐 hunk：三消费腿仅条件行＋注释，`run_passthrough`/`run_split`/`classify` 调用结构零动 |
| 验收⑤ admin 文案对拍 | 绿 | html `split-switch = False` 计数 1、`True` 计数 0；js 新标签在位、旧标签计数 0；`warnbar.classList.toggle("show", !current)` 在位 |
| 验收⑥ 申报现值对拍 | 绿 | json diff 恰一行；`--stat` 8 文件全在票 §⑤ 写域闭集内（含 §②-5 随动许可的两册哈希钉滚值） |
| 验收⑦ 文档滚更呈报 | 绿 | 回流件 §七六条呈报清单在位；施工席 `git diff docs/` 零行 |
| 验收⑧ 自测全绿 | 绿 | 六册读数见「独立复跑读数」 |
| 补目钉（body 形制不变） | 绿 | `h_admin_switch` 函数体零动行（diff 仅注释一行）；S3b 四式错体 400 `bad_switch_body`、S3c/d/e 200 形制＋审计四键 PASS；admin.js `JSON.stringify({ value: target })` 与 `fetch("/comfy/admin/split-switch"` 在位 |
| D-7 / G-4 | 绿 | 全程零现网进程操作；未触碰 `data/`/`config.json`（`git diff` 零行） |

## 逐条明细

### ANCHOR 复核 ＝ 绿

- `git show 8ae4ab5 -- comfy_gateway.py plugin_declaration.json | grep -nE '_split_switch_face|split_switch|h_prompt|_intake_submit|_weights_gate|h_admin_switch'` → 退出码 1，零命中；hunk 仅 `run_generic_ab`（×3）、`run_generic_tsplit`（×1）；json diff 仅 `reflatent_cache`／`ditout_cache` true→false。
- `git show 1c083aa -- comfy_gateway.py | grep ...` → 退出码 1，零命中；hunk 仅 `Job.graph_frozen`、`history_entry` 读冻结字段、`_is_history_face`/`door_routing_middleware` history 臂。
- 工作区 `git status --short -- gateway tests` 仅 8 个 ` M` 文件；`docs/`、`config.json`、`plugin_declaration.py`、`split_rules.py`、`cond_split.py`、`split_graphs.py` diff 零行直证。两提交与本票写面零交集，施工前置复核成立。

### 验收① 行为保全钉 ＝ 绿

- `grep -cn 'if not _split_switch_face():' comfy_gateway.py` ＝ **3**（`_weights_gate` :714、`_intake_submit` :958、`h_prompt` :4390 施工后现行行号）；旧式 `if _split_switch_face():` 计数 **0**（退出码 1）。
- `git diff plugin_declaration.json` 恰一行：`"value": false` → `"value": true`（:137）。
- 夹具行为钉（不只数 grep）：switchctrl S4b `value=False` 触发：classify 桩计数 0、job.kind=`passthrough`、提交 200；S4d `value=True` 触发：classify 桩计数 1、提交 200、prompt_id 在位。两态臂均在册且独立复跑 PASS——`value=true` 走 classify、`value=false` 走 passthrough 且 classify 零触，翻转前 `false→classify` 与翻转后 `true→classify` 行为保全坐实。

### 验收② 缺省态钉 ＝ 绿

- switchctrl S1a（申报 `value=False` → face `False`）、S1b（节缺位 → `False`＋归因 print-once）、S1c（申报文件缺位 → `False`＋`declaration face absent`）全 PASS；S2d（非布尔 `notbool` → last-good 守卫不误翻＋`not bool` 归因）PASS。
- 缺省真值现读：`_split_switch_face` 命中臂 :6517 与末臂 :6548 均为 `else False`；diff 仅改 docstring 标签（「直投安全缺省」），真值零改——R-2（缺省误改 `True`）未发生。

### 验收③ `_weights_gate` 旁路跟随 ＝ 绿（内存猴补探针直证）

- 册内实况：`grep -n '_weights_gate|_registry_gate' tests/selftest_switchctrl.py tests/selftest_registry_consume.py` 零命中——两册无 `_weights_gate` 桩级钉（回流件观察项 4 如实登记，承继成立）。本席未以 S4 两臂行为读数冒充桩计数，而是以内存猴补独立探针直证：
  - `_registry_gate` 桩注入＋`_split_switch_face` 桩返回 `False` → `_weights_gate({}, {})` 返 **`None`**，registry 桩计数 **0**。
  - `_split_switch_face` 桩返回 `True` → `_weights_gate` 走桩返拒体，registry 桩计数 **1**。
- 探针只在进程内存内替换函数指针、退出后还原，零落盘零仓改。闸体 `_registry_gate`/`_family_book_gate` 调用行在 diff 中零动（仅条件行＋注释改）。

### 验收④ 消费真值钉 ＝ 绿

- `git diff comfy_gateway.py` 逐 hunk 核：`h_prompt`（:4382-4390）、`_intake_submit`（:958）、`_weights_gate`（:714）三处仅条件行 `if _split_switch_face():` → `if not _split_switch_face():`＋注释滚正；其余 hunk 全为 docstring/注释标签（`_family_book_gate`、`_registry_weight_face`、`_registry_gate`、`_split_switch_face`、`h_admin_switch` 旧值缺省注释、`h_admin_page` 警示标签）。`run_passthrough`／`run_split`／`split_rules.classify` 调用结构零动；`_registry_gate`/`_family_book_gate`/`_weights_extract` 函数体零动；`h_admin_switch` 函数体零动行（仅 :6606 注释一行）。

### 验收⑤ admin 文案对拍 ＝ 绿

- `admin.html`：`split-switch = False` 计数 1（警示条在位）、`split-switch = True` 计数 0；文案改「直投基线模（split-switch = False）正在生效：整图直投 D 段宿主执行…能力闸旁路＝串行基线模定位」。
- `admin.js`：`分段模（True）`／`直投基线模（False）` 在位（状态标签＋按钮＋二次确认＋回显四面）；`直通模`／`在册模` 计数 0；`warnbar.classList.toggle("show", !current)` 在位（:25）；`fetch("/comfy/admin/split-switch"`（:105）与 `JSON.stringify({ value: target })`（:108）零改在位——补目钉同时满足。

### 验收⑥ 申报现值对拍 ＝ 绿

- `git diff --stat` 8 文件：`comfy_gateway.py`、`plugin_declaration.json`、`admin/admin.html`、`admin/admin.js`、`tests/selftest_switchctrl.py`、`tests/selftest_comfy_split_parity.py`（票 §⑤ 写域闭集 6 文件）＋ `tests/selftest_consume_legs.py`、`tests/selftest_termdom_rename.py`（票 §②-5「复核引用时随动」许可面）。
- 两随动册改动确为哈希钉滚值而非逻辑改动：consume_legs 仅 `H_PROMPT_PIN` 哈希＋注释（108 行守恒）；termdom 仅 VA-1 `h_prompt` 哈希＋注释，其余三枚零动。

### PINNED 与哈希钉合法性 ＝ 绿

- parity `git_blob_sha1` 口径：`h_raw == pin or h_norm == pin`（parity 册 :739-789）。本席现算：`comfy_gateway.py` raw（CRLF 工作区）＝ `75be156a35455fe2e0808ecac4f362f0c8a5e89d` ＝ PINNED 新值；`plugin_declaration.json` raw ＝ `0aca0561bf9dc2b292d585f1acf3e5ccaa6985ad` ＝ PINNED 新值。LF 归一口径读数分别为 `01f3141e…`/`fdc591ae…`（`git hash-object` 同值）——PINNED 以 raw 口径在位，parity P1 独立复跑 17 枚全 PASS 含其余 15 枚零漂移。
- consume_legs C9（AST `get_source_segment` sha1）：现算 `b2a531dfa907902f9603cf54ac90c1ed4a4b31a3`、108 行 ＝ 钉值＋行数守恒。
- termdom VA-1 `_vq_abody` sha256：`h_prompt` 现算 `d4776da002e4b16e8e9d175d81b732683f0df0876dc89791b716a2e5c232c9f3` ＝ 钉值；其余三枚 `_registry_h_generate`（`0c3f59fe…`）、`h_interrupt`（`13768910…`）、`_deliver`（`45c9de58…`）现算与旧值逐一吻合，零动坐实。

### 验收⑦ 文档滚更呈报 ＝ 绿

- 回流件 §七呈报清单六条在位（条目 33/35、AC-7/AC-8、裁定记录 :139-140、补目写面形制与真值语义宣明）；`git diff docs/` 零行（施工席禁写面未触）。

## 独立复跑读数（解释器 `C:/ProgramData/anaconda3/python.exe` 3.11.5）

| 册 | 退出码 | 读数 |
|---|---|---|
| `tests/selftest_switchctrl.py` | 0 | 24 passed, 0 failed |
| `tests/selftest_comfy_split_parity.py`（`COMFY_SPLIT_PY` 覆写同解释器） | 0 | 73 passed, 0 failed（含 P1 17 枚 blob 钉全 PASS） |
| `tests/selftest_bridgecid_gateface.py` | 0 | 11 passed, 0 failed |
| `tests/selftest_termdom_rename.py` | 0 | 233 passed, 0 failed（含 VA-1 四枚 PASS） |
| `tests/selftest_registry_consume.py` | 0 | 52 passed, 0 failed |
| `tests/selftest_consume_legs.py` | 0 | 17 checks, 17 green, 0 red |

## 观察项

- **O-1（登记级）**：parity PINNED 以工作区 raw（CRLF）口径钉值，LF 归一口径为另一哈希（`git hash-object` 读数）；册内 `h_raw or h_norm` 双口径判定使两口径皆绿——随滚口径与既有先例一致，零风险登记。
- **O-2（登记级）**：`_weights_gate` 桩级钉未入册（switchctrl/registry_consume 均无），本票以内存探针补验；后续若加 `_weights_gate` 双态桩钉，属测试域增量，不构成本票遗留。
- **O-3（登记级）**：`_split_switch_face` 归因 print 串 `"no good face = default False"` 保持旧措辞（回流件观察项 3：S1b/S1c 归因钉以该串计数）；语义标签已在 docstring 滚正，print 串真值零动，零风险登记。

## 投递前对账

本签零引用 claim 登记表（claim-register）内主张（判据全指票面 §③＋回流件＋仓内现读现算）＝槽行义务不适用，如实申报。

## 解锁口径

**通过**——链条序 3 验收绿，术语治理票解锁；换码装载走四段部署另闸（本票只落声明不现效）；签后由主理人验签提交入链。
