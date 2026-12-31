# MUSIC3 VERIFY5 走 A/B 两腿兜底根因定谳（只读调查·2026-12-25）

- 调查席：music-ab-fallback-invest（只读调查席）
- 目标：定谳 VERIFY5（prompt_id `376ab25f3b6c46fe9386fabbcda3397c`）为何走 `run_generic_ab` 两腿兜底而非 `run_generic_tsplit` 三段标量链
- 纪律：全程只读——零改动、零重启、零进程操作、零提交生成任务、零发 HTTP；离线复算仅用宿主解释器 `C:/Work/ComfyUI-cu130/python/python.exe` 导入 `split_rules` 对 `.scratch/MUSIC3-SPLIT-WINDOW-VERIFY5-20261225/submit_graph.json` 跑纯函数（`resolve_recipe` 的 derive 分支与各判据），未触任何宿主端口；本报告为唯一写入件。
- 证据基线：`.collab/evidence/MUSIC3-SPLIT-WINDOW-VERIFY5-20261225.md`（9,048 B）、`.collab/evidence/MUSIC3-SPLIT-SCALAR-RETURN-REALRUN3-20261225.md`（同图上一轮）。

## 〇、根因定谳（一句话）

**`cond_split_info` 的 ref-源共享判据（split_rules.py:1030-1031）把节点 13（TE）喂给空 latent 节点 15 的 `seconds` 连线误判为「ref 源被共享＝不可表达」，返回 `cond=None`，连带 `shape_cross_leg` 在 `cond=None` 退化闭包下判 `same_leg`；配方落盘为 `cond=null / disposition=same_leg`，`run_split`（split_gateway.py:2301-2306）取 `recipe.get("cond")` 为假值直走 `run_generic_ab`——标量回传链从未进入，不是 T 宿主缺位、不是 cond_cache、不是 split_switch。**

## 一、分叉链逐环节判定表

| # | 环节 | 代码落点 | 离线复算读数（本轮提交图） | 实测痕迹（VERIFY5 / REALRUN3） | 判定 |
|---|---|---|---|---|---|
| ① | split_switch 消费 | `split_gateway.py:4926-4929`（h_prompt）／`:968-971`（_intake_submit）／`_split_switch_face` `:7065` | —（申报面只读） | 计量册行 135238 `kind_task="split"`；证据 §1 申报 `split_switch: true` | **非分叉点**：已进 split 判定链 |
| ② | classify | `split_rules.py:1390-1404` | `classify = "split"`（采样器唯一 `9`，有下游） | 同上 | **非分叉点** |
| ③ | `resolve_recipe` 命中路 | `split_rules.py:1413-1449`；`lookup` `:1182` | `lookup(276c925f3487d03e)` 命中在册配方（`data/comfy-split-leg/split_recipes/276c925f3487d03e.json`，mtime 2026-12-25 04:11:33）；`cut_payload_stale=False`、`cond_stale=False`、`payload_gate=True`、`replayable=True` → **直接回放，不走 derive** | 该配方 `cond: null`、`shape: {medium: "audio", disposition: "same_leg", edges: []}`、`source: "runtime:derive"` | **分叉点（实际执行路）**：回放的已是 `cond=null` 配方 |
| ③′ | derive 路（首次固化时） | `split_rules.py:1076-1153` | `derive` → `why="ok"`；`cond=null`；`shape={medium:"audio", disposition:"same_leg", edges:[]}`；`replayable=True` | REALRUN3（04:11:33，首固化）与 VERIFY5（12:55:24，回放）同图同 sig，行为同构 | **根因产生处**：`derive` 内 `cond = cond_split_info(g, s)`（`:1113`）返 None |
| ④ | cond_split_info | `split_rules.py:981-1053` | `cond_split_info(g,"9") = None`；逐环节复算：`refs={positive:[13,0], negative:[10,0]}`、`closure={7,10,13}`、采样器不在闭包内；消费扫描中 `13 -> 15 . seconds`（`15 ∉ closure`、`(15,seconds)` 非桥接边、`13 ∈ src_set`）→ 命中 `:1030-1031` `return None` | — | **根因环节**：TE 的标量输出喂给 D 侧空 latent 被当作「ref 源共享」判不可表达 |
| ⑤ | shape_cross_leg | `split_rules.py:287-352` | `shape_cross_leg(g,"9",None) = ("audio", [], same_leg=True)`；`cond=None` 时 `closure=set()`（`:315-316`），节点 15 `seconds` 源 `13 ∉ closure` → 同腿（`:348` 不命中）；`wiring_defect = ["C4"]`（健康连线型） | 缓存配方 `shape.disposition="same_leg"` | **连锁失效（非独立根因）**：因 ④ cond=None 而退化判 same_leg；若 cond 在位，源 13 ∈ 闭包将判跨腿边 → `scalar_return` |
| ⑥ | `run_split` 分叉 | `split_gateway.py:2267-2306` | —（静态推演） | legs `[["A",1101],["B",3001]]`、close `done`、lat_s 62.5；1101 A 图节点 `6、7、9、10、13、15、9001`（`apply_a` 形态），节点 15 连线原样；2001 零提交 | `h3_markers_in=False`（复算）；`recipe` 非 None 且 `recipe.get("cond")` 为假 → `:2306` `run_generic_ab`；**非** `:2300` passthrough（legs 非 full） |
| ⑦ | run_generic_tsplit 分叉① cond_cache | `split_gateway.py:3669-3709` | `cond_fingerprint(g, None)` 返 None（`:212-213` 第①型） | cond_cache `index.json` 18 条、无本轮 cfp、全部 `scalars` 缺位（实测读盘确认） | **未触达**：`cond=None` 配方根本不进 `run_generic_tsplit`；cond_cache 分叉① 与本轮无关 |
| ⑧ | tsplit 兜底触发（T 缺位 / apply_cond_t / validate_quiet） | `split_gateway.py:3711-3745` | `apply_cond_t` 对 `cond=None` 返 None（`:1290-1292`） | 前置门 2001 `/queue` 空、`SaveScalarProbe` 已注册 | **未触达**：兜底触发条件均在 tsplit 内部，本轮在进入前已分流 |
| ⑨ | 运行态代码版本 | git 历史 | — | HEAD `8c3b90d`（12:27）；`aa9edc7`（12-24 20:14，删闸收口）与 `2d16c88`（11:03，驻留准入）均在 HEAD 祖先链内；8080 提交时 PID 59456 启动于 09:25、已含两者 | **非分叉点**：删闸已装载，scalar_return 两阶段腿在岗；`cond_split_info` 的 ref-源共享判据自 `83f08d8`（12-16，TSPLIT 首版）起在册，`aa9edc7` 未触 split_rules.py |

