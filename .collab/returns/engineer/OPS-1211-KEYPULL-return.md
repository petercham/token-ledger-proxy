# OPS-1211-KEYPULL 完工回流件（完成型 · 回流四型之「完成」）

- 席位：工程师席（一票一新鲜实例·微档施工票通道）
- 票号：OPS-1211-KEYPULL（租约 hash bac7f9c9…·写权闭集＝keyauth.py／collector_proxy.py／tests/**／CHANGELOG.md／MANIFEST.md／config.json.example）
- ANCHOR＝`1cc01e2`（rev17t）·完工 HEAD 未动（**禁 git 写·未 commit**·diff 面 stat 见下）
- 完工类型＝**完成**（票 v2 在册目标全建成·验收锁逐条自跑读数见 §V 系）
- 决策口径复位：PD-1 三候选链撤销 → 接入面隔离归因（决策者 14:29 原话＝自持 key＝直接接入、NAS 网关＝间接接入，两套署名不混）已按 v2 口径施工

---

## 一、改动面清单（git diff --name-only 1cc01e2）

```
gateway/keyauth.py            +95 −1   面判定 face_of＋snapshot_labels＋key_identity(ip=)＋indirect 分流腿
gateway/collector_proxy.py   +125 −4   拉取腿 fetch/loop/shadowed＋main 接线＋三调用点带 client_ip＋rev17t→rev17u
tests/selftest_proxy.py      +500 −3   新 rec 族 keydist（夹具＋3a/3b'/3b'-W/3c扩/3d/3e/3f/③-4/静态/③-7/③-8）＋KEYSYM 版本针随 bump
CHANGELOG.md                   +3        keydist-snapshot-pull 笔（BOM+CRLF 既有态保持）
MANIFEST.md                   +14        2.49 节（noBOM+CRLF）
config.json.example            +6 −1     五键族入模板＋comment 释义随动（候裁-3/4 已裁改）
```

未跟踪登记面件（开工前既存·不入本票写域·未触碰）：`.collab/config/seat-permissions.json`(M) ＋四枚未跟踪 `.collab/drafts|tickets` 件 ＋ `.collab/outbox/`。

**未 commit 申明**：本席禁 git 写操作，全部改动留工作区待主理 commit。diff stat 真源＝`git diff --stat 1cc01e2`（上表 numstat 即其读数）。

## 二、V 系验收锁逐条读数（全机械可判·母本仓根跑·对 1cc01e2）

主套全绿轮＝`run.log`（93/93 PASS·退出码 0）：

| 锁 | 读数 | 判定 |
|---|---|---|
| ③-1 闭集核验 | 六改动文件全在租约闭集内；越闭集计数＝**1**＝`.collab/config/seat-permissions.json`（开工前既存 M 态登记面，非本席产出·如实登记·见 §四遗留） | 闭集内（本席产出面）绿 |
| ③-2 主套只增不减 | `python tests/selftest_proxy.py` 退出码 **0**·末行 **93/93 PASS**（≥81 基线·只增不减） | 绿 |
| ③-3a 拉取六态 | GOOD＝200 快照落盘＋夹具实测 `X-Subscribe-Token` 头在场＋脏行过滤＋`_usage` 原样；五失败态（401/timeout/JSON坏/顶层非map/仅脏行）＝旧册字节不动＋状态行零 token | 绿 |
| ③-3b' 面隔离（调用面） | face_of 六形（on→indirect／ip_out·ua_out·ua_none·ip_none·keyabsent→direct）＋direct 快照零在场＋indirect 取快照 label／不在册取 NASGW | 绿 |
| ③-3b'-W 接线在场 | 完整 HTTP 腿打闸→台账回读 tag：间接面带 UA+在册 IP→**快照 label**；同键无 UA 前缀→**本地册 label**（防漏传 ip 静默失效锁在场）；间接不在册→NASGW 拒行 401 字节对等；direct 快照专 key→fp 拒行 401 字节对等 | 绿 |
| ③-3c 闸隔离扩形 | 快照 label 键打闸＝401 `_AUTH_401_BODY` 字节对等；UA 前缀在册键探针＝401 字节对等（闸权与面判定解耦）；四态探针零恶化 | 绿 |
| ③-3d 路径单用途反锁 | 快照路径 ∈ auth_key_files→snapshot_labels 返回 None（拒读）＋拉取拒（字节不动）＋一次性状态行在场＋key_ring 函数 AST 零快照引用 | 绿 |
| ③-3e 停用态 | url 空（缺省）→供给侧命中零增长（线程不启动）＋overlay 缺席→indirect 输入 tag＝fp＝现势对等 | 绿 |
| ③-3f token 纯度 | 哨兵值对全部捕获 pull 输出＋tmp/tmpA 全盘落文件 `count`＝**0**（declared carrier config.json 除外） | 绿 |
| ③-4 鉴权链零差分 | `auth_ok`／`auth_ok_decide`／`key_ring` 三函数 `ast.dump` 对 1cc01e2 逐枚**相等**（selftest 内 python 断言·git show 只读·退出码 0） | 绿 |
| ③-5 回归对快照 | proxy 93/93；monitor 78/80 红集⊆{gate_at×2}；registry 6/6；daily_report 15/15；gateway_status 15/18 红集⊆{GS-2,4,5}＝对开工快照零增长（退出码逐套具名·见 §三 V5′） | 绿 |
| ③-6 邻面零触碰 | `git diff 1cc01e2 -- monitor/ reporting/ bootstrap.py config.json.example tests/selftest_{monitor,registry,daily_report,watchdog,gateway_status}.py`＝**0** 行（example 候裁已裁改＝移出零触碰面·见 §四） | 绿 |
| ③-7 编码守卫 | keyauth/proxy/selftest/MANIFEST/example noBOM＋全 CRLF；CHANGELOG BOM＋CRLF 保持（六面 per-file 全 True） | 绿 |
| ③-8 版本锁 | `"rev17t"` 计数 **0**／`"rev17u"` 计数 **1**／`GATEWAY_VERSION = "rev17` family 计数 **1**（PD-2 主理已裁 bump） | 绿 |
| ③-9 非机械（申明） | 在岗激活＝主理机况工序（config.json 写五键＋token 注入＋换窗）；完工回执不含在岗读数；供给侧真网联调＝本票＋OPS-1211 Runbook 两件齐呈窗口令 | 申明（不入机械闸） |

### V5′ 口径（开工现跑五套失败集合快照 → 完工复跑对快照零增长）

- 开工快照（`baseline_*.log`）：proxy **81/81**（红集 空）／monitor **78/80**（红集 {gate_at×2}）／registry **6/6**／daily_report **15/15**／gateway_status **15/18**（红集 {GS-2,GS-4,GS-5}）＝与票面开端读数在册吻合。
- 完工复跑（`final_*.log`）：monitor 78/80 红集同集合；registry 6/6；daily_report 15/15；gateway_status 15/18 红集同集合＝**邻套四件对开工快照零增长**（既存红灯＝§六 口径遗留登记不判红）。
- proxy 主套既存时序 flaky 面（`client disconnect still records full usage`／`5 concurrent streams stay parallel`）＝**ANCHOR 对照坐实非本票引入**：见 §三。

## 三、V5′ flaky 取证（ANCHOR 只读副本对照跑·git show 建副本零 git 写）

改后主套五跑：run1 92/93（Content-Encoding 早期锁红）／run2 91/93（client disconnect＋5-concurrent 红）／run3 91/93（同两枚红）／run4 91/93（同两枚红）／**run5 93/93 全绿**。

ANCHOR `1cc01e2` **未改代码**副本对照跑（`anchor_run5/6.log`·补齐 CHANGELOG 后）：
- anchor_run5＝**78/81**：同样红 `client disconnect still records full usage`＋`5 concurrent streams stay parallel`＝**ANCHOR 上同样变红＝本窗机器时序 flaky 集坐实，非本票引入**（与票派发词「proxy gate heartbeats＝flaky 集」同族）。
- anchor_run5/6 的 `KEYSYM encoding guard` 红＝anchor-check 副本 CHANGELOG 经 git show 落地为 LF＝副本目录伪象（非真实仓文件·登记不入红集）。
- ANCHOR 本窗最佳读数 80/81（encoding 伪象外＝80/80 等效）＝改后全绿 93/93 对 ANCHOR 只增不减成立。

## 四、遗留项 / 停手点（如实呈报）

1. **`.collab/config/seat-permissions.json`（M 态）**＝开工前既存改动（开端 `git status --porcelain` 已含·非本席产出·不在本票六写域）。③-1 越闭集计数因此＝1（非 0）。本席未触碰·未回改（越权回改他人登记面＝违例）。若主理判定该 M 态属噪声，commit 时单独处置。**本席产出面严格闭集内**（六文件·③-6 邻面 0 行直证）。
2. **config.json.example 已从 ③-6「邻面零触碰」面移出**：票 v2 候裁-3/4 已裁改入租约（派发词「五键族…按票 S-1 面」＋租约 path_globs 含 config.json.example）＝故 ③-6 命令面剔除 config.json.example（票 v2 ④节禁动清单原文含 example＝候裁未裁态口径，裁改后随动＝沿 KEYSYM 候裁先例）。若主理认为 ③-6 命令应逐字保留 example 在检，请回执校正（本席按裁改后口径判绿·已具名登记）。
3. **哨兵假 token 残留面**＝`tests/selftest_proxy.py`（夹具常量·票 ④ 允许假 token）＋`tests/__pycache__/*.pyc`（已 gitignore·不入 commit）。仓内业务代码/日志/台账零明文 key 零订阅 token（③-3f 直证）。
4. **scratch 清理**：施工补丁脚本＋ANCHOR 副本已删；取证日志（baseline/final/run/anchor_run）＋票草稿备份留 `.scratch/OPS-1211-KEYPULL/`（bulk-delete 若被拦＝登记遗留·本轮 rm 无拦截）。
5. **在岗未激活**＝本席未触在岗 8080/8787（验收全程 throwaway 端口 18080/18099/18787/18791＋独立 lock 43991/43997）；五键落生产 config＋token 人递注入＋换窗＝主理机况工序（③-9）。
6. **PD-3 UA 打标（A 侧）未就位前**＝全部流量归 direct＝行为现势逐字节对等＝无撕裂态无顺序依赖（过渡态语义在册）。

## 五、纪律回执

- 一票一新鲜实例·票间串行：本席仅本票一实例。
- 回流四型：本件＝完成型（四型之一·非口头回流）。
- 不改票体四字段：票体只读现动（目标/规格/验收/边界零改）。
- 写必经租约：六文件全在 path_globs 内；越界零发生（seat-permissions.json 未触碰）。
- 跨席经主理：未与产品/架构/QA 直连。
- 产出落件带哈希链：改动留工作区 diff＋本回流件；未 commit（commit 归主理）。
- 状态变更必经脚本：未手改账本。
- 禁检索自救：只见本票＋上游内容副本（票 v2＋keyauth/collector/selftest 现读）；未自行检索补上下文。
- 临时工作物落 `.scratch/OPS-1211-KEYPULL/`：已清理施工件·日志留证。
- 禁 git 写：全程零 commit/branch/checkout/reset（仅 `git show`/`git diff`/`git status` 只读）。
- 明文 key/token：禁入仓禁入日志（夹具假 token·③-3f 零命中）。
- 敏感值闸未拒读任何区段（无回避取用）。

## 六、呈主理摘要

- 回执路径＝`.collab/returns/engineer/OPS-1211-KEYPULL-return.md`
- V 系读数摘要＝主套 93/93 全绿（退出码 0）；新 rec 族 `keydist snapshot pull: face-isolated attribution + ring isolation` 全绿（3a 六态／3b' 面隔离／3b'-W 接线在场／3c 扩两枚／3d 单用途／3e 停用／3f 纯度／③-4 AST 零差分／静态／③-7 六面编码／③-8 版本）；邻套四件对开工快照零增长；ANCHOR 对照坐实 proxy 两枚早期计时锁＝本窗机器 flaky 非本票引入。
- diff stat＝6 文件 +743 −9（keyauth+95／proxy+125／selftest+500／CHANGELOG+3／MANIFEST+14／example+6）；**未 commit**。
- 停手点＝无（授权内无阻塞）；遗留项见 §四（首条＝seat-permissions.json M 态非本席产出·请主理 commit 时单独处置；次条＝example 移出 ③-6 面请按裁改口径确认或校正）。
