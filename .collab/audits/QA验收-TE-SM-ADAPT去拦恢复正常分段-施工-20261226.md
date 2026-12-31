# QA 验收结论：TK-FEAT-TE-SM-ADAPT-UNBLOCK-20261226-1 去拦恢复正常分段（施工）

- 验收席：QA te-sm-unblock-verify（独立验收，只验不改：零改代码、零提交请求、零重启/杀进程、零 `/free`、零 git 写操作）
- 日期：2026-12-26
- 输入件验盘：施工回流 10,288 B md5 `48161e3fed68173169de710dbce93520`；修订 2 设计 45,962 B md5 `a407f402dc99f061bba0484e88896ae7`；修订 2 票 14,828 B md5 `73383fabcf85a44f340e0966ccfc0bce`；复审结论 10,046 B md5 `c768d66cdcbb48d3d46122f177c71617` ——四件 md5/字节数与派发面逐字一致。HEAD=`fa7227b`。
- 宿主解释器：`C:/Work/ComfyUI-cu130/python/python.exe`（Python 3.13.11），各册独立复跑，未复用施工席读数。

## 总判词：通过可部署

本票施工代码面全部验收面通过：去拦形制落实、六册独立复跑全绿、钉面独立现算逐字一致、media_profile 两红独立证为 HEAD 基线红、写域边界清晰。**单杀 8080 换件与 A-5 真机复跑不在本验收范围**，须另票执行；验收通过前本席未换件、未提交任何请求。

## 一、代码抽查（现读 `gateway/plugins/comfy_split/split_gateway.py`）

| 验收点 | 独立核查结果 |
|---|---|
| `_te_sm_observe` 函数体（:3728-3758） | 零 `raise`、零递归（无 `run_generic_tsplit` 调用）、零 `os.remove`、零写 `job`/`dg`/`cond_dst`/`emb_names`；仅只读 `_host_sm` + `_read_te_sm`。四支归因行：`observe skip`（D sm 缺位）、`observe:` 全等、`observe missing:` 全缺失、`observe drift:` 不等。 |
| 观测调用现位 | :4021-4022，位于 `rewrite_arch_suffix`（:4018）之后、`_gauge_pre`（:4034）之前，`_submit` 前无 `return` 拦路；返回值不消费，恒续行 D 段。零移位坐实。 |
| T 安置无 sm 钉定 | `if not cache_hit:` 内统一 `aux = _aux_pick("T")`（:3854）；`_ar_te`/`_rerun_sm`/`_d_sm` 计算与 `sm=_d_sm` 钉定分支删除。 |
| 退役名全仓零命中 | `gateway/` 域 grep `_te_sm_rerun`/`_te_sm_compare_gate`/`_TE_SM_RERUN_DONE`/`allow_rerun` 零命中；`tests/` 仅 parity/termdom 两册注释登记串（滚钉史注释，非代码引用）。 |
| `_aux_pick(..., sm=)` 零命中 | 全文件 `_aux_pick(` 调用点：:2375 `_aux_pick("V")`、:3854 `_aux_pick("T")`、:4131 `_aux_pick("T")`、:4240 `_aux_pick("V", preferred=aux)`；唯一 `sm=` 命中为函数定义行与 `_aux_candidates` 内部转发。 |
| 三臂兜底与 `fa7227b` 前一致 | `return run_generic_ab` 全文件计数：fa7227b 前 10 ＝ fa7227b 10 ＝ 现行 10。`run_generic_tsplit` 函数体逐行 diff（fa7227b 前 vs 现行）仅 39 行变动：全部为注释、签名去 `_te_sm_rerun`、命中侧 `hit` 条件复原、T 安置复原、异常臂 `raise` 删除复原、`_t_host_sm` 盖章/索引行 `sm` 写入、观测调用；无一条可执行行被删。 |
| 盖章/读声明在位 | `_stamp_te_sm`（:3672）、`_read_te_sm`（:3646）函数体在位；搬运循环盖章 `if _t_host_sm is not None: _stamp_te_sm(...)` 与分叉② `sm=_t_host_sm` 索引行写入在位。 |
| `split_rules.py` 零改 | `git diff HEAD -- gateway/plugins/comfy_split/split_rules.py` 为 0 字节；工作树与 HEAD 字节仅 CRLF 行尾差（LF 归一后逐字相同，CRLF 1507 行 vs HEAD 0 行）。 |

## 二、自测册独立复跑（宿主解释器实跑）

