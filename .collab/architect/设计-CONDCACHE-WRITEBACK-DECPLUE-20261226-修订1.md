# 设计 · cond_cache 写回与搬运缺位解耦（TK-DEF-CONDCACHE-WRITEBACK-DECPLUE-20261226-1）· 修订 1

> 修订 1：审计必补 B1-B3 补登，控制流形状与原设计一致。
> 依据：`.collab/audits/QA审计-CONDCACHE-WRITEBACK-DECPLUE-20261226.md`
> （带条件通过，必补 3）。本修订仅补登三项规格钉死 / 风险登记缺口：
> B1 D1/D4 测试桩形制钉死；B2 `_writeback_attribution` 落盘路径派生源
> 钉死为模块级 `CONDCACHE_ROOT` 同父级派生 + D2 落盘断言读法钉死；
> B3 写侧毒条目 / 过期件 / 第三方手工投放件回填升格风险补登并裁定
> 维持（无加固，写侧无名单门登记为已知增量风险）。原设计
> `.collab/architect/设计-CONDCACHE-WRITEBACK-DECPLUE-20261226.md`
> 保留不动；本修订文件自包含全文。

- 席位：架构席 condcache-writeback-decouple-arch（修订 1 订正席同席）
- 日期：2026-12-26
- 根因真源：`.collab/evidence/CONDCACHE-WRITEBACK-MECHANISM-INVEST-20261226.md`
  （只读调查席现读坐实；本设计只引该件已证事实与本席现读代码锚点）
- 承接票：TK-DEF-CONDCACHE-WRITEBACK-20261226-1（写回归因行 + 四格自测，
  QA 已独立验收「通过可部署，必补 0」，**未提交**）。本设计不重复该票，
  只处理「写回段可达性」——搬运缺位 `return` 截断写回。
- 施工票：`.collab/tickets/TK-DEF-CONDCACHE-WRITEBACK-DECPLUE-20261226-1-writeback-decouple.md`

## 〇 结论首行

**枚举边界裁定 = 候选 A 的「单候选点验 + 本枚兜底」变体（`_00002_` 恰一点验，不扫盘、不枚举、禁 `os.listdir`/`glob`）**：
`_00001_` 缺位时，同一 `base` 前缀的 `_00002_` 恰一点验——命中即按既存件回填
EMBEDS 后继续写回（每 ref 独立、逐枚兜底）；`_00002_` 亦缺位才整发
`run_generic_ab`。**`_00003_` 与更高序号一律不取**：理由见 §二-4（宿主
`get_save_image_path`「同前缀名最大值+1」反推的候选序与内容等价性论证
边界）。

写回调用解耦为独立判据：**`cfp` 非空且 `emb_names` 非空即尝试**（含部分
命中），搬运段再不再整体决定写回可达性。

## 一 根因复述（现读锚点）

`run_generic_tsplit`（`split_gateway.py:3761`）未命中段（:3852
`if not cache_hit:`）在 T 腿 `_submit`（:3904）/ `_wait`（:3909）之后接
搬运段（:3935–3964），搬运段再后接写回段（:3969–4008）。搬运段逐 ref
按推定名 `COMFY_OUT/conditioning/<base>_00001_.safetensors` 恰一点验
（:3938–3939）：

- 缺位 → :3940–3943 `return run_generic_ab(job, recipe, lane)`；
- `copyfile` 失败 → :3951–3956 同一 `return`。

写回段是搬运段的**顺序后代码**，两处 `return` 均在写回段 :3969 之前，
故搬运缺位 / 复制失败时写回段零执行、`cond_cache_store`（:3999，唯一调用
点）零调用、写回归因行不存在。

触发面（调查件 §2）：宿主 prompt 缓存全命中（`execution_cached` 全节点）
时，`SaveConditioning` 节点不重执行、不写盘，`output/conditioning/`
无 `_00001_` 件；预清理腿（:3894–3902）已删 `_00001_`，缓存命中未补写。
现读实证：`output/conditioning/` 仅同前缀 `_00002_`（12-25 17:40:43）与
`_00003_`（12-26 12:31:14）两对，无 `_00001_`；`EMBEDS` 无 `2a89b7*` 件。

