# QA 审计件：TK-MAINT-MUSIC3-COND-SCALAR-EXEMPT-20261225-1（music3 cond 共享扫描标量边豁免）

- 审计席：music-cond-exempt-audit（QA 席·只审不改）
- 日期：2026-12-25
- 待审件：
  - 设计 `.collab/architect/设计-music3-cond共享扫描标量边豁免-20261225.md`（22,492 B·Bash 自验一致）
  - 票 `.collab/tickets/TK-MAINT-MUSIC3-COND-SCALAR-EXEMPT-20261225-1.md`（7,627 B·Bash 自验一致）
  - 根因定谳 `.collab/evidence/MUSIC3-AB-FALLBACK-ROOTCAUSE-20261225.md`（11,838 B·Bash 自验一致）
- 证据基线：HEAD `8c3b90d` 祖先链；审计时 `git status` 显示 `gateway/plugins/comfy_split/{split_rules,split_gateway,media_profile}.py` 与 `tests/` 零改动（未跟踪件仅 `.collab/` 既有落盘面）。
- 方法：全文读三件后逐项现读代码（file:line 证据在列）；对在册配方 `data/comfy-split-leg/split_recipes/276c925f3487d03e.json`（936 B，mtime 2026-12-25 04:11:33）与提交图 `.scratch/MUSIC3-SPLIT-WINDOW-VERIFY5-20261225/submit_graph.json` 以宿主解释器离线纯函数复算（只读，未触任何宿主端口、零进程操作、零生成提交）；对 A3e 夹具形态与夹具 1 构造以 `tests/selftest_media_profile.py:189-234` `_synthetic_audio_graph` 复算。**审计席零生产代码改动、零票面改动、零重启、零生成提交。**

## 总裁定：带条件通过（CONDITIONAL PASS）

- 豁免判据三要素、两插入点、顺序耦合、D 腿承接、不动面、部署硬门：**设计推演与现码一致**，无打回级缺陷。
- 必补 **B1、B2 两枚**，均可由架构席在设计/票面闭合（B1 落点钉死、B2 夹具构造订正），**不得要求施工席改判**。
- **A3e 裁定：保留、预期不改**（详 §六·7；审计席独立复算已闭合截断点）。
- **cond_replayable 风险裁定：静态推演上门放行成立（PASS）**，但票面复跑要求须补全两点（B2 夹具 5 形制 + §四风险登记的订正面限保留），不构成打回。

---

## 一、必核项 1：豁免判据三要素与剖面真源对齐 — PASS

现读 `gateway/plugins/comfy_split/media_profile.py`：

| 设计/票引用 | 现码证据 | 核对 |
|---|---|---|
| `TE_SCALAR_OUTPUTS`（MiniMaxMusic3TextEncode → 1） | `media_profile.py:142-145`：`{"MiniMaxMusic3TextEncode": 1, "YuE2GenerateMusic": 1}` | 一致 |
| `profile_entry(class_type)` | `media_profile.py:170-173`：`PROFILE.get(class_type)`，未登记 → None | 一致 |
| `entry["medium"]` / `shape_params` / `self_contained` | `media_profile.py:91-93`：`EmptyMiniMaxMusic3LatentAudio` → `{"medium": "audio", "shape_params": ("seconds",), "time_unit": "秒", "self_contained": False}` | 一致 |
| `batch_size` 入集 | `media_profile.py:39` `BATCH_KEY = "batch_size"`；`split_rules.py:339` `shape_cross_leg` 同形制 `list(entry.get("shape_params") or []) + [media_profile.BATCH_KEY]` | 入集与跨腿判据遍历面同形制，合理 |
| 类名后缀特判残留 | `media_profile.py:11-13` 判据律明文「禁用类名字符串后缀判据」；`TE_SCALAR_OUTPUTS` / `PROFILE` 均为类名登记键查表 | 无后缀特判残留；`_is_scalar_shape_edge` 设计为纯查表判定 |

