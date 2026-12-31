# 独立复验入链回执（未参与施工·复验席 dangling-verify）

- 票 ID：`TK-DEFECT-H3-BUILD-DV-BASELINE-DANGLING-20261224-1`
- 席位：工程师席 `dangling-verify`（独立复验席，未参与本票施工）
- 性质：只复验 + git commit，零业务代码改动、零进程操作、未 push。

## 1. 范围核（现读）

- `git status --short`：tracked 改动恰 2 文件（其余全为与本票无关的既存 untracked 件）。
- `git diff --stat`：

```
 gateway/plugins/comfy_split/cond_split.py | 19 ++++++++--
 tests/selftest_comfy_split_parity.py      | 59 ++++++++++++++++++++++++++++++-
 2 files changed, 75 insertions(+), 3 deletions(-)
```

- `git diff` 全文核：
  - `cond_split.py` 仅 `build_dv` 内新增补回块（+17/-2）：判据＝producer 类 ∈ `VAE_REQUIRED_PRODUCERS` 且供给节点 ∈ `t_members` 且 `_edge_consumers(graph, src, 0)` 边数据驱动存在非 T 成员消费者 → `g[src] = _clone(graph)[src]` 双图留存；`build_t`／`_t_member_ids` 函数体零 diff；`VAE_REQUIRED_PRODUCERS`／`VAE_CONSUMED_CLASSES` 两表值零 diff；`vae_backfill_closure` 零动。
  - `tests/selftest_comfy_split_parity.py`：`cond_split.py` PINNED `7ad97257...`→`c2b52b9d...` 滚更（与 diff 新 blob `c2b52b9` 一致）+ 新增 P6 行为夹具格（DV 无悬空 + T vae 边保全 + 消费者全在 T 侧不补回臂）。
- 结论：无越界。

## 2. 独立复跑（宿主解释器 `C:/Work/ComfyUI-cu130/python/python.exe`）

- `tests/selftest_comfy_split_parity.py`：

```
  PASS P6 supply dual-retention: DV no dangling + T vae edge kept (behaviour fixture) P6_DUAL_OK

RESULT: 74 passed, 0 failed
```

- `tests/selftest_bridgecid_gateface.py`：

```
PASS  G-B4 零触恒等 x4 (_bridge_event/_conn_targets/_deliver/h_ws 整函数哈希＝开工轮现算自钉沿 O-4 诚实申报)

RESULT: 11 passed, 0 failed
```

- 抽查（verify 回执 §0 方法，内联 `-c` 零落盘：宿主解释器导入现码 `cond_split`／`split_rules`／`split_graphs`，`DV_STRIP = list(DECODE_SIDE)+['119','120','181','182']`，逐字模拟 strip 腿 `gone = DV_STRIP - vae_backfill_closure(...)` 摘除 + 清线）：

```
DV_STRIP: ['121', '122', '130', '950', '92', '119', '120', '181', '182']
video_minimax_h3_i2v.json pure: []
video_minimax_h3_i2v.json strip: []
video_minimax_h3_i2v_continuation.json pure: []
video_minimax_h3_i2v_continuation.json strip: []
video_minimax_h3_t2v.json pure: []
video_minimax_h3_t2v.json strip: []
```

i2v 两枚与 t2v 一枚 strip 腿后产物全 `[]`（纯产物亦 `[]`）。

## 3. 入链

- `git add` 3 文件：`gateway/plugins/comfy_split/cond_split.py`、`tests/selftest_comfy_split_parity.py`、`.collab/returns/engineer/RTN-TK-DEFECT-H3-BUILD-DV-BASELINE-DANGLING-20261224-1-v1.md`（untracked 回执 v1）。
- 未动：票件 `TK-DEFECT-H3-BUILD-DV-BASELINE-DANGLING-20261224-1-*.md` 与验证回执 `...-verify.md` 均为 untracked 且与本 commit 无关，未入链。
- commit：

```
[main 18e111a] 〔DEFECT〕H3 build_dv 基线悬空修复：供给节点双图留存（TK-DEFECT-H3-BUILD-DV-BASELINE-DANGLING-20261224-1）
 3 files changed, 126 insertions(+), 3 deletions(-)
 create mode 100644 .collab/returns/engineer/RTN-TK-DEFECT-H3-BUILD-DV-BASELINE-DANGLING-20261224-1-v1.md
```

- `git status -sb` 终态：`## main...origin/main [ahead 11]`，无 tracked 未提交改动，剩余均为既存 untracked 件。
- `git log --oneline -2`：

```
18e111a 〔DEFECT〕H3 build_dv 基线悬空修复：供给节点双图留存（TK-DEFECT-H3-BUILD-DV-BASELINE-DANGLING-20261224-1）
c2e1abd 〔TK-MAINT-COMFY-GATEWAY-RENAME〕文件名治理收尾：comfy_gateway.py→split_gateway.py 活引用全滚、PINNED 七钉现算、viewstat/extenum 先红补笔
```

未 push。
