# 结构原则拆票：models / plugins 提升平级、data 分流消亡、data-defs 迁移、archive→.archive

- 拆票席：架构席（gov-audit-arch）
- 拆票日期：2026-12-30
- 工作目录：`C:\Work\Projects\token-ledger-proxy`
- 性质：只读拆票。未改动任何代码、未移动/删除/重命名任何文件、未执行 git 写操作、未外发。唯一写入为本件（append-only 新文件，不改评估件、不改盘点件）。
- HEAD 现读：`9f56299 fix(gateway): /v1/responses 并入主路——入台账并过排队闸（TK-RESP-LEDGER-20261229-1）`，分支 `main`。

## 输入锚点（已现读全文并核哈希）

| 输入 | 现读核验 |
|---|---|
| `.collab/architect/结构原则评估-models-plugins-data-archive-20261230.md` | 198 行 / 27,221 字节 / sha256 `48a70e4b9fe0eed36af51a025ac2d4f2fdd77a2967993847eb67e624f0c9df22` ✓ |
| `.collab/architect/治理盘点-落盘错位与分包模块划分-20261230.md` | 150 行 / 27,311 字节 / sha256 `b93764a92a22105419a48eefd79bf3a567739696fab0d1241dbe130c934a0f17` ✓（G-1～G-14 为整改票基线） |

## 拆票原则

1. 五张票互不合并、各自独立验收；`models/` 提升（票 2）与 `plugins/` 提升（票 1）禁止合票（评估件 §②-1.2 条件 2）。
2. 未裁定项不默认成结论：`gateway_profile.json` 落点（仓根 vs `config/` 语义目录）、`.archive/` 是否整体 gitignore——两项在票内列候选并标记人类闸；拆票工作本身不因未裁定而阻塞。
3. 每票写清：射程文件、禁止触碰面、验收命令、回滚方式、人类闸项（无则写「无」）。
4. 施工席执行前须以实盘复核本票行锚点（本票行号锚定于 HEAD `9f56299`，若施工前 HEAD 已前进，须以实盘为准，不得凭本票行号盲改）。

---

## 票 1：plugins/ 提升平级（从 gateway/plugins/ 提升至仓根 plugins/）

- 票号：`TK-STRUCT-PLUGINS-HOIST-20261230-1`
- 依据：评估件 §②-1.1（判词：合理）；治理盘点 M-05（无包标记、扁平 import）。
- 射程与风险：纯代码搬迁，风险中（装载根与上溯层数变化）。独立成票。

### 逐文件改动清单

**A. 目录搬迁（`git mv` 保历史）**

| 源 | 目标 |
|---|---|
| `gateway/plugins/`（整目录：`__init__.py`、`llm_probe.py`、`comfy_split/` 19 件） | `plugins/`（仓根） |

**B. 代码改动**

| 文件 | 改动 |
|---|---|
| `gateway/plugin_bootstrap.py` | 装载根：`:100-102` `HERE` 仍为 `gateway/`（内核小件装载不变）；新增仓根插入 `sys.path`（`os.path.dirname(HERE)`），使 `:175` `import plugins.comfy_split.plugin_declaration` 与 `:185` `import plugins.comfy_split.split_gateway` 经仓根解析；`:178-180` `pkg_dir` 插入逻辑语义不变（插件申报件 `__file__` 目录随搬迁自动指向 `plugins/comfy_split/`） |
| `plugins/comfy_split/env.py` | 上溯层数：`:17-19` `HERE`＝`plugins/comfy_split/`、`ROOT`＝`plugins/`，`REPO_ROOT` 由 `dirname(dirname(ROOT))` 改为 `dirname(ROOT)`（两级→一级）；`:20-25` 注释同步改写；`:25` `PROFILE_PATH` 缺省（`REPO_ROOT/data/gateway_profile.json`）随 `REPO_ROOT` 自动重算，**本票不改 `data/` 落点**（data 分流另票 3） |
| `plugins/llm_probe.py` | `:41-43` `PKG_DIR` 上跳三级→两级（`dirname(dirname(__file__))`）；`:41` 注释同步 |
| `plugins/__init__.py` | 迁入后声明义务：`docs/STRUCTURE.md` §六「新目录/新仓根件必经架构席票面声明」——本票落位即声明，`__init__.py` 内「依赖图单向」红线语义保留，`gateway/plugins/` 字面改 `plugins/` |
| `gateway/collector_proxy.py` | `:116` 注释「`gateway/plugins/` 零 import」改 `plugins/`（守卫钉语义保留） |

**C. 测试钉滚更（现查锚点，禁止照抄评估件「27 件」）**