**结论**：三要素全部以剖面表/键集为真源，与现码字段名、登记值逐字对齐。设计 §2.2 条件 1（`== oi` 而非 `in`）正确收窄输出索引；条件 2 的 `medium 非 None ∧ self_contained False` 与 `shape_cross_leg:319/331` 的截断面同源，豁免不越过 `self_contained` 自产自洽面。

## 二、必核项 2：插入点行号与语义（第一/第二扫描）— PASS（带 B1 落点钉死）

现读 `split_rules.py:981-1053` `cond_split_info`：

- 第一扫描 `:1024-1032`：`bridge_edges` 豁免 `:1028-1029` 之后、`if nid in src_set: return None` `:1030-1031` 之前——设计 §2.1/票 §二-2 称 `:1028-1031`，行号与语义一致，插入位置在截断判据之前 ✓。
- 第二扫描 `:1040-1046`：`if nid not in carve_set: continue` `:1041-1042` → 消费者面 `if d == s or d in carve_set or d in a_strip_look: continue` `:1044-1045` → `return None` `:1046`。设计 §3.2 推演经独立复算成立：
  - 离线复算提交图：`d_side = ancestors(g,'9') | {'9'} = {6,7,9,10,13,15}`；`a_strip_look = descendants - {s} - (ancestors | {s}) = {20,21}`（合成夹具同形）；`15` 是采样器祖先（`latent_image` 上游），**∉ a_strip_look、∉ carve_set**（15 非 cond 闭包节点）。
  - 故仅豁免第一扫描时，`13` 进 `carve`（`carve = closure - shared`，`:1033`），第二扫描 `13 → 15.seconds` 命中 `:1046` 截断——**第二扫描确为额外截断点，同步订正必要** ✓。
- `_oi` 现行未用：`consumers_of` 返回 `(dst, input_key, out_index)`（`split_rules.py:809-815`），第一扫描 `:1025` 以 `_oi` 接收、第二扫描 `:1043` 亦以 `_oi` 接收——设计 §2.4「豁免臂须用上输出索引」与票 §二-1 形制可直接接上，无需改 `consumers_of` 契约。

**B1（必补·架构席闭合）**：第二扫描 `:1043` 循环变量为 `for d, _k, _oi in consumers_of(g, nid)`，键名以 `_k` 接收。设计 §3.2 / 票 §二-3 只写「`return None` 之前插入同函数豁免臂」，未钉死第二扫描须把 `_k` 改用 `k`（形参 `key`）后调用 `_is_scalar_shape_edge(g, nid, d, k, _oi)`。若施工按字面 `_k` 传入，`_is_scalar_shape_edge` 收到下划线形参名但值正确（`_k` 仍是键值）——实为值无误，但设计/票未明示「`_k` 即键值、调用形制与第一扫描同参」与 `d_side` 传参口径。**期望形制**：设计 §2.4 / §3.2 与票 §二-3 各补一句钉死：第二扫描豁免臂调用 `_is_scalar_shape_edge(g, nid, d, _k, _oi, d_side)`（`_k` 键值直用），且函数签名含 `d_side` 传参（票 §二-1 已写「`sampler` 由调用侧传入复用 `:1020` 已算 `d_side`」——此句须订正为 `d_side` 直传，避免施工再按 `sampler` 复算 `ancestors` 双遍历）。落点：设计 §2.4 末段 + §3.2；票 §二-1 / §二-3。

## 三、必核项 3：顺序耦合与 wiring_defect 零漂移 — PASS

