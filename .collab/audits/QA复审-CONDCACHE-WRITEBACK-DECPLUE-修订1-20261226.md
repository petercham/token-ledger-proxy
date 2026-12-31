# QA 复审 · cond_cache 写回解耦设计与施工票修订 1（B1–B3 闭合核）

- 席位：QA 席 condcache-writeback-decouple-reverify（只读复审；本轮唯一写操作＝本复审报告 + `.collab/returns/qa/` 回流件）
- 日期：2026-12-26
- 复审对象：
  - 修订设计：`.collab/architect/设计-CONDCACHE-WRITEBACK-DECPLUE-20261226-修订1.md`（434 行，md5 `0adbcde0d3a84950680811b6d16c1506`，现读复算一致）
  - 修订票：`.collab/tickets/TK-DEF-CONDCACHE-WRITEBACK-DECPLUE-20261226-1-writeback-decouple-修订1.md`（235 行，md5 `ea305c283d2cc1261a61fcae619e4949`，现读复算一致）
  - 架构修订回流：`.collab/returns/architect/TK-DEF-CONDCACHE-WRITEBACK-DECPLUE-20261226-1-arch-revise-return.md`（56 行，md5 `9298e8a76c9ef55a162488376bd98618`，现读复算一致）
  - 首审审计报告：`.collab/audits/QA审计-CONDCACHE-WRITEBACK-DECPLUE-20261226.md`（必补 B1/B2/B3 原文判据）
- 复审纪律：逐项现读修订件与标的源码核对，未转述修订回流口径；未改任何代码与文书、未杀进程、未向 8080/1101/2001/3001 提交、未做 git 写操作（`git status`/`git diff --no-index` 只读复核）。

## 〇 结论首行

**通过可施工，必补 0**。B1、B2、B3 三项必补全部闭合，引用行号与形制经现读核实属实；修订 1 与原件的 diff 仅为补登性增补（设计 113 增 12 删、票纯增补），控制流形状、行号锚点、等价性边界、D 腿前置门、零改面与首审已通过口径一致；原件 md5 未动（设计原件 `74c1caa17e0dc48227e2cdb790b289f4` 333 行、票原件 `7140253fc9d529b2b8a5dd4ccd06b8e2` 174 行，现读复算一致）。

## 一 B1 闭合核 · D1 scalar_return 探针形制钉死 + D4 非 scalar_return 配方与桩名单钉死

### 1.1 D1 配方形制（设计 §5.1-1 / 票 §②-5-1）

修订件钉死：配方取 `tests/selftest_scalar_return.py` `_scalar_return_recipe(sr)`（:127-136，`link_seconds=["13", 1]` / `batch_link=["13", 1]` 双边连线，derive 出 `shape.disposition == "scalar_return"`）。

现读核实：`tests/selftest_scalar_return.py:127-136` 函数体逐字与引用一致——`_synthetic_audio_graph(120.0, link_seconds=["13", 1], batch_link=["13", 1])`，`sr.derive(g)` 后断言 `why != "ok" or ... != "scalar_return"` 抛夹具预置失败。**属实**。

### 1.2 D1 `_wait` 伪造 history 与探针 id 映射

修订件钉死：`_wait` 伪造 history `{"outputs": {"9121": {"scalar": [30.0]}, "9122": {"scalar": [2]}}}`，镜像该册 B2a（:194-196）、B5（:380-382）、G1-G3（:538-540）；9121 = `15.seconds` 边、9122 = `15.batch_size` 边，edges 形制见 `_edges_two()`（:139-141）；断言 `store` 的 `scalars` 逐字等于 `{"15.seconds": 30.0, "15.batch_size": 2}`（`_rewrites_to_scalars` 往返形制见 :341-345）。

现读核实：
- `:194-196` `gw._read_probe_scalars({"outputs": {"9121": {"scalar": [30.0]}, "9122": {"scalar": [2]}}}, edges)`，断言读数 `{"15": {"seconds": 30.0, "batch_size": 2}}`（:197-198）。**属实**。
- `:380-382` B5 `_install_gated_stubs(gw, {"outputs": {"9121": {"scalar": [30.0]}, "9122": {"scalar": [2]}}})`。**属实**。
- `:538-540` G1/G3 同形伪造 history。**属实**。
- `:139-141` `_edges_two()`：首边 `{"node": "15", "input": "seconds", "src": "13", "src_index": 1}`、次边 `{"node": "15", "input": "batch_size", ...}`。**属实**。
- `:341-345` B4h 往返：`_rewrites_to_scalars({"15": {"seconds": 30.0, "batch_size": 2}})` == `{"15.seconds": 30.0, "15.batch_size": 2}`。**属实**。
- 9121/9122 映射推论经源码核实：`split_gateway.py:1987-2004` `_inject_scalar_probes` 按 `enumerate(edges)` 顺序以 `_scalar_probe_id(i)` 注入，首边（seconds）→ 9121、次边（batch_size）→ 9122；B1a（:152-155）断言两探针 `{"value": ["13", 1]}`。**属实**。
- `_read_probe_scalars` 调用点 `split_gateway.py:3918`（`_scalar_return` 为真时读 `th`）。**属实**。