- 标准 `PKG = os.path.join(ROOT, "gateway", "plugins", "comfy_split")` 锚：**22 件**（现查）：`tests/selftest_bridgecid_gateface.py`、`selftest_comfy_split_parity.py`、`selftest_condcache_lookup_poison.py`、`selftest_condcache_writeback.py`、`selftest_condcache_writeback_decouple.py`、`selftest_extenum_passthru.py`、`selftest_facade_route_arm.py`、`selftest_hfree_vurl.py`、`selftest_media_profile.py`、`selftest_p5gate_samecard.py`、`selftest_pre_submit_calibration.py`、`selftest_preview_bridge.py`、`selftest_registry_consume.py`、`selftest_registry_sync.py`、`selftest_resident_admission.py`、`selftest_scalar_return.py`、`selftest_switchctrl.py`、`selftest_taskerr.py`、`selftest_te_sm_adapt_v2.py`、`selftest_termdom_rename.py`、`selftest_viewstat_passthru.py`、`selftest_wsequiv_passthru.py` —— 逐件将 `"gateway", "plugins", "comfy_split"` 改为 `"plugins", "comfy_split"`。
- 其他形式引用（现查共 31 个文件引用 `gateway/plugins/comfy_split` 字面，含上述 22 件）：`tests/selftest_condcache_purge_tool.py`（`TOOL` 锚）、`tests/selftest_consume_legs.py`、`tests/selftest_gateway_status.py`、`tests/selftest_plugin_registry.py`（多处 `os.path.join(ROOT, "gateway", "plugins", "comfy_split", …)`）、`tests/selftest_qryledger.py`（`DECL_FILE`/`PKG_DIR`/`:377-382` 前缀钉）、`gateway/ledger_watchdog.py`（`:803` 注释）、`plugins/comfy_split/condcache_purge_tool.py`（`:30` 注释）、`plugins/comfy_split/split_gateway.py`（`:502` 注释）、`plugins/comfy_split/env.py`（`:20-21/38` 注释）—— 逐件改路径字面或注释。
- 静态 import 白名单钉（2 处）：`tests/selftest_consume_legs.py:806-807` 与 `tests/selftest_llm_probe.py:333-334` 钉死 `["plugins.comfy_split.plugin_declaration", "plugins.comfy_split.split_gateway"]`——import 语法不变，**钉值不变**，仅需复跑确认解析根变化后仍命中。
- `tests/selftest_comfy_split_parity.py:294` 段头迁址登记钉（`GATEWAY_PROFILE` 缺省）随 `env.py` 上溯改动同步复核。

### 禁止触碰面

- `gateway/` 内核模块逻辑（`collector_proxy.py`、`keyauth.py`、`paths.py` 等）——仅允许 `collector_proxy.py:116` 一行注释改动。
- `plugins/comfy_split/` 内业务逻辑（`split_gateway.py`、`split_rules.py`、`registry_face.py` 等）——仅路径/注释类改动，禁止顺带拆分（G-8/G-9 另票）。
- `gateway/models/`、`data/`、`data-defs/`、`archive/`、`.gitignore`、宿主侧 junction。
- `plugins/comfy_split/admin/` 前端件（G-13 另票）。

### 前置

- G-7（`keyauth.py` 双实现对拍）先行：`plugins/comfy_split/keyauth.py` 随本票搬迁，路径变化若与 G-7 对拍结论交叉须先定性，避免对拍结论引用失效路径。

### 人类闸

无。

### 验收命令

```bash
# 1. 影响面全绿（五册：白名单钉 + 装载 + 钉面）
python tests/selftest_consume_legs.py
python tests/selftest_llm_probe.py
python tests/selftest_comfy_split_parity.py
python tests/selftest_qryledger.py
python tests/selftest_plugin_registry.py
# 2. 全量自测循环
for f in tests/selftest_*.py; do echo "== $f"; python "$f" || exit 1; done
# 3. 装载回归探针：仓根解析 plugins 包
python -c "import sys; sys.path.insert(0,'.'); import plugins.comfy_split.plugin_declaration; print('plugins import OK')"
# 4. 生产代码零残留（仅允许注释/历史件命中）
git grep -n 'gateway/plugins' -- '*.py' | grep -v '#'
```

### 回滚方式

`git mv plugins gateway/plugins` 整体搬回；`plugin_bootstrap.py`、`env.py`、`llm_probe.py`、`collector_proxy.py` 四处改动以 `git checkout -- <文件>` 还原；测试钉以同一提交整体回退（本票单提交入链，回滚即 `git revert` 该提交）。

