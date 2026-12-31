# 施工票：data/ 语义分家——运行态迁出 data/ 到 .work/，本机支持数据归位 data/（维护）

> **修订记录（2026-12-25 订正轮）**：按审计件 `.collab/audits/QA审计-TK-MAINT-DATA-SEMANTIC-SPLIT-20261225-1-20261225.md` 闭合必补 B-1..B-4 与建议 B-5，原地订正不另起 v2。闭合落点：B-1 `REPO_ROOT` 两级上溯见票头三问①、§①-1、§② env.py 改法、§③-A3 缺省读回核、禁动面；B-2 三缓存统一改写见 §② 脚本职责③、§③-A1/A2；B-3 看门狗仅靠缺省回落见 §③-0 前置读数；B-4 脚本重建源空目录见 §② 脚本职责②、§③-A1；B-5 行号勘正见设计件 §1.1/§1.4（票面无对应错行号）。订正轮零施工；全部结论独立现读核对，与审计定谳无差异。
>
> **修订记录（2026-12-25 gauges 归位订正轮·用户裁定）**：用户最新裁定「我们之前探测过的各种权重的内存、显存数据就是应该放在 data 里面吧」——`facade_weight_gauges.json` 归位由 `.work/` 改为 `data/facade_weight_gauges.json`（与 `gateway_profile.json` 并列本机专属支持数据、不入 Git；`data/` 整体已 gitignore 无需新增行）。写域闭集新增 `split_gateway.py` 仅 `_gauges_path()` 一处落点改动（改指 `os.path.join(env.REPO_ROOT, "data", "facade_weight_gauges.json")`）＋两处注释订正；缺位零减项放行经路径单源自动跟随、不受影响。同步改写面：票头三问①、三域归属、path_globs、§①-1、§② 写域与脚本职责、§③-A1 gauges 处置判据、§③-A3 gauges 落点读回核、§③-A7、禁动面。B-1..B-5 与其余定谳逐字承接、零改动。

状态：**draft**（开票轮＝只写票面＋设计件；不动代码不动文件不动进程；租约候主理排程后经 B2 lease-issuer 实例化）

## 票头（登记区）

