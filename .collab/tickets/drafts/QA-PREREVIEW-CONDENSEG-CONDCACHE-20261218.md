# QA-PREREVIEW-CONDENSEG-CONDCACHE-20261218 · 票前复核件（两枚 draft 票·票面质量与判据可机械性）

- 复核席位：QA 席（qa-prereview·本席＝票前复核窗·只读代码与票面＋本件唯一写入＝零改码零改票面零动租约真表）
- 复核对象：
  1. `.collab/tickets/drafts/TK-DEF-CONDENSEG-20261218-1-condseg-bridge-exemption.md`（下称 CONDENSEG）
  2. `.collab/tickets/drafts/TK-FEAT-CONDCACHE-20261218-1-cond-bridge-content-fingerprint-cache.md`（rev-1 版·下称 CONDCACHE）
- 复核时点读数：`git rev-parse --short HEAD` ＝ `183c5d6`（复核轮实跑）；两票自述 ANCHOR＝`b0286e8`＝在场 commit（2026-12-18 07:47:13 +0800）✓；`b0286e8..HEAD` 仅一枚 commit `183c5d6`＝票据/台账面（〔CONDCACHE rev-1 收讫＋VRAMQUOTA-1218 换窗收账〕），代码四件 blob 零漂（下述对拍即证）。
- 本件引用面＝仓内现读＋在场探针件，零账本外状态源。

---

## 甲·面值钉值抽查复核（复核席现读复算）

### A-1 四枚 blob 钉值对拍（两票 §② 共用面值）

`git rev-parse HEAD:<path>` 现算 vs 票面钉值：

| 件 | 票面钉值 | 现算 | 判定 |
|---|---|---|---|
| split_rules.py | `762e5fb63bf554df207c0c7c3b14a8c227bb917c` | 同值 | ✓ |
| comfy_gateway.py | `97b01b3b9eda8524f50181778254341b06929287` | 同值 | ✓ |
| plugin_declaration.py | `e5184650b3ff1ad8e74ad92cea4e0813051b2d13` | 同值 | ✓ |
| plugin_declaration.json | `b5adb1eef9992679aa2a06b20fe1937a68b58ecb`（ANCHOR 现算） | 同值 | ✓ |

四枚全等＝两票 §② 锚定面与 HEAD 现势吻合。CONDCACHE 件 4 的「差注如实登记」（parity 册内现钉 `a4690f0e…` ≠ ANCHOR 现算 `b5adb1ee…`）＝现读证实：parity:120 钉 `a4690f0ef05bfc069d00ba5c28f50c6418a1dd99`（M-D 期旧钉）vs 现算 `b5adb1ee…`＝差注与在场一致、归因叙述自洽（申报面其时被改＝parity 钉停旧值）✓。

### A-2 split_rules.py 号律与函数锚点

- `COND_BRIDGE = {"save":"SaveConditioning","load":"ConditioningLoader",...}` 现读 :106 ✓；
- 节点号律 `nid = "910%d" % (i + 1)` 现读 :546（apply_cond_t 内）✓＝CONDENSEG 票面引用吻合；
- `apply_cond_t` docstring「recipe 无 cond 面/闭包缺位＝None＝调用方落两腿现状腿（缺位不猜）」白纸在册 :535-539 ✓＝CONDENSEG 修复口径「语义承接零新面」直证成立；注入面值 `_meta.title`＝`"T: save %s cond" % key`＋负先正后 `sorted(refs)` ✓；
- 函数锚点（CONDCACHE 票头面值 vs 现读）：`cond_split_info` :261 ✓／`cond_stale` :325 ✓／`derive` :345 ✓／`structure_signature` :408 ✓／`apply_cond_t` :535 ✓／`apply_cond_d` :555 ✓／`resolve_recipe` :663 ✓；derive 内 `cond = cond_split_info(g, s)` 调用位唯一＝现读 :382 一枚 ✓（G-C 承接面自洽）。
- **登记微差①**：CONDCACHE 票头面值「cond 桥 save/load 注入 `"910%d" % (i+1)`＝split_rules.py:546/:568」——现读 :546（save）/:569（load＝`g[nid] = {COND_BRIDGE["load"]...}` 行）；:568 vs :569 一行漂（load 注入段起始 :569）。实质结论不变（号律在位）＝微差如实登记，不须改票面（行号系注释性锚点非验收钉值）。

