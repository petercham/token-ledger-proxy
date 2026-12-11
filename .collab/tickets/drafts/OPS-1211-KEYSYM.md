# OPS-1211-KEYSYM — 本仓 key 族提取 gateway/keyauth.py＋册形制切 fp 册（维护票·结构对称·施工票通道）

## 票头（登记区）

- 票 ID：`OPS-1211-KEYSYM`
- 票名：本仓 key 族从 collector_proxy.py 提取为独立模块 `gateway/keyauth.py`（与门面仓同名＝结构对称），册形制一步切 fp 册（裸 key 不落盘），三律对称面核验＋本面两律随迁不丢
- 票型：**维护票（微档·rev bump＝GATEWAY_VERSION rev17s→rev17t 候选·施工票通道）**——结构对称类重构＋数据形制迁移，非缺陷修复
- 来源＝用户裁定 `DEC-HOST-20261211-KEY-SYMMETRY`（`DECISIONS.md` blob `90085e469f3fa482fdd0caa6f1479fb2d51b9e42`／158 行／裁定节现读 :151 起，原话逐字在册）。裁定语义三枚：①两终端网关各自仓内建可复用 key 模块（不跨仓共享文件、不互写）；②契约面＋结构＝绝对对称（同名模块、同函数族、同册形制、同 fail-closed 语义、同归因形制）；③目的面＝NAS 算力池网关作第三消费者接入＋三端后期维护简化。
- 裁定件对拍现势（在册引用）：门面 `gateway/keyauth.py` 158 行（fp8→label 册＋"_usage" 载体行＋装载器族＋fp_of/fp_tool_leg；策略面留门面本体）；本面 key 族内嵌 `gateway/collector_proxy.py`（key_identity :684／_load_keybook :741／_key_ring :774／_auth_ok :830／_auth_ok_decide :843／--fp :1934；裸 key JSON 册）。已知不对称三枚＝册形制／encode 防线／判定总 catch。
- 开端读数（起草席当轮实跑）：ANCHOR＝`0561495`（`git rev-parse --short HEAD`）；`git status --porcelain | wc -l`＝**0**；`wc -l gateway/collector_proxy.py`＝**2011**（blob `1de1db2e7160986805b92dd8177f0ac43c71da8a`）；`GATEWAY_VERSION = "rev17s"`（:90 现读）；`wc -l tests/selftest_proxy.py`＝**2571**（blob `c93ab91be601a7c06c19ec410862b5bab012da76`）。主套基线当轮实跑：selftest_proxy **78/78 PASS**（`.venv/Scripts/python.exe tests/selftest_proxy.py`，退出码 0）。
- 对面仓只读取证（当轮现跑，零写）：`C:/Work/Projects/comfy-split-gateway/gateway/keyauth.py` blob `f9f610110f81aebaef9befd0d16feb9906071ea9`／**158 行**；该件最近笔 commit `e6241e834fd76cca6e4a0180e007e92dc92d9f13`（2026-12-11 10:34:05 +0800）；`gateway/facade_gateway.py` blob `2bfc03b08f1833e1afb5676d9f01d7512c6c9939`／**4793 行**。
- 起草席位／修票权席位：架构席
- 修订记录：**v1**（初稿；本票放行前零施工）

### 分档判据读数（微档入档）

- 声明闭集文件数＝**5**（gateway/keyauth.py 新建、gateway/collector_proxy.py、tests/selftest_proxy.py、CHANGELOG.md、MANIFEST.md；不含票本体）——≤5 微档阈值命中（同族先例＝OPS-1208-GWKEYAUTH 五文件面入微档）。
- 入线四词预核＝本仓无该词表放行登记在册（沿先例），不适用申明一行。
- 入档结论＝**微档**；错判即红条款未触发申明。
- 攒批枚数账＝不适用（单票）。

### 准入自查（票面自证）

