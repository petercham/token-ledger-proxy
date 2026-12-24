# QA 验收签：TK-MAINT-RAMADMISSION-CALIBRATION-20261224-1

- 签席：QA 席 `ramsched-qa`（新鲜实例，未参与本票实现）
- 票：`.collab/tickets/TK-MAINT-RAMADMISSION-CALIBRATION-20261224-1-ram-admission-b-full-calibration.md`（§③＝判据权威源）
- 回流件：`.collab/returns/engineer/RTN-TK-MAINT-RAMADMISSION-CALIBRATION-20261224-1-v1.md`
- ANCHOR：`c6e509c`（现读一致；暂存态 `git mv comfy_gateway.py → split_gateway.py` 内容 0 diff）
- 验收方式：只读验收＋独立复跑（ComfyUI python 谱系 `C:/Work/ComfyUI-cu130/python/python.exe`）；零杀零启零重启现网进程；除本签外未改任何文件，未 commit。
- 候裁点执行：C-1 缺位退 PAD 薄判定、有标定入减项；C-2 复检仍不足诚实拒发（A/D 先让路、T/V/B/full 不让路）——均照主理人派单定值核。

## 总判定：通过（带两项非阻断观察，见末节）

## 逐项判定

### ① 三册独立复跑 —— 通过

| 册 | 工程师自报 | QA 独立复跑 | 判定 |
|---|---|---|---|
| `tests/selftest_pre_submit_calibration.py` | 43/0 | **43 passed, 0 failed**（exit 0） | 通过 |
| `tests/selftest_comfy_split_parity.py` | 73/0 | **73 passed, 0 failed**（exit 0） | 通过 |
| `tests/selftest_termdom_rename.py` | 233/0 | **233 passed, 0 failed**（exit 0） | 通过 |

读数与自报逐枚对拍一致，无不一致项。

### ② 挂点静态直证（票 §③-1）—— 通过

`grep -n "_pre_submit_calibrate"` 命中 8 个调用点（def :1785 与注释除外）：B:2068、A:2218、tsplit T:3362、tsplit D:3453、h3 T:3560、h3 D:3639、V:3671、full:3716；对应各腿 `_submit` 位于 :2069/:2224/:3378/:3459/:3563/:3642/:3674/:3718——**八挂点全部位于各腿 `_submit` 前**，逐对行号核实。B 腿与 full 腿由零闸改为校准入口（diff 直证：B 腿删「B 段不入闸」注释并增挂点、full 腿增挂点），其余六点为旧闸调用逐字换名。`_ram_admission_or_reject`（def :5760）与 `_weight_admission_or_reject`（def :1685）调用残留仅 def 与注释，无调用点残留。

### ③ 判定三态注入直证（票 §③-3）—— 通过

新册 G1/G2/G3 独立复跑全绿，且 QA 通读夹具确认注入真实：`safety_lines.avail_phys_gb` 注入读数序列（耗尽取末值）、`_free`/`_gpu_free_mib_by_uuid`/`_gauges_footprint_for`/`_yield_reclaim`/`_submit` 均换计数器/面值 mock，PAD 与 `d_floor` 由真 yaml 现读（`_pad_gb()` / `_d_floor_mib()`），不抄面值。G1 六腿 `avail ≥ PAD`＋显存充足放行、零 `/free`、放行行 `leg:"ram"`/`verdict:"admitted"`；G2 不足→`/free` 恰一发向段宿主 URL→复检放行；G3 六段复检仍不足诚实拒发、`_submit` 零调用、拒行 `leg:"ram"`/`unlock_ref:"ram_pad"`、让路射程 A/D 照常、T/V/B/full 零调用。

### ④ gauges 缺位退薄判定（票 §③-4，C-1）—— 通过

G4 全绿：`footprint=None` 时 `avail ≥ PAD` 放行且零 `/free`（缺位不因缺标定拒发）；`footprint=2.5` 且 `avail−footprint < PAD` 时走 `/free` 复检拒发（与薄判定首检放行形成对照）；`avail−footprint ≥ PAD` 时首检放行零 `/free`。生产侧直证：`_calibrate_ram_ok`（:1732）`footprint is not None → avail − footprint >= pad`，否则 `avail >= pad`；`_gauges_footprint_for`（:1591）全缺位返 `None`（docstring「B3 首入栈不拒」）；`_pre_submit_calibrate` 中 footprint 异常吞并退薄判定。减项腿随 gauges 返值自然决定、零开关，与回流件候裁状态声明一致。

