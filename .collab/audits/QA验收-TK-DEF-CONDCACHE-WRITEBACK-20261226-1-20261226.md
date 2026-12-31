# QA 验收签 · TK-DEF-CONDCACHE-WRITEBACK-20261226-1

结论：通过可部署

- 验收席：condcache-writeback-qa（节点 4 独立验收·只验不改）
- 验收对象：HEAD `f12fcf3` 基线之未提交 diff（3 个 tracked 改动 + 1 个新增测试册）
- 判据权威源：`.collab/tickets/TK-DEF-CONDCACHE-WRITEBACK-20261226-1-condcache-writeback-missing.md` §② / §③-1～4（§③-5 真机判据本票不含，不判）
- 依据件：`.collab/evidence/CONDCACHE-WRITEBACK-MISSING-INVEST-20261226.md`（13,191 B，现读全文）；施工回流 `.collab/returns/engineer/TK-DEF-CONDCACHE-WRITEBACK-20261226-1-eng-return.md`（6,399 B）——回流自报数值仅作对照，全部验收读数由 QA 独立现读 / 独立复跑取得。
- 验收约束：零改任何施工文件（本验收签与回流件除外）、零重启 / 杀进程、零 git 写、零提交请求、零活体提交、明文 key 全程未碰。

## 验盘

| 件 | 期望字节 | 现读字节 |
|---|---|---|
| 票 | 6,547 | 6,547 ✓ |
| 调查报告 | 13,191 | 13,191 ✓ |
| 工程师回流 | 6,399 | 6,399 ✓ |

## 逐项判定

### §③-1 归因行可达 —— 通过

独立复跑（宿主解释器 `C:/Work/ComfyUI-cu130/python/python.exe`）：

```
tests/selftest_condcache_writeback.py → 14 checks, 14 green, 0 red，exit 0
```

现读测试册 `tests/selftest_condcache_writeback.py` 全文确认断言真实覆盖：

- W1（复制全失败）：stdout 含 `condcache writeback copy failed @negative ` 与 `@positive ` + 异常摘要 `Permission denied (w1)`；`skipped: keep_map empty (cfp=<CFP>)`；`store` 零调用；`_is_task_continued`（T+D 各 1 次 `_submit`、零 `run_generic_ab`、legs 含 T 与 D）——4 断言。
- W2（仅 `negative` 抛错）：`@negative` 行且正向枚零误报、异常摘要在位；`partial: keep_map=1/2 (cfp=<CFP>)` 且无 `skipped` 误报；`store` 恰 1 次且 keys 仅 `{"positive"}`；续行——4 断言。
- W3（全成功对照）：stdout 无 `condcache writeback` 任意字样；`store` 恰 1 次两枚齐全；续行——3 断言。
- W4（`PermissionError` 子类全失败）：`skipped` 行独立在位且无 `partial` 误报；`store` 零调用 + 续行——2 断言。

现读 `gateway/plugins/comfy_split/split_gateway.py` 写回段（改后 :3977–3992）与票 §② 逐字对位：

- §②-1：`except OSError as exc:` + `print("[gateway] condcache writeback copy failed @%s %s (%s)" % (key, keep, str(exc)[:200]), flush=True)` ——前缀 `[gateway]`、key / keep 路径 / 异常摘要截断 `[:200]` 一致；仍不入 `keep_map`、不 raise。
- §②-2：`if not keep_map:` → `skipped: keep_map empty (cfp=%s)`；`elif len(keep_map) < len(emb_names):` → `partial: keep_map=%d/%d (cfp=%s)`，n/m 面值一致；两行置于循环后、`if keep_map and not cond_cache_store(...)` 前，可同发不互斥。
- 前缀形制沿现行 `condcache refuse-store`（:3598）/`condcache skip-fingerprint`（:3813）族，与票 §②-1 注记一致。

### §③-2 行为零漂移 —— 通过

`git diff gateway/plugins/comfy_split/split_gateway.py` 逐行核：

