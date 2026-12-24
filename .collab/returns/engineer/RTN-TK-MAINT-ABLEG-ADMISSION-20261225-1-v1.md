# 回流件：TK-MAINT-ABLEG-ADMISSION-20261225-1（AB 两腿准入时序）

- 类型：完成（施工＋自测＋回流件；不 commit；现网进程 1101/2001/3001/8080 零杀零启零重启；未启动任何生成任务）
- 施工席：工程师席 `ableg-admission-eng`（本票唯一新鲜实例）
- 施工基线：HEAD `aa9edc7`（`git rev-parse --short HEAD` 现读）
- 回流日期：2026-12-25

## ① 改动文件与行号（现读核对）

生产码（`git diff aa9edc7` 仅两 hunk、纯增 51 行、零删除行）：

| 文件 | 位置（施工后现读） | 内容 |
|---|---|---|
| `gateway/plugins/comfy_split/split_gateway.py` | `:2184-2231`（hunk `@@ -2181,6 +2181,56 @@`） | 新增消费图常量 `_AB_PRE_B_RECLAIM_GRAPH`（`:2190-2196`，二节点 `EmptyLatentImage` 64×64 → `SaveLatent` 前缀 `latents/ab-pre-b-reclaim/`，逐字沿 `.scratch/TK-MAINT-HFREE-VURL-20261224-1/533v3-requests.json`，仅前缀换网关自定）＋新函数 `_ab_pre_b_reclaim(dit_url, lane)`（`:2199-2231`） |
| 同上 | `:2418`（hunk `@@ -2365,6 +2415,7 @@`，原 `:2367` 与 `:2368` 之间） | 一处调用行 `_ab_pre_b_reclaim(dit_url, lane)`：A 段 `finally` `_seg_release(apid)`（`:2417`）闭合后、搬运段 `if bridge == "img":`（`:2419`）之前 |

`_ab_pre_b_reclaim` 步骤序：① `_free(dit_url)`（复用本体，吞异常自带）；② `_submit(dit_url, _AB_PRE_B_RECLAIM_GRAPH, _submit_cid((lane or {}).get("host"), dit_url))`，`front` 取默认 `False`；③ `_wait(dit_url, reclaim_pid, timeout=120)`；④ 成功后 best-effort `os.remove(COMFY_OUT/latents/ab-pre-b-reclaim_00001_.latent)`（异常吞并、禁扫盘）。函数 docstring 钉死不变量：不入 `job.legs`、不入 `_seg_register`、不入 gauge 两读、不改 `job.phase`；消费失败（`_submit`/`_wait`/`_submit_cid` 双缺位 raise）`try/except Exception` 吞并＋`print("[gateway] ab pre-B reclaim consume failed @%s: %s")` 具名归因、不 raise，照常进搬运 → `_ab_leg_b` → B 段校准。

测试滚更：

| 文件 | 内容 |
|---|---|
| `tests/selftest_pre_submit_calibration.py` | G5 臂 (i) 改名 `G5 (i) vram reject: no /free action in calibrate entry`（`:285` 断言语义不变，入口直调显存拒发零 `/free`）；新增 `g5_ab_reclaim()`（臂 (ii)）：① `_free(dit_url)` 恰一发且目标＝`dit_url`；② 消费 `_submit` 恰一发、图体逐字对拍常量、`front` 默认 `False`；③ 消费 `_wait` timeout=120 且序 A→`/free`→消费→B；④ `job.legs` 仅 `[("A", dit_url)]`、无 reclaim `_seg_register`；⑤ 消费 `_wait` 失败吞并、`_ab_leg_b` 照常进入；⑥ 搬运早退（face 缺位）时回收腿仍已发 |
| `tests/selftest_bridgecid_gateface.py` | `_install_stubs` 补桩 `_pre_submit_calibrate`（见审计 M-1 与基线崩点说明）；G-B1 臂① 滚更 cap 顺序 A→消费→B（`len(cap)==3`，消费腿 cid＝A 腿同值、`front` 默认 `False`、目标 `dit_url`），rows 补 `ab-reclaim` 行 |
| `tests/selftest_termdom_rename.py` | `_cc_install_stubs` 与 `_rl_install_stubs` 补桩 `_pre_submit_calibrate`＋`_free`；两假 `_submit` 对消费腿二节点图（`SaveLatent` 前缀 `latents/ab-pre-b-reclaim/`）加显式分支：记 `#sub-RECLAIM`、返回 `pid-RECLAIM-<cid>`，不写 `seen["graphs"]`（保 A 图为真 A 腿图）、`_wait` 落通用成功分支（`pid.split("-")[1]=="RECLAIM"` 非 `"A"`/`"D"`） |

## ② G5 两臂拆分结果

- 臂 (i) 入口行为零改：`_pre_submit_calibrate` 直调显存拒发（gpu free < d_floor）时 `free_calls` 仍为空，断言在场且为入口直调口径（`G5 (i) …`）。
- 臂 (ii) AB 衔接新口径：`run_generic_ab` A 段收口 → `_ab_leg_b` 调用前，`dit_url` 上 `/free` 恰一发、消费腿 `_submit` 恰一发（`G5(ii)-1..6` 全绿）。
- G1 static 八挂点计数恒 8 在位（`len(calls) == 8` 断言在册，`g1()` 全绿）。

