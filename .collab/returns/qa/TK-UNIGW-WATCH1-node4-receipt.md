# TK-UNIGW-WATCH-20261213-1 节点4 独立验收回执（QA fresh-eyes）

- 票＝`.collab/tickets/TK-UNIGW-WATCH-20261213-1-watch-guard.md`（Status＝正式·含随修注①）
- 验收席＝qa-node4（fresh-eyes·与工程席互不相识·一切以当轮实测为准）
- 验收面＝施工笔 `ab76594`（工程席）＋转正笔 `9490e1f`（主理代写）；开端基线 ANCHOR＝`cc342d7`；当轮 HEAD＝`9490e1f`（`git status` 干净＝工作区与 HEAD 一致）
- 性质＝只读验收＋只写本回执：零改被验件、零 commit、零 push、零运维笔

## 总判

**放行（收口成立）**。红 **0** 枚／黄 **0** 枚／登记级观察 **4** 枚（见 §四）。

- 票面 G1–G8 八枚全绿（当轮独立复跑）；
- 独立深度判项 a–f 六枚全绿（契约照录逐枚对码面零杜撰零漏枚零漂移＝16/16 键对表成立）；
- 灰度判据＝免真机全绿收口成立，无真机腿（零代码改动零行为变化直证＝G3 恒等＋G4 空＋blob 同哈希三重钉）。

## §一 票面 G1-G8 复跑读数（当轮实测）

| # | 判项 | 当轮读数 | 判定 |
|---|---|---|---|
| G1 | `json.load` example（utf-8-sig）guard_services≥3 | n=3＝`llm-main`／`comfy-dit`／`gate-comfy-split`；enabled Flags＝`[0,0,0]`（全显式·O4 兑现）；含 gate-comfy-split 枚 | 绿·exit 0 |
| G2 | `python tests/selftest_watch_guard_contract.py` | `RESULT: 22 passed, 0 failed`·FAIL 清单空 | 绿·exit 0 |
| G3 | ast import 节点＝ANCHOR 面 vs HEAD 面 | HEAD＝**18**；`git show cc342d7:gateway/ledger_watchdog.py` 同命令＝**18** 恒等；另加验＝两面 blob 哈希同值 `d37e1fb2…`（看护文件逐字节未动） | 绿·恒等 |
| G4 | `git diff --name-only cc342d7..HEAD -- gateway/ config.json data/ logs/` | 输出空（行数=0） | 绿 |
| G5 | 仓根白名单（去 example） | **10**＝.gitignore/CHANGELOG/INSTALL/MANIFEST/README/bootstrap.py/requirements.txt/start-proxy.bat/start.bat/start.sh | 绿·不涨 |
| G6 | `git ls-files docs/`／`data-defs/*.md` | docs＝**6**（ANCHOR 当轮现读＝5＝基线+1 兑现）；data-defs md＝**1**（guard-services-note.md） | 绿 |
| G7 | `grep -c '不 import' docs/watch-guard-contract.md` | **1** ≥1 | 绿 |
| G8 | `python tests/selftest_watchdog.py` | `RESULT: 48 passed, 0 failed` | 绿·exit 0 |

证伪条件核验＝G3/G4 恒等/空通过；G2 T4 绿＝零 import 契约不回归。

## §二 独立深度判项 a-f 实测

### a) 契约十章齐全性＋字段照录逐枚对码面＝绿

