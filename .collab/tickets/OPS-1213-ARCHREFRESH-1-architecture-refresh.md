# OPS-1213-ARCHREFRESH-1 维护票（登记面）：架构书现势刷新（§六 施工路线段＋未定项登记目＋挂账现势补行）

- Status: **正式**（主理转正 2026-12-14＝维护微档「票面＋施工面同轮」沿 OPS-1123-DOCSRENAME 先例；刷新后钉 65f684d5b8861cbf044412613b230c6e1dea0074／60 行入 411e71c 记账笔照登核实✓；搬桶 tickets/ 随转正笔）。
- 票型＝**维护票（微档·施工票通道·文档面）**·准入四判据自查一行＝**零 API 变更 ∧ 零契约变更 ∧ 文档面 ∧ 沿册裁定汇编 ✓**（本笔只汇编已裁在册件＝收口登记＋链笔号只指不搬，零新立判据零新立裁定）。
- 起草席位／修票权席位＝architect
- 开端读数（起笔当轮现读）：ANCHOR＝`07b2d5f`（HOOK 收口笔＝HEAD 现读）；`docs/unigw-architecture.md` 刷新前钉＝`185b1fc354963c07d78a6a76a4a5fe18aaeaf0f1`／**48 行**；刷新后行数＝**60 行**（新 blob 文件自含自身哈希不可＝入刷新记账笔 commit subject 照登，沿 CONTRACT-FINAL 480a131「钉入记账笔」先例）。
- 编号自查＝tickets 桶＋tickets/drafts＋ledger（ledger.jsonl/leases.jsonl）＋全 `.collab/` grep＋`git log --all --grep`＝"OPS-1213-ARCHREFRESH" 当轮现读**零命中**＝票号可用。
- countersign 呈报值＝族体 `sha256("OPS-1213-ARCHREFRESH")[:16]`＝**`755a76594adc11a9`**；含顺位后缀现算 `sha256("OPS-1213-ARCHREFRESH-1")[:16]`＝`eccc594786361b8e`
- 候裁点＝**零枚**（纯汇编件＝无手段级分歧可裁）
- 候处置完成条件＝无此类登记
- 止痛归因声明＝不适用（非缺陷票）
- 三问可答字段＝豁免申报一行＝机制本体真源＝DECISIONS 裁决链（KERNEL4-ADJ/HOOK4-ADJ/SEQLEG-ADJ/HOOKSEQ-FORMAL 各节）＋七枚收口登记在册，本笔＝现势投影汇编笔
- 三域归属＝文档面（定案地图）
- 威胁实例背书＝不适用（零机器面变更）；推演面一枚＝「§六 陈旧段误导排刀＝把已闭未定项当开放项重复开票」＝本笔即该风险的封堵件（已实发形态：§六 只写"内核五件后续票→…→seq 腿"＋"刀二＝已可开候票"＝与六笔收口实态脱节＝起笔现读坐实）
- 产品闸状态＝判定件指向＝本架构书本体 §六（刷新笔即施工面）＋DECISIONS `DEC-HOST-20261213-KERNEL4-ADJ`／`-HOOKSEQ-FORMAL`（blob 随冻结笔＝起草轮现读）
- 产品符合性确认＝零用户可见行为变化（纯文档面）
- 前端三闸输入声明＝不适用（非前端类·申报一行）

## ① 目标／② 规格（写集闭集 exact·单枚）

```
docs/unigw-architecture.md   ← 唯一写枚：§六 段现势刷新＋文档头维护刷新行（Status 沿形制补钉注）
```

改动三面（全部＝已裁在册件汇编，指针只指不搬）：
1. §六 改为现势＝刀一✓＋内核五件票链已收口四票（REG `ded8b36`／OBS `682bbfb`／ENVFACT `54b70a7`／SEQLEG seq 腿 `d9dd00d`／SUBLEG 并轨本体 `46cbc01`·各带收口登记指针）＋HOOK 挂点位先行件✓（`6d8cbd4`·注＝挂点位先行、语义搬家归插件重构刀另票）＋路由门禁＝唯一未开件·真闸点名＝候 C2 门机制拆刀料（K-7 抽取枝·时点归 C1 该件开票）。
2. 「未定项登记」目收敛＝注册表载体/校验器规格/render_hint 枚举/env_profile 键名册/seq last-seq 落位＝五枚全部已闭（各指收口登记）；残存未定项＝路由门禁门机制接口面一枚（候料）。
3. 挂账现势补行＝SUBLEG 换轨（已裁甲＝薄票＋口令窗·薄票＝TK-UNIGW-SUBLEGSW-20261213-1 draft 在场）；gate-events "seq" 撞名债（H-3 甲补料·随 C2 插件重构刀另票）；GS-4 弃权臂残留名（OPS-1213-GS4NAME-1 draft 在场）；B5 日报进程化另立候裁不变；C2 受守启用候口令不变。
4. 文档头补维护刷新行＝刷新前钉＋刷新后钉口径（新 blob/行数入记账笔 subject 沿现形制）＋countersign 照登。

**禁动面**＝DECISIONS.md 正文（append 一笔刷新登记归主理誊录＝架构席零改写）；`docs/**` 他枚；其余全部。

## ③ 验收标准（全机械可判）

- G1 `git diff --name-only 07b2d5f..HEAD`（刷新笔落仓后）输出＝恰 `docs/unigw-architecture.md` 一枚；
- G2 刷新前行钉对读＝`git show 07b2d5f:docs/unigw-architecture.md | git hash-object --stdin`＝`185b1fc3…`＋行数 48（票面开端读数零漂直证）；
- G3 汇编纪律＝§六 新文本中全部链笔号/收口登记路径/票号可逐一回指在册实体（收口登记七枚＋DECISIONS 节名 grep 命中）＝零册外引用；
- G4 `git diff 07b2d5f..HEAD -- .collab/decisions/DECISIONS.md gateway/ tests/` 输出**空**（裁决册零改写＋机器面零触）。

**灰度判据（票内声明字段）**＝纯文档面＝免灰度（G1–G4 全绿即收口）。
**证伪条件（票级）**＝G1 非单枚＝越界回退修票；G3 出现册外链笔号＝幻觉引用＝即停上报。

## ④ 边界约束

- 本票零代码＝「票面先行不落代码」三件制的文档面件；
- 邻注候观（不扩本票写集）＝`data-defs/keys-pull-note.md` §〇引用「架构书 blob `185b1fc3…`／48 行」随刷新漂钉＝归后续票随动或主理微修单（不在本票写域＝如实登记）；
- commit subject 前缀 `[OPS-1213-ARCHREFRESH-1]`＋禁 @ 字符＋不 push（主理冻结）。

## 五、租约＋countersign（呈报字段）

- 本票施工面已由架构席写域内直接落位（docs/ ∈ 架构席可写＝设计/开发票/边界约束面），**不另发 engineer 租约**；
- countersign 呈报＝`755a76594adc11a9`（族体）／`eccc594786361b8e`（含后缀照登）；
- claim 登记表零引用＝投递前对账槽行不适用＝如实申报。

## 六、候裁面

零枚（纯汇编）。

（票体完）
