# TK-DEF-CONDCACHE-WRITEBACK-DECPLUE-20261226-1 QA 审计回流件

带条件通过，必补 3

- 席位：QA 席 condcache-writeback-decouple-qa（只读审计；唯一写操作＝本回流件 + `.collab/audits/QA审计-CONDCACHE-WRITEBACK-DECPLUE-20261226.md`；未改代码与文书、未杀进程、未向 8080/1101/2001/3001 提交、未做 git 写操作）
- 日期：2026-12-26
- 审计报告：`.collab/audits/QA审计-CONDCACHE-WRITEBACK-DECPLUE-20261226.md`（逐项结论与必补清单 B1–B3 详见该件）

## 审计对象（现读复算 md5 / 行数）

| 件 | 路径 | md5 | 行数 |
|---|---|---|---|
| 设计 | `.collab/architect/设计-CONDCACHE-WRITEBACK-DECPLUE-20261226.md` | `74c1caa17e0dc48227e2cdb790b289f4` | 333 |
| 施工票 | `.collab/tickets/TK-DEF-CONDCACHE-WRITEBACK-DECPLUE-20261226-1-writeback-decouple.md` | `7140253fc9d529b2b8a5dd4ccd06b8e2` | 174 |

- 架构回流：`.collab/returns/architect/TK-DEF-CONDCACHE-WRITEBACK-DECPLUE-20261226-1-arch-return.md`（64 行）
- 根因证据：`.collab/evidence/CONDCACHE-WRITEBACK-MECHANISM-INVEST-20261226.md`（87 行）

## 审计结论要点（现读证据）

1. **行号锚点**：`split_gateway.py` `run_generic_tsplit` :3761、搬运段 :3935–3964（return :3943/:3956）、写回段 :3969–4008（store :3999）、命中侧 :3795–3846（copy :3831）、预清理 :3894–3902、`cond_cache_store` :3576、counter 律 :4191–4199；`split_rules.py:197` 三族构成；`cond_split.py:242-244` 落盘命名；`env.py:102-103` EMBEDS——逐一现读对上，**无错位**。未提交归因行三行在工作树在位（diff 现读确认）。
2. **等价性**：cfp 三族全入属实（F 族仅 LoadImage/LoadAudio/LoadImageMask 三类素材摘要，权重只入 V 族面值）；同 base 前缀 `_NNNNN_` 为同一 prefix 的 counter 变体由 `cond_split.py:242-244`＋`:4191-4199` 支撑。命中侧三件套（`cond_cache_lookup` 键集全等＋`isfile` 点验、`cond_cache_scalars_lookup` 全查 edge_key、`apply_cond_d` 按 `emb_names` 回填）对回填件与现搬件一视同仁，无误用新通道。残留风险（权重字节、AR-TE）登记诚实、与命中侧同类。
3. **控制流**：两枚均缺经 `elif cfp and not emb_names` 整发 `run_generic_ab` 且零 store；部分成功只存活枚入 `keep_map`；D 腿前置门 `set(emb_names) != set(refs)` 无合法误伤面（`apply_cond_d` 缺键填 `""` 的静默半图口子由此堵死）；兜底语义零拒发/零炸穿保持。
4. **零改面**：写域白名单与零改面自洽，`_writeback_attribution` 落 store 定义体后可达，导入零新增，无遗漏必改点。
5. **归因行落盘**：落点与 `CONDCACHE_ROOT`（:3312）同父级、`GATEWAY_WORK` 注入对齐，未误用缺省；未提交归因行同批保留要求属实。
6. **测试与钉**：D1–D4 对齐根因触发面；parity/termdom 现算滚更规格成立；真机判据与 2a89 配方性质（scalar_return，部署证据 :44）及 legs 换算（:1498）对齐，可执行无歧义。

## 必补清单（编号 / 位置 / 具体改法）

- **B1** 设计 §5.1-1 / 票 §②-5-1（D1 scalar_return 变体）与 §5.1-4 / 票 §②-5-4（D4）：`_wait` 伪造 history 探针 scalar 形制未钉死（既有四格 `_fake_wait` 返空 outputs）；D4 配方 scalar_return 与否及 `cond_cache_scalars_lookup` 桩名单未钉死。**改法**：指明 D1 变体镜像 `tests/selftest_scalar_return.py` 的 scalar_return 配方与 `_wait` 伪造 history 形制（探针节点/输出键来源），断言 `store` 的 `scalars` 含对应 `edge_key`；D4 钉死非 scalar_return 合成图，或若用 scalar_return 则桩名单含 `gw.cond_cache_scalars_lookup`。票同步。
- **B2** 设计 §四 / 票 §②-4（归因行落盘化）与 §5.1-2（D2 断言）：helper 落盘路径派生源未钉死；D2 落盘归因行夹具读法未钉死。**改法**：`_writeback_attribution` 内部路径以模块级 `CONDCACHE_ROOT` 派生（`os.path.join(CONDCACHE_ROOT, "writeback-attribution.log")`），禁另读 `env.work_dir()`；D2 断言读夹具 `CONDCACHE_ROOT` 下该 log（非 stdout）。票同步。
- **B3** 设计 §2.1（残留风险登记）：未登记毒条目/过期件与第三方手工投放件被回填升格的风险——`_00002_` 为历史产出（时点不可知），回填写入新索引条目时命中侧名单门只守 `cond_cache_lookup` 读侧、store 写侧无同型门。**改法**：§2.1 补登 (a) 回填升格污染/手工件风险（写侧增量面，收紧属 cfp 整改/名单门扩写另票）；(b) 预清理只删 `_00001_` 时 `_00002_` 可能早于多笔，权重替换同权重残留。补登后「同类残留」结论保留但须明言 (a) 为写侧增量。

## 处置

必补 3 项均为规格钉死类（B1/B2）与风险登记类（B3），不触控制流形状。架构席订正设计/票三项补登后，施工席可开工；QA 以三项补登落位为复审闭合判据。本轮不施工、不部署、不入链。
