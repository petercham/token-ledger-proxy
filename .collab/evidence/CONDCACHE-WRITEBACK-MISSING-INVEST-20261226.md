# cond_cache 写回缺位调查（2026-12-26）

调查席：condcache-writeback-arch（架构席）。HEAD `f12fcf3`。全程只读：零进程操作、
零代码/配置改动、零提交请求、零 `/free`、零 git 写；明文 key 全程未碰。
全部行号以本轮现读 `gateway/plugins/comfy_split/split_gateway.py`（8063 行）为准；
对照证据件与提交以 `git show` / `git diff` 现算为准，未转述回执。

## 结论（首行）

**根因已定到调用链收敛层、未定到具体异常类型**：写回唯一调用点（`split_gateway.py:3985`
`cond_cache_store`）在第一笔未命中路**未被执行**，其唯一上游门 `keep_map` 为空是
唯一与全部实测事实相容的解释；`keep_map` 为空的唯一路径是搬运段 `shutil.copyfile`
抛 `OSError` 被 `except OSError: pass`（:3977）静默吞掉。**非去拦回归**——
`ba3fe8e`（VERIFY7 写回成立时点）与 `f12fcf3` 的写回块逐字一致（仅多 `sm=` 参数）。
具体是哪一枚 `copyfile`、什么 `OSError` 子类，落在网关进程 stdout（看门狗
`CREATE_NEW_CONSOLE` 拉起、不落文件），本轮无法读回——**仍需实测的未证项见 §7**，
故开票以"可观测化 + 空 `keep_map` 归因行 + 判据"为规格，不预设异常类型。

## 1. 写回调用点全图（现读钉死）

生产代码内 `cond_cache_store` 恰 **1 个定义 + 1 个调用点**（全仓 grep 排 `.scratch/`
历史快照与 tests 夹具后）：

| 项 | 锚点 | 实读 |
|---|---|---|
| 定义 | `split_gateway.py:3576` | `cond_cache_store(fp, keys, nbytes, scalars=None, sm=None)`；锁内演出：盘可用读数 → 不足先 sweep 复读 → 仍不足拒存（返 False + `refuse-store` 归因行 :3598）；过检 → `_condcache_index_save`（:3629）→ `_condcache_sweep_locked`（:3630）→ 返 True |
| 唯一调用点 | `split_gateway.py:3985` | `run_generic_tsplit` 搬运段（分叉②）内，`if keep_map and not cond_cache_store(...)` |
| 调用前置（逐项） | :3969–3984 | ① 外层 `if cfp:`（:3969）；② `for key in sorted(emb_names)` 逐枚 `shutil.copyfile(EMBEDS/emb_names[key] → CONDCACHE_ROOT/emb_names[key])` 成功才入 `keep_map`（:3971–3976），`OSError` → `pass` 静默（:3977）；③ `if keep_map`（:3985）非空才调 `store` |
| `store` 内前置 | :3588–3601 | `fp`/`keys` 非空；`cond_cache_disk_free()` 非 None 且 ≥ `need + 4 GiB 安全垫`，不足先 sweep 复读 |
| 写入内容 | :3623–3628 | 行 = `{keys, bytes, ts, sig}` + `scalars`（仅当 `isinstance(scalars, dict) and scalars`）+ `sm`（仅当 `_sm_keep` 有值）；`sig` 沿旧条目 |

**调用点未到达的等价条件集**（穷举）：`cfp` 为 None / `emb_names` 为空 /
逐枚复制全部失败（`keep_map` 空）/ `store` 拒存（返 False 后调用点已执行，
但索引不落行）。逐项排除见 §3。

`run_generic_tsplit` 的唯一入口是 `split_gateway.py:2306`：`recipe.get("cond")`
为真时分流；第一笔 T 腿 12.475s 真实执行、图含 `facade_cfp_2a89…` 前缀与
9121 探针，坐实**确实进了 `run_generic_tsplit` 且进了未命中路**（`cache_hit`
恒 False，否则 T 腿零提交）。

## 2. 未命中路时序（现读）

