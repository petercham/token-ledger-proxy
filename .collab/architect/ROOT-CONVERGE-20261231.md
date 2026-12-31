# ROOT-CONVERGE 设计件：仓根平铺目录收敛

- 席位：架构席（rootconverge-arch）｜日期：2026-12-31（系统日期现读）｜基线 HEAD `bd1431d`（`git status --porcelain` 输出为空，工作树 clean）
- 性质：**只出设计**——零代码改动、零配置改动、零重启、零 git 提交。唯一写入＝本件（`.collab/architect/` 授权写域）。
- 依据：用户原话「你的仓根下还有这么多平铺的包，非常不合理吧」＋主理人派单；现读 `docs/STRUCTURE.md`（155 行）＋`.collab/architect/G-12-structure-expand-design-20261231.md`、`G-13-scatter-cleanup-design-20261231.md`、`结构原则评估-models-plugins-data-archive-20261230.md`（L183 目标树「`legacy/` 历史面保留」）、`.collab/audits/治理盘点-落盘错位与分包模块划分-20261230.md`、`.collab/decisions/RELEASE-OPS-1123-ROOTLAYOUT-T1.md`。

**结论标签：推荐「乙档·定点收敛（两撤一收）」——仓根 24 目录 → 21；受版本管理的根级目录 14 → 12；不引入 `src/`，不动六个交付区，不动 `service-examples/`／`config-examples/`／`legacy/`／`eval/`／`tests/`。用户所指的「平铺的包」里，10 个点前缀目录有 9 个是常态（6 个在 `.gitignore` 在册、`.pytest_cache` 自忽略、`.git` 属平台、`.collab` 是 §一:13 已登记治理域）、6 个是 STRUCTURE 已登记交付区；真正该动的只有 4 处：撤 `.playwright-cli/`（8 件工具快照误入链，亦即点前缀目录里唯一不合格的一枚）、撤 `tools/`（单件失效迁移脚本）、收 `logs/`（并入 `.work/logs`）、清根级缓存（可选项）。**

## 〇 结论先行的四句

1. **根因不是「包多」，是三个不该占仓根的目录各占了一个根位**：工具产物目录 `.playwright-cli/`（8 件 playwright 页面快照已入 git 链）、一次性迁移脚本独占目录 `tools/`（唯一件）与失效默认路径、与 `.work/` 语义重复的运行时日志目录 `logs/`。其余 21 个根级目录逐项有据（§二判决表），动它们＝成本远大于收益。
2. **「Python 项目顶格放 `docs/`、`tests/`、包目录」不算不合理。** 现读：仓根受版本管理的 `.py` 只有 1 枚（`bootstrap.py`，白名单件），四个产品包各占一个域目录（`gateway/` `plugins/` `monitor/` `reporting/`），与 `docs/` `tests/` 平级＝flat layout 常态；本仓还是「拷贝即部署」工具包，STRUCTURE §五:66 锚性约定把部署根钉在仓根，`src/` 化直接推翻它。**丙档（src/ 分层）明确否决**（§3.3）。
3. **收 `logs/` 不是新立 doctrine，是补票 3 的既有裁定**（`结构原则评估…20261230.md` §③ 运行面归 `.work/`）；STRUCTURE §一:14 自己把「日志」写进 `.work/` 的括号里、同时又把 `logs/` 单列，现态即语义双写。代价＝**9 处 / 4 文件代码**（3 常量＋6 路径字面）＋**3 处 / 2 文件文档**（`docs/STRUCTURE.md:14,66`、`docs/watch-guard-contract.md:36`）＋**1 个换件窗口**（与 G-13 `_ADMIN_DIR` 同形制：同窗原子落盘、窗口后探活）；**不做无窗口的在线搬迁**。（QA R2-B-1 订正：旧文本此处只数了常量条数，与 §3.2／§3.4／票 2 四处「9 处 / 4 文件」相撞；详见文末第三轮订正记录。）
4. **不合规面为零**：三件动作均不改动仓根受版本管理文件恰集（§四机检仍 11 行）、不新增仓根件、不新增根级目录、不触碰 `gateway/__init__.py`／`plugins/**` 包边界断言（`sys.path.insert` 仍 14 行/11 文件）。**守卫册有既存红，非本票引入**（§3.1 基线：parity 93 passed/1 failed＝P1 blob pin `split_gateway.py`、watchdog 册红、safeload_probe 册红；本票零 `.py` 改动，验收口径＝与基线对表一致＝不新增红）。本件即 STRUCTURE §六「架构席票面声明」。

---

## 一 现读基线（逐项复核，2026-12-31，HEAD `bd1431d`）

| 项 | 现读值 | 复核依据 |
|---|---|---|
| 仓根条目 | **39 条**＝24 目录 + 15 文件 | `ls -1A` 逐行清点 |
| 受版本管理根文件 | **12 件**（白名单 11 件 + `config.json.example` 模板例外） | `git ls-files \| grep -v / \| wc -l` = 12；`grep -v '^config.json.example$'` = 11 |
| 根级未跟踪运行件 | 3 件：`config.json`、`gateway_profile.json`、`relaunch-now.flag`（均 `.gitignore` 在册 `:4` `:12` `:22`） | 同上清单比对 |
| 跟踪件按目录 | `.collab` 1292 · `eval` 57 · `tests` 51 · `plugins` 26 · `gateway` 20 · `docs` 17 · `.playwright-cli` 8 · `monitor` 6 · `legacy` 5 · `service-examples` 3 · `reporting` 3 · `config-examples` 2 · `tools` 1 · `models` 1 | `git ls-files \| awk -F/ 'NF>1{print $1}' \| sort \| uniq -c` |
| **受版本管理的根级目录** | **14**（上表全部行） | 同上 |
| 体量 `du -sm` | `models` **771957**（≈754 GB，权重实体；`ls -1 models` 43 条目，仅 `extra_model_paths.yaml` 入仓 `.gitignore:18-19`）· `.work` 948 · `.scratch` 402 · `.git` 93 · `eval` 69 · `.collab` 28 · `.venv` 27 · `tests` 4 · `plugins` 4 · `logs` 3 · `gateway` 2 · 其余各 1 | `du -sm …` 现跑 |
| `.playwright-cli/` | 11 件 = 8 件 `page-2026-12-15T*.yml` **已跟踪**（快照日 2026-12-15／入链提交 `83f08d8`（2026-12-16，`git log -1 --format=%ad --date=iso` 现读 `2026-12-16 20:21:20 +0800`，主题 `TK-UNIGW-TSPLIT-20261216-1`））＋3 件 `console-2026-12-15T*.log` 被 `.gitignore:20 *.log` 忽略；**`.gitignore` 无 `.playwright-cli` 行**，`git check-ignore -v .playwright-cli` 无命中 | `git ls-files .playwright-cli`；`git log --oneline -- .playwright-cli` → `83f08d8` |
| `tools/` | 仅 1 件 `migrate-mmd-models.ps1`（已跟踪，入链 `094e09f`/`ff5f968`）；脚本 `:27-28` 两参数缺省（`$GatewayModels`＝`C:\Work\Projects\token-ledger-proxy\gateway\models`）、正文枚举**第 3 条**（`:12`）「cu130 五子目录实体 move 至 gateway/models/」；**`gateway/models` 现缺位**（`ls -d gateway/models` 失败；模型树已提升到仓根 `models/`，票 2） | `ls -1A gateway`（21 条目，无 `models`）；读 `tools/migrate-mmd-models.ps1:1-30` |
| `logs/` | **26 件 `.log`**（`ls -1 logs \| wc -l`）；最新 `ledger-watchdog.log` mtime 2026-12-31 16:34＝**在写**（写作时点读数；该件为活件、随看门狗持续追加，复核时 mtime 只应更晚）；`.gitignore:33` `logs/`（无斜杠前缀＝任意深度匹配） | `ls -lt logs`；`.gitignore:33` |
| `legacy/` | 5 件跟踪（`collector_log.py`、`comfy_watchdog.py`、`scheduler.py`、`startup_bat_backup_20261123/` 2 件）；**磁盘另有 2 件未跟踪**（均命中 `.gitignore:29 *.bak-*`）：顶层 `comfy_watchdog.py.bak-pre-stagger` ＋ 嵌套 `startup_bat_backup_20261123/Token Ledger 看门狗控制台.bat.bak-rev17d.fromStartup` | `git ls-files legacy`；`ls -1A legacy legacy/startup_bat_backup_20261123` |
| `eval/` | 57 件跟踪（42 png · 6 jsonl · 3 py · 3 md · 2 log · 1 json），`eval/README.md` + `eval/flux-bench/`；`.gitignore:21 !eval/flux-bench/runs/*.log` 例外行在册 | `git ls-files eval \| sed 's/.*\.//' \| sort \| uniq -c` |
| `config-examples/` | 2 件 json（windows-5090 / ubuntu-pro5000-4090） | `ls -1` |
| `service-examples/` | 3 件（`Token ledger watchdog.vbs`、`token-ledger.service`、`com.token.ledger.plist`） | `ls -1` |
| 根缓存 | `__pycache__/`（`.gitignore:24` 在册，磁盘 1 份）；`.pytest_cache/`（**`.gitignore` 无行**，靠自身 `.pytest_cache/.gitignore` 自忽略：`git status --ignored` 显示 `!! .pytest_cache/…`） | `git check-ignore -v` 两行输出 |
| 锚点/引用面（动任何根目录都会打到的点） | `gateway/paths.py:20`（`PKG_DIR` = `gateway/` 的上级 = 仓根；`:7-8` `@here`/`@pkg` 文档）；`gateway/ledger_watchdog.py:96-101`（`HERE`/`PKG_ROOT`/`LOG_DIR`，`:104` `os.makedirs(LOG_DIR)`）；`gateway/safeload_probe.py:43-46`；`gateway/watchdog-launcher.py:25-28`；`start.bat:12/14`、`start-proxy.bat:19`、`start-daily-report.bat:13`、`start.sh:13`；`service-examples/Token ledger watchdog.vbs:23-25`（`pkg` ＝ `.vbs` 所在目录的上一级）；`config.json:4` `out_dir=@here/.work/ledger`；`config.json` 内**无** `gateway`/`logs` 路径键（现读 grep 仅插件名与 yaml 名）；`tests/*.py`：`sys.path.insert` **66 行 / 41 文件**、`"gateway"` **82 处**、`"plugins"` **41 处**、`"reporting"` **7 处**、`ROOT =dirname(dirname(__file__))` 夹具多册；守卫册 `tests/selftest_comfy_split_parity.py`（`p2_import_closure()` / `p7_package_markers()`），`grep -rln 'STRUCTURE' tests/` 现读零命中 | 逐条 grep 现跑 |

### 1.1 顺带读出的漂移（本票不处置，登记见 §七）

| # | 事实 | 证据 |
|---|---|---|
| F-1 | `service-examples` 两件自启件指向已消亡的 `data/` | `service-examples/token-ledger.service:14-15`（`StandardOutput/Error=append:/opt/token-ledger-proxy/data/systemd.log`）；`service-examples/com.token.ledger.plist:20,22`（`…/data/launchd.log`） |
| F-2 | `INSTALL.md` 两处指 `legacy/README.md`，该件已迁 `docs/README.md`（`git log` 登记 `MANIFEST.md:547`），且 `docs/README.md:1` 标题仍是「`# legacy/ · 旧读日志方案的可选兼容件`」 | `INSTALL.md:26`、`INSTALL.md:123`；`ls -1A legacy`（无 README） |
| F-3 | `bootstrap.py:69` 的 `out_dir` 缺省回落仍是 `"@here/data"`（`data/` 已于票 3 消亡） | `bootstrap.py:69` |
| F-4 | 文档面 `data/` 旧口径共 **19 处**。计数口径：① 含 `data/` 斜杠 **16 处**＝`README.md` 6 行〔`:68,156,157,158,182,262`〕＋`INSTALL.md` 3 行〔`:36,84,103`〕＋`docs/product-requirements.md` 3 行〔`:26-28`〕＋service 样例 4 处〔`.service:14-15`、`.plist:20,22`〕；② 无斜杠 token `@here/data`／`@pkg/data`／`~/data` **3 处**＝`README.md:76`、`README.md:83`、`INSTALL.md:60` | python 逐行精确匹配（非 grep 子串）；注 `README.md:158` 同行含 `data/usage-report.html` 与 `usage-data.js`（前者计入、后者非目录口径），`README.md:168` 的 `usage-data.js` 不含 `data/` 斜杠，不在 `data/` pattern 射程 |