### ⑤ 闸体零改直证（票 §③-1/§⑤）—— 通过

`git diff` 对拍：`split_gateway.py` diff 全量审查——仅新增校准簇 :1714-1829（旧注释块滚更）＋八挂点一行替换/增挂，`_ram_admission_or_reject`/`_weight_admission_or_reject` 函数体零触（diff 零命中其函数体行）；`gateway/plugins/comfy_split/safety_lines.py`、`gateway/gateway_safety_lines.yaml`、`config.json` 三者 `git diff --exit-code` 零 diff。`_gauges_footprint_for`/`_weight_gauge_register`/`_yield_reclaim`/`_LEG_RECOVERY`/`_post_failure_unload`/`h_free`/`h_interrupt` 函数体在 diff 中零命中。

### ⑥ 显存腿（票 §②-1 显存腿白纸）—— 通过

`_calibrate_vram_or_reject`（:1765）：`_gpu_free_mib_by_uuid()` 全卡最小 free 对照 `_d_floor_mib()`，低于下限落 `unlock_ref="waterline"` 拒行＋诚实拒发；读数缺位 `{}` fail closed 落 `free reading missing` 水位拒行。G5 全绿直证两态，且显存拒时零 `/free` 动作。无按段显存 footprint 发明，与 §⑤ 一致。

### ⑦ parity/termdom 钉值滚更（票 §③-2）—— 通过

- P1 钉键 `comfy_gateway.py` → `split_gateway.py`，钉值 `a4d1a598bfd72f93511170993e23216190ab985f`：QA 独立现算（git blob sha1、LF 归一）**MATCH**，注释旧→新链 `32fa5999→a4d1a598` 与暂存改名（内容 0 diff）＋本票改码面吻合。
- termdom 四枚函数体哈希钉＋cond-fork 区段钉：QA 按册内 `_body` 形制独立现算——`_run_h3_three_leg` 26767ee0… **MATCH**、`run_generic_tsplit` 6876c998… **MATCH**、`_ab_leg_b` 6fc31900… **MATCH**、cond-fork 区段 983aa08f… **MATCH**。
- 两册 diff 全量审查：改动仅限文件名/import/读面改名与上述钉值滚更＋随修注释，断言结构、判定式、阈值零改；新册/滚更册除 `split_gateway.py` 外生产面零触。

### ⑧ 禁动面对拍（票 §③-6）—— 通过

工作区 diff 文件清单仅六枚：`gateway/plugins/comfy_split/split_gateway.py`、`tests/selftest_pre_submit_calibration.py`（新增）、`tests/selftest_comfy_split_parity.py`、`tests/selftest_termdom_rename.py`、`gateway/collector_proxy.py`、`gateway/ledger_watchdog.py`、`gateway/plugin_bootstrap.py`（后三者为改名暂存半成品随动面）。逐 diff 直证：`ledger_watchdog.py` 现存未暂存 diff 仅 `comfy_gateway`→`split_gateway` 一行注释；`plugin_bootstrap.py` 仅 import 行改名；`collector_proxy.py` 两行注释改名。`_gap_shrink_reclaim` 函数体零触，G6 直证现行 yaml 无 `ram_admission_lines` → `line_v` 恒 `None` → 零 POST（死读登记、行为零变化）。

## 非阻断观察（不构成红项，整改要求无）

1. **cond-fork 区段 rec 标签链中间值笔误**：`tests/selftest_termdom_rename.py` G-D6 rec 文案链写 `…→79a5c734→6b6a7752＝…`，但钉值与 QA 现算均为 `983aa08f`（随修注释块本身写 `79a5c734→983aa08f`，二者自相矛盾）。钉值现算绿、判定不受影响；建议改名票收尾时顺手正文案链中间值。
2. **`/free` POST 异常吞并路径无专枚用例**：夹具已备 `free_exc` 注入面但六格均未启用；生产侧 `_free` 本体（:1890）自吞异常、结构保证不传播，票 §②-1「不因 POST 异常直接拒发」由结构直证而非夹具直证。建议后续滚册时补一枚 `free_exc` 复检放行用例（不阻塞本票放行）。

## 结论

票 §③-1/2/3/4/5/6 全绿（§③-7 候裁门：C-1/C-2 按主理人 2026-12-24 派单定值施工，无待拍板残留）。**验收通过**，可由主理人提交入链。灰度观察面（§④：`facade_admission.jsonl` 校准行制一致性）属上线后观察，不在本签判定内。
