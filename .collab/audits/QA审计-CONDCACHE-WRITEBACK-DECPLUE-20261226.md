# QA 审计 · cond_cache 写回与搬运缺位解耦设计与施工票

- 席位：QA 席 condcache-writeback-decouple-qa（只读审计；本轮唯一写操作＝本审计报告 + QA 回流件）
- 日期：2026-12-26
- 审计对象：
  - 设计：`.collab/architect/设计-CONDCACHE-WRITEBACK-DECPLUE-20261226.md`（333 行，md5 `74c1caa17e0dc48227e2cdb790b289f4`，现读复算一致）
  - 施工票：`.collab/tickets/TK-DEF-CONDCACHE-WRITEBACK-DECPLUE-20261226-1-writeback-decouple.md`（174 行，md5 `7140253fc9d529b2b8a5dd4ccd06b8e2`，现读复算一致）
  - 架构回流：`.collab/returns/architect/TK-DEF-CONDCACHE-WRITEBACK-DECPLUE-20261226-1-arch-return.md`（64 行）
  - 根因证据：`.collab/evidence/CONDCACHE-WRITEBACK-MECHANISM-INVEST-20261226.md`（87 行）+ 部署证据 `.collab/evidence/CONDCACHE-WRITEBACK-DEPLOY-VERIFY-20261226.md`
- 审计纪律：全部结论以本席现读代码为准，未转述设计口径；未改代码与文书、未杀进程、未向 8080/1101/2001/3001 提交、未做 git 写操作（`git status`/`git diff` 只读复核工作树现状）。

## 〇 结论首行

**带条件通过，必补 3**（编号 B1–B3，详 §八）。设计控制流方向成立：搬运缺位截断写回的根因现读坐实，逐枚兜底 + 写回解耦 + D 腿前置门的形状可施工且不破零拒发/零炸穿语义；未发现阻断性事实错误。必补 3 项均属「规格须再钉死后施工可开工」的缺口：D1/D4 夹具可执行性（scalar 探针 `_wait` 伪造面未钉死、命中侧夹具需桩 `cond_cache_scalars_lookup`）、真机判据 §5.3-1 落盘归因行断言的落盘口径（`GATEWAY_WORK` 注入与 helper 内部读数方式须钉死）、毒条目/过期件残留风险未登记。

## 一 审计要点 1 · 行号锚点真实性（现读核对）

| 锚点（设计/票引用） | 现读核对结果 |
|---|---|
| `split_gateway.py` `run_generic_tsplit` :3761 | **属实**（def 在 :3761） |
| 搬运段 :3935–3964、提前 return :3943 | **属实**（循环 :3935；`return run_generic_ab` :3943 与 :3956 两处；段尾盖章 :3963–3964） |
| 写回段 :3969–4008、store 调用 :3999 | **属实**（`if cfp:` :3969；`cond_cache_store` 调用 :3999–4003；拒存清理臂 :4004–4008） |
| 命中侧 :3795–3846、copy :3831 | **属实**（分叉① 注释 :3795；`shutil.copyfile` :3831；判缺降级复位 :3846） |
| 预清理腿 :3894–3902 | **属实**（`_condcache_presweep_presubmit([...])` :3897–3902） |
| `cond_cache_store` 定义 :3576、lookup :3527、scalars_lookup :3554 | **属实** |
| `_stamp_te_sm` :3672 / `_read_te_sm` :3646 / `_te_sm_observe` :3728 / sweep :3478 | **属实** |
| counter 律 :4191–4199 | **属实**（注释逐字镜像 `get_save_image_path` basename＋`_%05d`＋counter＝最大值＋1） |
| `split_rules.py:197` `cond_fingerprint`、三族构成 :203–259 | **属实**（V 行 :249、F 行 :260、S 行 :240；摘要截断 :264–265） |
| `AR_TE_CLASSES` :136-140 | **属实** |
| `cond_split.py:242-244` 落盘命名 | **属实**（`SaveConditioning` 节点注入 `filename_prefix=emb_prefix`） |
| `env.py:102-103` EMBEDS | **属实**（`def embeds()` :102–103；`comfy_out()` :91–92 同形） |
| `plugin_declaration.py:114-115` 注入 | **属实**（`RUNTIME_ENV` COMFY_ROOT / GATEWAY_WORK 注入） |
| `CONDCACHE_ROOT` :3312 | **属实**（`os.path.join(env.work_dir(), "cache", "cond_cache")`） |
| `ledger_watchdog.py:1193` / :1229–1230 | **未复核**（架构席回流称已读，本席本轮只读核 split_* / env / plugin_declaration / 证据件；该锚点不构成施工规格面，归因行落盘化论证不依赖其行号精度，**不计必补**，但回流件称其已读核——施工席按 §四规格落盘即可） |

