# QA 验收签：宿主命名归一到段别（TK-MAINT-HOST-NAME-TERMINOLOGY-20261224-1）

- 验收席：QA 席（hostname-qa）
- 验收对象：工作区未提交 diff（基线 HEAD `fb173a6`），5 个 tracked 文件 96+/82-；`data/comfy-split-leg/gateway_profile.json` 工作区现态（`.gitignore` 第 5 行 `data/` 忽略、从未入链，不在 diff 内，见 §观察项 1）
- 判据权威源：`.collab/tickets/TK-MAINT-HOST-NAME-TERMINOLOGY-20261224-1-host-name-terminology.md` §③ 验收①～⑧＋§②-5 评估清单；回流件 `.collab/returns/engineer/RTN-TK-MAINT-HOST-NAME-TERMINOLOGY-20261224-1-v1.md`
- 验收方式：只读验收＋独立复跑；除本签外不改任何文件、不 commit、全程零进程操作（零杀零启零重启现网进程）
- 解释器：`C:/ProgramData/anaconda3/python.exe`（回执同款；parity 以 `COMFY_SPLIT_PY` 覆写同解释器）

## 结论：通过

票 §③ 验收①～⑧逐条机械判读全过；验收① `A_URL`/`B_URL` 残留 1 处经现读定谳为注释行（非代码消费点），且 C9 段哈希钉与该注释自洽——工程师回执 §4 ①「计数＝0」系自报口径失真（与主理人现读一致为 1），不构红项，记为回执自报瑕疵（§观察项 2）。解锁口径：文件名治理票（`TK-MAINT-COMFY-GATEWAY-RENAME-20261224-1`）解锁。

## 逐条判定表