- 删除面仅两行：`except OSError:` 与 `pass`（`git diff -w` 删除集同样仅这两行）。
- 复制顺序、`total_b += os.path.getsize(keep)`、`keep_map[key] = keep`、`if keep_map and not cond_cache_store(...)` 调用条件、`scalars` / `sm` 传参、拒存清理臂 `for p in keep_map.values(): os.remove(p)`（改后 :3999–4008）逐字零改。
- `git diff --check` exit 0。
- 禁动面 grep 自证（定义体 / 锚点现读定位，与回流自报一致）：`cond_cache_store` :3576、`_condcache_sweep_locked` :3478、`cond_cache_lookup` :3527、`_scalars_to_rewrites` :2072、命中侧改写腿 :3819–3826、`_te_sm_observe` :3728、`refuse-store` 归因行 :3598 逐字在位；`git diff` 中除写回段外无任何触及（`git diff --name-only` 仅 3 文件，split_gateway.py 仅写回段一处 hunk）。`split_rules.py` `git diff` 字节 0。

### §③-3 写域闭集 —— 通过

- `git diff --stat`：仅 `gateway/plugins/comfy_split/split_gateway.py`（18 行）+ `tests/selftest_comfy_split_parity.py`（8 行）+ `tests/selftest_termdom_rename.py`（21 行）；3 files changed, 39 insertions(+), 8 deletions(-)。
- 新增未跟踪仅 `tests/selftest_condcache_writeback.py`（`git status --short -- tests/` 实证）；其余 `git status` 未跟踪件为既有席位历史未跟踪物，与本票无关。
- `split_rules.py` 零改；任何 config / 申报面零改（tracked diff 无此面）。

### §③-4 parity / termdom 全绿 —— 通过

独立复跑（宿主解释器，逐册 exit 0）：

| 册 | 独立读数 |
|---|---|
| `tests/selftest_comfy_split_parity.py` | 78 passed, 0 failed（`split_gateway.py` P1 钉 `e35d4b81` 绿） |
| `tests/selftest_termdom_rename.py` | 233 passed, 0 failed |
| `tests/selftest_scalar_return.py` | 30 checks, 30 green, 0 red, 4 gated（gated 为既有在位闸、未执行，非本票红） |

钉值独立现算互验：

- parity 钉：`git hash-object gateway/plugins/comfy_split/split_gateway.py` → `e35d4b81af0d027c8fd7dc9bfc2e6ce01d94455b`，与册内钉 `e35d4b81…` 一致。
- termdom 两钉：复用 `.scratch/TK-DEF-CONDCACHE-WRITEBACK-20261226-1/compute_termdom_pins.py` 现跑得 `G-L6 tsplit (_body)` = `a9205bfb65d9fef7607478551083b963a10d48788b092cf7492a58ad02a782de`、`G-D6 tsplit (_body3)` = 同值、`G-D6 cond-fork region` = `b126d93fd53a86fc77af3075da1d947452ec4f6d3b50b8d63643587d710b2249`，与册内三处钉（:2619、:3566、:3606）一致。并已现读册内 `_body`（:2500）、`_body3`（:3319）定义及 cond-fork 区提取口径（:3582–3587 分叉①起至 `job.phase = "D@D"`），与现算脚本口径逐字同形；termdom 自身复跑 233/0 为二次互验。

### 夹具卫生 —— 通过

现读测试册确认：`GATEWAY_WORK` / `COMFY_ROOT` / `GATEWAY_PROFILE` 均指 `tempfile.mkdtemp` 系统 temp，跑毕 `shutil.rmtree` 自清；夹具隔离断言（`COMFY_OUT` / `CONDCACHE_ROOT` 落系统 temp 且不在仓根）为册内第一检查、独立复跑 PASS。`shutil.copyfile` 包装只对 `gw.CONDCACHE_ROOT` 内目标按格面抛错，源侧透传真实实现；`cond_cache_lookup` 桩返 `None`（未命中路）、`cond_cache_store` 为计数桩、`_submit` / `_wait` / `run_generic_ab` 等均桩化，零活体提交、零仓内落盘；每格 `try/finally` 恢复原函数。

## 必补

无。§③-1～4 全部通过；§③-5 真机判据按票面属部署后另票 / 验证席挂账，本票不含，不作本验收红项。

## 挂账（非本票红项）

- 真机判据（清盘 2a89 后未命中路实跑 → 索引回写含 `scalars {"15.seconds": 31.28}`；命中侧 T 腿零提交、仅 D+B；产物 ffprobe > 0）待部署后验证席复跑；归因行落盘后下一轮未命中路实跑可定谳具体 `OSError` 类型，若证实确定性异常，根因修复另开票。
- 部署 / 换件动作归主理人另裁，QA 本验收零进程操作。
