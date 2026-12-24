# QA 验收签：TK-MAINT-COMFY-GATEWAY-RENAME-20261224-1 comfy_gateway.py 文件名治理

- 验收席：QA 席（rename-qa·新鲜实例，未参与本票实现）
- 基线 HEAD：`3a58418`（验收当拍 `git rev-parse HEAD` 现读＝`3a58418525ff461c9c9540bf3053da71d2c8ac69`）
- 验收对象：未暂存工作区 diff（24 文件，81 insertions / 71 deletions）＋回流件 `RTN-TK-MAINT-COMFY-GATEWAY-RENAME-20261224-1-v1.md`
- 验收方式：只读验收＋独立复跑；除本签外零改动；零 commit；零杀零启零重启现网进程（G-4 在岗）
- **总判定：通过（验收①～⑦ 逐项绿；D-7/G-4 零扰动成立；可由主理人提交入链）**

## 一、验收①～⑦ 逐项判定

### 验收①（旧名活代码面计数＝0）——绿（按主理人裁定口径）

QA 独立现跑 `grep -rn 'comfy_gateway' gateway/ tests/ config.json`：

- `gateway/`：仅 `gateway/plugins/comfy_split/gateway_tiers.yaml:19,46` 两处（`start_comfy_gateway.bat` 旧仓运维脚本名，§1.2/§②-5 豁免面），其余活代码面 0 命中。
- `config.json`（gitignored 仓根件）：0 命中；现读 `:190` 已为 `split_gateway.py 头注词汇登记面`。
- `tests/`：17 行残留，QA 逐行判定——全部为纯历史叙述/随修注/blob 锚，非代码锚：
  - `selftest_bridgecid_gateface.py:25,100`：开工轮先验红口径＋自钉注（`comfy_gateway blob 09da4409` 历史锚）；
  - `selftest_consume_legs.py:177`：本票随修注（`comfy_gateway→split_gateway` 变更记录）；
  - `selftest_comfy_split_parity.py:9,15,22,27,34,40,47`：历次钉滚更历史头注；`:326,334,553,565,584,597`：历次随修注（`comfy_gateway.py 零改` 载荷叙述）；`:688`：`git mv comfy_gateway.py→split_gateway.py` 变更叙述；
  - `selftest_preview_bridge.py:30`：开工轮先验红口径（`comfy_gateway blob a0869f73` 历史锚）。
  - 活代码面（import / `open(...py)` / 白名单 / PINNED 键 / 子进程面）计数＝0。
- 结论：与主理人裁定一致；tests 残留按 R-13/§②-5 历史叙述保留，不作验收对象。

### 验收②（新名在位钉）——绿

- `ls`：`gateway/plugins/comfy_split/split_gateway.py` 存在，`comfy_gateway.py` 不存在。
- `grep -n 'import plugins.comfy_split.split_gateway' gateway/plugin_bootstrap.py` 计数＝1（`:185`）。
- `grep -rn 'import split_gateway as cg' tests/` 计数＝13（≥10）。
- `grep -n '"split_gateway.py"' tests/selftest_comfy_split_parity.py` 命中 PINNED 键（`:708`）。

### 验收③（git 历史保全钉）——绿（随提交形态注记）

- `git log --follow --oneline -- gateway/plugins/comfy_split/split_gateway.py` 可达改名前历史：`3a58418 → 573a5c4 → 888bf45（rename 载荷提交）→ c6e509c → fb173a6`。
- 注记：rename 本体已于 `888bf45` 入链（载荷提交），本轮工作区 diff 为未暂存滚更；`git status --porcelain` 现为 24 个 ` M`（无暂存区内容），提交时为单提交原子形制，验收射程内不影响②④⑤⑥判据。

### 验收④（PINNED 钉重算钉）——绿

- `python tests/selftest_comfy_split_parity.py` 独立复跑：**73 passed, 0 failed**（P0 目录闭集、P1 七钉、P3c/P3d 全绿）。
- `git diff tests/selftest_comfy_split_parity.py` 仅 PINNED 键改名＋七钉值重算＋P3 描述面 `:70` 随动（`comfy_gateway.py -h` → `split_gateway.py -h`）；无结构改动。
- 七钉 QA 独立现算（`git hash-object` raw 态与 LF 归一双态并收，见第三节）逐枚恒等回流件自报。

### 验收⑤（装载腿白名单钉）——绿

- `python tests/selftest_consume_legs.py` 独立复跑：**17 checks, 17 green, 0 red**（C7 白名单 `plugins.comfy_split.split_gateway`、C9 `h_prompt` 段哈希恒等）。
- `python tests/selftest_llm_probe.py` 独立复跑：**6 checks, 6 green, 0 red**。
- `grep -rn 'plugins.comfy_split.comfy_gateway' tests/` 计数＝0。

### 验收⑥（行为零变钉）——绿

- `git diff --stat` 仅 24 文件，全部在写域闭集内（内核 3 件、插件面 7 件、tests 14 册）。
- `git diff -U0 gateway/plugins/comfy_split/split_gateway.py` 仅两处：`:2` docstring 首行、`:5160` 自引用注释（票面 `:5128` 漂移 +32 现读定位，内容语义恒等），其余字节恒等。
- 内核 3 件仅改名引用：`plugin_bootstrap.py` 装载腿 import 一行；`collector_proxy.py` 两处注释（`:1340`、`:1482`，行号锚 `:2721/:2814` 删行号保留语义）；`ledger_watchdog.py` 一处注释（`:768`）。
- 插件面仅面值/钉随动：`plugin_declaration.py` 3 处注释、`registry_face.py` 1 处注释、`condcache_purge_tool.py` 3 处（行号锚 `:2921` 删行号保留语义）、`gateway_safety_lines.yaml:113` 代码锚、`gateway_keys.example.json:2` 用法路径、`plugin_declaration.json:56` laws 字面（行号锚 `:604-635` 删行号保留语义）。
- tests 册改动均为 import/读面/白名单/头注随动＋PINNED/随滚补笔钉值（见随滚补笔节），判定结构零变。

