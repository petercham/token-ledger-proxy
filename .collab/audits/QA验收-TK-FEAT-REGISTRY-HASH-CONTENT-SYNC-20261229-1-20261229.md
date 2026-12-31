# QA 独立验收 · TK-FEAT-REGISTRY-HASH-CONTENT-SYNC-20261229-1（施工）

- 验收席：QA 席（`regsync-v2-verify`，独立复核；施工席 `regsync-v2-eng` 未参与本复核）
- 日期：2026-12-29
- 性质：**节点 4 独立验收**。只读复核 + 只写本验收报告（新件）；零改生产代码、配置、申报面、测试件，零进程操作，零 HTTP 提交（验收口径下夹具在进程内 `handle_request` 免真机），零 git 写，零外发。
- 验收对象：施工回流件 `.collab/returns/engineer/回流件-TK-FEAT-REGISTRY-HASH-CONTENT-SYNC-20261229-1-施工.md`（sha256 `b5f14e6d…`，40 行 / 4,066 B）所报改动面。

## 结论先行：PASS（带 2 项非阻塞观察）

五项验收要点逐项独立复核通过；五册独立复跑与回执逐册吻合（47/47、34/34、55/56 唯一红 R7b 预存、78/78、233/233）；`registry_face.py` 两源 blob 钉现算命中；`_MODE_CLOSED` 实代码零命中；旧接口 S1–S8 零改；禁动面零 diff。**必改项：零。**

非阻塞观察（不阻塞签收，登记备查）：

- OBS-Q1：`_registry_403_body` 的 `registry_file_absent` 分支判定依赖 `why` 含 `"absent"` 且不含 `"shape/parse"`；`registry_load()` 在 last-good 保旧时 why 形如 `"absent (last-good kept)"`，因 `last-good` 分支先行命中 → 归 `registry_load_rejected`（符合裁定 §5.2「last-good 保旧 → `registry_load_rejected`」）。无 `absent` 保旧场景外，`registry_file_absent` 分支可达性依赖 `"absent"` 字面（`registry_face.py:309`）。属码表边界实现细节，A-6/新增册未单钉此分支；不影响本票 `ok` 判定与 fail-closed 安全线（皆 403）。
- OBS-Q2：`registry-status` 的 `load_state` 由 `_registry_status_load_state`（`:7698`）与 `_registry_gate` 消费的 `_registry_load_state`（`:777`）两份近似实现并存。两函数逻辑同构（`state None→unavailable`、`last-good→last_good_kept`、`why/fwhy/last_rejections 非空→degraded`、其余 `ok`），但属双实现面；后续如改一处须同拍改另一处（建议另票收单）。本票行为实测一致（A-4/A-6/R12b 均绿）。

---

## 一、真源锚点复核（现读 sha256，逐件吻合）

| 件 | 主理人锚点 | QA 现算 sha256 | 结论 |
|---|---|---|---|
| 施工票 | `c3ef02cd…`（161 行 / 26,929 B） | `c3ef02cd62f8c5532f6bfa5835fa19ecef06f7a008ec55c65145e8d758ffe22e` | 吻合 |
| 设计件 | `328e2258…`（296 行） | `328e2258689a892c388a858783ff2862efc29b459a49853bec2d0ba1d102cda5` | 吻合 |
| 裁定件 | `ee2dc927…`（214 行） | `ee2dc927016a4d054b6bba3eb9fd0afe74656c5e369ada0db1e9ee2ffd94159a` | 吻合 |
| 勘误件 | `cc73851e…`（170 行） | `cc73851eb8b6a2caa411c9b8dc1237272681ebd0227bf88373f8b22ae342f4d5` | 吻合 |