`tests/selftest_te_sm_adapt_v2.py` → **35 checks, 35 green, 0 red（exit 0）**。夹具核对：口径 1 计数 24（与施工席实测一致）；夹具 3 异 sm 直通断言在位；`rec("8c`/`rec("8d`/`_drive8d`/`_te_sm_compare_gate`/`_te_sm_rerun` 零命中，`rec("8[abe]` 恰 3 处（8a/8b/8e）；4/5/7 夹具调用行不在位；N1a-N5c 全部 PASS（含未命中异 sm 直投顺序、命中直投观测 `observe missing`、搬运缺位/T submit RuntimeError 兜底、sm 实参归零、甲形观测零副作用）。

## 三、回归册独立复跑

| 册 | 独立复跑结果 |
|---|---|
| `tests/selftest_comfy_split_parity.py` | **78 passed, 0 failed（exit 0）** |
| `tests/selftest_termdom_rename.py` | **233 passed, 0 failed（exit 0）** |
| `tests/selftest_scalar_return.py` | **30 checks, 30 green, 0 red, 4 gated（exit 0）** |
| `tests/selftest_pre_submit_calibration.py` | **51 passed, 0 failed（exit 0）** |
| `tests/selftest_resident_admission.py` | **30 passed, 0 failed（exit 0）** |

## 四、钉面独立复算（git blob sha1，LF 归一）

| 钉 | 独立现算 | 册内值 | 结论 |
|---|---|---|---|
| parity `split_gateway.py` | `9a316627a614dfa6a7d3764dab5ac70d3c3560af` | 同值 | 逐字一致（旧值 `7296f312…` 已滚） |
| parity `split_rules.py` | `2faab870e467fb7640ce69fb918af23250a43f66` | 同值 | 零滚坐实 |
| termdom G-D6 tsplit body（`_body3` sha256） | `bb3347fe8048a0e2470564078b9a35e221d2a048addfbbde6088bbf94625788d` | 同值 | 逐字一致 |
| termdom G-D6 cond-fork 区段（分叉① 锚点至 `job.phase = "D@D"`） | `de5f01dba90fcb10bbf1a3300c3c44c443763d09a36cd42bd5625bcf49da5d6b` | 同值 | 逐字一致 |

无无故滚钉：parity 册另滚四枚钉（`env.py`/`safety_lines.py`/`gateway_safety_lines.yaml`/`plugin_declaration.py`）经独立现算逐字一致，且注释登记归属为既有未提交脏面（DATA-SEMANTIC-SPLIT、VRAM-ADMISSION-RETIRE），非本票写面；termdom 册非钉值改动仅 `.work/` 路径随 DATA-SEMANTIC-SPLIT 既有脏面。`zero_pins` 65 枚禁动钉中不含 tsplit，233 全绿即禁动面零扰动直证。

## 五、media_profile 红点归因（独立复算，非施工席自报）

独立复跑 `tests/selftest_media_profile.py` → **30 checks, 28 green, 2 red（exit 1）**：A4a `codes=['C4']`、A5b 签名 `276c925f3487d03e vs a000e196c34973b0` 不等。

独立证基线红：导出 `git show HEAD:gateway/plugins/comfy_split/split_rules.py`（＋HEAD 版 `media_profile.py`/`env.py`）至 `.scratch/verify-head-split_rules/` 只读复算 A4a/A5b 判据，HEAD 版读数与工作树版逐字相同（A4a `codes=['C4']`；A5b 同两枚签名、不等）。`split_rules.py` 工作树与 HEAD 仅 CRLF 行尾差，故两红纯属 HEAD 基线、本票零引入。

## 六、写域边界

`git diff --stat HEAD` 工作树共 13 件 M。按 hunk 归类核对 `split_gateway.py`：本票写面仅 3714-4014 区段（`_te_sm_declared_ok` docstring、`_te_sm_compare_gate`→`_te_sm_observe`、`run_generic_tsplit` 去拦各臂）；其余 hunk（431/1510/1535/1783/1809/1832/1901/4580/4700/6253-6577）属既有未提交脏面（VRAM 退役、data 语义分家、准入校准等），本票未混改其代码行。`tests/selftest_te_sm_adapt_v2.py` 为本票自测册；parity/termdom 册改动仅钉值滚更＋注释登记（＋既有脏面随滚钉）。`split_rules.py` 零改。`py_compile` 四件通过。

## 必补

**0 枚。** 验收通过可部署；换件重启与 A-5 真机复跑另票执行。

## 停手声明

本席只读验收，未改代码、未提交请求、未重启/杀进程、未执行 `/free`、未做 git 写操作。验收临时工件（`.scratch/verify-*`）已清理。
