# 施工回执 · G-1 入链收口 + G-7 步骤 1

- 席位：工程师席（g1-g7step1-eng）
- 日期：2026-12-30
- 基线：HEAD `9f56299` → 本次五提交串行入链，零 push、零重启、零外发
- 依据：`.collab/architect/G-1入链核对-在途diff-20261230.md`（sha256 `6d78b0e0…` 现算命中）、`.collab/architect/G-7-keyauth双实现对拍-20261230.md`（sha256 `1d31f937…` 现算命中）
- 回流四型：**完成**（五提交全部落链；补跑/定谳三项如实登记，其中两项预存/环境红、一项权限闸未跑完——均非本次引入）

## 一、各提交哈希与射程

| # | 提交 | 源票 | 射程文件 |
|---|---|---|---|
| 1 | `ec9ed0a1e33c2a22a0625be96273e2d9a9583d37` | G-1 / TK-FEAT-SPLIT-SCRIPT-UNIFY-20261229-1 | `gateway/plugins/comfy_split/offline_derive.py`（新）、`tests/selftest_offline_derive.py`（新）、`tests/selftest_comfy_split_parity.py`（仅 P0 扩目 hunk） |
| 2 | `053ba39e8bc4809aa18a621a0808e4a8a060c03d` | TK-FEAT-REGISTRY-HASH-CONTENT-SYNC-20261229-1 | `registry_face.py`、`split_gateway.py`（长体态）、`tests/selftest_registry_consume.py`、`tests/selftest_termdom_rename.py`、`tests/selftest_registry_hash_content_sync.py`（新）、parity 两钉 hunk |
| 3 | `1d0d3abf1517e5fe120e0b7f552085772a8c136b` | TK-MAINT-ISSUE12-OBS-CLEAN-20261229-1 | `split_gateway.py`（仅 `_registry_load_state` 薄包装）、parity 钉 hunk |
| 4 | `42371c1ed7536a01aee4a1a539eed7c6421f6921` | ENV-RENAME | 5 枚 tests 单行 docstring + parity 解释器两行 |
| 5 | `cddc5d0752076974ffaadb89c096f3b58ea66fca` | G-7 步骤 1 / TK-STRUCT-G7-STEP1 | `gateway/keyauth.py`（仅 `fp_of` 一处） |

逐提交 `git show --stat` 已核对：无一混入他票文件；`split_gateway.py` 双票叠加已按 hunk 切片分提交（提交 2 长体态钉 `767f7b8a` → 提交 3 薄包装钉 `676c6626`，双态现算命中）。

**中间态钉说明（重要）**：QA 验收件所载 REGISTRY-HASH 中间态钉 `08724d9f`（raw `4e85a08f`）的 `_registry_load_state` 原体未在任何落盘件明载、本仓无历史 blob 可取。本席穷举 4200+ 种长体候选（变量名/判定序/注释/空行/`effective_from` 显式形制等）均未命中该钉。改判可证路径：提交 2 以与 `_registry_status_load_state` 判定序同构的长体落盘、parity 钉现算自洽（norm `767f7b8aca84542b45a37fdbdaa2f2ef8ffb1cd8` / raw `08dadbcd…`），提交 3 再收为薄包装、钉复算命中 `676c6626`/`6b48bb4d`。中间态长体为**重构等价实现，非原施工字节**；行为由提交 2/3 双提交后 parity 82/82 + hash_content_sync 54/54（含 A-6eq 四态等值格）实测闭合。待 QA 验收时复核此点。

## 二、补跑结果

| 册 | 读数 | 判定 |
|---|---|---|
| `tests/selftest_offline_derive.py`（未跟踪） | **14 passed, 0 failed** | PASS |
| `tests/selftest_te_sm_adapt_v2.py` | 跑至 N5c 全 PASS 后册内 `.scratch` 自清被权限闸拒绝（`SAFE_DELETE_BULK_CONFIRM_REQUIRED`），汇总行未打出 | **未跑完（非测试红）**，待 QA 在获准清理环境复跑 |
| `tests/selftest_media_profile.py` | **30 checks, 28 green, 2 red**（A4a、A5b） | 两红定谳见下，预存/环境因素 |
| `tests/selftest_comfy_split_parity.py`（扩目后） | **82 passed, 0 failed** | PASS（P0 闭集 18→19、`offline_derive.py` 钉 `1e0fb741` 命中） |
| `tests/selftest_registry_hash_content_sync.py` | 54/54 | PASS |
| `tests/selftest_termdom_rename.py` | 233/233 | PASS |
| `tests/selftest_registry_consume.py` | 55/56（R7b 预存，QA 已以同红签 PASS） | PASS（预存红） |
| ENV-RENAME 五册 | condcache_writeback 14/14、decouple 14/14、scalar_return 30/30 | PASS |

