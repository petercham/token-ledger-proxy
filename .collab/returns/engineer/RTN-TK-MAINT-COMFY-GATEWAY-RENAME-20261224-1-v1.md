# 回流件：TK-MAINT-COMFY-GATEWAY-RENAME-20261224-1 comfy_gateway.py 文件名治理

- 回流类型：**完成**（链条尾项收尾；rename 本体已入链 888bf45，本轮完成 R-2～R-12 剩余面＋PINNED 滚更＋随滚补笔）
- 施工席：工程师席（rename-eng-3·本票唯一新鲜实例）
- 基线 HEAD：`3a58418`（施工当拍现读）
- 状态：**未暂存、未提交**（待 QA 独立验收，主理人再提交入链）；全程零现网进程操作（G-4 在岗）

## 一、施工范围与改动面

改动 24 文件（`git diff --stat`：81 insertions / 71 deletions），全部在写域闭集内：

- 插件面 9 件：`split_gateway.py`（2 处）、`plugin_declaration.py`（3 处）、`plugin_declaration.json`（1 处）、`registry_face.py`（1 处）、`condcache_purge_tool.py`（3 处）、`gateway_safety_lines.yaml`（1 处）、`gateway_keys.example.json`（1 处）
- 内核面 3 件：`plugin_bootstrap.py`（1 处）、`collector_proxy.py`（2 处）、`ledger_watchdog.py`（1 处）
- 仓根 `config.json`（1 处）
- tests 11 册：`selftest_comfy_split_parity.py`、`selftest_consume_legs.py`、`selftest_llm_probe.py`、`selftest_bridgecid_gateface.py`、`selftest_extenum_passthru.py`、`selftest_facade_route_arm.py`、`selftest_p5gate_samecard.py`、`selftest_preview_bridge.py`、`selftest_registry_consume.py`、`selftest_switchctrl.py`、`selftest_taskerr.py`、`selftest_termdom_rename.py`、`selftest_viewstat_passthru.py`、`selftest_wsequiv_passthru.py`
- 零触：`gateway_tiers.yaml`、`.collab/` 历史文档、`.scratch/`、现网进程、`config.json` 之外配置件、`plugin_id`/`data/comfy-split-leg/` 身份面

`split_gateway.py` 内容 diff 仅两处（docstring 首行 `:2` 与自引用注释 `:5160`），其余字节恒等（`git diff` 实测）。

## 二、R-1～R-13 逐项收尾状态

| # | 引用面 | 收尾状态 |
|---|---|---|
| R-1 | `plugin_bootstrap.py:185` 装载腿 | ✅ 未暂存改动保留（`plugins.comfy_split.split_gateway`），纳入收尾 |
| R-2 | parity P0/P1/P3 | ✅ PINNED 键已在 888bf45 改名；本轮七钉现算滚更＋P3 描述面 `:70` 随动 |
| R-3 | tests 十四册 import/读面 | ✅ 全部 `import split_gateway as cg`（别名保留）＋`open(...split_gateway.py)`；头注/被检面字面随动 |
| R-4 | consume_legs 白名单＋C9 路径 | ✅ 白名单改名；C9 路径改名（段哈希本体零变，C9 绿）；C8 collector_proxy 钉随滚（见 §四） |
| R-5 | llm_probe 白名单 | ✅ 改名（6/6 绿） |
| R-6 | 插件内兄弟叶注释 | ✅ `plugin_declaration.py` 3 处、`registry_face.py` 1 处、`condcache_purge_tool.py` 3 处（行号锚删行号保留语义，见 §五） |
| R-7 | 插件内自引用 | ✅ docstring 首行＋`:5160` 自引用注释两处 |
| R-8 | `plugin_declaration.json:56` laws | ✅ 字面改名＋`:604-635` 行号锚删除保留语义；`plugin_id` 保留 |
| R-9 | `config.json:190` laws | ✅ 同 R-8 |
| R-10 | `gateway_safety_lines.yaml:113` 代码锚 | ✅ `gateway/split_gateway.py`，`section: null` 零动 |
| R-11 | `gateway_keys.example.json:2` `_usage` | ✅ 命令路径改名，`--fp` 入口零动 |
| R-12 | 内核侧注释 | ✅ `collector_proxy.py` 2 处（`:1337`、`:1482`）、`ledger_watchdog.py` 1 处（`:768`）；`:2721/:2814` 行号锚删除保留语义 |
| R-13 | 历史文档 | ✅ 零触（`.collab/`／`.scratch/`／`MANIFEST.md`／`CHANGELOG.md`／`docs/` 等保留旧名，验收射程外） |

