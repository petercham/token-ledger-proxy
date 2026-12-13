# TK-UNIGW-WATCH-20261213-1 施工回执 v1（工程席·回流四型＝完成）

- 票＝`.collab/tickets/TK-UNIGW-WATCH-20261213-1-watch-guard.md`（Status＝正式·QA 票前复核黄放行＋随修注①消黄）
- 席位＝engineer·租约＝leases.jsonl 尾枚现读对号：`ticket_id=TK-UNIGW-WATCH-20261213-1`／`seat=engineer`／`path_globs=[config.json.example, data-defs/guard-services-note.md, tests/**]`／hash `253e9b02…`（2026-12-13T07:46:53Z）
- 开端 HEAD 现读＝`608941b`（起笔当轮 `git rev-parse --short HEAD`）；票面 ANCHOR＝`cc342d7`（G3/G4 基线面）
- 写面形制＝随修注① Y1：契约稿走 `.collab/drafts/`（主理「docs/转正代写」通道候后行）；commit 三枚写面＝config.json.example／data-defs/guard-services-note.md／tests/selftest_watch_guard_contract.py ＋ 本回执

## §二 写集逐枚清单

| 写面 | 动作 | 落位读数 |
|---|---|---|
| `.collab/drafts/watch-guard-contract.md` | 新建（S-1·候主理代写转正落 `docs/watch-guard-contract.md`） | 十章闭集齐全（定位／注册面字段闭集照录／health 两级／key 载体 env／负清单首条＋接口四条／锁律对称／时序律四条不变量／失效发现面／C2 受守形制／变更纪律三处一体）；标题版本名＝`watch-guard/v0`（候裁①已裁照落）；字段照录以码面现读为准＝`_validate_guard_item` 函数体 :271-341（O1 勘正口径·票面 :271-378 尾段＝含 read_guard_services 的引用区间） |
| `config.json.example` | 修改（S-2） | 追加 `guard_services` 样例段三枚：`llm-main`（family=llm·role=main）／`comfy-dit`（family=comfyui·role=dit）／`gate-comfy-split`（port=8188·role=facade·launch 指 `<C2仓根>\start_comfy_gateway.bat` 占位＋cwd 同占位）；**全条目显式 `enabled: 0`**（O4）；`grace_s`/`cooldown_s`＝300/30、600/30、30/30（沿本机在产同族读数形制）；example 零单机绝对路径（尖括号占位）；json.load（utf-8-sig）通过 |
| `data-defs/guard-services-note.md` | 新建（S-2 注记·候裁②独立件已裁照落） | 四节＝字段闭集只指不搬（真源指契约 §2＋码面 :271-341）／enabled 缺省语义＋**首装语义注一行**／样例占位说明／（首装语义并入 enabled 节） |
| `tests/selftest_watch_guard_contract.py` | 新建（S-3·命名沿仓内 selftest_*.py 先例） | T1-T5 全沿票面 §S-3 定义：T1 样例逐条喂 `_validate_guard_item`（importlib 装载）非 None＋键闭集 16 键（ANCHOR 面现读）；T2 载体＋具名脚本锚定绝对形制钉（生产面盘符/UNC＋example 面 `<占位根>\*.bat`）＋缺 launch/空 cmd drop 不 raise；T3 临时 config enabled=0/1 热读往返＋他键不动；T4 **ast 解析** import 节点 ⊆ stdlib∪{paths}＋网关模块名（collector_proxy/keyauth/switch_proxy）只按 AST 模块名判定零全文 grep（O2 硬纪律）＋节点数==18 钉；T5 契约文档在场钉＝`docs/watch-guard-contract.md ∨ .collab/drafts/watch-guard-contract.md` 双候选任一即绿（转正时序＝主理后行）＋三节针计数。免真机·零起进程·禁触 8080/43176/43177 在岗钉（T3 走 tempfile 不落仓根） |
| `.collab/returns/engineer/TK-UNIGW-WATCH1-施工回执-v1.md` | 新建（S-4） | 本件 |

## §三 G1-G8 实测读数（收口门前全跑）

| # | 命令口径 | 读数 | 判定 |
|---|---|---|---|
| G1 | `json.load` example→`guard_services` | n=3（含 gate-comfy-split 枚·全条目显式 enabled:0） | 绿·退出 0 |
| G2 | `python tests/selftest_watch_guard_contract.py` | `RESULT: 22 passed, 0 failed` | 绿·退出 0·FAIL 清单空 |
| G3 | ast import 节点读数（HEAD 面） | **18** ＝ ANCHOR `cc342d7` 面同命令读数 **18**（当轮双算恒等·QA 基线值吻合） | 绿·看护零改码直证 |
| G4 | `git diff --name-only cc342d7..HEAD -- gateway/ config.json data/ logs/` | 输出空 | 绿 |
| G5 | 仓根非 example 文件数 | **10**（.gitignore/CHANGELOG/INSTALL/MANIFEST/README/bootstrap.py/requirements.txt/start-proxy.bat/start.bat/start.sh） | 绿·白名单不涨 |
| G6 | `git ls-files docs/` ＝ **5** ＝ 基线 5＋0（docs 枚走主理代写＝本席不动）；`data-defs/*.md` ＝ **1** | 见左 | 绿 |
| G7 | `grep -c '不 import'` 契约稿（drafts 位＝G7 面随 Y1 转正候主理） | 1（≥1） | 绿·负清单首条落文直读 |
| G8 | `python tests/selftest_watchdog.py` | `RESULT: 48 passed, 0 failed`·退出 0 | 绿·既有看护守卫不回归 |

灰度判据＝G1-G8 免真机全绿＝施工收口成立；无真机随窗腿（零代码改动零行为变化）。证伪条件核验＝G3/G4 恒等通过；G2 T4 绿＝零 import 契约不回归。

## 候裁处置单列（三枚·主理已裁照办）

1. 契约版本名＝`watch-guard/v0` → 已落契约稿标题（主位＋版本行）。
2. data-defs 注记＝独立件 `data-defs/guard-services-note.md` → 已立（写集第三枚）。
3. B5 日报进程化＝不入本票＝另立候裁 → 本票零预留写面（照登）。

## 纪律自证

- commit subject 带 `[TK-UNIGW-WATCH-20261213-1]`；一次 commit＝三枚写面＋回执；未 push（冻结归主理）。
- 禁动面零触碰：`gateway/**`（G3 恒等＋G4 空双直证）／`config.json`／`data/**`／`logs/**`／CHANGELOG／MANIFEST／designs／decisions／他票件／tests 其余七册（G8 只跑不改）；C2 仓零写（example 走占位不触真路径）。
- claim 登记表零引用＝投递前对账槽行不适用＝如实沿票 §五申报面。
- 临时工作物＝`.scratch/TK-UNIGW-WATCH-20261213-1/`（锚文件＋G8 输出）＝已自清。
- 本机 config.json（gitignore 在产面）＝只读引用未写；在产 `gate-comfy-split` 条目在册＝S-2 未产任何运维笔。

## 候办移交（非本席写域）

- 契约稿转正＝主理「docs/转正代写」通道：`.collab/drafts/watch-guard-contract.md` → `docs/watch-guard-contract.md`（G6 docs 计数＋1 与 G7 落位面随该笔兑现；本测试 T5 双候选钉在转正前后均绿＝时序免疫）。

（回执完·回流四型＝完成）
