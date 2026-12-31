# QA 独立验收 · TK-MAINT-ISSUE12-OBS-CLEAN-20261229-1（#12 观察项 O-3/O-4 清理）

- 验收席：obs-clean-qa（QA 席）
- 日期：2026-12-29
- 验收方式：只读独立复跑。未改生产代码/测试件/配置，未动进程，未发 HTTP，未写 git；报告 append-only 落本件。
- 解释器：`C:/Work/ComfyUI-cu130/py-base-cu130/python.exe`，命令形制 `python -B tests/<册>.py`（与施工回流件同一口径）。

## 总判词：PASS 带非阻塞观察

本票三件（`split_gateway.py` 薄包装收单、`selftest_registry_hash_content_sync.py` 增钉 7 枚、`selftest_comfy_split_parity.py` 钉滚更）逐格独立复跑全绿：行为零变更（`_registry_load_state` 仅两行转发，判定序零重排、降级三析取零删臂；`_registry_status_load_state` 与 `_registry_403_body` 与 `:815` 子句零触）、钉面补齐（四态等值格 4/4 + A-6f/g/h 全绿）、parity 钉值按 git blob 口径现算命中。parity 册唯一残红 P0 `extra=['offline_derive.py']` 归属已证为并行票 TK-FEAT-SPLIT-SCRIPT-UNIFY-20261229-1 在途未跟踪件（mtime 早于本票约 1 小时、早于本票回流件约 1 小时），非本票引入、非本票写域，登记为非阻塞观察，不判本票 FAIL。registry_consume 唯一红 R7b 与票 C-3 预存判据面过宽登记一致，另票收窄，本票零触。

**必改项：无。**

## 验盘（投递件与施工自报对齐）

| 件 | 期望 sha256 | 实测 sha256 | 结论 |
|---|---|---|---|
| 票体 `TK-MAINT-ISSUE12-OBS-CLEAN-20261229-1.md` | `41a4b7210bc031b07e8b1fea214b0a00736a32226aaaedc49f513a5a1bd96a63` | 同 | ✓ |
| 回流件 `回流件-TK-MAINT-ISSUE12-OBS-CLEAN-20261229-1-施工.md` | `189f5434939bac375a62c198d3301daa1871c929bc294568cdb63211bedbe6b3` | 同 | ✓ |
| `gateway/plugins/comfy_split/split_gateway.py`（回流件自报） | `fb6febbbfad03ea8083c80f7022cedad8735a306453fed037d456c17c7354240` | 同 | ✓ |
| `tests/selftest_registry_hash_content_sync.py`（回流件自报） | `03c0ec897f741921f8c54a238048c297d999456be63ee1b49d67f7e2a2f54030` | 同 | ✓ |

工作面 HEAD：`9f56299`（只读 `git rev-parse --short HEAD`）。

## 逐格取证

### C-1 O-3 收单 —— 通过

现读 `split_gateway.py:777–786`：`_registry_load_state` 保留 docstring，函数体仅两行：

```python
_guard, state, why = _registry_face.registry_load()
return _registry_status_load_state(state, why)
```

唯一实现源 `_registry_status_load_state`（:7690–7703）判定序现读确认：`state is None → unavailable` → `last-good → last_good_kept` → `_registry_weight_face()` 刷新 → `why or fwhy or last_rejections()` 三析取 → `degraded`，余 `ok`，零重排零删臂。

`git diff -U0` 11 个 hunk 归属复核：薄包装 hunk（`@@ -773,0 +777,47`）与 `_registry_403_body`、门面、状态接口等其余 hunk 均为源票 TK-FEAT-REGISTRY-HASH-CONTENT-SYNC-20261229-1 并行在途新增（HEAD `9f56299` 时 `split_gateway.py` 尚无 `_registry_load_state`/`_registry_403_body`/`_registry_status_load_state`，三者均在工作面 diff 中以 `+` 新增）。本票写入面收窄于薄包装：其余 hunk 内容与源票 S-7/§5.2 映射一致，本票对 `_registry_status_load_state`、 `_registry_403_body`、 `_registry_gate` 零改（现读 `_registry_gate` :824 起 `face, fwhy = _registry_weight_face()` 等结构与 diff 增量对应源票降级拒发腿，非本票 hunk）。

四态等值格独立复跑（`selftest_registry_hash_content_sync.py` 整册，见 C-3），逐行 PASS：

```
PASS  A-6eq ok: _registry_load_state == _registry_status_load_state (*registry_load()[1:]) == 'ok'
PASS  A-6eq degraded: ... == 'degraded'
PASS  A-6eq last_good_kept: ... == 'last_good_kept'
PASS  A-6eq unavailable: ... == 'unavailable'
```

构造形制现读 `tests/selftest_registry_hash_content_sync.py:566–599`：`ok`=`_reset_state()`；`degraded`=A-6c 形制缺位模板 + `cg._REG_FACE = None`；`last_good_kept`=`_reset_state()` 装合法面后 `rf.registry_load()` 一次再删 `models.yaml` 且**不** `rf.invalidate()`（`_CACHE` 在岗保旧）；`unavailable`=`_write_decl(registry_present=False)` + `rf.invalidate()`。与票 S-1 钉死形制逐项一致。等值断言为 `a == b == state_name` 双等值，非仅两函数自洽。