工作树 `git rev-parse HEAD` = `9f562992db280af9b331d96dcdfc6cc6710657e2`（`fix(gateway): /v1/responses 并入主路`，本票施工在 HEAD 之上未提交）。`git diff --stat HEAD`：本票相关改动＝`gateway/plugins/comfy_split/registry_face.py`（+103/−）、`gateway/plugins/comfy_split/split_gateway.py`（+914/−10）、`tests/selftest_comfy_split_parity.py`、`tests/selftest_registry_consume.py`、`tests/selftest_termdom_rename.py`，新建 `tests/selftest_registry_hash_content_sync.py`（35,277 B）；他席未提交改动与本票写域分明：`gateway/models/extra_model_paths.yaml`（HJH BiRefNet/ViT/dlib/FaceRestore/Rembg 键）与五册解释器路径 `python/python.exe→py-base-cu130/python.exe` 单行滚更（`selftest_condcache_writeback.py`、`selftest_condcache_writeback_decouple.py`、`selftest_media_profile.py`、`selftest_scalar_return.py`、`selftest_te_sm_adapt_v2.py`）——QA 逐 diff 核实，未误判入本票。

## 二、逐项验收表

### 1. 新接口契约

| 判据 | 证据锚点 | QA 结论 |
|---|---|---|
| `current_registry_sha256` 权威源为 `models.yaml` 原始文件字节 | `split_gateway.py:7714-7724` `_registry_status_file_hash`：`open(path,"rb")` 读字节 `hashlib.sha256(raw)` 同拍 `os.fstat` 取 `(st_mtime_ns, st_size)`；`h_admin_registry_status:7842-7850` 单源取首条 `models_sha256`，多源按实例名排序 `{"name","models_sha256","local_sha256"}` 以 `json.dumps(sort_keys=True,separators=(",",":"),ensure_ascii=False)` 序列化后 sha256，置 `single_source_file` | ✅ 通过 |
| 响应字段含 `load_state` 四值 / `rejection_count` / `entry_rejections` / 逐实例申报路径 / 生效语义摘要 | `h_admin_registry_status:7863-7879`：`load_state`（`_registry_status_load_state:7698-7711` 四值 `ok/degraded/last_good_kept/unavailable`）、`rejection_count=len(rejections)`、`entry_rejections=last_rejections()`、`declared_paths[]` 逐实例 `{name,models,models_sha256,local,local_sha256,vram_gb}`、`guard[]`、`effective_semantic_sha256`（`:7739-7753` 仅 `{entries,shared,vram_gb}` 排除 `base`）、`entry_count`/`per_instance_entry_count`/`entry_names`/`content_hashes`/`computed_at`/`effective_by_s:0` | ✅ 通过 |
| `ok` 定义含「零结构拒 ∧ 零逐条模板 skip ∧ `effective_from=="file"`」 | `_registry_load_state:777-794`：`state None→unavailable`、`last-good→last_good_kept`、否则先 `_registry_weight_face()` 刷清单，`why/fwhy/last_rejections` 任一非空 → `degraded`，其余 `ok`（`why` 空即非保旧＝`effective_from=="file"` 等价面）；`h_admin_registry_status:7852-7858` 同拍算 `effective_from` | ✅ 通过 |
| 新接口另立、旧接口零破（S1–S8） | 路由 `split_gateway.py:8549-8556`：`registry-sync` 与两新路由分列；`git diff` 中 `h_admin_registry_sync` 与 `_SYNC_CONTENT_KEYS:7307` 零 diff；`selftest_registry_sync.py` 独立复跑 **34/34**（含 S1–S8） | ✅ 通过 |
| 三类内容落位正确、零写 `workflows.local/` | `h_admin_registry_content_sync:8215-8245`：`weight_registry`→`paths[0]["models"]`（`models.yaml`）；`workflow_registry`→`_content_sync_build_models_text:7972-8015` 按模型名对 `models.<name>` 浅覆盖合成进同一 `models.yaml`（冲突 → `content_field_conflict`）；`workflow_library`→`dirname(models)+"/workflows/"` 经 `_content_sync_safe_target` 白名单；`write_plan:8331-8336` 仅含 `models.local.yaml`（仅保护并入时）、`models.yaml`、`workflows/<path>`。新册 A-5c 断言 `workflows.local/hcs_local.json` 落位前后 sha 恒等 | ✅ 通过 |
| 16 MiB / 2 MiB / 512 枚硬闸、路径穿越白名单 | `_CONTENT_SYNC_MAX_BODY=16*1024*1024`（`:7657`）、`_MAX_FILE=2*1024*1024`（`:7658`）、`_MAX_FILES=512`（`:7659`）；`h_admin_registry_content_sync:8056-8079` Content-Length 与实读字节双检 → 413；`:8124-8126/8135-8137/8146-8149` 单文件/枚数 → 413；`_content_sync_safe_target:7925-7956` 正则 `^[A-Za-z0-9._-]+(/[A-Za-z0-9._-]+)*\.json$`、禁 `..`/`.`/空段/反斜杠/盘符/UNC/`.bak` 段、`realpath` 必在 `workflows_root` 内、目标非符号链接 → 400 `unsafe_target_path`。新册 A-8 逐格钉 | ✅ 通过 |
| 落盘前最小结构闸预检、备份→原子写→写后重读→全量回滚、禁调 `invalidate()` | `_content_sync_shape_precheck:8018-8042`（合成后逐条 `_entry_shape_bad`＋模板 JSON 顶层 dict）→ 400 `registry_shape_rejected`；`:8293-8320` 备份至 `env.work_dir()/registry-content-backups/<ts>-<version-safe>/`（原字节＋`index.json`）；`_content_sync_atomic_write:7907-7922` 同目录 `<target>.<pid>.<ts>.tmp` 写 `"wb"` → `flush()+os.fsync()` → `os.replace()`；`:8355-8368` 写后 `registry_load()` 重读，`state None/why 非空` → `_content_sync_rollback`（`:8414-8446` 逆序同形原子写、缺席项删除）回 422 `registry_reload_rejected`；写异常 → 500 `content_apply_failed`；`_SYNC_HIGHEST_VERSION` 仅成功后更新（`:8377`）。全 diff 中 `invalidate()` 仅出现在注释（禁调说明）与旧接口，落位腿零调用 | ✅ 通过 |
| 鉴权两层 AND | `_content_sync_caller_ok:7665-7678`：`NASGateway/` UA 前缀 ∧ `request.get("client_ip")` ∈ `_sync_caller_ips_face()` 精确 IPv4 合取，禁 XFF；`h_admin_registry_status:7809` 与 `h_admin_registry_content_sync:8081` 同门（内核 key 闸 401 先于路由沿旧接口时序） | ✅ 通过 |

