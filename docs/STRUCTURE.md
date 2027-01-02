# STRUCTURE · 仓结构与仓根白名单（规范域）

- 建档票：OPS-1123-ROOTLAYOUT-T1（S-12）；母票＝OPS-1123-ROOTLAYOUT（dev-discipline §十 S1–S6 补票）
- 本文件＝仓根布局与目录语义的唯一规范真源；`.workbuddy/swb-anchor` 首行 `project_root: .` 与本文件 `project_root: "."` 锚定行对等。

project_root: "."

## 一、四区枚举（完备）

| 区 | 路径 | 语义 |
|---|---|---|
| 规范域 | `docs/` | 规范＋说明域（本文件、README.md〔原 legacy/README.md〕、截图配图） |
| 治理域 | `.collab/` | 票/决策/回流/账本（治理登记面） |
| 运行时 ignore 域 | `.work/`（运行态账本/日志）· `.keys/`（凭据面）· `.archive/`（历史备份，整体 gitignore）· 根级 `config.json` / `gateway_profile.json`（静态档案）/ `relaunch-now.flag` / `*.log` | 本机运行态件，`.gitignore` 在册实证，永不入库；`data/` 已于票 3 消亡（`.collab/architect/结构原则拆票-models-plugins-data-archive-20261230-v2.1.md` 票 3），`.gitignore` 的 `data/` 行已删；`gateway_profile.json` 落仓根（技术闸 v2 默认值）；历史备份唯一落点 `.archive/config-bak/`，禁止无点 `archive/` 目录再生 |
| 人类域 `sources/` | 不建 | 本仓无外部投料流（H-4 裁定按实态＝不建） |

## 二、delivery_paths（交付面清单）

仓根白名单七件＋七区目录逐一：

```
README.md  INSTALL.md  CHANGELOG.md  MANIFEST.md
bootstrap.py  requirements.txt  .gitignore
gateway/  plugins/  monitor/  reporting/  docs/  models/  launch/
```

`data-defs/` 已删（票 4 完成：9 件已迁入 `docs/` / `gateway/` / `reporting/`，目录缺位）；`plugins/`、`models/` 补入七区枚举。

保留现位区：`config-examples/` · `service-examples/` · `tests/` · `legacy/` · `.collab/` · `eval/`。
模板例外：`config.json.example` 留根入 git（＝母票表"config-examples 保留现位"同理的运行时模板件例外；2026-12-07 更名自 config.template.json＝样例件禁带现行配置后缀误读面）。

## 三、锚定行

与 `.workbuddy/swb-anchor`（首行 `project_root: .`）对等；本文件上行 `project_root: "."`。

## 四、仓根白名单条款（写死·七件）

仓根受版本管理的文件恰＝`CHANGELOG.md INSTALL.md MANIFEST.md README.md bootstrap.py requirements.txt .gitignore` 七件的排序集（`config.json.example`＝模板例外照旧不计入恰集；`config.json` 等 gitignore 域运行时件除外）。

`requirements.txt` 入白名单＝2026-12-10「环境跟仓走」裁定配套（用户原话在册 DEC-HOST-20261210-ENV-AND-SWITCH）：依赖真相源必须入仓，缺它＝每台对端机重复踩「venv 裸装缺 psutil」坑。

**第 8 个受版本管理的仓根文件长出＝机检判红**。机检命令：

```bash
git ls-files | grep -v / | grep -v '^config.json.example$' | sort
# 期望恰七行（上述排序集）
```

> 已知未对齐项（D-5，2026-12-31 G-12 扩充登记备查）——**已闭合（G-3，2026-12-31）**：`config.json.pre-expviz-20261216` 已跟踪（2026-12-16 入链 `83f08d8`），白名单机检现跑 12 行 ≠ 期望 11 行，属 G-3 `config*.pre-*` 处置射程，G-12 本票不处置该文件；G-3 随本提交摘索引该文件（磁盘保留）、`.gitignore` 补 `*.pre-*` 忽略规则，机检回七行、期望值七件（BAT-LAUNCH 收敛后白名单十一件→七件）、机检命令不变，详见 §七.6 防漂移机检表。

`launch/start-proxy.bat` 入 `launch/` 包（原仓根白名单＝H-8 裁定①人用系统入口级脚本，与 `launch/start.bat` / `launch/start.sh` 同级；proxy_launch 人机同入口）。
`launch/start-daily-report.bat` 入 `launch/` 包（原仓根白名单＝TK-UNIGW-DAYPROC-20261214-1 连带义务①誊录，DEC-HOST-20261214-DAYPROC-ADJ＝日报调度族出内核后独立常驻进程入口，与 `launch/start-proxy.bat` 同级；2026-12-14 host 誊录笔）。