## 二、根因机理（逐句对代码）

`cond_split_info`（split_rules.py:981-1053）的共享扫描（`:1023-1033`）：

```python
for nid in closure:
    for d, k, _oi in consumers_of(g, nid):
        if d in closure: continue
        if (d, k) in bridge_edges: continue      # 仅采样器的 positive/negative 入边豁免
        if nid in src_set:                        # ref 源（13/10）被闭包外节点消费
            return None                           # 「ref 源被共享＝不可表达」
        shared.add(nid)
```

本图消费面（离线复算逐边）：

- `13 -> 10 . conditioning`：`10 ∈ closure`，跳过；
- `13 -> 9 . positive`、`10 -> 9 . negative`：桥接边，豁免；
- **`13 -> 15 . seconds`：`15 ∉ closure`、非桥接边、`13 ∈ src_set` → 命中 `return None`**；
- `7 -> 13 . clip`：`13 ∈ closure`，跳过。

设计意图（`:1019-1021` 注释）是：ref 源若被 D 侧其他节点消费，T 腿摘走 TE 子树后 D 图会悬空，故判不可表达。**但本边的消费者是空 latent 节点 15，而 15 是 D 侧保留面（采样器祖先）——标量回传（scalar_return）正是为此形态设计的：T 腿探针读回 `seconds` 标量 → D 腿改写为字面量。** 判据把「shape 标量边」与「conditioning 共享边」一律按不可表达处理，等于在 `cond_split_info` 层先于 `shape_cross_leg` 截断了标量回传的立项条件：`derive`（`:1113`）先算 `cond`，`:1121` 再把 `cond=None` 喂给 `shape_cross_leg`，后者闭包退化为空集，`seconds` 连线无法判跨腿 → `same_leg` → 配方 `cond=null`。两判据的顺序耦合使「连线态应判 scalar_return」的设计预期在代码实际执行顺序下不可达。

**反事实复算（只读、未落盘）**：将节点 15 `seconds` 改为字面量 `120.0` 后，`cond_split_info` 正常返回 `{refs, closure:[7,10,13], carve:[7,10,13]}`，且 `shape_cross_leg` 仍判 `same_leg`（字面量本无跨腿边）——即字面量形态可进 tsplit 但不带标量回传；连线形态本应进 tsplit 且带 scalar_return，却在 cond 判据处被整体截断。两形态都不能触发标量回传链，VERIFY5 的失败形态由此闭合。