### A-3 comfy_gateway.py 号面与锚点

- :2037 区注释「uuid4 hex 前 12 位·一 pid 一 run（门面零内部重试·重提交换新 pid）」现读在场 ✓（票面引用字面吻合）；
- `tag = job.pid[:12]` 现读 :1789/:1864/:1983 三处 ✓ 与票面逐一吻合；
- `run_generic_tsplit` :1852 ✓／`_run_h3_three_leg` :1973 ✓／`_ab_bridge_paths` :1736 ✓／`_split_switch_face` :4698 ✓；
- av 桥注入 `"cache_path": av_cache` 现读 :2071 ✓（票面 :2069-2071 区）；
- 成功路收口清理 `for p in cond_src + cond_dst: os.remove(p)` 现读 :1965-1970 ✓＝CONDCACHE §①「收口全删」现态对照直证；
- K 系夹具面点名符号在场：`_submit` :1455／`_wait` :1466／`_aux_pick` :1616 ✓（monkeypatch 三目标名实存在）。

### A-4 ComfyUI 核心可存闭集四形态

`comfy_extras/nodes_cond.py` execute 现读（票面引 :133-161）＝四形态闭集逐支吻合：张量／list-tuple 全张量／list-of-dict（值张量·标量·None＋NONE_MARK）／标量 bool,int,float,str；else 支 `ValueError: Conditioning option '<k>' (<type>) can't be saved.` ✓＝CONDENSEG「核心可存形态闭集」票面与核心现读一致；只指不回填＝两票纪律在场。

### A-5 ACE1.5 族直证链

- `comfy/text_encoders/ace15.py`：`out["audio_codes"] = [audio_codes]` 现读 :356（`generate_audio_codes` 闸门 :352）＝票面「:352-356」吻合 ✓；`.tolist()` 现读 :158（`return output_audio_codes[:generated_tokens].tolist()`）＝票面「:157」一行漂＝**登记微差②**（audio_codes＝list-of-list[int] 形制直证不变）；
- `comfy_extras/nodes_ace.py:47` `IO.Boolean.Input("generate_audio_codes", default=True, ...)` ✓＝CONDENSEG 裁定一「闸门 widget 缺位按上游默认真值位＝缺位＝命中＝只紧不松」的 default=True 直证在场；
- `nodes.py` `class ConditioningZeroOut` 现读 :274 ✓＝`COND_WASH_BARRIER_CLASSES` 锚点（票面 :274-282）吻合。

### A-6 2001 history 两枚 prompt 直证（h2001-probe.json）

`.scratch/h2001-probe.json` 在场（36833B·Dec 18 08:19）。直读两枚：
- `227cd55f-…`＝status error；execution_error payload node_id **9102**／node_type **SaveConditioning**／exc_type ValueError／msg `"Conditioning option 'audio_codes' (list) can't be saved."` ✓；prompt 面 9101 `_meta.title`＝"T: save negative cond"（源 47 ConditioningZeroOut）、9102＝"T: save positive cond"（源 94＝ACE TE 直达）；client_id（prompt[3]）＝`facade-081f1408da76-T` ✓；
- `48440372-…`＝status error／9102 同文案 ✓／client_id＝`facade-463c20389dd4-T` ✓。

＝票面 §①「两枚直证仍在册」＋N-1 正反面值修正（9101＝negative／9102＝positive）＋N-3「payload 无 extra_data 字段」全部与现读吻合（现读 payload 键集＝current_inputs/current_outputs/exception_message/exception_type/executed/node_id/node_type/prompt_id/timestamp/traceback＝与票面 N-3 枚举逐键一致）✓。号律「910%d 按 sorted(refs) 负先正后」与探针 9101/9102 段位吻合＝直证链闭合。

### A-7 门面册与计量册

