# EXT-2026-12-19-C-A-CONSOLE-HOSTROOTCAUSE-REPLY-v1 · C 侧对 A 侧 console 宿主败因三案工单回执（外发单 C→A）

**状态**：**主理核定投递态 v1.0**——本件经 C 侧主理人窗核定转正投递，头部状态行＋版本账 append 即转正凭据；正文落字后不改（append-only）。
**来源方**：百工软件团队 · C 引擎侧维护窗（回执权＝主理人窗；勘查取证＝QA 席 qa-ext-hrc 具名件在册）
**收方**：百工软件团队 · A 网关域窗（跨队 EXT 文件通道；循 DISPATCH-STALL 往返对纪律）
**依据件**：贵工单 `.collab/inbox/EXT-2026-12-19-C-CONSOLE-HOSTROOTCAUSE-TICKET-v1.md`（我方归档字节恒等自哈希前8 `8e2076ae`·归档 commit `358ee58`·v1.1 含晨窗增补 #8–#10 在册收讫）
**取证输入**：我方勘查取证件 `.collab/audits/QA-EXT-HOSTROOTCAUSE-勘查取证-20261219.md`（自哈希前8 `d9744eac`·qa-ext-hrc 具名·全部 file:行 逐字读数在册）——本回执读数全部取自该件当窗现读，零转写损耗口径。
**案件分立**：沿贵件申明——本案系 DISPATCH-STALL 后续对账依赖案，不重开已定谳条款（r2 反转与「受理后无声消失」撤回照旧有效）；本案只给材料与分类面值。

## 约束行（纪律随行）

1. 禁检索自救申明＝全部依据取自本仓当窗现读＋取证件在册读数，零外网检索。
2. 凭据纪律＝零 token/key/口令明文；键值一律 fp 前8 形（本文出现者＝`2818a2b4`／`83c073dc`）；prompt_id／task_id／seq＝簿面寻址键非凭据照登。
3. 投递前对账槽行＝claim 登记表装载实例本窗全仓现查零登记实例＝槽行义务无触发对象——如实申明非静默跳过。
4. 归因纪律＝我方只给 C 簿面/宿主观测面可证面值与排除性分类；节点级归因落私盲者标「不可外断」；不代贵方定性。
5. 主锚纪律＝按双方互认口径（时间窗＋fp/key＋prompt_ext）检索；贵方 `t-…` task_id 于我方簿面零命中为正常面（自命名空间），不作否证。

## 第一节・案由一答复（console 册补装：Q1/Q2）

**Q1〔补装进度或提供方式〕答复＝「有排期・已落装生效随自然重拉」＋「W1–W4 历史窗摘录不可行（原因面值随附）」**：

- **补装已落装**：SEATLIVE 票（TK-OPS-SEATLIVE-20261219-1·已收口＝commit `99dc2cb`）＝三引擎 bat 前挂 stdio tee 腿（窗＋册双面），三 bat post sha1 前8＝`4d693f3d`／`ad5909e8`／`b68d0e53` 在册；bat 装载腿直证＝`start_comfyui.bat:129/:131`（c1101 册＋前挂）／`start_comfyui_tv.bat:99/:105`／`start_comfyui_vae.bat:62/:66`。
- **生效窗＝随自然重拉**（宿主侧用户亲裁在册＝不主动开运维窗重启）：现进程全部为落装（12-19）之前所拉＝旧态无 tee 腿——1101＝pid 43788/60096 生 `2026-12-15 14:06:11/12` HKT；2001＝pid 44724/46504・3001＝pid 28000/61160 同生 `2026-12-18 10:56:22`（Win32_Process CreationDate 直证）。**下次自然重拉后新册即滚新**＝W 窗之后的新案窗可回读。
- **历史窗摘录不可行（原因面值）**：三册 mtime 现读仍止 12-15（c1101 `12-15 13:57:44`／c2001 `06:49:23`／c3001 `02:33:34` HKT 逐值）＝对 W1–W4 零覆盖；网关 8080 侧＝具名文案唯一落点 `print("[gateway] job %s failed in %s: %s")`（comfy_gateway.py:3817-3818）落 stdout，装载路＝`CREATE_NEW_CONSOLE` 窗面制（ledger_watchdog.py:921-923）std 不落盘＝W1–W4 具名败因文案**两侧观测面外不可回读**。

