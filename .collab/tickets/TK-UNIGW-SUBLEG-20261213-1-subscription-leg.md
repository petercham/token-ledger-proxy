# TK-UNIGW-SUBLEG-20261213-1 开发票（开发·刀二）：订阅腿形制并轨＝A6 线程腿→独立进程腿（照 keys_pull 形制）＋字段名五键基准白纸段

- Status: **正式**（QA 票前复核黄0放行→四候裁主理直裁 DEC-HOST-20261213-KERNEL4-ADJ→黄四枚随修注落票→主理转正 2026-12-13·沿先例）；不落代码＝票面先行。
- 票型＝开发（九类取一·施工票通道·刀二＝设计 §六 刀二）
- 起草席位＝architect（修票权＝架构）
- 开端读数：ANCHOR＝`480a131`（起笔当轮现读；施工笔起笔另现读覆写）
- 前置票＝无硬前置（新腿零接主链＝与 REG/OBS/ENVFACT 写集零交集）；开工候排刀闸点名
- 编号自查＝tickets 桶＋tickets/drafts＋ledger＋全 `.collab/` grep "TK-UNIGW-SUBLEG" 当轮现读零命中＝票号可用
- countersign 呈报值＝族体 `sha256("TK-UNIGW-SUBLEG-20261213")[:16]`＝**`ad18dff97edef665`**；含顺位后缀现算 `sha256("TK-UNIGW-SUBLEG-20261213-1")[:16]`＝`881e936c3ac29eb6`
- 候裁点＝两枚＝**终裁在册**见 §六（①裁甲＝五键按照登基准·②裁甲＝换轨另立薄票不入本票·主理裁定随黄线放行落笔）
- 候处置完成条件＝无此类登记
- 止痛归因声明＝不适用
- 回执收口并笔＝候裁落定后随回执尾段
- 放行登记落位＝票面尾段 append
- 三问可答字段＝豁免申报一行＝机制本体真源＝设计 §六 刀二＋MATRIX-C2-ACK R-3 复用序基线（已裁面），本票＝实装笔
- 三域归属＝仓机制层
- 威胁实例背书＝实发同构案例钉值成对不适用；推演标＋禁入排程重档＝订阅腿拉回坏 payload 喂标签归因面（真源先例＝现腿失败闭集保旧制 :2088-2147 在册＋C2 侧接收预检自有闭集 :24-30 docstring 在册）；本票新腿照双先例同制封堵＝如实标注推演级
- 产品闸状态＝判定件指向＝`docs/unigw-architecture.md`（blob `185b1fc3…`／48 行）§六 刀二＋DECISIONS `DEC-HOST-20261213-AUTHALIGN-INBOX`（blob `b30284a5…` :213-222）／`-MATRIX-C2-ACK`（:224-233 R-3 复用序采纳）
- 产品符合性确认＝零用户可见行为变化（在岗线程腿零触碰＝新腿缺位不启动＝申报一行）
- 前端三闸输入声明＝不适用（非前端类·申报一行）

## 引用真源（现读坐实·引用不回放）

- 设计先行件 §六 刀二（blob `64e2068d…`／292 行 :205＋:210-212）＝「C1 订阅线程腿→独立进程腿（照 keys_pull.py 形制）或反向并轨，五键字段名基准随刀落定」＋前置闸＝「订阅消费侧（标签归因读面）零改＝落点文件契约不变即零触碰」。
- 裁决链＝DECISIONS（blob `b30284a5…`）AUTHALIGN-INBOX :219「整合期字段名基准登记入阶段二设计先行件：统一网关面凭据配置键族以 **C1 五键现名为基准候选**，届时随先行件呈裁」＝本票 §〇之一 落责呈裁；MATRIX-C2-ACK R-3 :232＝「F-2 先行＝C1 内嵌段搬家采 keys_pull 形制＝C2 零改动」采纳为排刀讨论基线＝**形制方向已在册（甲枝基线）**。
- C1 现腿＝`gateway/collector_proxy.py`（blob `b107a2f4…`／2265 行）订阅节 :2065-2171——`_keydist_dest_shadowed` :2073／`_keydist_snapshot_fetch` :2088（GET＋X-Subscribe-Token 头＋超时 10s＋load_keybook 行制过滤＋原子写 tmp+os.replace＋失败闭集保旧一行归因零明文）／`_keydist_snapshot_loop` :2149（daemon 线程·节拍缺省 3600·total-catch）；main 挂载 :2200-2201（`key_snapshot_url` 空＝整腿停用＝现读本机态＝DECISIONS UNI-GATEWAY :203 在册）。
- C2 形制参照（只读）＝`comfy-split-gateway/gateway/keys_pull.py`（252 行·blob `5e15e3782ceda27f611854d5e54da0de94913d26`·其仓 HEAD `d97829d` 当轮现读）＝独立进程小件：节拍 GET＋订阅头同名 `X-Subscribe-Token`＋自有闭集预检＋原子写＋env 族节拍（60/10/600）＋`--once` 单拍夹具腿。
  - C2 只读钉覆写口径（沿 FEEDBACK-C2-ACK 先例）＝C2 HEAD 现进位 `0f0e704`（`d97829d` 为其祖先）＝keys_pull blob `5e15e378` 未漂＝票面引用该行号仍有效。