**结论：锚点无错位。** 设计 §一/§二/§三 引用的全部行号经现读逐一对上，含未提交归因行在位（现读 diff：`split_gateway.py` 18 行增改，`writeback copy failed` / `skipped: keep_map empty` / `partial` 三行在 :3981/:3987–3992，mtime 与工作树 M 态与部署证据 §一一致）。

## 二 审计要点 2 · 等价性依据是否成立

**2.1 cfp 三族全入 —— 属实，但须说清覆盖边界。** 现读 `cond_fingerprint`：V 族 closure 内逐节点逐键非连线入参全入（:245–249，含 `clip_name`/`ckpt_name`/lora 枚名/权重值/bpm/duration 等面值）；F 族仅 `CONDCACHE_FILE_REF_CLASSES` 三类（`LoadImage`/`LoadAudio`/`LoadImageMask`，:164–165）具名键做 sha256 全量摘要（:252–260）；S 族 `class_type`＋连线边（:235–240）。设计 §2.1 对三族的描述与代码一致。

**2.2 「同 base 前缀 _NNNNN_ 枚为同一 prefix 的 counter 变体」—— 由代码支撑。** 落盘名网关自定一处（`cond_split.py:242-244` 注入 `filename_prefix`）；宿主落盘律注释镜像（:4191–4199）。未命中路 `prefix_pos/prefix_neg` 构造（:3864–3865）含 `cfp` 字面＋正/负臂后缀，故同 base ⇒ 同 cfp 且同臂。`_00002_` 与 `_00001_` 区别仅 counter 序号——推论成立。

**2.3 残留风险登记 —— 诚实且与命中侧同类，核实无误。** `cfp` 不含 TE 权重**文件字节摘要**：现读确认 `CONDCACHE_FILE_REF_CLASSES` 仅素材三类，`ckpt_name`/`clip_name` 只入 V 族面值（:249），权重同名换内容不改 cfp——设计 §2.1「残留风险登记」属实。AR-TE 抽样非确定性属实（`AR_TE_CLASSES` :136–140 注释「离散抽样·非确定性前向」）。命中侧同样按 cfp 字面全等取件、不比内容（:3818 键集全等即命中，`cond_cache_lookup` 仅 `isfile` 点验 :3546–3548），故回填件与命中侧同类残留、未引入新类别——**设计对「不引入新类别」的断言成立**。

**2.4 `_00002_` 回填后写回的条目能否被命中侧误用为不同 TE 产出 —— 现读核对命中侧消费口径。** 命中侧三件套：`cond_cache_lookup(cfp)` 按 fp 字面取索引条目、键集与 `refs` 全等才命中（:3818），逐枚从缓存根 `copyfile` 至 EMBEDS（:3831）；`_scalar_return` 时 `_scalars_to_rewrites(cond_cache_scalars_lookup(cfp), _shape_edges)`（:3825–3826）按 `edge_key` 全查、缺任一键即 `ShapeHardFail`（:2081–2086）；`apply_cond_d(ag0, recipe, emb_names)` 按 `refs` 逐枚 `emb_names.get(key, "")` 回填（`split_rules.py:1369–1374`）。回填件与现搬件经同一 `emb` 命名（`facade_cfp_<cfp>_<pos|neg>.safetensors`）入同一 `emb_names`，写回段与 store 传参（:3999–4003）零分叉——命中侧对回填件与现搬件**一视同仁**，消费口径无差别。误用风险即 §2.3 已登记的 cfp 残留风险本身（权重换内容/抽样分叉），非回填引入的新通道。