---

## 票 2：models/ 提升平级（从 gateway/models/ 提升至仓根 models/，与宿主 junction 同窗重指）

- 票号：`TK-STRUCT-MODELS-HOIST-20261230-1`
- 依据：评估件 §②-1.2（判词：有条件合理）；既有裁定 `TK-MAINT-GATEWAY-MODELS-UNIFIED-ADDRESSING-20261228-1`（唯一权重寻址）、`TK-MAINT-MMDMODELS-CENTRAL-20261222-1`（C-0 甲案落点 `gateway/models/`）。
- 射程与风险：**高**（停机窗口、宿主寻址）。禁止与票 1 合票。

### 逐文件改动清单

| 面 | 改动 |
|---|---|
| 目录搬迁 | `git mv gateway/models models`（整体搬迁，含 563 件文件、41 子目录；权重文件被 `.gitignore` 忽略，`git mv` 仅跟踪 `extra_model_paths.yaml` 一件，权重实体以文件系统搬迁为准，搬迁前逐子目录 sha256 盘点） |
| `models/extra_model_paths.yaml` | `:8` 注释「网关相对目录（= gateway/models/<子目录>）」改 `models/<子目录>`；`base_path: .` 与各键相对子目录名**不变**（文件本身在 `models/` 内，相对语义随文件移动）；头注「网关权威权重寻址表」保留 |
| `.gitignore` | `gateway/models/*` → `models/*`；`!gateway/models/extra_model_paths.yaml` → `!models/extra_model_paths.yaml`（改动前确认 `models/` 无其他入仓文件，现读仅 `extra_model_paths.yaml` 1 件） |
| 宿主侧（仓外，停机窗口内） | 每宿主 `extra_model_paths.yaml` 派生件：`gateway:` 段路径由 `gateway/models` 重指 `models/`（逐字誊写派生，禁止手改宿主 yaml 键表）；每宿主 `models/<子目录>` junction 目标由 `gateway/models/<子目录>` 重指 `models/<子目录>` |
| 裁定翻新 | 落修订裁定件：`TK-MAINT-GATEWAY-MODELS-UNIFIED-ADDRESSING-20261228-1` 与 `TK-MAINT-MMDMODELS-CENTRAL-20261222-1` 的落点表述由 `gateway/models/` 改 `models/`，标注本票为翻新依据 |
| 文档面 | `docs/` 与 `MANIFEST.md` 的 `gateway/models/` 现行寻址表述随改；`.collab/` 历史件（118+ 处）不回改，记回流件 |

### 停机窗口与回滚点

- **停机窗口（人类闸）**：须主理人/人类确认窗口时段与宿主停机顺序（1101/2001/3001 三宿主 + 8080 网关）。窗口内顺序：停三宿主 → 停 8080 → 搬迁 `gateway/models` → 重指 junction → 重指宿主 yaml → `.gitignore` 改写 → 起宿主逐段探活 → 起 8080 → 分段实跑验收。
- **前置实读**：宿主侧 junction 目标与宿主 yaml 现值在本仓不可见（仓外 `C:\Work\ComfyUI-cu130\ComfyUI\models\<子目录>` 等），施工席须在窗口前以宿主侧实读列出 junction 清单与 yaml 派生清单，附回流件；未实读不得进窗口。
- **回滚点**：窗口内任一宿主探活失败即停手回滚——删新 junction、重建旧 junction 指回 `gateway/models/<子目录>`（搬迁前先备份 `gateway/models` 目录结构盘点，权重实体搬回原位）、宿主 yaml 恢复原誊写、`extra_model_paths.yaml` 与 `.gitignore` 以 `git checkout --` 还原、重起宿主探活。回滚后须以分段实跑确认寻址恢复，方可报回滚完成。

### 禁止触碰面

- `plugins/`、`gateway/` 内核代码、`data/`、`data-defs/`、`archive/`、`.collab/` 历史件。
- 权重文件内容（纯搬迁，禁止重压缩/转码/改名）。
- `models/extra_model_paths.yaml` 的键表内容（仅注释改动，键值与 `base_path` 不变）。

### 前置

- G-1 入链核对先行：`gateway/models/extra_model_paths.yaml` 当前为已修改状态（` M`，见治理盘点 §④.1），须先确认在途 diff 是否属本票范围外改动，禁止把在途改动与搬迁混入同一提交。

### 人类闸

**人类闸：停机窗口确认**（窗口时段、宿主停机顺序、回滚决策人）。

### 验收命令