## ③ 审计五项闭合逐项结论

- **中 1（bridgecid G-B1 臂① `len(cap)==2` 击穿）— 已闭合**：滚更 cap 顺序断言为 A→消费→B（`len(cap)==3`，消费腿 cid 亦为 `_submit_cid` 同值、`front` 默认 `False`、目标 `dit_url`），rows 增 `ab-reclaim` 行；全册 `RESULT: 12 passed, 0 failed`。补记：基线（未施工）该册即崩于 `_pre_submit_calibrate` 真读 nvidia-smi（GPU1 free 5,049 < 地板 16,384），故 `_install_stubs` 另补桩 `_pre_submit_calibrate` 静默放行以消除现网显存依赖，断言面（cid 捕获）零改。
- **中 2（termdom 假 `_submit`/`_wait` 桩对消费腿无分支）— 已闭合**：两桩族（`_cc_install_stubs`/`_rl_install_stubs`）补消费腿显式分支（前缀识别 → `#sub-RECLAIM`/`pid-RECLAIM-*`，`_wait` 通用成功臂），原段解析断言零削弱（`seen["graphs"]` 仍只记真段图）；补记基线该册同样崩于 `_pre_submit_calibrate` 真读显存，两桩族另补桩 `_pre_submit_calibrate`＋`_free`。全册 `RESULT: 233 passed, 0 failed`。
- **中 3（清理推定名 counter 漂移漏删）— 已闭合（声明式）**：保持禁扫盘律，清理仍只删 `_00001_.latent` 推定名；`_ab_pre_b_reclaim` docstring 已声明「counter 漂移时漏删属可接受噪音、不加扫盘补偿」（清理失败后下一轮落盘 `_00002_.latent` 属瞬时件残留，非正确性问题）。未擅自加扫盘。
- **低 1（`_submit_cid` 双缺位 raise 归因路径未声明）— 已闭合**：`_ab_pre_b_reclaim` docstring 与 `except` 分支注释已声明「`_submit_cid` 双缺位 raise → 落入失败处置臂（具名归因、不 raise、消费腿整体跳过、照常进 B 段）」，与 AB 衔接格 ⑤ 吞并臂同口径。
- **低 2（§③-4「全腿（A/B 或 T/D/B）」表述精度）— 已闭合（分情形声明）**：走 AB 兜底时以「无 `role:"B"` waterline 拒行＋`legs` 含 `[["A",1101],["B",…]]`」为回收腿生效直证；走 tsplit 主路（`recipe.cond` 在位）时回收腿不触发，(a)–(d) 成立但不构成本票生效证据，须另以 AB 兜底实跑或自测格 G5(ii)-1..6 闭合。§③-4 真机判据本轮未执行（施工席不启动生成任务），具名挂账候测试席。

## ④ 零 diff 钉核验

- `git diff aa9edc7 -- gateway/plugins/comfy_split/split_gateway.py | grep -E "^@@.*(run_generic_tsplit|_run_h3_three_leg|run_passthrough)"` → 零命中（grep exit 1）。
- `git diff aa9edc7 -- gateway/plugins/comfy_split/split_gateway.py` 仅两 hunk（`_ab_face` 邻域新增常量＋函数、`run_generic_ab` 一处调用行），删除行数 0；`_pre_submit_calibrate`（:1785-1830）/`_calibrate_vram_or_reject`/`_ab_leg_b`/`_free`/`_submit`/`_wait`/`run_generic_tsplit`/`_run_h3_three_leg`/`run_passthrough` 本体零 diff；`split_rules.py`、yaml、`docs/` 零 diff。
- 注：工作树 `gateway/plugins/comfy_split/plugin_declaration.json` 的既存未提交改动（169 行，plugcard 系在途件）非本票所写，本票零触该文件。

## ⑤ 受影响测试册全绿读数（宿主解释器 `C:/Work/ComfyUI-cu130/python/python.exe`，终态连跑）

| 册 | 读数 |
|---|---|
| `tests/selftest_pre_submit_calibration.py` | `RESULT: 50 passed, 0 failed`（EXIT 0） |
| `tests/selftest_bridgecid_gateface.py` | `RESULT: 12 passed, 0 failed`（EXIT 0） |
| `tests/selftest_termdom_rename.py` | `RESULT: 233 passed, 0 failed`（EXIT 0） |

## ⑥ 挂账

- §③-4 真机重验（改线模板 `seconds=["13",1]` 下 music3 分段实跑 (a)–(d) 全绿＋台账无 `role:"B"` waterline 拒行＋metering `legs` 全腿）未执行，具名挂账候测试席另派（施工席不启动生成任务）。取证件落位 `.scratch/TK-MAINT-ABLEG-ADMISSION-20261225-1/`。
- 本票未 commit，待主理人排程入链；灰度＝装载基线确认后随网关正常重启生效（本票无开关面）。