部署笔 `740c688894f04707bc6c2affa7baaf15` 终态 done（D 腿 55.5s 真实执行、
产物 65.190023s）与该路径完全自洽：`run_generic_ab` 两腿兜底照常出片，
写回侧零痕。**该根因不是 `cond_cache_store` 拒存、不是逐枚 `copyfile`
OSError**——写回段根本未走到。

`EMBEDS` 填充者仅两处本地 `shutil.copyfile`：命中侧缓存根→EMBEDS（:3831）、
搬运段 `COMFY_OUT/conditioning/`→EMBEDS（:3952）；无 HTTP 下载。宿主
`SaveConditioning` 落盘 `output/conditioning/`（`env.py:91-92`）。

### 1.1 未提交基线（设计基准，非已入链事实）

工作树有未提交改动：写回段两处归因行（`condcache writeback copy failed` /
`skipped: keep_map empty` / `partial: keep_map=n/m`，:3969–4008）、
`tests/selftest_condcache_writeback.py`（四格 14/14）、
`tests/selftest_comfy_split_parity.py` 与
`tests/selftest_termdom_rename.py` 三钉现算滚更。QA 已独立验收
「通过可部署，必补 0」，**未提交**。本票施工须**同批保留**该改动
（写回段 :3977–3992 归因行逐字保留、只加落盘镜像），不得回退重做；
验收时以「未提交改动并入本票」表述，禁称已入链。

## 二 枚举边界裁定：A 变体（单候选点验 `_00002_`）

### 2.1 等价性依据（同前缀既存件 ⇒ 内容等价）

现读证据链三段：

1. **cfp 构成**（`split_rules.py:197` `cond_fingerprint`）：三族行全入——
   V 族 closure 内逐节点逐键**非连线入参面值**全量（要素② prompt 文本 +
   要素③ TE 权重/参数面值：`clip_name`/`ckpt_name`/lora 枚名/权重值/
   bpm/duration/widget 闸门，seed 等 widget 变即 miss）；F 族素材文件
   sha256 全量摘要 + 字节数（要素①）；S 族 closure 内结构半面
   （`class_type` + 连线边）。`sha256("\n".join(sorted(全部行)))[:24]`。
   **同 cfp ⇒ 全部 TE 输入面字节/面值相同**。该构成已读核（:197–259）。
2. **落盘命名**：网关自定名恰一处——`apply_cond_t` 注入
   `SaveConditioning` 节点 `filename_prefix`（`cond_split.py:242-244`，
   `prefix_pos`/`prefix_neg`）；宿主 `folder_paths.get_save_image_path`
   落盘律：`basename(normpath(prefix)) + "_%05d" + "_.safetensors"`，
   counter = 同前缀名最大值 + 1（`split_gateway.py:4191-4199` 注释逐字
   镜像）。**同 `base` 前缀的 `_NNNNN_` 枚由同一 `prefix` 产出**——
   前缀含 `facade_cfp_<cfp>_ts[_ts_neg]`，即同 cfp 且同正/负臂。
   故 `_00002_` / `_00003_` 与推定 `_00001_` 是**同一 prefix 的
   counter 变体**，区别仅在 counter 序号。
3. **等价性结论**：同 `base` 前缀 ⇒ 同 cfp（指纹名构造）+ 同正/负臂；
   同 cfp ⇒ TE 输入面相同 ⇒ TE 计算的 conditioning 相同。**宿主缓存
   全命中时 `SaveConditioning` 不重执行，`_00002_` 正是上一笔同 cfp
   产出的产物**，其内容与本次 T 腿「若执行」产出的 conditioning
   等价——与命中侧消费缓存根既存件同一等价论证（命中侧 :3817–3836
   亦按 cfp 字面全等取件、不比内容）。回填后写回索引条目键集与
   配方 refs 全等、D 腿消费 EMBEDS 件与正常搬运路同形。

