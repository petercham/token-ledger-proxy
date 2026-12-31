# 施工票：comfy_gateway.py 文件名治理（维护·功能变更）

状态：**draft**（开票轮＝只写票面；不动代码不动租约不动账本；租约候主理排程后经 B2 lease-issuer 实例化）

## 票头（登记区）

- 票 ID：`TK-MAINT-COMFY-GATEWAY-RENAME-20261224-1`
- 票型：维护·功能变更（轻量工作分支）
- 起草席位／修票权席位：架构席（补目实例·零施工）
- 开端读数：ANCHOR＝`025f4ce`（起草轮实跑 `git rev-parse --short HEAD`·2026-12-24）
- 前置票：`TK-MAINT-HOST-NAME-TERMINOLOGY-20261224-1`（术语治理，链条序 4；本票排程见 §状态机注——命名治理同窗评估）
- 候裁点：零枚（新名 `split_gateway.py` 为架构席评估裁定并给出理由，见 §②-1；新名避开与网关本体 `gateway/collector_proxy.py` 混淆）
- 设计件真源＝`.collab/architect/设计-三刀任务链-20261224.md` §1.2、§2.1（本票为链条补目新增票；四字段与现读引用面清单对应：①↔活引用面、②↔改名形制、③↔验收 grep 钉、④↔§2.2 原子改名形制、⑤↔历史文档零触）
- 裁定来源：用户命名治理裁定（主理人转达·不得重新征询）——`gateway/plugins/comfy_split/comfy_gateway.py`（7280 行）是分段插件，不是网关本体（网关本体 `gateway/collector_proxy.py`）；文件名含 `gateway` 字面＝术语漂移，须改名
- 回执收口并笔：回执收口并笔
- 放行登记落位：本票放行登记＝票面尾段 append＝不单落放行登记文件
- 三问可答字段（机制类·三答必填）：
  - ① 执行点问＝**纯文件名改名**＝`git mv` `comfy_gateway.py`→`split_gateway.py`，文件内容零改（除文件头 docstring 首行文件名字面与自引用注释随动）；import 语句与路径字面全仓滚更；零新机制；
  - ② 状态持有问＝**零新盘上状态面**＝模块名随文件改（`plugins.comfy_split.split_gateway`／`import split_gateway`）；`__pycache__` 旧字节码随换码装载自然退场；`git mv` 保历史（`git log --follow` 可达）；
  - ③ 失效归属问＝失效方向为「改名未滚全引用时的 ImportError / SRC 读取 FileNotFound」——fail-soft 形制下 `plugin_bootstrap` 装载腿 catch 后返回 None（门零注册、内核主链零中断），非「误杀正常请求」；但验收 grep 钉（旧名活代码面计数＝0）与 parity P0/P1/P3 钉机械闭合。
- 三域归属：插件代码域（`gateway/plugins/comfy_split/`）＋内核装载腿（`gateway/plugin_bootstrap.py`）＋测试域（`tests/` 册滚更）；零契约域零宿主域零申报行为面
- 威胁实例背书＝术语漂移实证：文件名 `comfy_gateway.py` 与网关本体 `gateway/collector_proxy.py` 共用 `gateway` 字面，运维与 QA 按文件名无法区分「插件运行时」与「网关本体」；`plugin_declaration.py:101` 注释「插件运行时（comfy_gateway start_runtime）」与 `registry_face.py:4`「comfy_gateway 提交面」同形误导
- 产品闸状态＝用户 L0 直拍（文件名治理）＝产品闸在场；零对外报文新增（模块名/文件名非对外面值，路由与行为零变）
- 产品符合性确认＝验收格全机械可判（③ 判据皆 grep 计数＋自测复跑）；关键例子＝见 §③ 验收①②④
- 灰度判据＝见 §④（票内声明字段·机械比对·不得现场裁量）
- 投递前对账槽行＝本票零引用 claim 登记表内主张（主张面全指本仓现码现读＋起草轮实跑读数）＝槽行义务不适用＝如实申报沿先例

## ① 目标（需求面值全誊·裁定在册）

`gateway/plugins/comfy_split/comfy_gateway.py` 改名为 `split_gateway.py`：文件名字面 `gateway` 退出插件面，段别词汇 `split`（分段插件）成为文件名主体，与网关本体 `gateway/collector_proxy.py` 区分。**只改活代码面**：import 语句、路径字面、PINNED 钉、注释引用全仓滚更；历史文档 `.collab/` 与 `.scratch/` 零触（历史笔录保留旧名字面，不作验收对象）；`MANIFEST.md`／`CHANGELOG.md`／`docs/` 历史记载零触。