---

## 二 现状分类与逐项判决（24 目录，全部现读）

分类组：**产品代码包**（交付面）· **规范/验证数据** · **示例/历史/工具** · **治理/归档** · **运行时与工具态**。

| # | 目录 | 组 | 跟踪件 | 关键事实（现读） | 判决 |
|---|---|---|---|---|---|
| 1 | `.git` | 运行时·平台 | — | VCS 本体 | **结构必需**，不可动 |
| 2 | `.venv` | 运行时 | — | `.gitignore:39`；`start.bat:5`、`start-proxy.bat:14`、`start-daily-report.bat:8` 首选解释器 | **结构必需** |
| 3 | `.work` | 运行时 | — | `.gitignore:16`；948 MB；`config.json:4` `out_dir=@here/.work/ledger`；子目录 `bench_out/cache/comfy-split-leg/facade_cache/ledger` | **结构必需**（且是 `logs/` 应归之处） |
| 4 | `.scratch` | 运行时 | — | `.gitignore:28`；402 MB；按票号分目录（discipline） | **结构必需** |
| 5 | `.workbuddy` | 治理/工具态 | — | `.gitignore:32`；`swb-anchor:  project_root: .`（STRUCTURE §三对等锚） | **结构必需**（锚件在此，禁动） |
| 6 | `.keys` | 运行时·凭据 | — | `.gitignore:9`；`gateway/paths.py:27-31` 键簿展开注记 | **结构必需**，不碰 |
| 7 | `.archive` | 治理/归档 | — | `.gitignore:11` 整体忽略；`config-bak/` 已在册 | **结构必需** |
| 8 | `.collab` | 治理 | 1292 | `STRUCTURE §一:13` 治理域；`.gitignore:36` 仅忽略 `.collab/ledger/` | **结构必需** |
| 9 | `.playwright-cli` | 运行时·工具态 | **8** | 8 件 playwright 页面快照入链（快照 2026-12-15／入链 `83f08d8` 2026-12-16）；`git check-ignore` 无命中；3 件 `.log` 被 `*.log` 忽略；全仓代码/文档零引用（`grep -rn playwright` 于 gateway/plugins/docs/tests/reporting/monitor/README/INSTALL 零命中）；STRUCTURE 零登记 | **冗置·撤**：8 件摘索引＋入忽略＋删磁盘 |
| 10 | `.pytest_cache` | 运行时·工具缓存 | — | 靠自身 `.gitignore` 自忽略；`__pycache__/` 有 `.gitignore:24` 行而它没有条目 | **可留**（可选：清磁盘；顺带 `/.pytest_cache/` 入 `.gitignore` 属可选项） |
| 11 | `__pycache__` | 运行时·工具缓存 | — | `.gitignore:24`；根级 python 缓存（`bootstrap.py` 在根） | **可留可清**，非结构件 |
| 12 | `gateway/` | 产品代码包 | 20 | STRUCTURE §二/§五/§七.1；**18 枚 `.py`（含 `__init__.py`）＋ `benchmark-registry.json` ＋ `watchdog-console.bat` ＝ 20**（`git ls-files gateway` 20 行、`grep -c '\.py$'` 18 行、非 `.py` 恰上列 2 枚；`docs/STRUCTURE.md:58` 同口径「18 枚 `.py`，含 `__init__.py`」）；包标记断言（parity `p7_package_markers()`） | **结构必需**（交付区） |
| 13 | `plugins/` | 产品代码包 | 26 | §七.1：**19 枚 `.py`**（`git ls-files plugins \| grep -c '\.py$'` ＝19）＝`plugins/__init__.py`（15 行）＋`plugins/llm_probe.py`＋`comfy_split/` 17 枚 `.py`（§七.1 同口径「`llm_probe` + `comfy_split/`」） | **结构必需** |
| 14 | `monitor/` | 产品代码包 | 6 | §五（前端件就近域目录先例，G-13 §1 落位先例核实） | **结构必需** |
| 15 | `reporting/` | 产品代码包 | 3 | §五；`start-daily-report.bat:13` 直指 `reporting\daily_report.py`；tests 7 处引用 | **结构必需** |
| 16 | `docs/` | 规范/文档 | 17 | §一规范域；14 枚 `.md`＋`assets/` 3 截图（G-13 已迁） | **结构必需** |
| 17 | `models/` | 产品数据面 | 1 | **771957 MB 权重实体**＋`extra_model_paths.yaml`（寻址正文，STRUCTURE §七.7）；`.gitignore:18-19`；**仓外宿主面 junction 指向此（8 条）＝本席只读范围内不可复算项，未采信为已核（QA O-7）** | **结构必需**，**权重实体禁碰** |
| 18 | `tests/` | 规范/验证 | 51 | §二:29 保留现位区；`STRUCTURE §七.6` 守卫册在此；`sys.path.insert` 66 行/41 文件 | **结构必需**（保留现位） |
| 19 | `eval/` | 规范/验证数据 | 57 | STRUCTURE §二:64 已登记「flux-bench 本地测评资产，正式资产入链（G-2）」；69 MB；`eval/README.md`、`flux-bench/README.md`、`RESULTS-20261223.md` 自成册 | **保留现位**（已入链、有独立 README，动它只增票数不增秩序） |
| 20 | `config-examples/` | 示例 | 2 | STRUCTURE §二:29 保留现位；引 `README.md:85,89,90,291`；`MANIFEST.md:11,42-43` | **保留现位**（2 件成目录略薄，但收纳成本见 §3.2 否决项） |
| 21 | `service-examples/` | 示例 | 3 | §二:29 保留现位；引 `README.md:104,108-110,113,187,276`、`INSTALL.md:66-68,118`、`start.sh:5,12`；**锚：VBS `:23-25` 自算「pkg＝`.vbs` 所在目录上一级」** | **结构必需**（锚件＋宿主启动夹快捷方式指向此路径，禁动） |
| 22 | `legacy/` | 历史 | 5 | §二:29 保留现位；`README.md:290` 用户面指引；`INSTALL.md:26` 旁路模式指 `legacy/collector_log.py`；生产代码零 import（治理盘点 L99 现读）；`结构原则评估…:183` 裁定「历史面保留」 | **保留现位**（历史面，仅需修 F-2 的过时指针） |
| 23 | `logs/` | 运行时·运行产物 | — | 26 件 `.log`、最新 16:34 在写（**写作时点读数**，活件）；`.gitignore:33`；3 处常量锚（`ledger_watchdog.py:101` 派生 `:102-104,709`、`safeload_probe.py:46`、`watchdog-launcher.py:28`）——**改写面＝3 常量＋6 路径字面＝9 处 / 4 文件，逐行见 §3.2 W5 写域**（本行的「3 处」只数常量个，非改动量；QA R2-O-1）；其中**`watchdog-launcher.py:28` 为该件死常量**（`grep -n "LOG"` 仅此一行、零消费，改它仅一致性、不改行为）；tests 只改 `LOG_PATH` 到临时夹具（`selftest_watchdog.py:118`、`selftest_safeload_probe.py:119`），**无路径断言** | **可收**：并入 `.work/logs`（§3.2，需窗口） |
| 24 | `tools/` | 示例/工具 | 1 | 唯一件＝一次性迁移脚本；目标路径 `gateway/models` **已缺位**（重跑将凭空再造一个错误目录树）；全仓代码/文档零引用（`grep -rn migrate-mmd-models\|tools/` 于 gateway/plugins/docs/tests/reporting/monitor/eval 零命中） | **冗置·撤**：`git mv` 入 `.collab/evidence/`（保留跟踪，沿 G-13 §2.2 spike 先例） |

> 附：`STRUCTURE.md` 现读对 `tools/`、`.playwright-cli/` **零字面登记**（`grep -n "tools\|playwright" docs/STRUCTURE.md` 零命中），`logs/` 仅在 §一:14 枚举行出现一次。→ 撤 `tools/`／`.playwright-cli/` 不触碰 STRUCTURE 任何现行条文；收 `logs/` 须改 §一:14 与 §五:66 两处字面。

---

## 三 三档方案对比

### 3.1 甲档 · 最小收敛（两撤，零代码、零窗口）

**目标树（根级差异）**

```
token-ledger-proxy/
├── .playwright-cli/          ← 撤：8 件 yml 摘索引，.gitignore 增 /.playwright-cli/，磁盘删除
├── tools/                    ← 撤：唯一件 git mv → .collab/evidence/migrate-mmd-models.ps1
├── （其余 22 目录原样；六个交付区、tests/ eval/ legacy/ 两 examples/ 全不动）
└── 根文件 15 件不变（受版本管理仍 12 件＝白名单 11 + config.json.example）
```

**改动面（精确）**

| 类 | 动作 |
|---|---|
| 摘索引＋删磁盘 | `git rm --cached .playwright-cli/page-2026-12-15T04-46-35-572Z.yml`、`…05-15-54-090Z.yml`、`…05-15-58-621Z.yml`、`…05-20-13-883Z.yml`、`…05-20-43-539Z.yml`、`…05-30-24-309Z.yml`、`…05-30-31-339Z.yml`、`…05-31-21-003Z.yml`（8 件，逐件现读自 `git ls-files .playwright-cli`）；随后 `rm -rf .playwright-cli`（3 件 `console-*.log` 本就被 `.gitignore:20` 忽略） |
| `.gitignore` | 新增一行 `/.playwright-cli/`（锚定根级，防复犯：下次 playwright-cli 运行产物不再被 `git add .` 卷进链——`83f08d8` 就是这么进去的） |
| 归档 | `git mv tools/migrate-mmd-models.ps1 .collab/evidence/migrate-mmd-models.ps1`（保留跟踪与文件名；`.collab/evidence/` 不被忽略，G-13 §1 现读已证可 `git mv`） |
| 可选清理 | `rm -rf __pycache__ .pytest_cache`（可再生缓存，不入链、不涉任何断言） |
| **禁改** | 全部 `.py`／`.bat`／`.sh`／`.json`／`.yaml`；`docs/STRUCTURE.md`、`tests/`、`MANIFEST.md`、`README.md`、`INSTALL.md`；`.collab/` 既有件 |

**迁移代价与风险**：**零功能风险**。无代码行改动、无配置改动、无重启、无锚点位移。唯一影响面＝`tools/migrate-mmd-models.ps1` 的引用方——现读全仓代码/文档零引用；`.collab/` 内票据/回流件按「只增不改」不回改，回流件登记「脚本已归档、原路径失效」一行即闭。

**收益**：受版本管理根级目录 14 → 12；根目录磁盘条目 24 → 22（清缓存后 20）；git 链里清掉 8 件无意义工具快照；抹掉一枚「重跑即错」的失效脚本入口。

**合规路径**：`docs/STRUCTURE.md` **零改动**（`tools/`、`.playwright-cli/` 现读零登记；§一/§二/§四/§五/§六/§七 均未列此二者）。§四白名单机检命令与期望值**不变**（仍 11 行——本次增减的都在目录内，不碰仓根文件）。