- 票 ID：`TK-MAINT-DATA-SEMANTIC-SPLIT-20261225-1`
- 票型：维护（数据面语义分家：运行态 work_dir 面从 `data/comfy-split-leg/` 迁至 `.work/comfy-split-leg/`，本机档案 `gateway_profile.json` 归位 `data/gateway_profile.json`）
- 起草席位／修票权席位：架构席 `data-semantic-split-arch`（开票实例·零施工）
- 开端读数：ANCHOR＝`fa7227b`（起草轮实跑 `git rev-parse --short HEAD`·2026-12-25）
- 设计件：`.collab/architect/设计-data语义分家-20261225.md`（§二 归位清单、§三 落点改法、§四 搬迁与在途兼容、§五 验收、§六 边界、§七 开放项——本票规格以设计件为真源，施工席按票施工，设计件与票面冲突时停手上报，禁现场裁量）
- 事实源：用户裁定（2026-12-25 派单在册：① `data/` 语义＝项目自身相对静态数据（本机算力资源/算力卡/权重资源消耗量等支持数据）；② 运行态迁 `.work/`；③ `gateway_profile.json` 迁入 `data/` 本机专属不入 Git）；起草轮现读复核（设计件 §一 逐条独立定谳）
- 前置票：无（独立票）。相关在册先例：`TK-MAINT-KEYGATE-20261222-1`（`collector_proxy.py:1296-1301` 退役标注在册·本票零复改）；`TK-MAINT-MMDMODELS-CENTRAL-20261222-1`（`.gitignore` 数据面先例）
- **拆分裁定：单票不拆**。理由：注入值改动、watchdog 读路径改动、文件搬迁、索引改写、tests 滚更共享同一停机窗口与同一验收面（A-1..A-7）；拆开则中间态「代码已指 .work/、文件未搬」或「文件已搬、索引未改写」任一态都会在生产面留失效缓存面/空表面。单票一次闭合，依赖序＝先码后搬、搬后改索引、最后重启验收（施工席顺序自定·验收格闭集为准）。
- 候裁点：**五枚开放项**（设计件 §七 O-1..O-5：gateway_keys 删除与否、RUNTIME_ENV 绝对路径随迁址滚更、data/ 顶层核心数据面后续票、profile 再编译写侧口径、plugin_agg_key_file 退役指针清理）——本票不含裁定，施工席零现场裁量、照 §② 规格执行，开放项裁定前按本票零触处理。
- 候处置完成条件：无。
- 止痛归因声明：本票修的是「运行态（635 MB 缓存/账本）堆积在语义应为静态支持数据的 `data/`，且注入硬编码使 `env.work_dir()` 缺省 `.work` 从未生效」——不是缓存清理问题（禁以「清缓存」代替搬迁）；验收以「落点读回＋对拍＋命中复核」为通过线，禁以「自测册全绿」单独判绿（须 §③ A-1..A-7 一并通过）。
- 三问可答字段（机制类·三答必填）：
  - ① 执行点问＝`plugin_declaration.py:111-117` `RUNTIME_ENV` 两值改写（`GATEWAY_WORK`→`.work/comfy-split-leg`、`GATEWAY_PROFILE`→`data/gateway_profile.json`）；`env.py` 立具名 `REPO_ROOT`（两级上溯）并把 `PROFILE_PATH` 缺省（:19-20）与 `work_dir()` 缺省（:103）改指仓根 `data/gateway_profile.json`／`.work`；`ledger_watchdog.py:813-815` 读 `GATEWAY_PROFILE` env＋缺省 `data/gateway_profile.json`；`split_gateway.py:1533` `_gauges_path()` 仅一处落点改指 `os.path.join(env.REPO_ROOT, "data", "facade_weight_gauges.json")`＋两处注释订正（订正轮用户裁定：权重内存/显存探测数据归 `data/`）；`.gitignore` 增 `.work/`；`.scratch/<票号>/` 一次性搬迁脚本执行整体移动＋三缓存 index 前缀改写＋源空目录重建＋gauges 在盘时移至 `data/`（缺位零动作）。
  - ② 状态持有问＝无新增进程内状态；落点单源 `env.work_dir()`／`env.PROFILE_PATH`（import 时冷读）＋watchdog mtime 守卫缓存（路径换绑自动失效）。搬迁后 `data/comfy-split-leg/` 空壳目录由脚本显式重建保留（判据见 §② 脚本职责②与 §③-A1）。
  - ③ 失效归属问＝索引前缀改写漏条 → 缓存 miss（自愈判缺重演，不报错）→ A-2/A-5 硬门拦；`GATEWAY_PROFILE` 读不到 → profile fail-open 空表（`_profile_refresh` last-good 保留／watchdog 空表）→ A-4 硬门拦；启动环境残留旧 env → setdefault 注入被压制 → A-3 读回硬门拦。