### 1.1 活引用面全量清单（起草轮现读穷举）

| # | 引用面 | 现读锚点 | 改名处置 |
|---|---|---|---|
| R-1 | 内核装载腿（唯一生产装载点） | `gateway/plugin_bootstrap.py:185` `import plugins.comfy_split.comfy_gateway as _plugin_runtime` | 改 `plugins.comfy_split.split_gateway`（同提交，见 §②-2） |
| R-2 | parity 钉册 P0/P1/P3 | `tests/selftest_comfy_split_parity.py:644` PINNED 键 `"comfy_gateway.py"`；:803-810 P3c/P3d `import comfy_gateway`／`[py, "-B", "comfy_gateway.py", "-h"]`；:680 `SIBLING_LEAVES` 由 PINNED 键派生 | PINNED 键改名、钉值重算（内容零改则 blob 不变——见 §②-3 分级）、P3c/P3d 字面改名 |
| R-3 | tests 十四册 import/读面 | `selftest_bridgecid_gateface.py:78,84`、`selftest_extenum_passthru.py:86,90`、`selftest_facade_route_arm.py:65,83`、`selftest_p5gate_samecard.py:119,369,483`、`selftest_preview_bridge.py:87,90`、`selftest_registry_consume.py:196,801`、`selftest_switchctrl.py:89`、`selftest_taskerr.py:109,271,517,562`、`selftest_termdom_rename.py:144,682,729,800,807,1627,1656,2396,2455,3091,3218,3791`、`selftest_viewstat_passthru.py:58,177`、`selftest_wsequiv_passthru.py:112,116` | `import comfy_gateway as cg` → `import split_gateway as cg`（别名 `cg` 保留，行为面零变）；`open(os.path.join(PKG, "comfy_gateway.py"))` → `split_gateway.py`；头注/注释字面随动 |
| R-4 | consume_legs 白名单＋段哈希 | `tests/selftest_consume_legs.py:801-802` 静态 import 白名单 `"plugins.comfy_split.comfy_gateway"`；:862-863 C9 `h_prompt` 段哈希路径 `comfy_gateway.py` | 白名单改名；C9 路径改名（段哈希本体零变） |
| R-5 | llm_probe 白名单 | `tests/selftest_llm_probe.py:334` `plugins.comfy_split.comfy_gateway` | 改名（同 R-4 白名单形制） |
| R-6 | 插件内兄弟叶注释引用 | `plugin_declaration.py:101`、`plugin_declaration.py:652`、`plugin_declaration.py:719`、`registry_face.py:4`、`condcache_purge_tool.py:6,22,38`（含行号锚 `:2921`） | 注释字面改名；`condcache_purge_tool.py` 的行号锚 `:2921` 以施工时现读为准（内容零改则行号恒等，滚更时复核） |
| R-7 | 插件内自引用 | `comfy_gateway.py:2` docstring 首行 `comfy_gateway.py - the standing ComfyUI split gateway`；:5128 注释 `in comfy_gateway.py` | 改新名（docstring 首行与自引用注释随动——此改动使 blob 变化，见 §②-3） |
| R-8 | 申报面字面 | `plugin_declaration.json:56` `laws` 字段内 `comfy_gateway.py :604-635 头注词汇登记面`；`plugin_declaration.json:3` `plugin_id: comfy-split-gateway` | `:56` 字面改名（申报节内容改动使 `plugin_declaration.json` blob 变化）；`plugin_id` 保留（插件身份标识，非文件名，另裁） |
| R-9 | config.json | `config.json:190` `laws` 字段内 `comfy_gateway.py :604-635 头注词汇登记面` | 字面改名（`config.json` 是仓根配置件，改名使 blob 变化；行号锚 `:604-635` 内容零改则恒等） |
| R-10 | safety_lines 代码锚 | `gateway/plugins/comfy_split/gateway_safety_lines.yaml:113` `file: gateway/comfy_gateway.py` | 改 `gateway/split_gateway.py`（代码锚路径字面；锚 `section: null` 零动） |
| R-11 | keys 模板用法 | `gateway/plugins/comfy_split/gateway_keys.example.json:2` `_usage` 内 `python gateway/plugins/comfy_split/comfy_gateway.py --fp <key>` | 改新名路径（`--fp` 工具入口 `main()` :7197-7199 零动） |
| R-12 | 内核侧注释引用 | `gateway/collector_proxy.py:1340`、`gateway/collector_proxy.py:1482`、`gateway/ledger_watchdog.py:768` | 注释字面改名（内核代码零行为改动） |
| R-13 | 历史文档（零触） | `.collab/`（设计/票/证据）、`.scratch/`（夹具与 priorred 副本）、`MANIFEST.md`、`CHANGELOG.md`、`docs/`、`data-defs/`、`README.md`、`INSTALL.md` | **零触**——历史笔录保留旧名，验收 grep 钉以活代码面为射程（§③ 验收①），历史面保留计数不作验收对象 |

