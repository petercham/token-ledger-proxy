# QA 节点5 签字集两枚 · TK-UNIGW-REGCONSUME-20261217-1（release-qa签 ＋ 集成验收结论）· 2026-12-17

- 席位＝QA 新鲜实例（qa6）·节点5 签字集单实例——按表2-3 节点5 签字集出两枚白纸签：①release-qa签 ②集成验收结论；被验码非本席写、节点4 判词（qa4）与 DEF-LIVE-2 追加复核判词（qa5）不在本窗自评面＝本席只出节点5 两枚席位签＝不自写自判边界沿册
- 开窗锚＝HEAD `4ff2c78`（主理验收窗补窗笔·2026-12-17 16:24:41 +0800）·工作树 tracked 零脏（`git status --porcelain` 现跑空）·分支 main ahead 2（`4c1a3a9`/`4ff2c78`＝两枚 .collab/audits/ 记录笔·代码零含）
- 背景链四件全部现读（不采信转述）＝节点4 判词 `.collab/audits/QA-NODE4-TK-UNIGW-REGCONSUME.md`（总判通过·八册独立复跑全绿）＋DEF-LIVE-2 追加复核判词 `.collab/audits/QA-DEFLIVE2-REGCONSUME-20261217.md`（真缺陷 P2 建议·可带条件收口·条件三件）＋主理首窗 `.collab/audits/主理验收窗-REGCONSUME活体-20261217.md`（闸面/热读两锚证成·冒烟锚未证成呈 DEF-LIVE-2）＋主理补窗 `.collab/audits/主理验收窗-REGCONSUME补窗-20261217.md`（条件①销账＝h3c-t2i 语义路冒烟 `10b3e59a` outcome=done lat36.2s legs=[[A,1101],[B,3001]]＋AC-1 视觉对等臂 `5212790e` completed·像素面 max 差 2/255 MAE 0.0178 >8 占比 0）
- 红线遵守＝零 GPU key、零活体生成执行、账本（states.json/leases.jsonl/ledger.jsonl）零触零手改、票面零触、RoundAbout 真源零触、git 零写操作（只读 log/diff/rev-parse/status/ls-files；本签件记账归主理收笔＝沿本窗指令面＝qa5 窗同例）
- claim 登记表引用申报＝本签件零引用 claim 登记表实例件（全部主张挂仓内现码现读＋本席现跑读数＋账本只读现读）＝投递前对账槽行义务不适用＝如实申报沿前窗同判在册
- 解释器口径＝基座 anaconda `C:/ProgramData/anaconda3/python.exe`（邻册同口径·本席自跑不采信任何回执读数）

---

## 签一 · release-qa签 ＝ **已签（对现码态发布放行）**

**签字声明：release-qa签＝REGCONSUME-20261217-1 发布态抽核通过——发布实体（载荷笔 `89f07bb` 代码面）自载荷至现窗零漂移，离线册抽查复跑全绿，票面/状态面 released·state 5 现读在场。**（形制沿 OPS-1206 release-qa 先例＝`.collab/audits/QA-CLOSE-*-RELEASE.md` 发布态抽核口径。）

### 取证一 · 零代码差分（git 现读·本席实算）

1. `git diff --name-only 89f07bb..HEAD` ＝ **9 枚全部落 `.collab/`**（audits/×4、architect/×2、product/×1、returns/×1、tickets/×1＝补账与判词记录笔）＝代码/测试/配置/数据面零含；
2. `git diff --stat 89f07bb..HEAD -- gateway/ tests/ monitor/ reporting/ data-defs/ config.json bootstrap.py` ＝ **空输出**；`f687e68..HEAD` 现读＝恰 3 枚 `.collab/audits/` 记录笔（主理首窗/qa5 判词/主理补窗）＝补窗只落记录件白纸直证；
3. 关键码 blob 三方对读（本席 `git rev-parse` ＋ `git hash-object` 现算）：
   - `gateway/plugins/comfy_split/comfy_gateway.py`＝`97b01b3b`（payload=HEAD=工作树 恒等）
   - `gateway/plugins/comfy_split/registry_face.py`＝`7b63c6e2`（payload=HEAD=工作树 恒等）
   - `gateway/plugins/comfy_split/plugin_declaration.json`＝`b5adb1ee`（payload=HEAD=工作树 恒等）
   - `git log -1 --` 两码现读＝最后触笔仍＝`89f07bb` 载荷笔；
4. 工作树 `git status --porcelain` 空＝无未入账代码改动；branch ahead 2 两笔文件面现读＝零代码含（push 冻结沿主理在册＝发布实体无漂移直证）。

### 取证二 · 离线册抽查复跑（本席现跑·不采信回执）

```
selftest_registry_consume.py    RESULT: 30 passed, 0 failed    ✓（新套全册）
selftest_comfy_split_parity.py  RESULT: 55 passed, 0 failed    ✓（P0/P1/P3 全臂）
selftest_consume_legs.py        17 checks, 17 green, 0 red     ✓（C8 零回改钉＋C9 h_prompt 段哈希恒等钉在位）
```

