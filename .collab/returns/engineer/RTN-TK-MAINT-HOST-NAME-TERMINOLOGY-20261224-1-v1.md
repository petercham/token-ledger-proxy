# 回流件：宿主命名归一到段别（工程师席·TK-MAINT-HOST-NAME-TERMINOLOGY-20261224-1）

- 回流类型：**完成**
- 席位：工程师席（hostname-eng）
- 票 ID：`TK-MAINT-HOST-NAME-TERMINOLOGY-20261224-1`
- ANCHOR：票面 `025f4ce`；施工时 HEAD `fb173a6`
- 提交：**未 commit**（按派单：QA 独立验收后主理人提交入链）
- 现网操作：零（未杀/启/重启任何进程，未改 config.json，未触现网缓存；profile 改名只落工作区，不现效）

## 1. ANCHOR 复核读数（施工前必做）

`git show --stat` 三提交：

- `8ae4ab5` 刀A/B/D/F：`comfy_gateway.py` 169 行变动（注入器摘除）＋`plugin_declaration.json` 4 行＋parity/termdom 滚更。
- `1c083aa` 第二刀：`comfy_gateway.py` 26 行（history 虚拟门收归＋Job 快照）＋parity/termdom。
- `fb173a6` 开关反转：`comfy_gateway.py` 60 行（`run_generic_*` 三消费腿取反＋admin 文案）＋`plugin_declaration.json` 2 行＋consume_legs/switchctrl/termdom/parity。

`git diff 025f4ce fb173a6 -- comfy_gateway.py | grep A_URL/B_URL/_profile_apply/_HOSTS/_LEG_RECOVERY/phase/横幅` 命中仅三行：`self.phase = ""` 注释、`dit_url = (lane or {}).get("url") or A_URL`（上下文行未改）、一条注释提及 `run_passthrough＝A_URL`。三提交 hunk 与本票写面（变量定义、`_profile_apply`、`_HOSTS` 兜底、`_LEG_RECOVERY`、`phase` 赋值、启动横幅、profile hosts 名面）**零交集**，`data/comfy-split-leg/gateway_profile.json` 三提交零触。行号锚点漂移：票面 :142-143 → 现读 :143-144；:177-184 → :178-185；:274-276 → :275-277；:3594 → :3502；:3685 → :3593；:3694-3704 → :3602-3612；:3723-3724 → :3631-3632；:7035 → :6960；:7234-7236 → :7159-7161。按现读施工，未改写锚点。

## 2. diff --stat（工作区）

```
 gateway/plugins/comfy_split/comfy_gateway.py | 96 ++++++++++++++--------------
 tests/selftest_bridgecid_gateface.py         | 40 ++++++------
 tests/selftest_comfy_split_parity.py         |  8 ++-
 tests/selftest_extenum_passthru.py           | 14 ++--
 tests/selftest_termdom_rename.py             | 20 +++---
 5 files changed, 96 insertions(+), 82 deletions(-)
```

另 `data/comfy-split-leg/gateway_profile.json`（hosts 名 A→D/B→T/V6→V、layouts day `["A","B"]→["D","T"]`、surge 首枚 `"A"→"D"`，C 宿主零动）已改但该文件 **git 未跟踪**（`git ls-files --error-unmatch` 未命中），故不在 diff --stat 内——主理人提交时须注意纳入跟踪（提交入链动作归主理人，本席未 commit）。其余字段字节零动（已 JSON 解析复核 hosts 闭集 `{"D","T","V"}`、day/surge 读数）。

## 3. 施工要点

- 代码面：`A_URL→D_URL`（1101）、`B_URL→T_URL`（2001）、新增 `V_URL`（3001）；`_profile_apply` global 与三重绑腿按 D/T/V；`_HOSTS` 兜底改三行（D `["D"]`、T `["T"]`、V `["V"]`）；`dit_url` 兜底 `or D_URL` 三处；`h_view→T_URL`、`h_upload/h_object_info/h_system_stats→D_URL`；`h_free/h_interrupt` 循环 `(D_URL, T_URL)`（零动优先，未扩入 V_URL）；`run_passthrough` `full@D`＋`_submit_cid("D", D_URL)`；`D@A→D@D`；`_LEG_RECOVERY` 收敛 `{"D","full","V","T"}`（头注与 2001 dual-role 注随动段别词汇）；启动横幅两处 `D=%s T=%s V=%s`；`_aux_pick` 头注 A/B 形制注随动段别词汇。
- `_bridge_cid`/`_submit_cid`/`_BRIDGE_SUB_NS` 函数体零动；`_aux_declares`/`_aux_pick`/`_host_sm` 函数体零动。
- `plugin_declaration.json`、 `split_rules.py`、`cond_split.py`、`split_graphs.py`、`plugin_declaration.py` 整文件零 diff（已 `git diff --quiet` 复核）。

