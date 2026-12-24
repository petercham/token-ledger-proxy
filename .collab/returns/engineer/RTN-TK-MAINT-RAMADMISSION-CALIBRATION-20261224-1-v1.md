# 回流件：TK-MAINT-RAMADMISSION-CALIBRATION-20261224-1 插件引擎侧提交前校准（完成）

- 回流类型：**完成**（四型之一）
- 票 ID：`TK-MAINT-RAMADMISSION-CALIBRATION-20261224-1`
- 施工席：工程师席 `ramsched-eng`（本票唯一新鲜实例）
- ANCHOR：`c6e509c`（HEAD 现读一致；改名 `git mv comfy_gateway.py → split_gateway.py` 已暂存、内容 0 diff，施工在其上叠加）
- 施工状态：已施工、未 commit（按派单：完成后由 QA 独立验收，主理人再提交入链）；未触现网进程、未触 `config.json`、`safety_lines.py`、`gateway_safety_lines.yaml`（闸体判定式零改，校准腿在 `split_gateway.py` 内编排）。

## 一、改动面（行号＝施工后现读）

### `gateway/plugins/comfy_split/split_gateway.py`（唯一生产写面）

- 新增校准入口簇（`:1714-1829`，居 `_weight_admission_or_reject` 之后、`_gauge_pre` 之前）：
  - `_PRE_SUBMIT_RECHECK_S = 60.0`（`:1722`，票 §②-2 工程选项表复检间隔，模块全局＝夹具可 monkeypatch）
  - `_pad_gb()`（`:1726`）：PAD 单读点 `ram_floor.safe_mb.value / 1024.0`（与 `judge_ram_admission` 同源，零抄面值）
  - `_calibrate_ram_ok(avail, pad, footprint)`（`:1732`）：有标定 `avail - footprint >= PAD`、无标定 `avail >= PAD` 薄判定（C-1 定值）
  - `_calibrate_ram_ledger()`（`:1740`）：与 `ram_admission_gate` 同行制 `{verdict, ts, avail_gb, pad_gb, leg:"ram", seg, [拒时 reason+unlock_ref:"ram_pad"]}`
  - `_calibrate_reject()`（`:1754`）：A/D 拒时先 `_yield_reclaim(seg, host_url, "pad")` 让路再诚实拒发；T/V/B/full 拒时不让路（让路射程零扩）
  - `_calibrate_vram_or_reject()`（`:1765`）：GPU 级 `_gpu_free_mib_by_uuid()` 最小 free 对照 `_d_floor_mib()`；缺位 `{}` fail closed 落 `free reading missing` 水位行
  - `_pre_submit_calibrate(seg, host_url, graph)`（`:1785`）：四步机械序——①实读 avail（None 落账拒行＋诚实拒发）；②`_gauges_footprint_for(graph)`（异常吞并退薄判定）＋显存腿；③不足先 `_free(host_url)`（吞 POST 异常仍进复检）→ `time.sleep(_PRE_SUBMIT_RECHECK_S)` → 复检 avail 重判；④放行落放行行 / 诚实拒发（C-2 定值）
- 六腿挂点（八调用点，全部位于该腿 `_submit` 之前）：B `:2067`（补挂点，`_gauge_pre` 先行）、A `:2217`、tsplit T `:3362`、tsplit D `:3453`、h3 T `:3560`、h3 D `:3639`、V `:3671`、full `:3716`（补挂点，`_gauge_pre` 先行）。原 `_ram_admission_or_reject` / `_weight_admission_or_reject` 调用逐字换名，闸体本体（`:1685` / `:5759`）保留不删、函数体零触。
- 旧注释「B 段不入闸＝判定式不扩 B 挂点」（原 `:1956`）随补挂点滚更删除；A/D 挂点现位注释块（原 `:1714-1719`）换为校准入口说明（闸体保留语义不变）。

### `tests/`（新增/滚更）

- 新增 `tests/selftest_pre_submit_calibration.py`（票 §②-3 六格夹具：注入 `safety_lines.avail_phys_gb` 读数序列、mock `_free`/`_gpu_free_mib_by_uuid`/`_gauges_footprint_for`/`_yield_reclaim`/`_submit`，台账捕获行制直证）
- 滚更 `tests/selftest_comfy_split_parity.py`：P1 钉键 `comfy_gateway.py` → `split_gateway.py`、钉值现算 `a4d1a598...`（LF 归一 blob 哈希）；P3 import/argparse、P4/P5 读面与子进程 import 改名（见第三节改名随动登记）
- 滚更 `tests/selftest_termdom_rename.py`：`import split_gateway as cg`、全部读面 `split_gateway.py`（12 处）；函数体哈希钉四枚现算滚更：`_run_h3_three_leg` `685d0ec4→26767ee0`（4 处）、`run_generic_tsplit` `ded635c6→6876c998`（2 处）、`_ab_leg_b` `9981a681→6fc31900`（1 处）、cond-fork 区段 `79a5c734→983aa08f`（1 处）——均为本票挂点换名所致，判定结构零改

