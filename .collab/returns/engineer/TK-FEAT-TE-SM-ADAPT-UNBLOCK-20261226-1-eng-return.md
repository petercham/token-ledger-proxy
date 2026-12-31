# 回流件：TK-FEAT-TE-SM-ADAPT-UNBLOCK-20261226-1（完成）

- 回流类型：完成（施工已按修订 2 设计＋修订 2 票执行完毕；独立验收另席、换件与 A-5 真机复跑另票，本席施工后停手）
- 执行席：工程师席 te-sm-unblock-eng
- 日期：2026-12-26
- 设计件：`.collab/architect/设计-TE-SM-ADAPT去拦恢复正常分段-20261226-修订2.md`（45,962 B，md5 `a407f402dc99f061bba0484e88896ae7`，施工前现读核对一致）
- 票件：`.collab/tickets/TK-FEAT-TE-SM-ADAPT-UNBLOCK-20261226-1-unblock-normal-split-修订2.md`（14,828 B，md5 `73383fabcf85a44f340e0966ccfc0bce`，施工前现读核对一致）
- 用户裁定落位：Q1 甲（盖章 `_stamp_te_sm` 在位、比对关改纯观测只落归因行、`AR_TE_CLASSES`/`ar_te`/索引行 `sm` 写入保留、`split_rules.py` 零改）；Q2 ①现位保留（观测调用保留 `split_gateway.py` 现位，`_gauge_pre` :4080 之前、零移位，前缀沿用现行 `te-sm-adapt` 形制，`compare` 改 `observe`）
- 纪律自证：零提交请求、零重启/杀进程、零 `/free`、零 git 操作（含 commit/push；仅用 `git show HEAD:...` 只读导出 HEAD 字节做基线红区分、`git diff`/`git status` 只读核）；工作树既有 M 脏面（VRAM 退役等）未回滚、未混改；临时工件只落 `.scratch/TK-FEAT-TE-SM-ADAPT-UNBLOCK-20261226-1/`（HEAD 基线只读对照副本）

## 一、行号勘误（施工前现读复核）

修订 2 设计与票的全部行号锚点与现读逐一对上，**零漂移**：`_aux_candidates` :2218-2226、`_aux_pick` :2229-2251、`_host_row_sm` :2205-2215、`_host_sm` :2254-2265、`_read_te_sm` :3646-3669、`_stamp_te_sm` :3672-3714、`_te_sm_declared_ok` :3716-3724、`_TE_SM_RERUN_DONE` :3727、`_te_sm_compare_gate` :3732-3774、`run_generic_tsplit` :3777、重跑跳命中 :3833-3834、T 安置 :3865-3891、T submit/wait 异常臂 :3962-3969、搬运异常臂 :3978-3999、比对关调用 :4064-4068、`_gauge_pre` :4080。脏面（VRAM 退役）未漂移锚点。自测册删前基线实测与设计修订 2 §6.1 实测表一致：802 行、38,569 B、md5 `a5036ba2b37f824c1e3cc460e1d51085`；口径 1 `grep -cE 'rec\("([0-9])[a-z]?'` = **41**、宽口径 `rec(` = 43、行首 `^\s*rec\(` = 42；`_te_sm_compare_gate` 4 行（:318/:509/:531/:557）；删前册实跑 31 checks, 31 green（宿主解释器 `C:/Work/ComfyUI-cu130/python/python.exe`）。

## 二、改动文件清单与 hunk 概要（写域内 4 件）