**2.5 未登记残留风险（计必补 B3）。** 设计 §2.1 只登记权重字节与 AR-TE 两类，未登记两类与回填直接相关的风险：
- （a）**毒条目/过期件**：`_00002_` 是上一笔同 cfp 产出，但若该件为污染件（第六型空文本毒条目 e0d8 同族——`CONDCACHE_POISON_FP` 名单 :3327），回填会把毒件写进新索引条目，命中侧名单门只挡 `cond_cache_lookup`（:3535），挡不住写回新落的同 fp 条目（store 本身无名单门，:3576 起定义体无该检查）。现行搬运路 `_00001_` 由本笔刚提交的 T 腿产出（宿主缓存命中除外），回填路则把**任意历史件**升格为当前条目，风险面比命中侧多一层「写回自产污染」。
- （b）**预清理腿只删 `_00001_` 的边界推论不完备**：设计 §2.2 断言 `_00002_` 为「最早可回填候选」，但预清理腿（:3897–3902）每次提交前都删 `_00001_`，故 `_00002_` 的 mtime 可能早于数笔；若期间 cfp 配方（closure 面）未变但宿主侧模型文件被替换，件仍被回填——此点与 §2.3 权重残留同源，设计未明言「回填件的产出时点不可知」。

两点均非阻断（命中侧同类残留已承），但须在设计 §2.1 残留风险登记中补登，否则施工席/验收席无据可查。

## 三 审计要点 3 · 控制流新图是否封闭

逐项核对新图（设计 §3.1 / 票 §②-1~②-3）：

1. **两枚均缺时仍走 `run_generic_ab` 且零 `store`** —— **成立**。新图：搬运循环记缺位集不 return；写回入口 `elif cfp and not emb_names:` 整发 `run_generic_ab`，且该 elif 在 `if cfp and emb_names:` 之前判定，`store` 仅在写回段内（:3999）——`emb_names` 空时写回段整体不进，零 store。D2 格断言对齐。
2. **`keep_map` 部分成功时写回只存活枚** —— **成立**。写回段内逐枚 try/except 续行、失败不入 `keep_map`（现行 :3971–3975），`if keep_map` 才 store（:3999）；新设计段内逐字保留。部分写回时 `store` 只收 `keep_map`——W2 格现读已钉死该语义，新图不改。
3. **D 腿前置门误伤面** —— **核实无误伤**。`refs` 由配方 `cond.refs` 构成（:3781），`emb_names` 键集由搬运循环按 `sorted(refs)` 逐枚写入（:3959）。正常路下二者恒全等（现行靠整发 return 保证）；解耦后前置门（:4009 后）仅在缺位集非空时触发——无合法不等情形。`apply_cond_d` 对缺键填 `""`（`split_rules.py:1373`），前置门正是堵此静默半图入 D 腿的口子，位置（写回段之后、:4010 `job.phase = "D@D"` 之前）正确。
4. **`run_generic_ab` 兜底语义与零拒发/零炸穿** —— **保持**。三处兜底点（搬运全缺、D 前置门、既有 D 腿 `dg is None` 等）均为 `return run_generic_ab`，无 raise 引入；写回失败仍降级不兜底（段内逐字保留）。

