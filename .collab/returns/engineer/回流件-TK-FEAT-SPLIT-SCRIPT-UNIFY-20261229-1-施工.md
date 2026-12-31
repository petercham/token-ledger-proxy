# 回流件 TK-FEAT-SPLIT-SCRIPT-UNIFY-20261229-1：统一分段拆分离线批量预固化工具（施工）

- 票 ID：TK-FEAT-SPLIT-SCRIPT-UNIFY-20261229-1
- 席位 ID：split-script-unify-eng（工程师席 · 执行权席位）
- 实例 ID：split-script-unify-eng（一票一新鲜实例 · 本刻唯一在席）
- 回流态：**完成**（A1–A9 逐格实测通过；前置条件对拍一项如实登记为未核，见 §④-3）
- 规格源（全文现读）：施工票 `.collab/tickets/TK-FEAT-SPLIT-SCRIPT-UNIFY-20261229-1.md`（41 行 / 5,505 B）＋评估件 `.collab/architect/评估-统一分段拆分离线脚本-20261229.md`（156 行 / 21,673 B）
- 写域纪律：只新增 2 件（`gateway/plugins/comfy_split/offline_derive.py` + `tests/selftest_offline_derive.py`）＋本回流件。**未改任何生产代码**（`split_rules.py` / `split_gateway.py` / `media_profile.py` / `registry_face.py` 等一律零 diff——施工前现读基线已确认工作树存在其他席位未提交改动 `M split_gateway.py` 等，属他席在途件，本票零触，`git status` 对拍见 §④-1）；**未改技能包 `scripts/`**（旧 `derive_probe.py` 退役另票）；**未改申报面与内核**；**未动 RoundAbout 上游仓**；**未动任何进程**（未重启 8080、未查进程）；**未发 HTTP**；**未 git 写**（无 commit / add / push）；**未外发**；**未写仓内 `.work/`**（全部实测落临时 `GATEWAY_WORK`，完工后 `ls .work` 复核无 `split_recipes/`）。

---

## ① 改动清单（2 件新增，零改）

### 1.1 `gateway/plugins/comfy_split/offline_derive.py`（新文件，166 行）

- **形态**：`__main__` 壳，网关本体零 import；import 闭集＝标准库（`argparse`/`json`/`os`/`sys`）＋兄弟叶 `env` ＋现行 `split_rules`（`classify` / `find_samplers` / `derive` / `structure_signature` / `store` / `lookup` / `payload_gate` / `replayable` / `h3_markers_in` / `ShapeHardFail`）。**零新规则代码、零新类名表、零新桥家族、零判据常量**（grep 复核：工具正文无 `KSampler`/`SaveLatent`/`EXEC_SAMPLERS`/`CACHE_CLASSES`/`H3_MARKER` 字面；无 `utility_` / `ace_step` / `seedvr2` / `video_minimax` 判据——文件名仅在 docstring 阐释 Utility 定论处出现，零入判据面）。
- **CLI**：`--workflows`（必填，缺参报错、禁硬编码模板路径）；`--work-dir`（映射 `GATEWAY_WORK`，缺省走 `env.work_dir()`）；`--dry-run`（默认行为，只推导 + 校验，不落盘）；`--write`（显式放行落盘，与 `--dry-run` 互斥，`ap.error` 退出 2）；`--report <path>`（可选落件，stdout 恒输出逐枚表）。
- **逐枚处理序**（票 §②-1 逐字）：读 JSON 失败 → `load-fail`；非 API 形（非 dict 或值非 `{..., "class_type"}`，`is_api_graph` 结构判据、零类名表）→ `non-api-format` 跳过；否则 `classify` + `derive`；`derive` 返 `(None, reason)` → `derive-none(<reason>)`；`ShapeHardFail` 单独捕获 → `hard-fail(<code>)`（禁折叠为 passthrough）；`derive` ok 后 `replayable` 门不过 → `gate-rejected` 不落盘；`--write` 时先把 `source="offline:derive"` 写入配方体再调 `store(sig, rec, g)`（`store` 内含 `replayable` 门 + tmp + `os.replace` 原子写 + `recipe_version=2` / `sig` 形制）；`store` 返 False → `gate-rejected`；落盘后回读复验 `lookup(sig)` 非空 + `payload_gate` + `replayable` 三门复过，任一不过 → `verify-fail`。
- **H3 标注**：`h3_markers_in(g)` 命中行 `note` 列带 `h3-fastpath-bypass`（现行主路径走 `split_gateway.py:2365` `_run_h3_three_leg` 快速通道，预固化零命中收益但零害，报告如实标注、禁宣称命中）。
- **退出码**：`hard-fail*` / `gate-rejected` / `verify-fail` / `load-fail` 任一出现 → 1；`derive-none` / `non-api-format` 属预期出界，不影响退出码。
- **报告头前置声明**：首行显式声明实际 `work_dir()` 与「`--work-dir` / `GATEWAY_WORK` 必须与 8080 进程同值，否则配方落错 `.work` 永不命中」。