### 验收⑦（自测全绿）——绿

十五册独立复跑（ComfyUI python `C:\Work\ComfyUI-cu130\python\python.exe`），全部 exit 0：

| 册 | 独立复跑读数 |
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

与回流件 §七 读数逐册恒等。

## 二、PINNED 七钉＋consume_legs C8 独立现算对照

QA 以 `git hash-object`（raw 态）与 LF 归一态双算，逐枚对照回流件 §三/§四：

| 文件 | 自报改后钉 | QA 独立现算（raw ＝ LF 归一） | 判定 |
|---|---|---|---|
| `split_gateway.py` | `660677b2…`（`660677b238fb65e6cc36eb910452f21a16465a1c`） | `660677b238fb65e6cc36eb910452f21a16465a1c`（双态恒等） | ✅ |
| `plugin_declaration.py` | `fe458701…`（`fe458701cb375547a414e67bb79d42fb49e78703`） | `fe458701cb375547a414e67bb79d42fb49e78703` | ✅ |
| `plugin_declaration.json` | `182450a8…`（`182450a815e6c17fb7c85f3932aa9456d1cd63d0`） | `182450a815e6c17fb7c85f3932aa9456d1cd63d0` | ✅ |
| `gateway_keys.example.json` | `277bdb11…`（`277bdb115ba9f2f9bf5ea65efff07df6adb215bb`） | `277bdb115ba9f2f9bf5ea65efff07df6adb215bb` | ✅ |
| `gateway_safety_lines.yaml` | `a5ea4a34…`（`a5ea4a3441f140d3ce38d939a187bf49c9dd5b5e`） | `a5ea4a3441f140d3ce38d939a187bf49c9dd5b5e` | ✅ |
| `registry_face.py` | `ab6c8972…`（`ab6c89723c934eff6d05d2afe2ff38ca90654b15`） | `ab6c89723c934eff6d05d2afe2ff38ca90654b15` | ✅ |
| `condcache_purge_tool.py` | `9ddc1f81…`（`9ddc1f812d932327a9ae93e36473bbcf32b38c71`） | `9ddc1f812d932327a9ae93e36473bbcf32b38c71` | ✅ |
| `collector_proxy.py`（consume_legs C8） | `f1b7b5b0…`（`f1b7b5b09efc574d5f38b6080a523f70621f1dd4`，行数 3377） | `f1b7b5b09efc574d5f38b6080a523f70621f1dd4` | ✅ |

注：本验收当拍工作区文件为 LF 态，raw 态与 LF 归一态逐枚恒等（回流件所注 CRLF raw 态差值系工作区换行态差异，parity P1 双态并收判定结构承继，P1 实测全绿佐证）。

## 三、随滚补笔复核（主理人裁甲）

QA 以 `git worktree add --detach` 建 HEAD `3a58418` 基线副本独立复核，验收后已 `git worktree remove --force` 清理：

- **viewstat**：HEAD 基线本册红（先红在基线成立——HEAD 上 `tests/selftest_viewstat_passthru.py:58` 仍 `import comfy_gateway`，且 `git show HEAD:.../split_gateway.py` 现读：`B_URL` 计数 0、`T_URL` 在位 `:143`、`h_view` 取 `T_URL + "/view?"`（`:4606`））；工作区夹具 `cg.B_URL`→`cg.T_URL`（9 处）＋头注 V-3 面值随动，`git diff -U0` 复核仅夹具变量名与头注字面、判定结构零变；工作区复跑 11/0 绿。
- **extenum F3a**：QA 以 `_body` 同口径独立现算——`run_passthrough` 函数体 sha256：HEAD `d34ac93309beafa4de18ae13290d639acd51f4c80bba8a7e94b42dee645b6371` ＝ 工作区 `d34ac933…`（恒等）；`_ab_save_face` 同样恒等；本票未动函数体，钉值 `f3a6a7be…`→`d34ac933…` 按基线对照现算滚入成立；工作区复跑 32/0 绿。

## 四、禁动面核验

- `git diff -- gateway_tiers.yaml`：零 diff（豁免两处原样）。
- `git diff --stat` 24 文件全部在写域闭集内；`.collab/` 历史文档、`.scratch/`、MANIFEST/CHANGELOG/docs 等零 diff（`.collab/` 内仅本验收签新增，未提交）。
- 现网进程零操作：全程只读 grep、hash-object、测试复跑与临时 worktree 对照；零 taskkill、零启停 bat、零重启宿主（G-4 在岗）；D-7 现网零扰动成立（本票未现效，换码装载走四段部署另闸）。

## 五、遗留提示

1. 本轮 diff 未暂存，待主理人提交入链（单提交原子形制承继）；提交后建议复跑 parity 一册确认 CRLF 工作区双态判定。
2. `tests/` 残留 17 行历史叙述旧名字面按 R-13 保留；如需全仓 grep 零计数须另裁、另票（写域与验收射程外）。
3. `config.json` 为 gitignored 仓根件：其 `:190` 字面改动不入链，换码装载时随仓根配置面生效——主理人提交时请确认运行态 `config.json` 同拍已滚（本验收当拍现读已为 `split_gateway.py`）。

**验收结论：通过。** 验收①～⑦ 逐项绿，PINNED 七钉＋C8 独立现算恒等，随滚补笔先红事实与函数体零改双证，禁动面零触，G-4 零扰动在岗。
