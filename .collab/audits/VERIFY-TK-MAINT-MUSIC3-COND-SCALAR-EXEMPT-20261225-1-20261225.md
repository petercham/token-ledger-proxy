# QA 独立验收：TK-MAINT-MUSIC3-COND-SCALAR-EXEMPT-20261225-1（music3 cond 共享扫描标量边豁免）

- 验收席：music-cond-exempt-verify（独立验收席）
- 日期：2026-12-25
- 依据件（Bash 自验字节数）：票 `.collab/tickets/TK-MAINT-MUSIC3-COND-SCALAR-EXEMPT-20261225-1.md` 8,906 B ✓；设计 `.collab/architect/设计-music3-cond共享扫描标量边豁免-20261225.md` 24,359 B ✓；回流件 `.collab/returns/engineer/RTN-TK-MAINT-MUSIC3-COND-SCALAR-EXEMPT-20261225-1.md` 5,848 B ✓；审计件 19,152 B ✓ + 复核放行件 6,044 B ✓
- 纪律：零改动代码、零重启、零提交；基线同红比对用 HEAD 整包离线复跑（`.scratch/mp-baseline-check`），工作树零改动，比对后已清理临时目录。
- 复跑解释器：`C:/Work/ComfyUI-cu130/python/python.exe`，仓根执行。

## 总裁定：**通过（PASS）——可入链**

逐项 12 项全 PASS，必补 **0 枚**。独立复跑读数与回流件逐值一致；2 红 A4a/A5b 已独立坐实为基线同红（HEAD 整包离线复跑 24 checks / 22 green / 2 red，detail 逐字相同），非本票引入。部署硬门（8080 重启）与真机验证属独立部署/验证票，本验收不含。

## 逐项验收

### 1. 改动范围 —— PASS

`git diff --stat` 现读：恰 4 文件，112 insertions / 2 deletions——

| 文件 | diff 读数 |
|---|---|
| `gateway/plugins/comfy_split/split_rules.py` | +30 纯新增（新函数 25 行 + 两插入点 2 行 + 注释） |
| `tests/selftest_media_profile.py` | +71（`_cond_exempt_graph` + `a3_cond_exempt` 六格 + main 挂入） |
| `tests/selftest_comfy_split_parity.py` | 钉滚更 1 枚（+注释） |
| `tests/selftest_termdom_rename.py` | 钉滚更 1 枚（+注释） |

逐行核 split_rules diff：只新增 `_is_scalar_shape_edge`（:981-1004）与两插入点（:1056-1057、:1074-1075）。`derive` 顺序、`shape_cross_leg`、`cond_stale`、`resolve_recipe`、`media_profile` 登记表本体零改（diff 全文仅 30 行新增，无任何修改/删除行）；`split_gateway.py` 不在 `git diff --name-only` 中（blob sha1 与 HEAD 恒等，见 §8）——`run_split` 分叉、`run_generic_ab`、`_aux_pick`、`apply_cond_d`/`_rewrite_scalar_edges` 本体零改。零新文件（P0 闭集零变）。

### 2. 判据三要素复核 —— PASS

现读 `_is_scalar_shape_edge`（:981-1004）逐要素对位票 §二-1：

1. **源侧**：`media_profile.TE_SCALAR_OUTPUTS.get(源 class_type) != oi` → False。登记索引恰等 `oi`，非标量输出不豁免。
2. **消费侧**：`profile_entry(消费 class_type)` 非 None、`medium` 非 None、`not self_contained`，且 `key ∈ list(shape_params) + [media_profile.BATCH_KEY]`。
3. **D 侧保留面**：`return str(dst) in d_side`（直传形参）。

纯判定：仅 `g.get` 读、零 mutation、零读参数值、零 IO；全程只查剖面表/键集真源，无类名后缀特判、无硬编码节点 id/类名（"13"/"15" 仅见于函数 docstring 票号引用语境，判定代码零字面量）。

### 3. 插入点复核 —— PASS

- **第一扫描**（:1056-1057）：`bridge_edges` 豁免后、`if nid in src_set` 截断前，`continue`——位置精确。
- **第二扫描**（:1074-1075）：`return None` 前，以 `_k` 键值直传 `key` 形参（`_is_scalar_shape_edge(g, nid, d, _k, _oi, d_side)`）——与票 §二-3 钉死形制一致。
- 两扫描共用 `:1046` 已算 `d_side = ancestors(g, s) | {s}`，函数内零重算。

### 4. tests/selftest_media_profile.py 独立复跑 —— PASS（28/30，2 基线同红）

宿主解释器现跑：**30 checks，28 green，2 red，exit 1**。

