# QA 验收报告 TK-FEAT-SPLIT-SCRIPT-UNIFY-20261229-1

- 验收席：split-script-unify-verify（QA · 独立验收，施工席 split-script-unify-eng 未参与）
- 日期：2026-12-29
- 性质：只读复核 + 只写本验收报告（新文件）；零改生产代码 / 测试件 / 技能包脚本；零进程操作；零 HTTP；零 git 写；零外发；实测全部落系统临时 `GATEWAY_WORK` 隔离树，完工已清理。未引用账本外状态源，全部结论以现读文件与独立复跑输出为据。
- 验收真源（全文现读，哈希与行数逐一对拍通过）：
  - 施工票 `.collab/tickets/TK-FEAT-SPLIT-SCRIPT-UNIFY-20261229-1.md`：41 行 / 5,505 B，sha256 `831cfd668a7335f60101736d38b51a1944f56bff6b4bc632c2b463e1f4aa0cee` ✅ 与派单值一致
  - 评估件 `.collab/architect/评估-统一分段拆分离线脚本-20261229.md`：156 行 / 21,673 B，sha256 `57d9ac404ebee47fcbc2adb515672b423dddc3fe9d7b7010aa32c69c06fd9ab8` ✅ 与派单值一致
  - 施工回流件 `.collab/returns/engineer/回流件-TK-FEAT-SPLIT-SCRIPT-UNIFY-20261229-1-施工.md`：全文现读（70 行）
- 施工落点（独立现读）：`gateway/plugins/comfy_split/offline_derive.py`（221 行）、`tests/selftest_offline_derive.py`（214 行）；`git status --porcelain` 仅此两件 + 回流件为本票新增（`??`）。`M gateway/plugins/comfy_split/split_gateway.py`（914+ / 10−）与 `M gateway/plugins/comfy_split/registry_face.py`（76+ / 27−）已核对归他票：TK-FEAT-REGISTRY-HASH-CONTENT-SYNC-20261229-1 回流件（`.collab/returns/engineer/回流件-TK-FEAT-REGISTRY-HASH-CONTENT-SYNC-20261229-1-施工.md:14-15`）明确这两件为该票写域（删闭集 / 新增 registry-status 与 registry-content-sync 路由），本票零触。`git diff --stat HEAD -- gateway/plugins/comfy_split/split_rules.py` 为空（零 diff）。

## 结论：PASS

必改项：**无**。A1–A9 逐格独立复核全部通过；20 枚真实模板干跑与 `--write` 独立复跑逐行与评估件 §2 基线零差异；自测册独立复跑 14 passed / 0 failed。残留仅登记两项非必改事项（§④），均不阻断验收：① 8080 进程 `GATEWAY_WORK` 现值未对拍（零进程操作禁令内，本票设计如此，工具报告头已声明前置条件，实际执行由主理人 / 运维对拍后 `--write`）；② 自测册 A1 断言含弱子串 `"True" in r1.stdout`（见 §②-5 说明，属断言强度非功能缺陷，14 格全绿且独立 20 枚复跑已覆盖该面）。

## ① 逐项验收表

