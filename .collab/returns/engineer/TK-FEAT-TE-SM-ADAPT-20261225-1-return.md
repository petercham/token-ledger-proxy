# 施工回流件：TK-FEAT-TE-SM-ADAPT-20261225-1（v3）

- 席位：工程师席 te-sm-adapt-eng（执行权席位）
- 日期：2026-12-25
- 回流四型：**完成**（施工落盘＋自测全绿；既有三册中两册全绿、一册 2 红经基线对照定谳为宿主模板预存漂移，非本票引入；parity 1 红经基线对照定谳为工作区预存 `plugin_declaration.json` 漂移，非本票引入——详见 §三）
- 票体：`.collab/tickets/TK-FEAT-TE-SM-ADAPT-20261225-1-te-sm-adapt-v3.md`（12,292 B）
- 设计件：`.collab/design/TE-SM-ADAPT-DESIGN-20261225-v3.md`（28,074 B）
- 审计报告：`.collab/audit/TE-SM-ADAPT-V2-AUDIT-20261225.md`（C-1~C-6 已订正入 v3，施工与 v3 落字一致）
- 部署硬门：本票不含重启 8080 与生成任务提交（部署硬门，须用户确认）；未投宿主、未动配置。

## 一、改动文件清单与行号（现读核对，行号为施工后现值）

| 文件 | 改动 | 行号（现读） |
|---|---|---|
| `gateway/plugins/comfy_split/split_rules.py` | 新增 `AR_TE_CLASSES` 六枚闭集 | :130-141 |
| | `cond_split_info` 返回 `cond` 增 `ar_te`（closure 任一节点 class_type ∈ 闭集） | :1093-1104 |
| | `cond_stale` 对拍含 `ar_te`（缺位按 False 自愈） | :1118-1123 |
| `gateway/plugins/comfy_split/split_gateway.py` | 新增 `_host_row_sm`（宿主行 sm join 读数，`_host_sm` 行直读形） | :2226-2236 |
| | `_aux_candidates` / `_aux_pick` 加 `sm` 参（候选过滤＋preferred 复用校验，宿主行 sm 缺位排除） | :2238-2281 |
| | 新增 `_read_te_sm` / `_stamp_te_sm` / `_te_sm_declared_ok` / `_te_sm_compare_gate` | :3680-3808 |
| | `run_generic_tsplit` 加 `_te_sm_rerun` 参；`_ar_te` 判定＋T 段 `sm=D sm` 钉定与炸穿分支；命中侧适配重跑跳过 lookup；`_t_host_sm` 捕获 | :3791-3980 |
| | T 段 `except RuntimeError` / 搬运缺位臂条件分支（`ar_te`/重跑炸穿、非 `ar_te` 现行兜底） | :3904-3972 |
| | 搬运循环 `shutil.copyfile` 后每枚 `dst` 盖章（全部 ref 不分流，`_t_host_sm` 缺位不盖） | :3975-3982 |
| | 分叉② `cond_cache_store` 调用点全部配方一律传 `sm=_t_host_sm` | :3993-4002 |
| | D 段比对关调用插在 `rewrite_arch_suffix` 与 `_gauge_pre` 之间（`_gauge_pre` 前），哨兵返回防双提交 D 腿 | :4078-4088 |
| | `cond_cache_store` 加可选参 `sm=None` 写索引行（缺位不写键） | :3613-3657 |
| `tests/selftest_te_sm_adapt_v2.py` | **新增**自测册，§3.1 夹具 1-9 | 全文 619 行 |
| `tests/selftest_comfy_split_parity.py` | PINNED 钉现算滚更（split_rules / split_gateway） | :176-190、:781-798 |
| `tests/selftest_termdom_rename.py` | 函数体钉随滚：`cond_cache_store` / `run_generic_tsplit` / `cond_split_info` / `cond_stale` / cond-fork 区 | :2518-2525、:2561-2602、:3322-3328、:3427-3434、:3531-3564 |

**禁动面零触（diff 删除行核对）**：`run_split` 分叉、`run_generic_ab` 兜底语义、`_ab_leg_b`/`_ab_pre_b_reclaim`、`_run_h3_three_leg`、scalar_return 锚点①②③、`_host_sm`、`_pre_submit_calibrate`、毒清单 `CONDCACHE_POISON_FP`、`cond_fingerprint` 本体、`rewrite_arch_suffix`、`shape_cross_leg`、`derive`、`UNSAVABLE_OPTION_PRODUCERS`——`git diff HEAD` 删除行仅限本票写面（`_aux_candidates`/`_aux_pick`/`cond_cache_store`/`run_generic_tsplit` 调用点签名与命中行），禁动面函数体逐字未动。

