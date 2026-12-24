# 回流件：TK-MAINT-SPLITSWITCH-SEMANTIC-REVERSAL-20261224-1 split_switch 语义反转

- 回流类型：**完成**（施工落盘、未 commit，候主理人验落盘与 diff 后派 QA 独立验收）
- 施工席位：工程师席（splitswitch-eng）
- 票 ID：`TK-MAINT-SPLITSWITCH-SEMANTIC-REVERSAL-20261224-1`（链条序 3）
- 开端读数：`git rev-parse --short HEAD` = `1c083aa`（票面 ANCHOR `025f4ce` + 第一刀 `8ae4ab5` + 第二刀 `1c083aa` 入链）；施工前 `git status --porcelain -- gateway tests` 干净。
- 全程零现网操作：无杀/启/重启任何进程，无 `data/`、`config.json`、现网缓存写入。

## 一、ANCHOR 复核（施工前必做·设计 §五规程）

| 复核项 | 读数 |
|---|---|
| `git show 8ae4ab5`（第一刀）`comfy_gateway.py` hunk | 仅 `run_generic_ab`（×3）、`run_generic_tsplit`（×1）；grep 写面符号（`_split_switch_face`/`split_switch`/`h_prompt`/`_intake_submit`/`_weights_gate`/`h_admin_switch`）**零命中** |
| `git show 1c083aa`（第二刀）`comfy_gateway.py` hunk | 仅 `Job`、`history_entry`、门中间件 history 臂（`_door_path_hit`/`door_routing_middleware`）；写面符号**零命中** |
| `8ae4ab5` `plugin_declaration.json` diff | 仅 `reflatent_cache`／`ditout_cache` true→false；`split_switch` 节零触 |
| 申报现值对拍 | 施工前 `split_switch.value` = `false`（:137），与票 §②-2 前置值吻合 |
| 行号锚点 | 施工当拍现读：`_weights_gate` 条件 :714、`_intake_submit` :957、`h_prompt` :4390、`_split_switch_face` :6498、缺省臂 :6515/:6546、`h_admin_switch` :6566、旧值缺省 :6606、`h_admin_page` :6627——相对票面漂移 ≤7 行（前两刀入链所致），函数名与结构逐一现读吻合，未自行改写锚点 |

结论：两提交零触本票三消费腿条件行与申报 `split_switch` 节，复核通过。

## 二、diff --stat

```
 gateway/plugins/comfy_split/admin/admin.html       |  6 +--
 gateway/plugins/comfy_split/admin/admin.js         | 14 ++---
 gateway/plugins/comfy_split/comfy_gateway.py       | 60 +++++++++++-----------
 .../plugins/comfy_split/plugin_declaration.json    |  2 +-
 tests/selftest_comfy_split_parity.py               | 30 ++++++++---
 tests/selftest_consume_legs.py                     |  6 ++-
 tests/selftest_switchctrl.py                       | 33 +++++++++---
 tests/selftest_termdom_rename.py                   |  6 ++-
 8 files changed, 99 insertions(+), 58 deletions(-)
```

与票 §⑤ 写域闭集的出入（实证登记）：`tests/selftest_consume_legs.py` 与 `tests/selftest_termdom_rename.py` 两册各含 `h_prompt` 函数体哈希钉（C9 / VA-1），消费腿取反本身改动函数体字节，钉无法不滚——按册内既有先例（`_deliver` 9f0526e7→45c9de58）随登滚值，详见观察项②。

## 三、施工内容（逐项对票 §②）

### ②-1 `comfy_gateway.py`（三消费腿取反＋注释滚更）

- `_weights_gate`（:714）：`if _split_switch_face():` → `if not _split_switch_face():`；docstring 双模派发改「直投基线模（split_switch=False）＝全闸旁路／分段模（True）＝判定读注册表」；闸体 `_registry_gate`／`_family_book_gate(observe=True)` 零动。
- `_intake_submit`（:957）：条件取反；`h_prompt` 复用段无真值标签注释，零动。
- `h_prompt`（:4390）：条件取反；注释 :4382-4389 改「False＝直投基线模＝跳过三段拆分判定（classify 零触），kind 面值 "passthrough"＝整图直投 D 段现腿；True＝分段模＝现行分段链路逐字零动」。
- `_split_switch_face`：缺省臂真值零动（:6515 命中臂 `else False`、:6546 `else False`）；docstring 缺省标签改「直投安全缺省（缺省不分段、整图直投 D 段宿主；分段须显式开启）」；归因 print 文案 `"no good face = default False"` 保持真值零动。
- `h_admin_switch`：逻辑零动（请求体闭集、400 `bad_switch_body`、原子写、审计行、回包形制全零动）；旧值缺省注释改「直投安全缺省 False＝非猜值」。
- `h_admin_page`：BOOT 注入零动；docstring 警示条标签改「直投基线模（False）开启态页面常驻警示条」。
- 其余「直通模／在册模」注释标签（REGCONSUME 刀二头注 :688-692、族册观察臂 :621、注册面权重集 :722/:730、注册表闸 :760/:766、`_intake_submit` 尾注 :983-984）随新语义滚正，函数体零动。
- grep 验收：`if not _split_switch_face():` 计数 = 3；`if _split_switch_face():` 计数 = 0；`直通模`／`在册模` 字面计数 = 0。