```
3806  if cond_cache_switch_face():          # 开关 True（plugin_declaration.json:139）
3807      cfp = cond_fingerprint(g, cond)   # 非 None：T 腿前缀 facade_cfp_2a89… 实证
3817      hit = cond_cache_lookup(cfp)       # miss（已清盘）
3852  if not cache_hit:
3854      aux = _aux_pick("T")               # 2001
3904      tpid = _submit(aux_url, tg)        # T 腿提交
3909      th = _wait(aux_url, tpid)          # 12.475s，9121 读回 31.28
3918      scalar_rewrites = _read_probe_scalars(th, _shape_edges)  # 锚点②
3935  for key in sorted(refs):               # 搬运：COMFY_OUT/conditioning/<pfx>_00001_.safetensors
3952      shutil.copyfile(src → EMBEDS/emb)  # OSError → run_generic_ab 兜底（:3953–3956）
3964      _stamp_te_sm(...)                  # 盖章（不 raise）
3969  if cfp:                                 # 分叉② 写回
3971      for key in sorted(emb_names):
3974          shutil.copyfile(EMBEDS/emb → CONDCACHE_ROOT/emb)   # OSError → pass（静默）
3985      if keep_map and not cond_cache_store(...):   # ← 本轮未执行
```

写回应落点：**T 腿 `_wait` 成功且全部 `refs` 搬运成功之后、D 腿 `_submit`
（:4040）之前**，即 3969–3994 块。第一笔三腿齐发成功（终态 done）说明 3935
搬运循环未走兜底（否则 `run_generic_ab` 两腿路、无 T 腿独立提交）——故
`emb_names` 必含两枚（正/负），`cfp` 非空；唯一剩下的门就是 3974 复制。

## 3. 排除项（逐项现算）

| 假说 | 判定 | 依据 |
|---|---|---|
| 开关关 / `cfp=None` | **排除** | `plugin_declaration.json` `cond_cache.value=True`；第一笔 T 图 `SaveConditioning` 前缀为 `facade_cfp_2a89b75336ee5c5e6e48dbae_ts{,_neg}`（证据 §三）——前缀由 `cfp` 非空分支构（:3864），`cfp=None` 走 `facade_<tag>` 现 tag 名 |
| 盘读数失败清 `cfp` | **排除** | 同上（:3815 清 `cfp` 后前缀必为 tag 名） |
| `store` 水位拒存 | **排除** | `cond_cache_disk_free()` 现读 135.36 GiB；`need+安全垫` ≈ 4.10 GiB（2a89 条目 bytes 102,498,772 + 4 GiB）；`cond_cache_effective_cap()` = 8 GiB（cap=0 自动派生 `min(free−4GiB, 8GiB)`）；拒存时还会先 sweep 且落 `refuse-store` 归因行 |
| 写后被 sweep 淘汰 | **排除（且反证）** | `_condcache_sweep_locked`（:3478）淘汰仅四腿：缺位点删 / TTL 72h / 条目数 >64 / Σbytes > min(8 GiB, cap)。现索引 entries=16、Σbytes=0.28 GiB，无一腿可触发 2a89 淘汰。**反证**：索引仍存 14 条 2026-12-22 16:29–19:08 的旧条目，其 TTL 已于 **2026-12-25 16:29–19:08 全部过期**，而第一笔在 **2026-12-26 12:31**——任何一次 `store`（含拒存前置 sweep）都会把这 14 条按 TTL 删掉。索引 mtime 现读 **2026-12-26 12:30:29**（清盘时刻），12:31 提交后**未被任何一次写回改动** → `store` 与拒存前置 sweep 均未执行 |
| 写到别的目录 | **排除** | `CONDCACHE_ROOT`（:3312）= `os.path.join(env.work_dir(), "cache", "cond_cache")`，模块级一次求值；`work_dir()`（`env.py:108`）= `GATEWAY_WORK` 或仓根 `.work`。8080 进程为 `collector_proxy.py`，注入源 `plugin_declaration.py:115` `RUNTIME_ENV["GATEWAY_WORK"]="C:/Work/Projects/token-ledger-proxy/.work/comfy-split-leg"`（`plugin_bootstrap` setdefault 注入；现读设计件 `.collab/architect/设计-data语义分家-20261225.md:105,158` 同值）。全仓 `find -name "*2a89*"`：仅 `.scratch/` 历史快照；`data/comfy-split-leg/cache/cond_cache/`（VERIFY7 清盘时误用 `GATEWAY_WORK=data/comfy-split-leg` 的那一根）**空目录、无 index.json**；`.work/cache/cond_cache/` 无 index.json。真实索引 `.work/comfy-split-leg/cache/cond_cache/index.json` entries=16、2a89 缺位——写回既未落此根、亦未落任何他根 |
| `_te_sm_observe` / 去拦改形绕过 | **排除** | `_te_sm_observe`（:3728）只读、永不 raise，调用点在 :4021（D 腿提交前、写回块之后）；`git diff fa7227b f12fcf3` 对写回块（3969–3994）**零改动**（diff 中 `keep_map`/`cond_cache_store` 命中仅 `sm=None`→`sm=_t_host_sm` 参数追加） |
| 命中侧消费口径缺口 | **排除（本轮非此）** | 命中侧 `cond_cache_lookup`（:3527）+ `cond_cache_scalars_lookup`（:3554）+ `_scalars_to_rewrites`（:2072）闭合：命中且键集合 → 命中侧改写（:3819–3826），`scalars` 缺位/缺 edge_key → `ShapeHardFail("shape_scalar_read_miss")` 炸穿、零 D 腿提交。**前提是索引有条目**；本轮索引无条目，第二笔只能走未命中路 → T 腿提交 → 宿主执行缓存 4ms 收敛。命中侧判据本身未证缺口，缺口在写回 |

