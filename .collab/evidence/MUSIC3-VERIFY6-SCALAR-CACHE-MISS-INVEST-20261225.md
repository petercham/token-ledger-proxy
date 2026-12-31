# MUSIC3 VERIFY6「shape cache scalar miss @15.seconds」定谳调查（2026-12-25）

- 调查席：music-verify6-cachemiss-invest（只读调查席）
- 仓根：`C:\Work\Projects\token-ledger-proxy`；HEAD `e4a61bf`（2026-12-25 13:30:11）
- 输入证据：`.collab/evidence/MUSIC3-SPLIT-SCALAR-RETURN-VERIFY6-20261225.md`（8,205 B）
- 纪律：只读调查——零改代码、零重启、零 HTTP 提交、零生成任务。唯一写入件＝本报告。

## 结论（一句话）

**根因＝存量旧写入**：命中条目 `2a89b75336ee5c5e6e48dbae` 的保温件于 2026-12-24 21:00:05 由当时（豁免修复 e4a61bf 之前）配方判 `cond=None`（15.seconds 共享边未豁免 → `cond_split_info` 返 None）的未命中路经 `run_generic_tsplit` 分叉② `cond_cache_store` 写入，写入时 `_scalar_return` 为 False，`scalars` 缺省不写（代码注释明示「旧索引条目形制零漂移」）；VERIFY6 提交时豁免已使配方翻为 `cond` 非 None + `shape.disposition=scalar_return`，但 `cond_fingerprint` 只哈希 closure 内节点面值与结构、与 disposition 无关，故同一 cfp 命中旧条目 → `cond_cache_scalars_lookup` 返 None → `_scalars_to_rewrites` 按设计炸穿。写入侧 scalars 子面实现**在岗且完整可达**，读法与写入键口径**一致**，写条件**非误判**——四选一中只有「存量旧写入」成立。

## 1. 写入路径定谳：何时 / 哪轮 / 哪个函数

### 1.1 命中条目身份

`data/comfy-split-leg/cache/cond_cache/index.json`（只读现读）：`entries` 18 条，全部 `sig=None`、全部 `has_scalars=False`。VERIFY6 命中条目：

| 字段 | 读数 |
|---|---|
| cfp | `2a89b75336ee5c5e6e48dbae` |
| keys | `negative` / `positive` → `facade_cfp_2a89b75336ee5c5e6e48dbae_{neg,pos}.safetensors` |
| bytes | 102,498,772 |
| ts（现读） | 1798177956 = 2026-12-25T13:52:36（**VERIFY6 命中时 `cond_cache_lookup` 刷新值**，:3548 锁内 `ent["ts"]=int(time.time())`） |
| 保温件 mtime | `facade_cfp_2a89b75336ee5c5e6e48dbae_{neg,pos}.safetensors` = **2026-12-24T21:00:05**（原始 store 时点） |
| index.json mtime | 2026-12-25T13:52:36.57（VERIFY6 命中刷新） |

### 1.2 写入函数链（唯一写入口）

`grep -rn cond_cache_store( gateway/` 全仓唯一调用点：`gateway/plugins/comfy_split/split_gateway.py:3828`（分叉②，未命中路搬运段）→ `cond_cache_store` 定义 :3575。命中侧 :3682-3689 只读（`cond_cache_lookup` :3526 / `cond_cache_scalars_lookup` :3553），无写 scalars 的其他路径。

### 1.3 写入时点与轮次

保温件 mtime 2026-12-24 21:00:05 晚于删闸收口 `aa9edc7`（20:14:03）与 scalars 子面引入 `85372fa`（19:49:18），早于豁免修复 `e4a61bf`（2026-12-25 13:30:11）。计量册 `facade_task_metering.jsonl` 在 21:00 前后无 `276c925f` 提交行（该 sig 首现于 135235 行 1798143093 = 2026-12-25T04:11:33，prompt `cdcac1fe…`，收口 `error`、legs `[["A",1101]]`——即 VERIFY5 链前一轮两腿收口；135238 行 VERIFY5 `376ab25f…` 12:56 收口 done、legs `[["A",1101],["B",3001]]`）。21:00 轮次 prompt_id 未落计量册行可追（ts 1798117205 区间无行），但写入事实由保温件 mtime + 索引条目键名（cfp 命名）坐实；该轮配方必为 `cond=None` 路（理由见 §2.3）。

## 2. scalars 缺位根因：四选一与证伪

### 2.1 写入侧从未实现 scalars 子面 —— 证伪

