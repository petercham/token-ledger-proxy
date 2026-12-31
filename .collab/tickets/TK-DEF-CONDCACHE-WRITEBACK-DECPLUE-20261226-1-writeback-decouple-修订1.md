# TK-DEF-CONDCACHE-WRITEBACK-DECPLUE-20261226-1 · cond_cache 写回与搬运缺位解耦 · 修订 1

> 修订 1：审计必补 B1-B3 补登，控制流形状与原票一致。
> 依据：`.collab/audits/QA审计-CONDCACHE-WRITEBACK-DECPLUE-20261226.md`
> （带条件通过，必补 3）。本修订仅补登三项：B1 D1 scalar_return 变体
> 探针 history 形制钉死 + D4 非 scalar_return 配方与桩名单钉死；
> B2 `_writeback_attribution` 落盘路径派生源钉死为模块级
> `CONDCACHE_ROOT` 同父级派生 + D2 落盘断言读法钉死；B3 写侧无名单门
> 登记为已知增量风险并裁定维持（无加固）。原票
> `.collab/tickets/TK-DEF-CONDCACHE-WRITEBACK-DECPLUE-20261226-1-writeback-decouple.md`
> 保留不动；本修订文件自包含全文。

## 票头

- 编号：TK-DEF-CONDCACHE-WRITEBACK-DECPLUE-20261226-1（修订 1）
- 类型：DEFECT（缺陷修复 · 写回段可达性：搬运缺位 `return` 截断写回）
- 提出席：架构席 condcache-writeback-decouple-arch（修订 1 订正席同席）
- 设计真源：`.collab/architect/设计-CONDCACHE-WRITEBACK-DECPLUE-20261226-修订1.md`
  （枚举边界裁定 = 候选 A 变体：`_00002_` 恰一点验回填，禁扫盘；
  修订 1 补登 B1-B3）
- 根因真源：`.collab/evidence/CONDCACHE-WRITEBACK-MECHANISM-INVEST-20261226.md`
  （搬运缺位 :3940–3943 / 复制失败 :3951–3956 `return run_generic_ab`
  抢在写回段 :3969 之前；宿主缓存全命中时 `SaveConditioning` 不重执行、
  `_00001_` 缺位；`output/conditioning/` 仅 `_00002_`/`_00003_` 两对）
- 承接：TK-DEF-CONDCACHE-WRITEBACK-20261226-1（写回归因行 + 四格自测，
  QA 已验收「通过可部署，必补 0」，**未提交**）——本票施工须**同批保留**
  该未提交改动（写回段归因行逐字保留、只加落盘镜像），禁回退重做；
  验收表述以「未提交改动并入本票」为准，禁称已入链。
- 写域白名单：
  - `gateway/plugins/comfy_split/split_gateway.py`：**仅**搬运段
    （现行 :3935–3964）、写回段入口与归因行落盘镜像（现行 :3969–4008
    邻域）、D 腿前置门新增（:4009 后）、新增模块级小函数
    `_writeback_attribution`（落于 `cond_cache_store` 定义体之后）。
  - `tests/`：新增 `tests/selftest_condcache_writeback_decouple.py`；
    滚更 `tests/selftest_comfy_split_parity.py` 与
    `tests/selftest_termdom_rename.py` 钉值（现算，见 §③-3）。
  - `tests/selftest_condcache_writeback.py`：仅当搬运循环重组触及夹具
    stub 面时允许滚更夹具（禁削弱断言，见设计 §3.4）。
- 明确不可写（零改面）：命中侧分叉①（:3795–3846）、`cond_cache_store`
  定义体（:3576 起）、`_condcache_sweep_locked`、`cond_cache_lookup`、
  `_stamp_te_sm`（:3672）、`_read_te_sm`（:3646）、`_te_sm_observe`
  （:3728）、`split_rules.py`、`data/`、`plugin_declaration.json`、
  `run_generic_ab` 本体、`_submit`/`_wait` 调用点。零进程操作、零提交、
  零 `/free`、零 `/interrupt`；部署 / 换件由主理人另裁。
- 承接人：工程师席（施工）→ QA 席（节点 4 独立验收）→ 主理人入链裁。

## ① 目标

让 cond_cache 写回不再被搬运缺位截断：宿主缓存全命中时 `_00001_`
缺位但同前缀 `_00002_` 既存件在位时，回填 EMBEDS 后照常进写回段、
索引回写（含 `scalars`）；搬运真正全缺时仍 `run_generic_ab` 两腿
兜底（零拒发、零炸穿）。写回判据解耦为 `cfp` 非空且 `emb_names`
非空即尝试；写回归因行落盘镜像，使下一轮实跑可回读定谳。