- 章节闭集对票 §S-1 逐节点名对读：1 定位／2 注册面字段闭集／3 health 两级／4 key 载体 env／5 负清单首条＋接口四条／6 锁律对称／7 时序律／8 失效发现面／9 C2 受守形制／10 变更纪律＝**十章齐全·序合**，标题版本名＝`watch-guard/v0`（候裁①已裁照落）。
- 字段照录 vs `_validate_guard_item` 码面现读（函数体止 :341＝O1 勘正口径与码面吻合）＝**16/16 枚对表零杜撰零漏枚零语义漂移**：
  - `name`（必填非空 strip）／`port`（int 1–65535）／`launch.cmd`（非空 list 全非空字符串否则 drop）／`launch.cwd`（缺省空→`or HERE` 承载＝码面 :451/:698/:726 在岗直证）✓
  - `grace_s` 缺省 `120.0` 限 1.0–3600.0（码面 :254/:304-305）✓；`cooldown_s` 缺省 None→回落全局（:306-307＋:176 全局读在岗）✓；`wait_for` None·int 1–65535（:308-309）✓；`stabilize_s` 缺省 `0.0` 限 0.0–3600.0（:255/:257/:310-312）✓；`wait_timeout_s` 缺省 `600.0` 限 1.0–3600.0（:256/:313-315）✓；`dep_timeout_action` 闭集 hold/launch 非值回退 hold（:316-318）✓；`family`/`watch_url`/`use`/`role`/`model` 缺省 None 回显不解析（:319-340）✓；`enabled` 缺省 1·`0/false/"0"/"false"/"off"`＝关（:325 逐值咬合）✓
  - 三条件白纸（可关/可拉/指向该服务自己的脚本）＋drop 永不 raise（:273 docstring＋:275/:280/:296 return None）✓
- 契约 §5/§6/§7 引用锚当轮抽验＝`socket.connect_ex`（:37/:616/:622）／`port_gens`（:898/:922/:957）／类型级安全启动 :997／`child_alive` :470＝全部在岗。

### b) 守卫册 T4 ast 口径＋T1 键闭集对表＝绿

- T4 读测试源码 :149-170 自证＝对 `gateway/ledger_watchdog.py` 仅 `ast.parse`＋`ast.walk` 取 import 根名判定（⊆ `sys.stdlib_module_names` ∪ {paths}），网关模块名判定＝`roots ∩ {collector_proxy,keyauth,switch_proxy}` **纯 AST 模块名集合交，全文零 grep 模块名字面**＝随修注 O2 纪律兑现（测试 docstring :15-19 白纸禁 grep 理由与票一致）；当轮跑动读数 `outside=[] hits=[] count=18`。
- T1 键闭集：测试 `GUARD_ITEM_KEYS`（:63-67）枚举 16 枚 vs 码面返回键（:299-341）现读对表＝**16=16 恒等**（返回面名＝cmd/cwd＝码面形制，非杜撰）。

### c) example 样例过真闸＝绿

- 测试 `load_watchdog()`（:53-57）＝`importlib.util.spec_from_file_location` 装载 `gateway/ledger_watchdog.py` 真码面；T1（:83-91）逐条样例喂 `wd._validate_guard_item(item, ROOT)`＝**真函数调用、非测试自模拟**；当轮跑动三枚样例 `validates non-None`＋`closed key set drift: +[] -[]` 全绿。

### d) 「只指不搬」漂移防护＝绿（附观察 O-C）

- `data-defs/guard-services-note.md`＝字段节白纸「只指不搬…本件不复写」，逐字段缺省/限界值零复制（只列字段名清单＝形制面）＝note 不构成第二正文源；
- 契约文档＝票定性的**描述件照录面**（票 §S-1「文档照录字段闭集」白纸＝设计如此），note 指契约 §2＋码面 :271-341，三源风险未成立；
- 码面/契约/note 三面 `enabled` 关值枚举小面重合系票强制内容（O4 首装语义注记指令在票）＝合规，见观察 O-C。

### e) 邻面回归另跑两册＝绿·零波及

- `python tests/selftest_proxy.py`＝**94/94 PASS**·exit 0；`python tests/selftest_registry.py`＝**6/6 PASS**·exit 0（另 G8 watchdog 48/48 在册）。

### f) 写面闭集逐文件点名＝绿（附观察 O-A）