**补充核查（设计未明言但不构成缺陷）：** tag 路（`cfp` 为空）时新图只点 `_00001_`、缺位记缺位集后落写回入口——`cfp` 为空时两个写回分支均不进，循环后直接到 D 腿前置门 `set(emb_names) != set(refs)` 触发兜底。现读核对：现行 tag 路缺位在 :3943 整发 return；新图下 tag 路缺位经缺位集 → 前置门兜底，**语义等价**（终态均为 `run_generic_ab`），但写回入口 `elif cfp and not emb_names` 不覆盖 tag 路——设计 §2.5 称「tag 路无回填候选语义」，此表述准确。施工席须注意：前置门对 tag 路同样生效，属预期，非误伤。

## 四 审计要点 4 · 零改面是否可执行

写域白名单（票头）与改动面自洽：`split_gateway.py` 仅搬运段 + 写回段入口/归因落盘 + D 前置门 + 新增 `_writeback_attribution`；命中侧 / `cond_cache_store` 定义体 / sweep / `cond_cache_lookup` / `_stamp_te_sm` / `_read_te_sm` / `_te_sm_observe` / `split_rules.py` / `data/` / `plugin_declaration.json` 零改——与设计 §3.3 零改面白纸一致。现读确认：`cond_cache_store` 定义体（:3576–3631）无任何需随本票改动点（回填件走既有 `keep_map` 通道）；`_writeback_attribution` 落于 store 定义体之后（:3631 后）为模块作用域可达，导入面零新增（`os` 已在模块顶层使用）。

**遗漏必改点核查：无。** 搬运循环内 `_00002_` 点验只需 `os.path.isfile`（已有导入），`emb` 命名/盖章/追记逐字保留。唯一需施工席自证的是 `transport_missing` 变量的生命周期（循环外初始化），设计 §2.3 已定形。

## 五 审计要点 5 · 归因行落盘化规格

- **落点对齐** —— **成立**。设计 §四落点 `GATEWAY_WORK/cache/cond_cache/writeback-attribution.log` 与 `CONDCACHE_ROOT`（:3312，`env.work_dir() + cache/cond_cache`）同父级；`env.work_dir()` 以 `GATEWAY_WORK` 环境变量为先（`env.py:108`），运行时注入 `.work/comfy-split-leg`（`plugin_declaration.py:115`）——与索引真实落点 `.work/comfy-split-leg/cache/cond_cache/` 对齐。**未误用缺省**：`env.work_dir()` 缺省为仓根 `.work`（:108），但 helper 若直接调 `env.work_dir()` 与 `CONDCACHE_ROOT` 同源（`CONDCACHE_ROOT` 本身即 `env.work_dir()` 派生），二者在同一进程内读数一致——规格应钉死 helper 以 `CONDCACHE_ROOT` 派生而非另读 `env.work_dir()`，避免模块加载时序下两读数分叉。**计入必补 B2**（规格钉死一句，非阻断）。
- **未提交归因行同批保留** —— **属实**。现读 diff 确认三行归因行在工作树在位；设计 §1.1 与票头均要求同批保留、只加落盘镜像，验收表述禁称已入链。施工席须在回流件中以「未提交改动并入本票」表述——票头已钉死。
- **写失败静默** —— 与归因行只观测语义一致，规格成立。

## 六 审计要点 6 · 测试与钉口径