## ② 规格

### ②-1 搬运段逐枚独立化（:3935–3964）

现行逐 ref 循环内两处 `return run_generic_ab` 改为记缺位集 + 归因行
+ `continue`；逐枚独立，禁整发退出：

1. **推定点验**：`_00001_` 恰一点验（现行 :3938–3939 逐字保留）。
   缺位且 `cfp` 在位时，同一 `base` 前缀的 `_00002_` 恰一点验回填
   （禁 `os.listdir`/`glob`，禁探测 `_00003_` 及更高序号）。
   `cfp` 为空（tag 路）只点 `_00001_`，缺位即记缺位集。
2. **均缺位**：记入 `transport_missing`（新增循环外变量），落归因行
   `[gateway] condcache writeback transport missing @<key> <base> (presumed _00001_/_00002_ both absent)`，
   `continue`。`_00002_` 命中时落
   `[gateway] condcache writeback transport backfilled @<key> <base>_00002_`。
3. **复制失败**：`copyfile` `OSError` 同形记缺位集 + 归因行 + `continue`，
   不整发 `return`。
4. **命中 / 回填成功**：`emb` 命名（`cfp` 路 `facade_cfp_<cfp>_<pos|neg>.safetensors` /
   tag 路 `facade_<tag>_<pos|neg>.safetensors`）、`cond_src`/`cond_dst`
   追记、`emb_names[key] = emb`、`_t_host_sm` 盖章 `_stamp_te_sm`
   逐字保留。回填件与 `_00001_` 件同为 `COMFY_OUT/conditioning/` 源件，
   盖章同源同值不变。**不做大小 / hash / sig 校验**（设计 §2.4）。

### ②-2 写回段入口解耦（:3969）

现行 `if cfp:` 改为：

```
if cfp and emb_names:
    <现行写回段 :3970–4008 逐字保留（含未提交归因行）>
elif cfp and not emb_names:
    return run_generic_ab(job, recipe, lane)
```

段内 `keep_map` / `total_b` 累加、`store` 调用条件 `if keep_map`、
`scalars`/`sm` 传参（:3999–4003）、拒存清理臂（:4004–4008）逐字零改。
`cfp` 为空时写回段本就不执行（现行语义保留）。

### ②-3 D 腿前置门（新增于 :4009 后、:4010 前）

```
if set(emb_names) != set(refs):
    return run_generic_ab(job, recipe, lane)
```

恢复「到 D 腿必 `emb_names` 键集与 `refs` 全等」不变量（现行靠搬运
循环整发 `return` 保证，解耦后显式恢复）。部分写回时 `store` 已先行
演出，随后兜底——写回与兜底不互斥。`apply_cond_d` 本体零改。

### ②-4 归因行落盘镜像（设计 §四规格 · 修订 1 B2 钉死）

新增模块级小函数 `_writeback_attribution(line)`（落于 `cond_cache_store`
定义体之后、写回段可达的模块作用域）：落盘路径以**模块级
`CONDCACHE_ROOT` 同父级派生**——`os.path.join(CONDCACHE_ROOT,
"writeback-attribution.log")`（`CONDCACHE_ROOT` 定义于
`split_gateway.py:3312`，本身由 `env.work_dir()` 经 `GATEWAY_WORK`
环境变量派生，`env.py:106-110`）；helper 内部**禁另读
`env.work_dir()`**，只读模块级 `CONDCACHE_ROOT` 一处，避免加载时序
下两读数分叉。open/append/flush/close；写失败静默不 raise。覆盖面：
写回段三行（`copy failed` / `skipped: keep_map empty` /
`partial: keep_map=n/m`）+ 本票新增搬运归因行（`transport missing` /
`transport backfilled`）。stdout `print(..., flush=True)` 逐字保留，
落盘是镜像不是替换；禁改归因行文本。

### ②-5 测试规格（`tests/selftest_condcache_writeback_decouple.py`，新册）

夹具口径同 `tests/selftest_condcache_writeback.py`：`GATEWAY_WORK` 指
系统 temp，monkeypatch 执行腿 I/O 面与缓存门面（`_submit` / `_wait` /
`_aux_pick` / `run_generic_ab` / `cond_cache_lookup` / `cond_cache_store`
计数桩 / `cond_fingerprint` 固定 `cfp` 等），零仓内落盘、零活体提交，
try/finally 恢复原函数。至少四格：