```bash
# 1. 搬迁盘点对等（搬迁前后逐子目录 sha256 清单比对）
# 2. 寻址表解析
python -c "import yaml,json; d=yaml.safe_load(open('models/extra_model_paths.yaml',encoding='utf-8')); print(d['gateway']['base_path'], d['gateway']['is_default'])"
# 3. 忽略规则核对
git check-ignore -v models/checkpoints   # 应命中 models/*
git ls-files models                       # 应仅 models/extra_model_paths.yaml
# 4. 宿主侧：逐宿主 junction 目标核查 + extra_model_paths.yaml 派生核查（窗口内实读）
# 5. 探活与实跑：1101/2001/3001 /system_stats + 8080 /health + 一次分段实跑（split_switch=true）
```

### 回滚方式

见「停机窗口与回滚点」回滚顺序；代码侧单提交 `git revert`，权重实体与 junction 按盘点清单物理搬回。

---

## 票 3：data/ 分流消亡（运行面 → .work/、凭据面 → .keys/、静态档案 → 仓根本机配置文件）

- 票号：`TK-STRUCT-DATA-DISSOLVE-20261230-1`
- 依据：评估件 §②-2（原则 2 推翻）、§③-1/§③-3（`data/` 存在本身反模式）；数据语义分家裁定 `TK-MAINT-DATA-SEMANTIC-SPLIT-20261225-1`（账本侧分家未完成，本票补齐）。
- 射程与风险：中（config 键与解析点多处，须全量复跑）。**禁止整体搬入 `gateway/data/`**。

### data/ 现有 156 件归宿清单（按运行态/凭据/静态分类，逐目录计数）

现读计数（评估件 §① + 本席复核）：`data/` 深度 1 共 156 件文件、总 350,766,139 字节；子目录 `data/comfy-split-leg/` 为 0 件文件空目录树（4 子目录）。

| 类别 | 归宿 | 件数 | 构成 |
|---|---|---|---|
| 运行态：账本 | `.work/ledger/` | 147 | `requests-*.jsonl` 54 件 + `gate-events-*.jsonl` 23 件 + `rejects-*.jsonl` 17 件 + `usage-report-*.md` 53 件 |
| 运行态：状态件 | `.work/ledger/` | 1 | `ledger-seq.json`（62 字节，序列状态属运行态，非凭据） |
| 日志 | `.work/ledger/` | 2 | `daily-report.log`、`ledger-service.log`（随 `out_dir` 迁入） |
| 凭据 | `.keys/`（落点见人类闸候选） | 3 | `auth-keys.json`、`direct-keys.json`、`key-snapshot.json` |
| 凭据备份残留 | `.keys/`（保历史，默认） | 2 | `auth-keys.json.bak-g2-20261220`、`auth-keys.json.bak-wfverify-20261219` |
| 静态档案 | 人类闸二选一（见下） | 1 | `gateway_profile.json`（10,766 字节，本机算力资源档案，整体 gitignore） |
| 空目录树残留 | 删除 | 0 件文件 | `data/comfy-split-leg/`（`bench_out/`、`cache/`、`facade_cache/`、`split_recipes/`，运行态已迁 `.work/comfy-split-leg/`） |

合计：156 件文件 + 1 空目录树。迁移后 `data/` 目录整体删除，`.gitignore` 的 `data/` 行随之删除（或保留作防御性忽略，执行席在回流件中说明选择）。

### 逐文件/逐键改动清单

**A. config 键（`config.json` 与 `config.json.example` 同步）**

| 键 | 现值 | 目标值 |
|---|---|---|
| `out_dir` | `@here/data` | `@here/.work/ledger` |
| `auth_key_files` | `['data/auth-keys.json']` | `['.keys/auth-keys.json']`（`.keys/` 落点确认后定） |
| `direct_key_files` | `['data/direct-keys.json']` | `['.keys/direct-keys.json']` |
| `key_snapshot_file` | `data/key-snapshot.json` | `.keys/key-snapshot.json` |
| `plugin_agg_key_file` | `C:/Work/Projects/token-ledger-proxy/data/comfy-split-leg/.agg_key`（绝对路径，已指向已空目录） | `C:/Work/Projects/token-ledger-proxy/.work/comfy-split-leg/.agg_key` |

**B. 代码解析点**