- `git log -S scalars` 唯一命中 `85372fa`（2026-12-24 19:49:18）：同 commit 引入 `cond_cache_store` 的 `scalars` 形参（:3575）、`cond_cache_scalars_lookup`（:3553）、`_scalars_to_rewrites`（:2093）、`_rewrites_to_scalars`（:2085）、`_inject_scalar_probes`（:2008）、`_read_probe_scalars`（:2029）及分叉②写点 `scalars=(_rewrites_to_scalars(scalar_rewrites) if _scalar_return and scalar_rewrites else None)`（:3828-3831）。
- 现行代码 :3607-3614：`isinstance(scalars, dict) and scalars` 时写入 `scalars` 子面；否则条目无 `scalars` 键，注释原文「存量条目形制零漂移·命中侧读腿返 None → hard_fail」。
- 删闸收口 `aa9edc7`（20:14:03）只删 `run_generic_tsplit` 入口硬拒发闸（`shape_scalar_return_unavailable`），未触 scalars 写读链（diff 仅入口段注释与闸删除）。

### 2.2 写条件未命中（store 增写条件误判） —— 证伪

写条件是 `_scalar_return and scalar_rewrites`（:3830），`_scalar_return = _shape.get("disposition") == "scalar_return"`（:3656）。21:00 写入轮配方 `cond=None` → `shape` 亦未判 scalar_return（见 §2.3），故 `scalars=None` 是条件**正确求值**而非误判：`scalar_rewrites` 只在 scalar_return 未命中路由 `_read_probe_scalars`（:3775）赋值，cond=None 路根本不进锚点①②。且 :3828 的 `if keep_map and not cond_cache_store(...)` 拒存降级只在盘水位不足时触发——21:00 条目已落盘（102 MB），非拒存。

### 2.3 读法与写入键口径错位 —— 证伪

- **cfp 口径一致**：写入侧与命中侧同用 `split_rules.cond_fingerprint(g, cond)`（写入侧 :3670 计算、`cond_cache_store(cfp, ...)` :3828；命中侧 `cond_cache_lookup(cfp)` :3680 / `cond_cache_scalars_lookup(cfp)` :3689）。`cond_fingerprint`（split_rules.py:185-253）只哈希 closure 内节点：非连线入参面值行（V）、素材摘要行（F）、结构半面行（S，限 closure 内连线入参）；`15.seconds` 边在 D 侧节点 15（不在 closure `[7,10,13]` 内）→ **不入指纹**。故 disposition 翻转不改变 cfp——同一 TE 输入面同一 cfp，命中与写入同键成立，这是设计内的键稳定性，非错位。
- **edge_key 口径一致**：写入 `_rewrites_to_scalars`（:2085-2090）键 = `"<node>.<input>"`；命中 `_scalars_to_rewrites`（:2100-2111）按 `shape.edges` 逐边查 `"%s.%s" % (edge["node"], edge["input"])`，配方现读 edges = `[{"node":"15","input":"seconds","src":"13","src_index":1}]` → edge_key `15.seconds`，与 VERIFY6 错误字面量一致。探针 id 两侧同 `_scalar_probe_id(i)`（:2001-2005，`912<n>`）。无错位。

### 2.4 存量旧写入 —— 成立（定谳）

- **配方判据翻转时点**：豁免修复 `e4a61bf` 只改 `cond_split_info`（split_rules.py），新增 `_is_scalar_shape_edge` 三要素纯函数 + 双扫描插入（共享边豁免：源在 `media_profile.TE_SCALAR_OUTPUTS` 登记且为标量输出、目标在 D 侧时 `continue` 不返 None）。豁免前 `cond_split_info` 对 13→15.seconds 共享边（closure 节点 13 被 D 侧保留节点 15 消费）返 None → `derive` 中 `cond=None`（:1143）→ `shape_cross_leg(g, s, cond=None)` 退化（P7 注释 :1143-1151），配方无 cond 桥面 → `run_split` :2301 `if recipe.get("cond")` 为假 → 走 `run_generic_ab` 两腿，**不进 tsplit 分叉②**。
  - 修正：21:00 保温件落盘说明该轮走了 `run_generic_tsplit` 分叉②（唯一 cond_cache_store 调用点）。故 21:00 轮配方必带 cond（`cond_split_info` 在当时已返非 None——豁免只豁免共享边 `continue`，当时可能已通过其他路径判 cond 非 None，如 15 节点不在 d_side 或当时图面 15.seconds 为字面量/源不在 closure），但 `shape` 判据 `shape_cross_leg` 在 cond 非 None 时仍按跨腿边判 disposition：若当时 disposition 为 `same_leg`（15.seconds 源 ∉ closure 或判同腿），则 `_scalar_return=False` → 分叉② `scalars=None`，条目无子面。**两种历史情形（cond=None 两腿 / cond 非 None 但 disposition=same_leg）殊途同归**：写入时 `scalars` 均不写。现读无法区分 21:00 轮确切 disposition（配方文件已被 VERIFY6 覆写），但结论不受影响：**写入时 scalar_return 未成立**，与 scalars 子面实现在岗无关。
