# TK-DEF-CONDCACHE-WRITEBACK-20261226-1 工程师回流件（施工完工）

- 施工席：condcache-writeback-eng（工程师席·一票一新鲜实例）
- 基线：HEAD `f12fcf3`（开工现算·tracked 零改动）
- 交付：纯可观测化·零执行行为改动。**未 commit、未 push、零进程操作**（8080/1101/2001/3001/看门狗零触）、未发 `/free`、未提交任何生成任务、明文 key 全程未碰。

## 一、施工落点（票 §② 闭集）

### 1. `gateway/plugins/comfy_split/split_gateway.py` 写回段（原 :3969–3994，改后 :3969–4008）

§②-1 复制失败归因行（:3977–3982）：`except OSError: pass` → `except OSError as exc` 落

```
[gateway] condcache writeback copy failed @<key> <keep> (<exc str[:200]>)
```

`print(..., flush=True)`；仍续行不入 `keep_map`、不 raise、不兜底。

§②-2 `keep_map` 空/部分缺失汇总归因行（循环后、store 调用前 :3983–3992）：

```
not keep_map              → [gateway] condcache writeback skipped: keep_map empty (cfp=<cfp>)
len(keep_map) < len(emb_names) → [gateway] condcache writeback partial: keep_map=<n>/<m> (cfp=<cfp>)
```

`store` 调用条件保持 `if keep_map` 不变，`scalars`/`sm` 传参零改；两类归因行可同发不互斥。

**§②-3 零行为改动白纸自证**：`git diff` 删除面仅两行——`except OSError:`（→ `as exc`）与 `pass`（→ 归因行）；控制流、复制顺序、`total_b` 累加、store 调用条件与拒存清理臂（改后 :3999–4008）逐字零改。`git diff --check` exit 0。

### 2. `tests/selftest_condcache_writeback.py`（新增·四格）

四格均驱动**真实 `run_generic_tsplit` 未命中路**（合成图 derive 出 cond 两 ref，预置推定桥文件；桩化口径同 `tests/selftest_scalar_return.py` L-3）：模块级 monkeypatch 执行腿 I/O 面 + 缓存门面（`_submit`/`_wait`/`_aux_pick`/段释放记号/`run_generic_ab`/`cond_cache_switch_face`/`cond_cache_disk_free`/`cond_cache_lookup`/`cond_cache_store` 计数桩/`ditout_switch_face`/`_ab_leg_b`/`_ab_face`/`_condcache_presweep_presubmit` no-op）+ `split_rules.cond_fingerprint` 桩返固定 cfp；`shutil.copyfile` 包装只对 `gw.CONDCACHE_ROOT` 内目标按格面抛 `OSError`，源侧（搬运段）透传真实实现。`GATEWAY_WORK`/`COMFY_ROOT` 指系统 temp（`tempfile.mkdtemp`），跑毕自清、零仓内落盘、零活体提交。

- **W1** 复制全失败（两枚抛 `OSError`）：逐枚归因行含 `@<key>` 与异常摘要 + `skipped: keep_map empty` 行 + `store` 零调用 + 任务面续行（T+D 各 `_submit` 恰 1 次·零 `run_generic_ab`）。
- **W2** 部分缺失（仅 `negative` 抛错）：`@negative` 归因行（正向枚零误报）+ `partial: keep_map=1/2` + `store` 恰 1 次且仅含存活枚（调用条件零改）+ 续行。
- **W3** 复制全成功对照：无任何 `condcache writeback` 归因行 + `store` 恰 1 次两枚齐全（既有行为零漂移）+ 续行。
- **W4** keep_map 空（`PermissionError` 子类）：`skipped` 行独立在位（无 `partial` 误报）+ `store` 零调用 + 续行。

### 3. 钉滚更（票 §②-5·现算值写入，禁手写猜值）