| 文件 | 改动 |
|---|---|
| `gateway/ledger_watchdog.py:816` | `os.path.join(dirname(cfg), "data", "gateway_profile.json")` → 按人类闸落点改（仓根：`os.path.join(dirname(cfg), "gateway_profile.json")`；`config/`：`os.path.join(dirname(cfg), "config", "gateway_profile.json")`） |
| `gateway/plugins/comfy_split/env.py:25` | `PROFILE_PATH` 缺省 `os.path.join(REPO_ROOT, "data", "gateway_profile.json")` → 按人类闸落点改（仓根：`os.path.join(REPO_ROOT, "gateway_profile.json")`；`config/`：`os.path.join(REPO_ROOT, "config", "gateway_profile.json")`）；`GATEWAY_PROFILE` 环境变量优先语义不变 |
| `gateway/plugins/comfy_split/plugin_declaration.py:113-117` | `RUNTIME_ENV["GATEWAY_PROFILE"]` 注入值 `"C:/Work/Projects/token-ledger-proxy/data/gateway_profile.json"` → 按人类闸落点改绝对路径；`:111-112` 迁址登记注释同步 |
| `.gitignore` | 新增 `.keys/`；`gateway_profile.json` 落点文件整体 gitignore（仓根：`gateway_profile.json` 行；`config/`：`config/gateway_profile.json` 行）；`data/` 行删除（或保留防御性忽略，执行席说明） |

**C. 物理迁移**：`data/` 的 147+1+2 件运行态/日志件移入 `.work/ledger/`（`.work/` 已 gitignore）；凭据 5 件移入 `.keys/`；`gateway_profile.json` 按人类闸落点移入；`data/comfy-split-leg/` 空目录树删除；`data/` 目录删除。

### gateway_profile.json 落点候选（人类闸，不得自行定谳）

| 候选 | 利 | 弊 |
|---|---|---|
| A. 仓根 `gateway_profile.json` | 解析点最短（`dirname(cfg)` 单级）；与 `config.json` 同层，本机生成件语义一致；迁移改动面最小 | 仓根文件数再增 1（已 17 个文件），与源码/配置件混排 |
| B. `config/gateway_profile.json`（`config/` 语义目录） | 本机生成配置集中一处，仓根更干净；与 `config.json` 分层（`config.json` 为网关运行配置，`gateway_profile.json` 为本机环境档案） | 须新建 `config/` 目录并声明；解析点多一级；`config-examples/` 既有目录命名相近，须区分 |

### .keys/ 落点候选（随人类闸一并确认）

| 候选 | 利 | 弊 |
|---|---|---|
| A. 仓根 `.keys/`（评估件建议形制） | 点前缀「非代码杂物面」约定一致；`auth_key_files` 相对路径短 | 凭据目录在仓根可见（虽 gitignore） |
| B. `gateway/.keys/` | 随网关基座包走，语义归属更明确 | `gateway/` 内混入凭据目录，与「基座只提供模块」原则冲突 |

### 禁止触碰面

- `.work/comfy-split-leg/` 现行插件运行态（已分家完成，禁止回迁）。
- `gateway/models/`、`plugins/`、`data-defs/`、`archive/`、`.collab/`。
- 插件业务逻辑（`split_gateway.py` 等）——仅 `env.py`、`plugin_declaration.py` 的路径/注释改动。
- `config.json` 的非路径键（listen/upstream/闸键等）。

### 前置

- 人类闸裁定先行：`gateway_profile.json` 落点（A/B）与 `.keys/` 落点（A/B）确认后方可施工。
- G-1 入链核对先行：`gateway/plugins/comfy_split/split_gateway.py`、`registry_face.py` 当前为已修改状态（` M`），须先确认在途 diff 与本票 `env.py`/`plugin_declaration.py` 改动不交叉。

### 人类闸

**人类闸：`gateway_profile.json` 落点二选一（仓根 vs `config/` 语义目录）+ `.keys/` 落点确认（仓根 `.keys/` vs `gateway/.keys/`）。**

### 验收命令

```bash
# 1. 账本与配置面全绿
python tests/selftest_proxy.py
python tests/selftest_daily_report.py
python tests/selftest_qryledger.py
python tests/selftest_watchdog.py
python tests/selftest_keys_pull.py
python tests/selftest_keybook_tool.py
python tests/selftest_auth_dualpath.py
# 2. 全量自测循环
for f in tests/selftest_*.py; do echo "== $f"; python "$f" || exit 1; done
# 3. data/ 残留核查：git status 无 data/ 条目；test ! -d data
# 4. config.json.example 可解析 + 路径键零 data/ 字面
python -c "import json; c=json.load(open('config.json.example',encoding='utf-8')); print(c['out_dir'], c['auth_key_files'], c['direct_key_files'], c['key_snapshot_file'])"
git grep -n 'data/auth-keys\|data/direct-keys\|"data", "gateway_profile' -- '*.py' '*.json' '*.example' || true
# 5. 运行回归：重启 8080 后 /health + 一次对话请求入账（requests-*.jsonl 落 .work/ledger/）
```