1. `gateway/plugins/comfy_split/split_gateway.py`（442,095 B，sha256 `bdfa37762b226f5c244985f2f73ef4bcc9112170963274ee22b189a2c9b4ec38`）
   - `_te_sm_compare_gate`（原 :3732-3774）改形为 `_te_sm_observe`（现 :3728-3758）：`allow_rerun` 参删除；D sm 缺位 → `observe skip`；全等 → `observe: declared te_sm=<x> == D sm=<y> (ar_te=<bool>)`（新增全等支落行）；不等 → `observe drift: … != D sm=… (ar_te=…, passthrough)`（原确定性 TE 形制扩为全部配方）；全缺失 → `observe missing: declared te_sm=None vs D sm=… (ar_te=…, passthrough)`；永不 raise、永不递归、永不删件、零写执行状态（只读 `_host_sm` + `_read_te_sm`）。
   - `_TE_SM_RERUN_DONE` 哨兵删除；`_te_sm_declared_ok` 保留为观测判据 helper（docstring 订正为纯读观测判据）。
   - `run_generic_tsplit` 签名恢复 `run_generic_tsplit(job, recipe, lane=None)`；命中侧 lookup 条件恢复 `hit = cond_cache_lookup(cfp) if cfp else None`（跳命中支删除）。
   - T 安置段：删 `_ar_te`/`_rerun_sm`/`_d_sm` 计算与 `sm=_d_sm` 钉定分支，`if not cache_hit:` 内统一 `aux = _aux_pick("T")`；`except RuntimeError` 恢复统一 `return run_generic_ab(job, recipe, lane)`。
   - T submit/wait 异常臂、搬运缺位臂、搬运复制失败臂：`_te_sm_rerun`/`_ar_te` 的 `raise` 分支整段删除，统一 `return run_generic_ab(job, recipe, lane)`（fa7227b 前形制，ar_te 与否同形）；唯一保留的 120 s 等待只属既有 J-23 真实无宿主语义（`_aux_pick` 本体零改）。
   - D 段观测调用现位零移位（现 :4021-4022，`rewrite_arch_suffix` :4018 之后、`_gauge_pre` :4034 之前）：哨兵判断删除，返回值不消费，恒续行 D 段。
   - `_aux_candidates`/`_aux_pick`/`_host_row_sm`/`_host_sm`、盖章 `_stamp_te_sm`、读声明 `_read_te_sm`、`cond_cache_store` sm 参与索引行 `sm` 写入、scalar_return 锚点①②③、`run_split` 分叉、`run_generic_ab`/`_ab_leg_b`/`_run_h3_three_leg`：零改。
2. `tests/selftest_te_sm_adapt_v2.py`（35,799 B，sha256 `c387df2032feb9f79e875be06d9278e2be1184201f11a25856754bfedb368e06`）
   - `_install_stubs` 收窄：删 `rerun_aux_sm`/`fail_rerun`/`leak_first` 臂与 rerun/leak 宿主分支；新增 `fail_aux_pick`/`submit_exc`/`bridge_missing` 形制；`_fake_aux_pick` 恒返 aux1（sm 参仅记调用）。
   - `_drive8d` 整删；`_drive` 返值扩 4 元组 `(job, calls, exc, out)`（`stdout_capture` 开关供观测归因行断言）。
   - 夹具 3 改形：`aux_sm="sm120"` × `d_sm="sm89"` 异 sm 亦直通（T 腿 1 次、D 腿提交、`_aux_pick` 恰 1 次且 `sm is None`、零 `run_generic_ab`）。
   - 夹具 4、5、7 整格退役；夹具 6 保留并补 6b（`_aux_pick` 全部调用 `sm is None`）；夹具 8 删 8c/8d 段（8a/8b/8e 保留，8e 垫点内联）；夹具 9 退役 9f/9h/9i/9k、9g/9j 改注为「去拦后唯一在用形制」、新增 9l（无 sm 实参注册序取首）；`main()` 删 4/5/7 调用行。
   - 新增 N1（未命中异 sm 直投：T→aux/D→dit/B `_ab_leg_b` 顺序、零 raise、零 `run_generic_ab`、N1b `_aux_pick` 恰 1 次 sm is None）、N2（命中直投无盖章条目：T 腿零提交、D 腿提交、`_aux_pick` 零调用、观测行 `observe missing` 落盘）、N3（搬运缺位 / T submit RuntimeError → `run_generic_ab` 恰 1 次、非 ar_te 同形）、N4（`sm=` 实参归零：未命中路全部调用 `sm is None`、命中路 `_aux_pick` 零调用）、N5（甲形观测零副作用：异 sm/缺失直驱返 None、零递归、零删件、drift/missing 归因行）。
3. `tests/selftest_comfy_split_parity.py`：只滚 `split_gateway.py` PINNED 钉 `7296f3129c630f8ecbced93728e062879bbb02cd` → `9a316627a614dfa6a7d3764dab5ac70d3c3560af`（CRLF→LF 归一态现算；raw 态 `9787eb9969142de725206f92e90d5593e69ae758` 随注）；`split_rules.py` 钉 `2faab870e467fb7640ce69fb918af23250a43f66` 零滚（现算一致）；P0 目录闭集无新增/删除册。
4. `tests/selftest_termdom_rename.py`：滚三枚受 `run_generic_tsplit` 写面影响的钉（G-L6 tsplit 函数体钉 `3a79f85e665f…` → `bb3347fe8048a0e2470564078b9a35e221d2a048addfbbde6088bbf94625788d`（`_body3` 现算）；G-D6 tsplit body pin 同值随滚；G-D6 cond-fork 区段钉 `609c36418492…` → `de5f01dba90fcb10bbf1a3300c3c44c443763d09a36cd42bd5625bcf49da5d6b`（分叉① 锚点至 `job.phase = "D@D"` 现算）），登记串尾追加 `→bb3347fe` / `→de5f01db`；其余 40 枚禁动钉零滚、复跑全绿。