- 五键现名载体＝`config.json.example`（blob `db4359f4…`／85 行）:18-22（键名在册零值明文）。
- 行制过滤真源＝`gateway/keyauth.py`（blob `148bc0d3…`）`load_keybook` :186-218（fp 册脏行跳过·只引用不搬）。

## 〇之一、字段名五键基准白纸段（AUTHALIGN-INBOX 挂账落责·呈裁本体）

现读真源＝`config.json.example` :18-22＋订阅腿码面 :2088-2171（blob 上钉）＝基准候选五键**照登**（键名登记非值）：

| # | 键名 | 语义与缺省（沿 example/码面在册） |
|---|---|---|
| 1 | `key_snapshot_url` | 供给侧快照端点 URL·缺省空＝整腿停用 |
| 2 | `key_snapshot_file` | 落点文件·缺省 `data/key-snapshot.json`＝运行树不入 git·随 config 目录解析 |
| 3 | `key_snapshot_token` | 订阅 token 直存值·零入 git/日志/报错回显（md5 锚人递纪律沿册） |
| 4 | `key_snapshot_pull_interval_s` | 节拍秒·缺省 3600·≤0/非数值按 3600 |
| 5 | `key_snapshot_source_ips` | 间接面判定合取 IP 表·缺省空（订阅面非免 key 面＝IPWL-RETIRE 射程外注记沿册） |

＋订阅校验头名 `X-Subscribe-Token`（订阅面与 bearer key 闸两制分立禁混用＝在册律）。
对位注记＝C2 侧 env 族六枚（KEYS_PULL_TOKEN／_TOKEN_FILE／_INTERVAL_S 60／_TIMEOUT_S 10／_BACKOFF_MAX_S 600／_DEST＝keys_pull docstring 现读）＝按 Q5 甲降为**兼容回落层**（已裁沿册）。

## 〇、四字段自包含

### ① 目标

一句话终态＝C1 侧订阅腿独立进程小件 `gateway/keys_pull.py`（与 C2 同名模块对称形制沿 S1 keyauth 先例）落位＋`data-defs/keys-pull-note.md` 注记一枚＋`tests/` 守卫一枚——**在岗线程腿 `collector_proxy.py` :2065-2171 与 main 挂载零触碰＝现网零扰**；新腿独立运行才生效（启动载体归运维窗笔沿册）；落点文件契约不变＝消费侧（标签归因读面）零触碰。

### ② 规格

**写集闭集（exact 枚举·禁通配扩面）：**

```
gateway/keys_pull.py                  ← S-1 新建：独立进程订阅腿（照 C2 形制·C1 载体律）
data-defs/keys-pull-note.md           ← S-2 新建：形制与五键基准注记（只指不搬）
tests/selftest_keys_pull.py           ← S-3 新建：机检守卫册
```

**S-1 独立进程订阅腿**（纯 stdlib；禁 import `collector_proxy`——行制过滤经 `keyauth.load_keybook` 引用允许〔同内核小件沿 vendor 单源制〕或按 C2 先例**自有闭集预检函数**＝采 C2 同制＝防两进程隐式耦合沿其 docstring :14 律；禁读环境变量外任何凭据面）：

1. 配置载体＝Q5 甲：`--config <path>` 读 config.json（`paths.load_config` 复用允许）五键基准（§〇之一）为主；env 族 `KEYS_PULL_*`＝兼容回落层（config 键缺位时回落 env，形制对位 C2）——**缺省律＝config 键优先**（两仓方向相反＝白纸注记防混）。
2. 机理照 C1 现腿语义对等（引用不回放＝只指不搬 :2088-2147）：GET＋`X-Subscribe-Token` 头＋超时 10s＋成功＝顶层映射过滤 fp 册行制＋原子写（同目录 tmp＋os.replace）；失败闭集（非 200/HTTPError/OSError·超时/JSON 坏/顶层非映射）＝旧落点字节不动＋stdout 一行归因（零 token 零 payload 明文）；落点遮蔽负锁（落点∈`auth_key_files`＝拒读拒拉沿 :2073 制）。
3. 节拍＝`key_snapshot_pull_interval_s`（缺省 3600）＋连续失败退避枝（对位 C2 interval×2^n 封顶 600＝实现自由度面不作判据）。
4. `--once` 单拍夹具腿（成功 exit 0／失败 exit 1＝C2 先例 :41-42）＝守卫与运维手动补拉共用面。
5. 无单实例锁（订阅腿幂等原子写＝双跑最坏＝同内容重写 mtime 抖动；注记 S-2 白纸「禁与在岗线程腿同窗双跑」＝换窗纪律非码闸）。