## 五、目录语义表（照录母票§一）

| 新目录 | 迁入件 | 语义 |
|---|---|---|
| `gateway/` | 服务主链包（18 枚 `.py`，含 `__init__.py`） | 反代（collector_proxy）＋看护（ledger_watchdog）＋换载闸（switch_proxy）＋内核族（paths / keyauth / hook_registry / plugin_registry / gate_registry / env_probe / env_profile / plugin_bootstrap）；包边界见 §七.1；`watchdog-console.bat` 已迁出至 `launch/`，`watchdog-launcher.py` 留守本包 |
| `launch/` | `start.bat` · `start.sh` · `start-proxy.bat` · `start-daily-report.bat` · `watchdog-console.bat`（5 枚平铺） | 启动入口包：2 带前置闸日常入口（`start.bat` / `start.sh`）+ 3 纯日常启动（`start-proxy.bat` / `start-daily-report.bat` / `watchdog-console.bat`） |
| `plugins/` | `llm_probe.py` + `comfy_split/`（分段插件） | 插件域本体；装载方向内核 → 插件，包边界见 §七.1 |
| `monitor/` | monitor_ext.py · ext.js · monitor.js · monitor.html · monitor.css · monitor-sprite.svg | 硬件监视面（前后端同区） |
| `reporting/` | html_report.py · daily_report.py | 报表面 |
| `models/` | 仅 `extra_model_paths.yaml` 入仓 | 权重寻址区；权重实体 gitignore（`models/*`，`!models/extra_model_paths.yaml` 例外），寻址正文指针见 §七.7 |
| `docs/` | STRUCTURE.md（布局真源）＋其余 13 件 `.md`＋3 张截图 | 规范＋说明域（14 件 `.md` 文档＋3 张截图，逐件清单以 `ls docs/` 现读为准，不在 STRUCTURE 内穷举） |
| 保留现位 | config-examples/ · service-examples/ · tests/ · legacy/ · .collab/ · eval/ | 已治理区不动（`tests/` 维持保留现位区，不入 §二 delivery_paths 七区枚举）；`eval/` 为 flux-bench 本地测评资产，正式资产入链（TK-STRUCT-CONSOLIDATE-G2G4G5G6-20261231-1 G-2），不入 §二七区枚举、不计 §四白名单七件 |

锚性约定（票裁 A-1）：`gateway/` 内代码的 `config` / `.work/logs` / `relaunch-now.flag` 三锚＋`@pkg` 语义（A-2）全部上溯锚**包根**＝仓根（部署面＝部署根），代码深度变化不漂移。

## 六、变更纪律

新目录、新仓根件、白名单任何增减＝必经架构席票面声明＋放行后由执行席落位（本票 OPS-1123-ROOTLAYOUT-T1＝先例）。未声明的仓根长出件在 ③-1 类机检即判红。

## 七、包边界权威面（G-12 扩充 2026-12-31）

本节登记包域事实摘要＋真源指针＋发现机制（机检/守卫册），红线与裁定正文不复制——正文只在真源一处维护（§七.7）。包边界漂移时：先查代码、后查文档，禁止以改文档对齐代码掩盖代码漂移（§七.6）。

### 七.1 包域声明（`gateway/`、`plugins/`、`plugins/comfy_split/`）

| 包 | 包标记件 | 包域一句话摘要 |
|---|---|---|
| `gateway/` | `gateway/__init__.py`（15 行） | 服务主链包：反代＋看护＋换载闸＋内核族（见 §五） |
| `plugins/` | `plugins/__init__.py`（15 行） | 插件域本体：`llm_probe` + `comfy_split/` 分段插件；装载方向内核 → 插件 |
| `plugins/comfy_split/` | `plugins/comfy_split/__init__.py`（20 行） | 分段插件包（17 枚 `.py`）；import 闭集红线正文在该件 docstring（对位 parity P2） |

零 import 断言口径：三枚 `__init__.py` 均零 import 语句（AST 扫描 import 语句数 ＝ 0；G-10 §二 裁定）。红线正文不复制——依赖单向红线（内核族不 import 插件代码）与 import 闭集红线（stdlib ∪ {aiohttp, yaml} ∪ 兄弟叶 ∪ `keyauth`）正文指针回各自 `__init__.py` docstring。发现机制：`tests/selftest_comfy_split_parity.py` 的 `p7_package_markers()` 只扫 `gateway/__init__.py` 与 `plugins/comfy_split/__init__.py` 两枚（在场＋AST 零 import 断言），`p2_import_closure()` 做闭包判定；`plugins/__init__.py` 的在场/零 import 无守卫册断言，靠人工核对。