1. **零对外契约变更**：401 报文字节对等面零动（`_AUTH_401_BODY` 留本体＝NAS 契约冻结红线内）；/capabilities、/ext.json、/gateway/status 键面零改；台账字段语义零动。**行为变化面＝册形制**：`auth_key_files` 各册由 `{"keys":[{"key","label"}]}` 改 fp 册（见②）——该键居 config.json（不入 git、机况面），形制迁移属机况数据迁移非仓内契约漂移；`config.json.example` 释义随动候裁（见⑤-候裁一枚）。
2. **口径已裁**：册形制统一方向由裁定件裁死（迁移锚＝NAS 快照 payload 形制＝fp8→label 平铺＋"_usage"，恰与门面册同形）；本席仅裁迁移枝（一步切 vs 双册过渡，见②裁点）；候裁 1 枚（example 释义随动）。
3. **可机械验收**：④节＝闭集核验＋主套只增不减＋搬家段 verbatim 锁＋策略面不在场反锁＋四态鉴权行为锁＋回归对基线＋编码锁。
4. **不触真源与邻面**：`monitor/**`、`reporting/**`、`config.json`（不入仓）、`data/**`、`logs/**`、四邻测试套、门面仓（全仓零写）零触碰；在岗 8080/8787 不触（本票产物＝盘上品，生效候口令换窗）。

### 影响面分析必答栏

- 装载面变化：collector_proxy.py 增 `keyauth` import 腿＋别名绑定段（调用点零改名，门面先例＝facade_gateway.py :2292-2303 别名绑定形制）；key 族函数体搬家入新件；`--fp` 工具腿从 main（:1933-1934）移入 keyauth `fp_tool_leg`，main 段调用一行。
- 用户会话面变化：带合法 key 的会话零变化（闸语义改哈希后查集，判同＝同 key 同进同出）；无 key/错 key 照旧 401 字节对等；机况面变化＝运行树 `data/auth-keys.json` 须由主理一次性换算为 fp 册（`--fp` 腿换算＋label 手填），与进程换窗同窗执行（换册即换闸语义，两事必须同窗，见②-迁移工序）。
- 反例枚举（明确不影响面）：①白名单/探活白名单/拒行分账面——策略面全部留本体（①声明），行为零动；②台账与 /ledger-recent——`_line_holds_reject`/`_reject_auth_count`/`_ledger_page` 零触碰；③key_identity 台账署名面——fp 律不变（sha256(raw)[:8]），历史台账行与 fp 列零重算；④NAS 侧——401 报文与成功路径零变，NAS 不读键册。

---

## 票体（自包含·五节）

### ① 目标 — 提取 gateway/keyauth.py（与门面仓同名＝结构对称；各自仓内，禁跨仓共享文件）

本仓新建 `gateway/keyauth.py`，自 `gateway/collector_proxy.py` 搬家以下 key 族（现读行号钉死）：

| 本面现值（collector_proxy.py） | 搬家后 keyauth.py 名 | 现读行号 |
|---|---|---|
| `_raw_key` | `raw_key`（去下划线＝模块公开面，门面把此律内联于 key_fp_from_headers＝律本体随迁具名） | :670 |
| `key_identity` | `key_identity`（同名） | :684 |
| `key_tag` | `key_tag`（同名） | :714 |
| `_load_keybook` | `load_keybook` | :741 |
| `_key_ring` | `key_ring` | :774 |
| `_auth_ok` | `auth_ok` | :830 |
| `_auth_ok_decide` | `auth_ok_decide` | :843 |
| `_KEY_RING_CACHE`／`_KEY_RING_STATE` | 族内可变状态随迁（改名 `KEYS_CACHE`／`KEYS_STATE` 沿门面 `_KEYS_CACHE`/`_KEYS_REJECT_STAMP` 形制，装载器族可变状态随族落本件＝门面 vendor 先例口径） | :737-738 |
| main 段 `--fp` 腿 | `fp_of`＋`fp_tool_leg`（与门面同名函数族） | :1933-1934 |

