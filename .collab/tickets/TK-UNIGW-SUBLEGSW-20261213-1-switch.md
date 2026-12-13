# TK-UNIGW-SUBLEGSW-20261213-1 开发票（薄票·刀二续笔）：订阅腿换轨＝在岗线程腿停挂＋keys_pull 独立进程腿接启动链（二择一启动制落地）

- Status: **正式**（主理转正 2026-12-14·搬桶 tickets/ 随转正笔·候裁两枚已直裁见文末终裁笔·**候口令**硬门不变＝**租约前不得施工**＝口令窗未开＝真闸点名见票头硬门行）。
- 票型＝**开发（薄票·施工票通道）**·换轨＝DEC-HOST-20261213-KERNEL4-ADJ SUBLEG② **终裁甲**的执行票（「换轨另立薄票＋用户口令窗不入本票」＝本票即该「另立」件）。
- 起草席位＝architect（修票权＝架构）
- **施工放行硬门前置＝用户口令窗（真闸点名·清单内闸非自设）**＝换窗权属用户口令沿册（架构书 §六 投产硬门行＋keys-pull-note §三换窗纪律）；口令未落＝本票零租约零排刀。
- 开端读数（起笔当轮现读）：ANCHOR＝`07b2d5f`（HEAD）；在岗线程腿＝`gateway/collector_proxy.py`（blob `817bbc6e…`／**2613 行**）＝节注释带 :2413-2421＋`KEYDIST_STATE` :2421＋`_keydist_dest_shadowed` :2423-2434＋`_keydist_snapshot_fetch` :2436-2494＋`_keydist_snapshot_loop` :2497-2517＋**main 挂载段 :2543-2552**（`key_snapshot_file` 展开 :2543-2544＋`key_snapshot_url` 非空启 daemon 线程 :2547-2552＝行号系 SEQLEG/HOOK 后现读＝SUBLEG 票面旧锚 :2065-2171/:2200-2201 已移位＝本票覆写）；独立腿＝`gateway/keys_pull.py`（blob `daa6c772…`／**275 行**·未接任何启动链＝SUBLEG 收口登记在册）；启动载体＝`start.bat`（`ecc85527…`／18 行·只起看门狗）＋`start-proxy.bat`（`4c4814f7…`／16 行·看门狗亦经此脚本重拉反代＝「一脚本一定义一服务」注释现读）；五键载体＝`config.json.example`（`3cf927f2…`／86 行）:18-22；`config.json`（git 外·运行树）＝`key_snapshot_url` 键**零在场**（grep 现读＝整腿停用现网态沿册）＋`guard_services` 数组 :48 在场；守卫册＝`tests/selftest_proxy.py`（`9fcca964…`／3261 行）keydist ③族（现读起锚 :2859 注释带＝「OPS-1211-KEYPULL ③」标题段起）＋静态锁族（起锚 :3177＝`_wsrc = open(...)` 现读）（thread 针 :3191＝`name="keydist-snapshot-pull"` 计数==1 现读）。
- 编号自查＝tickets＋drafts＋ledger＋全 `.collab/` grep＋`git log --all --grep`＝"TK-UNIGW-SUBLEGSW" 当轮现读**零命中**＝票号可用。
- countersign 呈报值＝族体 `sha256("TK-UNIGW-SUBLEGSW-20261213")[:16]`＝**`0887d99c4e26dbe8`**；含顺位后缀现算 `sha256("TK-UNIGW-SUBLEGSW-20261213-1")[:16]`＝`f33cb7cf146f5df7`
- 候裁点＝两枚（换轨深度＝S-1 形制／启动载体＝S-2 形制）＝见 §六 呈裁枝目·本席不自拍
- 候处置完成条件＝无此类登记
- 止痛归因声明＝不适用（非缺陷票）
- 三问可答字段＝豁免申报一行＝机制本体真源＝SUBLEG 票 §②S-1 第5项（无单实例锁＝双跑最坏 mtime 抖动）＋keys-pull-note §三换窗纪律（二择一启动制白纸）＋终裁②甲在册；本票＝换轨实装笔
- 三域归属＝仓机制层（启动链＋主链挂载段）
- 威胁实例背书＝推演标＋禁入排程重档＝①双跑窗＝换轨窗内线程腿未停＋独立腿已启＝同落点双写＝mtime 抖动＋观察行混（幂等原子写无数据危害＝SUBLEG S-2 白纸在册）＝本票 S-1 换序纪律封堵；②换轨断供＝config 置空成功但独立腿启动失败＝落点停更＝标签归因面取旧快照＝消费侧天然容旧（旧值保持制＝③族失败闭集 tests 实发在册 :2937）＝如实标注推演级
- 产品闸状态＝判定件指向＝`docs/unigw-architecture.md` §六 挂账现势行（OPS-1213-ARCHREFRESH 刷新后现势·blob 入刷新记账笔 subject）＋DECISIONS `DEC-HOST-20261213-KERNEL4-ADJ` SUBLEG② 终裁甲＋`收口登记-TK-UNIGW-SUBLEG-20261213-1.md`（「换轨灰度另窗」行）
- 产品符合性确认＝换轨后用户可见变化＝快照拉取进程形态变（线程→独立进程）＝落点文件契约不变＝标签归因读面零触碰（设计 §六 刀二前置闸点名）；口令窗前零变化
- 前端三闸输入声明＝不适用（非前端类·申报一行）

