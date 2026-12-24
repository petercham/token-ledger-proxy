# 施工票：宿主命名归一到段别（维护·功能变更）

状态：**draft**（开票轮＝只写票面；不动代码不动租约不动账本；租约候主理排程后经 B2 lease-issuer 实例化）

## 票头（登记区）

- 票 ID：`TK-MAINT-HOST-NAME-TERMINOLOGY-20261224-1`
- 票型：维护·功能变更（轻量工作分支）
- 起草席位／修票权席位：架构席（链条设计实例·零施工）
- 开端读数：ANCHOR＝`025f4ce`（起草轮实跑 `git rev-parse --short HEAD`·2026-12-24）
- 前置票：`TK-MAINT-SPLITSWITCH-SEMANTIC-REVERSAL-20261224-1`（开关反转，链条序 3；本票为链条序 4，解锁条件＝开关反转 QA 签）
- 候裁点：零枚（段别归一裁定已定：D（DiT/主生成段 1101）、T（TE 段 2001）、V（VAE 段 3001）；本票只细化落点不改方向）
- 设计件真源＝`.collab/architect/设计-三刀任务链-20261224.md` §1.2、§2.1-§2.3（本票四字段与设计逐节对应：①↔§1.2、②↔§1.2.1/§2.2、③↔§四验收门、④↔§2.2、⑤↔§六）
- 裁定来源：用户段别命名裁定（主理人转达·不得重新征询）——宿主命名归一到段别：D（DiT/主生成段 1101）、T（TE 段 2001）、V（VAE 段 3001）；A/B 宿主命名漂移须归一
- 回执收口并笔：回执收口并笔
- 放行登记落位：本票放行登记＝票面尾段 append＝不单落放行登记文件
- 三问可答字段（机制类·三答必填）：
  - ① 执行点问＝**单提交原子改名**＝profile hosts `name` A→D／B→T／V6→V＋代码 `A_URL`→`D_URL`／`B_URL`→`T_URL`／`V_URL` 单列＋兜底 `_HOSTS` 三行＋`_LEG_RECOVERY` 死键 `A`／`B` 退场＋`phase` 名面归一；零新机制；
  - ② 状态持有问＝**零新盘上状态面**＝profile（`data/comfy-split-leg/gateway_profile.json`）hosts 名面改写；`_URLS` 键随 profile 名面改写（`_profile_apply` 按 `h["name"]` 键建表，零代码逻辑改）；cid 命名空间 `facade-bridge-<name>` 随名面改写（提交与订阅同源构造，见 §②-3）；
  - ③ 失效归属问＝失效方向为「profile 与代码改名不同提交时的 cid 反查抛 RuntimeError（`_submit_cid` 名缺位＝缺位不猜）」——单提交原子落机械闭合；非「误杀正常请求」——段落点（`_aux_declares` 按 `services` 判定）与 URL 端口零变，改名只动身份面值。
- 三域归属：插件代码域（`gateway/plugins/comfy_split/comfy_gateway.py`）＋profile 数据面（`data/comfy-split-leg/gateway_profile.json`）＋测试域（`tests/` 册滚更）；零契约域零宿主域；`plugin_declaration.json` guard_entries 名面（`comfy-A`／`comfy-B`／`comfy-V6`）保留不改（见 §②-4）
- 威胁实例背书＝命名漂移实证：`A` 背 D 段、`B` 在 profile 背 T 段、在 `_HOSTS` 兜底背 `["T", "V"]` 双段、`V6` 背 V 段——同一宿主名在不同面背不同段，`_LEG_RECOVERY` 的 `"A"`／`"B"` 死键与 `phase` 的 `full@A`／`D@A` 诊断面值无法按段别回读，运维与 QA 无法以段别词汇对拍宿主身份
- 产品闸状态＝用户 L0 直拍（段别归一）＝产品闸在场；零对外报文新增（`client_id` 命名空间由 `facade-bridge-A` 变 `facade-bridge-D` 是内部订阅命名、非对外面值；`history_entry` 提交标签 `gateway` 零变）
- 产品符合性确认＝验收格全机械可判（③ 判据皆 grep 计数＋夹具行为钉＋自测复跑）；关键例子＝见 §③ 验收①②④
- 灰度判据＝见 §④（票内声明字段·机械比对·不得现场裁量）
- 投递前对账槽行＝本票零引用 claim 登记表内主张（主张面全指设计件在册裁定＋本仓现码现读＋起草轮实跑读数）＝槽行义务不适用＝如实申报沿先例