**搬家行为零变制**：函数体逐字节等值，差异白名单＝具名闭集＝改名七对（上表）＋体内调用随动；律文本（surrogateescape、compare_digest、总 catch、fail-closed 注释）verbatim 随迁。`key_ring(cfg)`/`key_identity(headers, cfg)` 的 cfg 参数化保持（本面册路径来自 config `auth_key_files`，与门面 `keys_path()` 自定位不同形制＝机况面差异，具名登记不入零变白名单违例）。

**策略面留 collector_proxy 本体（不入 keyauth）＝与门面「策略面不入 keyauth」口径对称**（门面件头点名闭集＝auth_key_middleware／_key_denial／_key_reject_row／_KEY_ATTR／_KEY_GUARD_FACE；本面对位闭集）：

```
_AUTH_401_BODY（:723）／_AUTH_ALLOW（:724）／_PROBE_ALLOW_ROUTES（:735）
_probe_ip_ok（:812）／_line_holds_reject（:859）／_reject_auth_count／_ledger_page
＋do_GET/do_POST 两处闸口接线
```

新件件头 docstring 沿门面 keyauth 形制＝真源出处（collector_proxy.py＋ANCHOR blob）、搬家零变制声明、改名白名单具名、策略面不点名、零变哨指向（④-3 静态锁）。

**门面仓零写**：本票写域不含对面仓任何路径；门面侧对称差额＝知会交接件（`.collab/drafts/EXT-20261211-KEYSYM-FACADE-NOTICE.md`）经用户转递，其落点形制归其面自定。

### ② 核心裁点 — 册形制统一（本面裸 key 册 vs 门面/NAS fp 册）

现状对比：

| 面 | 册形制 | 闸语义 |
|---|---|---|
| 本面（本仓） | 裸 key JSON 册 `{"keys":[{"key":"sk-…","label":"人名"}]}` | 环内裸 key 逐枚 `hmac.compare_digest` 恒时比对（:854-856） |
| 门面/NAS 快照 | fp8→label 平铺 `{"<fp8>":"<label>",…, "_usage":"…"}` | `fp = sha256(raw)[:8]` 后 `face.get(fp)` 查集（key_fp_from_headers＋middleware 查集） |

裁定件已裁统一方向＝本面迁移方向为裸 key 册→fp 册（锚＝NAS 快照 payload 形制恰与门面册同形；裸 key 不落盘＝安全面向上）。本席裁**迁移枝**：

**枝甲＝一步切 fp 册**：`load_keybook` 形制检查改 fp 册（沿门面 `keys_shape_ok` 语义：顶层映射、fp8 键（8 位小写十六进制）、非空 label 值、"_usage" 载体行不入闸面）；环＝`{fp: label}` dict；`auth_ok_decide` 改 `sha256(raw)[:8] ∈ 环键集`。

**枝乙＝双册过渡**：`auth_key_files` 兼容两形制（形制嗅探分枝），裸 key 册与 fp 册并存一段时间。

**时序语义变化（枝甲必写明）**：恒时比对退化为「一次哈希＋dict 查集」。写死口径：判定耗时不再与环内键数线性相关（现状 O(n) 恒时逐枚比对）；攻击者输入先经定长 sha256 摘要才进查集＝比对目标不再携带可变长 key 明文面。时序面定性＝不劣于现态（无「比对提前退出泄漏公共前缀」通道——查集输入为定长摘要；且登录尝试本身被 401 拒行面全量审计）。本仓环规模 <10（GWKEYAUTH ④③ 现册），两枝时序差异在该规模无实务差。