| # | 验收点 | 判据 | 独立复核证据 | 结论 |
|---|---|---|---|---|
| 1 | 零新规则 | 工具只调用 `split_rules` 纯函数，无自写采样器识别 / 切点推导 / 桥选型 / 校验门，无类名登记表，无硬编码工作流路径；`--workflows` 必填；`--dry-run` 与 `--write` 互斥；默认 dry-run | 全文逐行读 `offline_derive.py`：import 闭集＝标准库（argparse/json/os/sys）+ 兄弟叶 `env` + `split_rules`（:52-62）；调用面仅 `find_samplers`(:105)/`classify`(:109)/`h3_markers_in`(:110)/`derive`(:112)/`structure_signature`(:127)/`replayable`(:128)/`store`(:141)/`lookup`(:147)/`payload_gate`(:148)。`grep -n "KSampler\|SaveLatent\|EXEC_SAMPLERS\|CACHE_CLASSES\|H3_MARKER\|utility_\|ace_step\|seedvr2\|video_minimax\|ComfyUI-cu130\|Roundabout"` 仅命中 docstring 阐释 Utility 定论的两行（:31-32），零入判据面；正文无任何类名字面 / 模板路径 / 桥家族字面。`--workflows required=True`（:201）；互斥 `ap.error` 退出 2（:211-212）；`write=args.write` 默认 False 即 dry-run（:217）。独立复跑互斥与缺参均 rc=2（自测册两格 PASS）。唯一自写谓词 `is_api_graph`（:69-73）为结构判据（dict 且值带 `class_type`），无类名表，符合票 §②-1 | ✅ |
| 2 | 处理序与失败不折叠 | 读失败→`load-fail`；非 API 形→`non-api-format`；`derive` 返 `(None, reason)`→`derive-none`；`ShapeHardFail` 单独捕获→`hard-fail`；`derive` ok 后 `replayable` 门；`--write` 时写 `source="offline:derive"` 后 `store`；落盘后 `lookup` + `payload_gate` + `replayable` 三门复验；退出码闭集 | `process_one` :93-155 逐段与票 §②-1 对拍一致；`FAIL_STATES`（:65）含 hard-fail/gate-rejected/verify-fail/load-fail；`run()` :193-195 以 `startswith` 兼顾带括号形 `hard-fail(<code>)`。未调 `resolve_recipe`（grep 全文零命中）。`source` 写入配方体（:139-140）后才 `store`（:141），`store` 缺省腿 `runtime:derive` 不会覆盖（`split_rules.py:1430` 的 `recipe.get("source", ...)`） | ✅ |
| 3 | 20 枚实测对拍（dry-run） | derive-ok=16（img 9 + av 7）+ derive-none(no-exec-sampler)=3 + non-api-format=1；逐枚 sig/bridge/cut_payload/cond/shape/replayable 与评估件 §2 一致；`utility_seedvr2_upscale` 判 split；7 枚 H3 全 av 且标注 `h3-fastpath-bypass`；cond 仅 ace_step_music_ref、example_txt2img；零硬失败 | 独立复跑（`PYTHONDONTWRITEBYTECODE=1` + 隔离临时 `GATEWAY_WORK`，`--work-dir` 同值）：rc=0，`summary: derive-none(no-exec-sampler)=3 derive-ok=16 non-api-format=1`。逐行对拍评估件 §2 全部 20 行：sig 20/20 一致（含 `utility_seedvr2_upscale` `57596a86b9bf4972` split、采样器 `9:KSampler`；`audio_ace_step_music_ref` cond=yes；`example_txt2img` cond=yes）；桥 img 9 枚（#1、#2、#5、#6、#7、#8、#9、#12、#20）/ av 7 枚（#13–#19，cut_payload `MINIMAX_H3_AV_LATENT`）全等；shape 含 audio/image/av·same_leg 与 4 枚缺位（#8、#9、#12、#20）全等；7 枚 H3 行 note 列均带 `h3-fastpath-bypass`；无 hard-fail / gate-rejected / load-fail。干跑后隔离树 `split_recipes` 不存在（零写盘）；仓内 `.work/` 复核仍无 `split_recipes/` | ✅ |
| 4 | `--write` 形制与回读复验 | 临时 `GATEWAY_WORK` 下恰落 16 枚 `<sig>.json`；`recipe_version==2`、`source=="offline:derive"`、sig 与文件名一致；独立进程回读 `lookup` 非空 + `payload_gate` + `replayable` 全过；报告头声明 `--work-dir` 与 8080 `GATEWAY_WORK` 同值前置 | 独立复跑 `--write`：rc=0，隔离树 `split_recipes/` 恰 16 枚，文件名集合与 16 枚 derive-ok sig 一一对应。独立进程（`export GATEWAY_WORK` 后新 python）经现行纯函数逐枚回读：16 枚全部 `recipe_version==2` + `source=="offline:derive"` + `sig` 与文件名一致 + `payload_gate` True + `replayable` True（脚本输出 `PASS 16 of 19`；19 API 枚中的 3 枚 derive-none 预期无配方，`lookup` 返回 None 符合设计）。报告头首行显式含 `work_dir=<实际落点>` 与「前置条件：--work-dir / GATEWAY_WORK 必须与 8080 进程同值，否则配方落错 .work 永不命中」（:164-167） | ✅ |
| 5 | 不重启 8080 安全 | `lookup()` 每次现读文件、无内存缓存；`store()` 原子写（tmp + `os.replace`） | `split_rules.py:1234-1246` `lookup()`：`recipes_dir()` + `os.path.exists` + `json.load(open(p))` 现读，无任何缓存字典 / `@lru_cache`（全文 `grep cache` 仅命中注释与内核面 digest，与配方缓存无关）；`split_rules.py:1424-1437` `store()`：`replayable` 门（:1427）→ tmp 写（:1434-1435）→ `os.replace(tmp, p)`（:1436）。`env.work_dir()`（`env.py:106-108`）读 `GATEWAY_WORK` 环境变量、缺省 `REPO_ROOT/.work`。主理人已验盘行号与独立现读一致 | ✅ |
| 6 | 测试独立复跑 | `tests/selftest_offline_derive.py` 全绿；干跑零写盘验证须用隔离 `GATEWAY_WORK` | 独立复跑：`RESULT: 14 passed, 0 failed`，退出码 0，逐格明细见 §②-5。夹具落系统 temp 树（`tempfile.mkdtemp`），子进程 `GATEWAY_WORK` 指 TMP 树且 `--work-dir` 显式同值，A8 格断言 dry-run 后 `recipes_dir` 不存在；本次复跑时仓内 `.work/` 现状亦复核无 `split_recipes/` | ✅ |
| 7 | 写域边界 | 仅新增两件 + 回流件；`split_rules.py` / `split_gateway.py` / `registry_face.py` 等既有生产件本票零改（`split_gateway.py` 的 M 须确认归注册表票）；技能包 `scripts/` 零写；申报面 / 内核 / 上游仓零触；未动进程、未 git 写、未外发 | `git status --porcelain` 全量盘点：本票新增仅 `?? gateway/plugins/comfy_split/offline_derive.py`、`?? tests/selftest_offline_derive.py`、`?? .collab/returns/engineer/回流件-TK-FEAT-SPLIT-SCRIPT-UNIFY-20261229-1-施工.md`；`M` 件全部归他票（`split_gateway.py` / `registry_face.py` 归 TK-FEAT-REGISTRY-HASH-CONTENT-SYNC，其回流件 :14-15 列明写域；其余 `M` 测试册 / `gateway/models/extra_model_paths.yaml` 亦为他席在途件）；`git diff --stat HEAD -- gateway/plugins/comfy_split/split_rules.py` 为空；技能包 `skills/` 路径无任何 `M` / `??` 命中；模板库目录（RoundAbout 上游仓）只读 dry-run / `--write` 均未写（落点恒为隔离临时树）。本验收全程零进程操作、零 HTTP、零 git 写、零外发，临时树完工已清理 | ✅ |