## ① 目标（需求面值全誊·裁定在册）

宿主命名归一到段别：**D（DiT/主生成段 1101）、T（TE 段 2001）、V（VAE 段 3001）**。现码 A/B 命名漂移须全量归一：

1. **代码变量归一**：`A_URL`（:142）→`D_URL`、`B_URL`（:143）→`T_URL`、新增 `V_URL`（3001）单列；`_profile_apply`（:177-184）重绑腿改按新名取（`_URLS.get("D")`／`_URLS.get("T")`／`_URLS.get("V")`）；全部消费点随动（`dit_url` 兜底 `or A_URL`（:2017/:3245/:3526）、`h_view`／`h_upload`／`h_object_info`／`h_system_stats`／`h_free`／`h_interrupt` 的 `A_URL`／`B_URL`（:4574/:4603/:4617/:4623/:4630/:4651）、`run_passthrough`（:3694-3704）、启动横幅（:7035、:7234-7236））；
2. **profile 名面归一**：`data/comfy-split-leg/gateway_profile.json` hosts（:39/:61/:85）`A`→`D`、`B`→`T`、`V6`→`V`；`layouts`（:108-133）名面（`["A", "B"]`、`{"name": "C", ...}`）评估后随动或登记零动（见 §②-2）；`_HOSTS` 兜底（:275-276）改三行（D＝1101 `["D"]`、T＝2001 `["T"]`、V＝3001 `["V"]`），与 profile 现势对齐（兜底原 B 双职 `["T", "V"]` 退场）；
3. **cid 命名空间过渡**：`run_passthrough` 的硬编码 `_submit_cid("A", A_URL)`（:3695）→`_submit_cid("D", D_URL)`；`_bridge_cid`／`_submit_cid` 函数体零动（命名空间 `facade-bridge-<name>` 随 profile 名面改写，提交与订阅同源构造——`facade-bridge-A`→`facade-bridge-D`、`facade-bridge-B`→`facade-bridge-T`、`facade-bridge-V6`→`facade-bridge-V`）；验收以 bridgecid 册夹具改名后同值律钉为判据；
4. **台账与诊断面归一**：`_LEG_RECOVERY`（:3723-3724）死键 `"A"`／`"B"` 退场（表键收敛为段面值闭集 `{"D", "full", "V", "T"}`）；`job.phase`（:3685 `full@A`、:3594 `D@A`）改 `full@D`／`D@D`；`job.phase = "T@" + aux name`／`"V@" + aux name`（:3532/:3638）随 aux 名面改写（零代码改动，`aux.get("name")` 读新名）；
5. **启动横幅滚更**：:7035 与 :7234-7236 横幅 `-> A=%s (D) B=%s (T,V)` 改为 `-> D=%s T=%s V=%s`（含 `V_URL`）。

### 缺口盘点（设计在册·本票修哪条）

