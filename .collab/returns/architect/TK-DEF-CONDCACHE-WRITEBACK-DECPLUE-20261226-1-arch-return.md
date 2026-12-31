# TK-DEF-CONDCACHE-WRITEBACK-DECPLUE-20261226-1 架构回流件（2026-12-26）

设计已定：枚举边界=A 变体（`_00002_` 恰一点验回填，禁扫盘；`_00001_` 缺位 → `_00002_` 点验命中即回填 EMBEDS 后继续写回，两枚均缺才 `run_generic_ab`）；写回解耦为 `cfp` 非空且 `emb_names` 非空即尝试，逐枚独立兜底 + D 腿前置门 `set(emb_names) != set(refs)`。

- 席位：架构席 condcache-writeback-decouple-arch。全程只读代码核查
  （`split_gateway.py` :3527–3631 / :3761–4049、`:4191–4209`；
  `split_rules.py:197-259`；`cond_split.py:242-244`；既有票与自测册），
  唯一写操作为本轮三件文书；零代码改动、零进程操作、零提交、零 git 操作。
- 根因真源：`.collab/evidence/CONDCACHE-WRITEBACK-MECHANISM-INVEST-20261226.md`
  ——搬运缺位 :3940–3943 / 复制失败 :3951–3956 `return run_generic_ab`
  抢在写回段 :3969 之前；宿主缓存全命中时 `SaveConditioning` 不重执行、
  `_00001_` 缺位，`output/conditioning/` 仅 `_00002_`/`_00003_` 两对。
- 等价性依据（已读核）：`cond_fingerprint` 三族行全入（V 面值全量 +
  F 素材 sha256 全量 + S 结构半面），同 cfp ⇒ TE 输入面相同；落盘命名
  网关自定 `filename_prefix` 一处（`cond_split.py:242-244`）+ 宿主
  counter 自增律（`split_gateway.py:4191-4199`），同 `base` 前缀的
  `_NNNNN_` 枚为同一 prefix 的 counter 变体。故 `_00002_` 与本次 T 腿
  产出 conditioning 等价（与命中侧 cfp 取件同论证）。残留风险如实登记：
  cfp 不含权重文件字节摘要（V 族只入枚名）、AR-TE 抽样非确定性——
  命中侧已同类承认，本裁定不引入新类别，收紧属 cfp 整改另票。

## 交付件

| 件 | 路径 | md5 | 行数 | 字节数 |
|---|---|---|---|---|
| 设计文档 | `.collab/architect/设计-CONDCACHE-WRITEBACK-DECPLUE-20261226.md` | `74c1caa17e0dc48227e2cdb790b289f4` | 333 | 20487 |
| 施工票 | `.collab/tickets/TK-DEF-CONDCACHE-WRITEBACK-DECPLUE-20261226-1-writeback-decouple.md` | `7140253fc9d529b2b8a5dd4ccd06b8e2` | 174 | 10473 |

## 交付内容要点

- **根因复述**：搬运段 `return` 截断写回（非 `store` 拒存、非逐枚
  `copyfile` OSError）；未提交归因行改动为设计基准（QA 已验收「通过
  可部署，必补 0」，未提交），本票同批保留、只加落盘镜像，禁回退重做。
- **枚举边界裁定**：A 变体（单候选点验 `_00002_`）——否决 B（`os.listdir`
  / `glob` 破禁扫盘律）；`_00003_` 与更高序号一律不取（反推 counter
  自增律：预清理腿只删 `_00001_`，`_00002_` 为最早可回填候选，禁动态
  探测）；逐枚独立兜底（非候选 C 的整发兜底形制，单枚缺位 + 另一枚
  在位时部分写回）；回填不做大小 / hash / sig 校验（cfp 等价论证已含
  素材摘要；命中侧亦只 `isfile` 点验），盖章随回填走；回填失败记缺位集，
  两枚全缺才整发 `run_generic_ab`。
- **控制流新图与行级改动面**：搬运段 :3935–3964 逐枚独立化（两处
  `return` 改记缺位集 + 归因行 + `continue`）；写回入口 :3969 改
  `if cfp and emb_names:` / `elif cfp and not emb_names:` 整发兜底，
  段内逐字保留；新增 D 腿前置门于 :4009 后（`set(emb_names) != set(refs)`
  → `run_generic_ab`）；不抽函数。零改面：命中侧（:3795–3846）、
  `cond_cache_store` 定义体、sweep、`_stamp_te_sm` / `_read_te_sm` /
  `_te_sm_observe`、`split_rules.py`、`data/`、`plugin_declaration.json`。
- **归因行落盘化**：`_writeback_attribution(line)` 镜像 append 至
  `GATEWAY_WORK/cache/cond_cache/writeback-attribution.log`，写失败静默
  不 raise，stdout 打印逐字保留；覆盖写回段三行 + 新增搬运归因行
  （`transport missing` / `transport backfilled`）。
- **验收判据**：新增 `tests/selftest_condcache_writeback_decouple.py`
  四格 D1（`_00002_` 回填后 `store` 含两枚 + scalar_return 变体
  `scalars` 非空）/ D2（无既存件仍兜底、零 `store`）/ D3（搬运正常
  零漂移）/ D4（命中侧零影响回归）；parity/termdom 现算滚更；
  真机判据（部署后另验）：同指纹 2a89 复跑索引出现条目 → 再跑命中侧
  T 腿零提交、`legs` 仅 `[["D",1101],["B",3001]]`。

## 未证项（挂账）

1. 部署后真机判据（2a89 复跑索引回写 + 命中侧 T 腿零提交）——依赖
   施工 + 换件，验证席另验，本轮不含。
2. `cfp` 不含权重文件字节摘要、AR-TE 非确定性的残留风险——命中侧
   已同类承认，收紧属 cfp 构成整改另票。