### C-2 O-4 三钉 —— 通过

现读 `tests/selftest_registry_hash_content_sync.py:600–630`，三钉落位与票 S-2 逐项对照：

- **A-6f 纯 absent（HTTP 钉）**：:603–612 `_reset_state()` → `os.remove(REG/models.yaml)` → `rf.invalidate()`（无在岗缓存）→ `cg._REG_FACE = None` → `call("POST", "/comfy/generate")` 断言 403 且 `_err_of(r6)["code"] == "registry_file_absent"`。复跑 PASS。
- **A-6g 保旧反向钉（直调纯函数，非 HTTP）**：:617 `cg._registry_403_body("absent (last-good kept)")` 断言 `error == "registry_load_rejected"` 且 detail 含 `"absent (last-good kept)"`。现读生产码 :803–806 `last-good` 先行臂先于 :807 `absent` 臂，钉死保旧先行覆盖。复跑 PASS。
- **A-6h 解析臂（直调纯函数）**：:625–629 `cg._registry_403_body("shape/parse rejected: models.yaml read/parse failed: boom")` 断言 `error == "registry_parse_failed"`（生产码 :810–813 `shape/parse rejected` + `read/parse failed` 命中）。复跑 PASS。

`tests/` 全域 grep：`registry_file_absent` 命中本册 :601/:610/:612，`registry_parse_failed` 命中本册 :624/:628/:629，落位唯一、形态符合票 S-2。`:815`（现读 :807）第二子句 `("absent" in w and "shape/parse" not in w)` 现读确认未改（diff 中 `_registry_403_body` 整体为源票新增 hunk，子句与源票面值一致，本票零触）。

### C-3 五册独立复跑 —— 通过（两处残红已定性）

| 册 | 命令 | QA 实测 | 施工自报 | 对照 |
|---|---|---|---|---|
| `selftest_registry_hash_content_sync.py` | `python -B tests/selftest_registry_hash_content_sync.py` | `RESULT: 54 passed, 0 failed`，exit 0 | 54/54 | ✓ |
| `selftest_registry_sync.py` | `python -B tests/selftest_registry_sync.py` | `RESULT: 34 passed, 0 failed`，exit 0 | 34/34 | ✓ |
| `selftest_registry_consume.py` | `python -B tests/selftest_registry_consume.py` | `RESULT: 55 passed, 1 failed`，exit 1 | 55/56 | ✓ 唯一红同 |
| `selftest_comfy_split_parity.py` | `python -B tests/selftest_comfy_split_parity.py` | `RESULT: 77 passed, 1 failed` | 77/78 | ✓ 唯一红同 |
| `selftest_termdom_rename.py` | `python -B tests/selftest_termdom_rename.py` | `RESULT: 233 passed, 0 failed`，exit 0 | 233/233 | ✓ |

- **consume R7b**：唯一红 `FAIL R7b gateway face zero translation vocab (alias_map/capability_map/synonym = AC-4 grep) :: hits=['tokenizer.json:synonym', ...]`，与票 C-3 预存登记（判据面过宽，另票收窄，本票零触）一致；`tests/selftest_registry_consume.py` mtime 2026-12-29 15:27:05，早于本票票体落盘（16:41:49）与回流件（16:45:34），非本票写入。
- **parity P0**：唯一红 `FAIL P0 closed-set exact (stage=4, expect 18 files) missing=- extra=['offline_derive.py']`。归属判定见下节。

### C-4 parity 钉滚更 —— 通过

parity 钉形制为 git blob sha1（现读 `git_blob_sha1:948–949`：`sha1(b"blob %d\x00" % len(raw) + raw)`），P1 判据为 raw 态或 CRLF→LF 归一态任一命中（:987–989）。QA 按该口径现算：

```
split_gateway.py  raw  = 6b48bb4d4dbed34744f86a3a99bcc0b74c04f4d9（与钉注释 raw 随注一致）
split_gateway.py  norm = 676c6626ea83ba37b486ebe8a27a570ae68f7599（== PINNED 钉值 ✓）
registry_face.py  raw  = norm = c6f7b41ff4bd4343c717e760c73cc681e0d080f2（== PINNED 钉值 ✓）
```

（裸文件 sha1 与钉值不符属预期——钉值以 git blob 头口径现算，非裸文件哈希；首算裸 sha1 后已改用 `git_blob_sha1` 形制复算，命中。）

`git diff -U0 -- tests/selftest_comfy_split_parity.py` 钉值变更仅两行：`split_gateway.py` `bf91843c…→676c6626…`、`registry_face.py` `ab6c8972…→c6f7b41f…`。后者滚更注释为 rev-REGISTRY-HASH-CONTENT-SYNC（源票随修），`rev-ISSUE12-OBS-CLEAN` 注释块仅 1 处（:866），其下仅 `split_gateway.py` 钉值行变更——`registry_face.py` 钉对本票零触。复跑 P1 行：`PASS P1 blob pin split_gateway.py 676c6626`、`PASS P1 blob pin registry_face.py c6f7b41f`。