**守卫册基线（现读，**不得写「零红／全绿」**）**：HEAD `bd1431d` 下 —— `tests/selftest_comfy_split_parity.py` 现跑 **93 passed, 1 failed**，红项＝`P1 blob pin split_gateway.py`（钉值在 `tests/selftest_comfy_split_parity.py:960` ＝ `46ef4c7a75cf88b1…`，`git ls-files -s plugins/comfy_split/split_gateway.py` 的 index blob ＝ `7c0313b3…`，两者不等；归因＝`d3d749a`（G-13）改该件 4 行、`git show d3d749a -- tests/selftest_comfy_split_parity.py` 零 diff，钉未随滚；本席独立复算这两项，跑册读数据 QA 审计件 §B-1）；`tests/selftest_watchdog.py`＝`.venv` 93/2、anaconda 94/1（`wake flag triggers fast relaunch` 1.62s vs 阈值 1.5s）；`tests/selftest_safeload_probe.py`（`.venv`）＝17/2（邻册级联，根因 `No module named 'aiohttp'`＝`.venv` 无 aiohttp，属解释器环境）；`tests/selftest_watchdog_heartbeat.py`＝12/0。**定性：既存红、非本票引入、本票不处置**（另立缺陷/观察件登记：parity P1 钉随滚归 `plugins/comfy_split/**` 与 parity 钉的票，不在本结构票写域）。甲档零 `.py` 改动 ⇒ 断言口径＝「跑前后逐册 PASS/FAIL 计数与失败名一致＝**不新增红**」；parity 三枚 `__init__.py` 行数（15/15/20）与 `sys.path.insert` 14/11 不受影响。

§六 的满足方式＝本设计件＋票面声明（无新目录、无新仓根件、无白名单增减，故无「放行后落位」的前置）。

**工期感受**：**1 票**（纯文件操作，一次提交）＋1 次 QA 复核，零窗口。

---

### 3.2 乙档 · 定点收敛（两撤一收；**推荐**）

**目标树（根级差异，相对甲档再收一处）**

```
token-ledger-proxy/
├── .playwright-cli/          ← 撤（甲档）
├── tools/                    ← 撤（甲档）
├── logs/                     ← 收：并入 .work/logs（目录在根消失）
├── .work/
│   ├── ledger/               （既有，config.json:4）
│   ├── comfy-split-leg/      （既有）
│   └── logs/                 ← 新：原 logs/ 26 件迁入。**现读 `.work/logs` 缺位**（`ls -d .work/logs` rc=2、`ls -1A .work` 无 logs），迁移前须由窗口步骤显式建（`mkdir -p .work/logs` 或整目录 `mv logs .work/logs`）；`ledger_watchdog.py:104` 的 `os.makedirs(LOG_DIR, exist_ok=True)` 只在改码后起看门狗时才跑＝**启动后兜底，非迁移前置**
└── （其余 21 目录原样）
```

**改动面（精确到文件/行）**

| 类 | 文件:行 | 现文 → 改后 |
|---|---|---|
| 代码·常量 | `gateway/ledger_watchdog.py:101` | `LOG_DIR = os.path.join(PKG_ROOT, "logs")` → `LOG_DIR = os.path.join(PKG_ROOT, ".work", "logs")`（`:102` `LOG_PATH`、`:103` `_CRASH_LOG_PATH`、`:104` `os.makedirs(LOG_DIR, exist_ok=True)`、`:709` `guard-%s.log` 全部由 `LOG_DIR` 派生，**零改动**；另 `:1215/:1253` 的 `collector-proxy.log`/`engine-child.log` 由 `dirname(LOG_PATH)` 派生，同样自动随动） |
| 代码·注释 | `gateway/ledger_watchdog.py:97` | `PKG_ROOT = os.path.dirname(HERE)   # 包根＝config/logs/flag 锚` → 注释改 `# 包根＝config / .work/logs / relaunch-now.flag 三锚`（仅注释字面，语义零变；斜杠分隔防连读） |
| 代码·注释 | `gateway/ledger_watchdog.py:698` | docstring 内 `logs/guard-<name>.log` → `.work/logs/guard-<name>.log`（路径字面，语义零变） |
| 代码·常量 | `gateway/safeload_probe.py:46` | `LOG_PATH = os.path.join(PKG_ROOT, "logs", "ledger-watchdog.log")` → `os.path.join(PKG_ROOT, ".work", "logs", "ledger-watchdog.log")` |
| 代码·注释 | `gateway/safeload_probe.py:44` | `PKG_ROOT = os.path.dirname(HERE)   # 仓根＝config/logs 锚` → 注释改 `# 仓根＝config / .work/logs 两锚` |
| 代码·文档串 | `gateway/safeload_probe.py:13`、`:29` | `logs/ledger-watchdog.log` → `.work/logs/ledger-watchdog.log`；「从仓根 config.json/logs/ 派生」→「…config.json / .work/logs 派生」 |
| 代码·常量 | `gateway/watchdog-launcher.py:28` | `LOG = os.path.join(ROOT, "logs", "ledger-watchdog.log")` → `os.path.join(ROOT, ".work", "logs", "ledger-watchdog.log")`；**如实标注：该行在本文件内为死常量**（`grep -n "LOG" gateway/watchdog-launcher.py` 仅 `:28` 一处、零消费），改它＝一致性，不改行为（QA O-3） |
| 代码·文案（已跟踪 `.bat`） | `gateway/watchdog-console.bat:12` | `echo     服务请从运行树里启动（含 config.json 和 logs/ 的那一份）。` → `… 和 .work/logs/ 的那一份）。`。**编码约束：该件 GBK + CRLF + `chcp 936`，须按 GBK 字节面原地写回、BOM/换行保持（沿 `MANIFEST.md:551`「GBK 字节面／BOM+CRLF 保持」先例），禁 UTF-8 重存** |
| 文档·规范 | `docs/STRUCTURE.md:14`（§一运行时 ignore 域行） | 删该行 `logs/` 字面（`.work/` 括号内已写「运行态账本/日志」，收口后单源） |
| 文档·规范 | `docs/STRUCTURE.md:66`（§五锚性约定 A-1） | 「config/logs/relaunch-now.flag 三锚」→「**`config` / `.work/logs` / `relaunch-now.flag`** 三锚」（斜杠分隔防连读，QA O-2）；原句「全部上溯锚**包根**＝仓根」与管理面语义**零变** |
| 文档·契约 | `docs/watch-guard-contract.md:36` | `logs/guard-<name>.log` → `.work/logs/guard-<name>.log` |
| 忽略规则 | `.gitignore:33` `logs/` | **保留不动**：无前缀斜杠＝任意深度匹配，已同时覆盖 `.work/logs/`（`git check-ignore -v logs` 命中该行；`.work/logs/x` 先命中 `:16:.work/`）；仅建议在同处加一行注释说明 |
| 不改·登记 | `gateway/switch_proxy.py:392` | `Check ledger-watchdog.log and marker …` 仅文件名、无路径语义 ⇒ **不改**，一行登记（QA B-4） |
| 窗口动作 | 运行面 | **见下方「窗口可执行序列」**（8 步，含停全量看门狗、判零残留、判锁口空闲、`mkdir .work/logs`） |
| **禁改** | — | `config.json`／`config.json.example`（**现读无 `log_dir`/`logs` 键**，零改动）；`tests/`（tests 只改 `LOG_PATH` 到临时夹具：`selftest_watchdog.py:118`、`selftest_safeload_probe.py:119`、`selftest_watchdog.py:855`；**零路径断言**）；`gateway/` 其余 `.py`；六个交付区；`README.md`/`INSTALL.md`（现读零 `logs/` 字面）；`.collab` 既有件 |

**窗口可执行序列（乙档·换件窗口，票 2 照此写死；单步失败即停手回退）**

| 步 | 动作 | 判据（过则下一步） |
|---|---|---|
| W1 | 锁窗：停**全部** `ledger_watchdog.py` 实例。现读在岗 **2 枚**（pid 70988 `.venv` → pid 53292 anaconda，创建时间同为 2026-12-26 05:35:48；53292 下 `cmd /c start-proxy.bat --no-pause` → `collector_proxy.py` 8080 LISTENING）。**同一时刻全部停、不留热备**：`--lock-wait` 语义（`gateway/ledger_watchdog.py:1366-1383`；`service-examples/Token ledger watchdog.vbs:12-14`「hot standby … takes over the moment the old one exits」）会在旧实例退出时被新副本接管，故禁止「停一枚、等一枚」式逐停；禁在线搬（`logs/ledger-watchdog.log` 现读 16:34 起持续在写）。**无隐形第三重**（本机自启链现读，QA 复验现读）：用户启动夹唯一项 → `gateway\watchdog-console.bat`，其 `:22` 起 `gateway/watchdog-launcher.py`，该件 `__main__`（`:59-67`）＝锁空闲则 `os.execv(PY,[PY,WD])` 起看门狗、**锁被占则 `already_running()` 打印后 `sys.exit(0)`**（无驻留 tail 接管；进程清单现读无 `watchdog-launcher.py` 驻留）⇒ 停全量后不会被自启链复活。**窗口内禁人为二次启动**（QA R-O-5）：W1–W5 期间不得双击 `start.bat`／`gateway/watchdog-console.bat`／启动夹快捷方式、亦不得让机器开机自启，否则会以**旧常量**起回看门狗并重建根 `logs/`（`ledger_watchdog.py:190` open 即建文件） | 进程清单（`Get-CimInstance Win32_Process` / `tasklist`）中 `ledger_watchdog.py` 计数＝**0** |
| W2 | 判锁口空闲（`127.0.0.1:43176`）：现读为 BUSY（`WinError 10048`）；用 `safeload_probe` 锁臂同形制（bind 成功＝空闲）。**判据只用 bind 探针**：该口是 bind-only、非 listen，**`netstat` 不列该口，不得拿 `netstat` 空行当「已空闲」旁证**（复验阶段现读证实） | bind 成功（不再 `10048`） |
| W3 | 建目标目录：**`.work/logs` 现读缺位**（`ls -d .work/logs` rc=2、`ls -1A .work`＝`bench_out/cache/comfy-split-leg/facade_cache/facade_profile_events.jsonl/ledger` 无 logs）。执行 `mkdir -p .work/logs`（或改做整目录 `mv logs .work/logs`，二选一在票面定点；**不得依赖 `ledger_watchdog.py:104` 的 makedirs——那只在 W6 之后才跑**） | `.work/logs/` 在场 |
| W4 | 迁日志：原 `logs/` 26 件 move 进 `.work/logs/`（同盘 move，零拷贝，不删证据） | `.work/logs/` 26 件齐、根 `logs/` 缺位 |
| W5 | 代码已改（本票写域内 9 处代码行；先改后起，禁「文件已迁、代码未改」的中间态——旧常量实例起回来会往根 `logs/` 重新建文件：`gateway/ledger_watchdog.py:190` 每行日志 `open(path or LOG_PATH, "a")`，open 即建文件） | `git diff` 命中写域 |
| W6 | 起看门狗（`start.bat` 或 `python gateway/ledger_watchdog.py`，按主理人窗口惯例） | 进程在场、`/health` 200 |
| W7 | 探活：`/health` 200；`.work/logs/ledger-watchdog.log` 出现新的 `heartbeat ok` 行（该行出处 `gateway/ledger_watchdog.py:1453`；探针侧判据 `gateway/safeload_probe.py:13` 与 `HEARTBEAT_NEEDLE` `:58`）| 心跳行 mtime 晚于 W6、`grep -c "heartbeat ok"` 递增 |
| W8 | 收尾核对：根 `logs/` 仍缺位；`GET /ext.json` 仍可用；回流件登记窗口时间戳与 W1–W7 逐项读数 | 全过＝窗口闭合 |

**迁移代价与风险**