| # | 缺口 | 本票处置 |
|---|---|---|
| G-1 | `A_URL`／`B_URL` 变量名背段别语义（:142-143） | **本票主修面**＝改 `D_URL`／`T_URL`＋`V_URL` 单列，全量消费点随动 |
| G-2 | profile hosts `name` A/B/V6（:39/:61/:85） | **本票主修面**＝改 D/T/V；`layouts` 名面评估随动 |
| G-3 | `_HOSTS` 兜底 B 双职 `["T", "V"]`（:276）与 profile 现势（B 只 `["T"]`、V6 专职 `["V"]`）冲突 | **本票主修面**＝兜底改三行对齐 profile 现势 |
| G-4 | `run_passthrough` 硬编码 `"A"`（:3695）与 `phase` `full@A`／`D@A`（:3685/:3594） | **本票主修面**＝改 `"D"`／`full@D`／`D@D` |
| G-5 | `_LEG_RECOVERY` 死键 `"A"`／`"B"`（:3723-3724，腿登记实际只写 `D`/`T`/`V`/`full`） | **本票主修面**＝死键退场，表键收敛段面值闭集 |
| G-6 | cid 命名空间 `facade-bridge-A/B/V6` 随名面改写 | **本票随动面**＝函数体零动、夹具改名、bridgecid 钉滚更 |
| G-7 | `plugin_declaration.json` guard_entries `comfy-A`／`comfy-B`／`comfy-V6`（:61/:81/:101）＋`status_exposure.expose`（:134）＋`launch_flags_mirror` 键（:160-164）＋`registry_paths.instances` 名面 | **票外面**＝保留不改名（`role` 字段已承载段别 D/T/V，guard_entries 名是看护/声明面身份，与段别词汇分层；改名波及守卫册九册以上，另立票） |
| G-8 | `h_free`／`h_interrupt` 循环 `for base in (A_URL, B_URL)`（:4630/:4651）未发 V 宿主 | **评估面**＝是否扩入 `V_URL`（既有事实漏发，零动优先、扩入须另裁登记，见 §②-1 注记） |

## ② 规格（声明闭集＝本票唯一可写面·写域级）

### ②-1 `gateway/plugins/comfy_split/comfy_gateway.py`（代码面归一主面）

- **变量定义**（:142-143）：`A_URL = _URLS.get("A", "http://127.0.0.1:1101")` → `D_URL = _URLS.get("D", "http://127.0.0.1:1101")`；`B_URL = _URLS.get("B", "http://127.0.0.1:2001")` → `T_URL = _URLS.get("T", "http://127.0.0.1:2001")`；新增 `V_URL = _URLS.get("V", "http://127.0.0.1:3001")`；头注 :135-141 的 `A_URL/B_URL` 退役注随动改写为段别名面注。
- **`_profile_apply`**（:177-184）：`global _PROF, _URLS, _HOSTS, A_URL, B_URL` → `D_URL, T_URL, V_URL`；重绑腿 `A_URL = _URLS.get("A", A_URL)`／`B_URL = _URLS.get("B", B_URL)` → `D_URL = _URLS.get("D", D_URL)`／`T_URL = _URLS.get("T", T_URL)`／`V_URL = _URLS.get("V", V_URL)`。
- **`_HOSTS` 兜底**（:274-276）：改三行——`[{"name": "D", "url": D_URL, "services": ["D"]}, {"name": "T", "url": T_URL, "services": ["T"]}, {"name": "V", "url": V_URL, "services": ["V"]}]`。
- **消费点全量随动**（现读穷举，施工席 grep `A_URL`／`B_URL` 零残留直证）：`dit_url` 兜底 `or A_URL`（:2017、:3245、:3526）→`or D_URL`；`h_view`（:4574 `B_URL + "/view?..."`）→`T_URL`；`h_upload`（:4603 `A_URL + "/upload/image"`）→`D_URL`；`h_object_info`（:4617）→`D_URL`；`h_system_stats`（:4623）→`D_URL`；`h_free`／`h_interrupt`（:4630、:4651 `for base in (A_URL, B_URL)`）→`(D_URL, T_URL)`；`run_passthrough`（:3685 `job.phase = "full@A"`→`"full@D"`；:3694-3699、:3704 `A_URL`→`D_URL`；:3695 `_submit_cid("A", A_URL)`→`_submit_cid("D", D_URL)`）；启动横幅（:7035、:7234-7236）→`D=%s (D) T=%s (T) V=%s (V)` 形制（含 `V_URL`）。
  - **注记（G-8）**：`h_free`／`h_interrupt` 循环是否扩入 `V_URL`——现码只对 A/B 两宿主发 `/free`／`/interrupt`，V 宿主（3001）漏发是既有事实（V 段由 `_aux_gate_release`／`_free(aux_url)` 段腿回收处理）。本票**零动优先**（循环维持两枚、仅改名）；若施工席现读发现 V 宿主 `/free` 漏发有回收缺口，须停手上报另裁，禁顺手扩入。
