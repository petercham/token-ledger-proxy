# QA 独立验收 · TK-DEF-CONDCACHE-WRITEBACK-DECPLUE-20261226-1（修订 1）

- 席位：QA 席 condcache-writeback-decouple-verify（节点 4 独立验收）
- 日期：2026-12-26
- 验收对象：
  - 施工票（修订 1）：`.collab/tickets/TK-DEF-CONDCACHE-WRITEBACK-DECPLUE-20261226-1-writeback-decouple-修订1.md`（235 行）
  - 施工回流：`.collab/returns/engineer/TK-DEF-CONDCACHE-WRITEBACK-DECPLUE-20261226-1-eng-return.md`（首行「施工完成：搬运回填 + 写回解耦 + D 腿前置门 + 归因落盘镜像，D1–D4 全绿」）
  - 工作树未提交 diff（HEAD `f12fcf3`）：`gateway/plugins/comfy_split/split_gateway.py` + 新增 `tests/selftest_condcache_writeback_decouple.py`（448 行）+ 两册钉滚更
- 验收纪律：只读验收，独立现读现跑、未转述施工回流口径；未改任何代码与测试、未杀进程、未向 8080/1101/2001/3001 提交、未做 git stage/commit/push。

## 结论

**通过可部署，必补 0**。五项验收要点全部独立坐实：diff 边界与零改面（AST 函数体比对）、控制流逐行核、落盘镜像、六册测试独立复跑全绿、三枚钉现算新值吻合。真机判据（§③-5：2a89 复跑索引出现 + 命中侧 T 腿零提交）属部署后另验，本轮不做、不构成本轮未闭合项。

## 一、diff 边界与零改面（独立现算）

`git diff --stat`（相对 HEAD）：`split_gateway.py` +101/−17、`tests/selftest_comfy_split_parity.py` 14 行、`tests/selftest_termdom_rename.py` 33 行；新增未跟踪 `tests/selftest_condcache_writeback_decouple.py`（448 行）。`git diff -U0` hunk 边界恰为：新增 helper（:3634–3650）、搬运段（:3952–4009）、写回入口（:4020–4022）、归因落盘镜像（:4030–4054）、`elif` 兜底 + D 腿前置门（:4069–4077）。`split_rules.py` / `data/` / `plugin_declaration.json` 零 diff（`git status` 无命中）。

AST 函数体逐字比对（HEAD vs 工作树，`ast.get_source_segment`）：`cond_cache_store` / `cond_cache_lookup` / `_condcache_sweep_locked` / `_stamp_te_sm` / `_read_te_sm` / `_te_sm_observe` / `run_generic_ab` / `_condcache_presweep_presubmit` 全部 IDENTICAL（长度一致）；新增函数仅 `_writeback_attribution`，零删除函数。`run_generic_tsplit` 前 174 行（命中侧分叉① + 预清理腿）逐行相同，首处差异在搬运循环注释（:3952）。施工席「IDENTICAL」自报独立复核成立。

## 二、控制流逐行核（现读 :3952–4077）

- 搬运段逐枚独立：`transport_missing = []` 循环外；`_00001_` 缺位且 `cfp` 在位时同 `base` 的 `_00002_` 恰一点验（`os.path.isfile` 一次），命中即回填 + `transport backfilled` 归因行；两枚均缺或 `cfp` 为空缺位 → 记缺位集 + `transport missing` 归因行 + `continue`；`copyfile` `OSError` → 记缺位集 + `transport copy failed` 归因行 + `continue`。全文件 `_00003_` 仅 1 处（禁探测注释），搬运函数内无 `listdir`/`glob`，`_00002_` 恰 5 处引用（路径构造 + 归因行 ×2 + 注释）。两处原 `return run_generic_ab` 已删。
- 写回入口 :4022 `if cfp and emb_names:` 解耦于搬运成功（含部分回填即尝试）；段内 `keep_map`/`total_b`/`if keep_map` store 调用/`scalars`/`sm` 传参/拒存清理臂逐字保留（diff hunk 仅入口行 + 归因行镜像化）。
- 全缺兜底 :4069–4072 `elif cfp and not emb_names: return run_generic_ab`；D 腿前置门 :4076–4077 `if set(emb_names) != set(refs): return run_generic_ab` 位于写回段之后、`job.phase = "D@D"` 之前、D 腿提交之前。
- 承接未提交归因行三行文本逐字保留：HEAD 基线不含此三行（承接票未提交改动并入本票），工作树三行字面各恰 1 处；本票仅将三行 `print` 改 `_attr` 变量承载后 `print(_attr, flush=True)` + `_writeback_attribution(_attr)`，stdout 面未删（全文件 `print(_attr, flush=True)` 与 `_writeback_attribution(_attr)` 各 7 处一一配对：搬运 4 + 写回 3）。

