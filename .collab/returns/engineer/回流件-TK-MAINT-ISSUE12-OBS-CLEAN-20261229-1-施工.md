# 回流件 · TK-MAINT-ISSUE12-OBS-CLEAN-20261229-1 施工

## 回流头

- 票 ID：`TK-MAINT-ISSUE12-OBS-CLEAN-20261229-1`
- 席位 ID：obs-clean-eng（工程师席）
- 实例 ID：本票新鲜实例（serial-gate 一票一实例）
- 回流态：**部分完成**（施工三件全部落位、P1 钉绿、其余四册全绿；parity 册 P0 闭集唯一红 `extra=['offline_derive.py']` 归并行票在途未跟踪件，不在本票写域，见 ②）
- 迁移登记：state-transition.py --return-type 部分完成
- 完工 HEAD：`git rev-parse --short HEAD` 未执行（禁 git 写，HEAD 读数留 QA 面；本票零 git 写）
- commit：无（禁 git 写）

## 正文四节（自包含）

### ① 完成范围

- **S-1 O-3 收单**：`gateway/plugins/comfy_split/split_gateway.py` `_registry_load_state`（现 :777–785）降为薄包装，docstring 保留，函数体仅两行：
  ```python
  _guard, state, why = _registry_face.registry_load()
  return _registry_status_load_state(state, why)
  ```
  `_registry_status_load_state`（:7698–7711）零改，`_registry_gate` 调用面零改（diff 中 `_registry_gate` 邻域改动均为源票 TK-FEAT-REGISTRY-HASH-CONTENT-SYNC-20261229-1 并行在途内容，非本票写入；本票对该函数零改）。
- **S-2 O-4 三钉**：`tests/selftest_registry_hash_content_sync.py` 的 `a6_music_and_403()` 既有钉（A-6a–e）之后追加 7 枚 rec：四态等值格 4 枚（A-6eq ok / degraded / last_good_kept / unavailable）＋ A-6f 纯 absent（HTTP `/comfy/generate` 403 `registry_file_absent`）＋ A-6g 保旧反向钉（直调 `_registry_403_body("absent (last-good kept)")` → `registry_load_rejected` + detail 含原 why）＋ A-6h 解析臂（直调 `_registry_403_body("shape/parse rejected: models.yaml read/parse failed: boom")` → `registry_parse_failed`）。构造形制沿票钉死：`ok`=`_reset_state()`；`degraded`=A-6c 形制缺位模板；`last_good_kept`=装合法面 `registry_load()` 一次后删 `models.yaml` 不 `rf.invalidate()`；`unavailable`=`_write_decl(registry_present=False)` + `rf.invalidate()`。`:815` 第二子句默认零触。
- **C-4 parity 钉滚更**：`tests/selftest_comfy_split_parity.py` 仅 `PINNED["split_gateway.py"]` 滚更：`08724d9f313f401837a2fa78ea70b6a36c55dbbd` → `676c6626ea83ba37b486ebe8a27a570ae68f7599`（CRLF→LF 归一态现算，raw 态 `6b48bb4d4dbed34744f86a3a99bcc0b74c04f4d9` 随注），注释块增 rev-ISSUE12-OBS-CLEAN 行。`registry_face.py` 钉零触。

### ② 未完范围／阻塞点

**parity 册 P0 闭集唯一红（非本票施工面）**：`selftest_comfy_split_parity.py` 实测 `77 passed, 1 failed`，唯一红为 `P0 closed-set exact (stage=4, expect 18 files)`，详情 `missing=- extra=['offline_derive.py']`。`gateway/plugins/comfy_split/offline_derive.py`（10713 B，未跟踪 `??`，mtime 2026-12-29 15:38）系并行票在途新件，非本票三件之列；本票写域闭集不含 P0 闭集扩目（`PINNED` 应到集扩目属他票合法改码范畴），故不代扩目。工作面为共享多票脏面：`registry_face.py`（mtime 15:20）、`tests/selftest_registry_consume.py`、`tests/selftest_termdom_rename.py` 等并行在途改动同样非本票写入。**所需输入**：并行票收口后 P0 闭集扩目由其主理人/部署席统一滚更 parity 应到集；QA 独立复跑时以 P0 扩目后的状态判 78/78。

