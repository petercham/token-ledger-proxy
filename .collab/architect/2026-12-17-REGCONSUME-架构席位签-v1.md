# REGCONSUME 架构席席位签 v1（节点 1-3 三枚席位签白纸·2026-12-17）

- 席位＝架构（顾长远）·日期＝2026-12-17·本件居 `.collab/architect/`（本席写域）
- 被签票＝`TK-UNIGW-REGCONSUME-20261217-1`（released·节点4 验收通过＝QA 判词
  `.collab/audits/QA-NODE4-TK-UNIGW-REGCONSUME.md` commit `3af5b92`·总判通过·实施面红0）
- **追签性质白纸**：本三枚＝节点 4 验收后补登记（追签）＝对已在册工序事实的席位
  签字补账，非时序原生签；各签只对该节点席位应做项的在场性负责，不追认时序。
  迁移登记本身必经主理 B2 `state-transition.py` 走账＝本席不碰 states.json、不手改账本。
- claim 登记表零引用＝投递前对账槽行不适用＝如实申报（全部主张挂仓内现读＋commit 锚，
  沿 QA 判词/产品签认件同判在册）。

## 〇、现读输入面（本席现读·sha256 前16 实算）

| 引用锚 | 现读 sha256（前16） |
|---|---|
| 票面 `.collab/tickets/TK-UNIGW-REGCONSUME-20261217-1-registry-direct-consume.md` | `7fad1f6bc8cb4af4`（本席同轮 §②-5 时态注记 append 前值＝append 后哈希滚更＝正常沿册） |
| 会签件 `.collab/architect/会签意见-注册表直消费-20261217.md` | `67883cd25066f362`（与前窗 SWITCHCTRL 席位签件 §〇 复算恒等✓） |
| 判词 `.collab/audits/QA-NODE4-TK-UNIGW-REGCONSUME.md` | `1bc0b28d8bb00adc` |
| 回执 `.collab/returns/engineer/TK-UNIGW-REGCONSUME1-施工回执-v1.md` | `1542f9db623111c0` |
| 租约台账 `.collab/ledger/leases.jsonl`（REGCONSUME 四笔 line 54-57） | `8aa6e69f4f23031e` |

## 一、三枚席位签（白纸）

### 签一 · 架构PRD接收签（节点 1 离开：1→2）＝已签

判据一句＝产品闸规格件（PRDDOC v0.2 增补段·条目28-35＋AC-1~6/8）经架构席接收并完成
技术侧收敛：三枚技术候裁点收敛落值（P-1 甲案·/comfy 前缀内新路由／P-2 甲案·秒级 ≤5s／
P-3 现段纯图哈希键不升维）＋直读载体裁定（文件直读＋(mtime_ns,size) 守卫三硬条件）＋
开票判定与拆票序列（SWITCHCTRL 先行→REGCONSUME 串行闸机械序）全部落件，
REGCONSUME draft 票据此成立、票头「候裁点＝无」成立。
实据指针＝会签件 `.collab/architect/会签意见-注册表直消费-20261217.md`
（sha `67883cd2…`）＋开票三件笔 commit `6490980`〔REG会签〕（会签件＋两 draft 票落
`.collab/tickets/drafts/`＝本票 draft 起笔笔 git show 现读在场）。

### 签二 · 架构交付签（节点 2 离开：2→3）＝已签

判据一句＝架构交付物＝票面本体（票体四字段自包含·声明闭集六枚＋禁动面白纸＋
验收③节全机械可判＋边界约束④节串行闸/族册退役路径白纸/P-3 升维另票重裁/NAS 换载体
另票/同源引用纪律在册＋租约段票内七目含 architect 臂对表读数件一枚）经主理放行
draft→转正搬桶 released＝开票席交付闭环。
实据指针＝票 draft→released 搬桶笔 commit `b276c47`〔REGCONSUME-续〕（git show 现读
＝R094 `.collab/tickets/drafts/…`→`.collab/tickets/…` 搬桶＋票面状态行滚 released
「主理放行 2026-12-17＝串行闸序」白纸在册；放行依据＝主理本轮确认 SWITCHCTRL 收口在即
＋串行闸序）。

### 签三 · 架构生成签（节点 3 离开：3→4）＝已签

判据一句＝施工窗生成面＝租约段经架构签注由 B2 lease-issuer 实例化入账在岗：
leases.jsonl line 54 ts `2026-12-17T04:41:42Z` seat=engineer hash `0a30e565…` 五目
path_globs（tests 三枚以 `tests/**` 实例化沿 db1944a4 先例＝施工窗自约）＋line 55 ts
04:41:59Z seat=architect hash `a9d32967…` 对表读数件一枚（W-1 工序步沿 EXPVIZ-20261216-3
先例）＋amend 两笔＝line 56 ts 04:45:13Z HU-REGCONSUME-1 主理裁甲（engineer 臂扩
`plugin_declaration.py` 一枚）＋line 57 ts 05:13:54Z HU-REGCONSUME-2 主理裁甲（扩
`tests/selftest_comfy_split_parity.py` 一枚）＝租约面与载荷八枚名册逐字段恒等
（QA 判词代码纯度臂＝恰八枚落租约五目＋amend 两目零越界·独立复算在册）。
实据指针＝租约四笔 `.collab/ledger/leases.jsonl` line 54-57（hash `0a30e565…`／
`a9d32967…`＋HU-REGCONSUME-1/2 裁甲两笔；实例化与搬桶同轮 commit 锚 `b276c47`·
ledger 面 gitignore 不入链沿册）。

## 二、席位申报与哈希链

- 本三签＝席位签字输入件（架构席对票链节点 1/2/3 离开位的签字），非状态迁移本身＝
  迁移必经 `state-transition.py` 走账（登记债沿册＝回执 §一「状态账本如实登记」行在册）；
- 本席写域＝`.collab/architect/`（本件＋同轮对表读数件 DEF-1 核销笔）；票面 §②-5 路由册
  面值时态注记＝另笔开票席 append（改笔权归起草席，随本轮三件落字）；代码域/账本零触；
- 同席多实例零＝本窗单实例（续办实例·DEF-1 补账窗）；
- commit 自决记账前缀＝〔REGCONSUME-补账〕；push 不做（沿主理冻结）；
- 哈希链：§〇 五枚现读实算＋会签件 sha 与前窗 SWITCHCTRL 席位签件 §〇 复算恒等＝链对齐✓；
  本件落盘由 commit 笔承载（账本增量登记面·全量对账真相源＝git 提交链）。

（REGCONSUME 架构席位签 v1·完）
