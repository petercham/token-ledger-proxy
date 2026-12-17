# QA 节点6 full-rollout 单签 · TK-UNIGW-REGCONSUME-20261217-1 · 2026-12-17

- 席位＝QA 新鲜实例（qa7）·节点6 full-rollout 单实例——按表2-3 节点6 签字集出 full-rollout（QA 按声明判据单签）；声明判据＝qa5 附带条件三件现势＋full-rollout 语义本体（现码态 `89f07bb` 载荷作为已上线实体的全面铺开无保留判定）；节点4 判词（qa4）/DEF-LIVE-2 追加复核（qa5）/节点5 两枚签（qa6）不在本窗自评面＝不自写自判边界沿册
- 开窗锚＝HEAD `5e7314e`（〔C1销账〕追加窗段落笔）·`git status --porcelain` 现跑空＝tracked 零脏
- 状态面现读对钉＝`states.json` 本票 `{"state": 6, "ticket_type": "开发"}` ✓；`ledger.jsonl` seq 134＝`5→6` 迁移在册（signs=[产品签, release-qa签, 集成验收结论, 引用继承]·actor=state-transition.py·hash `1a16eca0…`）＝本签时序前提成立
- 红线遵守＝零 GPU key、零活体生成执行、账本（states.json/leases.jsonl/ledger.jsonl）零触零手改、票面零触、RoundAbout 真源零触、git 零写操作（只读 rev-parse/status/log/diff；记账与迁移登记归主理沿 qa5/qa6 窗同例）
- claim 登记表引用申报＝本签件零引用 claim 登记表实例件（全部主张挂仓内现码现读＋本席现跑读数＋账本只读现读）＝投递前对账槽行义务不适用＝如实申报沿前窗同判在册
- 解释器口径＝基座 anaconda `C:/ProgramData/anaconda3/python.exe`（本席自跑不采信任何回执读数）

---

## 总结论 · full-rollout（QA按声明判据单签）＝ **签（无保留签）**

**签字声明：full-rollout（QA按声明判据单签）：TK-UNIGW-REGCONSUME-20261217-1 按声明判据（qa5 附带条件三件）逐条验真成立——①补采锚证成（补窗件现读＋计量册两行独立复算恒等）②修复薄票 REFWIRE 已在盘·DEFECT 账归属口径可采信·挂链语义判定满足（兑现动作白纸归收口登记笔）③stdout 观测盲区沿在册观察不阻签；现码态（`89f07bb` 载荷）零漂移＋五册复跑恒等＋换码后活体面（新路全链闭环＋旧路三段路由零变）直证＝全面铺开判定成立。**

---

## 判据① 补采锚证成 ＝ **验真成立**

**补窗件现读**（`.collab/audits/主理验收窗-REGCONSUME补窗-20261217.md`）：条件①两锚白纸证成——整图提交活体冒烟锚（h3c-t2i 语义路）＋AC-1 视觉对等臂（宿主 1101 同名同参同 seed 对拍）。补窗件现值 sha256=`7239bd54ea7028d4…` ≠qa6 链值 `54de0f5f…`＝追加窗段落笔 `5e7314e` 致文件滚更＝如实登记＝非违例。

**账本侧独立复算**（`data/comfy-split-leg/facade_task_metering.jsonl` 只读现读·本席不复发 GPU 生成）：

```
line 17808 submit 10b3e59ac60d46a698bae2f28f5dc859 wf_sig=22ed5549b55fd96a reg_name=h3c-t2i
                  family=[minimax-h3] kind_task=split kind_w=[unet,lora,clip,vae] steps=30
                  key=主理验收窗-REGCONSUME补锚-1217 fp=ef2cb6c6
line 17809 close  10b3e59a… outcome=done lat_s=36.2 legs=[["A",1101],["B",3001]]
line 17814 submit c44176c49b1443c383f60402b01922e3 wf_sig=22ed5549b55fd96a reg_name=c1-hotprobe-1217
                  key=主理C1窗-1217 fp=64d8e819（追加窗增名臂＝新名提交受理直证）
line 17815 close  c44176c4… outcome=done lat_s=32.8 legs=[["A",1101],["B",3001]]
```