**残留风险登记（如实、不粉饰）**：`cfp` 不含 TE 权重**文件字节摘要**
（V 族只入 `ckpt_name` 等枚名面值，:203–207）——权重文件同名换内容时
回填件与新执行件可能不等；另 AR-TE 类（`split_rules.py:136-140`
`AR_TE_CLASSES`）离散抽样轨迹非确定性（TE-SM-ADAPT v3 §二-1），同
输入两执行结果可分叉。两点命中侧已同类承认（命中侧亦按 cfp 取件，
不比权重字节、不比抽样轨迹），本裁定**与命中侧同类残留、不引入新类
别**；如须收紧属 cfp 构成整改另票，禁在本票扩指纹面。

#### 2.1.1 修订 1 补登：写侧毒条目 / 过期件 / 第三方手工投放件回填升格风险（审计 B3）

**风险面（与 §2.1 两类 cfp 残留同源但非同型——写侧增量）**：

- `_00002_` 是**历史件**，产出时点不可知。预清理腿（:3894–3902）每次
  提交前只删 `_00001_`，故 `_00002_` 可能早于数笔——期间 closure 面
  （cfp 输入面）未变但宿主侧模型文件被替换时，件仍被回填（与 §2.1
  权重残留同源，但回填件的产出时点不可知，比现行 `_00001_` 由本笔
  刚提交的 T 腿产出多一层不确定性）。
- 若 `_00002_` 为**污染件**（第六型空文本毒条目同族，`CONDCACHE_POISON_FP`
  名单 :3327 的 e0d8）或**第三方手工投放件**（`split_gateway.py:4197-4199`
  已定「非网关校验对象」），回填会将其升格为当前 `cfp` 的索引条目，
  命中侧随即按 cfp 字面全等直投该件。
- **不对称性**：命中侧名单门只守 `cond_cache_lookup` 读侧（:3535 锁外
  早退），`cond_cache_store` 写侧定义体（:3576–3631）**无同型名单门**
  ——回填路把历史件写入新索引条目时，读侧门挡不住已落的同 fp 条目
  （名单门按 fp 挡 lookup，不按件来源挡）。故此风险**不是** §2.1
  「命中侧同类残留」可覆盖的：命中侧消费的是经 store 入库的条目，
  回填路新增的是一条「写侧无门把历史件升格为新条目」的通道。

**裁定：维持现状，不加固**（无行级改动面，无新测试格）：

1. **无可靠加固判据来源**：候选加固「仅在文件存在且非空时回填」挡不住
   毒条目（毒件非空、存在性点验已过）；「回填后 `store` 写入时校验
   `sig`」无判据——`sig` 为索引行消费者侧图签名关联字段（`cond_cache_store`
   :3581–3582 注释「只存不释义」），回填件不携带可比对的 sig，校验
   即为新设判据，属 cfp / 索引面整改另票，禁在本票扩面。
2. **毒指纹的既有防线未被削弱**：`CONDCACHE_POISON_FP` 名单门仍是命中
   侧最后一道防线（:3535）；回填把毒 fp 的历史件写入新条目后，命中侧
   lookup 仍按 fp 早退拒绝——回填增量风险落在「非名单毒 fp 的污染件」
   （第六型空文本指纹经 `cond_fingerprint` 第六型出口已拒算 cfp，
   :250–251，毒 fp 不会以新 cfp 写入；名单外历史污染件的升格风险与
   命中侧既有「按 cfp 取件不比内容」同类残留）。
3. **登记明文**：本票明文登记「**写侧无名单门**」为已知增量风险
   （本节 + 票 §④），命中侧读侧名单门仍是最后一道防线；名单门扩写
   至写侧（`cond_cache_store` 加 fp 名单检查）属另票，须审计席复评
   `store` 拒存臂的任务面零扰动语义后另开。

### 2.2 为何只点 `_00002_`、不枚举（否决 B）

- **禁扫盘律**：搬运段注释（:3932–3934）与 `split_gateway.py:4202-4203`
  红线复申——推定失败零目录列举兜底。候选 B 的「枚举同前缀全部
  `_NNNNN_` 枚」须 `os.listdir`/`glob`，直接破律。故 B 否决。