1. **D1 回填后写回**：预置 `_00002_` 两枚（`_00001_` 缺位）、
   `cond_cache_lookup` 桩返 `None`（未命中路）。断言：`store` 恰 1 次、
   索引键集含 `positive`/`negative` 两枚、任务面续行（T+D 各 1 次
   `_submit`、零 `run_generic_ab`）。**scalar_return 变体（修订 1 B1
   钉死）**：夹具镜像 `tests/selftest_scalar_return.py` 既有形制——
   配方取该册 `_scalar_return_recipe(sr)`（:127-136，`link_seconds=
   ["13", 1]` / `batch_link=["13", 1]` 双边连线源在 cond 闭包内）；
   `_wait` 伪造 history 形制逐字镜像该册 B2a / B5 / G1-G3
   （:194-196、:380-382、:538-540）：
   `{"outputs": {"9121": {"scalar": [30.0]},
   "9122": {"scalar": [2]}}}`（9121 = `15.seconds` 边、9122 =
   `15.batch_size` 边，edges 形制见 `_edges_two()` :139-141）。
   断言：`store` 恰 1 次且 `scalars` 参数非空且与探针一致——逐字
   等于 `{"15.seconds": 30.0, "15.batch_size": 2}`（`_rewrites_to_scalars`
   往返形制见 `selftest_scalar_return.py:341-345`），回填路亦带
   `scalars`。禁沿用既有四格 `selftest_condcache_writeback.py` 的
   `_fake_wait` 空 outputs 形制（:129-131）：空 outputs 会使
   `_read_probe_scalars` raise `shape_scalar_read_miss`、测不出
   scalars 写入。
2. **D2 无既存件兜底**：`_00001_` 与 `_00002_` 均缺位。断言：
   `run_generic_ab` 恰 1 次、零 `store`、零 D 腿 `_submit`。
   **落盘断言读法（修订 1 B2 钉死）**：断言读**夹具内 monkeypatch
   的** `gw.CONDCACHE_ROOT` 下的 `writeback-attribution.log`
   （`os.path.join(gw.CONDCACHE_ROOT, "writeback-attribution.log")`，
   与 §②-4 派生源同口径），**不得读真实索引目录**、不得以 stdout
   捕获冒充落盘断言；期望落盘行 = 兜底前归因行 `transport missing
   @positive` 与 `transport missing @negative` 两行（逐枚落盘、随后
   `elif cfp and not emb_names:` 整发兜底）。「写失败静默」分支断言
   方式：夹具使 `open` 对该 log 路径抛 `OSError`（或令该路径为目录）
   → 断言流程仍照常续行至 `run_generic_ab` 兜底、零 raise、零
   `store`。
3. **D3 搬运正常零漂移**：`_00001_` 两枚在位。断言：`store` 恰 1 次、
   零回填归因行、任务面续行（既有四格 W3 亦覆盖，D3 新增断言面
   为回填归因行零出现）。
4. **D4 命中侧零影响回归**：`cond_cache_lookup` 桩返命中键集 +
   缓存根件在位。断言：`cache_hit=True`、T 腿零 `_submit`、零写回
   段执行（`store` 零调用）、D 腿续行。**配方与桩名单钉死（修订 1
   B1）**：D4 沿用**非 scalar_return 合成图**（`selftest_condcache_writeback.py`
   的 `_synthetic_audio_graph` 逐字镜像：字面量 `seconds`、shape
   `same_leg`）——`_scalar_return` 为假时命中侧 :3819–3826 的
   `cond_cache_scalars_lookup` 调用不触发，桩名单**不含**
   `gw.cond_cache_scalars_lookup`。理由：D4 断言面为命中侧零影响
   回归（T 腿零提交 / 写回段零执行 / D 腿续行），scalar_return
   命中侧改写属既有票验收面（`selftest_scalar_return.py` B4f/B4g），
   本票 D4 不扩断言面；误装 scalar_return 配方而漏桩会使命中侧
   :3825-3826 拿真实索引读数炸穿——钉死非 scalar_return 配方后
   该漏桩面不存在。桩名单：`_submit` / `_wait` / `_aux_pick` /
   `run_generic_ab` / `cond_cache_switch_face` / `cond_cache_disk_free` /
   `cond_cache_lookup` / `cond_cache_store` / `ditout_switch_face` /
   `_ab_leg_b` / `_ab_face` / `_condcache_presweep_presubmit` /
   `split_rules.cond_fingerprint`（同既有四格 `_STUB_NAMES` 面）。