### ②-2 `plugin_declaration.json`

- `split_switch.value` `false→true` 一行（:137）；`git diff` 直证其余节字节零动。

### ②-3 `admin/`

- `admin.html`：警示条触发态字面改 `split-switch = False`，文案改「直投基线模（split-switch = False）正在生效：整图直投 D 段宿主执行，不做三段拆分编排；能力闸旁路＝串行基线模定位。关闭请回本卡操作。」
- `admin.js`：状态标签 `分段模（True）`／`直投基线模（False）`；按钮 `切换为直投基线模`／`切换为分段模`；`warnbar.classList.toggle("show", !current)`；二次确认 `target=true`「分段模＝按分段调度重编译成三段投送。确认开启？」／`false`「直投基线模＝整图直投 D 段宿主、能力闸旁路（串行基线）。确认切换？」；回显标签随动；`fetch("/comfy/admin/split-switch"`＋`JSON.stringify({ value: target })` 零改。

### ②-5 `tests/`

- `selftest_switchctrl.py`：夹具 `value` `False→True` 保分段在岗（:77）；S1a 标签改「直投安全缺省」；S4 首臂改 `value=False` 触发直投（classify 零触＋kind passthrough 钉零动），新增 S4d 分段臂 `value=True` 钉（classify 计数 1＋提交 200）；S5 翻开关方向注释改 `False→True`，kind 冻结钉零动；S3 写面形制钉零动。
- `selftest_comfy_split_parity.py`：259 行附挂节注释 `{"value": false}→{"value": true}`（旧→新对注）；412-415 消费腿注释新语义；REGCONSUME 双模注释新语义；PINNED 现算滚更见 §五。
- `selftest_registry_consume.py`：复核 grep `split_switch`／`_intake_submit`／`h_prompt` 零命中，零动；自测 52/0。
- `selftest_bridgecid_gateface.py`／`selftest_termdom_rename.py`：`split_switch` 零引用；termdom VA-1 钉随 `h_prompt` 字节合法滚更见观察项②。

## 四、验收读数（①～⑧＋补目钉，施工自测口径）

自测解释器：`C:/ProgramData/anaconda3/python.exe`（parity 以 `COMFY_SPLIT_PY` 覆写同解释器）。

| 验收 | 读数 |
|---|---|
| ① 行为保全钉 | `grep 'if not _split_switch_face():'` = 3；申报 `split_switch.value` = `true`；switchctrl S4d：`value=True` 夹具提交 classify 计数 1、kind 命中分段判定、200；S4b：`value=False` classify 计数 0、kind=`passthrough`。PASS |
| ② 缺省态钉 | switchctrl S1a/b/c 全 PASS（节缺位／文件缺位／缺省 False＋归因 print-once 在位）；S2a-d 热翻往返＋last-good 守卫 PASS |
| ③ `_weights_gate` 旁路跟随 | S4a（`value=False` 直投臂提交 200＋`_weights_gate` 旁路）与 S4d（`value=True` 分段臂提交 200）PASS；`_registry_gate` 桩计数直测属 QA 验收③独立复跑，本席以提交两臂行为读数承继（夹具图无权重枚，`_registry_gate` 零枚放行臂与旁路臂均落 200，桩计数差异由 QA 钉） |
| ④ 消费真值钉 | `grep 'if _split_switch_face():'` = 0；`run_passthrough`／`classify` 调用结构零 diff（git diff 仅条件行与注释） |
| ⑤ admin 文案对拍钉 | `admin.html` `split-switch = False` 在位（1）、`split-switch = True` 计数 0；`admin.js` `分段模（True）`／`直投基线模（False）` 在位（6 处新标签）、`直通模`／`在册模` 计数 0；`warnbar.classList.toggle("show", !current)` 在位 |
| ⑥ 申报现值对拍钉 | `git diff plugin_declaration.json` 恰 `false→true` 一行；`git diff --stat` 八文件（五类＋两册函数体哈希钉随滚，见观察项②） |
| ⑦ 文档滚更呈报钉 | 本席 `git diff docs/` 零行；呈报清单见 §六 |
| ⑧ 自测全绿 | switchctrl **24 passed, 0 failed**；parity **73 passed, 0 failed**；bridgecid **11 passed, 0 failed**；termdom **233 passed, 0 failed**；附加：registry_consume **52/0**、consume_legs **17/17 green** |
| 补目验收钉（body 形制） | switchctrl S3b 四式错体 400 `bad_switch_body` PASS；S3c/d/e `{"value": true}` 200 `{ok,value,effective_by_s:5}`＋申报落值＋审计行四键 PASS；admin.js grep `JSON.stringify({ value: target })` 与 `fetch("/comfy/admin/split-switch"` 在位 |