- **单候选点验仍守律**：`_00002_` 恰一次 `os.path.isfile` 点验，与
  `_00001_` 同形（具名点验，非扫盘）。`_00003_` 与更高序号不取：
  反推 `get_save_image_path` 的 counter 自增律，**本次预清理腿
  只删 `_00001_`**（:3897–3902），故若本次 T 腿真实执行（非缓存
  全命中），宿主会取「同前缀最大值 + 1」——既存 `_00002_` 在位时
  新件落 `_00003_`；若缓存全命中（本笔触发面），不写盘、`_00002_`
  即最新同前缀件。**`_00002_` 是「预清理腿未删之最早可回填候选」**；
  `_00003_` 存在时说明有更晚一次执行已落件，那次的输入面等价性
  仍由 cfp 保证，但取 `_00002_` 已足够——只取最早在位候选即满足
  写回与 D 腿消费，禁取「最新」须枚举比较。**候选序裁定：
  固定 `_00001_` → `_00002_` 两点验，禁动态探测更高序号。**
- **无既存件才兜底**：`_00001_` 与 `_00002_` 均缺位 → 整发
  `run_generic_ab`（现行语义保留）。

### 2.3 为何逐枚回填 + 逐枚兜底（否决 C 的整发兜底形制）

候选 C「先写回已搬运部分、缺位枚单独归因、全缺才兜底」与本裁定的
逐枚兜底同向，但 C 的问题在**搬运循环结构**：现行搬运循环第一枚
缺位即整发 `return`，第二枚连点验机会都没有。本设计改为**逐枚
独立**：

- 每 ref：`_00001_` 点验 → 缺位则 `_00002_` 点验 → 均缺位则该 ref
  记入缺位集、**继续下一 ref**（禁整发 `return`）；`copyfile`
  失败同形：记入缺位集、续行。
- 循环后：缺位集为空 → 现行写回段直达；缺位集非空且 `emb_names`
  非空 → **部分回填亦进写回段**（`cfp` 非空且 `emb_names` 非空即
  尝试，写回已搬运部分）；缺位集非空且 `emb_names` 空（两枚全缺）
  → `run_generic_ab`（零 `store`）。
- 缺位枚落归因行：`[gateway] condcache writeback transport missing @<key> <base> (presumed _00001_/_00002_ both absent)`（`_00001_` 缺位
  但 `_00002_` 命中时落 `[gateway] condcache writeback transport backfilled @<key> <base>_00002_` 行）——只取证、不猜宿主缓存态。

**与 C 的差异**：C 仍可读作「全缺才兜底」，本裁定补齐「单枚缺位
+ 另一枚在位时照常进 D 腿、部分写回」的控制流定形（见 §三）——
现行 `apply_cond_d(ag0, recipe, emb_names)`（:4012）以 `emb_names`
为消费面，缺一枚时 D 图 `ConditioningLoader` 锚定失败须兜底
（见 §三-3 边界处理）。

### 2.4 回填校验裁定

- **不做大小 / hash / sig 校验**：`cfp` 等价论证（§2.1）已含素材全量
  摘要与面值全入；写回段现行亦零校验（只 `copyfile` + `getsize`）。
  校验腿无新增判据来源（禁为回填新设 sig 口径），且命中侧
  `cond_cache_lookup` 亦只做 `isfile` 存在性点验（:3546–3548）。
- **盖章随回填走**：回填件与 `_00001_` 件同为 `COMFY_OUT/conditioning/`
  源件，搬运后盖章 `_stamp_te_sm`（:3963–3964）逐字保留——回填
  件与本次 T 腿实际执行宿主 sm 同源（本次 `_submit`/`_wait` 已实
  际执行过该宿主，宿主缓存命中亦由该宿主供件），索引行 `sm`
  与头部声明同源同值不变。
- **回填失败兜底**：`_00002_` 点验命中但 `copyfile` 失败 → 该 ref
  记缺位集（同 §2.3），不整发 `return`；两枚全缺 → 整发
  `run_generic_ab`。回填失败不改写回段语义。

