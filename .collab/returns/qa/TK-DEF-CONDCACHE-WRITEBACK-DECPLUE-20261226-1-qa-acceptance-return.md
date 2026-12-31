# QA 验收回流件 · TK-DEF-CONDCACHE-WRITEBACK-DECPLUE-20261226-1（修订 1）

**通过可部署，必补 0**

- 席位：QA 席 condcache-writeback-decouple-verify（节点 4 独立验收）
- 日期：2026-12-26
- 验收报告：`.collab/audits/QA验收-TK-DEF-CONDCACHE-WRITEBACK-DECPLUE-20261226-1-20261226.md`
- 纪律：只读验收，独立现读现跑；未改代码与测试、未杀进程、未向 8080/1101/2001/3001 提交、未 git stage/commit/push；本轮不部署。

## 验收要点结论

1. **diff 边界**：`git diff --stat` 仅 `split_gateway.py`（+101/−17）+ `tests/selftest_comfy_split_parity.py`（14 行）+ `tests/selftest_termdom_rename.py`（33 行）+ 新增未跟踪 `tests/selftest_condcache_writeback_decouple.py`（448 行）。AST 函数体比对：`cond_cache_store` / `cond_cache_lookup` / `_condcache_sweep_locked` / `_stamp_te_sm` / `_read_te_sm` / `_te_sm_observe` / `run_generic_ab` / `_condcache_presweep_presubmit` 全部 IDENTICAL；新增函数仅 `_writeback_attribution`；`split_rules.py` / `data/` / `plugin_declaration.json` 零 diff。施工席「IDENTICAL」自报独立复核成立。
2. **控制流**：搬运段逐枚独立（`_00002_` 恰一点验、全文件 `_00003_` 仅禁探测注释、搬运函数内无 `listdir`/`glob`；缺位 / 复制失败记缺位集 + 归因行 + `continue`）；写回入口 :4022 `if cfp and emb_names:`；全缺 `elif cfp and not emb_names:` 兜底；D 腿前置门 :4076–4077 在 D 腿提交之前；承接归因行三行文本逐字保留，`print(_attr, flush=True)` 与镜像调用 7 处一一配对、stdout 面未删。
3. **落盘镜像**：`_writeback_attribution`（:3634–3648）只读模块级 `CONDCACHE_ROOT`（代码行零 `env.work_dir()`），路径 `os.path.join(CONDCACHE_ROOT, "writeback-attribution.log")`，append + flush，`except Exception: pass` 静默不 raise。
4. **测试独立复跑**（宿主解释器 `C:/Work/ComfyUI-cu130/python/python.exe`）：新册 D1–D4 **14/14**（含 D1 scalar_return 变体 `scalars` 逐字断言 `{"15.seconds": 30.0, "15.batch_size": 2}`、D2 夹具 `CONDCACHE_ROOT` 落盘读法 + 写失败静默、D4 桩名单不含 `cond_cache_scalars_lookup`）；既有四格 **14/14**；`selftest_scalar_return.py` **30/30**（4 gated）；parity **78/0**；termdom **233/0**；`selftest_te_sm_adapt_v2.py` **35/35**。全部 exit 0。
5. **钉现算**：parity `split_gateway.py` `e35d4b81→bf91843c`（LF 归一 hash-object 现算吻合，raw `9746b8af…`）；termdom tsplit body `a9205bfb→aef164a8`（`_body3` 现算吻合）；cond-fork 区段 `b126d93f→dfddf957`（sha256 现算吻合）。仅滚受影响三枚。

## 残留说明（非必补）

承接中间态旧值 `e35d4b81`/`a9205bfb`/`b126d93f` 系未提交态，QA 逆剥重构未完全对齐故以册内承接登记注释为据；三枚新值已全部独立现算吻合。真机判据（§③-5：2a89 复跑索引出现 + 命中侧 T 腿零提交）属部署后另验，待部署席单杀 8080 换件执行。

## 判定

**通过可部署，必补 0**。入链裁决与部署由主理人 / 部署席另派。