## ③ 验收标准

1. **解耦判据可达**：D1 夹具下 `store` 恰 1 次且键集含两枚 +
   scalar_return 变体 `scalars` 非空；D2 夹具下 `run_generic_ab`
   恰 1 次且零 `store`；D3 夹具下零回填归因行、`store` 恰 1 次；
   D4 命中侧 T 腿零提交且 `store` 零调用。QA 独立复跑新册四格
   + `tests/selftest_condcache_writeback.py` 四格全绿。
2. **行为零漂移**：搬运正常路（D3）与既有四格 W3 断言逐字一致；
   `run_generic_ab` 兜底语义不变（全缺才兜底，零拒发、零炸穿）；
   `cond_cache_store` 定义体 / sweep / 命中侧消费口径零改（diff
   grep 自证）。
3. **写域闭集**：`git diff --stat` 仅 `split_gateway.py`（搬运 + 写回
   段邻域）+ `tests/`；`split_rules.py` / `data/` /
   `plugin_declaration.json` / 盖章与读声明与 `_te_sm_observe` 零改。
   未提交归因行改动同批保留（diff 中可见其在位，非回退重做）。
4. **parity / termdom 全绿**：`tests/selftest_comfy_split_parity.py`、
   `tests/selftest_termdom_rename.py`、`tests/selftest_scalar_return.py`
   独立复跑 exit 0；parity/termdom 钉为**现算**滚更值（执行席回流件
   附现算命令与新旧值，禁手写猜值）。
5. **真机判据（部署后另验，本票施工完工不等于闭合）**：
   - 同指纹 `2a89b75336ee5c5e6e48dbae` 复跑（宿主缓存已热）→
     索引出现 2a89 条目（`cond_cache/` 落 pos/neg 两枚、含
     `scalars`）、终态 done；落盘归因行含 `transport backfilled`；
   - 再跑一笔 cond_cache 命中侧：T 腿零提交、`legs` 仅
     `[["D",1101],["B",3001]]`。

## ④ 边界

- **禁**：改命中侧（分叉①）、`cond_cache_store` 定义体、sweep、
  `_stamp_te_sm` / `_read_te_sm` / `_te_sm_observe`；改 `split_rules.py`、
  `data/`、`plugin_declaration.json`；改 `cfp` 构成（权重字节摘要 /
  AR-TE 非确定性属另票）；引入 `os.listdir` / `glob` 等扫盘枚举面；
  动态探测 `_00003_` 及更高序号。
- **禁**：把搬运缺位改为 raise / 任务级错；把写回失败改为 raise /
  两腿兜底（写回失败属缓存面降级，任务面零扰动是既有裁定）；
  把 `_00001_` / `_00002_` 点验改为模糊 / 部分 / 近似命中（内核
  §4 命中语义律沿册）。
- **禁**：未提交写回归因行改动回退重做——本票同批保留并落盘化；
  为使测试变绿而削弱 D1–D4 断言或 monkeypatch 覆盖面。
- **已知增量风险明文登记（修订 1 B3 · 裁定维持、无加固）**：
  回填件为历史产出（时点不可知），若为污染件 / 第三方手工投放件，
  回填会将其升格为当前 `cfp` 的索引条目；命中侧名单门
  （`cond_cache_lookup` :3535）只守读侧，`cond_cache_store` 写侧
  **无同型名单门**——回填路新增「写侧无门把历史件升格为新条目」
  通道，命中侧读侧名单门仍是最后一道防线。加固候选（非空校验 /
  `store` 写入时 `sig` 校验）无可靠判据来源（毒件非空、过存在性
  点验；`sig` 只存不释义、回填件不携带可比对值），裁定维持现状、
  无行级改动面、无新测试格；名单门扩写至写侧属另票，须审计席复评
  `store` 拒存臂任务面零扰动语义后另开。施工席禁擅自在本票内加
  回填点验门（非空 / sig / mtime 任一）——该面无判据，属扩面。
- **禁**：手改 `index.json`、清盘、重启 8080、杀进程、发 `/free` /
  `/interrupt`、明文 key 入件。施工席零进程操作；部署 / 换件由
  主理人另裁。
- **落位**：临时工作物只落 `.scratch/TK-DEF-CONDCACHE-WRITEBACK-DECPLUE-20261226-1/`。
- **回流**：完工回执落 `.collab/returns/engineer/`，含 diff 锚点、
  四格自测读数、parity/termdom 现算新旧值；QA 验收签落
  `.collab/returns/qa/`。