### 2. 随票必要修复

| 判据 | 证据锚点 | QA 结论 |
|---|---|---|
| `_MODE_CLOSED` 删除而非扩围（全仓 grep 零实代码命中） | `git diff` 删 `_MODE_CLOSED = ("image","video","audio")` 与 `_entry_shape_bad:142-144` mode 闭集分支；QA 计数 `registry_face.py` 中 `_MODE_CLOSED` 仅 1 行命中且为注释（`:63` 残留提及「`_MODE_CLOSED` 闭集已删」）；新册 R12b-2 断言 `not hasattr(rf, "_MODE_CLOSED")` 且 `mode: music` 不拒 | ✅ 通过 |
| `_FIELD_TYPES` 收窄为渲染安全最小结构闸 | `registry_face.py:70-78`：仅 `bindings/defaults/params/references: dict`；`aliases`/`capabilities` 改在 `_entry_shape_bad:190-198` 逐项核（`isinstance(list)`＋元素为非空字符串/字符串）；`mode` 语义权交还 B 侧数据真源加载期 `_build`（注释 `:57-67`） | ✅ 通过 |
| `declared_paths()` 二元签名与 `why` 折叠零改 | `registry_face.py:84-96`：`declared_paths()` 调 `declared_paths_ex()` 后折叠 `why` 恒为 `"registry_path_unset"`；`declared_paths_ex():101-146` 四因细归因（`declaration_read_failed`/`registry_paths_section_missing`/`registry_paths_instances_invalid`/`registry_path_unset_no_valid_instance`） | ✅ 通过 |
| `_registry_gate` 改为 `load_state != "ok"` 一律 403 | `split_gateway.py:832-875`：`face is None` → `_registry_403_body(fwhy)`；`face` 在岗但 `_registry_load_state() != "ok"` → 403 `registry_degraded`（detail 载 `fwhy` 或前 4 条 `last_rejections`）；`not_in_registry` 零改 | ✅ 通过 |
| 403 码表七类齐全、三透传点复用同一映射 | `_registry_403_body:797-829` 单一映射：申报四因 → `registry_path_unset`（detail 载 `declared_paths_ex` 细归因）/ `absent` → `registry_file_absent` / 解析类 `shape/parse rejected` → `registry_parse_failed` / 结构坏形·整份拒·last-good → `registry_load_rejected` / 消费层 skip·权重面空（`_registry_gate:853-866`）→ `registry_degraded` / `not_in_registry`（`:867-874` 零改）/ `references_unsupplied`（`_registry_h_generate:1004-1012` 零改）。透传点：`:852` `_registry_gate`、`:989` `_registry_h_generate`（`hit is None` 且 `why` 非空）、`:5264-5270` `intake refused` 打印补 `detail=` 摘要 | ✅ 通过 |
| `_registry_entry_or_none` 签名零改 | `split_gateway.py:878-886` diff 未动该函数 | ✅ 通过 |