### 1.2 非引用面（零触白纸）

- `gateway_tiers.yaml:19,46` 的 `start_comfy_gateway.bat` 是旧仓 `comfy-split-gateway` 的运维启动脚本名（`cwd: C:/Work/Projects/comfy-split-gateway`），非本仓文件——零触（另仓运维面）。
- `plugin_id: comfy-split-gateway`（`plugin_declaration.json:3`）与 `data/comfy-split-leg/` 目录名、`GATEWAY_WORK` 路径——插件身份/数据面命名，另裁（本票不改）。
- 兄弟叶 `cond_split.py`／`split_rules.py`／`split_graphs.py`／`stage_timing.py` 等文件零动。

## ② 规格（声明闭集＝本票唯一可写面·写域级）

### ②-1 新名评估定案：`split_gateway.py`

- **定案**：`split_gateway.py`。理由：①段别词汇 `split`（分段）是本插件的业务身份（`split_rules`／`split_graphs`／`cond_split` 兄弟叶同族），文件名主体落在业务而非载体；②保留 `gateway` 后缀是刻意的过渡形制——本文件仍是「ComfyUI 分段插件的运行时门面」（对外扮演 ComfyUI 的 HTTP 面、WS 桥、虚拟门），`split_gateway` 读作「分段网关插件」，与网关本体 `collector_proxy`（内核代理）在语义上可区分（本体是代理、插件是分段门面）；③避开 `segment_plugin.py`——`segment` 在本仓词汇表中已用于「段」语义（`latent_segment_info`／`segment` 段身份面值），`segment_plugin` 读作「段插件」与段身份面值混淆；`split_gateway` 与既有 `comfy_split` 包名同族（`comfy_split` → `split_gateway` 词序倒置即成新名，滚更直觉强）。
- **文件头 docstring 首行**：`"""comfy_gateway.py - the standing ComfyUI split gateway (rev17c).` → `"""split_gateway.py - the standing ComfyUI split gateway (rev17c).`（其余 docstring 零动）。

### ②-2 `git mv` 与 import/路径字面滚更

- **改名形制**：`git mv gateway/plugins/comfy_split/comfy_gateway.py gateway/plugins/comfy_split/split_gateway.py`（保历史，`git log --follow` 可达）；**同提交**完成 R-1 装载腿与 R-2～R-12 全部活引用滚更——分窗改名会让装载腿 ImportError（fail-soft 兜底下门零注册，但这是失效方向非灰度姿势）。
- **import 滚更**：`plugin_bootstrap.py:185`、`tests/` 十四册 `import comfy_gateway as cg` → `import split_gateway as cg`（别名 `cg` 保留）；`consume_legs.py:801-802`／`llm_probe.py:334` 白名单字面改名；`parity` P3c `import comfy_gateway` → `import split_gateway`、P3d `[py, "-B", "comfy_gateway.py", "-h"]` → `split_gateway.py`。
- **路径字面滚更**：`tests/` 各册 `open(os.path.join(PKG, "comfy_gateway.py"))` → `split_gateway.py`；`consume_legs.py:862-863` C9 路径；`gateway_safety_lines.yaml:113` `file: gateway/comfy_gateway.py` → `gateway/split_gateway.py`；`gateway_keys.example.json:2` 命令路径；`config.json:190`／`plugin_declaration.json:56` `laws` 字段字面。
- **注释字面滚更**：R-6／R-12 注释引用改新名；`condcache_purge_tool.py` 行号锚 `:2921` 以施工时现读复核（内容零改则恒等，漂移即停手上报）。
- **禁动面（本文件内）**：`split_gateway.py`（原 `comfy_gateway.py`）除文件头 docstring 首行与 :5128 自引用注释外，**文件内容零改**（函数体、行号、行为零变）。