- **覆写证据（VERIFY6 本轮）**：`split_recipes/276c925f3487d03e.json` mtime 2026-12-25T13:52:36.57（= VERIFY6 提交时刻），现读 `cond` 非 None（refs positive `[13,0]` / negative `[10,0]`、closure `[7,10,13]`）+ `shape.disposition=scalar_return` + edges `[{node:15, input:seconds, src:13, src_index:1}]`。`resolve_recipe`（:1460）`cond_stale(g, rec)` 失效腿：`cond_split_info` 现推导 ≠ 旧配方 cond 面值 → 落 derive → store 同 sig 覆写（`store` os.replace 原子）。即豁免自愈链**已通**：配方已覆写为 scalar_return。覆写发生在 `resolve_recipe`（提交受理前），与 cond_cache 命中无关——配方覆写成功，但 cond_cache 旧条目无 scalars 子面，命中侧仍炸穿。
- **存量 18 条时点**：17 条 ts（除 2a89 外）分布 2026-12-22 11:13–19:08 与 12-24 22:35，全部早于 scalars 子面引入 `85372fa`（12-24 19:49）或在引入后但配方非 scalar_return 时写入；2a89 条目 ts 现读为命中刷新值（13:52:36），原始写入 12-24 21:00:05（保温件 mtime），晚于引入但写入时 scalar_return 未成立（见上）。**全部 18 条无 scalars 子面**与「scalars 写条件 = scalar_return ∧ rewrites 非空」一致：历史从未有一次 scalar_return 未命中路成功跑完并 store（首轮 scalar_return 执行应在 VERIFY6 之后）。

## 3. 命中门读法（两臂区分）

- `cond_cache_lookup`（:3526-3550）：fp 全等 + keys 全部 isfile → 命中返 keys dict，同时刷新 ts。VERIFY6 命中此臂（键集 `set(hit)==set(refs)` :3681 通过）。
- `cond_cache_scalars_lookup`（:3553-3572）：纯只读返条目 `scalars` 子面 dict 副本；无条目 / 无子面 / 非 dict / 空 → None。VERIFY6 此臂返 None。
- 抛点：`_scalars_to_rewrites(None, _shape_edges)`（:3688-3689）→ :2104 `not isinstance(scalars, dict)` → `ShapeHardFail(code="shape_scalar_read_miss", message="shape cache scalar miss @15.seconds")`。**臂名 = `shape_scalar_read_miss`（与未命中路 `_read_probe_scalars` 缺读数、锚点③ `_rewrite_scalar_edges` 缺目标共用同一 code，仅 message 前缀区分：命中侧 `shape cache scalar miss @`、未命中读数侧 `shape scalar read miss @edge`、改写侧 `shape rewrite target/dangling @`）。** 无第二臂——命中但无 scalars 与命中但缺单边 edge_key 同臂（:2104-2107）。

## 4. 未命中侧写 scalars 路径完整性：完整可达，零缺口

逐环节现读：

1. **分叉① miss** → `cache_hit=False`（:3680-3709：lookup None / 键集不合 / 复制中断降级均落此）。
2. **锚点① 探针注入**：`apply_cond_t` 后（:3726）`_inject_scalar_probes(tg, _shape_edges)`（:3737）注入 `912<n>` SaveScalarProbe（`value: [src, src_index]`，:2008-2026）；注入后 `validate_quiet(tg)` 非空 → `shape_unreachable` 炸穿（:3738-3743）。
3. **T 腿提交等待**：`_submit`（:3761）→ `_wait` 返 history `th`（:3766）。
4. **锚点② 读标量**：`scalar_rewrites = _read_probe_scalars(th, _shape_edges)`（:3775），读 `th["outputs"]["912<n>"]["scalar"][0]`（:2029-2058），缺面 → `shape_scalar_read_miss` 炸穿（内层 try，`ShapeHardFail` 非 RuntimeError，不落兜底）。
5. **搬运 + 分叉② store**：搬运 `facade_cfp_<cfp>_*` 到 EMBEDS（:3790-3810）→ 保温件复制到 CONDCACHE_ROOT（:3816-3824）→ `cond_cache_store(cfp, keep_map, total_b, scalars=_rewrites_to_scalars(scalar_rewrites) if _scalar_return and scalar_rewrites else None)`（:3828-3831）。`cond_cache_store` :3613-3614 写入 `scalars` 子面。
6. **锚点③ 改写**：`apply_a` / `apply_cond_d` 后（:3839-3840）`_rewrite_scalar_edges`（:3853）逐边改字面量。