## ② 20 枚对拍表（独立复跑 dry-run vs 评估件 §2）

复跑口径：`PYTHONDONTWRITEBYTECODE=1`，`GATEWAY_WORK` 指向系统临时隔离树，`--work-dir` 同值，对 `C:/Work/ComfyUI-cu130/ComfyUI/custom_nodes/ComfyUI-Roundabout/workflows/` 20 枚 dry-run，退出码 0。

| # | 文件 | 格式（复跑） | classify | 采样器 | derive | bridge / cut_payload | cond | shape | replayable | sig | 评估件 §2 对拍 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | audio_ace_step_music.json | api | split | `3:KSampler` | ok | img / LATENT | None | audio·same_leg | True | eb9af02421d3d180 | ✅ 一致 |
| 2 | audio_ace_step_music_ref.json | api | split | `3:KSampler` | ok | img / LATENT | yes | audio·same_leg | True | af1303595c98796d | ✅ 一致 |
| 3 | audio_minimax_music_3.json | non-api | — | — | non-api-format | — | — | — | — | — | ✅ 一致 |
| 4 | audio_qwen3_tts_voice_design.json | api | passthrough | none | derive-none(no-exec-sampler) | — | — | — | — | — | ✅ 一致 |
| 5 | audio_yue2_text2music.json | api | split | `50:KSampler` | ok | img / LATENT | None | audio·same_leg | True | 0085507d82062cd1 | ✅ 一致 |
| 6 | example_txt2img.json | api | split | `3:KSampler` | ok | img / LATENT | yes | image·same_leg | True | ad3428e9b04fb6bf | ✅ 一致 |
| 7 | image_flux2_klein_image_edit_turbo.json | api | split | `92:103:SamplerCustomAdvanced` | ok | img / LATENT | None | image·same_leg | True | 44d765fdb0e2879b | ✅ 一致 |
| 8 | image_qwen_image_2_1.json | api | split | `458:KSampler` | ok | img / LATENT | None | — | True | 2e5028f8233ead2a | ✅ 一致 |
| 9 | image_qwen_image_2_1_turbo.json | api | split | `494:SamplerCustomAdvanced` | ok | img / LATENT | None | — | True | 8d286e3d5eca5ef7 | ✅ 一致 |
| 10 | utility_birefnet_remove_background.json | api | passthrough | none | derive-none(no-exec-sampler) | — | — | — | — | — | ✅ 一致 |
| 11 | utility_sam3_segment.json | api | passthrough | none | derive-none(no-exec-sampler) | — | — | — | — | — | ✅ 一致 |
| 12 | utility_seedvr2_upscale.json | api | **split** | `9:KSampler` | ok | img / LATENT | None | — | True | 57596a86b9bf4972 | ✅ 一致（结构判定与 `utility_` 前缀相反，维持结构判定） |
| 13 | video_minimax_h3.json | api | split | `125:SamplerCustomAdvanced` | ok | av / MINIMAX_H3_AV_LATENT | None | av·same_leg | True | f831b9135c76a3b1 | ✅ 一致 + `h3-fastpath-bypass` |
| 14 | video_minimax_h3_edit.json | api | split | `125:SamplerCustomAdvanced` | ok | av / MINIMAX_H3_AV_LATENT | None | av·same_leg | True | ca226638c96f8e06 | ✅ 一致 + `h3-fastpath-bypass` |
| 15 | video_minimax_h3_edit_teacache.json | api | split | `125:SamplerCustomAdvanced` | ok | av / MINIMAX_H3_AV_LATENT | None | av·same_leg | True | eed0cf5c4259dc39 | ✅ 一致 + `h3-fastpath-bypass` |
| 16 | video_minimax_h3_int8.json | api | split | `125:SamplerCustomAdvanced` | ok | av / MINIMAX_H3_AV_LATENT | None | av·same_leg | True | cb0b2b47fa602891 | ✅ 一致 + `h3-fastpath-bypass` |
| 17 | video_minimax_h3_lift.json | api | split | `125:SelfLiftH3Sampler` | ok | av / MINIMAX_H3_AV_LATENT | None | av·same_leg | True | 1f795affc3a1e782 | ✅ 一致 + `h3-fastpath-bypass` |
| 18 | video_minimax_h3_lift_edit.json | api | split | `125:SelfLiftH3Sampler` | ok | av / MINIMAX_H3_AV_LATENT | None | av·same_leg | True | 5d9af2c0009cacf4 | ✅ 一致 + `h3-fastpath-bypass` |
| 19 | video_minimax_h3_veda.json | api | split | `125:SamplerCustomAdvanced` | ok | av / MINIMAX_H3_AV_LATENT | None | av·same_leg | True | bcdb9cf6ce471010 | ✅ 一致 + `h3-fastpath-bypass` |
| 20 | video_seedvr2_upscale.json | api | split | `9:KSampler` | ok | img / LATENT | None | — | True | cbf74c59dc2b5ab5 | ✅ 一致 |