- **`_LEG_RECOVERY`**（:3723-3724）：`{"D": "free", "A": "free", "full": "free", "V": "free", "B": "free", "T": "shrink"}` → `{"D": "free", "full": "free", "V": "free", "T": "shrink"}`；头注 :3720-3722 的 `B` 行注（「2001 te-pinvalve 实体刀」）与 :3731 的 `2001 dual-role door` 注随动改写为段别词汇（T 段 2001）；:5817、:5830 处 `_LEG_RECOVERY` 消费注随动。
- **`phase` 名面**：`run_passthrough`（:3685）`full@A`→`full@D`；`_run_h3_three_leg`（:3594）`D@A`→`D@D`；`T@`／`V@`（:3532、:3638）零代码改动（`aux.get("name")` 读新名）；`_aux_pick`／`_aux_declares`（:1849-1878）按 `services` 判定零动。
- **禁动面（本文件内）**：`_bridge_cid`（:4288）／`_submit_cid`（:4297）／`_BRIDGE_SUB_NS`（:4284）函数体零动；`_bridge_supervisor`（:4412 起）订阅腿零动（`want = dict(_URLS)` 按新键自动适配）；`_aux_pick`／`_aux_declares`／`_host_sm`（:1883）零动（按 `name`／`services` 字段读，名面改写自动适配）；段腿 `run_split`／`run_generic_ab`／`run_generic_tsplit`／`_run_h3_three_leg`／`_ab_leg_b`／`run_passthrough` 其余段零动；`h_history`／`history_entry`／`Job` 零动。

### ②-2 `data/comfy-split-leg/gateway_profile.json`（profile 名面归一）

- hosts（:39、:61、:85）：`A`→`D`（1101，services `["D"]` 零动）、`B`→`T`（2001，services `["T"]` 零动）、`V6`→`V`（3001，services `["V"]` 零动）；其余字段（url／gpu_uuid／launch／watch）字节零动。
- `layouts`（:108-133）：`day`（:109-112）`["A", "B"]` → `["D", "T"]`；`surge`（:113-133）首枚 `"A"` → `"D"`；内嵌 `{"name": "C", ...}`（:116，1001 端口 D/T/V 三职宿主）——评估：`C` 是 surge 备用宿主名、非 A/B/V6 漂移面，**零动优先**（回执登记评估结论：`C` 命名与段别无关、改名须另裁）；若施工席现读发现 `layouts` 消费腿按名查宿主且 `C` 亦需归一，须停手上报。
- **注记**：`gateway_profile.json` 是运行时档案（`GATEWAY_PROFILE` 环境变量指向），本票施工席改写后须经换码装载生效（G-4 硬门：本票不现效）；`.scratch/` 下的 profile 副本（`TK-OPS-*` 夹具）零动（历史证据面）。

### ②-3 cid 命名空间过渡（函数体零动、夹具改名）

- `_bridge_cid`／`_submit_cid` 函数体零动；命名空间 `facade-bridge-<name>` 随 profile 名面改写：`facade-bridge-A`→`facade-bridge-D`、`facade-bridge-B`→`facade-bridge-T`、`facade-bridge-V6`→`facade-bridge-V`。
- **过渡策略**：单提交原子改名（profile 与代码同提交，见链条设计 §2.2）；**不设双名兼容层**（A/D 双键并存＝第二真相源）。在途任务零影响（换码装载前旧进程跑完旧码，换码后新进程读新 profile、桥任务按新名重建）。
- `tests/selftest_bridgecid_gateface.py` 夹具（:60-63）hosts `A`／`B` → `D`／`T`；G-B1 八提交点 cid 捕获钉与 G-B3 `_URLS` 反查兜底钉按新名滚更（提交 cid＝订阅 cid＝`_bridge_cid(新名)`）；`facade-bridge-` 命名空间具名定义恰一处钉（:402-404）零动。
- `tests/selftest_extenum_passthru.py` F3a `run_passthrough` 函数体 sha256 钉（:229）——`run_passthrough` 因 `A_URL`→`D_URL`／`"A"`→`"D"`／`phase` 改动必漂移，PINNED 哈希现值现算滚更（旧→新对注）；F3b 整包腿面值钉（:232）零动。