**S-2 注记**＝五键基准表（§〇之一 只指不搬＝指 example :18-22＋设计 §六 框）；C2 env 族对位表；换窗纪律（在岗线程腿与本腿二择一启动＝用户口令窗）；受守可选形制（guard_services 注册一条目即得 TCP 免守/进程在场判定待遇＝沿 watch-guard/v0 §2 引用制，样例不落 example 防扩面）。

**S-3 守卫**（免联网·临时 http.server 夹具·临时端口禁触 8080/43176/43177）：
- T1 成功格＝夹具 200 合法 fp 册 → 落点生成＋行制过滤对等（脏行跳过＝与 `load_keybook` 同判词）；
- T2 失败闭集四格＝404／超时／坏 JSON／顶层非映射 → 旧落点字节不变＋一行归因＋进程不崩；
- T3 头名钉＝夹具侧断言收到 `X-Subscribe-Token` 头值＝config token 值；
- T4 遮蔽负锁＝落点∈auth_key_files → 拒拉一行归因；
- T5 载体律＝config 键在场吃 config；config 缺位 env 回落生效（两格）；
- T6 `--once` 退出码格＝成功 0／失败 1。
- 运行读数＝`python tests/selftest_keys_pull.py` 退出 0。

**禁动面（零触碰清单）**：`gateway/collector_proxy.py`（在岗线程腿 :2065-2171＋main :2200 零触碰＝换律另票见候裁②）／`gateway/keyauth.py`·`paths.py`·`ledger_watchdog.py`·`switch_proxy.py`·`plugin_registry.py`·`observability_container.py`·`env_*.py`／`config.json`·`data/**`·`logs/**`（订阅 token 值面禁入任何 git 件＝md5 锚人递纪律）／`start*.bat`·`service-examples/**`（启动载体＝运维窗笔权属沿册）／`monitor/**`·`reporting/**`／`.collab/designs/**`·`DECISIONS.md`／`docs/**`／A 契约面零触碰＝回归硬钉（G4）；CHANGELOG/MANIFEST 零触（新件未接任何启动链＝无行为变＝无 bump 义务）。

### ③ 验收标准（全机械可判）

- G1 `python tests/selftest_keys_pull.py` 退出 0（T1–T6 全绿）；
- G2 `git diff --name-only <ANCHOR>..HEAD` 输出 ⊆ S-1..S-3 三枚；
- G3 `git diff --name-only <ANCHOR>..HEAD -- gateway/collector_proxy.py config.json.example config.json data/ start.bat start-proxy.bat start.sh docs/` 输出**空**（在岗腿＋五键现名载体零动＝候裁①已终裁甲·零迁移＝「键名已终裁」口径下本钉仍沿＝本票零改键名直证）；
- G4 回归沿册：`python tests/selftest_proxy.py`、`tests/selftest_registry.py`、`tests/selftest_gateway_status.py`、`tests/selftest_meter_exit.py` 各退出 0（订阅消费面＋A 契约不回归）；
- G5 `git ls-files | grep -v / | grep -v '^config.json.example$' | sort | wc -l` ＝ **10**；
- G6 零明文扫描＝`git diff <ANCHOR>..HEAD | grep -c -i "key_snapshot_token.*: *\"[^\"]\{8,\}\""` 对新增件扫描＝零命中（键名允许、值禁入；以 S-3 夹具占位值白名单除外口径＝回执附读数）；
- G7 `python -c "import ast;t=ast.parse(open('gateway/collector_proxy.py',encoding='utf-8').read());print(sum(1 for n in ast.walk(t) if isinstance(n,(ast.Import,ast.ImportFrom))))"` 对 ANCHOR 恒等（主链零改）。

**灰度判据（票内声明字段）**＝G1–G8 免真机全绿＝施工收口；换轨灰度＝另窗（候裁②落定后若执行换轨＝用户口令窗＋新腿首拉成功落一行观察＝随换窗票另立判据）。