### C-5 写域复核 —— 通过（工作面多票脏面已逐件定性）

`git status --short` / `git diff --stat`：工作面 M 11 件 + 未跟踪件大批。本票三件：

1. `gateway/plugins/comfy_split/split_gateway.py` —— 薄包装 hunk（:777–786）为本票写入，其余 10 hunk 归源票 TK-FEAT-REGISTRY-HASH-CONTENT-SYNC-20261229-1 在途（mtime 16:44:10，与回流件 16:45:34 同窗口）。
2. `tests/selftest_registry_hash_content_sync.py` —— 未跟踪新件（源票建册 + 本票增钉 7 枚），mtime 16:44:30；增钉段 :566–630 现读核实。
3. `tests/selftest_comfy_split_parity.py` —— 钉滚更（本票 rev 行 + 源票两枚钉滚更）与解释器路径 `python→py-base-cu130` 两行（并行在途），mtime 16:44:38。

禁动面零 diff 实证：`git diff --name-only -- gateway/collector_proxy.py gateway/keyauth.py gateway/gate_registry.py gateway/plugin_bootstrap.py gateway/plugins/comfy_split/plugin_declaration.json gateway/plugins/comfy_split/plugin_declaration.py docs/ .archive/` 输出为空；`registry_face.py`（mtime 15:20:27，早于本票票体）diff 归源票（`_MODE_CLOSED`/`_FIELD_TYPES`/declared_paths_ex 等 S-7 随修，与 parity 注释 rev-REGISTRY-HASH-CONTENT-SYNC 对应）。其余 M 件（`extra_model_paths.yaml`、`selftest_condcache_writeback*.py`、`selftest_media_profile.py`、`selftest_scalar_return.py`、`selftest_te_sm_adapt_v2.py`、`selftest_termdom_rename.py`）mtime 均 ≤ 15:27:31，早于本票票体 16:41:49，属并行票在途。回流件落 `.collab/returns/engineer/` 属本票写域。

## parity P0 残红归属判定：并行票在途，非本票引入

- `gateway/plugins/comfy_split/offline_derive.py`（10,713 B）：`git ls-files --error-unmatch` 报未跟踪（`??`）；mtime 2026-12-29 15:38:23——早于本票票体落盘（16:41:49）约 64 分钟，早于本票回流件（16:45:34）约 67 分钟。
- 同票配套 `tests/selftest_offline_derive.py` mtime 15:38:42 亦未跟踪；并行票 `TK-FEAT-SPLIT-SCRIPT-UNIFY-20261229-1.md` mtime 15:36:51——三件同窗口成组，归属 TK-FEAT-SPLIT-SCRIPT-UNIFY 在途一致。
- P0 闭集扩目（`PINNED` 应到集 +18→19）属新文件入册的合法改码范畴，不在 OBS-CLEAN 写域闭集（票 §④ 仅 parity 钉值滚更，不含扩目），施工席未代扩目符合票面。P1 两枚钉（`split_gateway.py` / `registry_face.py`）复跑全绿，残红仅 P0 闭集计数一处。
- **判定：非阻塞观察。** 应由 TK-FEAT-SPLIT-SCRIPT-UNIFY-20261229-1 票收尾时统一滚更 parity P0 闭集扩目（与 QA 验收件 `QA验收-TK-FEAT-SPLIT-SCRIPT-UNIFY-20261229-1-20261229.md` 同链）；该票收口后本册预期 78/78（19 枚集）。

## 部署硬门核对

本票施工不部署、QA 不动进程/不发 HTTP——符合票 §③ 灰度硬门。换件与 `GET /comfy/admin/registry-status` 验 `load_state="ok"`、`rejection_count==0` 由部署席另派（HTTP 腿属 O-5 持凭实证，不在本票范围）。本验收不代签部署判据。

## 必改项清单

**必改项：无。**

## 非阻塞观察

1. **parity P0 闭集残红**：`offline_derive.py` 未跟踪在途件（TK-FEAT-SPLIT-SCRIPT-UNIFY-20261229-1），P0 闭集扩目由该票收尾统一滚更；本票验收结论不受影响，部署/收口时应以扩目后 78/78 复跑为准。
2. **registry_consume R7b 预存红**：判据面过宽（`synonym` 命中 `tokenizer.json`/`vocab.json`），票 C-3 已登记另票收窄，本票零触。
3. `split_gateway.py` 工作面 diff 916 行中源票在途 hunk 占比大（状态接口 813 行新 handler 面），本票薄包装仅 9 行代码；入链时应以 hunk 级分拆保本票提交纯度（建议：本票提交仅含 :777–786 薄包装 + hash_content_sync 增钉 + parity rev 行三处）。

## 验收自证

- 全部计数均为 QA 席独立复跑所得（日志留存于验收会话临时目录 `/tmp/qa_obs_*.log`，非仓内落盘）；
- 钉值现算、mtime、git 状态/ diff 均以现读命令取证，未引用施工回流件自报读数作判据；
- 未动进程、未发 HTTP、未写 git，报告为唯一新增件。