- `derive` `:1113` `cond = cond_split_info(g, s)` 先于 `:1121` `shape_cross_leg(g, s, cond)`——现码一致；`shape_cross_leg:315-316` `closure = set(map(str, (cond or {}).get("closure") or [])) if isinstance(cond, dict) else set()`，cond 在位时闭包含 13；`:348` `str(v[0]) in closure` 命中 → `cross` 含边、`same = False`；`derive:1125` 写 `disposition="scalar_return"`。**顺序耦合解除、零顺序改动结论成立** ✓。
- `wiring_defect:412` 复调 `cond_split_info` 做 C2/C3 闭包限定——现码一致。C2/C3 循环 `:414-431` 要求 `lv = lins.get(k)` 为非连线字面量（`:429` `isinstance(lv, list)` → `continue`）；本图/夹具 1 `15.seconds` 为连线 `[13, 1]` → `continue` 不报 C2/C3。C4 判据 `:385-393` 与 cond 豁免无关（直接查 `TE_SCALAR_OUTPUTS` 对 `lins[k]` 连线）。离线复算现码提交图 `wiring_defect = ['C4']`；豁免后 `cond_split_info` 在位但 C2/C3 仍因 `lv` 连线 `continue`，**预期仍 `["C4"]`，零漂移结论成立** ✓。夹具 6 钉死正确。

## 四、必核项 4：缓存自愈与 cond_replayable 门 — PASS（风险裁定见下，复跑形制补入 B2）

- **cond_stale 自愈**：现读 `split_rules.py:1056-1073`，`:1067` `if bool(cur) != bool(rc): return True`。离线复算现码：提交图 `cond_split_info = None`、`cond_stale(g, 在册配方) = False`（与定谳件 §二「旧配方永久回放」一致）。修后 `cur` 非 None、册 `rc` 为 `cond: null`（现读在册配方逐字段：`cond: null`、`shape.disposition: "same_leg"`、`edges: []`）→ `bool` 翻转 → True → `resolve_recipe:1430` 失效腿 `pass` 落 derive → `store:1380-1384` `os.replace` 同 sig 覆写。**缓存自愈成立、无须手工删，设计 §4.1 结论成立** ✓。`cond_stale` 只比对 `bool` 与 `closure`/`carve` 面集、不读 `shape` 键——本案失效触发点为 `bool` 翻转，`shape` 面漂移随 derive 一并刷新，**无漏检** ✓。
- **cond_replayable 风险裁定（审计独立评估）**：现读 `:1340-1353`：模拟 `tg = apply_cond_t(...)`、`dg = apply_cond_d(apply_a(...), ...)` 后 `validate_quiet(tg)` 与 `validate_quiet(dg)` 零悬空才放行。`_strip`（`:1198-1208`）摘除 `gone` 集合源的入边键（`ins.pop(k, None)`），`15.seconds` 键被弹出而非留悬空引用；`validate_quiet`（`:1328-1337`）只遍历剩余入边查源缺位，键缺位不计悬空。豁免后 `carve` 含 13 → `apply_cond_d:1315` 以 `carve` 为摘除集 → `dg` 中 `15.seconds` 被摘除 → **门放行**。设计 §4.2「倾向放行」经独立逐句复核成立。**审计裁定：cond_replayable 对标量边形态放行，无须订正**。订正面限（设计 §4.2 末段：按 `shape.edges` 逐边摘键模拟、静态门零 IO、禁引入读标量/探针语义）保留在票 §三-5 作为复跑拒时的限界，合理——若施工复跑 `store` 拒，订正不得越出此限。
- **补入 B2（夹具 5 形制）**：设计 §7.1-5 / 票 §三-5 只钉「`cond_stale` True → `resolve_recipe` 落 derive 覆写（`store` 返回 True）」，未钉夹具落 harness 时的 `GATEWAY_WORK` 隔离口径。现读 `tests/selftest_media_profile.py:596-601` `main()` 已 `os.environ.setdefault("GATEWAY_WORK", SCRATCH/work)` 且 `recipes_dir()`（`split_rules.py:1176-1179`）经 `env.work_dir()` 读 `GATEWAY_WORK`（`env.py:101-103`）——**同 harness 内调用 `resolve_recipe` 落 `.scratch/` 隔离目录，零仓内 `data/` 污染**，可行。期望形制：票 §三-5 / 设计 §7.1-5 补明「夹具 5 以合成图 + 形制同在册 `276c925f3487d03e.json` 的旧配方 dict（`cond: null`、`_diag.sampler="9"`）调用 `cond_stale` 断 True；`resolve_recipe` 复跑须在 `main()` 的 `GATEWAY_WORK` setdefault 隔离下执行，断 `store` 返回 True 且新配方 `cond` 非 None、`shape.disposition == "scalar_return"`，落盘读数为 `store` 返回值而非读 `data/` 在册件」。架构席闭合，施工不改判。