**证伪条件（票级）**＝G3/G7 非空/非恒等＝越界＝收口门回退修票；G4 任一红＝消费面或 A 契约回归＝缺陷票回流；G6 明文命中＝敏感性红线＝即停上报。

### ④ 边界约束

- 票间关系＝本票＝架构书 §六「刀二＝订阅腿形制并轨（A6）＝已可开候票」正票（CONTRACT-FINAL :386 白纸可开）；与内核三票写集零交集＝可并行候裁；换轨（停在岗线程腿改由新腿供落点）＝**不属本票**＝候裁②呈裁。
- 投产硬门沿册＝消费腿持 key 前置闸＋A 契约零触碰＋append-only＋换窗权属用户口令（设计 §六 段首白纸）。
- C2 仓零写＝形制参照＝只读引用（其仓 blob/HEAD 当轮现钉）。
- 回执与 commit 纪律＝转正 commit subject 带 `[TK-UNIGW-SUBLEG-20261213-1]`＋Refs 三钉（设计 §六 刀二 · AUTHALIGN-INBOX 节名 · countersign 对钉行）。

## 五、租约＋countersign（呈报字段）

- seat=engineer；path_globs＝`gateway/keys_pull.py`·`data-defs/keys-pull-note.md`·`tests/**`（通配沿先例·票面 exact 为准）；
- deny_globs＝`gateway/collector_proxy.py`·`gateway/keyauth.py`·`gateway/ledger_watchdog.py`·`config.json`·`config.json.example`·`data/**`·`logs/**`·`start*.bat`·`service-examples/**`·`docs/**`·`CHANGELOG.md`·`MANIFEST.md`·`.collab/designs/**`·`.collab/decisions/**`；
- countersign 呈报＝`ad18dff97edef665`（族体）／`881e936c3ac29eb6`（含后缀照登）；租约候架构签注后实例化；
- 架构席本票笔写域＝`.collab/tickets/` 票面一枚＝零越界。
- claim 登记表零引用＝投递前对账槽行不适用＝如实申报。

## 六、终裁在册（原候裁两枚·主理已裁·随黄线放行落笔）

1. **五键字段名基准终裁**＝AUTHALIGN-INBOX 白纸「C1 五键现名为基准候选」＋本票 §〇之一 照登呈裁＝**终裁＝甲**：按照登五键定基准（与 A 侧对位已对齐✓＝AUTHALIGN R-1 现读）＝**零迁移**（现名即在产名）；乙＝另具名（须随动 example＋现腿码名＝改键名＝另窗）＝驳回登记。随裁连带＝§③ G3「example 零改钉」解锁为「键名已终裁」口径（见该行随裁措辞）。
2. **换轨动作归属**＝停在岗线程腿（`key_snapshot_url` 置空）改启新进程腿＝**终裁＝甲**：换轨动作**另立薄票＋用户口令窗**，不入本票；乙＝随本票收口同窗执行（触 main 挂载＝扩写集＝与零现网扰定位相斥）＝驳回登记。

**不挂候裁面（点名勿呈）**＝并轨方向（MATRIX-C2-ACK R-3 基线在册＝甲＝C1 搬家采 keys_pull 形制；设计 §六「或反向并轨」＝反向枝已被 C2 认领序与 R-3 消费关闭＝登记性说明非呈裁）；载体律 config 键优先（Q5 甲已裁）；订阅头名与两制分立禁混用（在册律）；`X-Subscribe-Token` 值人递纪律（在册）。

**随修注（QA 票前复核黄线随修·append 段·正文不回改·本注为效力载体）**

- 随修注①（原票面 :17 引用改锚）＝威胁实例背书行「C2 侧接收预检自有闭集 :24-30 docstring 在册」改锚＝keys_pull 接收预检真锚 **:14-17 ＋ :113**（原 :24-30 系订阅头名终裁段＝锚位误引）。正文 :17 不回改。
- 随修注②（原票面 :67 引用改锚）＝S-1 第 4 项「`--once` 单拍夹具腿（成功 exit 0／失败 exit 1＝C2 先例 :41-42）」改锚＝该陈述真锚在 **:39**（原 :41-42 非该陈述位）。正文 :67 不回改。
- 随修注③（C2 只读钉覆写口径·沿 FEEDBACK-C2-ACK 先例）＝票面 C2 引用段已加一行「C2 HEAD 现进位 `0f0e704`（`d97829d` 为其祖先）＝keys_pull blob `5e15e378` 未漂＝行号仍有效」——该行为裁内随落（引用真源段）＝此处登记在案。

（票体完）
