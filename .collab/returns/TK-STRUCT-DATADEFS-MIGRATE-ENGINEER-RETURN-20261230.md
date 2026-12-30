# 施工回执：TK-STRUCT-DATADEFS-MIGRATE-20261230-1（票 4 data-defs/ 逐文件迁移）

- 施工席：data-defs-migrate-eng（software-team-engineer 工程师席）
- 日期：2026-12-30
- 基线：`19adcdd`（票 1 QA 验收 PASS-带必改）→ 任务一提交 `46a8ba7`（归属修正件）→ 本票单提交 `0e00a9d`
- 唯一依据：拆票 v2.1 票 4 全文（`.collab/architect/结构原则拆票-models-plugins-data-archive-20261230-v2.1.md`，472 行 / 50,495 B，sha256 `7ff96146b3f9790c7985b5cf8dc60afd8590ae9806ea731d6d66086e4e62341f`，现读一致）。施工前已 Read 票 4 全文与票 1 QA 验收报告（107 行 / 16,575 B，sha256 `8d884896395303d3494432f37b2d6c36197993caefc27ccc8440413e33662d4c`）。

## 任务一归属修正件（独立单提交）

- 件：`.collab/returns/HJH-EXTRA-MODEL-PATHS-OWNERSHIP-20261230.md`，提交 `46a8ba7 docs(returns): HJH 五键混入票1归属登记修正件 (HJH-EXTRA-MODEL-PATHS-OWNERSHIP)`。
- 现读定谳：`git show 19adcdd -- gateway/models/extra_model_paths.yaml` 仅一枚 hunk `@@ -50,6 +50,19 @@` +13 行（birefnet + ViT/dlib/FaceRestore/Rembg），无其他改动。
- 结论：归属 HJH 启用链（`hjh-enable-eng` 20261228），入链缘由如实登记为工作树残留被 `git add` 误带；QA 签锚点已补（报告哈希 + §7 判定原文引用）；结论「归属已登记、内容保持、无需回退」；票 2 前置确认：五键内容不随票 2 改动，票 2 只改 `:6` 注释与 junction 派生面。
- 零历史改写：未执行 rebase/reset/amend；未改 `extra_model_paths.yaml` 内容。

## 1. 9 件归宿逐件清单（`git mv` 保历史，提交 `0e00a9d` 全部 R100）

| # | 源 | 目标 | git 状态 |
|---|---|---|---|
| 1 | `data-defs/api-price-table.csv` | `reporting/api-price-table.csv` | R100 |
| 2 | `data-defs/backend-plugins-note.md` | `docs/backend-plugins.md` | R100 |
| 3 | `data-defs/benchmark-registry.json` | `gateway/benchmark-registry.json` | R100 |
| 4 | `data-defs/cond-cache-kernel-spec.md` | `docs/cond-cache-kernel-spec.md` | R100 |
| 5 | `data-defs/env-profile-keys.md` | `docs/env-profile-keys.md` | R100 |
| 6 | `data-defs/gate-mechanism-note.md` | `docs/gate-mechanism-note.md` | R100 |
| 7 | `data-defs/guard-services-note.md` | `docs/guard-services-note.md` | R100 |
| 8 | `data-defs/keys-pull-note.md` | `docs/keys-pull-note.md` | R100 |
| 9 | `data-defs/render-hint-components.md` | `docs/render-hint-components.md` | R100 |

- 施工前 `data-defs/` 现读清单 9 件（`git ls-files data-defs/` 与磁盘一致），全数迁毕、无遗漏、无多带；空目录已删，`test ! -d data-defs` 成立。
- 内容零改动：`git show 8226c6f:data-defs/<file>` 与新路径工作树文件剥换行（CRLF→LF 归一）后 sha256 对等 **9/9**：