- 三域归属：插件代码域（`gateway/plugins/comfy_split/{plugin_declaration.py,env.py,split_gateway.py（仅 _gauges_path()）}`）＋网关内核代码域（`gateway/ledger_watchdog.py`）＋测试域（`tests/selftest_termdom_rename.py`、`tests/selftest_watchdog.py` 滚更）＋数据面搬迁（`data/comfy-split-leg/`→`.work/comfy-split-leg/`、`gateway_profile.json`→`data/gateway_profile.json`、`facade_weight_gauges.json`→`data/facade_weight_gauges.json` 若在盘）；零 docs 域、零宿主域、零 `config.json` 机面域、零 `gateway/plugins/comfy_split/*.yaml` 域。
- 威胁实例背书＝设计件 §1.1/§1.9：注入硬编码使 `.work` 缺省从未生效（运行态 872 MB 堆积在 data/）；缓存 index `keys` 绝对路径直验（`cond_cache_lookup` :3567-3569）使纯搬迁必致三缓存全 miss——索引改写是本票不可省的硬门。
- 产品闸状态＝主理人派单在场（2026-12-25 架构席任务·含用户三条方向裁定）；零对外报文新增（门面路由、鉴权面、宿主启停零改）。
- 产品符合性确认＝验收格全机械可判（§③ A-1..A-7）。
- 灰度判据＝见 §④（票内声明字段·机械比对·不得现场裁量）。
- 投递前对账槽行＝本票零引用 claim 登记表（claim-commitment-governance 技能 templates／claim-register.md）内主张（主张面全指设计件现读复核＋用户裁定）＝槽行义务不适用＝如实申报。
- 回执收口并笔：回执收口并笔。
- 放行登记落位：本票放行登记＝票面尾段 append＝不单落放行登记文件。
- path_globs：`gateway/plugins/comfy_split/plugin_declaration.py`、`gateway/plugins/comfy_split/env.py`、`gateway/plugins/comfy_split/split_gateway.py`（仅 `_gauges_path()` :1533 落点改动＋:1509 与 :1512-1514 两处注释订正，订正轮显式加进写域闭集）、`gateway/ledger_watchdog.py`、`.gitignore`、`tests/selftest_termdom_rename.py`、`tests/selftest_watchdog.py`、`.collab/tickets/**`、`.scratch/TK-MAINT-DATA-SEMANTIC-SPLIT-20261225-1/**`（租约段实例化字段·对齐 §② 写域；数据面搬迁为文件系统动作不入 path_globs——由搬迁脚本在停机窗口执行，租约段注记搬迁动作；禁超目：`gateway/plugins/comfy_split/split_gateway.py` 除 `_gauges_path()` 外全部函数/逻辑、`split_rules.py`／`condcache_purge_tool.py`／`cond_split.py`／`stage_timing.py`／`keyauth.py`／`profile.py`／`safety_lines.py` 消费面代码、`gateway/plugins/comfy_split/*.yaml`、`gateway/collector_proxy.py`、`gateway/plugin_bootstrap.py`、`gateway/paths.py`、`config.json`、`config.json.example`、`data/` 顶层文件（gauges 移位除外，见 §② 脚本职责）均不在目内）。

## ① 目标（需求面值全誊·裁定在册）

1. **运行态迁出**：`data/comfy-split-leg/` 整棵子树（三缓存＋facade_cache＋split_recipes＋全部账本/日志＋bench_out＋gateway_keys.json）迁至 `.work/comfy-split-leg/`；落点改由 `RUNTIME_ENV` 注入值驱动，`env.py` 缺省面立 `REPO_ROOT` 两级上溯后与注入值同指仓根 `.work`／`data/`（B-1：现读 `ROOT`＝`gateway/plugins/`，缺省实指 `gateway/plugins/.work`，非仓根）。
2. **本机档案归位**：`gateway_profile.json` 迁至 `data/gateway_profile.json`（本机专属、不入 Git；`data/` 整体 gitignore 保留），`GATEWAY_PROFILE` 注入与 watchdog 读路径同指新落点。**`facade_weight_gauges.json`（权重内存/显存探测数据·订正轮用户裁定）归位 `data/facade_weight_gauges.json`**，与 `gateway_profile.json` 并列本机专属支持数据、不入 Git；`_gauges_path()` 改指 `env.REPO_ROOT/data/`（§②）。
3. **索引兼容**：两缓存 index 的 `keys` 绝对路径前缀改写，搬迁前后缓存命中语义零变（设计件 §1.9）。
4. **零触面**：网关核心 `data/` 顶层运行态与密钥册、插件包内三 yaml、鉴权面、宿主启停、历史文档——本票零触（设计件 §六）。

## ② 规格（声明闭集＝本票唯一可写面·写域级）

### 写域（租约体例声明）