### 1.2 `tests/selftest_offline_derive.py`（新文件）

- 夹具＝系统 temp 树内合成图（零仓污染）：唯一 `KSampler` + 下游 `VAEDecode` 的 split 图（img 桥 / cond=None）；无采样器图（`derive-none(no-exec-sampler)`）；H3 四锚全在场图（`h3-fastpath-bypass`）；UI 形 `{"nodes": [...], "links": [...]}`（`non-api-format`）。解释器调用时 `GATEWAY_WORK` 指 TMP 树，`--work-dir` 显式传同值验证前置声明。
- 覆盖 A1–A9 机检格：dry-run 零写盘 + 逐枚状态 + 互斥 / 缺参报错 + `--write` 落盘形制（`recipe_version==2` / `source=="offline:derive"` / `sig` 与文件名一致）+ 独立进程经现行纯函数回读复验三门 + `--report` 落件与 stdout 一致。票 §②-3 要求 `--write` 落 1 枚，本册以 split + h3 两枚 split 图落 2 枚（更强断言，零削弱）。
- **实跑结果（`py-base-cu130` 基座 `python` 3.13.14）**：`14 passed, 0 failed`，退出码 0。

---

## ② 20 枚真实模板实测对拍（评估件 §2 基线逐行 diff）

实测口径：`PYTHONDONTWRITEBYTECODE=1` + `GATEWAY_WORK` 指向临时目录（`--work-dir` 同值），对 `C:/Work/ComfyUI-cu130/ComfyUI/custom_nodes/ComfyUI-Roundabout/workflows/` 20 枚先 dry-run、再 `--write`，逐行与评估件 §2 表对拍。

**dry-run 结果：`derive-ok=16` + `derive-none(no-exec-sampler)=3` + `non-api-format=1`，退出码 0。逐行 sig / bridge / cut_payload / cond / shape / replayable 与评估件 §2 表 19 枚 API 枚逐字节一致，零差异**（抽核：`audio_ace_step_music` `eb9af02421d3d180` img/LATENT/None/audio·same_leg；`audio_ace_step_music_ref` `af1303595c98796d` cond=yes；`example_txt2img` `ad3428e9b04fb6bf` cond=yes；`utility_seedvr2_upscale` `57596a86b9bf4972` **split**（唯一 `9:KSampler`，结构事实与 `utility_` 前缀相反，维持结构判定）；7 枚 H3 全 av / `MINIMAX_H3_AV_LATENT` / `h3-fastpath-bypass` 标注齐全；`audio_minimax_music_3.json` `non-api-format` 跳过）。**无一 `hard-fail` / `gate-rejected` / `load-fail`。**

**`--write` 结果（临时 `GATEWAY_WORK`）**：退出码 0；`.work/split_recipes/`（临时树内）**恰 16 枚** `<sig>.json`；独立进程复核：16 枚全部 `recipe_version==2` + `source=="offline:derive"` + `sig` 与文件名一致；独立回读复验 `lookup(sig)` 非空 + `payload_gate` True + `replayable` True **16/16 通过**。未写仓内 `.work/`（零运行态触碰）。

---

## ③ 验收标准逐格（A1–A9）

