# TK-FEAT-SPLIT-SCRIPT-UNIFY-20261229-1：统一分段拆分离线脚本（批量预固化）

- 票号：TK-FEAT-SPLIT-SCRIPT-UNIFY-20261229-1
- 架构席：split-script-unify-arch（评估件 `.collab/architect/评估-统一分段拆分离线脚本-20261229.md` 为本票事实真源）
- 日期：2026-12-29
- 档位：标准 SOP；本票为「设计 → 施工」前置件，施工执行须主理人另行派单（本票本身零施工）。

## ① 目标

把运行面已统一的拆分规则（`gateway/plugins/comfy_split/split_rules.py` 的 `derive` / `classify` / `store`）以**离线批量工具**形式对工作流模板库全量推导并预固化配方，使运行时首发即走签名命中路（`resolve_recipe` 命中腿），而不重写规则、不复制规则。

## ② 规格

1. **新增工具**：`gateway/plugins/comfy_split/offline_derive.py`（唯一新增运行面文件；`__main__` 壳，网关本体零 import）。
   - 仅 import 现行 `split_rules`（`derive`、`classify`、`find_samplers`、`structure_signature`、`store`、`lookup`、`payload_gate`、`replayable`、`h3_markers_in`）+ 标准库。**零新规则代码、零新类名表、零新桥家族**。
   - CLI：`--workflows <dir>`（必填，缺参报错，禁硬编码模板路径）；`--work-dir <dir>`（映射 `GATEWAY_WORK`，缺省走 `env.work_dir()`）；`--dry-run`（默认行为：只推导 + 校验，不落盘）；`--write`（显式放行落盘，须与 `--dry-run` 互斥）；`--report <path>`（可选，stdout 恒输出逐枚表）。
   - 逐枚处理序：读 JSON 失败 → `load-fail`；非 API 形（非 dict 或值非 `{..., "class_type"}`）→ `non-api-format` 跳过；否则 `classify` + `derive`；`derive` 返 `(None, reason)` → `derive-none(<reason>)`；`ShapeHardFail` 单独捕获 → `hard-fail(<code>)`；`derive` ok 后 `replayable` 门 → `--write` 时 `store(sig, rec, g)` 并写 `source="offline:derive"`；落盘后回读 `lookup(sig)` + `payload_gate` + `replayable` 复验。
   - H3 标记：`h3_markers_in(g)` 命中行报告带 `h3-fastpath-bypass`（现行主路径走 `_run_h3_three_leg`，配方不被消费——报告如实标注，禁宣称「命中」）。
   - 退出码：存在 `hard-fail` / `gate-rejected` / `load-fail` → 非零；`derive-none` / `non-api-format` 属预期出界，不影响退出码。
2. **输出**：`.work/split_recipes/<sig>.json`（`store()` 原子写，`recipe_version=2`）；逐枚状态表（文件 / 格式 / classify / 采样器 / derive 结果 / bridge / cut_payload / cond / shape / replayable / sig / 落盘状态）；`--report` 文件可选。
3. **测试钉**：新增 `tests/selftest_offline_derive.py`——临时目录夹具：①含唯一 KSampler 的 split 图 → dry-run 不落盘 → `--write` 落 1 枚且回读过门；②无采样器图 → `derive-none` 且不落盘；③非 API 图 → `non-api-format` 跳过。零触既有测试册（`split_rules` / `split_gateway` / `media_profile` / 技能包 `scripts/` 零 diff）。

## ③ 验收标准（评估件 §6 逐格承接）

- A1 `--dry-run` 逐枚状态与评估件 §2 表一致：16× `derive-ok` + `replayable=True`；3× `derive-none(no-exec-sampler)`（`audio_qwen3_tts_voice_design`、`utility_birefnet_remove_background`、`utility_sam3_segment`）；1× `non-api-format`（`audio_minimax_music_3.json`）。
- A2 桥分布：av 7 枚（`video_minimax_h3*` 全系），img 9 枚。
- A3 cond 面：仅 `audio_ace_step_music_ref` 与 `example_txt2img` 有 cond；其余 split 枚 cond=None。
- A4 `--write` 落盘：`.work/split_recipes/` 恰 16 枚 `<sig>.json`，`recipe_version==2`，`source=="offline:derive"`。
- A5 回读复验：16 枚逐枚 `lookup(sig)` 非空 + `payload_gate` True + `replayable` True。
- A6 H3 标注：7 枚 H3 行带 `h3-fastpath-bypass`。
- A7 零硬失败：无 `ShapeHardFail` / `gate-rejected` / `load-fail`，退出码 0。
- A8 运行面零改：`git status` 仅新增 `offline_derive.py` + `tests/selftest_offline_derive.py` + 回流件；`split_rules.py` / `split_gateway.py` / `media_profile.py` / `gateway/plugins/comfy_split/` 其余文件 / 技能包 `scripts/` 零 diff；未重启 8080、未发 HTTP。
- A9 自测册 `tests/selftest_offline_derive.py` 全绿。

## ④ 边界

- **写域（闭集）**：`gateway/plugins/comfy_split/offline_derive.py`（新文件）、`tests/selftest_offline_derive.py`（新文件）、`.collab/returns/engineer/` 回流件。**技能包 `scripts/` 不在写域**（旧 `derive_probe.py`/`split_cache.py` 退役另票）；仓内既有 `.py` / 配置 / 申报面 / `media_profile.py` / 测试既有册一律禁改。
- **零新增运行面规则**：工具只调现行纯函数，禁内嵌任何类名表、桥家族、判据常量；若施工发现需新表 → 停手报架构席另票，禁在工具内私立。
- **部署硬门**：离线脚本默认零部署；`--write` 预固化不重启 8080（`resolve_recipe` 每次现读 `lookup()` 文件、无内存缓存，`store()` tmp + `os.replace` 原子写）。唯一前置：执行时 `GATEWAY_WORK` / `--work-dir` 必须与 8080 进程同值，否则配方落错 `.work`、永不命中——回流件须登记实际落点与 8080 进程 `GATEWAY_WORK` 的对拍结果。
- **禁半拆图**：推导失败 / 校验不过一律不落盘；`ShapeHardFail` 不折叠为 passthrough 报告。
- 临时工作物只落 `.scratch/TK-FEAT-SPLIT-SCRIPT-UNIFY-20261229-1/`（若有），完工清理。