### ②-3 PINNED 钉波及分级（哪些随改名波及、哪些只随内容变）

- **只随改名波及（内容零变、钉值恒等）**：`tests/selftest_comfy_split_parity.py` PINNED 键 `"comfy_gateway.py"` → `"split_gateway.py"`，钉值 `6b3c14b9...` **仅在内容零改前提下恒等**——但 R-7 强制 docstring 首行与 :5128 自引用注释改动，内容必变，故钉值须重算（见下）。`SIBLING_LEAVES` 由 PINNED 键派生（:680），键改名自动适配，P2 import 闭包零动。
- **随内容变（须重算）**：PINNED `"split_gateway.py"` 钉值＝改名后文件 `git hash-object` 口径现算（raw/CRLF 双态并收，沿 parity P1 形制）；`plugin_declaration.json`（:56 字面改动）PINNED 钉值重算；`config.json` 无 PINNED 钉（仓根配置件，零动钉）；`tests/selftest_termdom_rename.py` 若含 blob 钉随重算（施工席 grep 复核）。
- **随行号锚波及**：`condcache_purge_tool.py` 注释行号锚 `:2921`（内容零改则恒等）、`collector_proxy.py:1482` 注释行号锚 `:2721/:2814`（内容零改则恒等）——施工席现读复核，漂移即停手上报，禁顺手改行号。
- **P0 目录闭集**：`p0_dir_closure`（:720-729）`present == exp` 闭集判定——PINNED 键改名后 `expected_now()` 自动含新名、排除旧名；改名提交后 `present` 与 `exp` 恒等。`STAGE`（:675）与 `BLADE_ORDER` 零动。

### ②-4 `plugin_id` 与目录名（保留）

- `plugin_declaration.json:3` `plugin_id: comfy-split-gateway` 与 `data/comfy-split-leg/` 目录名保留（插件身份/数据面命名，另裁）；本票不改。

### ②-5 禁动面（全票）

- `.collab/`、`.scratch/`、`MANIFEST.md`、`CHANGELOG.md`、`docs/`、`data-defs/`、`README.md`、`INSTALL.md` 历史记载零触；`gateway_tiers.yaml` 的 `start_comfy_gateway.bat` 旧仓脚本名零触；`gateway/plugins/comfy_split/` 兄弟叶零动；宿主 ComfyUI 实例零触。

## ③ 验收标准（全部机械可判·QA 独立跑·逐条可独立验证）