### 2.5 写回解耦判据

写回段现行入口为搬运循环之后的顺序代码。解耦后判据独立为：

```
if cfp and emb_names:    # 写回尝试判据（独立于搬运全成）
    <现行写回段逐字保留 + 落盘镜像>
elif cfp and not emb_names:
    return run_generic_ab(job, recipe, lane)   # 全缺才兜底
```

`emb_names` 非空时部分写回（`keep_map` 可能 < `emb_names`，部分缺失
归因行已在位）；`store` 调用条件保持 `if keep_map` 不变。`cfp`
为空（tag 路）时写回段本就不执行（现行 :3969 `if cfp:`），搬运缺位
直接整发 `run_generic_ab`（tag 路无回填候选语义——tag 一 pid 一 run
唯一，`_00002_` 存在只可能第三方手工投放，`split_gateway.py:4197-4199`
已定「非网关校验对象」）。

## 三 控制流新图与行级改动面

### 3.1 新图（未命中段 :3852 起）

```
if not cache_hit:
    <_aux_pick / apply_cond_t / _scalar_return 注入 / _submit / _wait 不变>
    # 搬运段：逐枚独立、禁整发 return
    transport_missing = []
    for key in sorted(refs):
        src = 点验 _00001_ → 缺位则点验 _00002_（仅 cfp 在位）
        if src is None: transport_missing.append(key); 归因行; continue
        if cfp: emb = facade_cfp_<cfp>_<pos|neg>.safetensors
        else:   emb = facade_<tag>_<pos|neg>.safetensors
        try: copyfile(src, EMBEDS/emb)
        except OSError: transport_missing.append(key); 归因行; continue
        cond_src.append(src); cond_dst.append(EMBEDS/emb); emb_names[key] = emb
        if _t_host_sm is not None: _stamp_te_sm(EMBEDS/emb, _t_host_sm)
    # 写回段（解耦判据）
    if cfp and emb_names:
        <现行写回段 :3969–4008 逐字保留 + 归因行落盘镜像>
    elif cfp and not emb_names:
        return run_generic_ab(job, recipe, lane)
    # D 腿前置：emb_names 键集须与 refs 全等才进 D 腿
    if set(emb_names) != set(refs):
        return run_generic_ab(job, recipe, lane)
    <D 腿 :4010 起不变>
```

### 3.2 D 腿前置门（新增，:4009 与 :4010 之间）

搬运部分缺位时 `emb_names` 键集不合 `refs`，`apply_cond_d`
（:4012）消费面缺件——现行代码对此无显式门（现行靠搬运循环
整发 `return` 保证到此必全等）。解耦后须显式恢复该不变量：

```
if set(emb_names) != set(refs):
    return run_generic_ab(job, recipe, lane)
```

落位：写回段之后、:4010 `job.phase = "D@D"` 之前。零改 `apply_cond_d`
本体。部分写回时 `store` 已先行演出（`emb_names` 非空即写），随后
兜底——写回与兜底不互斥，缓存面收益先落、任务面兜底不变。

### 3.3 行级改动面（现行行号基准）

| 段 | 现行行 | 改动 |
|---|---|---|
| 搬运段 | :3935–3964 | 逐枚独立化：`_00001_` 缺位 → `cfp` 在位时 `_00002_` 恰一点验回填；两处 `return run_generic_ab`（:3940–3943、:3951–3956）改为记缺位集 + 归因行 + `continue`；`emb` 命名、盖章、追记 `cond_src`/`cond_dst`/`emb_names` 逐字保留。`cfp` 为空时只点 `_00001_`，缺位记缺位集（tag 路回填候选不存在）。 |
| 写回段入口 | :3969 | `if cfp:` 改为 `if cfp and emb_names:`；`elif cfp and not emb_names:` 整发 `run_generic_ab`。段内 :3970–4008 逐字保留（含未提交归因行 :3977–3992）。 |
| 写回归因落盘 | :3981、:3988、:3991 | 三行 `print` 增落盘镜像（§四）；stdout 打印逐字保留。新增搬运归因行（`transport missing` / `transport backfilled`）同镜像。 |
| D 腿前置门 | 新增于 :4009 后 | `set(emb_names) != set(refs)` → `run_generic_ab`（§3.2）。 |