## 五、PINNED 滚更前后值

| 钉 | 旧值 | 新值 | 现算口径 |
|---|---|---|---|
| parity `comfy_gateway.py`（:667） | `343793390364b0a37a8470038bb1e01ec6d4966f` | `75be156a35455fe2e0808ecac4f362f0c8a5e89d` | `git_blob_sha1(raw)` = `sha1("blob <len>\0"+内容)` |
| parity `plugin_declaration.json`（:364） | `c4107996d402e467c896a6cb67fdc95848f7fa85` | `0aca0561bf9dc2b292d585f1acf3e5ccaa6985ad` | 同上 |
| termdom VA-1 `h_prompt` | `4672c143df62182b4916d03dcbc54c783c95d09dce2301413595836ca9f0b098` | `d4776da002e4b16e8e9d175d81b732683f0df0876dc89791b716a2e5c232c9f3` | `_vq_abody` 选段 sha256 |
| consume_legs C9 `h_prompt` | `315d406a3de9f45bdce8ae3aa26c5d22027eeb96`（108 行） | `b2a531dfa907902f9603cf54ac90c1ed4a4b31a3`（108 行） | AST `get_source_segment` sha1 |

其余 PINNED 钉零动（parity 其余枚、VA-1 其余三枚 `_registry_h_generate`/`h_interrupt`/`_deliver` 现算与旧值逐一吻合）。

## 六、观察项

1. **派单「只滚 cg 一枚」与机械事实出入**：`plugin_declaration.json` 本身也是 parity P1 全文件 blob 钉（:364），申报翻一字节后 json 钉必然漂移——本席按机械事实同滚两枚并如实登记；QA 验收⑥以 diff 恰一行＋两枚钉现算为准。
2. **两册函数体哈希钉随滚（写域外两文件）**：`selftest_consume_legs.py` C9 与 `selftest_termdom_rename.py` VA-1 钉住 `h_prompt` 函数体哈希，票 §②-1 强制的条件取反使钉必漂——两钉均按册内先例随登滚值（旧→新对注写在钉旁），`h_prompt` 除消费腿条件行与注释外字节零动（`run_passthrough`/`classify` 调用结构、段行数 108 守恒）。
3. **缺省态语义标签与归因 print 文案**：票 §②-1 允许降格 print 语义标签随动，本席仅改 docstring 标签，print 串 `"no good face = default False"` 保持真值零动（S1b/S1c 归因钉以该串与 `split_switch section absent`/`declaration face absent` 计数判定，改串会破钉）。
4. **验收③桩计数**：本席自测以 S4 两臂行为读数（`value=False` 直投 200、`value=True` 分段 200）承继旁路跟随；`_registry_gate` 桩计数＝0/1 的直接读数由 QA 独立复跑验收③。
5. **切换后在岗行为等价**：申报现值翻 `true` 与消费腿取反同提交，`true→classify`（分段）与翻转前 `false→classify` 逐字节恒等；热改后 `false` 切直投基线、`true` 切分段，写面逻辑零动。

## 七、docs 滚更呈报清单（产品席随动面·本票未写 docs）

`docs/product-requirements.md`（本席 `git diff docs/` 零行）：

1. 条目 33（:108-110）：直通模／在册模真值标签翻转——`True＝分段模`、`False＝直投基线模（缺省）`。
2. 条目 35（:112）：控制面描述如含真值标签随动。
3. AC-7（:115）：「直通模零编排」改「直投基线模零编排」。
4. AC-8（:116）：「在册模闸语义」改「分段模闸语义」。
5. 裁定记录 :139-140：「直通模安全面」「开关粒度与缺省：缺省 False（在册模）」改写为新语义（直投安全缺省）。
6. 补目条目：写面请求体闭集 `{"value": true|false}`（严格布尔、非布尔 400 `bad_switch_body`）与申报面 `split_switch.value` 同一真源宣明；真值语义宣明 `true＝分段模（按分段调度重编译成三段投送）、false＝串行基线模（整图直投 D 段宿主，缺省）`。

呈报路径：主理人验落盘与 diff 后派产品席随动票执行；本票验收⑦以本清单在位为判据。