- **验收①（旧名活代码面计数＝0）**＝`grep -rn 'comfy_gateway' gateway/ tests/ config.json` 计数＝0（`gateway/` 含 `plugin_bootstrap.py`／`collector_proxy.py`／`ledger_watchdog.py`／`plugins/comfy_split/` 全部活代码；`tests/` 十四册；`config.json` 仓根件）；历史面（`.collab/`／`.scratch/`／`MANIFEST.md`／`CHANGELOG.md`／`docs/`／`data-defs/`）保留计数**不作验收对象**，回执登记保留计数即可。
- **验收②（新名在位钉）**＝`ls gateway/plugins/comfy_split/split_gateway.py` 存在、`comfy_gateway.py` 不存在；`grep -n 'import plugins.comfy_split.split_gateway' gateway/plugin_bootstrap.py` 计数＝1；`grep -rn 'import split_gateway as cg' tests/` 计数≥10；`grep -n '"split_gateway.py"' tests/selftest_comfy_split_parity.py` 计数≥1。
- **验收③（git 历史保全钉）**＝`git log --follow --oneline -- gateway/plugins/comfy_split/split_gateway.py` 可达改名前历史（`git log --follow` 输出含改名前提交）；`git status --porcelain` 显示 `R`（rename）而非 `D`＋`A`。
- **验收④（PINNED 钉重算钉）**＝`python tests/selftest_comfy_split_parity.py` 独立复跑全绿（P0 目录闭集 `present == exp`、P1 `"split_gateway.py"` 钉值与改名后 `git hash-object` 现算恒等、P3c `import split_gateway` 与 P3d `split_gateway.py -h` exit 0）；`git diff tests/selftest_comfy_split_parity.py` 仅 PINNED 键改名＋钉值重算＋P3c/P3d 字面改动（无结构改动）。
- **验收⑤（装载腿白名单钉）**＝`python tests/selftest_consume_legs.py` 与 `python tests/selftest_llm_probe.py` 独立复跑全绿（C7 静态 import 白名单含 `plugins.comfy_split.split_gateway`、C9 `h_prompt` 段哈希恒等）；`grep -n 'plugins.comfy_split.comfy_gateway' tests/` 计数＝0。
- **验收⑥（行为零变钉）**＝`git diff --stat` 仅 `gateway/plugins/comfy_split/split_gateway.py`（rename）／`gateway/plugin_bootstrap.py`／`gateway/collector_proxy.py`／`gateway/ledger_watchdog.py`／`gateway/plugins/comfy_split/plugin_declaration.py`／`gateway/plugins/comfy_split/plugin_declaration.json`／`gateway/plugins/comfy_split/registry_face.py`／`gateway/plugins/comfy_split/condcache_purge_tool.py`／`gateway/plugins/comfy_split/gateway_safety_lines.yaml`／`gateway/plugins/comfy_split/gateway_keys.example.json`／`config.json`／`tests/*`；`split_gateway.py` 内容 `git diff` 仅文件头 docstring 首行与 :5128 自引用注释两处（其余行零 diff）。
- **验收⑦（自测全绿）**＝`python tests/selftest_bridgecid_gateface.py`、`python tests/selftest_extenum_passthru.py`、`python tests/selftest_facade_route_arm.py`、`python tests/selftest_p5gate_samecard.py`、`python tests/selftest_preview_bridge.py`、`python tests/selftest_registry_consume.py`、`python tests/selftest_switchctrl.py`、`python tests/selftest_taskerr.py`、`python tests/selftest_termdom_rename.py`、`python tests/selftest_viewstat_passthru.py`、`python tests/selftest_wsequiv_passthru.py` 独立复跑全绿。
- **D-7 现网零扰动（QA 验收当拍现读）**＝watchdog pid 恒等＋五业务端口 pid 恒等＋`nvidia-smi --query-compute-apps` 只 query 子命令零写参（换码装载＝四段部署另闸＝本票只落声明不现效）。
- **G-4 硬门**＝全程零真网进程操作＝零 taskkill／零杀 pid／零启现网 bat／零重启宿主。

## ④ 灰度判据（票内声明字段·机械比对·不得现场裁量）

- 灰度形式＝**单提交原子改名**：`git mv` 与全部活引用滚更同提交落盘，换码装载后装载腿按新名 import；判据＝验收①②④⑤⑥机械读数全过。
- **回滚触发项**：验收②（新名在位）与验收④（parity 全绿）任一不符＝整票 `git revert` 回滚（无数据迁移，rename 回滚后 import 与钉值同时恢复）。

## ⑤ 边界约束

1. **射程闭集**＝文件改名 `comfy_gateway.py`→`split_gateway.py`＋活代码面 import/路径/注释字面滚更＋PINNED 钉重算；文件内容除文件头 docstring 首行与 :5128 自引用注释外零改；
2. **历史文档零触**：`.collab/`、`.scratch/`、`MANIFEST.md`、`CHANGELOG.md`、`docs/`、`data-defs/` 历史记载保留旧名，不作验收对象；
3. **身份面零触**：`plugin_id: comfy-split-gateway`、`data/comfy-split-leg/` 目录名、`start_comfy_gateway.bat` 旧仓脚本名保留，另裁；
4. **写域闭集**：`gateway/plugins/comfy_split/split_gateway.py`（rename 自 `comfy_gateway.py`）、`gateway/plugin_bootstrap.py`、`gateway/collector_proxy.py`、`gateway/ledger_watchdog.py`、`gateway/plugins/comfy_split/plugin_declaration.py`、`gateway/plugins/comfy_split/plugin_declaration.json`、`gateway/plugins/comfy_split/registry_face.py`、`gateway/plugins/comfy_split/condcache_purge_tool.py`、`gateway/plugins/comfy_split/gateway_safety_lines.yaml`、`gateway/plugins/comfy_split/gateway_keys.example.json`、`config.json`、`tests/`（R-3／R-4／R-5 册）；写域外零文件；
5. **零现网操作**：G-4 硬门全程在岗，换码装载走四段部署另闸，本票施工不现效；
6. **前置件只读承继**：链条设计与既有票零改动；本票施工中现读发现行号锚点（`:2921`／`:2721`／`:2814`）漂移须停手上报，禁自行改写锚点。