- 代码面：**3 行常量＋6 处路径字面**（`ledger_watchdog.py:97,698`、`safeload_probe.py:13,29,44`、`watchdog-console.bat:12`）＝**9 处 / 4 文件**（皆 `gateway/` 内，含 1 枚已跟踪 `.bat` 的 GBK 字节面）；文档 `docs/STRUCTURE.md:14,66`＋`docs/watch-guard-contract.md:36` ＝ 3 处 / 2 文件；合计 **12 处 / 6 文件**（若计 `.gitignore:33` 注释行＝13 处 / 7 文件）。**零 import 面改动**→ parity 两断言（`p7_package_markers()` / `p2_import_closure()`）与 `sys.path.insert` 14 行/11 文件计数**均不触及**。
- 运行面：`LOG_DIR` 是模块级常量，改后需进程重载（G-13 §2.3 同形制判词）——**同窗原子：文件先迁、代码后改的中间态会产生「旧进程往已空目录接着写」的幽灵日志，禁止**；窗口外至多落「已改未探活」暂存态。
- 失效发现机制：`gateway/safeload_probe.py:13` 的心跳尾读＝看门狗存活性判据，若路径漏改，探活即报「心跳断代」具名 FAIL（现成机制，不需新造检测）。
- 残余风险：本机/对端机 `logs/` 若有外部脚本或人肉习惯 `tail logs/ledger-watchdog.log`——现读仓内零引用、README/INSTALL 零字面；**「对端机无外部脚本／无 tail 习惯」属外部环境假设，非现读事实（QA O-7）**，窗口 W8 回流件登记本机读数即可；`.collab/` 历史件内的旧路径为历史快照不回改。
- 旧日志 26 件迁移是 `move` 同盘操作（零拷贝），不删证据。