- `.scratch/BREGSYNC-1217/facade-history-probe.json` 在场（28 枚 dict）✓；`463c20389dd44e0bb4eae39701facb39` 笔在场，`outputs` 读数＝`{}`（0 键）＝票面 N-2「outs=107 未复核出＝按在场读数登记」吻合 ✓；
- 计量册 `data/comfy-split-leg/facade_task_metering.jsonl`：463c close 行现读 `ts=1797499457 outcome=error legs=[] lat_s=214.8` ✓ 与票面 §① 逐一吻合（该笔无 outs 字段＝N-2 吻合）。

### A-8 预演基线与 G-C2/G-C3 钉值

- `.scratch/TK-DEF-CONDENSEG-20261218-1/cond-face-baseline.json` 在场（28 行）✓＝主理核验项「预演件在否」＝**在**；
- 复算：`cond_now=True` 7 枚；`flip_to_none=True` 恰两枚＝sig `eb9af02421d3d180`/`a04f072f6f3585d3`＝G-C2 钉值两枚逐字吻合 ✓；「28 去 2＝26」计数成立 ✓；
- 配方盘 `data/comfy-split-leg/split_recipes/*.json` 现盘 **24 枚**（非票面「23 枚」）＝**登记差③**：新增一枚 `a666ab717e5fac55.json`（盘上时戳 12-18 09:43＝晚于起草轮基线 09:39 与 ANCHOR 落盘＝起草后观测演出非票面错，但 G-C3「对 23 枚在册配方」面值开工窗不可复算原值）；cond 在位配方现数 8＝脏两枚（恰 a04f072f/eb9af024 两 sig）＋clean 点名五 sig（6a8442fecee7e778/a000e196c34973b0/066758caf10b02d1/2d6173012748b362/b59ff6693f1b058c）全部在盘 ✓；`b59ff6693f1b058c` cond 面在位（dict·sampler/refs/closure/carve 形制）✓＝G-C3「H3 族点名钉」载体在场。
- 配方盘 git 未追踪（`git ls-files` 0 枚）＝G-C3「离线复算·零写盘」＋deny `data/**` 相容 ✓。

### A-9 tests 册面值

- `tests/selftest_termdom_rename.py` `rec(` 计数现数＝**56** ✓＝票面「现 56 枚 rec」吻合；T11a/T11b/T11b2/T11b3/T11c/T11d/T11e/T11f 在册（H3 系七枚逐名可点名＝票面「T11a-f 七枚」枚数口径＝T11a、T11b、T11b2、T11b3、T11c、T11d、T11e、T11f 共 8 个 rec 名——其中 T11b 系拆 b/b2/b3 三枚：**票面「七枚」系按 T11a-f 六字母段计数，实际 rec 名 8 枚**＝登记差④：G-C1/G-K4「T11a-f H3 系七枚逐名在场读数绿」开工窗按现册逐名点名时应为 8 枚 rec（多出的一枚＝T11b2 或 T11b3 归入 f 段前缀）。**这不是判据漏洞**（逐名点名可机检），但「七枚」计数面值与现册 rec 名数不吻合＝放行笔应把「逐名清单」钉死（建议点名＝T11a、T11b、T11b2、T11b3、T11c、T11d、T11e、T11f 八名全列）以免验收窗计数歧义；
- `tests/selftest_comfy_split_parity.py`：STAGE=4 终态 P0 恰 16 枚 ✓＝CONDCACHE G-K6「P0 计数 16 不变」吻合；P1 四钉名（split_rules/comfy_gateway/plugin_declaration.py/plugin_declaration.json）在册 ✓＝两票「P1 钉随修口径滚更」载体在场。
- `plugin_declaration.py` `DECLARATION_ATTACHMENTS` 现值七元组（…split_switch, registry_paths）✓＝CONDCACHE 裁定二「白名单扩名一枚」基线吻合；`plugin_declaration.json` 现含 `split_switch` 节 ✓（先例三件套在场）。

---

## 乙·票体四字段自包含性