＝与补窗记录逐字段恒等（prompt_id/reg_name/legs/lat/key/fp 六维对位）＝语义路全链闭环＋三段路由多腿落实例＋AC-2 内容真变换绑臂（C1）两枚账本直证在位。

**如实登记一注（登记级·不阻判）**：追加窗记录宣「提交发以 interrupt 即撤（GPU 敞口最小化）」而账本 line 17815 收口行＝`outcome=done lat_s=32.8`＝该发实际跑完而非中途撤成 error——撤拍未遂或撤前已成＝账本面值为准；锚语义（新名可提交→受理→全链闭环）两型读数下均成立＝不构成证成翻转＝归主理记录措辞侧知悉。

**AC-1 像素面边界申报（席位纪律白纸）**：视觉对等臂输入含渲染结果类工件（两枚 PNG 居实例 output 目录＝仓外）＝本席红线零活体生成＋未亲验像素；取值链＝补窗件（主理人类笔·G4 在场·像素现算读数）＋本席账本侧 close 行复算佐证＝「渲染取证工件节＋人类核验工件两型成物」输入成立出判；若签字席要求像素复算需另窗 GPU 只读臂。机械绿不凑签＝本签输入面含前窗人类核验工件＋本席独立复跑面（见语义本体节），非以 selftest 全绿单腿凑签。

## 判据② DEFECT 账＋修复票挂链 ＝ **验真成立（挂链兑现动作白纸归收口登记笔）**

**REFWIRE 票件在盘对钉**（节点5 窗时未落＝本窗补验）：
- `.collab/tickets/drafts/TK-DEFECT-REFWIRE-20261217-1-reference-wiring.md` 现读在盘＝**231 行完整票体**（票头登记区＋三裁定＋①②③④四字段＋租约段＋G-W1~6 验收锚＋勘正预拟附录＋放行登记待笔）＝现值 sha256=`e71b947c99259351…`；开票笔 `2b36023`〔REFWIRE开票〕git log 现读在链（ANCHOR `4ff2c78` 与 qa6 窗锚恒等）；
- **draft 桶＝未派动态**＝放行前零施工白纸自宣（票面状态行）＝与挂链语义相容：qa5 条件②要求＝「落缺陷账＋另开修复薄票随收口笔挂链」＝要求的是**票在开轨上＋挂链动作随收口笔**，不要求修复完工同窗（qa5 §五白纸「拒放刀在岗后敞口即闭，正刀另票不阻收口」＋REFWIRE 裁定二拆票四目在册＝最小刀/正刀 REFPRUNE 另票候名）。

**DEFECT 账归属口径判定＝可采信**：
- 先例现读＝DEF-LIVE-1 无独立账件——其缺陷账落 `.collab/audits/收口登记-TK-UNIGW-SWITCHCTRL-20261217.md` §五「案型随登」节（行 28：DEF-LIVE-1＝登记级·设计内·处置＝已勘正入册）＝本仓缺陷账承载形制＝收口登记件内案型随登节，非独立 DEFECT 账本文件；
- REFWIRE 票面自宣一致＝「缺陷账：DEF-LIVE-2（落账笔归主理收口登记·本票随收口笔挂链＝qa5 附带条件②在册）」＝票与先例两向对位；
- **判定＝「DEFECT 独立账登记归主理收口笔」口径采信**（沿 DEF-LIVE-1 先例承载形制）＝条件②的落账半边在收口笔、开票半边已兑现（本窗补验）；
- 挂链语义满足判定：收口登记笔白纸 DEF-LIVE-2→REFWIRE＝写明票路径＋现值 sha `e71b947c…`＋qa5 判词件 sha `098603e9…` 三指＝挂链成立（REFWIRE 票面 G-W2 已反向引用补窗锚 `10b3e59a…` 不重采＝两票证据链互锁在位）。

**定级注**：P2 系 qa5 建议＋主理采信沿 DEF-LIVE-1 先例＝终裁确认归决策者（§18⑩）＝不入本签射程＝本签不预设定级。

## 判据③ stdout 观察 ＝ **沿在册观察·不阻签（重申宣在位）**