## 五、必核项 5：D 腿承接（锚点①②③ / 两阶段腿）— PASS

现读 `split_gateway.py`：

- `:3655-3657` `_shape` / `_scalar_return` / `_shape_edges` 从 `recipe["shape"]` 读取 ✓；`:3729-3743` 未命中路 `apply_cond_t` 后 `_inject_scalar_probes(tg, _shape_edges)`，注入后 `validate_quiet(tg)` 非空 → `ShapeHardFail(shape_unreachable)`；`:3767-3775` `_read_probe_scalars` 读 `th["outputs"][probe_id]["scalar"][0]` → `rewrites` ✓；`:3682-3689` 命中路 `_scalars_to_rewrites(cond_cache_scalars_lookup(cfp), _shape_edges)`，缺子面炸穿 ✓。
- `_inject_scalar_probes` `:2008-2026` 形制 `{"value": [src, src_index]}`、固定 id `912<n>` ✓；`_read_probe_scalars` `:2029-2058` 缺 `scalar` / 元素非数值 → `shape_scalar_read_miss` ✓；`_rewrite_scalar_edges` `:2061-2082` 逐条 `dg[node]["inputs"][input] = value` + `validate_quiet` 兜底、缺 node → `shape_scalar_read_miss` ✓。
- D 腿 `:3838-3853`：`ag0 = apply_a(...)` → `dg = apply_cond_d(ag0, ...)` → `_scalar_return` 时 `if not scalar_rewrites: raise` 守卫 → `_rewrite_scalar_edges(dg, scalar_rewrites, _shape_edges)`。`apply_cond_d:1315` 以 `carve` 摘除 13 → `_strip` 摘除 `15.seconds` 键 → `_rewrite_scalar_edges` 对缺位键赋值无碍。**零补写结论成立** ✓；`apply_cond_d` 本体零改、`_rewrite_scalar_edges` 本体零改、`run_split` 分叉 `:2301-2306` 零改、`run_generic_ab` 兜底零改、`_aux_pick:2232` 零改均与现码一致。

## 六、必核项 6：验收夹具 7 枚逐枚审