- `ab76594`（工程席·4 枚）＝`config.json.example`／`data-defs/guard-services-note.md`／`tests/selftest_watch_guard_contract.py`＝票面 exact 三枚（docs 枚走 Y1 不入工程租约＝随修注①白纸）＋`.collab/returns/engineer/TK-UNIGW-WATCH1-施工回执-v1.md`＝S-4 回执合法＝**零超面**；
- `9490e1f`（主理转正代写·9 枚）＝`docs/watch-guard-contract.md`（Y1 通道具名合法）＋`.collab/drafts/watch-guard-contract.md`（blob `f3af93d7…` 与 docs 枚**同哈希**＝同稿双位）＋7 枚 `.collab/audits/收口登记-OPS-1206/1208-*.md`（host 账本收口登记域＝Y2 同型补登·commit subject 与登记席位自述白纸 host）＝主理写域内动作，不属工程席票面写集约束对象，如实登记（观察 O-A）；
- 链内其余笔（329f38b/608941b 转正与补正）＝票/复核回执/METEREXIT 收口登记件＝主理与 QA 票前既有面，非被验施工面。

## §三 回执自述核对

- 回执 §三 G 读数与当轮 QA 复跑逐枚吻合（G2 22/22、G3 18、G5 10、G8 48/48 全对上）；G6 回执报 docs=5 系收口门前态，转正笔后当轮实测＝6＝G6 判定条件兑现；
- 回执开端 HEAD 自述 `608941b`＝票链吻合（转正补正笔后即 HEAD 前位）。回执自述与实测无一冲突＝回执可信度不依赖自述、以实测为准。

## §四 登记级观察（4 枚·均不阻断放行）

- **O-A** 转正笔 `9490e1f` 带 7 枚 OPS-12xx 收口登记补登＝host 治理写域（Y2 同型·租约签发前置清理），不属票写集亦不违 host 域——登记级·无需动作。
- **O-B** 转正后 `docs/watch-guard-contract.md`（docs 落位面）首节仍自述「本稿居 `.collab/drafts/`」＝与落位面实况措辞滞后；且 drafts/docs 同 blob 双位并存（T5 双候选钉所致）。建议主理后续处置＝drafts 位摘除或加「已转正」指向行＝只指不催。
- **O-C** `enabled` 关值枚举（`0/false/"0"/"false"/"off"`）字面现于码面＋契约 §2＋note 三处＝小面双描述源；契约 §10 三处一体（码面/契约/测试）未点名 note——该枚内容系票 O4 指令强制入 note＝合规，字段增删必经票时 note 应随三处一体同审＝登记级。
- **O-D** 样例 `gate-comfy-split` 枚 `use: "comfyui"` 不入统一标签词表（码面注释 comfyui 族词表＝video|image|audio）——票 §S-2 逐字指定 `use=comfyui`＝照票无违例；看护回显不解析＝零行为风险＝登记级（如后续修 example 建议随词表勘正）。
- **O-E** T2「可拉」正格断言实作＝载体 `cmd[0]` 必绝对形制＋具名脚本元素接受「绝对形制 ∨ `<占位根>\*.bat` 占位根形制」双形制（测试 :99-118 docstring 白纸理由＝§S-2 example 禁单机绝对路径与 §S-3 T2 绝对形制钉两条款必相容）——系两票条文的合法调和而非弱化（生产面绝对形制腿在岗、裸相对路径两形制皆不中即红）；真码面 `_validate_guard_item` 本身不校验绝对性（drop 仅按非空 list）＝契约 §2 三条件之「绝对路径形制」属白纸纪律非码面闸，照录面与码面此点无漂移（契约 §2 负格白纸＝drop 不 raise 与码面一致）＝登记级。

## §五 灰度与收口

- 灰度判据沿票＝G1–G8 免真机全绿收口成立；无真机腿核验＝G3/G4/blob 三重零改动直证＋G2 免起进程（T3 走 tempfile）＝换窗零需求成立；
- 受守启用窗权属用户口令沿册＝本验收未触本机 config.json 在产面（只读引用亦未需）。

（回执完·总判＝放行·红 0／黄 0／登记级观察 4）