### ②-4 `plugin_declaration.json` guard_entries 名面（保留不改名）

- `guard_entries`（:61/:81/:101）`comfy-A`／`comfy-B`／`comfy-V6`、`status_exposure.expose`（:134）`["comfy-A"]`、`launch_flags_mirror`（:160-164）键、`registry_paths.instances`（:165 起）名面——**整文件零动**。理由：guard_entries 名是看护/声明面身份（`role` 字段已承载段别 D/T/V），与 profile hosts 名面分层；改名波及 `selftest_termdom_rename.py`／`selftest_consume_legs.py`／`selftest_watchdog.py`／`selftest_qryledger.py` 九册以上，另立票。`metering.row_semantics.families`（:55）`["T", "D", "V", "A", "B", "full"]` 的 `A`／`B` 是段面值词汇（计量行 family 维度），与宿主名面分立——本票零动（评估：`A`／`B` family 面值在计量行中的实际写入点须施工席 grep 复核；若计量行 `family` 实际只写 `D`/`T`/`V`/`full`，则 `A`／`B` 为死词汇，登记入回执另裁）。

### ②-5 `tests/`（钉滚更·评估清单）

- `tests/selftest_bridgecid_gateface.py`：夹具 hosts 改名（§②-3）；G-B1/G-B3 钉按新名滚更。
- `tests/selftest_comfy_split_parity.py`：PINNED 哈希钉随 `comfy_gateway.py` 字节变化现值现算滚更（旧→新对注）；头注中 `A`／`B` 宿主描述随动改写为段别。
- `tests/selftest_extenum_passthru.py`：F3a `run_passthrough` sha256 滚更（§②-3）。
- **评估清单（零动优先、引用则随动）**：`tests/selftest_termdom_rename.py`（:112 夹具 hosts `A`／`B`）、`tests/selftest_switchctrl.py`（:59-64 夹具 hosts `A`／`B`／`V6`）、`tests/selftest_consume_legs.py`、`tests/selftest_p5gate_samecard.py`（:70-77）、`tests/selftest_preview_bridge.py`（:68-72）、`tests/selftest_registry_consume.py`（:47 起）、`tests/selftest_taskerr.py`（:79 起）、`tests/selftest_wsequiv_passthru.py`（:84 起）、`tests/selftest_env_profile.py`、`tests/selftest_plugin_registry.py`——施工席 grep 夹具 `{"name": "A"`／`{"name": "B"`／`{"name": "V6"` 逐册评估：夹具名改动是否影响钉（夹具名与代码 `_URLS` 键须一致，否则 `_submit_cid` 反查抛错）；引用则随动改名、零动优先、回执逐册登记结论。

### ②-6 禁动面（全票）

- `gateway/plugins/comfy_split/plugin_declaration.json` **整文件零动**（§②-4）；`split_rules.py`／`cond_split.py`／`split_graphs.py`／`plugin_declaration.py` 整文件零动；`docs/`、`.archive/`、`audits/`、宿主 ComfyUI 实例零触；`.scratch/` 下历史 profile 副本零动。

## ③ 验收标准（全部机械可判·QA 独立跑·逐条可独立验证）