| # | 夹具 | 审计核定 |
|---|---|---|
| 1 | ref 源直连连线态正向（`positive ← [13, 0]` + `15.seconds ← [13, 1]`） | **命门钉死成立**，但构造缺口见 **B2**：现 `_synthetic_audio_graph` 恒含节点 `14`（`ConditioningCombine`，`conditioning_1/2 ← [13, 0]`）且 `10.conditioning ← [13, 0]`。离线复算夹具 1 形态（`positive` 改 `[13, 0]` 后）`consumers_of(g,'13')` 含 `('14','conditioning_1',0)`、`('14','conditioning_2',0)`、`('10','conditioning',0)`——`14 ∉ closure`（closure = 采样器 cond 入边源的祖先 + 源 = `{7,10,13}`），输出 0 不满足豁免条件 1 → **第一扫描仍在 `13 → 14.conditioning_1` 截断，cond 仍 None**，夹具 1 会红。设计 §7.1-1 未点明 `14` 中转节点须摘除。**B2 期望形制**：设计 §7.1-1 / 票 §三-1 补明夹具构造＝`_synthetic_audio_graph(120.0, link_seconds=["13", 1])` 后 `g["9"]["inputs"]["positive"] = ["13", 0]` **且** `del g["14"]`（摘除 combine 中转，`10.conditioning` 保留——`10 ∈ closure`，`d in closure` 跳过，不影响），此时 `13` 消费面仅 `9.positive(0)`（桥接豁免）、`10.conditioning(0)`（闭包内）、`15.seconds(1)`（标量豁免）三边，cond 成形。`_synthetic_audio_graph` 注释 `:203-206` 本已预言「直连 positive 时 ref 源即 TE 节点，被 shape 连线共享 → `cond_split_info` 返 None」，但未预言 `14` 的独立截断作用——审计以复算坐实。 |
| 2 | 字面量形态回归 | PASS：`seconds` 字面量 → 无连线 → 第一扫描无 `13 → 15` 边，cond 非 None；`shape_cross_leg:341` 字面量 `continue` → `same_leg` / `edges == []`。与定谳件 §二反事实复算一致。 |
| 3 | CONDITIONING 共享负向 | PASS：`15.seconds ← [13, 0]` → 输出 0 ≠ 登记索引 1 → 条件 1 不备 → 截断 → `cond=None`。防豁免过宽有效。票 §三-3 另夹具「标量输出喂非 shape 键 / 喂 ∉ 祖先闭包节点 → `cond=None`」覆盖条件 2/3 负向，设计 §2.3 / §六边界表同形制 ✓。 |
| 4 | 第二扫描豁免（`cond["carve"]` 含 13） | PASS：钉死 §3.2 订正生效；若第二扫描未订正，`13` 进 `carve` 后 `13 → 15` 命中 `:1046` → `cond=None`，夹具红。 |
| 5 | cond_stale 自愈 + store 门 | PASS（形制补入 B2）：见 §四。 |
| 6 | wiring_defect 零漂移（`== ["C4"]`） | PASS：见 §三，C2/C3 因 `lv` 连线 `continue`，C4 与豁免无关。 |
| 7 | A3e 预期复跑（`tests/selftest_media_profile.py:287-310`） | **裁定：保留，预期不改**（`cond=None` + `same_leg` + `edges:[]`）。审计独立复算闭合：A3e 形态（`positive ← [13, 1]`，`seconds ← [13, 1]`）`consumers_of(g,'13')` 首截断点为 `('14','conditioning_1',0)`——`14 ∉ closure`、`(14, conditioning_1) ∉ bridge_edges`、`13 ∈ src_set`、输出 0 不豁免 → `:1030-1031` `return None`，**先于 `13 → 15` 命中**；即便 `13 → 15` 被豁免，`13 → 14` 输出 0 边仍截断，A3e 预期不变。设计 §2.3 的悬置判断（「唯一截断点实为 `13 → 15` 时翻转」）经复算排除——审计席裁定「保留、不改写预期」，施工复跑读数回报即可，禁单方改判（票 §三-7 已钉）。 |

**负向夹具防过宽核定**：夹具 3（输出 0 喂 shape 键）+ A3e（输出 0 喂 `14.conditioning_1`）双重钉死「非登记索引不豁免」；夹具 1 构造补 `del g["14"]` 后，正向与负向的唯一差异收敛为输出索引 0 vs 1，命门干净。**区别于既有 A3b positive 经 14 中转形态**：A3b（`:250-261`）`src_set = {14, 10}`，`13 ∉ src_set` 不截断——已覆盖「非 ref 源」形态；新夹具钉「ref 源直连」形态，设计 §7.1-1 的区分论证成立。

## 七、必核项 7：不动面与炸穿律边界 — PASS