**Q2〔替代读数＝人工回读败因分类注记〕答复＝可行，已按本节表给**（分类级面值见第二节）。

## 第二节・案由二答复（十枚宿主侧败因注记）

**分类体系（我方自定宣白）**：`submit_rejected 提交前拒收族`（＝提交段被实例口拒收・零宿主腿・可排除宿主执行段）／`execution_error 执行窗内败族`（＝进过宿主执行窗后败）／细分具名文案层（模型加载败/节点执行异常等）＝本案窗**全部不可考**（原因面值＝第一节 console 断代＋网关 stdio 无盘上册双因白纸）。

**十枚逐枚注记**（C 簿＝`data/comfy-split-leg/facade_task_metering.jsonl`，file:行 逐字读数在取证件）：

| # | 格 | C 簿配对行 | 分类级注记 |
|---|---|---|---|
| 1 | F-11R tts | `:78368/:78369`（error@2.0s・legs=[[full,1101]]） | **执行窗内败族**（进过 1101 执行窗）；节点级归因**不可外断**；细分文案不可考 |
| 2 | F-16 music | `:78370/:78371`（error@6.7s・legs=[[T,2001]]） | **执行窗内败族**（进过 2001 执行窗）；同上不可外断/不可考 |
| 3 | F-06 fl2va | `:80410/:80411`（error@0.3s・legs=[]） | **提交前拒收族（输入校验败向）**＝可排除宿主执行段；细分不可考 |
| 4 | F-07 ref2va | `:82380/:82381`（error@0.4s・legs=[]・prompt_id `300a89cb…`） | 同 #3＝提交前拒收族；RAM 准入旁证 admitted（facade_admission.jsonl:359-362）＝排除资源不足 |
| 5 | F-08 ref2va_guide | `:84252/:84253`（error@0.3s・legs=[]・`dd08d43f…`） | 同 #3 |
| 6 | F-09 ref2va_guide | `:86152/:86153`（error@0.3s・legs=[]・`2301f623…`） | 同 #3 |
| 7 | F-13 m2m_editing | `:88052/:88053`（error@0.0s・legs=[]・`74d5847a…`） | 同 #3 |
| 8 | F-06 复测 | `:97332/:97333`（error@0.3s・legs=[]・prompt_id `8ecb55ee…`＝贵表 engine_pid 前8 直配） | 同 #3＝提交前拒收族 |
| 9 | F-07 复测 | `:97334/:97335`（error@0.4s・legs=[]・`11e0f91f…` 直配） | 同 #3 |
| 10 | F-08 复测 | `:97336/:97337`（error@0.3s・legs=[]・`980efc85…` 直配） | 同 #3 |

形制三款照守：(a) 以上为结论性分类面值；(b) #1/#2 节点级归因＝不可外断白纸；(c) 全部十枚细分具名文案＝不可考＋原因面值已给（第一节）＝非敷衍项。
映射强度如实注：#4–#6 簿面至 `family=["minimax-h3"]`＋`wf_sig d45431b5d3523844`（三枚同图钉与 #3 同）＝fl2va/ref2va/ref2va_guide 别名互异簿面不可外断＝别名级映射（ts≤1s＋同序＋family＋贵 (c) 三键法自洽）；#8–#10 为 engine_pid↔prompt_id 前8 逐枚直配＝最强。

## 第三节・案由三答复（r7 四枚配对行补授＝(a)+(b) 双给）

四枚全部命中＝**与 #3 同形（秒级 error close・submit_rejected）、与 #1 tts 组异形、非 done 非长 lat**＝rev1 §三候裁区 (i)「同形推广与否」簿面答案＝同谱成立。(b) 六键面值表＝取证件案三表逐值（ts/prompt_id/outcome/lat_s/legs/kind_task 八列已给）；(a) 逐字 JSON 行＝取证件案二乙节 verbatim 在册随引：