## ① 目标

一句话终态＝订阅腿**二择一启动制**在岗化＝在岗线程腿停挂（不再随 main 启线程）＋`gateway/keys_pull.py` 独立进程腿接入启动链（bat/看护申报面形制＝候裁②）；落点文件契约不变＝keyauth 标签归因读面与 A 契约面零触碰；换窗动作（config.json `key_snapshot_url` 置空/独立腿启用）权属用户口令窗。

## ② 规格

**写集闭集（exact 枚举·禁通配扩面·形制随 §六 候裁落定微调）：**

```
gateway/collector_proxy.py            ← S-1 换轨腿（深度＝候裁①：甲＝只停 main 挂载段 / 乙＝整族退役）
start-keys-pull.bat                   ← S-2 启动载体（形制＝候裁②：三枝取一，本枚为枝①预占）
tests/selftest_proxy.py               ← S-3 守卫随动（③族＋静态锁族随 S-1 深度演化）
CHANGELOG.md                          ← S-4 登记笔（行为变＝换轨＝rev bump 义务评估随候裁①落定）
```

**S-1 换轨腿**（main 挂载段现锚 :2543-2552）：
- 候裁①甲＝**运维换轨·码面最小触**：main 挂载段摘线程启腿（:2547-2552 三行语义退役）＝`_keydist_*` 三函数＋节注释带保留＝线程腿降「可回退备用载体」（回退窗＝改挂 main＝另笔另口令）；expand 腿 :2543-2544 去留随裁（线程腿停用后该展开无消费方＝倾向摘，随裁登记级）。
- 候裁①乙＝**码面退役**：`_keydist_*` 整族＋注释带＋挂载段＋`KEYDIST_STATE` 全摘＝grep `keydist` 主链零命中＝独立腿成唯一订阅面（SUBLEG 形制并轨的完全体）；回退＝git revert。
- 两枝共同硬钉＝落点文件契约不变（`key_snapshot_file` 路径语义＋tmp+os.replace 原子写＋行制过滤＝S-1 消费面零触碰直证）；`config.json.example` 五键零改（键名终裁①甲沿册）；A 契约面零触碰。

**S-2 启动载体**（候裁②三枝·本席列形制不自拍）：
- 枝①＝新建 `start-keys-pull.bat`（独立窗口/可被看护拉）＋可选 `guard_services` 注册一条目（受守可选形制已白纸＝keys-pull-note §四·watch-guard/v0 §2 引用制·无监听端口进程形态条目语义照契约对读）＝服务面最对称（一脚本一定义一服务沿 start-proxy.bat 注释先例）；副作用＝仓根受版本文件 10→**11**（G 系钉值随裁改钉登记）。
- 枝②＝挂 `start-proxy.bat` 尾部并行起进程＝零新仓根文件，但反代窗关闭即订阅腿陪死＝看护重拉语义混窗＝形制弱；
- 枝③＝看护 `launch-cmd`/watchlist 申报面接入（ledger_watchdog 现有腿形制）＝无新文件，但订阅腿入看护＝其重启策略归看护契约面＝扩 watch-guard 契约射程风险＝形制重。
- 三枝共同点＝`config.json` 侧 `key_snapshot_url` 置空（线程腿停用开关＝git 外运维笔）＋独立腿读同 config 五键（载体律 Q5 甲已裁零新键）；受守条目启用（enabled）＝用户口令沿 Q7 甲。