- 票 §四 / 设计 §九 钉死：`run_split` 分叉 `:2301-2306`、`run_generic_ab` 兜底、`_aux_pick:2232`、`run_generic_tsplit` 全体（含锚点①②③ `:2008-2112`、`:3729-3853`）、`apply_cond_t` / `apply_cond_d` / `_rewrite_scalar_edges` 本体、`media_profile.py` 登记表、`shape_cross_leg` 本体、`cond_stale` / `resolve_recipe` 失效腿——零改。现码行号逐一对位一致 ✓。
- 炸穿律边界保留：`shape_cross_leg:343-347` 源 ∉ 图内 → `shape_unreachable`（设计 §3.3 / 票 §3.3 既有 A3d/A3f 复跑钉）；`:319-330` 表外类 → `shape_table_outside_cross_leg`（豁免条件 2 要求登记 medium，表外不豁免）；`:331-335` `self_contained` → `same_leg`（豁免条件 2 排除 `self_contained`）；源落 B/V 段（源 ∉ cond 闭包）→ `:348` 不命中 → `same_leg`；探针读不到 / 注入悬空 / 改写缺位 → `shape_scalar_read_miss` / `shape_unreachable` 炸穿（票 §3.3 既有 G2/G4 复跑钉）。设计 §六边界表六行逐行与现码判据对位 ✓。

## 八、必核项 8：部署硬门 — PASS

- 票 §五 / 设计 §八：`split_rules.py` 插件静态 import、无热重载 → 8080 须重启装载；重启为独立部署票动作、须用户确认；本票不含重启执行与生成任务提交 ✓。
- 验证前置门：2001 `SaveScalarProbe` 已注册（前序 `TK-FEAT-SCALAR-RETURN-20261224-1` 删闸收口验收在岗）；GPU1 free ≥ 16384 MiB（`vram_lines.d_floor_mib: 16384`，`gateway_safety_lines.yaml` 单读点）在册口径，现算读数、读数缺位 fail closed ✓；首发同 sig 应落 `run_generic_tsplit` 三段腿（legs 含 `("T", 2001)`）判点 ✓。

---

## 必补清单（架构席闭合，施工席禁改判）

- **B1**：第二扫描豁免臂调用形制钉死——设计 §2.4 末段 + §3.2、票 §二-1 / §二-3 补明：`_is_scalar_shape_edge(g, src, dst, key, oi, d_side)` 签名含 `d_side` 直传（复用 `:1020` 已算值、零重复遍历）；第二扫描 `:1043` 以 `_k`（键值）直传 `key` 形参、与第一扫描同参。期望形制即上一节所列。
- **B2**：夹具 1 构造与夹具 5 形制订正——
  1. 设计 §7.1-1 / 票 §三-1 补明：夹具 1 构造须 `del g["14"]`（摘 combine 中转）后 `positive ← [13, 0]`，否则 `13 → 14.conditioning_1` 输出 0 边先截断、cond 仍 None；`10.conditioning` 保留（`10 ∈ closure` 跳过）。
  2. 设计 §7.1-5 / 票 §三-5 补明：`cond_stale` 对拍以形制同在册 `276c925f3487d03e.json` 的旧配方 dict（`cond: null`、`_diag.sampler="9"`）；`resolve_recipe` 复跑在 `main()` `GATEWAY_WORK` setdefault 隔离下执行，断 `store` 返回 True 且新配方 `cond` 非 None、`shape.disposition == "scalar_return"`；落盘读数取 `store` 返回值，禁读 `data/` 在册件。

## 建议补（非必补，架构席酌定）

- 设计 §2.4 形态钉死代码块补 `d_side` 形参一行（与 B1 同步，避免施工按四参落码）。
- 票 §三-2 `selftest_media_profile.py` 全量复跑口径补一句「A3e 预期保留不改（审计裁定 §六·7）」，使施工回流件对照面无歧义。

## 审计纪律自证

- 审计席全程只读：全文读三件 + 现读代码 + 离线纯函数复算（宿主解释器导入 `split_rules`，未触宿主端口）；零生产代码改动、零票面改动、零进程重启、零生成提交。
- 审计件落 `.collab/audits/`，哈希链由日终对账 `reconcile-daily.py` 承接（本席不手改账本）。