- `gateway/plugins/comfy_split/plugin_declaration.py`（仅 `RUNTIME_ENV` :111-117 段）：
  1. `"GATEWAY_WORK"` 改为 `"C:/Work/Projects/token-ledger-proxy/.work/comfy-split-leg"`（保留 `comfy-split-leg` 子段名）。
  2. `"GATEWAY_PROFILE"` 改为 `"C:/Work/Projects/token-ledger-proxy/data/gateway_profile.json"`。
  3. `COMFY_ROOT`（:112）与 `PYTHONUNBUFFERED`（:116）零改；段头注释 :106-110 补一行迁址登记（禁改写原注释）。**禁改 `plugin_declaration.json`**（契约申报件零触；RUNTIME_ENV 只在 .py）。
- `gateway/plugins/comfy_split/env.py`（缺省面，仅 :17-20 与 :103）：
  1. 新增 `REPO_ROOT = os.path.dirname(ROOT)`（:17-18 `HERE`/`ROOT` 定义后立具名常量；`ROOT` 实义＝`gateway/plugins/`，上溯一级即仓根；`HERE`/`ROOT` 旧定义与注释零改）。`PROFILE_PATH` 缺省改为 `os.path.join(REPO_ROOT, "data", "gateway_profile.json")`（与新注入值同指；`GATEWAY_PROFILE` env 优先形制保留）。
  2. `work_dir()` :103 缺省改为 `os.path.join(REPO_ROOT, ".work")`（函数体其余零改）；`bin_dir()` :108-111、`TIERS_PATH`/`SAFETY_LINES_PATH`/`WEIGHTS_PATH`（:24-36，HERE 现成件）与其余路径函数零改。
- `gateway/ledger_watchdog.py`（仅 `split_profile_face` :796-815 段）：
  1. `prof_path` 改为 `os.environ.get("GATEWAY_PROFILE")` 优先，缺失/空串时回落 `os.path.join(os.path.dirname(os.path.abspath(cfg)), "data", "gateway_profile.json")`（config 锚定形制保留；**禁 import gateway 插件模块**，零 gateway import 律）。
  2. 注释 :799 `Reads data/comfy-split-leg/gateway_profile.json` 订正为 `Reads data/gateway_profile.json`；mtime 守卫缓存（:816-822）与 fail-open 空表语义零改。
- `gateway/plugins/comfy_split/split_gateway.py`（订正轮显式加进写域闭集，**仅三处**，设计件 §3.5）：
  1. `_gauges_path()` :1532-1533 改为 `return os.path.join(env.REPO_ROOT, "data", "facade_weight_gauges.json")`（与 `env.py` `REPO_ROOT` 两级上溯同源；禁自算 `__file__` 上溯、禁 `dirname(ROOT)` 单级错位、禁经 `env.work_dir()`）。
  2. 段头注释 :1509 与 :1512-1514 中 `env.work_dir()` 面＝`.work/` 域表述订正为 `data/` 本机专属支持数据表述；其余注释与全部函数体（`_gauges_load`/`_gauges_shape_ok`/`_gauges_footprint_for`/`_weight_gauge_register`/`_gauge_sample`）零改。缺位零减项放行经路径单源自动跟随（设计件 §3.5 逐行核对）。
- `.gitignore`：`data/`（:5）后增一行 `.work/`（注释说明运行态域·禁改 `data/` 行）。
- `tests/selftest_termdom_rename.py`（仅 G-V5-b 段 :3916-3926）：
  1. `meter` 路径由 `os.path.join(ROOT, "data", "comfy-split-leg", "facade_task_metering.jsonl")` 改为 `os.path.join(ROOT, ".work", "comfy-split-leg", "facade_task_metering.jsonl")`；断言语义（三枚 prompt_id 只读点名在场）零变。**施工前须确认 metering 账已搬至 `.work/`**（验收 A-1 先行）。
- `tests/selftest_watchdog.py`（仅夹具段 :864-870）：
  1. `prof_dir` 由 `os.path.join(tmp, "data", "comfy-split-leg")` 改为 `os.path.join(tmp, "data")`，`prof_path` 直指 `tmp/data/gateway_profile.json`（按 §② watchdog 新缺省形制；断言语义零变）。