## 三、PINNED 钉现算读数（parity P1，`git hash-object` 口径，双态并收）

钉值取 **LF 归一态**（parity P1 判定 `h_raw == pin or h_norm == pin`）；CRLF 工作面件 raw 态随注在册：

| 文件 | 改前钉 | 改后钉（LF 归一态） | raw 态（CRLF 件） |
|---|---|---|---|
| `split_gateway.py` | 89a358047c5b617f8be7263b04c38784e9f88069 | **660677b238fb65e6cc36eb910452f21a16465a1c** | 39e596794312dfb482e4ec6193389ad43aa133ee |
| `plugin_declaration.py` | ea5f3adf775b8573917fe4c64430f11ce7713cd2 | **fe458701cb375547a414e67bb79d42fb49e78703** | d62706bc343dc8534beeae9553bc64e5e5a5c29a |
| `plugin_declaration.json` | 0aca0561bf9dc2b292d585f1acf3e5ccaa6985ad | **182450a815e6c17fb7c85f3932aa9456d1cd63d0** | 9b5fe851196a7be65dbca9b493c28e2bef76b81e |
| `gateway_keys.example.json` | 5b5447b6dd61b129709a87bbd7413437d44c6899 | **277bdb115ba9f2f9bf5ea65efff07df6adb215bb** | 8c19edabb34fa859c9f91611ae5cf47cf10f69c4 |
| `gateway_safety_lines.yaml` | bf8a4b890fb27ef15b25a3a950e875f312cd17d1 | **a5ea4a3441f140d3ce38d939a187bf49c9dd5b5e** | LF 单态（与归一态恒等） |
| `registry_face.py` | 9ec632563c79265421fc520269ae5bacf584a5dc | **ab6c89723c934eff6d05d2afe2ff38ca90654b15** | LF 单态 |
| `condcache_purge_tool.py` | 03d386230b537cd2e6933676311928abed758ea4 | **9ddc1f812d932327a9ae93e36473bbcf32b38c71** | LF 单态 |

## 四、consume_legs C8 钉随滚（本票改码波及）

`collector_proxy.py` 两处注释改名＋行号锚删除使 blob 变化，C8 零回改钉随滚：`3c08ee7b592edd51a134caf49ace1cc8608be27f`/3377 → **`f1b7b5b09efc574d5f38b6080a523f70621f1dd4`/3377**（`git hash-object` 现算，行数恒等）。

## 五、行号锚漂移登记（施工当拍现读为准，删行号保留语义）

- `condcache_purge_tool.py` `:2921` → 现读 `CONDCACHE_ROOT` 在 `split_gateway.py:2998`（漂移 +77；主理人预告 `:2886` 与现读不符，以现读为准）；两处（`:6`、`:38`）删行号锚。
- `collector_proxy.py:1482` `:2721/:2814` → 现读无对应 `int(time.time())` 语义锚（已错位）；删行号锚。
- `plugin_declaration.py:719` `:4334-4342` → 现读该区间为 `_bridge_cid` 邻域，与 `h_watchlist` 无对应；删行号锚。
- `plugin_declaration.json:56`／`config.json:190` `:604-635` → 现读该区间为 `_family_book_gate` 邻域，与头注词汇登记面无对应；删行号锚。
- `split_gateway.py` 自引用注释现读 `:5160`（票面 `:5128`，漂移 +32）——两处改动以现读行号定位，内容语义恒等。

## 六、随滚补笔（主理人裁甲：本票顺手滚先红两册）

### 补笔 ① `tests/selftest_viewstat_passthru.py`（先红在基线 HEAD）