### 七.2 装载入口链

三条入口：① 生产直跑 `launch/start-proxy.bat` → `python gateway/collector_proxy.py`（脚本直跑、`__package__` 为空）；② 插件直跑 `python plugins/comfy_split/split_gateway.py`；③ tests 夹具（`sys.path.insert(0, PKG)` 顶层扁平 `import split_gateway` 17 册 / `sys.path.insert(0, ROOT)` 包前缀 `import plugins.llm_probe`）。正文指针回 G-10 设计件 §〇.4（`.collab/architect/G-10-import-normalize-design-20261231.md`）。装载入口统一＝独立票、本节不含。

### 七.3 import 形制裁定（扁平保留面）

`plugins/comfy_split/` 全部 17 枚 `.py` 保留扁平 import（双重装载判定：包上下文与直跑/顶层夹具非包上下文并存，相对 import 只在包上下文成立）；`gateway/` 侧 `collector_proxy` / `ledger_watchdog` / `switch_proxy` / `keybook_tool` / `plugin_bootstrap` 保留扁平（函数体内惰性 import 混用 + `__main__` 直跑入口）。正文指针回 G-10 设计件 §四.1 / §四.2。机检断言登记：`grep -rn '^from \.' gateway/ plugins/ --include="*.py"` 期望零命中。

### 七.4 相对 import「有条件可转」与生效前提

`gateway/` 侧 `env_profile` / `observability_container` / `plugin_registry` / `keys_pull` 四枚逐文件可转（顶层唯一包内 import），**生效前提＝装载入口统一**（`collector_proxy.py` 也走包上下文 `import gateway.collector_proxy`，现行不存在）；前提未达即不转，禁止「统一好看」式扩大转换。状态写死：**未生效（前提未达）**。正文指针回 G-10 设计件 §四.2 终裁。

### 七.5 注入点口径（`sys.path.insert` 14 行 / 11 文件）

计数口径（行/文件双口径）：`gateway/` 11 行 + `plugins/comfy_split/` 3 行 ＝ 14 行 / 11 文件；**现态守卫状态＝14 行 / 11 文件全部带 `if X not in sys.path` 守卫**。历史注记：G-10 施工前基线有无守卫 5 行 / 4 文件，G-10 已全部补守卫，**零删除**。每行各对应一条独立装载链、无单一入口可下沉。逐点清单正文指针回 G-10 设计件 §〇.3（不在本节复列 14 行逐点表，避免双源漂移）。机检断言登记：`grep -rn "sys.path.insert" gateway/ plugins/ --include="*.py"` 行数恒为 14、文件数恒为 11；验收以（文件，注入点语句特征）定位、行号按插入点上方增行顺延（G-10 §6.4-5 判据）。

### 七.6 包边界防漂移机检

| 断言 | 命令 / 判据 | 期望 | 守卫册 |
|---|---|---|---|
| 包标记在场与行数 | `wc -l gateway/__init__.py plugins/__init__.py plugins/comfy_split/__init__.py` | 15 / 15 / 20 行 | parity `p7_package_markers()`（只扫两枚）；`plugins/__init__.py` 人工核对 |
| 包标记零 import | AST 扫描三枚 `__init__.py` 的 import 语句数 | 零命中 | parity `p7_package_markers()`（只扫两枚）；`plugins/__init__.py` 人工核对 |
| 注入点计数 | `grep -rn "sys.path.insert" gateway/ plugins/ --include="*.py"` 行数 / `grep -rln …` 文件数 | 14 行 / 11 文件 | G-10 §6.4-5 判据（文件＋语句特征定位） |
| 相对 import 零命中 | `grep -rn '^from \.' gateway/ plugins/ --include="*.py"` | 零命中 | §七.3 裁定断言 |
| import 闭包 | parity `p2_import_closure()` | PASS | `tests/selftest_comfy_split_parity.py` |
| 仓根白名单 | §四机检命令现跑 | 恰七行 | §四机检命令 |
| D-5 已闭合（G-3，2026-12-31；与 §四注记双落点） | §四机检命令现跑 | 7 行，D-5 已闭合（G-3）——`config.json.pre-expviz-20261216` 随本提交摘索引、磁盘保留；期望值七件（BAT-LAUNCH 收敛后十一件→七件）、不改机检命令 | §四机检命令；登记见 §四注记 |