- `.scratch/TK-MAINT-DATA-SEMANTIC-SPLIT-20261225-1/`（临时工作物·dev-discipline 8 落位）：一次性搬迁脚本（禁落 `tools/`）＋搬迁前后对拍报告。脚本职责闭集：
  1. 前置检查：8080/看门狗进程未运行（检查失败停手）；源树 `data/comfy-split-leg/` 存在、目标 `.work/comfy-split-leg/` 不存在（已存在停手上报，禁覆盖）；reflatent 空断言——`cache/reflatent_cache/` 非空且无 `index.json`（落盘件在位、索引缺位）→ 停手上报，禁猜建索引；gauges 现存态核——`data/comfy-split-leg/facade_weight_gauges.json` 在盘则登记待移位、缺位则登记零动作（订正轮）。
  2. 整体移动 `data/comfy-split-leg/` → `.work/comfy-split-leg/`（相对结构与文件内容逐字节保全、mtime 保全）；`gateway_profile.json` 单独移至 `data/gateway_profile.json`（禁两处副本）；**`facade_weight_gauges.json` 若在盘，单独移至 `data/facade_weight_gauges.json` 而非 `.work/`，缺位则零动作并明示**（订正轮用户裁定）；移动后**显式重建源空目录 `data/comfy-split-leg/`**（整目录 `/MOVE` 后源不存在，重建空壳使 §③-A1 判据成立）。
  3. 索引改写（三缓存统一）：`cache/{cond_cache,ditout_cache,reflatent_cache}/index.json`（有 index 者）的 `entries[*].keys[*]` 绝对路径前缀 `…/data/comfy-split-leg` → `…/.work/comfy-split-leg`（仅 `keys` 值；`entries` 键、`bytes`/`ts`/`sig`/`__v__` 零改；无 index 则跳过）。
  4. 对拍报告落 `.scratch/<票号>/`：搬迁前后文件数、总字节数、各 index entries 数、`split_recipes/` 配方数、`facade_task_metering.jsonl` 字节数；改写前后 index 键集合与元字段逐条相等读数；源空目录存在且文件数＝0 的读数；**gauges 处置行**＝缺位零动作具名登记，或移位前后字节数相等读数。**禁删源残留**：移动后源树仍有文件 → 停手上报。
- `.collab/tickets/`（本票票面）、`.collab/architect/`（设计件·已落）。

### 禁动面（白纸·施工席越界即停手上报）

- `gateway/plugins/comfy_split/{split_gateway.py（除 `_gauges_path()` :1533＋:1509/:1512-1514 两处注释订正外全部）, split_rules.py, cond_split.py, stage_timing.py, condcache_purge_tool.py, keyauth.py, profile.py, safety_lines.py}`：消费面代码零改（`env.work_dir()` 单源原则，设计件 §3.1；`split_gateway.py` 订正轮例外仅 §② 列明的三处）。
- `gateway/plugins/comfy_split/{gateway_safety_lines.yaml, gateway_tiers.yaml, mmd_weights.yaml, gateway_keys.example.json, plugin_declaration.json}`：零改。
- `gateway/{collector_proxy.py, plugin_bootstrap.py, paths.py}`：零改（注入时机 setdefault 形制与零 gateway import 律零触）。
- `config.json`、`config.json.example`：零改（`plugin_agg_key_file` 退役指针零触，设计件 §七 O-5）。
- `data/` 顶层全部文件：`auth-keys.json`、`direct-keys.json`、`key-snapshot.json`、`requests-*.jsonl`、`rejects-*.jsonl`、`gate-events-*.jsonl`、`daily-report.log`、`ledger-seq.json`、`ledger-service.log`：零触、零搬、零改。
- `gateway_keys.json` 内容、`gateway_profile.json` 内容：只搬落点，禁改内容（指纹 `268f753a…` 等字段零变）；`facade_weight_gauges.json`（若在盘）只搬落点至 `data/`，禁改内容。
- 宿主启停（1101/2001/3001）、GPU 载荷、8080 鉴权面：零触。
- `.collab/`/`.scratch/` 历史件：零改；`plugin_declaration.json` 格式化脏面：禁连带提交（`git checkout -- gateway/plugins/comfy_split/plugin_declaration.json` 或提交时排除，施工席自选其一并在回流件具名）。