**CONDENSEG**：票头登记区（票 ID/票型/定级建议/ANCHOR/L0 真源照誊/取证件三枚路径/候裁点声明「无」/三问可答/灰度具名声明不适用）＋①目标（缺陷面值全誊＋归因＋直证链）＋②规格（写域闭集一件一＋tests 两件＋回执落位＋禁动面零触碰清单）＋③验收（G-C1…G-C5 全机械格）＋④边界（残留风险/不承诺话术/归因另开/同源引用/回执与部署闸）＋租约段（engineer 臂四目＋architect 臂无＋deny 面）＋状态机与串行闸注＋claim 零引用如实申报＋放行登记尾段＝**四字段齐＋自包含**（全部引用载体路径甲节已验在场）✓。

**CONDCACHE**：同构齐备＋候裁单列 J-1＋rev-1 append 段（命名收口/内核-适配两层勘正/租约勘正/G-K8 增格/draft v1 白纸勘正笔）。rev-1 与 draft 冲突处「以本段为准」＋append-only 零回改＝效力声明清晰 ✓。§② 七件面＋禁动清单＋租约 engineer 臂八目（含 `.scratch/TK-FEAT-CONDCACHE-20261218-1/**` 读数件落位）＋architect 臂 rev-1 勘正一枚 `data-defs/cond-cache-kernel-spec.md`（`data-defs/` 目录在场 ✓、deny 面无冲突 ✓）＝**四字段齐＋自包含** ✓。

---

## 丙·判据可机械性逐格判定

### CONDENSEG
- G-C1：selftest exit 0＋T12a-e 新臂＋T11 系逐名在场读数＝机械 ✓（唯「七枚」计数面值见登记差④＝逐名点名仍机检成立）；
- G-C2：28 枚快照只读重放＝钉值两枚 sig 字面＋「其余 26 枚 cond 读数前后逐字节一致」＝可复算（基线件在场·甲节 A-8 复算吻合）✓；
- G-C3：脏两枚 stale True／点名五 sig clean stale False＋cond 面逐字节不变／H3 族点名钉＝载体与读数全部在场可复算 ✓；「23 枚」总枚数面值随观测漂＝开工窗按现盘枚数现算（见须补项 S-2）；
- G-C4：`git rev-parse HEAD:…` blob 恒等＋`git diff --name-only` ⊆ 四件＋parity 整册绿＋点名 selftest 族不新增红＝全可机检 ✓；
- G-C5：引用格（1101 锚不重采）＝引用可达性可判 ✓；活体格不入必判格＝边界清晰 ✓。

### CONDCACHE
- G-K1：F-a…F-h 逐格钉行为（fp 字面等/变/None）＝机械 ✓；F-h「structure_signature 恒等而 fp 不等」＝两口径分离自钉 ✓；
- G-K2：腿提交计数＝主判点（`_submit` 被调集合无 "-T"＝计数 0／legs 面 [D,B]／emb 名字面等）＝机械 ✓（夹具三符号甲节 A-3 验在场）；
- G-K3：R 系三回收腿＋双界自钉＋「夹具面零 os.listdir/os.walk/通配符新调用」反验＝机械 ✓；
- G-K4：CONDENSEG 五格 T12a-e 逐名点名＋「两序各留一票判＝禁互欠」条款在位 ✓（次序＝主理已裁 CONDENSEG 先＝HEAD 183c5d6 commit 面直证「两票排序 CONDENSEG 先」）；
- G-K5：28 枚重放 cond 读数前后逐字节一致（本票零判定改）＋fp 腿逐枚照登＋cond=None 两枚天然面外直证（钉值两 sig 同尺）＝机械 ✓；
- G-K6：三枚函数体/区段文本哈希恒等（T-9f src 读腿先例形制在册）＋diff ⊆ 七件＋P0 16 不变＋点名族不新增红＝机械 ✓；
- G-K7：出厂面值 `"cond_cache": {"value": false}` 入链钉＋开关 False 命名前缀字面恒等＋收口全删＝机械 ✓（缺省零流量格在岗）；
- G-K8（rev-1）：①规格件节面字面点名（LoadImage/embeddings/"910%d" 只许居适配层名册节）＋「任何三段式后端可实现」字面在位＝grep 可判 ✓；②内核三腿函数体内三字面引用数对拍＝tests 文本腿可判 ✓；**两态判据**（内核腿收素材摘要行清单＝字面引用应为 0／保留 draft 原形制＝以注释归位＋规格件①为主判）＝两态皆可机检，但**开工前须钉死走哪态**（见须补项 S-4）。