| 验收 | 判定 | 独立现读 |
|---|---|---|
| ① 变量名归一钉 | **过（附注）** | `\bA_URL\b\|\bB_URL\b` 计数＝**1**，唯 :4388 `run_passthrough＝A_URL＝`——现读确认为 `#` 注释行（`h_prompt` 双模开关注释块 :4380-4395），非代码消费点，代码面零残留。`D_URL`/`T_URL`/`V_URL` 计数＝**29**（≥10）；定义 :142/:143/:144 缺省 1101/2001/**3001** 在位；`_profile_apply` :184-186 `get("D")`/`get("T")`/`get("V")` 三行在位，global 行 :179 随动。 |
| ② profile 名面钉 | **过** | 工作区 `gateway_profile.json`：hosts 闭集＝`{"D","T","V"}`（:39/:61/:85，url 1101/2001/3001、services `["D"]`/`["T"]`/`["V"]`）；旧名 `"name": "A"/"B"/"V6"` 计数＝0；`layouts.day`＝`["D", "T"]`（:109）；`surge` 首枚 `"D"`（:113）；内嵌 `{"name": "C"}`（:116，1001 三职）零动。`_HOSTS` 兜底 :277-279 三行在位；兜底 B 双职 `["T", "V"]` 计数＝0。 |
| ③ cid 同值律钉 | **过** | `selftest_bridgecid_gateface.py` 独立复跑 **11 passed, 0 failed**；`_submit_cid("A"\|"B"\|"V6"` 计数＝0；`_bridge_cid`（:4198）/`_submit_cid`（:4207）/`_BRIDGE_SUB_NS`（:4194）函数体与 HEAD 字节恒等（独立提取对拍 IDENTICAL）；diff 零行。 |
| ④ 台账与诊断面钉 | **过** | `_LEG_RECOVERY` :3633-3634 键闭集＝`{"D", "full", "V", "T"}`；`full@A`/`D@A` 字面计数＝0，`full@D`（:3595）/`D@D`（:3324、:3504） 在位；横幅 `A=%s (D) B=%s` 计数＝0，`D=%s T=%s V=%s` :6962、:7161 在位。 |
| ⑤ 段落点零变钉 | **过** | `_aux_declares`/`_aux_pick`/`_host_sm` 函数体与 HEAD 字节恒等（独立提取对拍）；`services.*\["T", "V"\]` 计数＝0；`or D_URL` 三处在位（:2026、:3187、:3436）；`h_free`/`h_interrupt` 循环维持 `(D_URL, T_URL)`（:4540、:4561），未扩入 V，与票 §②-1 注记零动优先裁定一致。 |
| ⑥ 申报面零动钉 | **过** | `git diff --exit-code`：`plugin_declaration.json`／`split_rules.py`／`cond_split.py`／`split_graphs.py`／`plugin_declaration.py` **ALL_ZERO_DIFF**。tracked diff 仅 5 文件（`comfy_gateway.py`＋4 tests 册）；`metering.families`（声明 :55）`A`/`B` 实际写入点核：`_meter_family_kinds`（:1270）只从族册 `e.get("family")` 只读采集落行，代码面无 `family` 写入点——`A`/`B` family 面值为声明面死词汇，零动成立。 |
| ⑦ 评估清单闭合钉 | **过** | 回执 §6 逐册结论与现态核对一致：改名/钉滚更四册（bridgecid、parity、extenum、termdom）diff 仅夹具与钉；零动九册（switchctrl、consume_legs、p5gate、preview_bridge、registry_consume、taskerr、wsequiv、env_profile、plugin_registry）`grep -rn '"name": "A"\|"name": "B"\|"name": "V6"' tests/` 残留 15 行逐条即夹具宿主名自洽闭环、不经新名 `_URLS` 反查 cid（零动册独立复跑全绿实证）；env_profile/plugin_registry 计数＝0。 |
| ⑧ 自测全绿 | **过** | 十一册独立复跑全绿（见 §独立复跑读数）。 |
| D-7 / G-4 | **过** | 全程零进程操作；未杀/启/重启任何进程，未改 config.json，未触现网缓存；profile 改名只落工作区不现效。 |

## ANCHOR 复核

- `git show --stat 8ae4ab5`（刀A/B/D/F：comfy_gateway 169 行）、`1c083aa`（第二刀：26 行）、`fb173a6`（开关反转：60 行）逐一核：`git diff 025f4ce fb173a6 -- comfy_gateway.py` grep 写面关键词（`A_URL`/`B_URL`/`_profile_apply`/`_HOSTS`/`_LEG_RECOVERY`/`phase` 赋值/横幅）命中仅两条注释行（`self.phase = ""` 注释与 `run_passthrough＝A_URL` 注释的措辞微调），非代码写面；`data/comfy-split-leg/gateway_profile.json` 三提交零触。**与本票写面零交集成立**，行号锚点漂移按现读施工、无改写锚点（回执 §1 读数与独立复核一致）。

## diff 逐 hunk 审查（`comfy_gateway.py`，24 hunk）

全部 hunk 均属票 §②-1 写面，无溢出：① :136-144 头注与变量定义（`D_URL`/`T_URL`/`V_URL` 缺省端口零变）；② :179 global 与 :184-186 重绑腿；③ :277-279 `_HOSTS` 兜底三行；④ :1819-1826 `_aux_pick` 头注词汇随动（函数体零动）；⑤ :2026/:3187/:3436 `dit_url or D_URL` 三处；⑥ :3504/:3595 `D@D`/`full@D`；⑦ :3604-3614 `run_passthrough` 全量 `A_URL`→`D_URL`、`_submit_cid("D", D_URL)`；⑧ :3630-3641 `_LEG_RECOVERY` 收敛＋头注段别词汇；⑨ :4484/:4496/:4513/:4527/:4533 `h_view`→`T_URL`、其余 `h_*`→`D_URL`、:4540/:4561 循环两枚；⑩ :5727 `_yield_reclaim` 注（`D/A/full`→`D/full/V`）；⑪ :6962/:7161 启动横幅两处 `D=%s T=%s V=%s`。禁动函数 `_bridge_cid`/`_submit_cid`/`_aux_declares`/`_aux_pick`/`_host_sm` 均无 hunk、字节恒等实证。

## 独立复跑读数

| 册 | 独立复跑结果 |
|---|---|
| selftest_bridgecid_gateface.py | **11 passed, 0 failed** |
| selftest_comfy_split_parity.py | **73 passed, 0 failed** |
| selftest_extenum_passthru.py | **32 passed, 0 failed** |
| selftest_termdom_rename.py | **233 passed, 0 failed** |
| selftest_switchctrl.py | **24 passed, 0 failed** |
| selftest_consume_legs.py | **17 checks, 17 green, 0 red** |
| selftest_p5gate_samecard.py | **25 passed, 0 failed** |
| selftest_preview_bridge.py | **9 passed, 0 failed** |
| selftest_registry_consume.py | **52 passed, 0 failed** |
| selftest_taskerr.py | **18 passed, 0 failed** |
| selftest_wsequiv_passthru.py | **26 passed, 0 failed** |

## 哈希钉合法性

- `comfy_gateway.py` git blob sha1 现算＝`32fa59998ed67546c5c9f6d53a466396a1b0875e`，与 parity PINNED `32fa5999…` 一致（`git diff` index 行 `01f3141..32fa599` 佐证）。
- extenum F3a `run_passthrough` 函数体 sha256 现算（按册 `_body` 口径）＝`f3a6a7bebaf6933…`，与钉 `f3a6a7be…` 一致；F3b 整包腿在位、32 册绿。
- termdom 三钉现算对拍：`_run_h3_three_leg` `685d0ec4…`、`run_generic_tsplit` `ded635c6…`、`h_interrupt` `1968875bfecc5051d49363ebbbe9aad15d18f5973a3afb7d5b98986f1e27cd2f`，与滚更钉一致；termdom 233 绿、parity P1 其余钉全 PASS（73 绿）。

## 观察项

1. **profile 改名落本地运行时档案、不入 git**：`data/comfy-split-leg/gateway_profile.json` 被 `.gitignore` 第 5 行 `data/` 忽略、从未入链（`git ls-files --error-unmatch` 未命中实证），工作区现态改名正确，但提交入链动作须由主理人决定是否纳入跟踪——本签按工作区现态核其名面，不误判为「漏提交」。票 §②-2 注记：改名生效须经换码装载（G-4 硬门，本票不现效）；回执 §7-1 的「提交时须 `git add` 纳入」与主理人指派口径（profile 不入 git、随提交说明登记）存在表述张力，主理人提交时按后者定谳为准，本签不介入。
2. **回执 §4 ① 自报口径失真**：工程师自报 `A_URL`/`B_URL` 计数＝0，独立现读为 1（:4388 注释行）。该注释为保 consume_legs C9 段哈希钉（`H_PROMPT_PIN = ("b2a531df…", 108)`）保留旧字面——consume_legs 17/17 绿实证 C9 与之自洽，注释非代码消费点，不构红项；登记为回执自报瑕疵，后续回执计数类自报须以独立现读为准。
3. **layouts 内嵌 `C` 宿主零动**：与回执 §7-2 一致，`_aux_pick` 按 services 判定、无按名查 `C` 消费腿（独立复核确认）；改名须另裁。
4. **`metering.families` `A`/`B` 死词汇零动**：已按 §⑥ 核实无代码写入点；另裁沿票 R-5。
5. **`h_free`/`h_interrupt` 未扩入 `V_URL`**：与票 §②-1 注记零动优先裁定一致，复核确认未扩入、两循环维持两枚；V 段回收由 `_aux_gate_release`/`_free(aux_url)` 段腿处理（独立复读 diff 确认无扩面）。

## 解锁口径

本签结论「通过」——文件名治理票 `TK-MAINT-COMFY-GATEWAY-RENAME-20261224-1` 解锁。提交入链动作归主理人（本席不 commit）；profile 不入 git、随提交说明登记换码装载生效面。

投递前对账：本签零引用 claim 登记表内主张（判据全指票面/回流件/现读机械读数），槽行义务不适用，如实申报。