| 格 | 判据 | 实测 |
|---|---|---|
| A1 | dry-run 逐枚与评估件 §2 一致：16× derive-ok + replayable=True；3× derive-none(no-exec-sampler)；1× non-api-format | ✅ 逐行 sig/桥/cond/shape 全等，零差异 |
| A2 | av 7 枚（video_minimax_h3* 全系），img 9 枚 | ✅ |
| A3 | cond 仅 `audio_ace_step_music_ref` 与 `example_txt2img` 有，其余 split 枚 cond=None | ✅ |
| A4 | --write 落盘恰 16 枚 `<sig>.json`，recipe_version==2，source=="offline:derive" | ✅（临时 GATEWAY_WORK 落点，见 §④-3） |
| A5 | 16 枚 lookup 非空 + payload_gate True + replayable True | ✅ 独立进程复验 16/16 |
| A6 | 7 枚 H3 行带 h3-fastpath-bypass | ✅ |
| A7 | 零硬失败，退出码 0 | ✅ dry-run 与 --write 均 rc=0 |
| A8 | git status 仅新增两件 + 回流件；生产代码 / 技能包 scripts 零 diff；未重启 8080、未发 HTTP | ✅ 见 §④-1（他席在途脏件已区分） |
| A9 | tests/selftest_offline_derive.py 全绿 | ✅ 14 passed, 0 failed |

**运行面事实独立确认（票 §④ 部署硬门）**：现读 `split_rules.py:1234-1245`——`lookup()` 每次调用现读文件（`recipes_dir()` + `open`），无内存缓存；`split_rules.py:1424-1437`——`store()` tmp + `os.replace` 原子写。故不重启 8080、运行中预固化安全成立。`store()` 落盘前内含 `replayable` 门（`:1427`），工具零第二门。

---

## ④ 边界与残留登记

- **① `git status` 改动面**：本票新增 `?? gateway/plugins/comfy_split/offline_derive.py`、`?? tests/selftest_offline_derive.py`、`?? .collab/returns/engineer/回流件-TK-FEAT-SPLIT-SCRIPT-UNIFY-20261229-1-施工.md`。工作树另有 `M gateway/plugins/comfy_split/split_gateway.py`、`M gateway/plugins/comfy_split/registry_face.py` 及多枚测试册 `M` 与多枚 `.collab/` 未跟踪件——**施工前首个 `git status` 已在场，系他席在途件（REGISTRY-HASH-CONTENT-SYNC 等），本票全程零触**（本票未对任何既有文件做编辑，`split_rules.py` / `media_profile.py` / 技能包 `scripts/` 零 diff 逐一核过）。
- **② 零新增运行面规则复核**：工具只调现行纯函数，未内嵌类名表 / 桥家族 / 判据常量；未调 `resolve_recipe`；未折叠 `ShapeHardFail`；未发明删除 / 清理面（`--write` 下同 sig 覆写由 `store` 的 tmp + `os.replace` 原生承载，与运行面同形制）。
- **③ 前置条件对拍未核（如实登记）**：本票实测全部落临时 `GATEWAY_WORK`，未核 8080 进程的 `GATEWAY_WORK` 现值（零进程操作禁令内，`ps` / 进程检查未做）。报告头已显式声明实际落点与同值前置；实际预固化执行时须由主理人 / 运维以 8080 进程 `GATEWAY_WORK` 对拍 `--work-dir` 后再 `--write`。工具侧已用 `--work-dir` 显式传参验证落点声明链（自测 A4/A5 与 20 枚 `--write` 均以临时落点完成）。
- **④ 残留**：`audio_minimax_music_3.json` UI 形残缺件是否修模板另票（评估件 §7）；技能包 `scripts/derive_probe.py` + `split_cache.py` 退役另票；H3 7 枚预固化在现行快速通道下零命中收益（报告已标注，未来去快速通道即生效零返工）。

---

## ⑤ 声明

未改生产代码 / 技能包 / 申报面 / 内核 / 上游仓；未动进程；未部署；未 git 写；未外发。改动面仅新增两件 + 本回流件。