| 件 | 归一态 sha256 | 旧 len → 新 len |
|---|---|---|
| api-price-table.csv | `e992b053…a4792` | 2438 → 2461（CRLF +23） |
| backend-plugins-note.md | `adb99698…31083` | 2846 → 2846 |
| benchmark-registry.json | `5b11d4de…fde8` | 3129 → 3182（CRLF +53） |
| cond-cache-kernel-spec.md | `76efb63b…52265cbd` | 23389 → 23389 |
| env-profile-keys.md | `b8489995…60540` | 2948 → 2948 |
| gate-mechanism-note.md | `d2622432…430a3b` | 4065 → 4065 |
| guard-services-note.md | `9ecc5735…48a0` | 2059 → 2059 |
| keys-pull-note.md | `8c9d9327…4de68` | 4196 → 4196 |
| render-hint-components.md | `2f6fcd1f…cfc9` | 2635 → 2635 |

- 7 件 md 工作树与 `8226c6f` blob 本身逐字节一致；csv/json 工作树为 CRLF、blob 为 LF，`git mv` 提交经 autocrlf 归一（提交态 blob 与 `8226c6f` 逐字节一致）。

## 2. benchmark-registry 读取锚改动（按现读落，非票面字面）

- 票面原锚 `gateway/collector_proxy.py:1232-1234` 与 `:1240-1242`、`tests/selftest_registry.py:29`。现读复核：`collector_proxy.py:77-78` `_SCRIPT_DIR` = `gateway/`、`_PKG_ROOT = os.path.dirname(_SCRIPT_DIR)` = 仓根；`selftest_registry.py:28` `HERE` = 仓根。**票面字面 `os.path.join(_PKG_ROOT, "benchmark-registry.json")` 会落仓根错位**，故按现读带 `gateway` 段：
  - `gateway/collector_proxy.py:1233-1234` → `os.path.join(_PKG_ROOT, "gateway", "benchmark-registry.json")`（读取锚）
  - `gateway/collector_proxy.py:1240-1242` → `os.path.join(_PKG_ROOT, "gateway", "benchmark-registry.json")`（`looked_at` 错误回执锚）
  - `tests/selftest_registry.py:29` → `os.path.join(HERE, "gateway", "benchmark-registry.json")`（`REGISTRY` 锚）
- 票 1 之后路径形制已变（`plugins/` 平级）但读取锚在 `gateway/` 内、未受票 1 影响；改法只补 `gateway` 一级，不动 `_PKG_ROOT`/`HERE` 定义。
- 相关册实跑：`grep -rl benchmark-registry tests/`（`*.py`）仅 `tests/selftest_registry.py` 一册；`selftest_registry.py` **6/6 PASS**；`selftest_proxy.py`（capabilities 面）**136/136 PASS**。

## 3. 引用面同步（14 文件、30 行纯字面替换，提交 `0e00a9d`）

- `reporting/html_report.py:311/314/337`：`data-defs/api-price-table.csv` → `reporting/api-price-table.csv`（3 行）
- `gateway/observability_container.py:8/52`、`gateway/keys_pull.py:22/38`、`gateway/env_profile.py:12/45`、`gateway/env_probe.py:45`：注释 → `docs/`
- `plugins/comfy_split/split_gateway.py:2750/2764/3055/3365`、`plugins/comfy_split/split_rules.py:146/466/512/682`：注释真源路径 → `docs/`（含两处裸字面「data-defs 落位件」→「docs 落位件」）
- `tests/selftest_plugin_registry.py:51`（`NOTE` 锚 → `docs/backend-plugins.md`）与 `:233`（T5 钉文案 `docs note present`）+ docstring `:33`
- `tests/selftest_env_profile.py:41`（`ROSTER` 锚 → `docs/`）+ docstring `:12`
- `tests/selftest_observability_container.py:63`（`NOTE` 锚 → `docs/`）
- `tests/selftest_termdom_rename.py:1809`（spec 锚 → `docs/`）+ G-K8① 钉文案两处 `data-defs` → `docs`
- parity P1 钉滚更（纯注释改码随修，钉值取 CRLF→LF 归一态现算值、raw 态随注）：`split_gateway.py` 643b0ec5… → **613e6a15ee1253ee6f3aa7276394582037cecbbd**（raw ec3e88ec…）；`split_rules.py` 2faab870… → **6d8a3d72dc184d9f687667cd0de8274b11b82d9e**（raw 6fd05db3…）

## 4. 验收逐条计数（解释器 `C:/Work/ComfyUI-cu130/py-base-cu130/python.exe`）