**设计要点落字**：比对关适配重跑以 `_te_sm_rerun` 递归复用 `run_generic_tsplit` 未命中路段体（apply_cond_t、探针注入、提交/等待/搬运/盖章＋缓存写入 sm 覆写）；递归调用在 D 段前复经比对关（`allow_rerun=False`）复读，仍不等/缺失 → raise 炸穿；递归走完全程返回 `_TE_SM_RERUN_DONE` 哨兵，外层直接返回禁止重复提交 D 腿。比对关只读 `cond_dst` 头部声明，索引行 `sm` 仅观测面（只写不读）。

## 二、§3.1 夹具 1-9 逐条读数

新自测册 `tests/selftest_te_sm_adapt_v2.py`：**28 checks, 28 green, 0 red**（宿主解释器 `C:/Work/ComfyUI-cu130/python/python.exe -B`）。

| 夹具 | 判据 | 读数 |
|---|---|---|
| 1a-1d | 盖章实测可读：读回全等、张量段逐位不变、头长重算、其余键值逐字保留、覆写 | PASS ×4 |
| 2a-2d | 读声明缺失：未盖章/截断/坏 JSON/缺位 → None 不 raise | PASS ×4 |
| 3a | 比对关直通：声明全等 D sm → 零重跑、T 腿提交 1 次、D 腿提交 | PASS |
| 4a-4b | 比对不等触发适配重跑：`sm=D sm` 的 `_aux_pick` 调用在位、T 腿提交 2 次（漏网＋重跑）、D 恰 1 次、零 `run_generic_ab` | PASS ×2 |
| 5a | 炸穿：重跑无同 sm 候选 → raise、零 D 腿提交、零 `run_generic_ab` | PASS |
| 6a | 确定性 TE 声明 ≠ D sm → 直通零重跑（T 腿恰 1 次）＋D 腿提交 | PASS |
| 7a | AR_TE 声明缺失 → 先重跑 1 次，盖章全等后 D 腿提交 | PASS |
| 8a-8c | 缓存命中并入比对关：索引行 sm 全部配方一律写、缺位不写键、命中侧异 sm 保温件 → 比对关适配重跑（T 腿重跑＋D 腿提交） | PASS ×3 |
| 9a-9k | 预防层回归：闭集六枚、ar_te 判定、cond_stale 自愈/防抖动、sm 过滤、preferred 校验、缺位不钉死、无同 sm 候选炸穿 | PASS ×11 |

## 三、§3.2 既有册复跑读数

| 册 | 读数 | 说明 |
|---|---|---|
| `selftest_termdom_rename.py` | **233 passed, 0 failed** | 函数体钉随滚后全绿 |
| `selftest_scalar_return.py` | **30 checks, 30 green, 0 red, 4 gated** | gated 为既有删闸后集成区（环境变量未启用，非本票面） |
| `selftest_media_profile.py` | 30 checks, 28 green, **2 red** | **预存红，非本票引入**：基线 HEAD（`git stash` 撤本票全部改动后复跑）同为 28/2——A4a music3 现读模板 codes=['C4']（宿主 `workflows.local` music3 模板已更新为标量连线形制）、A5b `structure_signature` 276c925f3487d03e vs a000e196c34973b0（同模板漂移） |
| `selftest_comfy_split_parity.py` | 78 passed, 0 failed（撤预存漂移文件后） | **1 红为预存漂移**：`plugin_declaration.json` 工作区预存改动（git status 在本票施工前即 M，与本票写域无关）；`git stash` 该文件后 parity 78/78 全绿。PINNED 两钉现算滚更后两钉均 PASS |

**parity 钉现算前后值**：

- `split_rules.py`：`adb5c2dac44d50a82b191b9d2c8c702d32293bd1` → **`2faab870e467fb7640ce69fb918af23250a43f66`**（raw/norm 双态一致）
- `split_gateway.py`：`0a5a9f9d0e4143c0364f1e4bc1cc1e99f5cd10b3` → **`7048b6f5a6d7ce04540c35ebbcf82d2acbdd83b8`**（LF 归一态；raw 态 `946173b353ec2e2c86fba2be0a359ad7839c9723`，双态并收先例）

## 四、回执

- 回流件路径：`.collab/returns/engineer/TK-FEAT-TE-SM-ADAPT-20261225-1-return.md`
- 改动文件清单：`gateway/plugins/comfy_split/split_rules.py`（88,066 B）、`gateway/plugins/comfy_split/split_gateway.py`（452,584 B）、`tests/selftest_te_sm_adapt_v2.py`（29,386 B，新）、`tests/selftest_comfy_split_parity.py`、`tests/selftest_termdom_rename.py`
- 自测册通过数：**28/28**；既有三册：termdom **233/233**、scalar_return **30/30**、media_profile **28/30**（2 红预存宿主模板漂移，基线对照定谳）
- parity 钉滚更明细：见 §三（两钉前后值）
- 工作区停在施工态，未 commit / 未 push（待 QA 验收后主理人入链）