| 册 | 钉 | 旧值 | 新值 | 现算口径 |
|---|---|---|---|---|
| `tests/selftest_comfy_split_parity.py:846` | `split_gateway.py` blob（LF 归一） | `9a316627a614dfa6a7d3764dab5ac70d3c3560af` | `e35d4b81af0d027c8fd7dc9bfc2e6ce01d94455b` | `git hash-object gateway/plugins/comfy_split/split_gateway.py`（raw 态 `079ad1f3a52f166587d7d300964a1b0e708f8d06` 随注沿双态先例） |
| `tests/selftest_termdom_rename.py` G-L6 + G-D6 tsplit body | `run_generic_tsplit` 函数体 sha256（`_body`/`_body3` 逐字沿册） | `bb3347fe8048a0e2470564078b9a35e221d2a048addfbbde6088bbf94625788d` | `a9205bfb65d9fef7607478551083b963a10d48788b092cf7492a58ad02a782de` | 现算脚本 `.scratch/TK-DEF-CONDCACHE-WRITEBACK-20261226-1/compute_termdom_pins.py`（与 termdom 红读数 `got=a9205bfb65d9` 互验一致） |
| `tests/selftest_termdom_rename.py` G-D6 cond-fork 区 | 分叉① 起至 `job.phase = "D@D"` 区段 sha256 | `de5f01dba90fcb10bbf1a3300c3c44c443763d09a36cd42bd5625bcf49da5d6b` | `b126d93fd53a86fc77af3075da1d947452ec4f6d3b50b8d63643587d710b2249` | 同上脚本（与 termdom 红读数 `got=b126d93fd53a` 互验一致） |

`tests/selftest_scalar_return.py` 无 `split_gateway.py` 哈希钉（仅源文本 grep·本票未触其钉面）。

## 二、自测读数（宿主解释器 `C:/Work/ComfyUI-cu130/python/python.exe`）

| 册 | 读数 |
|---|---|
| `tests/selftest_condcache_writeback.py` | **14 checks, 14 green, 0 red**，exit 0（夹具隔离 + W1×4 + W2×4 + W3×3 + W4×2） |
| `tests/selftest_comfy_split_parity.py` | **78 passed, 0 failed**，exit 0（P1 钉 `e35d4b81` 绿） |
| `tests/selftest_termdom_rename.py` | **233 passed, 0 failed**，exit 0 |
| `tests/selftest_scalar_return.py` | **30 checks, 30 green, 0 red, 4 gated**，exit 0 |

## 三、写域闭集自证

`git diff --stat`（tracked 改动）：

```
gateway/plugins/comfy_split/split_gateway.py | 18 ++++++++++++++++--
tests/selftest_comfy_split_parity.py         |  8 +++++++-
tests/selftest_termdom_rename.py             | 21 ++++++++++++++++-----
3 files changed, 39 insertions(+), 8 deletions(-)
```

新增未跟踪：`tests/selftest_condcache_writeback.py`（本票测试册）。其余 `git status` 未跟踪件为既有席位未跟踪物（开工前已在册），本票零触。禁动面现读定位：`cond_cache_store` 定义体 :3576、`_condcache_sweep_locked` :3478、`cond_cache_lookup` :3527、`_scalars_to_rewrites` :2072、`_te_sm_observe` :3728 均零改；`condcache refuse-store` 归因行 :3598 逐字在位；`split_rules.py` 零触；任何 config/申报面零触；`index.json` 未手改、未清盘。

## 四、未闭合挂账（本票不含·票 §③-5）

真机判据（清盘 2a89 后未命中路实跑 → 索引回写含 `scalars {"15.seconds": 31.28}`、命中侧 T 腿零提交、产物 ffprobe > 0）属部署后另票/验证席。归因行落盘后下一轮未命中路实跑可定谳具体 `OSError` 类型；若证实确定性异常，根因修复另开票。本票施工完工不等于该判据闭合。

- 回流类型：完成
- 临时工作物：`.scratch/TK-DEF-CONDCACHE-WRITEBACK-20261226-1/`（调试脚本与自测日志·仓根 `.scratch` 内）
