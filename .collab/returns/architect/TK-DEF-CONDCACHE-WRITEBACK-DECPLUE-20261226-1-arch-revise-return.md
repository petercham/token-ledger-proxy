# TK-DEF-CONDCACHE-WRITEBACK-DECPLUE-20261226-1 架构修订回流件（修订 1 · 2026-12-26）

修订 1 已落：B1 桩形制钉死 / B2 派生源钉死 / B3 写侧风险登记并裁定维持——控制流形状与原设计一致。

- 席位：架构席 condcache-writeback-decouple-arch（修订 1 订正席同席）。
  全程只读核查：审计报告 `.collab/audits/QA审计-CONDCACHE-WRITEBACK-DECPLUE-20261226.md`
  （带条件通过，必补 B1–B3）；探针形制现读 `tests/selftest_scalar_return.py`
  （`_scalar_return_recipe` :127-136、`_edges_two()` :139-141、B2a :194-196、
  B5 伪造 history :380-382、G1-G3 :538-540、`_rewrites_to_scalars` 往返
  :341-345）；派生链现读 `env.py:106-110`、`split_gateway.py:3312`；
  唯一写操作为修订 1 三件文书；零代码改动、零进程操作、零提交、零 git
  写操作。原设计与原票保留不动（md5 现算逐字未变，见下表）。

## 交付件

| 件 | 路径 | md5 | 行数 | 字节数 |
|---|---|---|---|---|
| 修订设计 | `.collab/architect/设计-CONDCACHE-WRITEBACK-DECPLUE-20261226-修订1.md` | `0adbcde0d3a84950680811b6d16c1506` | 434 | 27971 |
| 修订票 | `.collab/tickets/TK-DEF-CONDCACHE-WRITEBACK-DECPLUE-20261226-1-writeback-decouple-修订1.md` | `ea305c283d2cc1261a61fcae619e4949` | 235 | 15115 |
| 原设计（保留不动） | `.collab/architect/设计-CONDCACHE-WRITEBACK-DECPLUE-20261226.md` | `74c1caa17e0dc48227e2cdb790b289f4` | 333 | 20487 |
| 原票（保留不动） | `.collab/tickets/TK-DEF-CONDCACHE-WRITEBACK-DECPLUE-20261226-1-writeback-decouple.md` | `7140253fc9d529b2b8a5dd4ccd06b8e2` | 174 | 10473 |

## 补登内容

- **B1 · D1/D4 测试桩形制钉死**（设计 §5.1-1/§5.1-4、票 §②-5-1/§②-5-4）：
  D1 scalar_return 变体镜像 `selftest_scalar_return.py` 既有形制——
  配方 `_scalar_return_recipe`（双边连线源在 cond 闭包内）、`_wait`
  伪造 history `{"outputs": {"9121": {"scalar": [30.0]},
  "9122": {"scalar": [2]}}}`（9121=`15.seconds`、9122=`15.batch_size`），
  断言 `store` 的 `scalars` 逐字等于 `{"15.seconds": 30.0,
  "15.batch_size": 2}`；禁沿用既有四格 `_fake_wait` 空 outputs（会使
  `_read_probe_scalars` raise `shape_scalar_read_miss`）。D4 钉死
  **非 scalar_return 合成图**（字面量 `seconds`、shape `same_leg`），
  桩名单不含 `gw.cond_cache_scalars_lookup`——命中侧 :3819–3826 调用
  不触发，误装 scalar_return 配方漏桩炸穿面消除。
- **B2 · 派生源与 D2 读法钉死**（设计 §四、§5.1-2、票 §②-4、§②-5-2）：
  `_writeback_attribution` 落盘路径以**模块级 `CONDCACHE_ROOT`
  同父级派生**（`os.path.join(CONDCACHE_ROOT,
  "writeback-attribution.log")`，:3312），禁另读 `env.work_dir()`
  （`CONDCACHE_ROOT` 本身即由 `GATEWAY_WORK` 派生，以现读为准，
  单读数防时序分叉）；D2 断言读**夹具内 monkeypatch 的**
  `gw.CONDCACHE_ROOT` 下该 log（禁读真实索引目录、禁 stdout 冒充），
  期望落盘行 = 兜底前 `transport missing @positive` / `@negative`
  两行；「写失败静默」断言方式钉死（使 `open` 抛 `OSError` 或路径为
  目录 → 仍照常兜底、零 raise、零 `store`）。
- **B3 · 写侧风险登记并裁定维持**（设计 §2.1.1、票 §④）：补登回填件
  为历史产出（时点不可知）、污染件 / 第三方手工投放件升格风险与
  **读侧有门、写侧无门的不对称性**（`cond_cache_lookup` :3535 名单门
  只守读侧，`cond_cache_store` :3576–3631 写侧无同型门）。裁定
  **维持现状、无加固**：候选加固无可靠判据来源（毒件非空过存在性
  点验；`sig` 只存不释义、回填件不携带可比对值）；名单门仍是命中
  侧最后一道防线；明文登记「写侧无名单门」为已知增量风险，名单门
  扩写至写侧属另票。无行级改动面、无新测试格。

控制流形状（搬运逐枚独立 + 写回解耦判据 + D 腿前置门）、零改面、
验收判据与原设计一致，未动。