网关门面 stdout 无重定向＝`job.error` 文本/print 行不可回读＝观测盲区沿 qa5 判词＋主理两窗在册宣示＝补窗/追加窗冒烟均一次通过未触发归因受阻＝盲区仍宣在位＝观察级不入缺陷账＝不构成本签回撤输入（REFWIRE 票面边界④已白纸「stdout 重定向观测缺口＝另案零触」）。

## full-rollout 语义本体 ＝ **现码态零漂移＋活体面直证·判定成立**

**被验实体＝载荷笔 `89f07bb576bd4432f04c92d9189aeed528da4dec`（八枚）＝已上线实体（换码已发生于 8080 pid 59744＝沿开发调试窗换码权）。**

1. **零代码差分（本席 git 现读实算）**：`git diff --name-only 89f07bb..HEAD`＝**12 枚全部落 `.collab/`**（audits×5、architect×2、product×2、returns×1、tickets×2）＝代码/测试/配置/数据面零含；`git diff --stat 89f07bb..HEAD -- gateway tests monitor reporting data-defs config.json bootstrap.py`＝**空输出**；
2. **关键码 blob 三方对读**（`git rev-parse` ＋ `git hash-object` 现算）：`registry_face.py`＝`7b63c6e2`／`comfy_gateway.py`＝`97b01b3b`／`plugin_declaration.json`＝`b5adb1ee`＝**payload=HEAD=工作树 三方恒等**＝与 qa6 签件链值逐枚恒等✓；
3. **五册现跑恒等**（本席自跑·不采信回执）：

```
selftest_registry_consume.py    RESULT: 30 passed, 0 failed   ✓
selftest_comfy_split_parity.py  RESULT: 55 passed, 0 failed   ✓
selftest_consume_legs.py        17 checks, 17 green, 0 red    ✓
selftest_termdom_rename.py      RESULT: 67 passed, 0 failed   ✓
selftest_switchctrl.py          RESULT: 23 passed, 0 failed   ✓
```

＝与 qa4 节点4 窗、qa5 追加窗、qa6 节点5 窗在册读数**逐册恒等**＝守卫面无衰变。

4. **换码后活体面账本侧复算**（只读·非重跑生成）：
   - **新路可用**：`10b3e59a` done legs=[[A,1101],[B,3001]]（判据①复算在位）＋`c44176c4` done（C1 增名臂）；
   - **旧路零变**：换码后（ts≥1797486xxx）旧整图路 `6a8442fecee7e778` 三对提交全 done——`7b82c207`（done 32.5s legs=[[T,2001],[D,1101],[B,3001]]）＋`6f4704b3`（done 29.2s 三段路由）＋`9d46f3cf`（done 9.5s 三段路由）＝AC-5 旧路活体冒烟零变账本直证（与 C9 段哈希恒等钉互支）；
   - **错误面收敛于已定性缺陷**：换码后 close error 行＝**恰 4 枚**＝全部＝`2e5028f8233ead2a` 占位模板案型（`686c7e97`/`f290a58b`/`3fbcfbbd`/`3d3cd0c4`＝key=REGCONSUME活窗-1217 验收窗 key）＝零生产消费者流量＝DEF-LIVE-2 已定性覆盖缺口＋REFWIRE 修复在轨＝不构成铺开保留；
   - **闸面零实发拒**：`facade_admission.jsonl` 86 行全 admitted 零拒；四本 jsonl `not_in_registry` 拒行＝**0 枚**＝OBS-1 族册差集 33 枚零实发沿 qa4/产品窗在册延续；`observe_family_book*` 事件行＝0 枚＝观察拍在岗无异常。

5. **投产面边界白纸**：票面 :147 白纸「换码上线＝四段部署流程沿册＝部署动作独立票闸」＝本签判定域＝本仓部署模型内现码态全面铺开（换码已发生于 59744＝沿开发调试窗换码权）；生产投产面另闸沿册＝不入本签射程＝不构成保留。