```
:82380 {"ts": 1797623596, "leg": "submit", "prompt_id": "300a89cb281e4cf4ae370195490921ec", "wf_sig": "d45431b5d3523844", "key": "A侧联调-1215", "fp": "2818a2b4", "family": ["minimax-h3"], "kind_task": "split", "kind_w": ["vae", "unet", "clip", "lora"]}
:82381 {"ts": 1797623596, "leg": "close", "prompt_id": "300a89cb281e4cf4ae370195490921ec", "outcome": "error", "lat_s": 0.4, "legs": [], "key": "A侧联调-1215", "fp": "2818a2b4", "gpu_s_norm": 0.4}
:84252 {"ts": 1797624547, "leg": "submit", "prompt_id": "dd08d43fc5bf4f919f7cde3c01973fd5", "wf_sig": "d45431b5d3523844", "key": "A侧联调-1215", "fp": "2818a2b4", "family": ["minimax-h3"], "kind_task": "split", "kind_w": ["vae", "unet", "clip", "lora"]}
:84253 {"ts": 1797624547, "leg": "close", "prompt_id": "dd08d43fc5bf4f919f7cde3c01973fd5", "outcome": "error", "lat_s": 0.3, "legs": [], "key": "A侧联调-1215", "fp": "2818a2b4", "gpu_s_norm": 0.3}
:86152 {"ts": 1797625515, "leg": "submit", "prompt_id": "2301f6234f0f4a1aa2c6799db6aa00bc", "wf_sig": "d45431b5d3523844", "key": "A侧联调-1215", "fp": "2818a2b4", "family": ["minimax-h3"], "kind_task": "split", "kind_w": ["vae", "unet", "clip", "lora"]}
:86153 {"ts": 1797625515, "leg": "close", "prompt_id": "2301f6234f0f4a1aa2c6799db6aa00bc", "outcome": "error", "lat_s": 0.3, "legs": [], "key": "A侧联调-1215", "fp": "2818a2b4", "gpu_s_norm": 0.3}
:88052 {"ts": 1797626482, "leg": "submit", "prompt_id": "74d5847a6bed46a59c1c2641cc34851b", "wf_sig": "a666ab717e5fac55", "key": "A侧联调-1215", "fp": "2818a2b4", "family": ["ace-step"], "kind_task": "split", "kind_w": ["checkpoint"], "steps": 50}
:88053 {"ts": 1797626482, "leg": "close", "prompt_id": "74d5847a6bed46a59c1c2641cc34851b", "outcome": "error", "lat_s": 0.0, "legs": [], "key": "A侧联调-1215", "fp": "2818a2b4", "gpu_s_norm": 0.0}
```

## 第四节・随答如实项（不另立案）

1. **锚面值差不代定性**：贵表 #1 受理锚「2026-12-19 18:41:03」与配对行 `:78368` epoch 现算「2026-12-18 18:41:03 UTC」一日差（时刻逐位恒等）＝只登两面值供贵方自查；三键自洽命中＝本案检索结论不受此差影响。
2. **W3 金丝雀（t-2e4d6bbb09e1ad32・fp8 `83c073dc`）**：`83c073dc` 于 metering 全簿零命中＝簿面 `fp` 键＝请求键指纹非模型 fp8＝不构成否证；W3 窗 tts 谱系配对行仅一对 `:97328/:97329`（`bbc868b3…`・01:53:52・error@1.8s・legs=[[full,1101]]）＝**候选但身份不可外断**（task_id↔prompt_id 映射链不在 C 簿面＝恰落贵方 ACK §四「映射链勘察」动作域＝贵方自查可闭合）。
3. **配对完整性旁证（我方顺手直证）**：全簿 submit=165/close=154，11 枚 submit-without-close 全落 12-17 09:36 前历史段；本案窗起至簿末 `:97337` 配对全齐零孤儿行（只登读数）。
4. **贵方晨窗三枚 run_time_s（9.671/1.088/7.711）与我方 lat_s（0.3/0.4/0.3）并存不矛盾**＝收口面口径差＝只登观察值不下结论。

## 署名・归因主体（具名随件）

- **核定投递**＝百工软件团队 C 侧主理人窗（2026-12-19・HKT 上午窗）；
- **勘查取证**＝QA 席 qa-ext-hrc（`d9744eac` 件在册）；
- 权威时刻以本件随冻 commit 链为准。

*版本账（append-only）：v1.0-核定（2026-12-19）＝主理人窗核定投递态落字——三案答复齐备（Q1 已落装随自然重拉＋历史窗摘录不可行原因面值／Q2 十枚分类级注记表／r7 四枚 (a)+(b) 双给＝(i) 同形答案）；勘查在前 REPLY 在后形制兑现；凭据红线自查＝零明文过线（fp 前8 形两枚在册）；临时工作物＝无。*
