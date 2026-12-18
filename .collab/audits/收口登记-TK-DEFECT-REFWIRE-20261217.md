# 收口登记 · TK-DEFECT-REFWIRE-20261217-1（语义提交路参考图字段族消费缺口 DEF-LIVE-2）

主理 B2 走账件 · 2026-12-18 · 模板口径＝sop closeout（九节骨架从简，账目全指实据件不复写）

## 一、开工读数
- 放行＝1edc904（D-20261217-RATIFY①＝P2 用户追认转正·draft→正式桶＋租约两臂登记＝engineer 六目＋architect 勘正一枚）；
- 施工锚＝c48e393（开工窗 HEAD）。

## 二、链账表
| 环节 | 实据 |
|---|---|
| 开票/三签 | 1edc904 放行 · 34d22b7 产品两签 · b6d43d0 架构三签 · be3492a QA 三签（节点1~3 集全） |
| 施工 | 69ddbda 载荷（恰五目落租约）＝最小刀三件＋守卫两臂＋随码臂 R8~R11（R7 撞名顺延＝QA 签注记①照落）＋parity P1 两钉滚更（97b01b3b→e33b9e07／7b63c6e2→af8931ba）· 回执＝.collab/returns/engineer/TK-DEFECT-REFWIRE1-施工回执-v1.md |
| 节点4 验收 | f9909ae 判词＝可进节点5（.collab/audits/QA-NODE4-TK-DEFECT-REFWIRE.md·六册独立复跑恒等 46/0·55/0·17/17·92/92·53/0·67/0·AST 段哈希 h_prompt 315d406a/_intake_submit f8d6ac64 基线恒等） |
| 必补项① | 52c32db＝对表读数件补宣⑤ append（票尾预拟文 VERBATIM_MATCH·G-W6 哈希对对象 38ee6b02→f8080eeb9179 现算在册）＝G-W6 终闭 |
| 换码窗 | 主理自行 12-18 12:02:30（队列空窗时点·看门狗自动重拉 pid 39540）·活体＝qwen-image-2.1 403 references_unsupplied 字面到位＋计量 delta=0／minimax_h3_i2v 零槽放行（真表现读零 references 槽＝设计内零误拒）·t2v 602bb0d7 done legs=[[A,1101],[B,3001]] 零回归活体 |
| 席位签 | QA 节点4 f9909ae＋节点5 两枚（32e32886 release-qa／cf03ea15 集成验收）＋节点6 full-rollout 无保留（88f6f357）· 产品节点5 签＝本笔随链（.collab/product/2026-12-18-REFWIRE-节点5-产品签-v1.md） |
| 状态机 | states.json 4→5（seq 141 回流标签「完成」）→5→6→完结随本笔（沿 REGCONSUME seq 133/134 先例） |

## 三、债销账
- 必补项①（补宣⑤）＝52c32db 销✓；
- 签注记三枚（R7 撞名顺延／C8 面值指向／G-W3 受理腿复算）＝施工与节点4 全照落✓；
- states.json 4→5→6→完结迁移债＝本笔随迁销账✓（QA 签一面如实登记项兑现）。

## 四、判据三态
G-W1~W6 全通过（节点4 独立复跑＋节点5/6 复验）＝票 §③ 全绿。

## 五、观察与缺陷账量化节
- 拒面覆盖现值（qa-refwire-n56 现算口径＝去重探针沿 qa5 先例）＝合并面 42 条目／带 references 24 枚／查询键去重 127 中 77 落拒＝条目级 gap=0 恒定；节点4 面值 23 枚/94/124 系口径差（非数据漂移＝models.local.yaml 12-17 22:27 后零再改）＝两读数下语义一致，量化节以现算值为准白纸；
- 收口话术红线在位＝「参考图族已支持」全仓 5 处命中全落禁令语境，零正面宣称；
- 支持面真接线（REFPRUNE 正刀）＝另票候名沿宣＝本票范围零扩张；
- DEF-LIVE-2 销账三病灶＝_FIELD_TYPES references:dict 第十一字段入闸／403 具名拒臂（受理前零计量行）／__REF 占位守卫序列化面。

## 六、挂链
母票链＝REGCONSUME 收口登记 §五 DEF-LIVE-2 挂链三指（2b36023 票件＋qa5 判词＋收口登记承载形制）＝随本笔兑现核销。

## 七、版本针
GATEWAY_VERSION 零 bump＝插件时代票沿册（rev17z 后插件族票 TERMDOM/EXPVIZ/SWITCHCTRL/REGCONSUME 同款零 bump 先例）；MANIFEST 随滚＝2.6x 节本笔带上。

## 八、文档随滚
MANIFEST 新节（REFWIRE 载荷登记）随本笔；backend-plugin-contract 零触（拒码属既有 403 准入族闭集内新增具名码＝契约加键超集律沿宣——references_unsupplied 入契约闭集随下次契约滚更另笔登记，沿 not_in_registry 先例位）。

## 九、遗留与后手
- REFPRUNE 正刀票＝候名另票轨（host pipeline 接线＋upload/image 四目对表在 b6d43d0 在册）；
- 串行闸解锁＝本笔落 HEAD＝TK-DEF-CONDENSEG-20261218-1 开工窗开（写域 split_rules.py 单件与 REFWIRE deny 面零撞沿宣）。