三册读数与 qa4 节点4 窗、qa5 追加窗在册读数**逐册恒等**＝发布实体守卫面无衰变。（邻面 termdom/switchctrl/monitor 复跑见签二取证面。）

### 取证三 · 票面与状态面现读

- 票面 `.collab/tickets/TK-UNIGW-REGCONSUME-20261217-1-registry-direct-consume.md` 现读＝**桶位 tickets/（released 桶）＋状态行「released（主理放行 2026-12-17…）」白纸在位**；票面现值 sha256=`280af4b0…`＝与 qa5 窗登记现值恒等（f687e68 改笔权笔后现值＝沿册非漂）；
- 状态面只读现读：`states.json` 本票条目 `{"state": 5, "ticket_type": "开发"}` ＝现态节点5＝本签集时序前提成立；`ledger.jsonl` seq 133＝`4→5` 迁移在册（signs=[工程师交付签, QA审计签]·return_type=完成·actor=state-transition.py）＝节点4 判词通过后的迁移经脚本走账直证；
- 节点4 判词总判「通过（收口门绿）」＋qa5 收口判据「可带条件收口」＋主理补窗条件①销账——三件输入链现读闭合（本席不复判其判词本体＝只作节点5 签输入）。

### 签一附带注记（不构成签面条件·如实登记）

- DEF-LIVE-2 附带条件②（缺陷账＋修复薄票随收口笔挂链）**归收口登记笔**＝非发布抽核面条件＝本签不以其未落为拒；挂链是否兑现归主理收口笔与后续审计面核验（见签三注记）；
- stdout 无重定向观测缺口＝条件③沿在册观察沿册（补窗冒烟一次通过未触发归因受阻＝盲区仍宣在位）。

---

## 签二 · 集成验收结论 ＝ **通过（集成面判定成立）**

**结论声明：母票载荷并入网关现势整体——`h_prompt`（/comfy/prompt 整图路）／`/comfy/generate`（语义提交渲染路）／`/comfy/upload/image`（上传透传臂）三提交路＋split-switch 双模开关＋`/comfy/admin` 管控面——并存互不降级：路由册 17 枚闭集在册、三路与开关/管控面邻面回归零红、DEF-LIVE-2 系语义新路覆盖缺口不构成集成面障碍。**

### 取证一 · 路由册与注册面现读

- 路由册真源 `tests/selftest_termdom_rename.py` 现读＝T-0 静态闭集定义「renamed11＋alias＋status＋upload(UPLOAD_LEG)＋admin2＋generate(GENERATE_LEG)」＝**恰 17 枚**（rev-REGCONSUME 随滚注记白纸在册：16→17＝`POST /comfy/generate` 补册＝票面「14→15」系起笔时点差已消解）；
- 本席现跑复跑：`T0a route closure env-off == renamed11 + alias + status + upload + admin2 + generate (17)` **PASS**＋`T0f upload leg registered POST /comfy/upload/image + bare /upload/image zero-registered` **PASS**（命名空间纪律＝default-deny 不放宽）；
- 码面注册现读 `comfy_gateway.py` :4880-4915 枚举现读＝三提交路并存（`POST /comfy/prompt`→h_prompt／`POST /comfy/generate`→`_registry_h_generate`／`POST /comfy/upload/image`→h_upload）＋history×2/queue/view/object_info/system_stats/free/interrupt/status/ports/ws＋`/facade/status` 别名腿＋`POST /comfy/admin/split-switch`＋`GET /comfy/admin` 管控面＋`GET /comfy/metering` 出口（:3081）＝注册面与路由册对位无缺项无越集。

### 取证二 · 集成面复跑（本席现跑）

```
selftest_termdom_rename.py       RESULT: 67 passed, 0 failed    ✓（路由册 17 枚＋T11 系随滚）
selftest_switchctrl.py           RESULT: 23 passed, 0 failed    ✓（双模开关/管控页/两面分治邻面）
selftest_monitor.py              92/92 PASS                     ✓（监视面邻面只增不减）
```

＋签一三册（registry_consume 30/0·parity 55/0·consume_legs 17/17）＝六册读数与前窗（qa4/qa5）在册读数恒等＝集成现势零衰变。双模开关集成语义＝`_weights_gate` 派发位归一两模（直通模旁路／在册模注册面具名拒＋族册观察拍）已在 qa4 判词 AC-8/刀二附判与 switchctrl 23/0 复跑覆盖＝本窗邻面复跑再证零回归。

### 取证三 · 活体锚账本侧复算（只读·非重跑生成）

补窗记录两锚的本席账本侧独立复算：`data/comfy-split-leg/facade_task_metering.jsonl` 现读＝`prompt_id 10b3e59ac60d46a698bae2f28f5dc859` **close 行在位（outcome=done、lat_s=36.2、legs=[["A",1101],["B",3001]]、key=主理验收窗-REGCONSUME补锚-1217、fp=ef2cb6c6）**＝与补窗记录逐字段恒等＝语义路全链闭环＋三段路由多腿落实例的账本直证（本席不复发 GPU 生成＝红线；像素对等读数取值链见下节边界申报）。

