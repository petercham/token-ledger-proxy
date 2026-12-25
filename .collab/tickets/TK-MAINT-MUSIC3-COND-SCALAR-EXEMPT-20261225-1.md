# 工单票：TK-MAINT-MUSIC3-COND-SCALAR-EXEMPT-20261225-1

- 票型：MAINT（维护修复·判据订正）
- 日期：2026-12-25
- 设计件：`.collab/architect/设计-music3-cond共享扫描标量边豁免-20261225.md`（架构席 music-cond-exempt-arch 出·候审计席审）
- 根因定谳：`.collab/evidence/MUSIC3-AB-FALLBACK-ROOTCAUSE-20261225.md`（11,838 B·只读调查席实证）
- 执行席：工程师席（施工）→ QA 席独立验收 → 主理人入链。审计席先审设计件再放行施工。

## 一、背景 / 定谳引用

music3 分段（VERIFY5）走 `run_generic_ab` 两腿兜底而非 `run_generic_tsplit` 三段标量链。定谳链：`cond_split_info`（`gateway/plugins/comfy_split/split_rules.py:981-1053`）共享扫描 `:1024-1032` 把节点 13（`MiniMaxMusic3TextEncode`）喂空 latent 节点 15（`EmptyMiniMaxMusic3LatentAudio`）的 `seconds` 连线判为「ref 源被共享」→ `return None` → `derive` `:1113` 先算 `cond`、`:1121` 把 `cond=None` 喂 `shape_cross_leg`，后者闭包退化为空集判 `same_leg` → 配方 `cond=null / disposition=same_leg / edges:[]` → `run_split`（`split_gateway.py:2301-2306`）直走 `run_generic_ab`。在册配方 `data/comfy-split-leg/split_recipes/276c925f3487d03e.json`（936 B，mtime 2026-12-25 04:11:33）经 `resolve_recipe` 回放永久放大。标量回传（T 腿探针读回 `seconds` → D 腿改写字面量）正是为此形态设计，判据把「shape 标量边」与「conditioning 共享边」一律按不可表达处理，等于在 cond 判据层先于 `shape_cross_leg` 截断了标量回传立项条件。

## 二、施工落点（写域：`gateway/plugins/comfy_split/split_rules.py` + `tests/`）

1. **新增纯函数 `_is_scalar_shape_edge(g, src, dst, key, oi, d_side)`**（`split_rules.py`，`cond_split_info` 之前）：签名含 `d_side` 形参直传，复用 `cond_split_info` `:1020` 已算的 `d_side = ancestors(g, s) | {s}`，两扫描共用同一 `d_side`、禁两处重算漂移。三要素全命中返 True——
   - 源侧：`media_profile.TE_SCALAR_OUTPUTS.get(g[src].class_type) == oi`；
   - 消费侧：`entry = media_profile.profile_entry(g[dst].class_type)` 且 `entry` 非 None、`entry["medium"]` 非 None、`not entry.get("self_contained")`，且 `key ∈ list(entry.get("shape_params") or []) + [media_profile.BATCH_KEY]`；
   - D 侧保留面：`dst ∈ d_side`（直传形参，禁按 `sampler` 复算 `ancestors` 双遍历）。
   纯判定、零 mutation、零读参数值、零类名后缀判据、零 IO。
2. **第一扫描豁免臂**（`:1028-1031`）：`bridge_edges` 豁免之后、`if nid in src_set` 之前插入 `if _is_scalar_shape_edge(g, nid, d, k, _oi, d_side): continue`。
3. **第二扫描豁免臂**（`:1040-1046` 分叉纠缠判据）：`return None` 之前插入同函数豁免臂（`continue`）。第二扫描 `:1043` 以 `_k`（键值）直传 `key` 形参，调用 `_is_scalar_shape_edge(g, nid, d, _k, _oi, d_side)`（非 `(d, k)` 键对、非入边元组整体，与第一扫描同参）。设计件 §3.2 推演：豁免第一扫描后 13 进 `carve`，第二扫描 `13 -> 15` 会命中 `:1046` 截断。施工须以 §三夹具 4 红/绿实证；若实证第二扫描不截断，订正臂可不落，但须在回流件留实证读数。
4. **零新面**：`derive` 顺序（`:1113` cond 先于 `:1121` shape）零改；`shape_cross_leg` 本体零改；`cond_stale` / `resolve_recipe` 失效腿零改；`media_profile.py` 登记表零改。

## 三、验收线

### 3.1 判据验收（新增夹具，落 `tests/selftest_media_profile.py` a3 段；`_synthetic_audio_graph` 既有夹具 `tests/selftest_media_profile.py:189-234`）