汇总：derive-ok=16（img 9 + av 7）+ derive-none(no-exec-sampler)=3 + non-api-format=1；零 hard-fail / gate-rejected / verify-fail / load-fail；**与评估件 §2 逐行零差异**。注：评估件 §2 表中 derive-none 枚的 sig（#4 `6257126408e46007`、#10 `bbc5517c0bc2364b`、#11 `8b690887d1ae5019`）在工具干跑报告中不输出（未推导 sig，`derive-none` 即返回，符合票 §②-1 处理序）；独立回读复核时以 `structure_signature` 现算该三枚 sig，与评估件表一致（见 §①-4 独立进程复跑中三枚 `lookup=None` 的预期命中）。

### ②-5 自测册独立复跑逐格结果（`python tests/selftest_offline_derive.py`，退出码 0）

| 格 | 结果 |
|---|---|
| A8 dry-run default：exit 0 + 零写盘 | PASS（rc=0，recipes_dir_exists=False） |
| A1 dry-run split 图 derive-ok + replayable=True | PASS |
| A1 dry-run 无采样器图 derive-none(no-exec-sampler) | PASS |
| A1 dry-run 非 API 图 non-api-format 跳过 | PASS |
| A7 dry-run 零硬失败 | PASS |
| A6 H3 图行带 h3-fastpath-bypass | PASS |
| A1/A2 split 图 img 桥 LATENT | PASS |
| CLI --dry-run 与 --write 互斥 | PASS（rc=2） |
| CLI 缺 --workflows | PASS（rc=2） |
| A4 --write exit 0 + 恰 2 枚 `<sig>.json`（split + h3） | PASS（644e230e98d89c12、df5308b2740fb644） |
| A4 --write 行 stored=yes 且无 gate-rejected / verify-fail | PASS |
| A4 落盘配方 recipe_version==2 + source==offline:derive + sig 与文件名一致 | PASS |
| A5 回读复验：lookup 非空 + payload_gate True + replayable True（逐枚） | PASS（fixture_split 与 fixture_h3 均三门 True） |
| CLI --report 落件且与 stdout 一致 | PASS |
| **RESULT: 14 passed, 0 failed** | ✅ |