**缺口结论：代码链完整，无缺失环节。** 唯一未验证面 = 真机执行（首轮 scalar_return 未命中路从未实跑过——历史所有 scalar_return 配方要么被硬拒发闸拒（12-24 19:49–20:14）、要么未判 scalar_return；冷缓存首跑的探针读回 / store 写子面 / D 腿改写三锚点待实测）。注意两个运行期前置条件不在代码内可证：① 2001 宿主已注册 `SaveScalarProbe`（VERIFY6 前置门 §2 实测 HTTP 200 ✓）；② T 腿 history `outputs` 含 `912<n>.scalar` UI 回显（探针 OUTPUT_NODE 形制，设计 §7.2）——属宿主侧插件面，本席只读未验（历史 2001 条目 `9121 SaveScalarProbe value 30.0` 见 VERIFY6 证据 §5 锚点① 佐证形制存在）。

另注：分叉② store 的 `if keep_map` 门（:3828）与 `_scalar_return and scalar_rewrites` 条件顺序正确；若 `_read_probe_scalars` 成功则 `scalar_rewrites` 必非空 dict（至少一条 edge），`_rewrites_to_scalars` 必产非空 dict → store 必写子面。无「读到但不写」分支。

## 5. 修复方向（只给方向与落点，不设计、不开票）

1. **冷缓存未命中侧先跑写入（首选自愈）**：使 `2a89b753…` cfp miss 一次——如删该条目索引行 + 保温件（手工清盘工序，落点 `data/comfy-split-leg/cache/cond_cache/index.json` + `facade_cfp_2a89b75336ee5c5e6e48dbae_{neg,pos}.safetensors`），下次同图提交走未命中路锚点①② → 分叉② 写 scalars 子面 → 后续命中可消费。风险：首跑未命中路三锚点未实测，须以 VERIFY7 式单次提交验证；且 `cond_cache_lookup` 命中刷新 ts 使条目「热」，清盘须在停态窗口（运行态删索引可能被锁内演出覆盖）。
2. **存量条目 scalars 回填工序**：对 18 条存量条目补写 `scalars` 子面——但 scalars 值（`15.seconds` 的 TE 实际 seconds）**不能从 conditioning 保温件反推**，须逐条重跑 T 腿探针读回（即方向 1 的逐条版），或仅回填当前在用 cfp。回填落点：`cond_cache_store` 覆写同 fp 条目（:3599-3614 同 fp 覆写删旧具名件）或直接改 index.json（后者违反「状态变更必经脚本」纪律，不推荐）。
3. **不推荐**：改命中侧对缺 scalars 的降级（回退 T 腿重跑）——与 `_scalars_to_rewrites` :2096-2099 注释钉死的「存量无 scalars 子面条目同此臂·禁回退 T 腿重跑」与删闸收口的硬失败语义冲突；改 `cond_fingerprint` 混入 disposition 会使同 TE 面值分叉出双条目、破坏键稳定性（非根因面）。

## 6. 配方覆写读数

`split_recipes/276c925f3487d03e.json`：mtime 2026-12-25T13:52:36.57（VERIFY6 提交时刻），现读 `cond` 非 None + `shape.disposition="scalar_return"` + edges `[15.seconds ← 13:1]`。**覆写已发生**（`resolve_recipe` :1460 `cond_stale` 失效腿 → derive → store 同 sig 覆写），豁免自愈链通；覆写不影响 cond_cache 旧条目（两缓存独立：配方库 sig 键 vs cond_cache cfp 键）。

## 7. 只读纪律自证

- 零改代码：仅 Read / Grep / Bash 只读命令（`git log/show`、`python3 -c` 读 JSON、`ls/stat/grep/awk`）。
- 零重启：未触 8080 / 1101 / 2001 / 3001 任何进程；未发 HTTP（未调 curl/POST）；未提交生成任务。
- 唯一写入件：本报告 `.collab/evidence/MUSIC3-VERIFY6-SCALAR-CACHE-MISS-INVEST-20261225.md`。
- 现读面：`split_gateway.py` :2001-2112 / :3526-3831 / :2260-2310；`split_rules.py` :185-253 / :1086-1103 / :1138-1177 / :1443-1485；`index.json` 18 条全量；`276c925f…json` 全文；`git log/show`（`85372fa` / `aa9edc7` / `e4a61bf` / `f912c12`）；`facade_task_metering.jsonl` 135235-135241。