### 集成面判定 · DEF-LIVE-2 与集成面关系 ＝ **不构成集成验收障碍**（判定理由三条＋如实登记一枚）

1. **缺陷性质＝新路覆盖缺口非行为回归**（qa5 定性输入＋本窗独立面证）：既有整图路（h_prompt//comfy/prompt）与上传路对本缺陷零暴露面（其消费者自带图不经我方渲染腿）；12-15 同构先例（wf_sig `2e5028f8233ead2a` 占位模板整图提交败案）反证病灶在模板占位本身非语义路集成引入；
2. **可用面已活体首证**：补窗非参考图族注册名 h3c-t2i 全链闭环（账本复算在位）＝语义路对合并面半数查询键（非参考图族侧）集成可用；半数参考图族查询键＝结构性缺口候修复票（REFWIRE 向）另闭＝集成面「并存互不降级」判定不因此翻转；
3. **闸面/开关面集成零损**：主理首窗闸面（401 先于路由/403 `not_in_registry` 具名）＋AC-2 热读（pid 恒等）证成在册；本窗六册复跑恒等＝双模开关、管控面、监视面与语义新路并存的守卫面全绿。
4. **如实登记（登记级）**：本席仓内现读 **REFWIRE 修复票文件未落盘**——`grep -rni refwire` 全仓零命中、`tickets/`＋`tickets/drafts/` 零此名目、`git log --all --grep=REFWIRE` 零命中；DEFECT 缺陷账亦未见独立账件（qa5 判词明示条件②「落缺陷账＋另开修复薄票随收口笔挂链」＝挂主理下一笔在册）。＝「已在 REFWIRE 修复票在开轨上」系主理指令面转述＝本席以盘上证据如实登记＝**票件未落＝不构成集成结论障碍、构成收口登记前置债**（收口笔落账时条件②挂链未兑现＝该笔收口不完整）＝归主理/架构笔走账，本席不代开不代落。

### 渲染结果类证据边界申报（席位纪律白纸）

- AC-1 视觉对等臂输入含渲染结果类工件（两枚 PNG·实例 output 目录＝仓外）：本席红线＝零活体生成执行＋产物居仓外未独立复像素——取值链＝主理补窗记录件（像素面现算读数＝渲染取证工件节）＋本席账本侧 close 行复算佐证＋人类核验闸＝补窗本身为主理人类笔（G4 在场）＝按「渲染取证工件节＋人类核验工件两型成物」输入成立出判；**如实申报＝本席未亲验像素**，若签字席要求像素复算需另窗 GPU 只读臂；
- 机械绿不凑签：本签两枚的输入面均含前窗人类核验工件（节点4 判词/主理两窗记录）＋本席独立复跑面，非以 selftest 全绿单腿凑签。

---

## 席位申报与哈希链

- 写域＝`.collab/audits/`（本件）一枚；代码域/`docs/`/账本/票面/prd-design drafts/RoundAbout 真源零触；git 零写操作（记账归主理收笔沿本窗指令面＝qa5 窗同例＝与前窗 commit 记账惯例差异系指令面约束非席位自改）；
- 同席多并发＝本窗 REGCONSUME 节点5 签字集单实例（qa4 节点4 窗/qa5 追加窗已闭不重叠）；本席不复判 qa4/qa5 判词本体＝不自写自判沿册；
- 判词效力边界＝本两枚签＝节点5 签字集席位签＋集成验收结论＝收口登记输入件；收口登记笔＋DECISIONS/MANIFEST 随滚＋states.json 迁移（5→6）归主理走账＝本席不碰账本；DEF-LIVE-2 定级终裁（§18⑩）归决策者。

哈希链（本席现读实算 sha256）：

- 票面件 `280af4b098b0e035a9a4934ea2d3737a91a798fc8163d9e3e545e0475372da2a`（＝qa5 窗现值恒等✓）
- 节点4 判词件 `1bc0b28d8bb00adc8f3ed5e4084f135aae4b8dd0d51fa9097f2e156b9a6d2732`（＝qa4/qa5 在册值恒等✓）
- DEF-LIVE-2 判词件 `098603e92eee8081e621db4e58a4e7a1c23d61919ac17cbb53f6b1a7eec01858`
- 主理首窗件 `d5ccf64e3a49fcd3b0396da0ed46b4fd16431aa88157fdab444ff74b75263595`（＝qa5 链值恒等✓）
- 主理补窗件 `54de0f5ff5abab9311db5325723c47ab0957a92a5ff84517ca0f067c2c94169d`
- 被验码现值 `registry_face.py fe0e75f0…`／`comfy_gateway.py 103a8d92…`（＝qa5 链值恒等✓＝两码自 `89f07bb` 后零差分再证）
- 现场锚＝开窗 HEAD `4ff2c78`＋工作树零脏＋states.json state 5＋ledger seq 133（4→5 迁移笔 hash `1e9c2c91…`）

（QA 节点5 签字集两枚 · REGCONSUME · 完）