## ③ 验收标准（机械可执行·全格闭集·禁现场裁量）

### §③-0 前置与回滚预声明

- 前置读数：搬迁前在飞 job 计数＝0；8080 与看门狗进程已停；启动环境无残留旧 `GATEWAY_WORK`/`GATEWAY_PROFILE`（`echo %GATEWAY_WORK%` 读回空/不存在）；看门狗进程 env 无残留旧 `GATEWAY_PROFILE`（B-3：启动脚本无注入依赖，缺省回落为唯一依赖路径，残留旧 env 须先清）。
- 回滚预案（验收失败时执行，禁临场发明）：停 8080 与看门狗 → `RUNTIME_ENV` 两值改回 `data/comfy-split-leg` 形制、`env.py` 缺省改回 `ROOT` 形制（`REPO_ROOT` 定义可保留、缺省常量改回）、watchdog 缺省改回 `data/comfy-split-leg/gateway_profile.json` → `.work/comfy-split-leg/` 移回 `data/comfy-split-leg/`、各 index 前缀改回 `data/comfy-split-leg` → 重启 → A-3/A-4 复验。

### §③-A1 搬迁对拍（施工席落报告、QA 独立复算）

搬迁前后逐项相等：文件数（源 171 枚基线以施工前现读为准）、总字节数、`cache/cond_cache/index.json` entries 数（17）、`cache/ditout_cache/index.json` entries 数（64）、`split_recipes/` 配方数（27）、`facade_task_metering.jsonl` 字节数（16,247,556）。`data/gateway_profile.json` 字节数与搬前 `data/comfy-split-leg/gateway_profile.json`（10,766 B）相等；源 `data/comfy-split-leg/` 目录存在且文件数＝0（脚本显式重建空壳，B-4）。**gauges 处置判据（订正轮）**：现存缺位时脚本零动作且对拍报告具名登记「gauges 现存缺位、零动作」；若 gauges 实际在盘，移位前后字节数相等且 `data/facade_weight_gauges.json` 在位、`.work/comfy-split-leg/facade_weight_gauges.json` 不存在（禁误搬 `.work/`）。

### §③-A2 索引改写对拍

三缓存统一：改写后各 index（cond/ditout 现读在位，reflatent 若有 index 则同格）的 `entries` 键集合与改写前相等；`keys` 值全部以 `C:/Work/Projects/token-ledger-proxy/.work/comfy-split-leg` 前缀；逐 `keys` 值 `os.path.isfile` 全中；`bytes`/`ts`/`sig`/`__v__` 字段逐条相等。reflatent 无 index 时断言「落盘件数＝0 且无 index」（空断言在位，B-2）。

### §③-A3 重启后落点读回（进程实际值，非注入源）

8080 重启后读回进程环境：`GATEWAY_WORK`＝`C:/Work/Projects/token-ledger-proxy/.work/comfy-split-leg`、`GATEWAY_PROFILE`＝`C:/Work/Projects/token-ledger-proxy/data/gateway_profile.json`；`env.work_dir()` 实测值读回（直启 `python gateway/plugins/comfy_split/env.py` 输出 `work_dir` 行或门面日志）。启动环境残留旧 env 时本格必红——禁以 `RUNTIME_ENV` 字面判绿。**缺省读回核（B-1）**：未设 `GATEWAY_WORK`/`GATEWAY_PROFILE` 时直启 `env.py`，`work_dir()` 应读回仓根 `.work`、`PROFILE_PATH` 应指仓根 `data/gateway_profile.json`（`REPO_ROOT` 两级上溯生效；读回 `gateway/plugins/.work` 或 `gateway/plugins/gateway_profile.json` 即判红）。**gauges 落点读回核（订正轮）**：直启 `python -c "import env, split_gateway; print(split_gateway._gauges_path())"`（或同等只读读回）应读回仓根 `data/facade_weight_gauges.json`（`env.REPO_ROOT` 两级上溯生效；读回 `gateway/plugins/.work/facade_weight_gauges.json` 或 `.work/comfy-split-leg/facade_weight_gauges.json` 即判红）；现存缺位时 `_gauges_load()` 返回 `{}` 且无异常（零减项放行自证）。