## 二、测试读数（施工轮实跑，解释器 `C:/Work/ComfyUI-cu130/python/python.exe`）

| 册 | 读数 |
|---|---|
| `tests/selftest_pre_submit_calibration.py`（新增） | **43 passed, 0 failed**：G1 六腿放行＋挂点静态直证（八挂点各位于 `_submit` 前）＋放行行制；G2 不足→/free→复检放行（恰一发向段宿主）；G3 六段复检仍不足诚实拒发＋`_submit` 零调用＋拒行 `leg:"ram"`/`unlock_ref:"ram_pad"`＋让路射程（A/D 照常、T/V/B/full 零调用）；G4 gauges 缺位退薄判定＋有标定减项式（`avail-footprint<PAD` 走 /free 复检拒、`>=PAD` 首检放行零 /free）；G5 avail None fail closed＋显存 `<d_floor`/`{}` 缺位 `unlock_ref:"waterline"` 拒行；G6 `_gap_shrink_reclaim` 零 POST（死读 `line_v` 恒 None）；GATE 闸体本体在位且无校准嵌套 |
| `tests/selftest_comfy_split_parity.py` | **73 passed, 0 failed**（P0 目录闭集＝17 枚含 `split_gateway.py`、P1 钉全绿、P3 import/argparse、P4/P5 钉全绿） |
| `tests/selftest_termdom_rename.py` | **233 passed, 0 failed**（含滚更后四枚函数体哈希钉与 cond-fork 区段钉全绿） |

禁动面对拍：`git diff -- gateway/plugins/comfy_split/safety_lines.py gateway/gateway_safety_lines.yaml config.json` 零 diff；`gateway/ledger_watchdog.py` 现存未暂存 diff 仅改名引用一行（主理人排程面，非本票所动）；`_gauges_footprint_for` / `_weight_gauge_register` / `_yield_reclaim` / `_LEG_RECOVERY` / `_post_failure_unload` / `_gap_shrink_reclaim` / `h_free` / `h_interrupt` 本体零触；cond_cache 命中路零触。

## 三、改名随动登记（parity/termdom 钉值滚更源）

> parity/termdom 钉值滚更源于改名暂存事实（`git mv comfy_gateway.py → split_gateway.py` 已暂存，内容 0 diff），非本票判定变更：改名票剩余面（docstring 首行、自引用注释、R-2～R-12 文案面）不在本票范围，改名票可据本节复核认领已滚钉值。本票 tests 滚更仅限：文件名/import 读面改名、P1 钉键改名、函数体哈希钉随本票挂点换名现算滚更（判定结构零变）。

## 四、漂移登记（票面行号 vs 施工当拍现读）

- 挂点与函数锚点行号与票头基本一致（`_gauges_footprint_for` `:1591`、`_weight_admission_or_reject` `:1685`、`_ram_admission_or_reject` `:5647` 施工前现读；A/D/T/V/B/full 挂点施工前现读 `:2106/:3342/:3528/:3251/:3449/:3560/:1957/:3605`），施工后因新增 123 行校准簇，挂点行号整体下移（见第一节现读行号）。
- 票 §② 写域提及的 `tests/ram_safety_lines_guard_selftest.py` 仓内查无——闸体字节零触以 `git diff` 对拍坐实，未新立册。
- 派单要求 `safety_lines.py` 仅在白纸扩面时触；本票推荐形制（减项在 `_pre_submit_calibrate` 内编排）落地，`safety_lines.py` 字节零触，无需停手候裁。
- `_LEG_RECOVERY` 现为 `{"D":"free","full":"free","V":"free","T":"shrink"}`（A/B 不在表内）：A 拒时 `_yield_reclaim` 沿现成形制落 print 归因零动作，D 拒时命中 free 让路；本票未扩表、未改让路语义。
- 候裁状态声明：C-1 footprint 缺位语义＝主理人定值（缺位退薄判定，减项由 gauges 返值自然决定、零开关）；C-2 复检失败＝主理人定值诚实拒发。两裁均按主理人 2026-12-24 派单定值施工，无待拍板项残留。

## 五、边界与未做项

- 显存腿只用 GPU 级 free 对照 `d_floor_mib`（现成形制，全机最小值保守向）；按段显存实测表查无，缺口登记不发明（票 §⑤）。
- 复检间隔 60s 为票 §②-2 工程选项值（模块全局 `_PRE_SUBMIT_RECHECK_S`），非裁定值；`_due` 120s 节流档未引入（校准腿每提交恰一发 /free，节流由单 lane 串行内含）。
- `_gap_shrink_reclaim` 死读（`line_A_safe`）零修、行为零变化已由 G6 直证，另案评估。
- 未 commit、未触现网进程；交 QA 独立验收，主理人提交入链。
