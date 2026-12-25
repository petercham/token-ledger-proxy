# QA 复核：TK-MAINT-MUSIC3-COND-SCALAR-EXEMPT-20261225-1 审计必补 B1、B2 闭合复核

- 复核席：music-cond-exempt-reverify（审计复核席）
- 日期：2026-12-25
- 任务：复核架构席对审计必补 B1、B2 的闭合是否到位，确认后放行施工。只读复核——零改动、零重启、零提交。
- 依据件（Bash 自验字节数）：设计 `.collab/architect/设计-music3-cond共享扫描标量边豁免-20261225.md` 24,359 B ✓；票 `.collab/tickets/TK-MAINT-MUSIC3-COND-SCALAR-EXEMPT-20261225-1.md` 8,906 B ✓；审计件 `.collab/audits/QA审计-TK-MAINT-MUSIC3-COND-SCALAR-EXEMPT-20261225-1-20261225.md` 19,152 B ✓（均与主理人报数一致）。
- 现读代码锚点：`gateway/plugins/comfy_split/split_rules.py:1020`、`:1043`；`tests/selftest_media_profile.py:189-234`、`:287-310`、`:596-601`。

## 总裁定

**全部闭合 PASS——放行施工。** B1、B2 两枚必补逐项闭合，A3e 消歧与 `cond_replayable` 订正面限保留到位，未引入新漂移。施工席可按票面施工，施工后仍须 QA 独立验收。

## 逐项复核

### 1. B1 闭合（第二扫描豁免臂调用形制钉死）——PASS

| 核查点 | 落点 | 现读实证 |
|---|---|---|
| 设计 §2.4 代码块钉六参签名 `_is_scalar_shape_edge(g, src, dst, key, oi, d_side)` | 设计 :58 调用 `_is_scalar_shape_edge(g, nid, d, k, _oi, d_side)` | 与签名形制一致 |
| `d_side` 直传复用 `:1020` 已算值、两扫描共用禁重算 | 设计 :65「签名含 `d_side` 形参直传：复用 `cond_split_info` `:1020` 已算的 `d_side = ancestors(g, s) \| {s}`，两扫描共用同一 `d_side`，禁两处重算漂移（禁按 `sampler` 另算 `ancestors` 双遍历）」 | 代码 :1020 `d_side = ancestors(g, s) \| {s}` 属实 ✓ |
| 第二扫描 `:1043` 以 `_k` 键值直传 `key` 形参 | 设计 :65「第二扫描 `:1043` 循环变量 `for d, _k, _oi in consumers_of(g, nid)`，以 `_k` 键值直传 `key` 形参，调用 `_is_scalar_shape_edge(g, nid, d, _k, _oi, d_side)`」；设计 §3.2 :75 同文钉死 | 代码 :1043 `for d, _k, _oi in consumers_of(g, nid):` 属实 ✓ |
| 设计 §3.2、票 §二-1/§二-2/§二-3 同步 | 票 §二-1 :15 签名 + `d_side` 直传复用 `:1020`、两扫描共用禁重算；§二-2 :20 第一扫描 `_is_scalar_shape_edge(g, nid, d, k, _oi, d_side)`；§二-3 :21 第二扫描 `_k` 直传 | 与设计一致 ✓ |

审计件 B1 期望（审计 :94）四点全部落位。顺带：审计建议补 1（§2.4 代码块补 `d_side` 形参）已闭——:58 代码块含 `d_side`。

### 2. B2 闭合（夹具 1 构造 + 夹具 5 形制）——PASS

**夹具 1**（审计 :96）：

- 设计 §7.1-1 :135 钉死三步顺序：先 `_synthetic_audio_graph(120.0, link_seconds=["13", 1])` → 再 `del g["14"]` → 最后 `g["9"]["inputs"]["positive"] = ["13", 0]` + `15.seconds ← [13, 1]`；理由齐备：`13 → 14.conditioning_1` 输出 0 不满足豁免条件 1 会先于 `13 → 15` 截断；`10.conditioning ← [13, 0]` 保留因 `10 ∈ closure`（`d in closure` 跳过）。
- 票 §三-1 :28 同步钉死三步顺序与理由。
- 现读夹具核实：`tests/selftest_media_profile.py:189-234` 定义属实；`14` 为 `ConditioningCombine`，`conditioning_1/2 ← [te_id, 0]`（:210-212）；`10` 为 `ConditioningZeroOut`，`conditioning ← [te_id, 0]`（:219-220）。理由与代码一致 ✓。

**夹具 5**（审计 :97）：

- 设计 §7.1-5 :139 补明：旧配方 dict 形制 `cond: null`、`_diag.sampler="9"`；`resolve_recipe` 复跑在 `main()` 的 `GATEWAY_WORK` setdefault 隔离下执行（引 `tests/selftest_media_profile.py:596-601`，落 `.scratch/` 隔离目录、零仓内 `data/` 污染）；断 `store` 返回 True 且新配方 `cond` 非 None、`shape.disposition == "scalar_return"`；落盘读数取 `store` 返回值、禁读 `data/` 在册件。
- 票 §三-5 :32 同步补明全部要点。
- 现读核实：`tests/selftest_media_profile.py:596-601` 属实——`main()` 内 `os.environ.setdefault("GATEWAY_WORK", os.path.join(SCRATCH, "work"))`（:601）✓。

### 3. A3e 消歧写入——PASS

- 设计 §7.2 :144：A3e 预期保留不改（`cond=None` + `same_leg` + `edges:[]`），首截断点 `13 → 14.conditioning_1` 输出 0 不豁免先于 `13 → 15` 命中。
- 票 §三-7 :34：同文保留、禁单方改判；票 §三-2 :39 亦补「A3e 预期保留不改（审计裁定）」。
- 现读核实：`tests/selftest_media_profile.py:287-310` A3e 现行预期 `cond=None` + `same_leg` + `edges == []`（:296-299）属实。
- 顺带：审计建议补 2 已闭。

### 4. `cond_replayable` 订正面限保留——PASS

票 §三-5 :32 仍保留：「若 `store` 拒，订正面限于 `cond_replayable` 按 `shape.edges` 摘键模拟，静态门零 IO，禁引入读标量/探针语义」。设计 §4.2 :97 同文。未被 B1/B2 订正吞没 ✓。

### 5. 闭合未引入新漂移——PASS

- `git status` 无任何已跟踪文件被修改（设计/票/审计件均为未跟踪新文件），`split_rules.py`（mtime 2026-12-24）与 `tests/selftest_media_profile.py`（mtime 2026-12-24）零改动——架构席闭合只动文档，未触代码。
- 现读设计/票全文：豁免三要素（§2.2）、验收线（§七 / §三）、不动面（§九 / §四）、部署硬门（§八 / §五）与审计初审 PASS 面一致；改动面只限 B1/B2 落点（§2.4、§3.2、§7.1-1、§7.1-5、§7.2、票 §二-1/§二-2/§二-3、§三-1/§三-5/§三-7）与两项建议补，未擅改豁免判据、验收线、不动面或部署硬门。

## 复核纪律自证

- 全程只读：Bash 字节数自验 + 全文读设计/票 + 审计件必补段 + 现读 `split_rules.py:1010-1059`、`tests/selftest_media_profile.py:180-319`、`:580-623` + `git status` 改动面核查；零生产代码改动、零文档改动（除本复核件）、零进程重启、零生成提交。
- 本复核件落 `.collab/audits/`，哈希链由日终对账承接（本席不手改账本）。