弱断言登记（非必改）：自测册 :123-126 的 A1 split 格断言含 `"True" in r1.stdout`，该子串亦可由 `stored` 列之外的任意 True 字面命中，断言强度弱于逐行核 `replayable` 列；但同册 A4/A5 格已以落盘字段与现行纯函数回读强验 replayable，且本次独立 20 枚复跑逐行核了 replayable 列，功能面无缺口。后续若收紧断言另票，不阻断本票验收。

## ③ 验收标准逐格（A1–A9，独立复核结论）

| 格 | 判据 | 独立复核 |
|---|---|---|
| A1 | dry-run 逐枚与评估件 §2 一致：16× derive-ok + replayable=True；3× derive-none(no-exec-sampler)；1× non-api-format | ✅ §② 对拍表 20/20 一致 |
| A2 | av 7 枚（video_minimax_h3* 全系），img 9 枚 | ✅ |
| A3 | cond 仅 audio_ace_step_music_ref 与 example_txt2img 有，其余 split 枚 cond=None | ✅ |
| A4 | --write 落盘恰 16 枚 `<sig>.json`，recipe_version==2，source=="offline:derive" | ✅ §①-4（独立复跑） |
| A5 | 16 枚 lookup 非空 + payload_gate True + replayable True | ✅ §①-4（独立进程回读） |
| A6 | 7 枚 H3 行带 h3-fastpath-bypass | ✅ §② 表 #13–#19 |
| A7 | 零硬失败，退出码 0 | ✅ dry-run 与 --write 均 rc=0 |
| A8 | git status 仅新增两件 + 回流件；生产代码 / 技能包 scripts 零 diff；未重启 8080、未发 HTTP | ✅ §①-7（`split_gateway.py` / `registry_face.py` 的 M 已归属 TK-FEAT-REGISTRY-HASH-CONTENT-SYNC） |
| A9 | tests/selftest_offline_derive.py 全绿 | ✅ 14 passed / 0 failed |

## ④ 残留登记（非必改，不阻断）

1. **8080 进程 `GATEWAY_WORK` 现值未对拍**：零进程操作禁令内（本验收与施工均未查进程），工具报告头已声明同值前置；实际预固化执行时须由主理人 / 运维以 8080 进程 `GATEWAY_WORK` 对拍 `--work-dir` 后再 `--write`（回流件 §④-3 已如实登记，验收确认该登记与工具行为一致）。
2. **自测册 A1 弱断言**：见 §②-5 说明，可另票收紧，不阻断。
3. 评估件 §7 残留承接（不在本票射程）：`audio_minimax_music_3.json` 模板修复、技能包 `scripts/derive_probe.py` + `split_cache.py` 退役另票；7 枚 H3 预固化在现行快速通道下零命中收益（报告已标注 `h3-fastpath-bypass`，未宣称命中）。

## ⑤ 声明

本验收只读复核 + 只写本报告；未改任何生产代码 / 测试件 / 技能包脚本；未动进程、未发 HTTP、未 git 写、未外发；实测落系统临时 `GATEWAY_WORK` 隔离树，完工已清理，仓内 `.work/` 未被触碰。发现问题只登记、不修复（本轮无必改项）。