**零改面（白纸）**：命中侧（分叉① :3795–3846）零改；`cond_cache_store`
定义体（:3576 起）、`_condcache_sweep_locked`、`cond_cache_lookup`
零改；`_stamp_te_sm`（:3672）、`_read_te_sm`（:3646）、`_te_sm_observe`
（:3728）零改；`split_rules.py`、`data/`、`plugin_declaration.json`
零改；`_submit`/`_wait`/`_pre_submit_calibrate`/`_gauge_pre`/
`_weight_gauge_register` 调用点零改；`run_generic_ab` 兜底语义不变
（真正搬运全缺仍兜底，零拒发、零炸穿）。

**不抽函数**：搬运循环改动限于单循环内分支重组，抽函数会牵动
`cond_src`/`cond_dst`/`emb_names`/`transport_missing` 四个外层变量
的读写面与 `_t_host_sm` 闭包——单循环内改动面更小、可 diff 审计。
写回段不抽函数（保持顺序代码，解耦仅靠入口判据改写）。

### 3.4 既有四格回归影响

`tests/selftest_condcache_writeback.py` 四格（W1–W4）夹具预置
`_00001_` 两枚、搬运段真实 `copyfile` 通达写回段——本设计搬运
循环重组后该通达面不变（`_00001_` 命中直接进 `copyfile`），
四格断言（归因行 / `store` 计数 / 任务面续行）仍应全绿。施工席
须复跑确认；若搬运循环重组触及夹具 stub 面（`_condcache_presweep_presubmit`
no-op 等），以「夹具仍指系统 temp、零活体提交」为约束滚更，
禁削弱断言。

## 四 归因行落盘化规格（最小侵入补强，随本票同批）

- 落点（修订 1 · B2 钉死）：**模块级 `CONDCACHE_ROOT` 同父级派生**——
  `os.path.join(CONDCACHE_ROOT, "writeback-attribution.log")`，
  `CONDCACHE_ROOT` 定义于 `split_gateway.py:3312`
  （`os.path.join(env.work_dir(), "cache", "cond_cache")`）。helper
  内部**禁另读 `env.work_dir()`**：`CONDCACHE_ROOT` 本身即由
  `GATEWAY_WORK` 环境变量（`env.py:106-110` `work_dir()` 为先）派生，
  以现读为准——`CONDCACHE_ROOT` 与 `env.work_dir()` 同源，但 helper
  只读模块级 `CONDCACHE_ROOT` 一处，避免模块加载时序下两读数分叉
  （审计 §五：`env.work_dir()` 缺省仓根 `.work`、运行时注入
  `.work/comfy-split-leg`，`plugin_declaration.py:114-115`）。
- 形制：每条归因行在现有 `print(..., flush=True)` 之外，**镜像**
  append 一行至该文件（同文本 + 换行，文件 open/append/close，
  flush 后关）；文件写失败**静默不 raise**（只取证不改任务面，
  沿归因行只观测语义）。
- 覆盖面：写回段三行（`copy failed` / `skipped: keep_map empty` /
  `partial: keep_map=n/m`）+ 本票新增搬运归因行（`transport missing`
  / `transport backfilled`）。stdout 打印逐字保留——落盘是镜像，
  不是替换。
- 载体：新增模块级小函数 `_writeback_attribution(line)`（落于
  `cond_cache_store` 定义体之后、写回段可达的模块作用域），
  内部以 `os.path.join(CONDCACHE_ROOT, "writeback-attribution.log")`
  组装路径 + append；不改 `print` 调用点形制（各点改写为
  `print(...); _writeback_attribution("...同文本...")` 或 helper
  接受格式化文本——施工席定形，禁改行文本）。