## 三、落盘镜像核（现读 :3634–3648）

`_writeback_attribution` 落于 `cond_cache_store` 定义体之后、`_condcache_presweep_presubmit` 之前；路径 `os.path.join(CONDCACHE_ROOT, "writeback-attribution.log")` 只读模块级 `CONDCACHE_ROOT`（代码行零 `env.work_dir()` 调用——两处 `env.work_dir()` 仅出现在 docstring 派生说明中）；open append + write + flush，`except Exception: pass` 静默不 raise。七处归因行各加镜像，未删 stdout 面。

## 四、测试独立复跑（宿主解释器 `C:/Work/ComfyUI-cu130/python/python.exe`）

| 册 | 独立复跑读数 | exit |
|---|---|---|
| `tests/selftest_condcache_writeback_decouple.py`（新增 D1–D4） | 14 checks, 14 green, 0 red | 0 |
| `tests/selftest_condcache_writeback.py`（既有四格） | 14 checks, 14 green, 0 red | 0 |
| `tests/selftest_scalar_return.py` | 30 checks, 30 green, 0 red, 4 gated | 0 |
| `tests/selftest_comfy_split_parity.py` | 78 passed, 0 failed | 0 |
| `tests/selftest_termdom_rename.py` | 233 passed, 0 failed | 0 |
| `tests/selftest_te_sm_adapt_v2.py` | 35 checks, 35 green, 0 red | 0 |

新册断言面抽查坐实：D1 scalar_return 变体 `_wait` 伪造 history `{"outputs": {"9121": {"scalar": [30.0]}, "9122": {"scalar": [2]}}}`、断言 store `scalars` 逐字等于 `{"15.seconds": 30.0, "15.batch_size": 2}`；D2 落盘断言读夹具 monkeypatch 的 `gw.CONDCACHE_ROOT` 下 log（:247）、写失败静默分支令 log 路径为目录断言零 raise 仍兜底；D4 非 scalar_return 合成图、 `_STUB_NAMES`（:128–134）不含 `cond_cache_scalars_lookup`。

## 五、钉滚更独立现算

| 钉 | 旧值（册内登记） | 新值（独立现算） | 核法 |
|---|---|---|---|
| parity `split_gateway.py` | `e35d4b81af0d027c8fd7dc9bfc2e6ce01d94455b` | `bf91843c165c78b0a6ebcc8d50d06789e573ee64`（raw 态 `9746b8afbc146004cb066efa0521ff67a14831f1`） | `git hash-object` 口径（CRLF→LF 归一）现算吻合 |
| termdom G-D6 tsplit body `_body3` | `a9205bfb65d9fef7607478551083b963a10d48788b092cf7492a58ad02a782de` | `aef164a819717a477aaac9c35814f64c4ec5856f3c0b6649949f01c26841eb09` | 册内 `_body3` 形制现算吻合 |
| termdom G-D6 cond-fork 区段 | `b126d93fd53a86fc77af3075da1d947452ec4f6d3b50b8d63643587d710b2249` | `dfddf957e4d465cb5d7d91aa543d2c7001854606de09e5381da270e1e40f9fdb` | `rev-CONDCACHE 分叉①` 至 `job.phase = "D@D"` 区段 sha256 现算吻合 |

仅滚受影响三枚；`split_rules.py` 等零改面钉零滚（diff 仅三枚钉值 + 登记注释）。注：承接基线中间态（writeback-only）旧值 `e35d4b81`/`a9205bfb`/`b126d93f` 系未提交态，QA 尝试由工作树逆剥 DECPLUE 增量重构复算时因注释剥离残差未完全对齐而未独立重现——该三旧值以册内承接登记注释为据，新值三枚已全部由 QA 独立现算吻合；此注不构成必补（新钉现算为验收真源）。

## 六、判定

**通过可部署，必补 0**。入链与部署（单杀 8080 换件 + §③-5 真机判据）由主理人 / 部署席另派，本轮 QA 不部署、不提交。