### 回滚方式

config 键与解析点以单提交 `git revert` 还原；物理文件以搬迁前盘点清单移回 `data/`（`.work/ledger/` → `data/`、`.keys/` → `data/`、`gateway_profile.json` 回 `data/`）；`.gitignore` 行以同一提交还原。回滚后以 `tests/selftest_proxy.py` + `tests/selftest_daily_report.py` 复跑确认。

---

## 票 4：data-defs/ 逐文件迁移（7 件入 docs/、benchmark-registry.json 入 gateway/、api-price-table.csv 入 reporting/）

- 票号：`TK-STRUCT-DATADEFS-MIGRATE-20261230-1`
- 依据：评估件 §③-2（逐文件归宿表）。
- 射程与风险：低（纯搬迁 + 引用点同步，文件内容零改动）。

### 逐文件改动清单

| # | 源 | 目标 | 引用点同步 | 校验方法 |
|---|---|---|---|---|
| 1 | `data-defs/api-price-table.csv` | `reporting/api-price-table.csv` | `reporting/html_report.py:311/314/337` 注释 `data-defs/api-price-table.csv` → `reporting/api-price-table.csv` | `python tests/selftest_daily_report.py`（reporting 面）；`git grep -n 'data-defs' -- '*.py'` 零命中 |
| 2 | `data-defs/backend-plugins-note.md` | `docs/backend-plugins.md` | `tests/selftest_plugin_registry.py:51`（`NOTE` 锚）与 `:233`（T5 存在钉）改 `docs/` 路径 | `python tests/selftest_plugin_registry.py` |
| 3 | `data-defs/benchmark-registry.json` | `gateway/benchmark-registry.json` | `gateway/collector_proxy.py:1232-1234`（`os.path.join(_PKG_ROOT, "data-defs", "benchmark-registry.json")`）与 `:1240-1242`（错误回执 `looked_at` 拼接）改 `os.path.join(_PKG_ROOT, "benchmark-registry.json")`；`tests/selftest_registry.py:29`（`REGISTRY` 锚）改 `os.path.join(HERE, "benchmark-registry.json")` | `python tests/selftest_registry.py`；`python tests/selftest_proxy.py`（capabilities 面，`collector_proxy.py` 读取路径）；`git grep -n 'data-defs' -- '*.py'` 零命中 |
| 4 | `data-defs/cond-cache-kernel-spec.md` | `docs/cond-cache-kernel-spec.md` | `gateway/plugins/comfy_split/split_gateway.py:2750/3055/3365`、`gateway/plugins/comfy_split/split_rules.py:146/466/512/682` 注释真源路径改 `docs/`；`tests/selftest_termdom_rename.py:1797/1807/1812` 钉路径改 `docs/` | `python tests/selftest_termdom_rename.py`；`python tests/selftest_comfy_split_parity.py` |
| 5 | `data-defs/env-profile-keys.md` | `docs/env-profile-keys.md` | `gateway/env_probe.py:45`、`gateway/env_profile.py:12/45` 注释改 `docs/`；`tests/selftest_env_profile.py:41`（`ROSTER` 锚）改 `docs/` | `python tests/selftest_env_profile.py` |
| 6 | `data-defs/gate-mechanism-note.md` | `docs/gate-mechanism-note.md` | 无 `.py` 引用（现查 0 命中）；仅 `.md` 引用（3 个文件），不强制回改，记回流件 | `git grep -n 'data-defs' -- '*.py'` 零命中 |
| 7 | `data-defs/guard-services-note.md` | `docs/guard-services-note.md` | 无 `.py` 引用（现查 0 命中）；仅 `.md` 引用（7 个文件），不强制回改，记回流件 | `git grep -n 'data-defs' -- '*.py'` 零命中 |
| 8 | `data-defs/keys-pull-note.md` | `docs/keys-pull-note.md` | `gateway/keys_pull.py:22/38` 注释改 `docs/` | `python tests/selftest_keys_pull.py` |
| 9 | `data-defs/render-hint-components.md` | `docs/render-hint-components.md` | `gateway/observability_container.py:8/52` 注释改 `docs/`；`tests/selftest_observability_container.py:63`（`NOTE` 锚）改 `docs/` | `python tests/selftest_observability_container.py` |

搬迁方式：`git mv` 逐件保历史；迁移后 `data-defs/` 目录删除。**文件内容零改动**：迁移前后逐件 sha256 对等表附回流件。

### 禁止触碰面