- 理由：看门狗 `launch_ledger`（`gateway/ledger_watchdog.py:1193`）
  Windows 臂 `CREATE_NEW_CONSOLE`（:1229–1230）不落文件，归因行
  不可回读（调查件 §4）。落盘后下一轮实跑可回读定谳搬运缺位 /
  回填命中面。本轮不改 `launch_ledger`（丢标题窗口身份面另裁）。

## 五 验收判据

### 5.1 自测册（新增 `tests/selftest_condcache_writeback_decouple.py`）

夹具口径同 `selftest_condcache_writeback.py`（系统 temp、
monkeypatch 执行腿 I/O 面与缓存门面、零活体提交），至少四格：

1. **宿主缓存命中 + `_00001_` 缺位但 `_00002_` 在位**：预置
   `_00002_` 两枚（`_00001_` 缺位）、`cond_cache_lookup` 桩返
   `None`（未命中路）、`cond_cache_store` 计数桩 → 断言：回填后
   `store` 恰 1 次、索引键集含 `positive`/`negative` 两枚、
   `emb_names` 全等 `refs`、任务面续行（T+D 各 1 次 `_submit`、
   零 `run_generic_ab`）。
   **scalar_return 变体（D1 · 修订 1 B1 钉死）**：夹具镜像
   `tests/selftest_scalar_return.py` 既有形制——配方取该册
   `_scalar_return_recipe(sr)`（:127-136，`_synthetic_audio_graph`
   以 `link_seconds=["13", 1]` / `batch_link=["13", 1]` 双边连线
   源在 cond 闭包内，`derive` 出 `shape.disposition ==
   "scalar_return"`）；`_wait` 伪造 history 形制逐字镜像该册
   B2a / B5 / G1-G3 伪造面（:194-196、:380-382、:538-540）：
   `{"outputs": {"9121": {"scalar": [30.0]},
   "9122": {"scalar": [2]}}}`——探针节点 id 9121/9122 由
   `_inject_scalar_probes` 按 edges 顺序注入（:147-159，9121 =
   `15.seconds` 边、9122 = `15.batch_size` 边，edges 形制见
   `_edges_two()` :139-141）；`_wait` 桩返该 history 后
   `_read_probe_scalars`（:3918 调用）读数 `{"15": {"seconds":
   30.0, "batch_size": 2}}`。断言：`store` 恰 1 次且 `scalars`
   参数非空且与探针一致——逐字等于 `{"15.seconds": 30.0,
   "15.batch_size": 2}`（`_rewrites_to_scalars` 往返形制见
   `selftest_scalar_return.py:341-345`）——回填路亦带 `scalars`
   （写回段 :3999–4002 传参逐字保留的自证）。禁沿用既有四格
   `selftest_condcache_writeback.py` 的 `_fake_wait` 空 outputs
   形制（:129-131）：空 outputs 会使 `_read_probe_scalars`
   raise `shape_scalar_read_miss`、测不出 scalars 写入。
2. **无既存件**：`_00001_` 与 `_00002_` 均缺位 → `run_generic_ab`
   恰 1 次、零 `store`、零 D 腿 `_submit`；落盘归因行含
   `transport missing` 两枚。**落盘断言读法（修订 1 B2 钉死）**：
   断言读**夹具内 monkeypatch 的** `gw.CONDCACHE_ROOT` 下的
   `writeback-attribution.log`（`os.path.join(gw.CONDCACHE_ROOT,
   "writeback-attribution.log")`，与 §四派生源同口径），**不得读
   真实索引目录**、不得以 stdout 捕获冒充落盘断言；期望落盘行
   为兜底前归因行——`transport missing @positive` 与
   `transport missing @negative` 两行（搬运循环逐枚落盘、随后
   写回入口 `elif cfp and not emb_names:` 整发兜底，落盘行先于
   兜底）。「写失败静默」分支断言方式：夹具以 monkeypatch 使
   `open` 对该 log 路径抛 `OSError`（或令 `gw.CONDCACHE_ROOT`
   下 log 路径为目录）→ 断言流程仍照常续行至 `run_generic_ab`
   兜底、零 raise、零 `store`——只取证不改任务面。