### 1.3 D1 禁沿用既有四格 `_fake_wait` 空 outputs

修订件明文禁止沿用 `tests/selftest_condcache_writeback.py` 的 `_fake_wait` 空 outputs 形制（:129-131），理由：空 outputs 使 `_read_probe_scalars` raise `shape_scalar_read_miss`。

现读核实：`tests/selftest_condcache_writeback.py:129-131` `_fake_wait` 返 `{"outputs": {}}`。**属实**；`split_gateway.py:1992-1994` 注释确认读标量缺位炸穿语义为 `shape_scalar_read_miss`。禁止条落位正确。

### 1.4 D4 非 scalar_return 配方与桩名单

修订件钉死（设计 §5.1-4 / 票 §②-5-4）：D4 沿用非 scalar_return 合成图（`selftest_condcache_writeback.py` 的 `_synthetic_audio_graph`，字面量 `seconds`、shape `same_leg`）；`_scalar_return` 为假时命中侧 :3819–3826 的 `cond_cache_scalars_lookup` 调用不触发，桩名单不含 `gw.cond_cache_scalars_lookup`；并列桩名单 12 项（同既有四格 `_STUB_NAMES` 面）。

现读核实：
- `split_gateway.py:3791` `_scalar_return = _shape.get("disposition") == "scalar_return"`；命中侧调用 `cond_cache_scalars_lookup` 位于 :3819 `if _scalar_return:` 块内（:3825-3826）。非 scalar_return 时不触发。**属实**。
- `tests/selftest_condcache_writeback.py:72-74` 注释与函数：`_synthetic_audio_graph`「字面量 seconds·shape same_leg 非 scalar_return」；`:23` 头部同。**属实**。
- `_STUB_NAMES`（:104-110）共 17 名，含修订件所列 12 项（`_submit`/`_wait`/`_aux_pick`/`run_generic_ab`/`cond_cache_switch_face`/`cond_cache_disk_free`/`cond_cache_lookup`/`cond_cache_store`/`ditout_switch_face`/`_ab_leg_b`/`_ab_face`/`_condcache_presweep_presubmit`）且不含 `cond_cache_scalars_lookup`。修订件桩名单为其子集表述（另加 `split_rules.cond_fingerprint`），与「同既有四格 `_STUB_NAMES` 面」口径一致；漏列 `_pre_submit_calibrate` 等执行腿桩不影响 D4 命中的 `if _scalar_return:` 短路论证，且 D4 断言面为命中侧零影响回归。**闭合**（不计必补）。

**B1 结论：闭合。** D1 探针形制、history、断言值、探针 id 映射、禁空 outputs 条均现读属实；D4 配方与桩名单钉死依据（:3819 短路）属实。

## 二 B2 闭合核 · `_writeback_attribution` 派生源钉死 + D2 落盘断言读法钉死

### 2.1 派生源钉死（设计 §四 / 票 §②-4）

修订件钉死：落盘路径 `os.path.join(CONDCACHE_ROOT, "writeback-attribution.log")`，`CONDCACHE_ROOT` 定义于 `split_gateway.py:3312`；helper 内部禁另读 `env.work_dir()`；`CONDCACHE_ROOT` 本身即由 `GATEWAY_WORK` 经 `env.py:106-110` `work_dir()` 派生。

现读核实：
- `split_gateway.py:3312` `CONDCACHE_ROOT = os.path.join(env.work_dir(), "cache", "cond_cache")`。**属实**。
- `env.py:106-110` `work_dir()`：`d = os.environ.get("GATEWAY_WORK") or os.path.join(REPO_ROOT, ".work")`。**属实**，派生链与修订件表述一致（`env.work_dir()` 缺省仓根 `.work`、运行时注入 `.work/comfy-split-leg` 的口径首审已核 plugin_declaration.py:114-115）。
- 全篇检索：设计修订件与票修订件中 `env.work_dir()` 出现处均为「`CONDCACHE_ROOT` 定义引用」与「helper 禁另读」两类表述，无第二派生源表述（设计 :307-312、票 :110-112）。**属实**。

### 2.2 D2 落盘断言读法（设计 §5.1-2 / 票 §②-5-2）

修订件钉死：断言读夹具内 monkeypatch 的 `gw.CONDCACHE_ROOT` 下 `writeback-attribution.log`（`os.path.join(gw.CONDCACHE_ROOT, "writeback-attribution.log")`），不得读真实索引目录、不得以 stdout 捕获冒充；期望落盘行 = 兜底前归因行 `transport missing @positive` 与 `transport missing @negative` 两行；「写失败静默」断言方式钉死（monkeypatch 使 `open` 对该 log 路径抛 `OSError` 或令路径为目录 → 仍照常续行至 `run_generic_ab` 兜底、零 raise、零 `store`）。