### 3. 独立复跑测试（基座 `C:/Work/ComfyUI-cu130/py-base-cu130/python.exe`，Python 3.13.11）

QA 独立现跑（非采信回执），逐册：

| 册 | QA 结果 | 备注 |
|---|---|---|
| `tests/selftest_registry_hash_content_sync.py`（新建） | **47 passed, 0 failed**（exit 0） | A-1~A-10 全绿；`grep -c "^PASS"` = 47 |
| `tests/selftest_registry_sync.py` | **34 passed, 0 failed**（exit 0） | S1–S8 零改全绿 |
| `tests/selftest_registry_consume.py` | **55 passed, 1 failed**（exit 1） | 唯一红 R7b，见 §三 R7b 预存判定 |
| `tests/selftest_comfy_split_parity.py` | **78 passed, 0 failed**（exit 0） | P0 18 枚目录闭集绿；两源 blob 钉现算命中（见下） |
| `tests/selftest_termdom_rename.py` | **233 passed, 0 failed**（exit 0） | T0a 路由闭集 20 枚绿；VA-1 两枚本体 sha 滚更后绿 |

parity 两源 sha 滚更现算（git blob sha1 口径，raw / CRLF→LF 归一双态并收，QA 独立复算）：

| 文件 | PINNED | QA 现算 raw | QA 现算 norm | 结论 |
|---|---|---|---|---|
| `split_gateway.py` | `08724d9f313f401837a2fa78ea70b6a36c55dbbd` | `4e85a08f803f…` | `08724d9f313f…` | ✅ norm 命中（raw 随注与回执一致） |
| `registry_face.py` | `c6f7b41ff4bd4343c717e760c73cc681e0d080f2` | `c6f7b41ff4bd…` | `c6f7b41ff4bd…` | ✅ 双态命中 |

路由闭集 18→20：`tests/selftest_termdom_rename.py:191-197,214-220` 新增 `REGISTRY_HASH_CONTENT_SYNC_LEG` 两枚，T0a 文案滚为 20 枚，复跑绿。

#### R7b 预存判定（证据）

- 断言（`tests/selftest_registry_consume.py:1036-1046`）：递归 `os.walk(gateway/)` 扫 `.py/.yaml/.json`，含 `alias_map`/`capability_map`/`synonym` 任一即红。
- QA 工作树实测红行：`FAIL R7b … hits=['tokenizer.json:synonym', 'vocab.json:synonym', 'tokenizer.json:synonym', 'vocab.json:synonym']`（与回执一致）。
- 命中定位：QA `grep -rln "synonym" gateway/ --include="*.py" --include="*.yaml" --include="*.json"`（排除 `gateway/models/` 后**零命中**）；命中全部落在 `gateway/models/` 下的权重数据文件：`bert-base-uncased/tokenizer.json`、`cosyvoice/Fun-CosyVoice3-0.5B/.../CosyVoice-BlankEN/vocab.json`、`TTS/IndexTTS-2.5/qwen0.6bemo4-merge/tokenizer.json`、`TTS/IndexTTS-2.5/qwen0.6bemo4-merge/vocab.json`、`TTS/qwen3_tts/Qwen3-TTS-12Hz-1.7B-VoiceDesign/vocab.json`（均为 tokenizer vocab 词表中含 `synonym` 词条的数据内容，非代码词汇面）。
- HEAD 对照：`git archive HEAD gateway` 导出 HEAD 树，`grep -rn "synonym\|alias_map\|capability_map"` 命中 **0**；`git ls-tree -r HEAD -- gateway/models/` 中 tokenizer/vocab 文件计数 0；且 `gateway/models/*` 被 `.gitignore:10` 忽略（仅 `extra_model_paths.yaml` 放行）——即这些命中文件是他席搬迁落盘的未跟踪权重实体，HEAD 根本不存在，**与本票写域（`registry_face.py`/`split_gateway.py`/三册测试）零交集**。
- 判定：**R7b 为预存环境命中，非本票引入**。本票 `git diff` 对 `gateway/models/` 仅 `extra_model_paths.yaml`（HJH 键），未触任何 tokenizer/vocab 文件。属 R7b 判据面过宽（`os.walk` 误扫 `gateway/models/` 数据目录）既有问题，建议另票收窄判据面（排除 `gateway/models/`），本票不修。