- **D1/D2/D3/D4 覆盖对齐根因触发面** —— **基本对齐**：D1（`_00001_` 缺位 + `_00002_` 在位 + lookup 返 None）即根因触发面；D2 全缺兜底；D3 零漂移；D4 命中侧回归。D1 的 `cond_cache_lookup` 桩返 None 正确（根因笔即 `hit=None`，见根因证据 §1）。
- **D1 scalar_return 变体可执行性缺钉（计必补 B1-1）**：设计 §5.1-1 与票 §②-5-1 要求 `_wait` 伪造 history 探针 scalar 后断言 `store` 的 `scalars` 非空（含 edge_key）。现读既有四格夹具（`tests/selftest_condcache_writeback.py`）的 `_fake_wait` 返 `{"outputs": {}}`（:129–131），**不含探针 scalar 面**；`_read_probe_scalars`（:3918 调用）对空 outputs 的行为未在设计中钉死。施工席须以 scalar_return 配方夹具（seconds/batch_size 连线源在 cond 闭包内）+ 伪造 history 的具体形制写入新册——设计只说「伪造 history 探针 scalar」，未给出 history 形制与探针节点 id 口径（既有 scalar_return 自测册有现成形制可镜像，但设计/票未指明镜像来源）。施工前须补指明。
- **D4 命中侧夹具缺桩说明（计必补 B1-2）**：命中侧 `cache_hit=True` 路径在 `_scalar_return` 为真时调用 `cond_cache_scalars_lookup`（:3825–3826）；D4 设计未声明配方 scalar_return 与否。若新册 D4 沿用非 scalar_return 合成图（既有四格同源），则该调用不触发——但设计/票未明言，施工席可能误装 scalar_return 配方而漏桩 `cond_cache_scalars_lookup`，致 `ShapeHardFail` 炸穿而非红格。须钉死 D4 配方口径 + 桩名单。
- **D2 落盘归因行断言口径**：D2 要求「落盘归因行含 `transport missing` 两枚」。新 helper 落盘路径随 `CONDCACHE_ROOT`（系统 temp 夹具）——施工席须在夹具中读 `os.path.join(gw.CONDCACHE_ROOT, "writeback-attribution.log")` 断言，而非 stdout 捕获。设计 §5.1-2 只说「落盘归因行」，未钉死夹具读法；与 B2 同源，须一并钉死。
- **parity/termdom 现算滚更** —— 规格成立：票 §③-4 要求现算命令与新旧值附回流件、禁手写猜值；`split_gateway.py` 内容变更必然滚钉。`selftest_scalar_return.py` 纳入 §③-4 复跑面亦合理（scalar_return 变体触及写回传参邻域）。
- **真机判据可执行性** —— §5.3-1「同指纹 2a89 复跑 → 索引出现 2a89 条目（含 `scalars`）、终态 done；落盘归因行含 `transport backfilled`」：现读部署证据确认 2a89 配方为 scalar_return（T 图含 9121 SaveScalarProbe、9121 回传 scalar [31.28]，:44），故「含 scalars」断言与该配方性质对齐，可执行。§5.3-2「T 腿零提交、`legs` 仅 `[["D",1101],["B",3001]]`」：现读 `_metering_close_row`（:1498）legs 换算为 `[[seg, _port_of(url)], ...]`，D 腿经 `dit_url`（1101 lane）、B 腿经 `_ab_leg_b` aux（3001）——与判据端口对齐。**但须注意**：判据未声明「再跑一笔」须与首笔同一图 sha（`1d7d4574…`），且首笔须在宿主缓存已热前提下复跑——设计 §5.3-1 已写「宿主缓存已热」，可接受。真机判据无歧义，**不计必补**。

## 七 审计要点 7 · 残留风险登记诚实性

- 设计 §2.1 登记的两类残留风险（权重字节摘要缺位、AR-TE 非确定性）经现读核实真实存在且未粉饰（§二-3）。
- **未登记项**：见 §二-5 的毒条目/过期件风险（B3）。另：设计未登记「`_00002_` 件可能为被手工投放的第三方件」（:4197–4199 注释已定「非网关校验对象」）——回填路把此类件升格为索引条目后，命中侧名单门（:3535）仅按 fp 挡，不按件来源挡；此点与 B3 同源，一并补登即可。

## 八 必补清单

