# TK-DEF-CONDCACHE-WRITEBACK-20261226-1 · cond_cache 未命中路写回静默缺位可观测化

## 票头

- 编号：TK-DEF-CONDCACHE-WRITEBACK-20261226-1
- 类型：DEFECT（缺陷修复 · 纯可观测化，零执行行为改动）
- 提出席：架构席 condcache-writeback-arch
- 依据：`.collab/evidence/CONDCACHE-WRITEBACK-MISSING-INVEST-20261226.md`
  （根因已定到调用链收敛层：写回唯一调用点 `split_gateway.py:3985`
  未被执行，唯一上游门 `keep_map` 为空；非去拦回归，`ba3fe8e` 与 `f12fcf3`
  写回块逐字一致；具体 `OSError` 类型未证，禁猜）
- 写域：`gateway/plugins/comfy_split/split_gateway.py`（仅写回段 3969–3994
  邻域）+ `tests/`（新增/滚更）。**禁改** `split_rules.py`、`cond_cache_store`
  定义体（:3576 起）、`_condcache_sweep_locked`、命中侧改写腿（:3819–3826、
  :2072）、`_te_sm_observe`、任何 config/申报面。
- 承接人：工程师席（施工）→ QA 席（节点 4 独立验收）→ 主理人入链裁。

## ① 目标

让未命中路 T 腿真实执行后 cond_cache 写回的缺位**不再静默**：写回段
搬运复制失败与 `keep_map` 空/部分缺失时落具名归因行，使下一轮未命中路
实跑能定谳 `shutil.copyfile` 的具体 `OSError` 类型与路径；同时补测试册
钉死"复制失败 → 归因行 + `store` 不调用 + 任务面照常续行 D 腿"的行为，
杜绝缺位无痕。

## ② 规格

### ②-1 复制失败归因行（`split_gateway.py` 写回段 :3971–3978）

`for key in sorted(emb_names)` 内 `shutil.copyfile(...)` 的 `except OSError`
分支由现行 `pass` 改为落一行归因：

```
[gateway] condcache writeback copy failed @<key> <keep> (<exc str[:200]>)
```

- 仍 `pass` 续行（`keep_map` 不入该 key），**任务面零扰动**——本臂不 raise、
  不兜底、不影响 D 腿提交时序。
- 归因行 `print(..., flush=True)`，前缀沿现行 `condcache refuse-store`
  （:3598）/`condcache skip-fingerprint`（:3813）族形制。

### ②-2 `keep_map` 空/部分缺失归因行（写回段 :3985 前）

循环结束后、`if keep_map and not cond_cache_store(...)` 之前，增判：

- `not keep_map`：落 `[gateway] condcache writeback skipped: keep_map
  empty (cfp=<cfp>)`；
- `len(keep_map) < len(emb_names)`：落 `[gateway] condcache writeback
  partial: keep_map=<n>/<m> (cfp=<cfp>)`（n=`len(keep_map)`，m=`len(emb_names)`）。

- `store` 调用条件保持 `if keep_map` 不变（部分缺失仍按现行调 `store`，
  只加归因）；**不改** `scalars`/`sm` 传参口径（:3987–3988）。
- 两行归因与 §②-1 复制失败行可同发（先逐枚失败行、后汇总行），不互斥。

### ②-3 零行为改动白纸

除上述两类 `print` 归因行外，写回段控制流、复制顺序、`total_b` 累加、
`store` 调用条件与拒存清理臂（:3990–3994）**逐字零改**。`cond_cache_store`
定义体、`_condcache_sweep_locked`、`cond_cache_lookup`、`_scalars_to_rewrites`
零触。命中侧（分叉①）零触。

### ②-4 测试册（`tests/`，新册或既有册扩格，执行席定落点）

夹具面 monkeypatch `shutil.copyfile` 针对 `CONDCACHE_ROOT` 目标路径抛
`OSError`（源侧 `EMBEDS` 复制保持成功），驱动 `run_generic_tsplit` 未命中
路或直接抽取写回段等价路径，断言：

1. 归因行在 stdout 出现（复制失败行含 `@<key>` 与异常摘要）；
2. `cond_cache_store` 未被调用（monkeypatch 计数器 = 0）；
3. `keep_map` 空汇总行出现；任务面续行（`_submit` D 腿仍被调用一次）；
4. 对照格：复制全部成功 → 无归因行、`store` 调用 1 次（既有行为零漂移）。

夹具须 `GATEWAY_WORK` 指系统 temp、零仓内落盘、零活体提交。

### ②-5 parity / termdom 钉滚更

`split_gateway.py` 内容变更后，`tests/selftest_comfy_split_parity.py`
中 `split_gateway.py` 钉值（现读 :846）须按现算滚更；`termdom` 册若有
`split_gateway.py` 内容钉一并滚更。滚更口径＝现算值写入、禁手写猜值；
执行席回流件附现算命令与新旧值。

## ③ 验收标准

1. **归因行可达**：复制失败夹具下 stdout 含 `condcache writeback copy
   failed @` 行（key 与异常摘要在位）；`keep_map` 空夹具下含
   `condcache writeback skipped` 行；部分缺失夹具下含 `condcache writeback
   partial` 行。QA 独立复跑 §②-4 四格全绿。
2. **行为零漂移**：复制成功对照格无归因行、`store` 调用次数恒 1；拒存臂
   既有 `refuse-store` 归因行与清理臂零改（diff grep 自证）。
3. **写域闭集**：`git diff --stat` 仅 `split_gateway.py`（写回段邻域）+
   `tests/`；`split_rules.py` / `cond_cache_store` 定义体 / 命中侧腿零改。
4. **parity / termdom 全绿**：`tests/selftest_comfy_split_parity.py`、
   `tests/selftest_termdom_rename.py`、`tests/selftest_scalar_return.py`
   独立复跑 exit 0；parity 钉为现算滚更值。
5. **真机判据（部署后另票/验证席挂账，本票不含）**：清盘 2a89 后未命中路
   执行 → 索引回写含 `scalars {"15.seconds": 31.28}`；命中侧 T 腿零提交、
   `job.legs` 仅 D+B、产物 ffprobe > 0。**本票施工完工不等于该判据闭合**：
   若归因行证实确定性 `OSError`，根因修复另开票；若写回恢复，命中侧判据
   由验证席复跑坐实。

## ④ 边界

- **禁**：改 `cond_cache_store` 写入判据、`scalars`/`sm` 持久化口径、sweep
  回收四腿、命中侧 `_scalars_to_rewrites` 炸穿臂；禁把写回段的静默 `pass`
  改为 raise / 两腿兜底（写回失败属缓存面降级，任务面零扰动是既有裁定）；
  禁以"预设异常类型"改复制策略（`shutil.copyfile` 换实现、加重试、改
  落点）——异常类型未证，须先由归因行取证。
- **禁**：手改 `index.json`、清盘、重启 8080、杀进程、发 `/free` /
  `/interrupt`、明文 key 入件。施工席零进程操作；部署/换件由主理人另裁。
- **禁**：为使测试变绿而削弱归因行断言或 monkeypatch 覆盖面；`keep_map`
  部分缺失时禁擅自改 `store` 调用条件（只加归因）。
- **落位**：临时工作物只落 `.scratch/TK-DEF-CONDCACHE-WRITEBACK-20261226-1/`。
- **回流**：完工回执落 `.collab/returns/engineer/`，含 diff 锚点、四格
  自测读数、parity 现算新旧值；QA 验收签落 `.collab/returns/qa/`。
