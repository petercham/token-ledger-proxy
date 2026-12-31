# SWITCHCTRL 架构席席位签 v1（节点 1-3 三枚席位签白纸·2026-12-17）

- 席位＝架构（顾长远）·日期＝2026-12-17·本件居 `.collab/architect/`（本席写域）
- 被签票＝`TK-UNIGW-SWITCHCTRL-20261217-1`（released·节点4 验收通过＋qa2 追加判定
  DEF-LIVE-1＝设计内登记级＋主理活体窗补采证成＋产品签认三件套在册）
- **追签性质白纸**：本三枚＝节点 4 验收后补登记（追签）＝对已在册工序事实的席位
  签字补账，非时序原生签；各签只对该节点席位应做项的在场性负责，不追认时序。
  迁移登记本身必经主理 B2 `state-transition.py` 走账＝本席不碰 states.json、不手改账本。
- claim 登记表零引用＝投递前对账槽行不适用＝如实申报（全部主张挂仓内现读＋commit 锚，
  沿节点4 判词/产品签认件同判在册）。

## 〇、现读输入面（本席现读·sha256 前16 实算）

| 引用锚 | 现读 sha256（前16） |
|---|---|
| 票面 `.collab/tickets/TK-UNIGW-SWITCHCTRL-20261217-1-control-plane-infra.md` | `a1923d03dcc5feab`（勘正段入场前值＝QA 判词/产品签认件现读复算恒等✓；本席同轮 DEF-1 勘正段 append 后哈希滚更＝正常沿产品签认件 §〇 注同判） |
| 判词 `.collab/audits/QA-NODE4-TK-UNIGW-SWITCHCTRL.md`（含 qa2 追加判定段） | `a714717f5d1c0bca` |
| 产品签认 `.collab/product/2026-12-17-SWITCHCTRL-产品签认-v1.md` | `ffd26f11b5ce77a6` |
| 会签件 `.collab/architect/会签意见-注册表直消费-20261217.md` | `67883cd25066f362` |
| 租约台账 `.collab/ledger/leases.jsonl`（line 52 签注笔＋line 53 lease_amend） | `67729f4b7e680b95` |

## 一、三枚席位签（白纸）

### 签一 · 架构PRD接收签（节点 1 离开：1→2）＝已签

判据一句＝产品闸规格件（PRDDOC v0.2 增补段 7.5＋九节·条目33–35＋AC-7~14）经架构席
接收并完成技术侧收敛：三枚技术候裁点收敛落值（P-1 甲案·`/comfy/*` 域内新路由／
P-2 甲案·秒级 ≤5s／P-3 现段纯图哈希键不升维）＋直读载体裁定（文件直读＋(mtime_ns,size)
守卫三硬条件）＋开票判定与拆票序列（SWITCHCTRL 先行→REGCONSUME 串行）全部落件，
票头「候裁点＝无」据此成立。
实据指针＝会签件 `.collab/architect/会签意见-注册表直消费-20261217.md`
（sha `67883cd2…`·落笔 commit `6490980`〔REG会签〕开票三件笔）。

### 签二 · 架构交付签（节点 2 离开：2→3）＝已签

判据一句＝架构交付物＝票面本体（票体四字段自包含·声明闭集六枚＋禁动面白纸＋
验收③节全机械可判＋边界约束④节串行闸/同源引用纪律在册）已 draft 落桶并经转正
搬桶 released＝票面 v1.1 签注轮修票（admin 页资产落位改插件自家目录＝表2-1
engineer 写域行原样实例化零扩权）＝开票席交付闭环。
实据指针＝票 draft→released 搬桶笔 commit `2b463d8`〔REG会签〕（drafts/→tickets/
搬桶＋状态行滚 released＋租约 B2 实例化入账）。

### 签三 · 架构生成签（节点 3 离开：3→4）＝已签

判据一句＝施工窗生成面＝租约段经架构签注由 B2 lease-issuer 实例化入账在岗：
leases.jsonl line 52 ts `2026-12-17T03:23:53Z` hash `db1944a42b058479…` 五目
path_globs＋countersign `architect:REGCONSUME开票会签放行笔（主理2026-12-17放行确认·
串行闸首位）`＋交集闸在飞分母逐核互斥签注随笔入账；line 53 lease_amend ts 03:35Z
（HU-SWITCHCTRL-1 主理裁甲＝租约扩两枚 plugin_declaration.py＋
selftest_comfy_split_parity.py）＝租约面与载荷八枚名册逐字段恒等（QA 判词 §C 对钉在册）。
实据指针＝租约签注笔 `.collab/ledger/leases.jsonl` line 52（hash `db1944a4…`）＋
lease_amend line 53（commit 锚＝搬桶笔 `2b463d8` 同轮·ledger 面 gitignore 不入链沿册）。

## 二、席位申报与哈希链

- 本三签＝席位签字输入件（架构席对票链节点 1/2/3 离开位的签字），非状态迁移本身＝
  迁移必经 `state-transition.py` 走账（登记债沿册＝QA 判词 §缺陷清单 states.json 行在册）；
- 本席写域＝`.collab/architect/`（本件）；票面 DEF-1 勘正改笔＝另笔开票席 append
  （改笔权归起草席，随本轮四合一任务第二件落字）；代码域/账本零触；
- 同席多实例零＝本窗单实例（续办实例·前轮已收线）；
- commit 自决记账前缀＝〔REGCONSUME-续〕；push 不做（沿主理冻结）；
- 哈希链：§〇 五枚现读实算＋会签件/票面件与前窗复算恒等＝链对齐✓；
  本件落盘由 commit 笔承载（账本增量登记面·全量对账真相源＝git 提交链）。

（SWITCHCTRL 架构席位签 v1·完）