**保留项清单＝空。** DEF-LIVE-2（P2 候裁·修复在轨）／OBS-1~4（观察登记级）／DEF-2 报文形制（不归零沿册）＝均经 qa4/qa5 判据框架判为不挂铺开判定＝本窗账本复算（错误面恰 4 枚验收 key＋拒行零实发）再证。

---

## 对收口登记笔的前置要求（白纸）

1. **条件②挂链兑现**：收口登记笔 §案型随登须落 DEF-LIVE-2 行（定性＝真缺陷·定级 P2 候裁·处置＝修复薄票已开票在轨）＋挂链指射＝REFWIRE 票路径 `.collab/tickets/drafts/TK-DEFECT-REFWIRE-20261217-1-reference-wiring.md` ＋现值 sha `e71b947c…`＋qa5 判词件 sha `098603e9…`＝三指齐＝挂链闭合；承载形制沿 DEF-LIVE-1 先例（收口登记件内案型节，非独立账本文件）；
2. **C1/C2 销账状态随登**：产品节点5签 C1＝追加窗已销（`5e7314e`）；C2＝随本笔挂链兑现即销；qa5 条件①已销（补窗）·②随本笔·③沿观察沿册；
3. **文档随滚归主理闸**：APIDOC 路由闭集（`/comfy/generate` 入册）＋注册名提交节＋MANIFEST 版本针＝现读 `git grep '/comfy/generate' docs/` 仍零命中（qa6/产品窗在册沿至本窗）＝收口笔若未随滚该笔自身不完整＝归主理笔自责（沿 P-4 批版解耦律）；
4. **迁移登记走脚本**：本 full-rollout 签落账＝`state-transition.py` `6→完结` signs=[full-rollout（QA按声明判据单签）]（沿 OPS-1206 五笔＋SWITCHCTRL seq 129 先例）＝归主理 B2 面＝本席零触账本；
5. **定级终裁归决策者**：DEF-LIVE-2 P2 建议＋REFWIRE 定级采信行（票头「定级」段）＝§18⑩ 确认笔归决策者随收口或另笔＝不入本签效力域。

## 席位申报与哈希链（本席现读实算 sha256）

- 写域＝`.collab/audits/`（本件一枚）；代码域/`docs/`/账本/票面/prd-design drafts/RoundAbout 真源零触；git 零写操作（记账归主理沿 qa5/qa6 窗同例＝指令面约束非席位自改）；
- 同席多并发＝本窗 REGCONSUME 节点6 full-rollout 单实例（qa4/qa5/qa6 窗已闭不重叠）；本席不复判 qa4/qa5/qa6 判词本体＝不自写自判沿册。

哈希链：
- 票面件 `280af4b098b0e035a9a4934ea2d3737a91a798fc8163d9e3e545e0475372da2a`（＝qa5/qa6 链值恒等✓）
- 节点4 判词件 `1bc0b28d8bb00adc8f3ed5e4084f135aae4b8dd0d51fa9097f2e156b9a6d2732`（＝qa5/qa6/产品窗链值恒等✓）
- qa5 DEF-LIVE-2 判词件 `098603e92eee8081e621db4e58a4e7a1c23d61919ac17cbb53f6b1a7eec01858`（＝qa6/产品窗链值恒等✓）
- qa6 节点5 签件现值 `9fb233b3b5915e4e…`（前无他值可对＝现读）
- 补窗件现值 `7239bd54ea7028d4…`（≠qa6 链值 `54de0f5f…`＝追加窗段落笔 `5e7314e` 致滚更＝如实登记＝非违例）
- 产品节点5签件现值 `8a8c134ba2a911e8…`（现读）
- REFWIRE 票件现值 `e71b947c99259351…`（新落盘·开票笔 `2b36023` 现读在链）
- 被验码 blob＝`registry_face.py 7b63c6e2`／`comfy_gateway.py 97b01b3b`／`plugin_declaration.json b5adb1ee`（payload=HEAD=工作树 三方恒等＝qa6 链值恒等✓＝零漂移再证）
- 现场锚＝开窗 HEAD `5e7314e`＋工作树零脏＋states.json state 6＋ledger seq 134（`5→6` 迁移笔 hash `1a16eca0…`）

（QA 节点6 full-rollout 单签 · REGCONSUME · 完）