3. **搬运正常**：`_00001_` 两枚在位 → 行为与现行一致：`store`
   恰 1 次、零回填归因行、任务面续行（既有四格 W3 亦覆盖，D3
   格以回填归因行零出现为新增断言）。
4. **命中侧零影响回归**：`cond_cache_lookup` 桩返命中键集 +
   缓存根件在位 → `cache_hit=True`、T 腿零 `_submit`、零写回段
   执行（`store` 零调用）、D 腿续行。夹具须指系统 temp。
   **配方与桩名单钉死（修订 1 B1）**：D4 沿用**非 scalar_return
   合成图**（`selftest_condcache_writeback.py` 的
   `_synthetic_audio_graph` 逐字镜像：字面量 `seconds`、shape
   `same_leg`、非 `scalar_return`）——`_scalar_return` 为假时
   命中侧 :3819–3826 的 `cond_cache_scalars_lookup` 调用不触发，
   桩名单**不含** `gw.cond_cache_scalars_lookup`。理由：D4 断言
   面为命中侧零影响回归（T 腿零提交 / 写回段零执行 / D 腿续行），
   scalar_return 命中侧改写属既有票验收面（`selftest_scalar_return.py`
   B4f/B4g），本票 D4 不扩断言面；若施工席误装 scalar_return
   配方而漏桩 `cond_cache_scalars_lookup`，命中侧 :3825-3826 会
   拿真实索引读数炸穿——钉死非 scalar_return 配方后该漏桩面不存在。
   桩名单：`_submit` / `_wait` / `_aux_pick` / `run_generic_ab` /
   `cond_cache_switch_face` / `cond_cache_disk_free` /
   `cond_cache_lookup` / `cond_cache_store` / `ditout_switch_face` /
   `_ab_leg_b` / `_ab_face` / `_condcache_presweep_presubmit` /
   `split_rules.cond_fingerprint`（同既有四格 `_STUB_NAMES` 面）。

### 5.2 parity / termdom 现算滚更

`split_gateway.py` 内容变更后，`tests/selftest_comfy_split_parity.py`
与 `tests/selftest_termdom_rename.py` 的钉值须**现算**滚更
（禁手写猜值），执行席回流件附现算命令与新旧值。

### 5.3 真机判据（部署后另验，本票施工完工不等于闭合）

1. 同指纹 `2a89b75336ee5c5e6e48dbae` 复跑（宿主缓存已热）→
   索引出现 2a89 条目（`cond_cache/` 落 pos/neg 两枚、含
   `scalars`）、终态 done；落盘归因行含 `transport backfilled`。
2. 再跑一笔 cond_cache 命中侧：T 腿零提交、`legs` 仅
   `[["D",1101],["B",3001]]`（`legs` 面无 `("T",…)` 行）。

## 六 边界

- **禁**：改命中侧（分叉①）、`cond_cache_store` 定义体、sweep、
  `_stamp_te_sm`/`_read_te_sm`/`_te_sm_observe`；改 `split_rules.py`、
  `data/`、`plugin_declaration.json`；改 `cfp` 构成（权重字节摘要 /
  AR-TE 非确定性属另票）；引入 `os.listdir`/`glob` 等扫盘枚举面；
  动态探测 `_00003_` 及更高序号。
- **禁**：把搬运缺位改为 raise / 任务级错（现行兜底语义保留，
  全缺才 `run_generic_ab`）；把写回失败改为 raise / 兜底
  （写回失败属缓存面降级，任务面零扰动是既有裁定）。
- **禁**：未提交归因行改动回退重做——本票同批保留并落盘化。
- **禁**：施工席改代码以外操作——零进程操作、零提交、零 `/free`、
  零 `/interrupt`。部署 / 换件由主理人另裁。
- **落位**：临时工作物只落 `.scratch/TK-DEF-CONDCACHE-WRITEBACK-DECPLUE-20261226-1/`。
- **回流**：完工回执落 `.collab/returns/engineer/`，含 diff 锚点、
  四格自测读数、parity/termdom 现算新旧值；QA 验收签落
  `.collab/returns/qa/`。
