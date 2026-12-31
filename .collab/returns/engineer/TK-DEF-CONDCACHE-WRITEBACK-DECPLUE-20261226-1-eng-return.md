# 完工回流件 · TK-DEF-CONDCACHE-WRITEBACK-DECPLUE-20261226-1（修订 1）

**结论首行：施工完成：搬运回填 + 写回解耦 + D 腿前置门 + 归因落盘镜像，D1–D4 全绿。**

- 席位：工程师席 condcache-writeback-decouple-eng
- 日期：2026-12-26
- 施工票（唯一有效版）：`.collab/tickets/TK-DEF-CONDCACHE-WRITEBACK-DECPLUE-20261226-1-writeback-decouple-修订1.md`（235 行，md5 `ea305c283d2cc1261a61fcae619e4949`，全文已读）
- 设计（修订 1）：`.collab/architect/设计-CONDCACHE-WRITEBACK-DECPLUE-20261226-修订1.md`（434 行，md5 `0adbcde0d3a84950680811b6d16c1506`，全文已读）
- 复审通过件：`.collab/audits/QA复审-CONDCACHE-WRITEBACK-DECPLUE-修订1-20261226.md`，结论「通过可施工，必补 0」
- 承接基线：TK-DEF-CONDCACHE-WRITEBACK-20261226-1 未提交改动（写回归因行 + 四格测试 + 三钉）同批保留、未回退重做；归因行文本逐字保留，只加落盘镜像。
- 纪律：零进程操作、零向 8080/1101/2001/3001 提交 prompt、零 `/free`、零 `/interrupt`、未 git stage/commit/push；不部署，换件与真机判据（2a89 复跑索引出现 → 命中侧 T 腿零提交、legs 仅 `[["D",1101],["B",3001]]`）由后续部署席另派。

## 一、改动行级清单（新行号基准＝改后工作树）

### 1. `gateway/plugins/comfy_split/split_gateway.py`（+84 行 / −17 行）

| 改动 | 旧行号 | 新行号 | 内容 |
|---|---|---|---|
| 新增 `_writeback_attribution(line)` helper | — | :3634–3650 | 落于 `cond_cache_store` 定义体（:3576 起，至 :3631）之后、`_condcache_presweep_presubmit` 之前；路径 `os.path.join(CONDCACHE_ROOT, "writeback-attribution.log")`，helper 内部只读模块级 `CONDCACHE_ROOT` 一处（禁另读 `env.work_dir()`）；open append/flush/close，写失败 `except Exception: pass` 静默不 raise |
| 搬运段逐枚独立化 | :3935–3964 | :3955–4009 | 循环外新增 `transport_missing = []`；`_00001_` 缺位且 `cfp` 在位时同 `base` 前缀 `_00002_` 恰一点验回填（`os.path.isfile` 一次，无 `os.listdir`/`glob`，无 `_00003_` 探测）；命中落 `transport backfilled @<key> <base>_00002_`；两枚均缺落 `transport missing @<key> <base> (presumed _00001_/_00002_ both absent)` 并 `continue`；`cfp` 为空（tag 路）只点 `_00001_`，缺位记缺位集 + 同形归因行 + `continue`；`copyfile` `OSError` 同形记缺位集 + `transport copy failed @<key> <basename(src)>` 归因行 + `continue`；两处原 `return run_generic_ab` 删除。`emb` 命名、`cond_src`/`cond_dst`/`emb_names` 追记、`_stamp_te_sm` 盖章逐字保留 |
| 写回段入口解耦 | :3969 | :4022 | `if cfp:` → `if cfp and emb_names:`（含部分回填即尝试）；段内 `keep_map`/`total_b` 累加、`store` 调用条件 `if keep_map`、`scalars`/`sm` 传参、拒存清理臂逐字零改 |
| 写回归因行落盘镜像 | :3977–3992 | :4030–4054 | 承接票三行 `print`（`copy failed` / `skipped: keep_map empty` / `partial: keep_map=n/m`）文本逐字保留，改 `_attr` 变量承载后 `print(_attr, flush=True)` + `_writeback_attribution(_attr)`；stdout 打印未替换 |
| 全缺兜底 | — | :4069–4073 | 新增 `elif cfp and not emb_names: return run_generic_ab(job, recipe, lane)` |
| D 腿前置门 | — | :4074–4077 | 新增于写回段后、`job.phase = "D@D"`（:4079）前：`if set(emb_names) != set(refs): return run_generic_ab(job, recipe, lane)` |

### 2. `tests/selftest_condcache_writeback_decouple.py`（新增，448 行，未跟踪）