## 4. 逐条验收读数（§③）

- **① 变量名归一**：`grep '\bA_URL\b\|\bB_URL\b' comfy_gateway.py` 计数＝0；`D_URL/T_URL/V_URL` 命中 30 行；`_profile_apply` `get("D")/get("T")/get("V")` 三行在位。**过**
- **② profile 名面**：`gateway_profile.json` `grep '"name": "A"|"B"|"V6"'` 计数＝0；hosts 闭集 `{"D","T","V"}`；`layouts.day＝["D","T"]`；`_HOSTS` 兜底三行 services `["D"]/["T"]/["V"]` 在位。**过**
- **③ cid 同值律**：`selftest_bridgecid_gateface.py` 11 passed/0 failed；`_submit_cid("A"|"B"|"V6"` 计数＝0；`_bridge_cid/_submit_cid` 函数体 git diff 零行。**过**
- **④ 台账与诊断面**：`_LEG_RECOVERY` 键闭集 `{"D","full","V","T"}`，`"A"/"B"` 键计数＝0；`full@A`/`D@A` 字面计数＝0；`A=%s (D) B=%s` 计数＝0，`D=%s/T=%s/V=%s` 在位。**过**
- **⑤ 段落点零变**：`_aux_declares/_aux_pick/_host_sm` 函数体 git diff 零行；`services.*\["T", "V"\]` 计数＝0；`or D_URL` 三处在位。**过**
- **⑥ 申报面零动**：`plugin_declaration.json` git diff 零行；diff --stat 仅 `comfy_gateway.py`/`tests/*`（profile 未跟踪，见 §2 注记）。**过**
- **⑦ 评估清单闭合**：见 §6 逐册登记。
- **⑧ 自测全绿**：十一册全绿（见 §5）。
- D-7/G-4：本席全程零现网操作；watchdog/端口 pid 恒等由 QA 验收当拍现读。

## 5. 验收⑧ 十一册读数（`C:/ProgramData/anaconda3/python.exe`，parity 以 `COMFY_SPLIT_PY` 覆写同解释器）

| 册 | 结果 |
|---|---|
| selftest_bridgecid_gateface.py | 11 passed, 0 failed |
| selftest_comfy_split_parity.py | 73 passed, 0 failed |
| selftest_extenum_passthru.py | 32 passed, 0 failed |
| selftest_termdom_rename.py | 233 passed, 0 failed |
| selftest_switchctrl.py | 24 passed, 0 failed |
| selftest_consume_legs.py | 17 checks, 17 green, 0 red |
| selftest_p5gate_samecard.py | 25 passed, 0 failed |
| selftest_preview_bridge.py | 9 passed, 0 failed |
| selftest_registry_consume.py | 52 passed, 0 failed |
| selftest_taskerr.py | 18 passed, 0 failed |
| selftest_wsequiv_passthru.py | 26 passed, 0 failed |

## 6. §②-5 评估清单逐册结论