本节任一断言红＝包边界漂移，先查代码后查文档，禁止以改文档对齐代码掩盖代码漂移。

### 七.7 引用关系与权威面边界

| 权威面 | 载体 |
|---|---|
| 本文件＝布局与包边界权威面 | `docs/STRUCTURE.md`（本文件） |
| 红线正文权威面 | 三枚 `__init__.py` docstring（依赖单向 + import 闭集） |
| import 裁定权威面 | G-10 设计件（§四.1 / §四.2、§〇.3 / §〇.4） |
| import 闭包判定权威面 | parity 册（`tests/selftest_comfy_split_parity.py`：`p2_import_closure()` / `p7_package_markers()`） |
| `sys.path.insert` 兜底先例登记权威面 | `MANIFEST.md` §2.2 |
| 白名单机检权威面 | 本文件 §四 |
| 权重寻址正文 | `models/extra_model_paths.yaml` 本身（`models/` 仅此一枚入仓） |
| 段别与实例映射 | docs/STRUCTURE.md §七.8（门牌真值回 config.json guard_entries） |

单向指针、禁止反向复制：`__init__.py` docstring 与 G-10 设计件不得反向誊录本文件正文（防双源漂移）。

### 七.8 段别与实例映射表（G-11）

实例名（门牌）↔ 端口 ↔ 段别（T/D/V）对照。门牌真值回 `config.json`
`guard_entries`（段宿主真相源）；`plugins/comfy_split/gateway_tiers.yaml`
仅佐证 1101 / 2001 / 1001 的门牌与 GPU 归属，3001 不在档内（见注记）。
段别语义出处指针见 §七.8 注记，本表不另立定义。

| 实例名 | 端口 | 段别 | 段别语义 | use | enabled | launch 脚本 | tiers 佐证 |
|---|---|---|---|---|---|---|---|
| comfy-A | 1101 | D | DiT 采样（主生成段） | generation | 1 | start_comfyui.bat | gen-image：vport 1101 |
| comfy-B | 2001 | T | 文本编码（TE 段，产出 conditioning） | generation | 1 | start_comfyui_tv.bat | gen-image：vport null（注记②） |
| comfy-V6 | 3001 | V | VAE 解码 | generation | 1 | start_comfyui_vae.bat | **不在档内**（注记③） |

**非段别实例（不在 T/D/V 映射内）**

| 实例名 | 端口 | config role | use | enabled | 处置 |
|---|---|---|---|---|---|
| comfy-1001 | 1001 | dit | video | 0 | 整机 DiT 候岗（Pro5000，与 LLM 共卡）；role 词 `dit` 非 T/D/V 段别枚举，**禁并入 T/D/V 任一列** |

注记（施工照录，不得删改口径）：
① 段别语义出处：`plugins/comfy_split/split_gateway.py:139-147`（D=DiT 主生成段 1101、T=TE 段 2001、V=VAE 段 3001）；T 段产出 conditioning 见 `plugins/comfy_split/cond_split.py:2`（T 图 TE）与 `plugins/comfy_split/stage_timing.py:15`（TE / 采样 / VAE 解码 / 封装压片）。仓内无一处单行展开「T＝文本编码」全称——本表采用此口径，语义正文回上述指针。
② 2001 `vport: null`：不对外露门、仅网关内派单（`gateway_tiers.yaml:10-11, 23-32`：无虚拟门＝不可路由/不可注册，准入名单与宿主看护仍覆盖）。
③ 3001（V6）不在 `gateway_tiers.yaml` 任一档位表内：门牌真值回 `config.json` `guard_entries`，禁由 tiers 反推。
④ `local-split` 档（`gateway_tiers.yaml:41-50`）为换形前历史调试形制（hosts A(D)/B(T+V)，双 vport null），**仅作历史注记**，与上表现行三分口径不并列、不构成并行选项；段宿主以 `guard_entries` 三条 enabled=1 为准。
⑤ `comfy-1001` 在 `gen-image` 档位表 instances 内（vport 1001）与 `config.json` use=video / enabled=0 候岗并存——本表按 config 处置为非段别实例，档位表与 config 的 use 口径差异登记为发现项（见 G-11 设计件 §八：`.collab/architect/G-11-instance-segment-mapping-design-20261231.md`），本表不裁定。