### 4. B 侧身份纪律

- `gateway/plugins/comfy_split/registry_face.py` 与 `split_gateway.py` 及新建 `tests/selftest_registry_hash_content_sync.py` 中 grep `B 侧网关`/`B侧网关`/`handlers\.py` → **零命中**。
- `split_gateway.py:7651-7652` 注释：`B 侧身份＝MCP 服务＋权重/工作流注册表与工作流模板统一数据唯一真源（语义校验权在数据真源加载期 _build，非 MCP/REST 出口）`，与勘误件 E-1 口径一致；`registry_face.py:57-67` 注释称「B 侧数据真源加载期 `_build`（上游仓 gateway/registry.py:391-558）」，未称 B 侧为网关。✅ 通过

### 5. 写域边界

| 判据 | 证据 | 结论 |
|---|---|---|
| 申报面、内核零改 | `git diff HEAD -- gateway/plugins/comfy_split/plugin_declaration.json gateway/plugins/comfy_split/plugin_declaration.py gateway/collector_proxy.py gateway/keyauth.py gateway/gate_registry.py gateway/plugin_bootstrap.py gateway/plugin_registry.py gateway/hook_registry.py` → **空 diff** | ✅ 通过 |
| 零新增 `.py` 件（parity P0 闭集 18 枚） | parity P0 闭集复跑绿（78/78）；`git status` 未跟踪 `.py` 仅新册 `tests/selftest_registry_hash_content_sync.py`（测试件，票面授权） | ✅ 通过 |
| RoundAbout 上游仓、权重二进制零改 | 本票 diff 未涉 `C:/Work/ComfyUI-cu130/ComfyUI/custom_nodes/ComfyUI-Roundabout`；`gateway/models/` 仅他席 `extra_model_paths.yaml` 键增 | ✅ 通过 |
| 零进程操作、无部署、无 git 写 | QA 全程只读复核＋独立复跑（夹具在 `tempfile.mkdtemp` 内，`start_runtime`/`handle_request` 进程内）；未杀/重启任何进程，未提交 git。施工回流件声明与 `git status` 未提交状态一致 | ✅ 通过 |

## 四、必改项清单

**零必改项。** 施工按裁定修订版（删闭集而非扩围）与勘误件身份口径落地，与回执所报一致；五册复跑逐册吻合，唯一红 R7b 已证预存。

## 五、投递前对账义务声明

本验收报告未引用 `claim-commitment-governance` 技能 `claim-register.md` 实例件内主张（本票验收口径以现读代码/diff/复跑读数为证据，claim 登记表不在本票投递链中）；如主理人投递时需对账，该表尾段「投递前对账」槽行由投递方另行核实——本报告随件登记此例外情形，不静默投递。

## 六、签字

- 验收席：QA 席 `regsync-v2-verify`
- 结论：**PASS**（必改项零；非阻塞观察 OBS-Q1 / OBS-Q2 登记备查）
- 交付：本报告 `.collab/audits/QA验收-TK-FEAT-REGISTRY-HASH-CONTENT-SYNC-20261229-1-20261229.md`（append-only 新件）；不自行修复，发现项只登记。