D1–D4 四格（共 14 checks），夹具口径同 `tests/selftest_condcache_writeback.py`（`GATEWAY_WORK`/`COMFY_ROOT` 指系统 temp，monkeypatch 执行腿 I/O 面与缓存门面，`split_rules.cond_fingerprint` 固定 `CFP`，try/finally 恢复原函数，零仓内落盘、零活体提交）：
- **D1 回填后写回**：预置 `_00002_` 两枚（`_00001_` 缺位）、`cond_cache_lookup` 桩返 `None`；断言回填归因行两枚在位、store 恰 1 次且键集含 `positive`/`negative`、任务面续行（T+D 各 1 次 `_submit`、零 `run_generic_ab`）、落盘镜像读夹具 `gw.CONDCACHE_ROOT` 下 log 在位；scalar_return 变体镜像 `tests/selftest_scalar_return.py` `_scalar_return_recipe`（双边连线）与 `_wait` 伪造 history `{"outputs": {"9121": {"scalar": [30.0]}, "9122": {"scalar": [2]}}}`，断言 store 恰 1 次且 `scalars` 逐字等于 `{"15.seconds": 30.0, "15.batch_size": 2}`。
- **D2 无既存件兜底**：`_00001_` 与 `_00002_` 均缺位；断言 `run_generic_ab` 恰 1 次、零 `store`、零 D 腿 `_submit`；落盘断言读夹具内 monkeypatch 的 `gw.CONDCACHE_ROOT` 下 `writeback-attribution.log`（非真实索引目录、非 stdout 冒充），期望 `transport missing @positive` 与 `@negative` 两行；写失败静默分支令 log 路径为目录 → 零 raise、仍兜底恰 1 次、零 `store`。
- **D3 搬运正常零漂移**：`_00001_` 两枚在位；断言回填/缺位归因行零出现、store 恰 1 次两枚齐全、任务面续行。
- **D4 命中侧零影响回归**：非 scalar_return 合成图（`_synthetic_audio_graph(120.0)` 字面量 `seconds`、shape `same_leg`），`cond_cache_lookup` 桩返命中键集 + 缓存根件在位；桩名单**不含** `cond_cache_scalars_lookup`；断言 T 腿零 `_submit`、store 零调用、D 腿续行。

`tests/selftest_condcache_writeback.py` 既有四格未改动（搬运循环重组未触及夹具 stub 面）。

### 3. 钉滚更（现算，非手写猜值）

现算口径：parity 钉取 `git hash-object` 口径的 CRLF→LF 归一态（与承接基线注释双态并收先例一致）；termdom 钉取册内 `_body3`（`run_generic_tsplit` 函数体）与 cond-fork 区段（`rev-CONDCACHE 分叉①` 至 `job.phase = "D@D"`）sha256 现算。

| 钉 | 旧值 | 新值 |
|---|---|---|
| `tests/selftest_comfy_split_parity.py` `split_gateway.py` | `e35d4b81af0d027c8fd7dc9bfc2e6ce01d94455b`（raw 态 `079ad1f3…`） | `bf91843c165c78b0a6ebcc8d50d06789e573ee64`（raw 态 `9746b8afbc146004cb066efa0521ff67a14831f1`） |
| `tests/selftest_termdom_rename.py` G-D6 `run_generic_tsplit` body pin | `a9205bfb65d9fef7607478551083b963a10d48788b092cf7492a58ad02a782de` | `aef164a819717a477aaac9c35814f64c4ec5856f3c0b6649949f01c26841eb09` |
| `tests/selftest_termdom_rename.py` G-D6 cond-fork region pin | `b126d93fd53a86fc77af3075da1d947452ec4f6d3b50b8d63643587d710b2249` | `dfddf957e4d465cb5d7d91aa543d2c7001854606de09e5381da270e1e40f9fdb` |

只滚受影响三枚；`split_rules.py` 等零改面钉未动。

## 二、自验实跑（宿主解释器 `C:/Work/ComfyUI-cu130/python/python.exe`）

| 册 | 读数 |
|---|---|
| `tests/selftest_condcache_writeback_decouple.py`（新增 D1–D4） | 14 checks, 14 green, 0 red |
| `tests/selftest_condcache_writeback.py`（既有四格） | 14 checks, 14 green, 0 red |
| `tests/selftest_scalar_return.py` | 30 checks, 30 green, 0 red, 4 gated |
| `tests/selftest_comfy_split_parity.py` | 78 passed, 0 failed |
| `tests/selftest_termdom_rename.py` | 233 passed, 0 failed |
| `tests/selftest_te_sm_adapt_v2.py` | 35 checks, 35 green, 0 red |

## 三、写域与零改面确认

- `git diff --stat`（相对 HEAD）：`split_gateway.py` +101/−17（承接基线 + 本票增量合并）、`tests/selftest_comfy_split_parity.py` 14 行、`tests/selftest_termdom_rename.py` 33 行；新增未跟踪 `tests/selftest_condcache_writeback_decouple.py`。改动文件集 ⊆ 写域白名单。
- 零改面逐项与 HEAD 字节直证（函数体/区段哈希与内容逐字比对）：命中侧分叉①（:3795–3846）、`cond_cache_store` 定义体、`cond_cache_lookup`、`_condcache_sweep_locked`、`_stamp_te_sm`、`_read_te_sm`、`_te_sm_observe`、`run_generic_ab` 均 IDENTICAL；`split_rules.py` / `data/` / `plugin_declaration.json` diff 为 0 行。
- 搬运回填面：`_00002_.safetensors` 点验恰 1 处（`isfile`），`_00003_` 仅出现在禁探测注释中，无 `os.listdir`/`glob` 扫盘引入。
- 已知增量风险（修订 1 B3，裁定维持）：写侧无名单门、回填历史件升格通道明文登记于设计 §2.1.1 与票 §④；本票未加任何回填点验门（非空 / sig / mtime 任一），无新测试格。

## 四、交付状态

- 施工完工，不部署、不提交；未提交承接票改动并入本票，未称已入链。
- 待后续：QA 节点 4 独立验收（D1–D4 + 既有四格全绿判据）→ 主理人入链裁 → 部署席换件后真机判据（2a89 复跑索引出现、命中侧 T 腿零提交、legs 仅 `[["D",1101],["B",3001]]`）。