其余：无。`:815` 第二子句默认零触（本票不预设删/留，留待后续票裁）。

### ③ 验收自测读数

解释器：`C:/Work/ComfyUI-cu130/py-base-cu130/python.exe`（基座 anaconda，aiohttp/yaml 在岗）

| 验收格 | 命令 | 实测读数 | 对票格 |
|---|---|---|---|
| C-1 四态等值格 | `python -B tests/selftest_registry_hash_content_sync.py` | `PASS A-6eq ok / degraded / last_good_kept / unavailable`（4/4） | ✓ 全绿 |
| C-1 收单形制 | 现读 `split_gateway.py:777–785` | 函数体仅两行转发，docstring 保留 | ✓ |
| C-2 A-6f/g/h | 同上册 | `PASS A-6f registry_file_absent` / `PASS A-6g registry_load_rejected` / `PASS A-6h registry_parse_failed` | ✓ 全绿 |
| C-2 grep 落位 | `grep -rn "registry_file_absent\|registry_parse_failed" tests/selftest_registry_hash_content_sync.py` | 命中 :601/:610/:612、:624/:628/:629 | ✓ |
| C-3 hash_content_sync | `python -B tests/selftest_registry_hash_content_sync.py` | `RESULT: 54 passed, 0 failed`（47 → 54） | ✓ |
| C-3 registry_sync | `python -B tests/selftest_registry_sync.py` | `RESULT: 34 passed, 0 failed` | ✓ |
| C-3 registry_consume | `python -B tests/selftest_registry_consume.py` | `RESULT: 55 passed, 1 failed`（唯一红 R7b `gateway face zero translation vocab`，预存，零触） | ✓ 预存 |
| C-3 termdom_rename | `python -B tests/selftest_termdom_rename.py` | `RESULT: 233 passed, 0 failed` | ✓ |
| C-4 parity 钉 | `python -B tests/selftest_comfy_split_parity.py` | `PASS P1 blob pin split_gateway.py 676c6626`；`PASS P1 blob pin registry_face.py c6f7b41f`（钉零触） | ✓ 钉绿 |
| C-3 parity 全册 | 同上 | `RESULT: 77 passed, 1 failed`（唯一红 P0 extra `offline_derive.py`，见 ② 并行票在途） | ✗ 残红具名 |
| C-5 写域复核 | `git diff` / `git status --short` | 本票三件：`split_gateway.py`（仅 `_registry_load_state` hunk）、`tests/selftest_registry_hash_content_sync.py`（增钉，未跟踪新件）、`tests/selftest_comfy_split_parity.py`（仅钉滚更＋rev 行）；工作面其余 8 件改动＋`offline_derive.py` 未跟踪均为并行票在途（mtime 早于本票） | ✓ 本票三件内 |

### ④ 边界申报

- **禁动面零触**：`registry_face.py`（本票零写入，工作面 diff 属源票在途）、`plugin_declaration.json/py`、内核四件、上游仓 `ComfyUI-RoundAbout/`、`docs/`、`.archive/`、`audits/`、v1/v2/v3/FOR-POST、判词件、复核件、QA 报告——本票未写任何一处。
- 进程零动：未动 8080、未重启、未发 HTTP（测试夹具为 in-process `handle_request`，零监听）。
- git 零写：无 commit / amend / rebase；仅 `git diff` / `git status` 只读核查。
- 临时工作物：测试夹具全指系统 temp，零仓内落盘。
- claim 登记表：本票内部施工票，非外发件，不引用 claim-register 实例件（票头「投递前对账义务声明」例外情形随件登记）。

## 施工后文件 sha256

- `gateway/plugins/comfy_split/split_gateway.py`：`fb6febbbfad03ea8083c80f7022cedad8735a306453fed037d456c17c7354240`
- `tests/selftest_registry_hash_content_sync.py`：`03c0ec897f741921f8c54a238048c297d999456be63ee1b49d67f7e2a2f54030`