- **验收①（变量名归一钉）**＝`grep -n '\bA_URL\b\|\bB_URL\b' comfy_gateway.py` 计数＝0；`grep -n '\bD_URL\b\|\bT_URL\b\|\bV_URL\b' comfy_gateway.py` 计数≥10（定义＋消费点在位）；`_profile_apply` 重绑腿 `get("D")`／`get("T")`／`get("V")` 三行在位。
- **验收②（profile 名面钉）**＝`gateway_profile.json` hosts `name` 闭集＝`{"D", "T", "V"}`（`grep -n '"name": "A"\|"name": "B"\|"name": "V6"'` 计数＝0）；`layouts.day`＝`["D", "T"]`；`_HOSTS` 兜底三行在位（services `["D"]`／`["T"]`／`["V"]`）。
- **验收③（cid 同值律钉）**＝`python tests/selftest_bridgecid_gateface.py` 独立复跑全绿（G-B1 八提交点 cid＝`_bridge_cid(新名)`、G-B3 `_URLS` 反查兜底臂命中新名）；`grep -n '_submit_cid("A"\|_submit_cid("B"\|_submit_cid("V6"' comfy_gateway.py` 计数＝0；`_bridge_cid`／`_submit_cid` 函数体 `git diff` 零行。
- **验收④（台账与诊断面钉）**＝`_LEG_RECOVERY` 键闭集＝`{"D", "full", "V", "T"}`（`"A"`／`"B"` 键计数＝0）；`job.phase = "full@A"`／`"D@A"` 字面计数＝0；启动横幅 `A=%s (D) B=%s` 字面计数＝0、`D=%s`／`T=%s`／`V=%s` 在位。
- **验收⑤（段落点零变钉）**＝`_aux_declares`／`_aux_pick`／`_host_sm` 函数体 `git diff` 零行；`grep -n 'services.*\["T", "V"\]' comfy_gateway.py` 计数＝0（兜底 B 双职退场）；`dit_url` 兜底 `or D_URL` 三处在位。
- **验收⑥（申报面零动钉）**＝`git diff gateway/plugins/comfy_split/plugin_declaration.json` 零行；`git diff --stat` 仅 `comfy_gateway.py`／`data/comfy-split-leg/gateway_profile.json`／`tests/*` 三类文件。
- **验收⑦（评估清单闭合钉）**＝回执逐册登记 §②-5 评估清单每册结论（改名／零动＋理由）；`grep -rn '"name": "A"\|"name": "B"\|"name": "V6"' tests/` 残留须逐条说明（历史夹具/注释/零动理由）。
- **验收⑧（自测全绿）**＝`python tests/selftest_bridgecid_gateface.py`、`python tests/selftest_comfy_split_parity.py`、`python tests/selftest_extenum_passthru.py`、`python tests/selftest_termdom_rename.py`、`python tests/selftest_switchctrl.py`、`python tests/selftest_consume_legs.py`、`python tests/selftest_p5gate_samecard.py`、`python tests/selftest_preview_bridge.py`、`python tests/selftest_registry_consume.py`、`python tests/selftest_taskerr.py`、`python tests/selftest_wsequiv_passthru.py` 独立复跑全绿（PINNED 钉滚值与施工后码面现值一致）。
- **D-7 现网零扰动（QA 验收当拍现读）**＝watchdog pid 恒等＋五业务端口 pid 恒等＋`nvidia-smi --query-compute-apps` 只 query 子命令零写参（换码装载＝四段部署另闸＝本票只落声明不现效）。
- **G-4 硬门**＝全程零真网进程操作＝零 taskkill／零杀 pid／零启现网 bat／零重启宿主。

## ④ 灰度判据（票内声明字段·机械比对·不得现场裁量）

- 灰度形式＝**单提交原子改名**：profile hosts 名面与代码变量名面同提交落盘，换码装载后新进程读新 profile、桥任务按新名重建，提交与订阅 cid 同源构造（验收③）。判据＝验收①②③④⑥机械读数全过。
- **回滚触发项**：验收③（cid 同值律）与验收⑧（自测红）任一不符＝整票 `git revert` 回滚（无数据迁移、profile 与代码同时回滚）。
- **热改姿势**：本票无热改面——改名须换码装载生效（profile 热读 `_profile_refresh` 会按新名重绑 `_URLS`，但代码变量 `D_URL` 须换码后才存在；故 profile 改名与代码改名必须同提交、同一换码窗，禁分窗）。