### §③-A4 看门狗读 profile 命中

看门狗重启后 `split_profile_face()` 返回非空表（hosts→port 映射在位）；或启动日志无 profile 缺位归因行。夹具自测 `selftest_watchdog.py` 滚更后全绿。

### §③-A5 三缓存根落点读回＋命中复核

`split_gateway` 模块常量 `CONDCACHE_ROOT`/`DITOUT_ROOT`/`REFLATENT_ROOT` 读回 `.work/comfy-split-leg/cache/{cond_cache,ditout_cache,reflatent_cache}`；cond 命中复核：搬迁前已在册指纹的一次请求在搬迁后命中（限一次提交；命中失败则 A-2 复查，禁以「miss 后重演」判绿）。

### §③-A6 自测册全绿

`tests/selftest_comfy_split_parity.py`、`tests/selftest_termdom_rename.py`（滚更后）、`tests/selftest_watchdog.py`（滚更后）、`tests/selftest_condcache_purge_tool.py` 全绿；`git diff` 波及面复跑零红。

### §③-A7 零触面核验

`git diff --stat` 仅含：`gateway/plugins/comfy_split/plugin_declaration.py`、`gateway/plugins/comfy_split/env.py`、`gateway/plugins/comfy_split/split_gateway.py`（仅 `_gauges_path()` :1533 落点改动＋:1509/:1512-1514 两处注释订正）、`gateway/ledger_watchdog.py`、`.gitignore`、`tests/selftest_termdom_rename.py`、`tests/selftest_watchdog.py`（另 `plugin_declaration.json` 脏面已排除）。`data/` 顶层文件 mtime/字节零变（gauges 移位除外——若在盘则移位前后字节相等读数在位）；三 yaml 零变；`.collab/`/`.scratch/` 历史件零改；`gateway_keys.json` 内容与 `gateway_profile.json` 内容（指纹等字段）零变；`split_gateway.py` 函数外逻辑零改。

## ④ 灰度判据（票内声明字段·机械比对·不得现场裁量）

本票无灰度放量（数据面整体切换、停机窗口单次闭合）。判据声明：**验收格 A-1..A-7 全绿为唯一放行判据**；任一格红 → 执行 §③-0 回滚预案，禁「部分通过」放行、禁现场裁量豁免。决策包装配时以本 §④ 声明字段为真源（无声明则 `decision-pack.py` 拒出）。

## ⑤ 停机窗口与进程纪律

- 施工须排停机窗口：8080 停 → 搬迁 → 重启 8080；看门狗停 → 搬迁 → 重启看门狗。宿主（1101/2001/3001）零启停。
- 搬迁脚本前置检查未过即停手上报，禁手工挑拣移动/删除。
- 施工席零提交生成任务、零发请求验证（A-5 命中复核限一次提交，须经主理人排程确认后执行）。

## ⑥ 挂账项（本票不含·另立）

- 设计件 §七 O-1..O-5：`gateway_keys.json` 删除与否、RUNTIME_ENV 绝对路径随迁址滚更、`data/` 顶层核心数据面后续迁移票、`gateway_profile.json` 再编译写侧口径、`plugin_agg_key_file` 退役指针清理——均另裁、另票，本票零触。
- `data/comfy-split-leg/` 空壳目录清理：下一维护窗口另挂账（脚本重建空壳、禁静默删除，设计件 §4.3）。

## ⑦ 放行登记（票面尾段 append）

（开票轮空白·施工完工后 append 放行登记行）
