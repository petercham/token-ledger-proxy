通过可施工，必补 0

- 席位：QA 席 condcache-writeback-decouple-reverify（只读复审）
- 日期：2026-12-26
- 复审报告：`.collab/audits/QA复审-CONDCACHE-WRITEBACK-DECPLUE-修订1-20261226.md`
- 复审对象与现读复算 md5 / 行数：
  - 修订设计：`.collab/architect/设计-CONDCACHE-WRITEBACK-DECPLUE-20261226-修订1.md`，md5 `0adbcde0d3a84950680811b6d16c1506`，434 行
  - 修订票：`.collab/tickets/TK-DEF-CONDCACHE-WRITEBACK-DECPLUE-20261226-1-writeback-decouple-修订1.md`，md5 `ea305c283d2cc1261a61fcae619e4949`，235 行
  - 架构修订回流：`.collab/returns/architect/TK-DEF-CONDCACHE-WRITEBACK-DECPLUE-20261226-1-arch-revise-return.md`，md5 `9298e8a76c9ef55a162488376bd98618`，56 行
  - 原件（未动）：设计 `74c1caa17e0dc48227e2cdb790b289f4` 333 行；票 `7140253fc9d529b2b8a5dd4ccd06b8e2` 174 行

## 闭合判据（逐项现读核对，非转述修订回流口径）

- **B1 闭合**：D1 配方 `_scalar_return_recipe`（`tests/selftest_scalar_return.py:127-136`）、伪造 history `{"outputs": {"9121": {"scalar": [30.0]}, "9122": {"scalar": [2]}}}`（:194-196 / :380-382 / :538-540）、`_edges_two()`（:139-141）、`_rewrites_to_scalars` 往返值 `{"15.seconds": 30.0, "15.batch_size": 2}`（:341-345）逐一现读属实；9121/9122 映射经 `split_gateway.py:1987-2004` 按 edges 顺序注入核实；禁沿用既有四格 `_fake_wait` 空 outputs（`tests/selftest_condcache_writeback.py:129-131`）已明文。D4 钉死非 scalar_return 合成图（`_synthetic_audio_graph` 字面量 seconds / same_leg）、桩名单不含 `cond_cache_scalars_lookup`；命中侧 :3819 `if _scalar_return:` 短路经现读属实。
- **B2 闭合**：`_writeback_attribution` 落盘路径钉死 `os.path.join(CONDCACHE_ROOT, "writeback-attribution.log")`，`CONDCACHE_ROOT` 定义 `split_gateway.py:3312`、派生链 `env.py:106-110` `work_dir()`（`GATEWAY_WORK` 为先）现读属实；全篇无 `env.work_dir()` 第二派生源表述（仅定义引用与「禁另读」）。D2 断言读夹具内 monkeypatch 的 `gw.CONDCACHE_ROOT` 下 log、禁读真实索引目录、期望行 `transport missing @positive` / `@negative` 两行、写失败静默断言方式均已钉死。
- **B3 闭合**：设计 §2.1.1 与票 §④ 补登写侧增量面——`cond_cache_lookup` :3535 只守读侧、`cond_cache_store` :3576–3631 无同型名单门（现读属实）、回填件时点不可知、污染件/第三方手工投放件升格风险；裁定维持无加固的依据（毒件非空过存在性点验、`sig` 只存不释义 :3581-3582、回填件不携带可比对值）现读属实；明文登记「写侧无名单门」为已知增量风险、名单门扩写至写侧属另票；裁定无行级改动面、无新测试格，经 diff 核实为纯新增段。
- **无回归**：修订 1 与原件 diff 仅补登性增补（设计 113 增 12 删、票纯增补），控制流形状、行号锚点、等价性边界、D 腿前置门、零改面与首审已通过口径一致；原件 md5 未动。

## 纪律声明

本轮只读复审：未改任何代码与文书（除本复审报告与本回流件两件交付）、未杀进程、未向 8080/1101/2001/3001 提交、未做 git 写操作。施工席可按修订 1 设计与票开工。