**推荐＝枝甲（一步切）**。理由四条：
1. 先例同型＝DEC-HOST-20261208-KEYS-AS-DATA 曾明确否决双格式分支（旧行式 txt 册退役「不留双格式」），形制嗅探分枝＝解析攻击面翻倍＋双形制测试面翻倍，与该裁定精神相悖；
2. 裁定语义＝「绝对对称」，枝乙把对称推迟到未知终点，过渡态本身即不对称常驻；
3. 迁移成本一次性且极小：在册裸 key 枚数 <10，`--fp` 腿换算＋label 手填＝主理十分钟工序；册居运行树 data/（机况面不入 git），迁移不落仓内代码＝无兼容债入共享仓（守 DEC-HOST-20261207-NO-HARDCODED-PATHS 同源纪律）；
4. 枝甲期间闸语义与换窗同窗收敛（见迁移工序），无双册期＝无「一半册一种语义」的中间窗。

**迁移工序（枝甲在册·归主理执行面）**：换窗同一窗口内——①用 `python gateway/keyauth.py --fp <裸key>`（或搬家后 collector_proxy main 腿）逐枚算 fp；②运行树 `data/auth-keys.json` 重写为 fp 册（含 "_usage" 载体行说明用法）；③换窗重启带新代码；④四态探针在岗复跑（④-4 同款）。册未换而新码在岗＝全部册读不进＝ring None＝default-deny 401（fail-closed 兜住＝不会出现「错开放行」中间态，只会「错关」，补册即恢复）。此顺序风险由主理换窗口令窗统一编排（在岗零扰约束⑤-2 覆盖）。

**枝乙如被主理改裁**：本票②-形制检查与④锁随动改双形制锁（工作量增＝形制嗅探＋两形制各四态探针）；本票 v2 重出。

### ③ 三律对称表（本面现值／门面现值／对称目标）

| 律 | 本面现值 | 门面现值 | 对称目标 |
|---|---|---|---|
| **fp 律** | `sha256(raw.encode("utf-8","surrogateescape")).hexdigest()[:8]`（key_identity :698／_load_keybook :770／_auth_ok_decide :854）；**--fp 工具腿例外＝裸 encode（:1934）** | `sha256(raw.encode()).hexdigest()[:8]`（keyauth.py :140/:149 两处均裸 encode） | 门面律 `sha256(raw)[:8]` 同款（哈希后查集的哈希输入与本面 fp 列同值＝三端可互算互认）；工具腿 encode 面两侧现同为裸 encode（argv 面非 ASCII 触发 UnicodeEncodeError＝工具腿非闸面，崩溃可见非静默）＝同款现状登记，不列为本票必修 |
| **surrogateescape 字节面比对** | 在岗（rev17p P0 血案教训在册：compare_digest 收非 ASCII str 抛 TypeError＝整连接 drop 无响应；两律＝bytes 比对＋surrogateescape 兜孤字节） | **缺**——key_fp_from_headers :140 与 fp_of :149 均裸 `encode()`＝非 ASCII header 值可致 UnicodeEncodeError 抛入鉴权路径＝P0 同型敞口 | 门面补本面律（知会件 R-2）；**本面该律随迁 keyauth.py 时不得丢**（硬约束，④-3 逐针 verbatim 锁） |
| **鉴权路径总 catch fail-closed** | 在岗两枚：`_auth_ok` 总 catch 包装（:830-841，异常→False→401 不 drop 连接）＋`key_identity` 总 catch（:710-711，401 拒行路径异常→("none","none") 不 drop socket） | **未见**——装载腿 keys_load 有 try（:85-88/:97-100），但鉴权调用链 `auth_key_middleware`（facade_gateway.py :2341 起，现读 25 行段内 try/except 计数＝**0**）无总 catch＝fp 计算/查集异常逃逸入 aiohttp 中间件层＝500/断连族形态 | 门面补包装（知会件 R-3）；**本面该两枚随迁时不得丢**（硬约束，④-3 逐针 verbatim 锁） |

**硬约束重申（裁定件在册＋本票锁面）**：本面两律（surrogateescape 字节面比对＋鉴权总 catch）在「对称」过程中只随迁、不简化、不重写；任何「门面没有所以本面也可以不搬」的推理＝违例（对称目标方向＝向上对齐，非向下拉平）。