**收益**：根目录 24 → **21** 目录（甲档 22 再减 `logs/`）；受版本管理根级目录 14 → **12**；消除 STRUCTURE §一:14 自身「`.work/`（运行态账本/**日志**）」与「`logs/`」并存的语义双写；运行产物单一域（`.work/`），与票 3「运行面归 `.work/`」裁定对齐（`结构原则评估…:173`）。

**合规路径**：`docs/STRUCTURE.md` 改 **两处字面**（§一:14、§五:66），不改任何机检命令与期望值；§四白名单机检**仍 11 行**（无仓根文件增减）；§七.6 防漂移机检表**零改**，其机检现值仍成立（三枚 `__init__.py` 行数 15/15/20、注入点 14 行/11 文件、相对 import 零命中、import 闭包 PASS、白名单 11 行）。**守卫册＝既存红、不新增红**（基线读数同 §3.1：parity 93 passed/1 failed〔P1 blob pin `split_gateway.py`〕、`selftest_watchdog.py` 93/2 或 94/1、`selftest_safeload_probe.py` 17/2〔`.venv` 缺 `aiohttp` 致邻册级联假红〕、`selftest_watchdog_heartbeat.py` 12/0）；**本票禁写「全绿／零红」**，验收口径＝跑前后逐册 PASS/FAIL 计数与失败名一致；跑册须注明解释器（`.venv\Scripts\python.exe`／anaconda 两读数分列）；parity P1 钉随滚与 `split_gateway.py` 均在本票禁改面，其修复另立缺陷票。

**工期感受**：**2 票**（甲档 1 票 ＋ logs 收敛 1 票，后者含 1 个换件窗口与探活），＋各 1 次 QA 复核。若主理人裁定压票，两票可并一票但**窗口仍必须独立成步**，不得与其它换件动作混窗。

---

### 3.3 丙档 · 深度收敛（`src/` 分层；**否决**）

**目标树（示意）**

```
token-ledger-proxy/
├── src/
│   ├── gateway/  plugins/  monitor/  reporting/
│   └── （包根＝src/，与仓根脱钩）
├── docs/  tests/  models/  eval/  …
```

**改动面（逐点，全部现读定位）**

| 面 | 点位 | 代价 |
|---|---|---|
| 路径内核 | `gateway/paths.py:20` `PKG_DIR = os.path.dirname(os.path.dirname(abspath(__file__)))` ＝ gateway 的上级＝仓根 → 多一层 `src/` 后须改为再上溯一级 | `@pkg` 全仓解析根变化（`:42-47` 两分支）；`paths.py:7-11` 文档串 |
| 锚性约定 | `docs/STRUCTURE.md:66` A-1「三锚＋`@pkg` 全部上溯锚包根＝仓根（部署面＝部署根）」 | **条款本身须重写或被违反**（包根＝`src/` ≠ 仓根）。这是本仓 2026-11-23 分层票的裁定，推翻须人类闸 |
| 启动面 | `start.bat:12`（`gateway\ledger_watchdog.py`）、`:14`（`gateway\switch_proxy.py`）；`start-proxy.bat:19`（`gateway\collector_proxy.py`，另 `config.json:46` 记有该 bat 绝对路径）；`start-daily-report.bat:13`（`reporting\daily_report.py`）；`start.sh:13` | 5 处；`start*.bat` 在白名单 11 件内，改后须 QA 逐行 diff |
| 自启件锚 | `service-examples/Token ledger watchdog.vbs:23-25`（`pkg` 上一级，`:24-25` 两级 `Left`）＋`:32` 拼 `gateway\ledger_watchdog.py`（`:33` 为 `shell.Run`；该件共 33 行）；`service-examples/token-ledger.service:11`（`ExecStart=…/gateway/ledger_watchdog.py`，`:9` 是 `WorkingDirectory`）；`service-examples/com.token.ledger.plist:11`（`ProgramArguments` 绝对 `/opt/.../gateway/ledger_watchdog.py`，用户装时自改） | VBS 锚层级须重算＋宿主启动夹快捷方式路径失效 |
| 测试夹具 | `tests/*.py`：`sys.path.insert` **66 行/41 文件**；`"gateway"` **82 处**；`"plugins"` **41 处**；`"reporting"` **7 处**；`ROOT = dirname(dirname(abspath(__file__)))` 多册；`tests/selftest_auth_dualpath.py:53`、`tests/selftest_comfy_split_parity.py:94` 等 | 批量改 130+ 断言行；41 册 import 夹具 |
| 守卫册与机检 | `STRUCTURE §七.6` 全部命令（`wc -l gateway/__init__.py …`、`grep -rn "sys.path.insert" gateway/ plugins/`、`grep -rn '^from \.' gateway/ plugins/`）；`tests/selftest_comfy_split_parity.py` 的 `p7_package_markers()` / `p2_import_closure()` | 逐条命令与钉值重写 |
| 权重寻址 | `models/` 若一并入 `src/` | 宿主 junction 须停三宿主重做（**仓外宿主面，本席未复算——QA O-7**；票 2 已裁定 `models/` 在仓根＝寻址正文面，`STRUCTURE §七.7`）→ 另一个换件窗口 |
| 文档面 | `README.md`（`python gateway/…` 多处）、`docs/*.md`、`MANIFEST.md`（历史件不回改则出现新旧两套路径并存） | 文档票 1–2 张 |
| 部署面 | 各对端机「拷贝即部署」目录（`service-examples/token-ledger.service:9` `WorkingDirectory=/opt/token-ledger-proxy`） | 对端机重装 |

**风险**：装载入口链（STRUCTURE §七.2 三条入口：生产直跑 `python gateway/collector_proxy.py`（`__package__` 为空）／插件直跑／tests 顶层夹具）与「包上下文」前提绑定（§七.3 扁平 import 保留、§七.4 四枚「有条件可转·未生效」）会被整片扰动，一次 `src/` 迁移实际连带「装载入口统一」这张尚未开票的前置票。

**收益**：纯审美（「仓根少几个包目录」）；对「脚本直跑＋部署即拷贝」的工具包**零功能收益**。

**合规路径**：`docs/STRUCTURE.md` 须改 §一/§二/§五/§六先例/§七.1–§七.7 至少六节；§四白名单是否变动取决于 `start*.bat` 是否仍留根（建议留根）；守卫册必红须随改；A-1 须人类重裁。

**工期感受**：**≥8–12 票**（迁移 1＋装载入口统一 1＋paths/锚 1＋启动脚本与 VBS 1＋测试夹具 1–2＋parity/STRUCTURE 机检重钉 1＋文档 1＋窗口部署 1＋回滚预案 1），含 ≥1 个换件窗口（若 `models/` 同迁则 2 个，含停三宿主）。

**判决：否决**（成本 10 倍于收益，且直接撞 A-1 锚性约定与 §七 包边界权威面）。

---

### 3.4 对比矩阵

| 维度 | 甲档（两撤） | **乙档（两撤一收，推荐）** | 丙档（src/） |
|---|---|---|---|
| 仓根磁盘目录 | 24 → 22（清缓存 20） | **24 → 21** | 24 → 23（新增 `src/`，净减有限） |
| 受版本管理根级目录 | 14 → 12 | **14 → 12** | 14 → 11 + `src/` |
| 代码行改动 | 0 | **9 处 / 4 文件（3 常量＋6 路径字面，皆 `gateway/` 内，含已跟踪 `.bat` 的 GBK 字节面）** | ≥ 150 行 |
| 文档改动 | 0 | **2 件 3 处（`docs/STRUCTURE.md` ×2、`docs/watch-guard-contract.md` ×1；另 `.gitignore:33` 注释 1 行可选）** | 6 节 + README/INSTALL/多册 |
| 配置改动 | 0 | 0（`config.json` 无 logs 键） | 0–若干（路径键视方案） |
| 重启窗口 | 无 | **1 个（看门狗）** | ≥1（若含 models 则 2，且停三宿主） |
| STRUCTURE 改动节 | 无 | §一:14、§五:66 | §一/§二/§五/§六/§七 全片 |
| 白名单机检（11 行） | 不变 | 不变 | 视 `start*.bat` 去留 |
| 守卫册 | 基线既红（parity 93/1＝P1 blob pin；`selftest_watchdog.py` 93/2 或 94/1；`selftest_safeload_probe.py` 17/2；`selftest_watchdog_heartbeat.py` 12/0 绿；读数见 §3.1「守卫册基线」段）· **不新增红** | 同左（**回归四册**：parity（93/1）／`selftest_watchdog.py`（93/2 或 94/1）／`selftest_safeload_probe.py`（17/2）／`selftest_watchdog_heartbeat.py`（12/0），与基线对表一致；同票 2 判据 6） | 必扩大红面，须随改 |
| 票数 | 1 | **2** | 8–12 |
| 风险 | 零 | 低（模块常量＋窗口；探活机制现成） | 高（A-1 锚＋装载入口链＋junction） |

---

## 四 推荐与理由（不和稀泥）

**推荐乙档，即「两撤一收」：撤 `.playwright-cli/`、撤 `tools/`，收 `logs/` → `.work/logs`，清可选缓存。** 理由三条：

1. **对症**。用户的观感来源是「一眼扫过去十几个目录」，其中真正**不该在版本库里**的只有 `.playwright-cli/`（8 件工具快照，`83f08d8` 被 `git add .` 卷进去的副产物——现读 `.gitignore` 无行、STRUCTURE 无字面、全仓零引用，纯噪声）与 `tools/`（一次性脚本独占根位，且脚本缺省目标 `gateway/models` 已缺位＝**留着就是一枚会造错目录的定时器**）。`logs/` 是唯一「可收且有制度依据」的一处（票 3 把运行面归 `.work/`，STRUCTURE §一:14 自己已经写了「`.work/`（运行态账本/日志）」却又单列 `logs/`）。
2. **不越界**。其余 21 个目录逐项有合法身份（§二）：10 个点前缀目录里 9 个是常态/在册 ignore 域（`.git` `.venv` `.work` `.scratch` `.workbuddy` `.keys` `.archive` `.collab` `.pytest_cache`），6 个是 STRUCTURE 已登记交付区（`gateway/` `plugins/` `monitor/` `reporting/` `docs/` `models/`），2 个是验证面（`tests/` `eval/`），2 个是示例面（`config-examples/` `service-examples/`），1 个是历史面（`legacy/`）。**「Python 项目顶格放 `docs/`、`tests/`、包目录」不是不合理，是 flat layout 的常态**；本仓仓根受版本管理的 `.py` 仅 `bootstrap.py` 一枚，谈不上「平铺的多包」。
3. **明确不做什么，以及为什么**：
   - **不收示例目录进 `examples/`／`extras/`**：`service-examples/` 是**锚件**——VBS `:23-25` 自算「pkg ＝ 本 `.vbs` 所在目录的上一级」，往下挪一层就得改 VBS 的 `pkg` 计算；它是**用户指引面的具名路径**（`README.md:108`、`INSTALL.md:66` 都写「启动夹放指向 `service-examples/Token ledger watchdog.vbs` 的快捷方式」）。**本机现态不走 VBS（QA R-B-2 订正）**：用户启动夹现读唯一项 `Token Ledger 看门狗控制台.lnk` 指向 `gateway\watchdog-console.bat`（lnk 内嵌字符串现读 `gateway`＋`watchdog-console`、无 `service-examples`／`.vbs`；全用户启动夹仅 `desktop.ini`、HKCU/HKLM Run 无 Token Ledger 条目），旧 VBS 启动夹项已停用归档在 `legacy/startup_bat_backup_20261123/Token ledger watchdog.vbs.disabled.fromStartup`（git 在册）；**对端机按其自装方式可能指向该路径（仓外，未复算，O-7）**。⇒ 挪动＝VBS 锚重算＋文档指引失配＋对端机已装快捷方式不可控（VBS 注释 `:3-9`——原文在 `:8-9` 两行——专门写了「复制/挪位会破坏锚且静默失败」）。为省一个根目录去动开机自启锚＝不划算。`config-examples/` 只有 2 件，单独挪进 `examples/` 后容器里空荡，「根少一个目录」的收益不抵 **7 行**引用订正（`README.md:85,89,90,291` 4 行＋`MANIFEST.md:11,42,43` 3 行；QA O-6 现读）＋示例位置认知迁移。`legacy/` 是已裁定保留的历史面（`结构原则评估…:183`），挪进 `.archive/` 会因 `.archive/` 整体 gitignore 而掉出跟踪链、断历史；`eval/` 已按 G-2 入链并自带两册 README，69 MB 挪位置只是搬家不是收敛。
   - **不做 `src/`**（§3.3）：撞 A-1 锚性约定、扰 §七 包边界权威面、批改 130+ 测试断言行。
   - **不碰 `models/` 权重实体、`.keys/`、`.work/` 账本**（红线）。

---

## 五 合规路径（逐条对照 STRUCTURE.md）

| 条款 | 本设计的影响 | 结论 |
|---|---|---|
| §一 四区枚举（`:8-15`） | 乙档改 `:14` 一行（`logs/` 字面删除，`.work/` 行已含「日志」）；甲档零改 | 乙档：**订正 §一一行**；甲档：零改 |
| §二 delivery_paths 六区（`:19-30`） | 不动六区、不动「保留现位区」六项（`:29`）、不动模板例外（`:30`） | **零改** |
| §三 锚定行（`:32-34`） | `project_root: "."` 与 `.workbuddy/swb-anchor` 对等不变（`.workbuddy` 不动） | **零改** |
| §四 仓根白名单条款（`:36-52`） | 无仓根受版本管理文件增删；`.playwright-cli`／`tools`／`logs` 都是目录层；机检命令与排序集不动；**期望值仍 11 行**（现跑 12 行含 `config.json.example` 例外，去例外恰 11；D-5 已由 G-3 闭合） | **零改**，机检期望值**不变** |
| §五 目录语义表＋锚性约定（`:54-66`） | 乙档改 `:66` 锚性约定中 `logs` 子路径字面（锚根＝仓根不变）；`:64` 保留现位行零改 | 乙档：**一行字面订正** |
| §六 变更纪律（`:68-70`） | 三件动作都未「新目录／新仓根件／白名单增减」；本设计件＋票面声明即该条的履行凭证 | **零改**，票面须引本条 |
| §七.1–§七.7 包边界权威面（`:72-129`） | 不动三枚 `__init__.py`、不动 import 面、不动 parity 判据、不动 §七.6 机检表任何一行 | **零改** |
| §七.6 守卫册期望 | 注入点 14 行/11 文件（`grep -rn "sys.path.insert" gateway/ plugins/`）不受影响；相对 import 零命中不受影响；`p7_package_markers()` 扫 `gateway/__init__.py`＋`plugins/comfy_split/__init__.py` 两枚不受影响 | **本票不新增红**（基线既红＝parity P1 blob pin 与 watchdog/safeload 册，见 §3.1；须回归并与基线对表） |

---

## 六 可执行票拆分建议

### 票 1（必修，甲档施工）`TK-STRUCT-ROOT-CONVERGE-RETIRE-20261231-1`

- **写域（闭集）**
  - `.playwright-cli/` 整目录：8 件 `page-2026-12-15T*.yml` `git rm --cached`（磁盘保留或 `rm -rf` 整目录，票面写明）；3 件 `console-*.log` 无需处理（`.gitignore:20` 已忽略）
  - `.gitignore`：新增一行 `/.playwright-cli/`（附一行注释：工具产物目录，禁入链）
  - `tools/migrate-mmd-models.ps1` → `git mv` 至 `.collab/evidence/migrate-mmd-models.ps1`；迁后显式 `rmdir tools`（git 不跟踪空目录，不清则根下残留空目录）
  - 可选：`rm -rf __pycache__ .pytest_cache`（不入链动作）
  - **禁改**：全部 `.py`/`.bat`/`.sh`/`.json`/`.yaml`；`docs/STRUCTURE.md`；`tests/`；`MANIFEST.md`；`README.md`；`INSTALL.md`；`.collab/` 既有件
- **验收判据（可机检）**
  1. `git ls-files .playwright-cli` → 零行；`git check-ignore -v .playwright-cli` → 命中 `.gitignore` 新增行
  2. `git ls-files tools` → 零行；磁盘 `ls -1A tools \| wc -l`＝**0**（`git mv` 迁走唯一件后 git 不跟踪空目录，须由施工显式 `rmdir tools`，或本判据直接判「空目录」）；`git ls-files -s .collab/evidence/migrate-mmd-models.ps1` → blob 与迁前一致（`git log --format=%H -1 -- tools/migrate-mmd-models.ps1` 溯源）
  3. `git ls-files | grep -v / | grep -v '^config.json.example$' | wc -l` → **11**（§四机检原样）
  4. **索引口径**：`git rm --cached` 与 `git mv` 改的是**索引**，`git diff`（工作树↔索引）看不到 ⇒ 判据取索引口径且**必须排除治理面未跟踪件**（现读 `git status --porcelain` 已有 2 枚 `??`：本设计件＋QA 审计件，票 1 施工时可能再增审计/回流件——不排除会得 >10 行误判红，QA R-O-1）：`git status --porcelain -- ':!.collab/'`（或 `git status --porcelain` 后剔除 `.collab/` 行）期望 **10 行**＝8 行 `D  .playwright-cli/page-2026-12-15T*.yml` ＋1 行 `R  tools/migrate-mmd-models.ps1 -> .collab/evidence/migrate-mmd-models.ps1` ＋1 行 `M  .gitignore`（`git diff --cached --name-only` 同 10 条路径、其中 rename 只显新路径；`git diff --cached --name-status` 显 `R` 行）；另 `git diff --stat -- gateway plugins tests docs reporting monitor` → 空。**固定施工顺序**：先加 `.gitignore` 行 → 再 `git rm --cached` 8 件 → 再 `rm -rf .playwright-cli`（该顺序下 `git status --porcelain` 应无 `??` 行：被摘索引的 8 件成为 untracked 但命中新 `.gitignore` 行、3 件 `console-*.log` 命中 `.gitignore:20`；顺序颠倒会多出 `?? .playwright-cli/` 属正常，票面须写明所选顺序）
  5. `python tests/selftest_comfy_split_parity.py`（`.venv\Scripts\python.exe`）→ **与基线对表**：跑后仍 `93 passed, 1 failed`，唯一失败名仍 `P1 blob pin split_gateway.py`（本票零 `.py` 改动，读数应逐字不变；**不得写「全绿」**——基线既红见 §3.1）
  6. 全仓 grep 复发检查：`grep -rn "playwright-cli" --include="*.py" --include="*.bat" --include="*.md" gateway plugins docs tests reporting monitor README.md INSTALL.md` → 零命中（本票不新增引用）

### 票 2（乙档增量，含换件窗口）`TK-STRUCT-ROOT-CONVERGE-LOGS-20261231-1`

- **写域（闭集，行级；共 12 处 / 6 文件，计 `.gitignore` 注释则 13 处 / 7 文件）**
  - `gateway/ledger_watchdog.py:101`（`LOG_DIR` 常量）、`:97`（`# 包根＝config / .work/logs / relaunch-now.flag 三锚` 注释字面）、`:698`（注释路径字面）
  - `gateway/safeload_probe.py:46`（`LOG_PATH` 常量）、`:44`（`# 仓根＝config / .work/logs 两锚` 注释字面）、`:13`、`:29`（文档串路径字面）
  - `gateway/watchdog-launcher.py:28`（`LOG` 常量；死常量，改它仅一致性）
  - `gateway/watchdog-console.bat:12`（`echo` 文案 `logs/` → `.work/logs/`；**GBK+CRLF+`chcp 936`，须 GBK 字节面原地写回、BOM/换行保持，沿 `MANIFEST.md:551` 先例；禁 UTF-8 重存**）
  - `docs/STRUCTURE.md:14`（§一）、`:66`（§五锚性约定字面，改「`config` / `.work/logs` / `relaunch-now.flag` 三锚」斜杠分隔）
  - `docs/watch-guard-contract.md:36`
  - `.gitignore:33` 建议仅补注释（规则本体不动）；**不改**：`gateway/switch_proxy.py:392`（仅文件名无路径语义，登记一行）
  - **窗口动作（W1–W8 见 §3.2「窗口可执行序列」，票面逐字照录；含 R-O-5 的「窗内禁人为二次启动」半句）**：W1 停**全部** `ledger_watchdog.py` 实例并判零残留（现读 2 枚：70988→53292；`--lock-wait` 热备语义在 `ledger_watchdog.py:1366-1383`，禁逐停留 standby；自启链 `watchdog-console.bat:22 → watchdog-launcher.py:59-67` 锁占即 `sys.exit(0)`、无第三重替补；**W1–W5 窗内禁人为二次启动**）→ W2 判锁口 `43176` bind 成功（现读 BUSY `WinError 10048`）→ W3 `mkdir -p .work/logs`（现读缺位 `ls -d` rc=2）→ W4 `logs/*` 26 件 move 入 `.work/logs/` → W5 代码已改（本票写域 9 处代码行）→ W6 起看门狗 → W7 探活（`/health` 200＋`.work/logs/ledger-watchdog.log` 新 `heartbeat ok` 行）→ W8 收尾核对（根 `logs/` 仍缺位、`/ext.json` 可用、回流件登记读数）
  - **禁改**：`config.json`／`config.json.example`（现读无 logs 键）；`tests/`；`gateway/` 其余文件；`plugins/**`；`README.md`／`INSTALL.md`（现读零 `logs/` 字面）；`.collab/` 既有件；`.work/` 内既有账本
- **验收判据**
  1. `grep -rn 'PKG_ROOT, "logs"\|ROOT, "logs"\|"logs", "ledger-watchdog' gateway/ --include="*.py"` → 零命中（旧拼法绝迹；注意新写法 `".work", "logs"` 自身含 `"logs"` 段，故判据取「旧拼法零命中」而非「`"logs"` 零命中」）
  2. 三枚常量逐行（**判据命令须带行首锚**，QA R-B-1）：`grep -nE '^(LOG_DIR|LOG_PATH|LOG) = ' gateway/ledger_watchdog.py gateway/safeload_probe.py gateway/watchdog-launcher.py` → **恰 4 行**（`ledger_watchdog.py:101`、`ledger_watchdog.py:102`、`safeload_probe.py:46`、`watchdog-launcher.py:28`）；其中**三行改后含 `".work"` 字面**（`:101` `LOG_DIR`、`safeload_probe.py:46`、`watchdog-launcher.py:28`），`:102` 为派生行（`os.path.join(LOG_DIR, "ledger-watchdog.log")`，零改动、**不含 `".work"` 字面**——据实写明，不写「四行均含」）。**反例注**：不用行首锚的旧写法 `grep -n "LOG_DIR = \|LOG_PATH = \|^LOG = "` 会子串命中 `ledger_watchdog.py:103` 的 `_CRASH_LOG_PATH = …`（派生零改动行、不含 `".work"`）⇒ 得 5 行＝假红；普查时另取**字面面人工核对**：`grep -n 'logs' gateway/ledger_watchdog.py gateway/safeload_probe.py gateway/watchdog-launcher.py gateway/watchdog-console.bat gateway/switch_proxy.py` 的残存命中只允许落在（a）`.work/logs` 新组合、（b）`guard-%s.log` 之类无路径语义处、（c）`switch_proxy.py:392` 的纯文件名 `ledger-watchdog.log`（本票不改、已登记）、（d）**英文词形 `logs`／`re-logs`（无路径语义）**：`ledger_watchdog.py:231/232/462/946`、`switch_proxy.py:305`（QA R-O-2）四类；另注 `ledger_watchdog.py:101` 同行尾注现读含 `every log file lives under logs/`——该行本就在写域内，可顺手改成 `every log file lives under .work/logs/`（**同一行内改注释，不增写域行**）；不改亦落（a）（b）类，不判红；`ledger_watchdog.py:97`／`safeload_probe.py:44` 两行注释须已是新措辞（斜杠分隔三锚/两锚）
  3. 根 `logs/` 目录缺位；`.work/logs/` 下 26 件齐全（逐件名对账，`ledger-watchdog.log` 存在且 mtime 晚于 W6）；`git check-ignore -v .work/logs/x` 命中忽略规则（`.gitignore:16:.work/` 或 `:33:logs/`）
  4. 窗口探活：`GET /health` 200；`grep -c "heartbeat ok" .work/logs/ledger-watchdog.log` 在 W6 后递增；`python gateway/safeload_probe.py` 心跳臂 PASS（`:13` 判据现成）。**副作用注记（QA O-5）**：该探针第 ③ 臂会 `touch relaunch-now.flag`（`gateway/safeload_probe.py:140-175`；docstring `:16-19`；`--wake-timeout-s` 缺省 15s），**非纯只读探针**，只能在换件窗口内跑，禁在非窗口期当只读检查误跑（跑后根下会留 `relaunch-now.flag`，属 `.gitignore:22` 已忽略件）
  5. §四机检仍 11 行；`grep -rn "sys.path.insert" gateway/ plugins/ --include="*.py" | wc -l` → 14；`grep -rln … | wc -l` → 11；`grep -rn '^from \.' gateway/ plugins/ --include="*.py"` → 零命中
  6. **守卫册回归＝与基线对表（禁写「全绿／零红」）**：跑 `tests/selftest_comfy_split_parity.py`（基线 93/1·P1 blob pin）、`tests/selftest_watchdog.py`（基线 93/2 或 94/1）、`tests/selftest_safeload_probe.py`（基线 17/2，`.venv` 缺 `aiohttp` 邻册级联）、`tests/selftest_watchdog_heartbeat.py`（基线 12/0）→ 跑后逐册 PASS/FAIL 计数与失败名**与基线一致＝不新增红**；回流件须登记跑册解释器（`.venv\Scripts\python.exe`／`C:\ProgramData\anaconda3\python.exe` 两读数分列）
  7. `git diff --name-only` ⊂ **6 文件**（`gateway/ledger_watchdog.py`／`gateway/safeload_probe.py`／`gateway/watchdog-launcher.py`／`gateway/watchdog-console.bat`／`docs/STRUCTURE.md`／`docs/watch-guard-contract.md`；计 `.gitignore:33` 注释则 7 件）；共 12 处 / 6 文件（见 §3.2 改动面表逐行）；**零 `.json` 改动**；`git diff --stat -- plugins tests reporting monitor models` → 空；`git diff -- gateway/watchdog-console.bat` 须逐字节核 GBK/CRLF 未变（`file`/`git diff --numstat` 无整文件重写迹象）

### 票 3（建议另立，不与结构票混）`TK-STRUCT-DRIFT-FIX-DATA-LEGACY-20261231-1`

- 处置 §1.1 的 F-1/F-2/F-3/F-4（旧口径计数：`data/` 斜杠 16 处＋`@here/data` 等无斜杠 3 处＝**19 处**，另 `legacy/README.md` 指针 2 处＝21 处）。**写域（逐行）**：`README.md` **8 行**（`:68,76,83,156,157,158,182,262`）、`INSTALL.md` **4 行**（`:36,60,84,103`）、`docs/product-requirements.md` **3 行**（`:26,27,28`）、`service-examples/token-ledger.service:14-15`、`service-examples/com.token.ledger.plist:20,22`、`docs/README.md:1`（标题去 `legacy/` 前缀或标注来源）、`bootstrap.py:69`（缺省 `"@here/data"` → `"@here/.work/ledger"`）。
- **零重启、零行为变更**（`bootstrap.py:69` 是 config 缺 `out_dir` 时的兜底默认值，现读 `config.json:4` 已显式为 `@here/.work/ledger`）。**验收（pattern 须覆盖 §1.1 F-4 自身列举的两类写法，否则会「零命中＝假通过」而 `@here/data` 仍在——QA B-8）**：`grep -rnE 'data/|@here/data|@pkg/data|~/data' README.md INSTALL.md docs/product-requirements.md service-examples/` → 零命中；`grep -rn "@here/data" bootstrap.py`（**单件命令**，QA R-O-8：不得与 `gateway/paths.py` 同批跑，否则输出含 `gateway/paths.py:7` 一行、读数非零）→ 零命中；**`gateway/paths.py` 不列入本判据**——其 `:7` 含 `@here/data -> <directory containing the config file>/data` 属 docstring 示例、在该件禁改面内，**允许留**（另列「允许留」清单：`gateway/paths.py:7`）；`grep -rn "legacy/README.md" README.md INSTALL.md docs/` 零命中；`python bootstrap.py --check` 退出码 0。**假阳性豁免**：`README.md:168` 的 `usage-data.js` 不含 `data/` 斜杠，不在上述 pattern 射程（若用 `data` 宽 pattern 须排除该行）。
- 说明：F-4 类文档订正**不影响**票 1/票 2 任何断言，三者写域零交叠，可并行提交，但**入链顺序建议 1 → 2 → 3**（结构先稳、指针后修）。

---

## 七 风险与出界

| 风险 | 防线 |
|---|---|
| 施工席顺手扩面（改代码/改配置/挪示例目录/顺手清 `legacy` 或 `eval`） | 三票写域闭集逐文件逐行写死；QA 以 `git diff --cached --name-only`＋`git status --porcelain` 落闭集外即判红（票 1 的 `git rm --cached`／`git mv` 只看索引，`git diff` 看不到——见票 1 判据 4） |
| 乙档在线搬迁造成「旧进程写已空 `logs/`」幽灵日志 | **W1 停全部实例（现读 2 枚 70988→53292；`--lock-wait` 热备不得留）→ 判进程、锁口（`43176` 现读 BUSY）→ `mkdir .work/logs`（现读缺位）→ move → 代码 → 起 → 探活**（§3.2 W1–W8）；禁文件先迁代码后改的中间态（G-13 §2.3 判词沿用；残留实例 `open(..., "a")` 即建文件＝`ledger_watchdog.py:190`） |
| `logs/` 搬迁漏改一处 → 探活心跳断代误报 | `gateway/safeload_probe.py` 心跳尾读机制现成；票 2 验收 #4 强制跑该探针 |
| 撤 `.playwright-cli` 被误当作「删证据」 | 8 件是 playwright 页面快照（2026-12-15 调试副产物），`git log` 可溯源 `83f08d8`；若主理人判需留证，退路＝`git mv` 入 `.collab/evidence/`（不删）——二选一由主理人裁，默认删 |
| `tools/` 脚本归档后被误当可复用工具 | 归档时票面与回流件登记一行「脚本默认目标 `gateway/models` 已失效（票 2 提升后模型树在仓根 `models/`）；归档仅存历史，禁再执行」 |
| 本票被当作「已批准改根目录布局」的通行证 | 本件只覆盖三处动作；其它任何根目录增删仍须另过 §六（架构席票面声明＋放行） |

**本票不含（出界声明）**：`src/` 分层；`gateway/`／`plugins/`／`monitor/`／`reporting/`／`models/`／`docs/`／`tests/`／`eval/`／`legacy/`／`config-examples/`／`service-examples/` 的迁移；`models/` 权重实体与宿主 junction；`.keys/` 凭据；`.work/` 账本；`config.json` 任何键；`§1.1` 漂移 F-1～F-4 的正文订正（归票 3）；`.collab/` 既有件回改。

---

## 八 与其它权威件的引用关系

| 权威件 | 关系 |
|---|---|
| `docs/STRUCTURE.md` | 布局与包边界唯一规范真源；本件提出的改动仅 §一:14 与 §五:66 两行字面（乙档），施工票另立 |
| `.collab/decisions/RELEASE-OPS-1123-ROOTLAYOUT-T1.md` | 2026-11-23 分层放行件（白名单九件→起点）；本票不改白名单、不改该先例裁定 |
| `.collab/architect/结构原则评估-models-plugins-data-archive-20261230.md` | 票 3「运行面归 `.work/`」裁定（L173-177）＝乙档收 `logs/` 的制度依据；L183「`legacy/` 历史面保留」＝本件不动 `legacy/` 的依据。**冲突登记（QA O-1）**：该件 L183 目标树把 `tools/` 列在「不变」一行，本件撤 `tools/`＝**覆盖该行**；该件非规范真源（布局真源＝`docs/STRUCTURE.md`，其中 `tools/` 零字面登记），票 1 票面须引本行并注明覆盖关系 |
| `.collab/architect/G-12-structure-expand-design-20261231.md` | §七 包边界权威面的设立件；本件零触其任一断言 |
| `.collab/architect/G-13-scatter-cleanup-design-20261231.md` | 两处先例：§2.2 `git mv` 入 `.collab/evidence/` 保跟踪；§2.3 模块级常量「同窗原子＋窗口后探活」判词 |
| `.collab/audits/治理盘点-落盘错位与分包模块划分-20261230.md` | L-04/L-15/L-16/L-17 散件盘点的后续承接；本件把「根级散件」一并收口 |

---

投递前对账：本件未引用 claim 登记表（claim-commitment-governance `templates/claim-register.md` 实例件）内主张，全部锚点为本仓文件/行号现读复算；按义务面如实登记缺槽行例外——内部架构设计件，不外发、不引用外部契约主张。

---

## 订正记录（第一轮 · 盲审）

2026-12-31 依 QA 盲审 `.collab/audits/QA-ROOT-CONVERGE-DESIGN-20261231.md`（`ROOT-CONVERGE-DESIGN-QA: FAIL-带必改`，必改 8 条 · 观察 7 条）**原地订正**（原文件改，不另起 v2）；**结构方案（乙档两撤一收 · 丙档否决）与三票拆分口径不变**，只改事实/写域/判据。行号＝订正前设计件行号（与审计件编号一致）。

### 必改 8 条（逐条对位）

| # | 原位置（订正前行号） | 改前 | 改后 |
|---|---|---|---|
| B-1 | §3.1 合规路径（L112）／§3.2 合规路径（L160）／§3.4 矩阵「守卫册」行（L216）／票 1 判据 5（L265）／票 2 判据 6（L285）；另 §〇 第 4 条 | 「守卫册**零红**」「`selftest_comfy_split_parity.py` 全绿」「→ 全绿」「零红｜零红」 | 五处一律换为**实测基线**：parity `93 passed, 1 failed`（红项 `P1 blob pin split_gateway.py`；钉在 `tests/selftest_comfy_split_parity.py:960`＝`46ef4c7a…`、`git ls-files -s` index blob＝`7c0313b3…` 不等；归因 `d3d749a` 改该件 4 行而 parity 零 diff）；`selftest_watchdog.py` 93/2（.venv）或 94/1（anaconda）；`selftest_safeload_probe.py` 17/2（.venv 缺 `aiohttp` 邻册级联）；`selftest_watchdog_heartbeat.py` 12/0。定性「**既存红、非本票引入、本票不处置**（另立缺陷票登记：parity P1 钉随滚归 `plugins/comfy_split/**`＋parity 钉的票，不在本票写域）」；验收改「**与基线对表一致＝不新增红**」＋注明跑册解释器；删「全绿／零红」字样 |
| B-2 | §3.2 改动面「窗口动作」行（L147）／票 2 写域（L277）／§七 风险表（L301） | 「① 停看门狗 → ② 移日志 → ③ 代码已改 → ④ 起 → ⑤ 探活」 | 新增 §3.2「**窗口可执行序列**」W1–W8 表（票 2 照录）：W1 停**全部** `ledger_watchdog.py` 实例（现读在岗 2 枚：70988 `.venv` → 53292 anaconda，创建时间同 2026-12-26 05:35:48；`--lock-wait` 热备语义引 `ledger_watchdog.py:1366-1383`＋VBS `:12-14`，**禁逐停留 standby**）＋判零残留（进程计数＝0）→ W2 判锁口 `127.0.0.1:43176` bind 成功（现读 BUSY `WinError 10048`）→ W3 mkdir → W4 move → W5 代码 → W6 起 → W7 探活 → W8 收尾核对；§七 风险行同改 |
| B-3 | §3.2 目标树 `logs/` 注释（L130）／窗口动作（L147）／票 2（L277） | 「由 ledger_watchdog.py 自动 makedirs」暗示可后置 | 改「**现读 `.work/logs` 缺位**（`ls -d .work/logs` rc=2；`ls -1A .work`＝`bench_out/cache/comfy-split-leg/facade_cache/facade_profile_events.jsonl/ledger` 无 logs）→ 窗口 **W3 显式 `mkdir -p .work/logs`（或整目录 `mv logs .work/logs`）**；`ledger_watchdog.py:104` 的 makedirs 只在改码后起看门狗时才跑＝**启动后兜底，非迁移前置**」 |
| B-4 | §3.2 改动面表（L138-142）／代码面计数（L152）／§3.4 矩阵「代码行改动」（L210）／票 2 写域（L271-273）＋判据 2（L281） | 漏 3 处路径字面；计「3 行常量＋3 处字面＝6 行」；判据 2 人工核对口径与写域矛盾 | 改动面表**新增 3 行**：① `gateway/ledger_watchdog.py:97` 注释 `# 包根＝config/logs/flag 锚` → `# 包根＝config / .work/logs / relaunch-now.flag 三锚`；② `gateway/safeload_probe.py:44` 注释 `# 仓根＝config/logs 锚` → `# 仓根＝config / .work/logs 两锚`；③ `gateway/watchdog-console.bat:12` `echo …（含 config.json 和 logs/ 的那一份）。` → `…（含 config.json 和 .work/logs/ 的那一份）。`（**GBK+CRLF+`chcp 936`，须 GBK 字节面原地写回、BOM/换行保持，沿 `MANIFEST.md:551` 先例，禁 UTF-8 重存**）。另明写 `gateway/switch_proxy.py:392` **不改**（仅文件名无路径语义）＋一行登记。计数改：代码 **9 处 / 4 文件**（3 常量＋6 路径字面，皆 `gateway/` 内）、文档 **3 处 / 2 文件**（`STRUCTURE.md:14,66`、`watch-guard-contract.md:36`）、合计 **12 处 / 6 文件**（计 `.gitignore:33` 注释＝13 处 / 7 文件）；票 2 判据 2 改「残存 `logs` 命中只允许三类（`.work/logs` 新组合／无路径语义的 `guard-%s.log` 类／`switch_proxy.py:392` 纯文件名），逐行人工核对」 |
| B-5 | 票 1 判据 4（L264）／判据 2（L262） | `git diff --name-only`；`ls tools → 缺位` | 判据 4 改 **`git diff --cached --name-only`**（`git rm --cached`／`git mv` 改的是索引，`git diff` 看不到＝原判据恒过）＋期望 **10 行**（8 行 `D .playwright-cli/page-…yml`／1 行 `R tools/migrate-mmd-models.ps1 -> .collab/evidence/migrate-mmd-models.ps1`／1 行 `M .gitignore`）＋**固定施工顺序**（先加 `.gitignore` 行 → 再 `git rm --cached` → 再 `rm -rf`）＋该顺序下 `git status --porcelain` 无 `??` 的说明；判据 2 改 `git ls-files tools` 零行 ＋ `ls -1A tools \| wc -l`＝**0**（须显式 `rmdir tools`，写域行与判据同步补） |
| B-6 | §二 行 12 `gateway/` 关键事实（L66） | 「18 枚 `.py`＋`__init__.py`＋`benchmark-registry.json`＋`watchdog-console.bat`」（读作 21） | 改「**18 枚 `.py`（含 `__init__.py`）＋ `benchmark-registry.json` ＋ `watchdog-console.bat` ＝ 20**」（`git ls-files gateway` 20 行、`grep -c '\.py$'` 18 行；并引 `docs/STRUCTURE.md:58` 同口径） |
| B-7 | 五处：L29／L185（两处）／L190／L229 | ① 脚本「正文第 **4** 条」；② VBS `:36` 拼 `gateway\ledger_watchdog.py`；③ `.service:9` 为绝对 `/opt/...`；④ `.service:10` `WorkingDirectory`；⑤ VBS 注释 `:8-11` | ① 改「正文枚举**第 3 条**（`:12`）」（另补 `:27-28` 两参数缺省）；② 改「`:32` 拼装、`:33` 为 `shell.Run`，该件共 33 行」；③ 改「`.service:11`（`ExecStart`），`:9` 是 `WorkingDirectory`」；④ 改「`.service:9`」；⑤ 改「VBS 注释 `:3-9`（原文在 `:8-9` 两行）」 |
| B-8 | §1.1 F-4 行（L45）／票 3 写域＋验收（L290-291） | 「共 19 处」无计数口径；验收 pattern 仅 `data/`（抓不到 `@here/data`） | F-4 补口径：**`data/` 斜杠 16 处**（README 6 行：`:68,156,157,158,182,262`；INSTALL 3 行：`:36,84,103`；`docs/product-requirements.md` 3 行：`:26-28`；service 样例 4 处）**＋无斜杠 token 3 处**（`README.md:76`、`README.md:83`、`INSTALL.md:60`）＝19，并注 `README.md:158` 同行含 `usage-data.js` 但计入口径为 `data/usage-report.html`；票 3 写域改逐行（README **8 行**含 `:76,83`、INSTALL **4 行**含 `:60`、product-requirements 3 行、service 4 处、`docs/README.md:1`、`bootstrap.py:69`）；验收 pattern 改 `grep -rnE 'data/\|@here/data\|@pkg/data\|~/data' …` ＋ `bootstrap.py` 侧 `@here/data` 零命中 ＋注 `README.md:168` `usage-data.js` 不在 `data/` 射程（宽 pattern 才需排除） |

### 观察 7 条（采纳）

- **O-1**：§八「结构原则评估」行补冲突登记——该件 L183 目标树把 `tools/` 列在「不变」，本件撤 `tools/`＝覆盖该行；该件非规范真源（真源 `docs/STRUCTURE.md` 中 `tools/` 零字面），票 1 票面须引本行。
- **O-2**：§3.2 与 §五表 `STRUCTURE.md:66` 改写措辞改为「`config` / `.work/logs` / `relaunch-now.flag` 三锚」（斜杠分隔防连读）；原句「全部上溯锚**包根**＝仓根」零改；票 2 写域同步。
- **O-3**：§3.2 改动面与票 2 写域对 `gateway/watchdog-launcher.py:28` 如实标注「本文件内死常量（`grep -n "LOG"` 仅此一行、零消费），改它＝一致性、不改行为」。
- **O-4**：票 2 判据 7 由「8 文件」改「**6 文件**（计 `.gitignore:33` 注释＝7 件）／12 处」。
- **O-5**：票 2 判据 4 补副作用注记——`gateway/safeload_probe.py` 第 ③ 臂会 `touch relaunch-now.flag`（`:140-175`；docstring `:16-19`；`--wake-timeout-s` 缺省 15s），**非纯只读探针**，只可窗口内跑。
- **O-6**：§四 `config-examples/` 引用面计数改「**7 行**（`README.md:85,89,90,291` 4＋`MANIFEST.md:11,42,43` 3）」。
- **O-7**：§二 `models/` 行、§3.3 权重寻址行、§3.2 残余风险行三处标明「仓外宿主面／外部环境假设＝本席只读范围内不可复算、未采信为已核」。

### 本席本轮独立复核（不照抄审计件）

- 已自算：`git ls-files gateway`＝20／`.py`＝18；`tests/selftest_comfy_split_parity.py:960` 钉值 `46ef4c7a…` 与 `git ls-files -s plugins/comfy_split/split_gateway.py` blob `7c0313b3…` 不等；`git show --stat d3d749a` 改 `split_gateway.py` 4 行、`-- tests/selftest_comfy_split_parity.py` 零 diff；`ledger_watchdog.py:97`／`safeload_probe.py:44`／`watchdog-console.bat:12`／`switch_proxy.py:392` 逐行文本；VBS 33 行（`:23-25` 锚算、`:32` 拼装、`:33` run）；`.service:9/:11/:14-15`；脚本 `:12` 为枚举第 3 条；`tasklist` 见 2 枚 python 常驻（与审计件 pid 读数同源）；`.work/logs` 缺位；python 精确计数 F-4（README 6+2／INSTALL 3+1／pr 3＝19）；`README.md:168` 含 `usage-data.js` 无 `data/`。
- 采自审计件（本席未复跑，仅引其读数据）：四册 selftest 的 PASS/FAIL 数目（如实标注来源）；`127.0.0.1:43176` bind BUSY 探测读数。

---

## 订正记录（第二轮 · 复验）

2026-12-31 依 QA 复验 `.collab/audits/QA-ROOT-CONVERGE-REVERIFY-20261231.md`（`ROOT-CONVERGE-REVERIFY: FAIL-带必改`，必改 2 条 · 观察 8 条）**原地订正**（原文件改，不另起 v3）；**结构方案（乙档两撤一收 · 丙档否决）、三票拆分、12 处/6 文件写域口径均不变**，只改事实与判据命令读数。行号＝本轮订正前设计件行号（＝复验审计件所引的订正后行号，两轮对表基准一致）。

### 必改 2 条（逐条对位）

| # | 原位置（订正前行号） | 改前 | 改后 |
|---|---|---|---|
| R-B-1 | 票 2 判据 2（L303） | 命令 `grep -n "LOG_DIR = \|LOG_PATH = \|^LOG = " …`（第三段 `LOG_PATH = ` 无词边界）＋「→ **恰 4 行**（`ledger_watchdog.py:101`/`:102`、`safeload_probe.py:46`、`watchdog-launcher.py:28`），**均含 `".work"`**」——该命令实跑 **5 行**（子串命中 `ledger_watchdog.py:103` `_CRASH_LOG_PATH = …`，该行按改动面表为零改动派生行、不含 `.work`）＝按现文跑必假红 | 命令改**带行首锚**：`grep -nE '^(LOG_DIR\|LOG_PATH\|LOG) = ' gateway/ledger_watchdog.py gateway/safeload_probe.py gateway/watchdog-launcher.py` → **恰 4 行**（`ledger_watchdog.py:101`、`:102`、`safeload_probe.py:46`、`watchdog-launcher.py:28`）；改后**三行含 `".work"` 字面**（`:101`、`safeload_probe.py:46`、`watchdog-launcher.py:28`）、`:102` 为派生行（`os.path.join(LOG_DIR, "ledger-watchdog.log")`，零改动、**不含 `".work"` 字面**——据实写明，不写「四行均含」）；补**反例注**：旧无锚写法会子串命中 `:103` 得 5 行＝假红 |
| R-B-2 | §四 理由 3「不收示例目录」行（L250） | 「…且**本机与对端机的 Windows 启动夹快捷方式指向的就是 `service-examples\Token ledger watchdog.vbs` 这条路径**（README:108、INSTALL:66），挪动＝下次开机自启静默失效」——「本机」半句现读可证否 | 改实为：**本机现态不走 VBS**——用户启动夹现读唯一项 `Token Ledger 看门狗控制台.lnk` → `gateway\watchdog-console.bat`（lnk 内嵌字符串现读 `gateway`＋`watchdog-console`，无 `service-examples`／`.vbs`；全用户启动夹仅 `desktop.ini`、HKCU/HKLM Run 无 Token Ledger 条目）；旧 VBS 启动夹项已停用归档 `legacy/startup_bat_backup_20261123/Token ledger watchdog.vbs.disabled.fromStartup`（git 在册）；**对端机按其自装方式可能指向（仓外，未复算，O-7）**。`README.md:108`／`INSTALL.md:66` 降为「**用户指引面**」而非本机现态。**结论方向不变**（仍不动 `service-examples/`：VBS `:23-25` 自算 `pkg` 锚＋文档指引面＋对端机不可控）；附带把「自启实走 `watchdog-console.bat:22 → watchdog-launcher.py`、锁占即 `sys.exit(0)`」写进 W1 作对本票有利的现读依据 |

### 观察 8 条（逐条采纳，写明落点）

- **R-O-1（票 1 判据 4，L285）**：期望 10 行前加**治理面排除**——`git status --porcelain -- ':!.collab/'`（或后剔除 `.collab/` 行），并写明现读已有 2 枚 `??`（本设计件＋QA 审计件）、施工时可能再增审计/回流件，不排除必得 >10 行假红。
- **R-O-2（票 2 判据 2 白名单，L303）**：残存 `logs` 允许类补第四类「（d）英文词形 `logs`／`re-logs`（无路径语义）：`ledger_watchdog.py:231/232/462/946`、`switch_proxy.py:305`」（本轮自算复现：`:231 re-logs at most once`、`:232 logs immediately`、`:462 them in logs so every view`、`:946 additionally logs one`、`switch_proxy.py:305 only logs on completion`）；另注 `ledger_watchdog.py:101` 同行尾注 `every log file lives under logs/` 属写域内同行可顺手改、亦可留。
- **R-O-3（§一 `legacy/` 行，L31）**：未跟踪件改「**磁盘另有 2 件未跟踪**（均命中 `.gitignore:29 *.bak-*`）＝顶层 `comfy_watchdog.py.bak-pre-stagger` ＋嵌套 `startup_bat_backup_20261123/Token Ledger 看门狗控制台.bat.bak-rev17d.fromStartup`」（本轮自算复现）。
- **R-O-4（订正记录行号列，L356-365）**：原 324 行版本**无 `*.pre-*` 留档、不可复原**（如实登记，不追溯补造）。**今后口径**：再原地订正前先落 `.collab/architect/<件名>.pre-<票号>.md`（`.gitignore:30 *.pre-*` 在册，不入链、不扰 porcelain）；本轮的可二次对账性由第三方留痕支撑——复验审计件头部已记「订正后 380 行／前一轮 324 行」及其所引各行号（L303/L250/L285/L31/L162/L67/L28/L313/L356-365），本记录表「订正前行号」即与该审计件同行号同源。
- **R-O-5（W1 行，L162）**：补「**窗口内禁人为二次启动**」——W1–W5 期间不得双击 `start.bat`／`gateway/watchdog-console.bat`／启动夹快捷方式、亦不得让机器开机自启，否则以**旧常量**起回看门狗并重建根 `logs/`（`ledger_watchdog.py:190` open 即建文件）；票 2 写域「窗口动作」行同步加半句照录。
- **R-O-6（§二 `plugins/` 行，L67）**：关键事实改「**19 枚 `.py`**（`git ls-files plugins \| grep -c '\.py$'` ＝19）＝`plugins/__init__.py`（15 行）＋`plugins/llm_probe.py`＋`comfy_split/` 17 枚 `.py`」（`docs/STRUCTURE.md` §七.1 同口径「`llm_probe` + `comfy_split/`」）。
- **R-O-7（§一 `.playwright-cli` 行 L28／§二 行 9 L63）**：日期口径拆开写「快照日 2026-12-15／入链提交 `83f08d8`（2026-12-16，`git log -1 --format=%ad --date=iso` 现读 `2026-12-16 20:21:20 +0800`，主题 `TK-UNIGW-TSPLIT-20261216-1`）」（本轮自算复现），不再以「（2026-12-15）」笼统标注提交。
- **R-O-8（票 3 验收，L313）**：`@here/data` 判据**拆单件命令** `grep -rn "@here/data" bootstrap.py` → 零命中（不与 `gateway/paths.py` 同批跑，同批必输出 `paths.py:7` 一行＝读数非零）；`gateway/paths.py:7` 改列**「允许留」清单**（docstring 示例、属该件禁改面）。

### 本轮顺带补实的两处（非审计件要求，防施工席误读）

- **W2 行（L163）**：补「该口 bind-only、非 listen，**`netstat` 不列该口，不得拿 `netstat` 空行当已空闲旁证**」（复验审计件 §四 同判）。
- **W7 行（L168）**：心跳行出处补锚 `gateway/ledger_watchdog.py:1453`（本轮自算现读 `log_fn("heartbeat ok: probe %d up, guards=%d, cycle=%d"`）＋探针侧 `HEARTBEAT_NEEDLE` `gateway/safeload_probe.py:58`。

### 本席本轮独立复核（不照抄审计件，逐条自跑）

- `grep -nE '^(LOG_DIR|LOG_PATH|LOG) = '` 三件 → **4 行**（`:101` `LOG_DIR`、`:102` `LOG_PATH`、`safeload_probe.py:46`、`watchdog-launcher.py:28`）；旧无锚命令同批 → **5 行**（含 `:103` `_CRASH_LOG_PATH`）——R-B-1 改法①自验成立。
- `grep -n 'logs' gateway/ledger_watchdog.py` → `:97 :101 :231 :232 :462 :698 :946`；`gateway/switch_proxy.py` → `:305 :392`——与白名单 (a)(b)(c)(d) 四类逐行对上（R-O-2 自验）。
- `sed -n '1453p' gateway/ledger_watchdog.py`、`sed -n '58,60p' gateway/safeload_probe.py`（`HEARTBEAT_NEEDLE`／`WAKE_NEEDLE`）现读在位。
- `git status --porcelain` 现读 3 行（本设计件、盲审件、复验件，均 `??`，均在 `.collab/`）——即票 1 判据 4 的排除写法 (R-O-1) 的必要性自证；本设计件自身为其中一行，本轮未动任何其它文件。
- 采自审计件（本席未复跑，仅引其读数并如实标注来源）：启动夹 lnk 内嵌字符串、注册表现读、`83f08d8` 提交时间（此项我亦自跑复核一致）、四册 selftest 重跑读数、bind `10048` 探测。

投递前对账：本记录同本件正文口径——未引用 claim 登记表内主张，全部锚点为本仓文件/行号/命令现读；内部架构设计件，不外发。

---

## 订正记录（第三轮 · 复验2）

2026-12-31 依 QA 第二轮复验 `.collab/audits/QA-ROOT-CONVERGE-REVERIFY2-20261231.md`（`ROOT-CONVERGE-REVERIFY2: FAIL-带必改`，必改 1 条 · 观察 5 条）**原地订正**（原文件改，不另起 v4）；**结构方案（乙档两撤一收 · 丙档否决）、三票拆分、写域 12 处 / 6 文件口径均不变**，只改结论面数字与口径措辞。行号＝本轮订正前设计件行号（＝419 行版本、复验2 审计件所引同行号）。

### 必改 1 条（对位）

| # | 原位置（订正前行号） | 改前 | 改后 |
|---|---|---|---|
| R2-B-1 | §〇 第 3 条（L13） | 「代价＝**3 行代码**＋1 个换件窗口」——「3」只数了常量条数（`ledger_watchdog.py:101`、`safeload_probe.py:46`、`watchdog-launcher.py:28`），与同件四处「**9 处 / 4 文件**」（L166 W5／L173 迁移代价／L231 §3.4 矩阵／L291 票 2 写域）相撞（与首轮 B-6 同类：同一标的两个数，按「3 行」理解会漏 6 处路径字面） | 改「代价＝**9 处 / 4 文件代码**（3 常量＋6 路径字面）＋**3 处 / 2 文件文档**（`docs/STRUCTURE.md:14,66`、`docs/watch-guard-contract.md:36`）＋**1 个换件窗口**」，并就地加注「（QA R2-B-1：旧文本写「3 行代码」＝只数了常量条数，已订正）」；结论句「**不做无窗口的在线搬迁**」与 G-13 同形制括注零改 |

### 观察 5 条（逐条采纳，写明落点）

- **R2-O-1（§二 row 23，L77）**：「3 处代码锚」改「**3 处常量锚**…——**改写面＝3 常量＋6 路径字面＝9 处 / 4 文件，逐行见 §3.2 W5 写域**（本行的「3 处」只数常量个，非改动量）」，并补「**`watchdog-launcher.py:28` 为该件死常量**（`grep -n "LOG"` 仅此一行、零消费，改它仅一致性、不改行为）」——与 §3.2 表（O-3 标注）口径统一。
- **R2-O-2（`--lock-wait` 块起锚）**：三处引用**统一为 `gateway/ledger_watchdog.py:1366-1383`**（改前：L162 W1 写 `:1365-1383`、L299 票 2 写域写 `:1365-1383`、L359 第一轮记录写 `:1367-1383`）。本轮自核现读：`:1366-1368` 为注释（Keep `lock` alive…／`--lock-wait > 0` 接管说明）、`:1369` `deadline = time.monotonic() + max(0.0, args.lock_wait)`、`:1371` `while True`、`:1383` `time.sleep(0.25)`——块跨 `:1366-1383`。
- **R2-O-3（§3.4 矩阵「守卫册」行，L237）**：「回归 parity＋watchdog **三册**」改「**回归四册**：parity（93/1）／`selftest_watchdog.py`（93/2 或 94/1）／`selftest_safeload_probe.py`（17/2）／`selftest_watchdog_heartbeat.py`（12/0），与基线对表一致；同票 2 判据 6」；同行左栏「基线既红」亦据实补全四册读数并标注 `selftest_watchdog_heartbeat.py` **12/0 绿**（不把绿册写进「亦红」）。
- **R2-O-4（订正记录标题，L350）**：首轮标题改 `## 订正记录（第一轮 · 盲审）`，与 `## 订正记录（第二轮 · 复验）` 对称；本记录为 `## 订正记录（第三轮 · 复验2）`。
- **R2-O-5（时点读数，L30／L77）**：两处「最新 16:34 在写」后加「**写作时点读数**」——L30 加括注「（写作时点读数；该件为活件、随看门狗持续追加，复核时 mtime 只应更晚）」，L77 加「（**写作时点读数**，活件）」。**「在写」这一定性不改写**（它是 W1 必要性的正面证据）。

### 本席本轮独立复核（不照抄审计件）

- `sed -n '1366,1368p;1369p;1371p;1383p' gateway/ledger_watchdog.py` 现读＝块跨 `:1366-1383`（起于注释行、终于 `time.sleep(0.25)`）——三处引用统一后与本席自核一致。
- 起锚写法：正文（§〇–§八）`grep -o "136[5-7]-1383"` 现读＝**仅 `1366-1383` 两处（L162 W1／L299 票 2 写域）**，`:1365-`／`:1367-` 旧写法正文零残留；第一轮记录内那处引文亦已归一（订正记录引「改前」的命中不计数）。
- 正文（§〇–§八）`grep -n "3 行代码"` **零命中**（旧数字已清；命中仅落在本订正记录内，属引「改前」）；「9 处 / 4 文件」正文现读五处同值（§〇 第 3 条／W5／迁移代价／§3.4 矩阵／票 2 写域），不再有第二个数。
- 正文与订正记录均仍无「零红／全绿」断言性残留（命中的均为禁令句与订正记录引「改前」）。
- `git status --porcelain` 本轮落盘后现读＝**4 行**，全为 `.collab/` 下 `??`（设计件＋盲审件＋复验件＋复验2 件），无 `M`/`A`/`D`——红线自证：本轮只改本设计件。

投递前对账：本记录同本件正文口径——未引用 claim 登记表内主张，全部锚点为本仓文件/行号/命令现读；内部架构设计件，不外发。