- **先红事实**：基线 HEAD `3a58418` 上本册即红——`cg.B_URL` AttributeError（术语治理票已将 `B_URL`→`D_URL`，本册夹具未随滚）；与本票改名零相关（函数体/变量名未动）。
- **现算对照**：`h_view` 现读取 `T_URL`（`split_gateway.py:4606`），夹具 `cg.B_URL`×9 → `cg.T_URL`×9（先试 `D_URL` 后 V3 红格实证 `urls=['http://127.0.0.1:2001/view?...']`＝T_URL 宿主 2001 端口，终定 T_URL）；头注 V-3 面值同步。
- **改动面**：仅夹具变量名与头注字面，判定结构零变。

### 补笔 ② `tests/selftest_extenum_passthru.py` F3a（先红在基线 HEAD）

- **先红事实**：基线 HEAD 上 F3a 即红——`run_passthrough` 函数体 sha256 现值 `d34ac933…` 与钉 `f3a6a7be…` 不符（术语治理票后函数体随滚、钉未随滚）。
- **基线对照现算**：`git show HEAD:...split_gateway.py` 与工作面以 `_body` 同口径现算，哈希**恒等** `d34ac93309beafa4de18ae13290d639acd51f4c80bba8a7e94b42dee645b6371`——本票改名未动函数体，钉按基线对照现算滚入。
- **改动面**：仅 `BASELINE_RUN_PASSTHROUGH` 钉值＋随修注，判定结构零变。

## 七、验收读数（ComfyUI python 口径 `C:\Work\ComfyUI-cu130\python\python.exe`，十五册全量回归）

| 册 | 读数 |
|---|---|
| `selftest_comfy_split_parity.py` | 73 passed, 0 failed |
| `selftest_termdom_rename.py` | 233 passed, 0 failed |
| `selftest_consume_legs.py` | 17 checks, 17 green, 0 red |
| `selftest_llm_probe.py` | 6 checks, 6 green, 0 red |
| `selftest_condcache_purge_tool.py` | 6 passed, 0 failed |
| `selftest_bridgecid_gateface.py` | 11 passed, 0 failed |
| `selftest_extenum_passthru.py` | 32 passed, 0 failed |
| `selftest_facade_route_arm.py` | 16 passed, 0 failed |
| `selftest_p5gate_samecard.py` | 25 passed, 0 failed |
| `selftest_preview_bridge.py` | 9 passed, 0 failed |
| `selftest_registry_consume.py` | 52 passed, 0 failed |
| `selftest_switchctrl.py` | 24 passed, 0 failed |
| `selftest_taskerr.py` | 18 passed, 0 failed |
| `selftest_viewstat_passthru.py` | 11 passed, 0 failed |
| `selftest_wsequiv_passthru.py` | 26 passed, 0 failed |

- 验收① 旧名计数：`grep -rn comfy_gateway gateway/ tests/ config.json` —— `gateway/` 仅 `gateway_tiers.yaml:19,46` 豁免两处（`start_comfy_gateway.bat` 旧仓运维脚本名，零触）；`config.json` 计数 0；`tests/` 残留仅纯历史叙述（blob 锚 `09da4409`/`a0869f73`、历次随修注、开工轮笔录），活代码面（import/读面/键面值/白名单/子进程面）计数 0。
- 验收② 新名在位：`split_gateway.py` 存在、`comfy_gateway.py` 不存在；`plugin_bootstrap.py` import 计数 1；`git log --follow` 可达改名前历史（888bf45 rename 载荷提交在链）。
- 验收③/⑥：`git diff --stat` 仅写域闭集 24 文件；`split_gateway.py` diff 仅两处。
- D-7/G-4：全程零真网进程操作，未启停任何现网进程；换码装载走四段部署另闸，本票只落声明不现效。

## 八、遗留/提示

- 本轮 diff 未暂存，待 QA 席独立验收后由主理人提交入链（单提交原子形制承继）。
- `tests/` 残留历史叙述旧名字面按票 §①-1.1 R-13／§②-5 保留，不作验收对象；若 QA 裁定全仓 grep 零计数须连历史叙述一并滚更，须另裁（本票写域与验收射程外）。