现读核实：修订件两处表述逐字一致，期望行与搬运循环逐枚归因行形制（设计 §2.3 / 票 §②-1：`transport missing @<key> <base> ...`）对应，`@positive`/`@negative` 为 refs 键集（首审 §三-3 核实 `emb_names` 按 `sorted(refs)` 写入）。兜底前时序与新图一致（搬运循环落盘 → 写回入口 `elif cfp and not emb_names:` 整发兜底）。**属实**。

**B2 结论：闭合。**

## 三 B3 闭合核 · 写侧增量风险补登与裁定维持

修订件设计 §2.1.1 与票 §④ 补登：

- `cond_cache_lookup` :3535 只守读侧，`cond_cache_store` :3576–3631 无同型名单门。现读核实：`split_gateway.py:3535` `if fp in CONDCACHE_POISON_FP:` 锁外早退（定义体 :3527 起）；`cond_cache_store` 定义体 :3576-3631 全文无 `CONDCACHE_POISON_FP` 检查（:3581-3582 注释 `sig`「只存不释义」）。**属实**。
- 回填件历史产出时点不可知：预清理腿只删 `_00001_`（:3894-3902 首审已核）。**属实**。
- 毒件/第三方手工投放件升格风险：`CONDCACHE_POISON_FP` 名单 :3327 e0d8（现读 :3322-3327 注释确认）；第三方件「非网关校验对象」:4197-4199（首审已核 counter 律注释区）。**属实**。
- 裁定维持无加固的依据：候选加固无可靠判据——非空校验挡不住毒件（毒件非空、过存在性点验）、`store` 写入时 `sig` 校验无判据（`sig` 只存不释义、回填件不携带可比对值）。现读核实 `cond_cache_store` :3625 `sig` 仅 `ent.get("sig")` 沿旧值、注释 :3581-3582 只存不释义。**依据属实**。
- 明文登记「写侧无名单门」为已知增量风险、名单门扩写至写侧属另票：设计 §2.1.1 第 3 点 + 票 §④ 均明文登记，且票 §④ 明文禁施工席擅自加回填点验门（非空 / sig / mtime 任一）。**属实**。
- 核裁定是否引入新控制流改动或测试格：设计 §2.1.1 裁定句明文「无行级改动面，无新测试格」；diff 核实 §2.1.1 为纯新增段（+44 行），其余章节无改动引入控制流。**属实**。

**B3 结论：闭合。**

## 四 无回归核 · 控制流形状与首审锚点、原件 md5

1. **diff 面核**：`git diff --no-index` 原设计 → 修订 1：113 增 12 删，改动仅限——修订头注（+11 行）、§2.1.1 新增（+44 行）、§四派生源钉死（替换落点句）、§5.1-1 D1 钉死（替换原泛述句）、§5.1-2 D2 读法（追加）、§5.1-4 D4 钉死（追加）。原票 → 修订 1 票：票头与设计真源指向、§②-4 派生源钉死、§②-5-1/2/4 钉死、§④ B3 登记条，均为增补，§②-1~②-3 控制流规格、§③ 验收标准、零改面白纸逐字未动。**控制流形状未变**。
2. **锚点核**：搬运段 :3935–3964、写回段 :3969–4008、D 腿前置门落位 :4009 后、命中侧 :3795–3846、store 定义 :3576 起——修订件引用行号与现读代码（工作树未提交基线）逐一对上（本轮现读 :3935-4012、:3527-3631、:3805-3844 确认）。D 腿前置门、写回解耦判据 `if cfp and emb_names:` / `elif cfp and not emb_names:`、零改面清单与首审 §三/§四已通过口径一致。
3. **原件 md5 未动**：现读复算设计原件 `74c1caa17e0dc48227e2cdb790b289f4`（333 行）、票原件 `7140253fc9d529b2b8a5dd4ccd06b8e2`（174 行），与首审审计报告记录一致。
4. **工作树现状**：`git status` 仅 `split_gateway.py`、`tests/selftest_comfy_split_parity.py`、`tests/selftest_termdom_rename.py` 为 M（未提交承接票基线，与首审 §九一致）、`tests/selftest_condcache_writeback.py` 未跟踪、修订件均为未跟踪新增；本轮复审未改动任何文件。

## 五 结论

**通过可施工，必补 0。** B1、B2、B3 三项必补全部闭合，引用行号与形制经现读核实属实；修订 1 未动控制流形状与首审已通过锚点，原件 md5 未动。施工席可按修订 1 设计与票开工；QA 节点 4 验收以 D1-D4 四格 + 既有四格全绿为判据。