## 租约段（票内·经架构签注由 B2 lease-issuer 实例化·本 draft 未实例化）

- 票 ID：`TK-MAINT-COMFY-GATEWAY-RENAME-20261224-1`
- 路径集（glob）：`gateway/plugins/comfy_split/comfy_gateway.py`（rename 源）、`gateway/plugins/comfy_split/split_gateway.py`（rename 目标）、`gateway/plugin_bootstrap.py`、`gateway/collector_proxy.py`、`gateway/ledger_watchdog.py`、`gateway/plugins/comfy_split/plugin_declaration.py`、`gateway/plugins/comfy_split/plugin_declaration.json`、`gateway/plugins/comfy_split/registry_face.py`、`gateway/plugins/comfy_split/condcache_purge_tool.py`、`gateway/plugins/comfy_split/gateway_safety_lines.yaml`、`gateway/plugins/comfy_split/gateway_keys.example.json`、`config.json`、`tests/*`（R-3／R-4／R-5 册）
- 席位 ID：工程师席（施工）／QA 席（验收）——租约实例化时由主理人排程
- 哈希：实例化时由 lease-issuer 计算（本 draft 未实例化）

## 状态机与串行闸注

- 维护票轻量工作分支：节点 1–3 合并为轻签点（产品＋架构合签），节点 4–6 全保；串行执行纪律＝一票活跃，本票施工与验收在位期间不并行其他写票。
- **排程裁定**：链条尾项，排在**术语治理（链条序 4）之后、刀 C 另票（链条序 5）之前**。理由：①改名会动 parity P1 钉与全部 `import comfy_gateway` 引用，术语治理改 `comfy_gateway.py` 内容（`A_URL`／`B_URL`／`_LEG_RECOVERY`／`phase`）也会动同一 PINNED 钉——术语治理先行、改名后行，PINNED 只滚两轮（术语治理一轮＋改名一轮），若改名先行则术语治理施工后须再滚改名后的钉；②刀 C 另票改 `cond_split.py` 与 `comfy_gateway.py`（`_run_h3_three_leg`），须在改名后的文件名上施工（刀 C 票 §②-3 路径字面已按 `comfy_gateway.py` 书写——施工席须按改名后现读复核路径字面，漂移即停手上报，链条设计 §2.4 注记形制承继）；③改名与术语治理同属命名治理、票分开但可合并施工窗口评估：若主理人裁定合并窗口，须以「术语治理先落内容、改名后落 `git mv`」的同窗口双提交序执行，QA 仍按两票分别验收（改名票验收① grep 钉与术语治理验收① 变量名钉互不重叠）。
- 前置解锁：术语治理 `TK-MAINT-HOST-NAME-TERMINOLOGY-20261224-1` QA 签件在位才施工（若合并窗口裁定，以主理人排程为准、双提交序不得颠倒）。
- ANCHOR `025f4ce` 与施工时 HEAD 不一致时，工程师席须先复核 §① 行号锚点（行号以施工时现读为准，漂移即停手上报）。

## 候裁单列（零枚·呈裁不自拍）

- 无。新名 `split_gateway.py` 为架构席评估裁定并给出理由（§②-1）；`plugin_id`／目录名保留为架构席裁定并给出理由（§②-4：身份面命名与文件名分层，改名波及面另裁）。

## 风险登记入票

- R-1 改名未滚全引用＝装载腿 ImportError（fail-soft 下门零注册、内核主链零中断）＝单提交原子改名＋验收① grep 钉机械闭合；
- R-2 PINNED 钉值重算口径误判（raw/CRLF 双态）＝沿 parity P1 形制（`h_raw == pin or h_norm == pin`），重算须双态并收；
- R-3 注释行号锚漂移（`:2921`／`:2721`／`:2814`）＝内容零改则恒等，施工席现读复核、漂移停手上报；
- R-4 `__pycache__` 旧字节码残留＝换码装载时 Python 按 mtime/size 失效旧缓存，验收以 import 成功为准（parity P3c），零手工清理；
- R-5 历史文档 grep 误判为未改名＝验收① 射程限定活代码面，历史面保留计数不作验收对象（回执登记保留计数）。