- **新增 A3i–A3n 六格全绿**：A3i 夹具 1（cond 非 None + closure 含 13 + `scalar_return` + edges 含 `15.seconds←13:1`）、A3j 夹具 4（carve 含 13）、A3k 夹具 6（`wiring_defects == ["C4"]`）、A3l 夹具 2（字面量 → cond 非 None + `same_leg` + `edges:[]`）、A3m 夹具 3 双负向、A3n 夹具 5（`cond_stale` 旧配方 True + `resolve_recipe` 隔离复跑 cond 在位 + `scalar_return`）。夹具 5 的 `resolve_recipe` 在 main() `GATEWAY_WORK` setdefault 隔离下执行，取 `store` 返回值——放行读数与回流一致。
- **夹具 7 / A3e 预期保留**：`cond=None` + `same_leg` + `edges:[]` 复跑 PASS，预期未改（diff 中 A3e 段零触）。
- **A4a/A5b 基线同红独立坐实**：HEAD 整包离线复跑（`git show HEAD:` 导出 4 件至 `.scratch/mp-baseline-check`，工作树零改动）得 **24 checks，22 green，2 red，exit 1**；A4a detail `why=ok codes=['C4']`、A5b detail `276c925f3487d03e vs a000e196c34973b0` 与工作树逐字相同。宿主 workflows.local 模板漂移（现读模板 15.seconds 已连线 [13,1]），本票零触 A4a/A5b 判据面——工作树相对基线仅新增 6 格全绿、零新增红。

### 5. tests/selftest_scalar_return.py 独立复跑 —— PASS

- 默认态：**30 checks，30 green，0 red，4 gated，exit 0**。
- 启用态 `SCALAR_RETURN_GATE_REMOVED=1`：**34 checks，34 green，0 red，0 gated，exit 0**。

### 6. tests/selftest_comfy_split_parity.py 独立复跑 + 钉现算 —— PASS

- 复跑：**78 passed，0 failed，exit 0**。
- `split_rules.py` 钉现算（git blob sha1，LF 归一）：工作树 `adb5c2dac44d50a82b191b9d2c8c702d32293bd1` = 册内新钉 ✓；HEAD `ba45ce6ed9c004656432b57b5cc2f1933db87806` = 旧钉 ✓。
- `split_gateway.py` blob sha1 `0a5a9f9d0e4143c0364f1e4bc1cc1e99f5cd10b3` 与 HEAD 恒等，钉未变 ✓。`media_profile.py` blob `8138723f…` 与 HEAD 恒等 ✓。

### 7. tests/selftest_termdom_rename.py 独立复跑 + 钉现算 —— PASS

- 复跑：**233 passed，0 failed，exit 0**。
- `_body3` 形制现算：`cond_split_info` 函数体 sha256 `75ab6ad0b05d1e8d72090ba74ce3ec21191a2da22e2423db6012589263988914` = 册内新钉 ✓；新纯函数 `_is_scalar_shape_edge` 体 sha256 `88ce8e47084a08dd811db3517de84df62837f7205794910d83e061ffbc4e2055`（独立成体、不入钉）✓。

### 8. 炸穿律边界抽查 —— PASS

- A3m 双负向独立复算全绿：①`15.seconds ← [13, 0]`（输出索引不命中 `TE_SCALAR_OUTPUTS`）→ `cond=None` 截断不变；②标量边喂 B 段节点 21（∉ d_side）→ `cond=None` 截断不变。
- 既有 A3d/A3f（shape 连线源 ∉ 图内 → `ShapeHardFail(shape_unreachable)`）两轮复跑（工作树 + HEAD 基线）均绿；scalar_return 启用态 G2/G4 34 绿复跑绿——零 D 腿提交、零 passthrough、零近似字面量兜底。

### 9. 零触核查 —— PASS

`git diff --name-only` 恰 4 文件；`media_profile.py`、`split_gateway.py`、`cond_split.py` 等不动面文件 blob 与 HEAD 恒等；A6a/A6b/A6d 边界零触格复跑绿。

## 独立复跑读数汇总

| 册 | 读数 | 退出码 |
|---|---|---|
| tests/selftest_media_profile.py（工作树） | 30 checks，28 green，2 red（A4a/A5b 基线同红） | 1（基线同码） |
| tests/selftest_media_profile.py（HEAD 基线整包离线） | 24 checks，22 green，2 red（同格同 detail） | 1 |
| tests/selftest_scalar_return.py（默认） | 30 green + 4 gated | 0 |
| tests/selftest_scalar_return.py（`SCALAR_RETURN_GATE_REMOVED=1`） | 34 green，0 gated | 0 |
| tests/selftest_comfy_split_parity.py | 78 passed | 0 |
| tests/selftest_termdom_rename.py | 233 passed | 0 |

## 结论

**验收通过（PASS），必补 0 枚，可入链。** 部署硬门（8080 重启须独立部署票 + 用户确认）与真机验证另派席位，本验收不含、不阻断入链。