- 9 件文件内容（纯搬迁，禁止顺带编辑正文）。
- `gateway/models/`、`data/`、`archive/`、`plugins/`、`tests/`（除上表钉锚文件）、`.collab/`。

### 前置

无（可与票 1 并行；若与票 1 同批施工，`split_gateway.py`/`split_rules.py` 注释改动须在同一文件内错开行号，避免冲突）。

### 人类闸

无。

### 验收命令

```bash
# 1. 逐文件校验（见上表）
python tests/selftest_registry.py
python tests/selftest_plugin_registry.py
python tests/selftest_env_profile.py
python tests/selftest_observability_container.py
python tests/selftest_keys_pull.py
python tests/selftest_daily_report.py
python tests/selftest_termdom_rename.py
python tests/selftest_proxy.py
# 2. 全量自测循环
for f in tests/selftest_*.py; do echo "== $f"; python "$f" || exit 1; done
# 3. 引用残留核查
git grep -n 'data-defs' -- '*.py' || true   # 应零命中
test ! -d data-defs
# 4. 内容对等核查（回流件附 sha256 前后对等表）
```

### 回滚方式

`git mv` 反向搬回 `data-defs/`；引用点改动以单提交 `git revert` 还原。

---

## 票 5：archive → .archive（git mv 保历史）

- 票号：`TK-STRUCT-ARCHIVE-DOT-20261230-1`
- 依据：评估件 §②-3（判词：合理）。
- 射程与风险：低（代码零引用）。

### 逐文件改动清单

| 面 | 改动 |
|---|---|
| 目录搬迁 | `git mv archive .archive`（保历史；`archive/config-bak/` 43 件磁盘、30 件已跟踪） |
| `.gitignore` | 按人类闸策略二选一：A 整体 gitignore 增 `.archive/` 行；B 保留跟踪不写行 |
| 凭据备份件 | 按人类闸保留裁定处置（见下） |
| 文档面 | `docs/` 与 `MANIFEST.md` 的 `archive/` 现行表述随改；`.collab/` 历史件（118 次引用）不回改，记回流件 |

### 人类闸候选（不得自行定谳）

**候选一：`.archive/` 是否整体 gitignore**

| 候选 | 做法 | 利 | 弊 |
|---|---|---|---|
| A. 整体 gitignore | `.gitignore` 增 `.archive/`；施工前先 `git rm --cached -r .archive` 摘 30 件已跟踪件（磁盘文件保留） | 历史备份件不再入链，版本库不再背负备份面；与 `.work/`/`.scratch/` 策略一致 | 30 件历史从版本库摘除后，`git log --follow` 链断裂；磁盘文件若误删不可恢复 |
| B. 保留跟踪 | 不写 `.gitignore` 行，30 件继续跟踪 | 历史链完整可回溯 | 备份件仍在版本库，与点前缀「杂物面」约定相悖 |

**候选二：`archive/config-bak/` 内凭据备份件保留**

`archive/config-bak/` 内凭据备份件共 7 件：`auth-keys.json.pre-fp-migration-20261214`、`auth-keys.json.pre-s2probe-20261215`、`auth-keys.json.pre-stratafp-20261215`、`facade_keys.json.pre-s2probe-20261215`、`facade_keys.json.pre-stratafp-20261215`、`facade_keys.json.retired-20261216` 及 `config.json.*` 中含 key 段的备份件（执行席施工前逐件列清单确认）。候选：保留（随 `.archive` 保历史）/ 删除（凭据备份不再需要，改名票不混做删除动作——先改名保历史，再另票清理）。

### 禁止触碰面

- `archive/config-bak/` 内文件内容（纯改名，禁止顺带编辑或删除）。
- 除 `.gitignore` 外的任何代码、配置、测试文件（代码零引用，禁止借票改动）。
- `data/`、`gateway/`、`plugins/`、`docs/`（除现行表述同步）。

### 前置

- 人类闸裁定先行：`.gitignore` 策略（A/B）与凭据备份件保留裁定确认后方可施工。

### 人类闸

**人类闸：`.archive/` 是否整体 gitignore（A 须先 `git rm --cached` 30 件已跟踪 / B 保留跟踪）+ `config-bak/` 内凭据备份件保留裁定。**

### 验收命令

```bash
# 1. 历史连续性（候选 B 保留跟踪时）
git log --follow --oneline .archive/config-bak/config.json.bak-20261208-gate6 | head -5
# 2. 跟踪状态与策略一致
git ls-files .archive | wc -l    # A：应为 0；B：应为 30
test -d .archive/config-bak && test ! -d archive
# 3. 代码零引用复核
git grep -n 'archive[/\\]' -- '*.py' || true   # 应零命中
```