**缓存放大**：`resolve_recipe` 命中路对 `cond` 配方只做 `cond_stale` 对拍（`:1066-1073`，复算 `False`），因现形 `cond_split_info` 与在册 `cond=null` 一致（同一缺陷复现），旧配方被永久回放——REALRUN3（04:11）固化后，VERIFY5（12:55）及后续同 sig 提交均不重新 derive。修判据后需使 `cond_stale` 对拍失效或删配方以触发重新 derive（见修复方向）。

## 三、排除项（逐项有据）

- **split_switch**：`kind_task="split"` 实测在册（行 135238），申报面 `true`，`_weights_gate` 分段模闸源在岗；若为 False 则 kind 为 `passthrough`、legs 为 `full`，与实测两腿不符。
- **T 宿主缺位**：前置门 2001 `/queue` 空、探针已注册；且分流发生在 `run_split` 的 `recipe.get("cond")` 判据（`:2301`），`_aux_pick("T")`（`:3713`）从未被调用。
- **cond_cache**：`run_generic_tsplit` 分叉①（`:3669`）未触达；`cond_fingerprint` 的第六型（空 caption/lyrics）亦未触——本轮 caption/lyrics 非空，复算 `cond_fingerprint(g, cond)` 在 cond 在位时无此出口（本轮 cond=None 使其直接走第①型 None）。
- **ShapeHardFail**：复算 `derive`/`shape_cross_leg` 均不 raise（`wiring_defect` 仅 `C4` 识别级）；若炸穿，worker 收口为 `error`（`_lane_worker` `:4622`），与实测 `done` 不符。
- **代码版本**：`aa9edc7` 删闸已在 09:25 启动的 59456 进程之前入链（12-24 20:14），HEAD 祖先链确认；`split_rules.py` 自 12-24 `f75e1a4`（介质剖面）后未再改动，`cond_split_info` 判据自 TSPLIT 首版 `83f08d8`（12-16）起未变。

## 四、日志面缺位登记

网关 stdout 不落文件（VERIFY5 证据 §5 同登记），`run_split`/`resolve_recipe` 分叉无直接日志面；本定谳以「代码静态推演 + 离线纯函数复算（读数与在册配方文件逐字段一致）+ 实测痕迹（计量册、宿主 history、cond_cache 索引、宿主 console 日志 2001 末行 `got prompt` 停留在 12-24、1101 A 图提交序列）」三证闭合。宿主 console 日志未带时间戳行头，窗口归属以 history 条目 start 时间为准（证据 §4）。`data/comfy-split-leg/split_recipes/276c925f3487d03e.json` 为运行态在册配方（非 `.work/`，`GATEWAY_WORK` 指向 `data/comfy-split-leg`），其内容与离线 `derive` 读数逐字段一致，构成回放路的直接物证。

## 五、修复方向建议（只给方向与落点，不设计、不开票）

1. **判据豁免落点**：`split_rules.py` `cond_split_info` 共享扫描（`:1023-1033`）——为「ref 源的标量输出被 D 侧保留面节点（空 latent 类）的 shape_params 键消费」这一边形制增豁免（判据面应与 `media_profile.TE_SCALAR_OUTPUTS` / `shape_params` 对齐，而非仅豁免采样器桥接边），使连线态图的 `cond` 正常成形并交由 `shape_cross_leg` 判跨腿边。豁免后 `derive` 顺序（cond 先于 shape）可达 `scalar_return`；需同步评估 `cond_replayable`/`apply_cond_d` 对该边的改写覆盖（标量边在 D 腿由 `_rewrite_scalar_edges` 承接）。
2. **缓存自愈**：修后 `cond_stale` 对拍（`:1056-1073`）将现形新 `cond` 与在册 `cond=null` 判不等 → 自动走 derive 覆写（现有失效腿形制可承接），无需手工删配方；但须复跑确认 `store` 的 `replayable` 门（含 `cond_replayable`）对新配方放行。
3. **回归面**：`tests/selftest_media_profile.py`（shape 判据）、`tests/selftest_scalar_return.py`（两阶段腿）、`tests/selftest_comfy_split_parity.py`（`split_rules` 钉）与 TSPLIT 相关册须滚更；新增一枚「TE 标量输出喂空 latent shape 键」连线态夹具钉死 `cond` 非 None + `disposition=scalar_return`。
4. **不动面**：`run_split` 分叉结构（`:2301-2306`）、`run_generic_ab` 兜底语义、`_aux_pick` 等均非根因，不建议触动；REALRUN3 的 B 段准入水位问题已由 `2d16c88` 驻留准入 + AB 两腿准入时序票收窄（VERIFY5 B 段准入已通过），与本根因正交。