禁动面零改坐实：`split_rules.py`、`data/gateway_profile.json`、`gateway/plugins/comfy_split/plugin_declaration.json` 的 `git diff` 输出为空（零字节）；`data/` 无 M 脏面。

## 三、自测各册实跑结果（宿主解释器 `C:/Work/ComfyUI-cu130/python/python.exe`）

| 册 | 结果 | 备注 |
|---|---|---|
| `tests/selftest_te_sm_adapt_v2.py` | **35 checks, 35 green, 0 red**（exit 0） | 删前基线 31 checks 全绿；删后口径 1 计数 24（41 − 退役 19 + 新增 2（6b、9l）；N1-N5 断言名非数字起首、不计口径 1——按设计 §6.1 口径 1 数字起首定义，实测数载此）；`grep -n 'rec("8c'`/`rec("8d'`/`_drive8d`/`_te_sm_compare_gate` 零命中，`rec("8[abe]` 仍 3 处 |
| `tests/selftest_comfy_split_parity.py` | **78 passed, 0 failed**（exit 0） | 滚钉后 P1 钉全绿 |
| `tests/selftest_termdom_rename.py` | **233 passed, 0 failed**（exit 0） | 滚钉后全绿（滚前 5 红全收敛于 `run_generic_tsplit` 钉族，与本次写面一一对应） |
| `tests/selftest_scalar_return.py` | **30 checks, 30 green, 0 red, 4 gated**（exit 0） | |
| `tests/selftest_pre_submit_calibration.py` | **51 passed, 0 failed**（exit 0） | |
| `tests/selftest_resident_admission.py` | **30 passed, 0 failed**（exit 0） | |
| `tests/selftest_media_profile.py` | **30 checks, 28 green, 2 red**（exit 1） | 基线红：A4a（wiring_defects 得 `['C4']`）与 A5b（structure_signature 不等）均纯 `split_rules.py` 面；用 `git show HEAD:...` 只读导出 HEAD 版 `split_rules.py` 复算，两断言在 HEAD 逐字同红（`['C4']` / sig 不等），工作树与 HEAD 读数一致，本票零引入（`split_rules.py` 零改） |

`python -m py_compile`：`split_gateway.py`、`selftest_te_sm_adapt_v2.py`、`selftest_comfy_split_parity.py`、`selftest_termdom_rename.py` 全部通过。

## 四、grep 自证输出摘要

- `gateway/plugins/comfy_split/split_gateway.py` 内 `_te_sm_rerun` / `_te_sm_compare_gate` / `_TE_SM_RERUN_DONE` / `allow_rerun` / `sm=_d_sm` / `sm=_rerun_sm` / `te-sm-adapt compare`：**零命中**（grep exit 1）。
- `_aux_pick(` 带 `sm=` 实参调用：**零命中**（唯一 `sm=` 命中为函数定义行 `def _aux_pick(seg, preferred=None, sm=None)` :2229 与 `_aux_candidates(seg, sm=sm)` 内部转发 :2244；执行面调用点 :2375/:3855/:4132/:4241 全部无 `sm=`）。
- 观测函数 `_te_sm_observe` 函数体：零 `raise`、零递归（无 `run_generic_tsplit` 调用）、零 `os.remove`、零写 `job`/`dg`/`cond_dst`/`emb_names`（仅只读 `_host_sm` + `_read_te_sm`）；观测调用现位 :4021-4022 位于 `rewrite_arch_suffix` :4018 与 `_gauge_pre` :4034 之间，`_submit` 前无 `return` 拦路。
- 自测册：`rec("8c`/`rec("8d`/`_drive8d`/`_te_sm_compare_gate`/`_te_sm_rerun` **零命中**；`rec("8[abe]` 仍 3 处（8a/8b/8e）。

## 五、停手声明

施工完成，停手。独立验收由 QA 席另席复跑；8080 换件重启与 A-5 真机复跑（命中判据：2a89 直投、1101 节点 15 字面量 `seconds=31.28`、T 腿零提交、ffprobe duration ≈31.28 s；未命中判据：legs=[["T",2001],["D",1101],["B",3001]] 顺序、零 120 s 等待）另票。