| 编号 | 位置 | 问题 | 具体改法 |
|---|---|---|---|
| **B1** | 设计 §5.1-1 / 票 §②-5-1（D1 scalar_return 变体）；设计 §5.1-4 / 票 §②-5-4（D4 命中侧回归） | D1 变体 `_wait` 伪造 history 探针 scalar 的形制（探针节点 id / history 输出结构）未钉死；D4 配方 scalar_return 与否及桩名单未钉死，施工席可能漏桩 `cond_cache_scalars_lookup` 致炸穿。 | 设计 §5.1-1 补：D1 变体夹具镜像 `tests/selftest_scalar_return.py` 的 scalar_return 配方与 `_wait` 伪造 history 形制（指明探针节点/输出键来源），断言 `store` 的 `scalars` 含对应 `edge_key`；§5.1-4 补：D4 沿用非 scalar_return 合成图（`cond_cache_scalars_lookup` 不触发），或若用 scalar_return 配方则桩名单须含 `gw.cond_cache_scalars_lookup`。票 §②-5 同步补两句。 |
| **B2** | 设计 §四（归因行落盘化规格）/ 票 §②-4 | helper 落盘路径的派生源未钉死（`CONDCACHE_ROOT` 派生 vs 另读 `env.work_dir()`）；D2 落盘归因行夹具读法未钉死。 | 设计 §四补：`_writeback_attribution` 内部路径以模块级 `CONDCACHE_ROOT` 派生（`os.path.join(CONDCACHE_ROOT, "writeback-attribution.log")`），禁另读 `env.work_dir()`；§5.1-2 补：D2 断言读夹具 `CONDCACHE_ROOT` 下该 log 文件（非 stdout）。票 §②-4 / §②-5-2 同步。 |
| **B3** | 设计 §2.1（残留风险登记） | 未登记毒条目/过期件与第三方手工投放件被回填升格的风险：`_00002_` 为历史件，回填后写入新索引条目，命中侧名单门（`cond_cache_lookup` :3535）只挡 lookup、不挡 store 写入；`_00002_` 产出时点不可知。 | 设计 §2.1 残留风险登记补登两条：(a) 回填件为历史产出（时点不可知），若为污染件/第三方手工投放件，回填会将其升格为当前索引条目——命中侧名单门只守 lookup 读侧，store 写侧无同型门，属 cfp 残留风险的回填增量面，收紧属 cfp 整改/名单门扩写另票；(b) 预清理腿只删 `_00001_`，`_00002_` 可能早于多笔，权重文件替换时同 §2.1 权重残留。补登后仍判「同类残留、不引入新类别」结论可保留，但须明言 (a) 为写侧增量。 |

**必补 3 项均为规格钉死类（B1/B2）与风险登记类（B3），不触控制流形状、不需改代码面裁定。** 施工席可先按 B1–B3 订正设计/票后开工；QA 复审以三项补登落位为闭合判据。

## 九 附：现读证据索引

- `gateway/plugins/comfy_split/split_gateway.py`：:3527–3551（lookup）、:3554–3573（scalars_lookup）、:3576–3631（store 定义体）、:3646/:3672/:3728（te_sm 三函数）、:3761（run_generic_tsplit）、:3795–3846（命中侧）、:3894–3902（预清理）、:3935–3964（搬运段）、:3969–4008（写回段）、:4010–4012（D 腿入口）、:4191–4203（counter 律注释）、:3312（CONDCACHE_ROOT）、:1498（legs 换算）
- `gateway/plugins/comfy_split/split_rules.py`：:136–140（AR_TE_CLASSES）、:164–165（素材白名单）、:197–265（cond_fingerprint）、:1357–1377（apply_cond_d）
- `gateway/plugins/comfy_split/cond_split.py`：:242–244（filename_prefix 注入）
- `gateway/plugins/comfy_split/env.py`：:91–110（comfy_out/embeds/work_dir）
- `gateway/plugins/comfy_split/plugin_declaration.py`：:113–119（RUNTIME_ENV 注入）
- `tests/selftest_condcache_writeback.py`：:113–187（既有四格夹具桩面）、:129–131（_fake_wait 空 outputs）
- 工作树现状（只读 `git status`/`git diff`）：`split_gateway.py`、`tests/selftest_comfy_split_parity.py`、`tests/selftest_termdom_rename.py` 为 M；`tests/selftest_condcache_writeback.py` 未跟踪；`tests/selftest_condcache_writeback_decouple.py` 不存在（施工待落）