### ④ 验收锁（全机械可判）

> 母本仓根跑，基线＝ANCHOR `0561495`；回执逐条附命令原文与读数。验收全程禁 git 写操作。

1. **闭集核验**：`git diff --name-only 0561495 | grep -vE '^(gateway/keyauth\.py|gateway/collector_proxy\.py|tests/selftest_proxy\.py|CHANGELOG\.md|MANIFEST\.md|\.collab/tickets/OPS-1211-KEYSYM\.md)$' | wc -l` ＝ **0**（票本体以登记笔入链时居 `tickets/`，草稿态居 `tickets/drafts/`＝两种路径均被该模式排除）。
2. **主套不恶化（只增不减）**：`python tests/selftest_proxy.py` 退出码 **0**，末行 `%d/%d PASS` 两数相等且总数 **≥78**（基线 78/78 当轮实跑在册；新锁只增）。
3. **新模块静态锁（tests/selftest_proxy.py 新增 rec，名字锁定 `keyauth module: law-verbatim + policy-face-absent`）**：
   - 律 verbatim 针（对 `gateway/keyauth.py` 源文本逐枚 `grep -cF`＝各 **1**）：
     - `sha256(raw.encode("utf-8", "surrogateescape")).hexdigest()[:8]`（key_identity 内 fp 律）
     - `raw_b = raw.encode("utf-8", "surrogateescape")`（decide 字节面比对腿）
     - `hmac.compare_digest`（枝甲后按终态锁：若②裁枝甲＝`compare_digest` 在 decide 退场，则本针改钉 `fp = hashlib.sha256(raw.encode("utf-8", "surrogateescape")).hexdigest()[:8]` ＋ `return fp in ring`（或终态等价行，施工席按终码勘正逐行 verbatim 具名登记于完工回执）；**无论何枝，key_identity 的 fp 律针必在**）
     - 总 catch 两枚：`except Exception:` 于 auth_ok／key_identity 函数体内（函数级 AST 或缩进段判据，施工席选形具名登记）＋`return False`（auth_ok 包装返回腿）与 `return ("none", "none")`（identity 降级腿）各在场
     - 别名腿：collector_proxy.py 内 `keyauth.auth_ok`／`keyauth.key_identity`／`keyauth.fp_tool_leg` 绑定行在场（`grep -c 'keyauth\.' gateway/collector_proxy.py` ≥6）
   - 策略面不在场反锁（对 keyauth.py `grep -cF`＝各 **0**）：`_AUTH_401_BODY`／`_AUTH_ALLOW`／`_PROBE_ALLOW_ROUTES`／`def _probe_ip_ok`／`def _line_holds_reject`／`_reject_auth_count`——＋反锁 `grep -c 'compare_digest' gateway/keyauth.py` 与 `grep -c 'compare_digest' gateway/collector_proxy.py` 读数按终态成对登记（枝乙＝前者 ≥1 后者 0；枝甲＝两值由回执具名）。