**S-3 守卫随动**（selftest_proxy keydist ③族）：
- 候裁①甲＝③-3a 六态格（真调 `_keydist_snapshot_fetch` 子进程 :2880-2996）随函数保留**零改**；静态锁 thread 针 :3191 反转为 `==0`＋「leg on」stdout 行零在场锁；
- 候裁①乙＝③族六态格迁 `tests/selftest_keys_pull.py` 口径核可（SUBLEG T1-T6 已在册＝零迁＝③族摘）＋静态锁族 :3177-3206 中 keydist 面针全摘（callsites/ip_delta 等非 keydist 面针保留）；
- 两枝共同＝`selftest_keys_pull.py` 11/11 不回退＝独立腿守卫真源已就位。

**S-4 登记**＝CHANGELOG 一笔（换轨＝用户可观测行为变＝进程形态）；GATEWAY_VERSION 是否 bump 随候裁①（甲＝main 挂载摘＝功能变＝bump 预期；乙＝整族摘＝必 bump；缺省律沿册＝随裁落字）。

**禁动面（零触碰清单）**：`gateway/keys_pull.py`（独立腿码面零改＝接链归载体面）／`gateway/keyauth.py`·`paths.py`（读面/载体面）／`config.json.example`·`config.json`（五键载体＋运行树运维笔权属用户）／`start.bat`／`monitor/**`·`reporting/**`／`docs/**`／`.collab/designs/**`·`DECISIONS.md`／A 契约面零触碰＝回归硬钉（G4）；MANIFEST.md 随 S-4 评估（新 bat 在册与否＝MANIFEST 第一节登记义务沿 INSTALL 改名先例＝随候裁②枝①联动）。

## ③ 验收标准（全机械可判·形制分支钉随候裁落定）

- G1 `python gateway/keys_pull.py --config config.json --once` 退出码语义格（0/1＝--once 腿已在册＝换轨后可运维验证面）；
- G2 `git diff --name-only <ANCHOR>..HEAD` ⊆ S-1..S-4（exact 随候裁落定）；
- G3 五键载体零改＝`git diff <ANCHOR>..HEAD -- config.json.example config.json` 输出**空**；
- G4 回归沿册：`tests/selftest_keys_pull.py` 11/11＋`tests/selftest_proxy.py` 全绿（随 S-3 演化后计数）＋`selftest_gateway_status.py` 18/18＋`selftest_meter_exit.py` 全绿 各 exit 0；
- G5 仓根受版本文件数＝**10**（候裁②枝②/③）或 **11**（枝①＝`start-keys-pull.bat` 入册＝钉值变更随裁白纸）；
- G6 落点契约钉＝`key_snapshot_file`/`tmp+os.replace`/`X-Subscribe-Token` 三面在独立腿码面 grep 在场＋（候裁①甲）main 挂载段线程启腿零在场／（乙）`keydist` 主链 grep 零命中；
- G7 零明文扫描＝diff 零 token 值命中（夹具占位制沿 SUBLEG G6 先例）。

**灰度判据（票内声明字段）**＝口令窗内执行＝换窗序列白纸：①独立腿 `--once` 单拍成功（落点在场＋mtime 新）→②config 置空 `key_snapshot_url`＋换窗重启反代→③观察一个节拍窗（独立腿循环腿落一行归因或静默在岗＋标签归因面现跑格不变）＝三格齐绿收口；任格红＝回退原窗（config 恢复＋重启）＋缺陷票回流。

**证伪条件（票级）**＝G3 非空＝键名载体被触＝终裁①甲违例即停；G4 keys_pull 红＝独立腿回归＝收口门回退；落点契约钉 G6 缺＝消费面回归风险＝即停上报。