## 4. 回归判定：非去拦引入

- `git diff fa7227b f12fcf3 -- split_gateway.py`：写回块 3969–3994 逐字一致，
  仅 `cond_cache_store(..., sm=_t_host_sm)` 追加 `sm=`（TE-SM-ADAPT v3 §二-6
  观测面）；`cond_cache_store` 定义内 `sm` 写入臂亦为新增观测面（:3619–3628），
  不改 `scalars`/`keys` 写入判据。
- `git show ba3fe8e`（VERIFY7 实跑 HEAD）：写回块与现 HEAD 逐字同形（除
  `sm=`），VERIFY7 当时清盘后 1 次提交即重建 2a89 条目 + `scalars
  {"15.seconds": 31.28}`（证据 `MUSIC3-SPLIT-SCALAR-RETURN-VERIFY7-20261225.md`
  §6，`git show ba3fe8e` 块在 :3811）。
- 故写回路径在 VERIFY7（2026-12-25）成立、本轮（2026-12-26）缺位，**中间
  唯一代码变化是 fa7227b（TE-SM-ADAPT v3）→ f12fcf3（去拦）**，二者均未触
  写回块。结论：**缺位不是代码回归，是运行态条件差异**——即 3974 复制在
  本轮失败而 VERIFY7 成功（或 `keep_map` 空的等价运行态）。
- 起缺位时点：VERIFY7 后第一次同图未命中路实跑即为本轮第一笔（2026-12-26
  12:31），故**缺位自本轮起被观测到**；在此之前写回是否也已在别的图上
  偶发缺位无证据（索引中 14 条 12-22 旧条目与 `aff769…` 12-26 06:05 新条目
  证明写回在近期仍能成功——`aff769867b128b4d35e8943b` ts=2026-12-26
  06:05:59，为本轮第一笔前 6 小时内的真实写回，排除"写回整体失效"）。

## 5. 命中侧消费口径核实（修复后判据是否闭合）

写回修复后（索引含 2a89 + scalars），同图第二笔预期链：