4. **四态鉴权探针（行为锁，selftest_proxy 内新增 rec `keyauth four-state auth probe`）**：harness 构造 throwaway **fp 册**（终态形制；临时文件写 tmp＝H-2 先例＝测试面非断言面）＋注入 cfg `auth_key_files`，对 throwaway 端口网关打四态：无 key＝**401 字节对等**（`_AUTH_401_BODY` 逐字节）／`Authorization: Bearer <key>`＝**200 透传**／`x-api-key: <key>`＝**200 透传**／错 key＝**401 字节对等**。同 rec 内加一锁＝fp 册中放**裸 key 形制行**（脏册）＝该册 fail-closed 不进环（形制检查负锁）。
5. **回归对基线**：selftest_monitor **79/79 不减**、selftest_registry **6/6**、selftest_daily_report **15/15**、selftest_gateway_status **15/18 不新增恶化**（在岗红 GS-2/4/5 归另案在册，沿 GWKEYAUTH/LEDGERALL 口径）；退出码逐套具名登记。
6. **邻面零触碰**：`git diff 0561495 -- monitor/ reporting/ config.json.example tests/selftest_monitor.py tests/selftest_gateway_status.py tests/selftest_registry.py tests/selftest_daily_report.py tests/selftest_watchdog.py | wc -l` ＝ **0**（config.json.example 候改属候裁，未裁＝此锁钉 0；裁改则①闭集随动扩容重出 v2）。
7. **编码守卫**：gateway/keyauth.py（新建）／gateway/collector_proxy.py／tests/selftest_proxy.py ＝ noBOM＋全 CRLF（python 断言式退出码 0；CHANGELOG.md 带 BOM＋CRLF 既有态保持，沿 GWKEYAUTH 口径）。
8. **版本锁**：若主理裁 rev bump＝`GATEWAY_VERSION = "rev17s"` 计数 **0**、`"rev17t"` 计数 **1**（＋selftest 既有版本钉断言随动勘正归施工票内闭环）；若不 bump＝`"rev17s"` 计数 **1**。裁点归主理放行拍（行为变化面＝册形制＋模块位＝倾向 bump），本回执面按裁值验。
9. **非机械判据（如实申明·不入机械闸）**：在岗四态探针复跑与运行树 fp 册换算＝换窗窗内主理工序（⑤-2 约束覆盖），完工回执不含在岗读数。

### ⑤ 租约段与边界约束

**租约段**

```
path_globs:
  - gateway/keyauth.py        （新建）
  - gateway/collector_proxy.py
  - tests/**
  - CHANGELOG.md
  - MANIFEST.md
```

此外面禁写（含 config.json.example——候裁未裁不入、门面仓全路径＝写权域外）。

**约束行**

1. **NAS 契约零触碰**：`DEC-HOST-20261208-NAS-CONTRACT-FROZEN` 在册——401 报文 `_AUTH_401_BODY` 字节对等面零动（留本体＋④-4 字节锁）；成功转发路径、SSE/Content-Length 纪律、台账字段语义零触。
2. **在岗零扰**：本票产物＝盘上品；进程重启与运行树 fp 册换算＝同一换窗窗内主理工序，生效候用户口令（`DEC-HOST-20261210-PRODSEATS-NOAUTO` 触发①／`DEC-HOST-20261210-ENV-AND-SWITCH`「我来觉得什么时候换窗」在册）。本票任何环节禁触碰在岗 8080/8787 进程。
3. **commit 归主理**：票面登记笔与施工笔的 commit 均归主理人；起草/施工席位禁 git 写操作。
4. **门面仓零写**：对称差额经知会件（EXT-20261211-KEYSYM-FACADE-NOTICE）转递；门面两律补装的落点、票型、时序＝其面自定，本票不含对其面任何写权或强加。

**候裁单列**

- 候裁-1＝`config.json.example` 键册形制释义随动（现例 :14 `auth_key_files`＋comment 描述裸 key 册形制＝新册落地后该释义过时）。不入本票租约＝主理放行拍裁：裁改＝①闭集扩容＋④-6 锁随动重出 v2；裁不改＝example 过时随 DEC-HOST-20261211-KEY-SYMMETRY 收口笔另案。

**票间关系**：承 OPS-1208-GWKEYAUTH（闸语义与 P0 两律真源票）＋OPS-1208-LEDGERALL（分账拒行面真源票）；跨面配对＝门面仓 TK-KEYAUTH-20261211（已闭合搬家票）与 TK-KEYDIST-20261211-design（NAS 分发契约真源，对面仓）；本票＝本面侧对称补齐的第一张，门面侧差额＝知会件非票。

（草稿态：未开票、未签注租约、未施工。租约段待签注实例化后方可开工。）