1. **ref 源直连连线态正向**：构造步骤钉死——先 `_synthetic_audio_graph(120.0, link_seconds=["13", 1])`，再 `del g["14"]` 摘除 combine 中转节点，最后 `g["9"]["inputs"]["positive"] = ["13", 0]`（cond 边输出 0）+ `15.seconds ← [13, 1]`（标量边输出 1）。`del g["14"]` 必需理由（审计复算坐实）：`14.conditioning_1/2 ← [13, 0]`，`14 ∉ closure`，输出 0 不豁免，`13 → 14.conditioning_1` 会先于 `13 → 15` 截断、cond 仍 None、夹具会红；`10.conditioning` 保留（`10 ∈ closure` 跳过）。预期：`cond_split_info` 非 None 且 `closure` 含 `13`；`derive` `shape.disposition == "scalar_return"` 且 `edges` 含 `{"node": "15", "input": "seconds", "src": "13", "src_index": 1}`。豁免前此形态 `cond=None`。
2. **字面量形态回归**：`seconds` 字面量 → `cond` 非 None + `disposition == "same_leg"` + `edges == []`。
3. **CONDITIONING 共享负向**：`15.seconds ← [13, 0]`（非标量输出喂 shape 键）→ `cond=None`；另夹具：标量输出喂非 shape 键 / 喂 ∉ 采样器祖先闭包节点 → `cond=None`。
4. **第二扫描豁免**：夹具 1 形态 `cond["carve"]` 含 `13` 且 `cond` 非 None。
5. **cond_stale 自愈**：`cond_stale` 对拍以形制同在册 `276c925f3487d03e.json` 的旧配方 dict（`cond: null`、`_diag.sampler="9"`）对夹具 1 图调用 → 断 `cond_stale` True；`resolve_recipe` 复跑须在 `main()` 的 `GATEWAY_WORK` setdefault 隔离（`tests/selftest_media_profile.py:596-601`）下执行（落 `.scratch/` 隔离目录、零仓内 `data/` 污染），断 `store` 返回 True 且新配方 `cond` 非 None、`shape.disposition == "scalar_return"`，落盘读数取 `store` 返回值、禁读 `data/` 在册件（`replayable` 门放行读数钉死——设计件 §4.2 倾向放行结论以此复跑为准；若 `store` 拒，订正面限于 `cond_replayable` 按 `shape.edges` 摘键模拟，静态门零 IO，禁引入读标量/探针语义）。
6. **wiring_defect 零漂移**：夹具 1 图 `_diag.wiring_defects == ["C4"]`。
7. **A3e 预期保留**（审计裁定 §六·7，不得改判）：`tests/selftest_media_profile.py:287-310` 现行预期 `cond=None` + `same_leg` + `edges:[]` 保留不改——首截断点 `13 → 14.conditioning_1`（输出 0 不豁免）先于 `13 → 15` 命中。施工复跑读数回报，禁单方改判。

### 3.2 既有册滚更

- `tests/selftest_scalar_return.py`：`_scalar_return_recipe`（`:127-136`）与 B1–B6 全量复跑零红（既有夹具 positive 经 14 中转，豁免前后预期不变）；B3 锚点③ 改写夹具复跑确认 `apply_cond_d` 剥离 `carve` 含 13 后 `_rewrite_scalar_edges` 覆盖。
- `tests/selftest_media_profile.py`：全量复跑零红（A1–A6，含 A3b/A3c/A3d/A3f/A3g/A3h、A4a–A4e）；A3e 预期保留不改（审计裁定）。
- `tests/selftest_comfy_split_parity.py`：`split_rules.py` PINNED 钉现算滚更（`git blob sha1` LF 归一：`git_blob_sha1(raw.replace(b"\r\n", b"\n"))`，现算载荷后现值）；`split_gateway.py` 零改钉不变；P0 目录闭集零变（零新文件）。
- `tests/selftest_termdom_rename.py`：`cond_split_info` / `cond_replayable` 断言面全量复跑零红；任一红格先归因再裁定，禁顺手改判。

### 3.3 炸穿律边界验收

- shape 连线源 ∉ 图内 → `ShapeHardFail(shape_unreachable)`（既有 A3d/A3f 复跑零红）。
- 探针读不到标量 / 注入悬空 / 改写目标缺位 → `shape_scalar_read_miss` / `shape_unreachable`（既有 `selftest_scalar_return.py` G2/G4 夹具复跑零红）：零 D 腿提交、零 passthrough、零近似字面量。

## 四、不动面（禁触清单）

- `split_gateway.py`：`run_split` 分叉 `:2301-2306`、`run_generic_ab` 兜底语义、`_aux_pick` `:2232`、`run_generic_tsplit` 全体（锚点①②③ `:2008-2112`、`:3729-3853`）、`apply_cond_t` / `apply_cond_d` / `_rewrite_scalar_edges` 本体——零改。
- `media_profile.py`：`TE_SCALAR_OUTPUTS` / `PROFILE` 登记表——零改。
- `shape_cross_leg`、`cond_stale`、`resolve_recipe` 失效腿形制——零改。
- `run_generic_ab`、`run_passthrough`——零改。

## 五、部署硬门

- 修复触及 `split_rules.py`（插件静态 import，无热重载）→ **8080 须重启装载**。重启为独立部署票动作，须用户确认；本票不含重启执行与生成任务提交。
- 真机验证前置门（验证席另票）：2001 探针已注册（`SaveScalarProbe`，前序 `TK-FEAT-SCALAR-RETURN-20261224-1` 删闸收口已验收在岗）；GPU1 free ≥ 16384 MiB（`vram_lines.d_floor_mib: 16384`，`gateway_safety_lines.yaml` 单读点）在册口径，现算读数，读数缺位 fail closed。
- 缓存自愈后首发同 sig 提交应落 `run_generic_tsplit` 三段腿（legs 含 `("T", 2001)`），非 `run_generic_ab` 两腿——验证判点。

## 六、交付物

- 施工回流件：落 `.collab/returns/engineer/`，含 §3.1 夹具 1–7 逐条读数、§3.2 四册复跑零红读数、parity 钉现算前后值、第二扫描实证读数、A3e 预期确认读数。
- QA 独立验收签：§3.1–3.3 全量独立复跑。