### 回滚方式

`git mv .archive archive`；`.gitignore` 行以 `git checkout -- .gitignore` 还原；候选 A 的 `git rm --cached` 以 `git add .archive` 重新纳入还原。

---

## 与 G-1～G-14 的关系表

| 新票 | 关系 | 说明 |
|---|---|---|
| 票 1（plugins 提升） | **细化 G-10**（部分）+ 新增 | G-10 是「包标记与 import 归一」（扁平→相对 import），新票 1 是目录提升，两者正交：新票 1 先行，G-10 在提升后结构上做；新票 1 补 `plugins/__init__.py` 声明义务，G-10 仍保留 `comfy_split/__init__.py` 与相对 import 归一 |
| 票 2（models 提升） | **新增**（盘点无对应 G-x） | 评估件原则 1 收窄拆分；与 G-3 的 `.gitignore` 改写部分重叠（`models/*` 行归本票，`config*.bak-*` 模式归 G-3）；与 G-1 的 `extra_model_paths.yaml` 在途 diff 核对共享前置 |
| 票 3（data 分流消亡） | **新增**（细化 L-18 + 分家裁定未完成账本侧） | 盘点 L-18 仅登记 `data/` 与 `data-defs/` 命名混淆，本票落实分流；与 G-1 无交叉（G-1 为入链，含 11 个已修改文件在途 diff 核对——本票前置同为该核对，`split_gateway.py`/`registry_face.py` 不在本票射程内） |
| 票 4（data-defs 迁移） | **新增** | 评估件 §③-2 逐文件归宿；与 G-12（`docs/STRUCTURE.md` 扩充）不冲突，建议 G-12 前置可含本票完成（docs 面定型后扩充） |
| 票 5（archive→.archive） | **新增** | 盘点未立对应 G-x；与 G-3 的 `archive/config-bak/` 备份归档处置部分重叠（G-3 处置仓根 5 件 `.bak-XXX`，本票处置 `archive/` 目录本体，两者独立） |
| G-1（入链） | **保持不变**，前置强化 | 11 个已修改文件（`gateway/models/extra_model_paths.yaml`、`gateway/plugins/comfy_split/registry_face.py`、`gateway/plugins/comfy_split/split_gateway.py` + 8 件测试册）须先核对在途 diff 是否含未验收改动，方可随 `offline_derive.py` / `selftest_registry_hash_content_sync.py` 入链；本票群全部前置于 G-1 核对完成 |
| G-7（keyauth 对拍） | **保持不变**，仍为 G-8/G-9 前置 | 新增交叉关系：票 1 搬迁 `plugins/comfy_split/keyauth.py`，故 G-7 对拍（只读）先行于票 1 施工，避免对拍结论引用失效路径；G-8/G-9 前置仍为 G-7 + 票 1 完成（拆分在提升后结构上做，避免双重搬迁） |
| G-2、G-3、G-4、G-5、G-6、G-8、G-9、G-10、G-11、G-12、G-13、G-14 | **保持不变** | G-8/G-9 前置追加「票 1 完成」；G-12 前置可追加「票 4 完成」；其余射程与本票群无交叉 |

## 执行顺序建议

```
G-1 入链核对（11 个已修改文件在途 diff）→ G-7 keyauth 对拍
→ 票 1 plugins 提升 → 票 4 data-defs 迁移
→ 票 3 data 分流消亡（人类闸：gateway_profile.json 落点 + .keys 落点）
→ 票 5 archive→.archive（人类闸：.gitignore 策略 + 凭据备份件保留）
→ 票 2 models 提升（人类闸：停机窗口确认，最后执行）
→ G-8 / G-9 split_gateway.py 拆分 → G-10 import 归一 → G-12 STRUCTURE 扩充
（G-2/G-3/G-4/G-5/G-6/G-11/G-13/G-14 按原盘点顺序独立推进，与本票群无硬依赖）
```

## 人类闸清单汇总

| 票 | 人类闸项 |
|---|---|
| 票 1 | 无 |
| 票 2 | **停机窗口确认**（窗口时段、宿主停机顺序、回滚决策人） |
| 票 3 | **`gateway_profile.json` 落点二选一**（仓根 vs `config/` 语义目录）+ `.keys/` 落点确认（仓根 `.keys/` vs `gateway/.keys/`） |
| 票 4 | 无 |
| 票 5 | **`.archive/` 是否整体 gitignore**（A：先 `git rm --cached` 30 件已跟踪；B：保留跟踪）+ `config-bak/` 内凭据备份件保留裁定 |