| 册 | 计数 |
|---|---|
| `selftest_registry.py` | 6/6 PASS |
| `selftest_plugin_registry.py` | 77 passed, 0 failed |
| `selftest_env_profile.py` | 17 passed, 0 failed |
| `selftest_observability_container.py` | 28 passed, 0 failed |
| `selftest_keys_pull.py` | 11 passed, 0 failed |
| `selftest_daily_report.py` | 20/20 PASS |
| `selftest_termdom_rename.py` | 232 passed, 0 failed |
| `selftest_proxy.py` | 136/136 PASS |
| `selftest_comfy_split_parity.py` | 78 passed, 0 failed |

- 全量自测循环（`tests/selftest_*.py` 48 册）：32 绿 / 16 红，16 红**全部非本票引入**（已建临时 worktree 检出 `19adcdd` 同解释器对照后清理）：
  - 基线同红 7 册：bridgecid_gateface 11/12、consume_legs、extenum_passthru 31/32、media_profile、qryledger 13/15、safeload_probe 18/19、watchdog 81/95；
  - HEAD 红基线绿 5 册（stdio_tee/taskerr/te_sm_adapt_v2/wsequiv_passthru/meter_exit）：红点行均为 `[safe-delete][SAFE_DELETE_BULK_CONFIRM_REQUIRED]`（测试清理主仓 `.scratch/<票号>/guard` 被安全删除护栏拦截，基线 worktree 无此拦截故绿）——环境面，与本票零关系；
  - registry_consume 55/56（R7b）：`os.walk(ROOT/gateway)` 命中未跟踪权重面 `tokenizer.json` 等，票 1 QA §6.3 已定谳为环境面红、非本提交引入；
  - monitor 首轮 rc=1（并发清理竞态），复跑 106/106 PASS。
- 引用残留核查：
  - `grep -rn 'data-defs' --include='*.py'`（排除 `.collab/`、`.scratch/`、`.work/`）：**仅剩 `tests/selftest_comfy_split_parity.py:199-200/918-919` 四行滚钉注释**（记录旧→新路径对照，非引用点，保留）。
  - `--include='*.json' --include='*.yaml'`：仅 `.collab/config/seat-permissions.json:163`（席位权限面历史登记，非引用点）——1 命中。
  - `--include='*.md'`（排除 `.collab/`）：剩余字面清单（不强制回改，票面 row 6/7 口径 + append-only 历史件口径）——`CHANGELOG.md` 2 处（历史事件登记）、`MANIFEST.md` 6 处（历史搬迁登记）、`docs/STRUCTURE.md` 2 处（目录结构清单待 G-12 扩充时滚）、`docs/unigw-architecture.md` 1 处、`docs/watch-guard-contract.md` 1 处（现行文档引用，待后续文档滚更票）、迁入件正文自述 3 处（`docs/cond-cache-kernel-spec.md` 头注/落位注、`docs/gate-mechanism-note.md` 标题，属 9 件内容零改动约束内、不得顺带编辑）。
- `test ! -d data-defs` 成立；9 件新路径存在（见 §1）。

## 5. 禁界自证

- 只做任务一与任务二：未触 `gateway/models/` 内容（仅任务一登记件）、未触 `data/`、`archive/`、`plugins/` 业务逻辑（仅 `split_gateway.py`/`split_rules.py` 注释字面）、未改拆票 v2.1 / 终审件 / QA 验收件原件；未重启进程、未外发、未 push、未改写提交历史。
- 两提交分开：任务一 `46a8ba7`（含 `HJH-EXTRA-MODEL-PATHS-OWNERSHIP`）、任务二 `0e00a9d`（含 `TK-STRUCT-DATADEFS-MIGRATE-20261230-1`）；提交后已跟踪工作树干净。
- 投递前对账：本回执未引用 claim 登记表（claim-commitment-governance `templates/claim-register.md` 实例件）内主张，全部锚点为本仓 git 现读与逐册实跑计数；如实登记缺槽行例外——内部施工回执，不外发、不引用外部契约主张。

— data-defs-migrate-eng，2026-12-30