**渲染结果类对象核查（席律「机械锁绿≠验收绿」）**：两票验收面对象＝纯函数读数／提交计数／文本哈希／盘面行数＝零渲染结果类对象（CONDENSEG G-C5 显式不重采活体出片；CONDCACHE 出片面不入必判格）＝无需渲染取证工件节＝判据面闭合 ✓。

---

## 丁·写域闭集与串行闸

- **CONDENSEG**：engineer 臂四目＝§② 四件一一对位 ✓；deny 面与禁动清单一致 ✓；与 comfy_gateway 在途票零互斥（本票该件零写＋blob 恒等格反验）✓；在途两核对（REFWIRE parity 钉／INTK-0115 tests/** 臂关闭）登记清晰 ✓。
- **CONDCACHE**：engineer 臂八目＝§② 七件＋scratch 读数件 ✓；rev-1 architect 臂增一枚 data-defs 规格件＝唯一新增可写面（本席产出＝架构臂职权内）✓；deny 面含 RoundAbout 仓外白纸＋G-K6 反验兜底 ✓；av 桥/h3 旧账腿以函数体哈希恒等反验＝G-K6 三钉 ✓。
- **两票互锁**：CONDCACHE 状态机注 ③ 点名 CONDENSEG＝同写域（split_rules cond 桥段＋termdom 册＋parity P1）串行＋次序归主理 ✓；G-K4「禁互欠」两序各留一票判 ✓；parity P1「先落者为准后滚者为准」两票同句式互认 ✓；主理排次序已在 HEAD 落字（CONDENSEG 先）✓。
- **登记差⑤**：CONDENSEG 票 §状态机与串行闸注只列 ①REFWIRE ②INTK-0115 两核对＝起草时序上早于 CONDCACHE 开票，票面对 CONDCACHE（后开 draft）无对位注。效力上无洞（串行义务由 CONDCACHE 核对③单侧承担＝CONDENSEG 先行不触任何闸），但建议放行笔随附一句「CONDCACHE 排本票之后候窗」对位注（见须补项 S-1）。

---

## 戊·专项核对

1. **修复口径 vs 用户 L0 裁定字面**：CONDENSEG 票头「修复口径真源＝用户 L0 已裁：『不可拆的就不拆，跟着主生成段即可』」＋「本票照此写，不另创方案」＋修复语义＝cond 面不落→两腿现状路（TE 随主生成段）＝与裁字面零漂移 ✓；判定落点（derive 侧）＝开票席职权落值＋三理由链＝实现层选择非方案漂移 ✓；三问可答字段三答齐 ✓。
2. **内核-适配边界泄漏面**：CONDCACHE rev-1 内核四要素＋接口规格（指纹纯函数收「适配层供的素材摘要行清单」＝路径语义出内核／索引 schema 零生成图语义／lookup/store/sweep 三面）＝边界规格清晰；G-K8 ②为边界泄漏机检腿 ✓；「消费者无关」命名注释要求落 §② 件 1 措辞 ✓。够不够机械＝**够**（grep＋文本腿对拍），前提见 S-4。
3. **灰度判据在场**：CONDENSEG＝具名声明不适用＋理由链（无流量切分载体）✓；CONDCACHE＝缺省 false 零流量格 G-K7＋开关两态无第三读数＋开启动作不入本票必判格 ✓。
4. **红→绿钉与 26/28 重放基线可复算**：预演件在场（A-8）＝CONDENSEG G-C2「修复前 7 枚 cond 在位→恰 2 枚翻 None→26 枚零扰动」开工窗可从基线件直接复算 ✓；CONDCACHE G-K5 同尺 28/26 对位 ✓。
5. **claim 投递前对账义务**：两票均如实申报零引用 claim 登记表（槽行义务不适用句式沿前票在册）＝本席核验：两票主张出处全部指向仓内现读/在场探针件＝申报与票面自洽 ✓（登记缺槽行例外清单义务不触发）。

---

## 己·判定与须补项

### 判定一＝CONDENSEG：**可放行**（附随补项 S-1/S-2/S-3＝放行笔随附，不阻断转正）

票体四字段齐、判据五格全机械、直证链（两枚 prompt/9102 号律/探针三件/预演基线）全部现读复算吻合、L0 口径零漂移、灰度具名声明在岗、写域自洽。

- **S-1（放行笔随附注）**：状态机注补一句 CONDCACHE 对位（「后续同写域票 TK-FEAT-CONDCACHE 经主理排本票之后候窗＝串行义务由彼票核对③承担」）；
- **S-2（开工窗现算注）**：G-C3「23 枚在册配方」面值＝起草轮读数；现盘已 24 枚（`a666ab717e5fac55` 观测新笔 09:43）＝放行笔注「在册枚数按开工窗现算，点名五 clean＋两脏 sig 不随枚数漂」；
- **S-3（逐名清单钉死）**：G-C1「T11a-f 七枚」计数面值 vs 现册 rec 名 8 枚（T11b 系拆 b/b2/b3）＝放行笔或票面随注钉逐名清单（T11a、T11b、T11b2、T11b3、T11c、T11d、T11e、T11f）＝验收窗点名零歧义。

### 判定二＝CONDCACHE：**可放行**（附随补项 S-4/S-5/S-6＝放行笔随附，不阻断转正）

rev-1 两层结构勘正后票体自包含、判据 K1-K8 全机械、四枚 blob 钉与 parity 差注全部现读吻合、夹具三符号在码、J-1 主理已判甲案与票内租约 engineer 臂两枚 declaration 写目已在位、G-K4 禁互欠条款在位、缺省零流量格在岗、内核-适配边界规格＋G-K8 机检腿闭合。

- **S-4（两态钉一态）**：G-K8 ② 两态判据须放行钉死一态——主理 J-1 甲案既判＋§② 件 1「P0 目录闭集零扩」沿册＋rev-1「代码重构不强压本票」白纸＝建议钉**态乙**（保留 draft 裁定一原形制＝常量暂居随件＋内核三腿 docstring/注释双层归位＋规格件①为主判）；并点名「内核三腿」＝`cond_fingerprint`／`cond_cache_lookup`／`cond_cache_store` 三枚函数名钉死，免执行窗自选；
- **S-5（候裁落字）**：候裁单列 J-1 段仍呈裁形制——主理已判甲案（题面转达）＝放行登记笔须把「J-1 已裁＝甲案」落字＋租约扩目（plugin_declaration 两枚）经 B2 实例化确认（票内 path_globs 已列＝形式完备）；
- **S-6（微差登记随注）**：票头 :568 vs 现读 :569（load 注入行）一行漂＝随放行笔注一句即可（注释性锚点非验收钉值，不改不碍）。

### 联合判定（两票次序面）

串行闸与互欠条款**在位且自洽**：次序主理已落字（CONDENSEG 先＝HEAD 183c5d6）；CONDCACHE 核对③＋G-K4 禁互欠＋parity P1 先落后滚同句式三件闭合；CONDENSEG 侧缺对位注（S-1）＝单侧义务已足、补注为完备性建议。**两票无判禁互欠违规。**

---

## 庚·复核席诚实申报

- 本复核＝只读代码与票面＋本件唯一写入＝零改码、零改两票正文、零动租约真表（`git status` 面本席仅新增本件一枚）；
- 全部直证＝本席现读复算（A-1…A-9），未采信任何账本外状态源；后台全仓类定义 grep 一枚为 A-5 旁证（未截获完整输出＝class 定义文件定位由 nodes_ace.py:47 widget 直证替代＝结论不依赖该后台笔）；
- 判词归签字席：本件＝票前复核结论面（可放行＋须补项清单），放行转正与租约签注归主理/状态机落笔。

（QA-PREREVIEW-CONDENSEG-CONDCACHE-20261218·完）