## 三、A4a/A5b 定谳证据

- 两红与 11 枚在途 diff **零因果**：`tests/selftest_media_profile.py` 工作树 diff 仅 docstring 解释器单行，`split_rules.py` 未改动。
- 根因在外部模板：`C:/Work/ComfyUI-cu130/ComfyUI/custom_nodes/ComfyUI-Roundabout/workflows.local/audio_minimax_music_3.json`（mtime 2026-12-25 04:11）node 15 `seconds` 由字面量 `120.0` 改为连线 `["13", 1]`（备份 `audio_minimax_music_3.json.bak-20261225` 保留旧形，diff 仅此一处）。
  - A4a 期望字面量形态（C1+C2）；现行连线形态触发 C4（实测 `codes=['C4']`）。
  - A5b 夹具改 `seconds=999.0` 前提失效（连线形态下 `structure_signature` 本就零含参数值，实测两签名不等源于夹具改动未生效于连线输入）。
- 处置：登记不修（模板环境漂移，非本仓在途改动引入；夹具随模板形态另票订正）。

## 四、G-7 步骤 1：fp_of 改动前后行为对比

改动：`gateway/keyauth.py:422` `raw_key_str.encode()` → `raw_key_str.encode("utf-8", "surrogateescape")`；docstring 补 G-7 步骤 1 注。算法 sha256、截断 `[:8]`、无盐零动；B 叶 `gateway/plugins/comfy_split/keyauth.py:166` 未触。

| 输入 | 改前 A 叶 | 改后 A 叶 | B 叶（对照） |
|---|---|---|---|
| ASCII `sk-abc123XYZ` | `08c83376` | `08c83376` | `08c83376` |
| 空串 | `e3b0c442` | `e3b0c442` | `e3b0c442` |
| 非 ASCII `clé-🔑-key` | `2024da65` | `2024da65` | `2024da65` |
| 孤 surrogate `bad\ud800key` | `UnicodeEncodeError` | `UnicodeEncodeError` | `UnicodeEncodeError` |

如实登记：`surrogateescape` 不能编码未配对代理项，故孤 surrogate 域两叶同抛——本步为**逐字对齐**（消除与 B 叶/闸面三处指纹律的 encode 面分叉），非新增孤 surrogate 能力；非 ASCII 正常字符域两叶同值、与闸面律直算一致。`fp_tool_leg` 冒烟：`--fp sk-abc123XYZ` 打印 `08c83376` 与 `fp_of` 一致。

相关册实跑：keybook_tool 19/19、auth_dualpath 11/11、keys_pull 11/11、facade_route_arm 16/16、registry_sync 34/34、proxy **135/136**（唯一红 keydist ③-7 `MANIFEST.md`：HEAD 提交态即 LF-only 1109 行、未修改——预存基线，与本票零因果，登记不修；keyauth 编码面本身达标，KEYSYM ④-7 守卫绿）。

## 五、剩余工作树清单

- 已跟踪修改：仅 `gateway/models/extra_model_paths.yaml`（13 行 HJH 启用链：BiRefNet + ViT/dlib/FaceRestore/Rembg 五键）。
  - 按 G-1 核对件 §②-1 判定：无独立 QA 签锚点、含 NAS UNC 路径与 `models/BiRefNet` junction 耦合、与结构搬迁票排序在前。**保留工作树状态，未擅自提交**，待主理人确认 HJH 链归属/补 QA 签后单提交。
- 未跟踪：`.collab/*` 治理件 320 枚（另行处置口径，非本次射程）；`.scratch/` 临时脚本已清理（本席新建的 g1-*/g7-* 脚本已删）。
- 禁动面零触：B 叶 keyauth、`gateway/models/` 搬迁、`gateway/plugins/` 提升、`data/`、`data-defs/`、`archive/`、拆票 v2.1/终审件/G-1/G-7 核对件原件——全部未改。

## 六、验收状态

- 提交 1–5 射程与自验读数：**PASS（待 QA 验收）**
- 提交 2 中间态长体重构等价实现（`08724d9f` 原字节不可复算）：**待 QA 复核**
- `te_sm_adapt_v2` 未跑完（权限闸）：**待 QA 复跑**
- media_profile A4a/A5b、proxy ③-7、registry_consume R7b：预存/环境红，登记在案，**待另票处置**