- **selftest_bridgecid_gateface.py**：**改名**（必改）。夹具 hosts `A→D`/`B→T`；LANE host `A→D`；`_aux_pick` 桩 name `B→T`；G-B1 提交臂期望名 `A→D`/`B→T`、订阅腿 `("A","B")→("D","T")`、G-B3b 反查期望 `_bc("B")→_bc("T")`；头注 A/B 两行随动。跑绿。
- **selftest_comfy_split_parity.py**：**钉滚更**。PINNED `comfy_gateway.py` 旧 `75be156a35455fe2e0808ecac4f362f0c8a5e89d` → 新 `32fa59998ed67546c5c9f6d53a466396a1b0875e`（git blob sha1，LF 归一面；工作区 raw 面 `f14274863b631250d02d139062e45b67e585652e`，钉以归一面与 parity 册 `p1_blob_pins` 双面比对口径一致）。随修注已 append。
- **selftest_extenum_passthru.py**：**改名＋钉滚更**。F3a `run_passthrough` sha256 旧 `11024315e2cfb07f68704f1f2e684cdef4a1bb4572091c26d5dcc27ea4accbf7` → 新 `f3a6a7bebaf6933aad138c9ab6fccbbb0ae6bc9d838d36d0fb5cb1dd4fa85183`；`_h3_stubs` 夹具 `cg._URLS={"A":cg.A_URL}→{"D":cg.D_URL}`。跑绿。
- **selftest_termdom_rename.py**：**改名＋钉滚更**。`cg.A_URL` 桩引用改 `cg.D_URL`（:613/:615/:651，h_upload T10 夹具面）；函数体哈希钉随本票合法改码滚更：`_run_h3_three_leg` `f34ba638…→685d0ec4…`（4 处同值钉）、`run_generic_tsplit` `352f6a45…→ded635c6…`（2 处）、`h_interrupt`（VA-1）`13768910…→1968875b…`。夹具 hosts `A/B/V6`（:112-118）**零动**：夹具宿主名只供声明降格/暴露臂对拍（guard_entries `comfy-A/B/V6` 保留），不经 `_URLS` 反查提交 cid；跑绿。
- **selftest_switchctrl.py**：**零动**。夹具 hosts `A/B/V6`（:60-66）只供 profile 装载与开关面判定，不引用 `_URLS` 名查 cid；基线跑绿，改动后仍绿。
- **selftest_consume_legs.py**：**零动**（夹具无宿主名）。注意：施工中段一度误改 `h_prompt` 内一条注释（`run_passthrough＝A_URL` 行）致 C9 段哈希红；已恢复该注释（HEAD 段哈希 `b2a531df…` 与钉一致复核），C9 绿。
- **selftest_p5gate_samecard.py**：**零动**。夹具 hosts `A/B/V6`（:70-79）＋`lane_of("A")`/`name=="V6"`/`name=="B"` 下游引用系同卡门夹具自洽命名（lane 键 `A`/`A2` 与宿主名不互查）；基线与改动后均绿。
- **selftest_preview_bridge.py**：**零动**。夹具 hosts `A/B`（:68-70）只供桥订阅夹具装载，名面不经 cid 反查；两轮均绿。
- **selftest_registry_consume.py**：**零动**。夹具 hosts `A`（:47）供注册表消费夹具装载；两轮均绿。
- **selftest_taskerr.py**：**零动**。夹具 hosts `A/B`（:79-81）供任务错误夹具装载；两轮均绿。
- **selftest_wsequiv_passthru.py**：**零动**。夹具 hosts `A/B`（:84-86）供等价夹具装载；两轮均绿。
- **selftest_env_profile.py / selftest_plugin_registry.py**：**零动**。grep 无 `{"name": "A"|"B"|"V6"}` 夹具（本轮未在验收⑧十一册内，评估登记在册）。

`grep -rn '"name": "A"|"B"|"V6"' tests/` 残留逐条即上列零动册（termdom/switchctrl/p5gate/preview_bridge/registry_consume/taskerr/wsequiv_passthru），理由同上：夹具名自洽闭环、不经新名 `_URLS` 反查 cid。

## 7. 观察项 / 登记

1. **`gateway_profile.json` git 未跟踪**：工作区文件已改名，但不在 git 索引内，主理人提交入链时须 `git add` 纳入；若现网实际由 `GATEWAY_PROFILE` 环境变量指向另一路径（`.scratch/TK-OPS-*` 副本），本票零动优先、未触副本——主理人换码装载前请核对实际指向。
2. **layouts 内嵌 `{"name": "C"}`（1001 三职宿主）零动**：评估结论——`C` 非 A/B/V6 漂移面、与段别无关，改名须另裁；已 grep 核实无代码按名查 `C` 的消费腿（`_aux_pick` 按 services 判定）。
3. **`metering.row_semantics.families` `["T","D","V","A","B","full"]`**：grep 复核——`comfy_gateway.py` 内无 `family` 写入点（grep 命中均为注释/族册词汇）；`A`/`B` family 面值在代码面零写入，属声明面死词汇，**零动**、登记另裁（票 §②-4/R-5）。
4. **`h_free`/`h_interrupt` 未扩入 V_URL**：零动优先按裁定执行，未发现回收缺口（V 段由 `_aux_gate_release`/`_free(aux_url)` 段腿回收）——未停手、未扩面。
5. **`h_prompt` 注释行 `run_passthrough＝A_URL`**：为保 C9 段哈希钉，该注释保留旧字面（非变量引用）；QA 可留意该注释与新名面不一致，属钉面权衡登记。