1. `cond_cache_lookup(cfp)` 命中（键集 `{negative, positive}` == `refs`）；
2. `_scalar_return` 为真 → `cond_cache_scalars_lookup(cfp)` 读 `scalars`
   → `_scalars_to_rewrites(scalars, _shape_edges)`（:2072）：缺 scalars 子面
   或缺 `15.seconds` → `ShapeHardFail` 炸穿（零 D 腿提交）——**故写回必须
   带 scalars**，仅写 keys 会把命中侧炸穿（VERIFY6 红点同源）；
3. `cache_hit=True` → 跳过 `if not cache_hit` 整段（零 pick / 零 `_submit` /
   零 `_wait` / 零 gauge），`job.legs` 无 `("T",…)` 行；
4. D 腿 `apply_cond_d` 用命中复制的 `emb_names` + `_rewrite_scalar_edges`
   改写 `15.seconds` → 字面量 31.28；B 腿照常。

判据闭合，但有两条硬前提：(a) 写回带 `scalars`（`_scalar_return and
scalar_rewrites` 为真时 :3987–3988 已传）；(b) 命中复制 `shutil.copyfile`
（:3827–3834）成功——该臂 `OSError` 是 `break` 判缺降级（非静默），与写回
臂的静默 `pass` 不同形。

## 6. 修复面（清晰，可开票）

缺陷本体：**写回段 3971–3984 的 `except OSError: pass` 把唯一能让
`keep_map` 变空的异常静默吞掉，且 `keep_map` 空时无任何归因行**——任务面
照常成功、缓存面静默不写，命中侧只能靠宿主执行缓存假阳性收敛，属"缺位不
猜"律的反面（异常被吞、缺位无痕）。修复面限 `split_gateway.py` 写回段：

1. 复制失败分支落具名归因行（`[gateway] condcache writeback copy failed
   @<key> <path> (<exc>)`），不改任务面行为（仍照常续行 D 腿）；
2. 循环后 `keep_map` 空 / 部分缺失（`len(keep_map) != len(emb_names)`）落
   具名归因行（`condcache writeback skipped: keep_map=<n>/<m>`），`store`
   仍只在 `keep_map` 非空时调用（零行为改动，纯可观测化）；
3. 保持 `store` 拒存臂既有归因行不动。

本修复**不预设异常类型**——归因行先行，下一轮未命中路实跑即可定谳具体
`OSError`（疑点：`CONDCACHE_ROOT` 内同名保温件残留/只读、源 `EMBEDS`
文件在盖章后被收口删除时序、权限；均未证，禁猜）。若归因行证实为
确定性异常，再另票修根因（届时才可能触及复制策略）。

## 7. 仍需实测的未证项

1. 3974 复制失败的具体 `OSError` 类型与路径（本轮网关 stdout 不落文件，
   无法回溯；修复票 §②-1/②-2 归因行落盘后下一轮未命中路实跑定谳）。
2. 命中侧 T 腿零提交、仅 D+B 的真机判据——依赖写回先恢复，属修复票
   验收第二段，未证。
3. `aff769…` 12-26 06:05 写回成功与本轮失败的运行态差异（当日宿主/盘
   状态无留存证据），只能由归因行在下一轮补证。

## 8. 锚点汇总

- 写回唯一调用点：`split_gateway.py:3985`；定义 `:3576`；静默吞异常 `:3977`；
  搬运复制 `:3952`（OSError → 两腿兜底）；命中侧改写 `:3819–3826`、
  `:2072`；`_condcache_sweep_locked` `:3478`；`cond_cache_lookup` `:3527`；
  `cond_cache_scalars_lookup` `:3554`；`_te_sm_observe` `:3728`（调用 `:4021`）。
- 回归对照：`git diff fa7227b f12fcf3`（写回块零改动）；`git show
  ba3fe8e` 写回块 :3811 与现 HEAD 逐字同形。
- 现网只读读数：`.work/comfy-split-leg/cache/cond_cache/index.json`
  entries=16、2a89 缺位、mtime 2026-12-26 12:30:29（清盘时刻）；盘可用
  135.36 GiB；14 条旧条目 TTL 已于 12-25 过期未被回收（反证 `store` 未执行）。