## ④ 边界约束

- 票间关系＝本票＝SUBLEG 收口「换轨灰度另窗」＋终裁②甲的接续执行票；与 OPS-1213-WLRETIRE（同触 collector_proxy 策略/鉴权邻区）＝**必串行**（串行闸精神白纸·先后归排刀闸）；
- 投产硬门沿册＝消费腿持 key 前置闸＋A 契约零触碰＋append-only＋**换窗权属用户口令**；
- 回执与 commit 纪律＝subject 带 `[TK-UNIGW-SUBLEGSW-20261213-1]`＋禁 @＋Refs 三钉（SUBLEG 票号 · KERNEL4-ADJ 节名 · countersign 对钉行）。

## 五、租约＋countersign（呈报字段）

- seat=engineer；path_globs（随候裁落定）＝`gateway/collector_proxy.py`·`start-keys-pull.bat`·`tests/selftest_proxy.py`·`CHANGELOG.md`；
- deny_globs＝`gateway/keys_pull.py`·`gateway/keyauth.py`·`config.json*`·`data/**`·`logs/**`·`start.bat`·`start-proxy.bat`·`service-examples/**`·`docs/**`·`MANIFEST.md`·`.collab/designs/**`·`.collab/decisions/**`；
- countersign 呈报＝`0887d99c4e26dbe8`（族体）／`f33cb7cf146f5df7`（含后缀照登）；租约候**口令窗开**后由架构签注实例化；
- 架构席本票笔写域＝`.collab/tickets/drafts/` 票面一枚＝零越界。
- claim 登记表零引用＝投递前对账槽行不适用＝如实申报。

## 六、候裁面（呈裁·本席不自拍）

1. **换轨深度 S-1**＝甲「运维换轨·码面最小触」＝只摘 main 挂载段线程启腿、`_keydist_*` 族保留作回退备用载体（改动薄·回退面＝改挂 main 另笔）；乙「码面退役」＝整族全摘＝订阅面单一化（干净·回退＝revert·③族守卫摘重）＝**呈裁**（各枝不越 A 契约/落点契约＝手段级＝候主理直裁或呈拍）。
2. **启动载体 S-2**＝枝① 独立 `start-keys-pull.bat`＋受守条目可选（仓根 10→11·服务面最对称）／枝② 挂 start-proxy.bat（零新档·陪死弱）／枝③ 看护申报面（扩 watch-guard 射程风险）＝**呈裁**；连带 MANIFEST 登记义务随枝①。
3. **不挂候裁面（点名勿呈）**＝换轨权属用户口令窗（终裁②甲已裁＝硬门非呈裁项）；二择一启动制禁同窗双跑（keys-pull-note §三在册律）；五键载体与载体律 Q5 甲（终裁在册）；落点文件契约不变（设计 §六 刀二前置闸）。

（票体完）

## 主理终裁（append·2026-12-14·DEC-HOST-20261214-SUBLEGSW-ADJ 誊录指针）

- S-1 换轨深度＝**甲**（只摘 main 挂载段·`_keydist_*` 族保留＝回退载体在场）＝呈拍自检＝两枝均不越硬约束（A 契约零触碰/append-only/写域闭集）＝手段级直裁；乙整族退役＝不可逆枝在无口令验证前驳回（换轨未过一节拍窗观察＝零回退载体不可接受）。
- S-2 启动载体＝**枝①**（新建 start-keys-pull.bat＋受守条目可选不随本票落＝受守启用另归 C2 受守口令运维笔）＝呈拍自检三枝比安全：枝② 陪死＝独立进程腿挂 proxy 生命周期＝与换轨终态（二择一独立腿）自相矛盾驳回；枝③ 扩 watch-guard 射程＝触看护契约面扩面风险驳回；枝① 连带义务随票在册＝仓根 G5/G6 钉 10→11 演化（守卫随动沿族针先例白纸）＋MANIFEST/STRUCTURE 仓根白名单登记义务。
- 排刀登记＝口令未落＝零租约零排刀（真闸在册）；转正后架构书挂账行已随转正笔改指正式票号。