## ⑤ 边界约束

1. **射程闭集**＝代码变量名面（`A_URL`／`B_URL`→`D_URL`／`T_URL`／`V_URL`）＋profile hosts 名面（A→D／B→T／V6→V）＋`_HOSTS` 兜底三行＋`_LEG_RECOVERY` 死键退场＋`phase` 名面＋启动横幅；段落点（`_aux_declares` 按 `services` 判定）零动；
2. **cid 函数体零动**：`_bridge_cid`／`_submit_cid`／`_BRIDGE_SUB_NS` 零 diff，命名空间随名面改写（同源构造性保持）；
3. **申报面零动**：`plugin_declaration.json` 整文件零动（guard_entries `comfy-A`／`comfy-B`／`comfy-V6` 名面保留，另立票）；
4. **不设双名兼容层**：A/D 双键并存禁止，改名单提交原子落；
5. **写域闭集**：`gateway/plugins/comfy_split/comfy_gateway.py`、`data/comfy-split-leg/gateway_profile.json`、`tests/`（评估清单内册）；写域外零文件；
6. **零现网操作**：G-4 硬门全程在岗，换码装载走四段部署另闸，本票施工不现效；
7. **前置件只读承继**：第一/二刀设计与票、开关反转票零改动；本票施工中现读发现行号锚点漂移须停手上报，禁自行改写锚点。

## 租约段（票内·经架构签注由 B2 lease-issuer 实例化·本 draft 未实例化）

- 票 ID：`TK-MAINT-HOST-NAME-TERMINOLOGY-20261224-1`
- 路径集（glob）：`gateway/plugins/comfy_split/comfy_gateway.py`、`data/comfy-split-leg/gateway_profile.json`、`tests/*`（评估清单内册，实例化时按 §②-5 评估结论收窄）
- 席位 ID：工程师席（施工）／QA 席（验收）——租约实例化时由主理人排程
- 哈希：实例化时由 lease-issuer 计算（本 draft 未实例化）

## 状态机与串行闸注

- 维护票轻量工作分支：节点 1–3 合并为轻签点（产品＋架构合签），节点 4–6 全保；串行执行纪律＝一票活跃，本票施工与验收在位期间不并行其他写票。
- 前置解锁：开关反转 `TK-MAINT-SPLITSWITCH-SEMANTIC-REVERSAL-20261224-1` QA 签件在位才施工（链条序 4）；本票为链条尾部倒数第二项，刀 C 另票在其 QA 签后解锁（链条序 5）。
- ANCHOR `025f4ce` 与施工时 HEAD 不一致时，工程师席须先复核 §② 行号锚点（行号以施工时现读为准，漂移即停手上报）。

## 候裁单列（零枚·呈裁不自拍）

- 无。`plugin_declaration.json` guard_entries 名面保留为架构席裁定并给出理由（§②-4：`role` 字段已承载段别、改名波及九册以上另立票）；`h_free`／`h_interrupt` 循环不扩入 `V_URL` 为零动优先裁定（§②-1 注记，扩入须另裁）。

## 风险登记入票

- R-1 profile 与代码改名不同提交＝`_submit_cid` 反查抛 RuntimeError、网关提交面全炸＝单提交原子落白纸＋验收①②③机械闭合；
- R-2 cid 命名空间改写后宿主侧旧 `facade-bridge-A` 订阅残留＝换码装载后桥任务按新名重建、旧任务随进程重启退场（G-4 硬门：不热改过渡）；
- R-3 `layouts` 名面评估误判＝`layouts` 消费腿按名查宿主时改名不全＝§②-2 评估＋回执登记，`C` 宿主零动优先；
- R-4 tests 评估清单漏册＝夹具 hosts 名与代码 `_URLS` 键不一致时 `_submit_cid` 抛错、自测红＝验收⑦逐册闭合钉＋验收⑧全量复跑；
- R-5 `metering.row_semantics.families` 的 `A`／`B` 死词汇未定谳＝§②-4 评估登记另裁，本票零动。
