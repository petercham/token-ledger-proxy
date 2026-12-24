# QA 验收签：TK-FEAT-MEDIAPROFILE-20261224-1 介质剖面 / shape 一致性（判据票）

- 验收席：mediaprofile-verify（独立验收席）
- 日期：2026-12-24
- 判据权威源：`.collab/tickets/TK-FEAT-MEDIAPROFILE-20261224-1-media-profile-shape-consistency.md` §③ 1–7
- 验收方式：只读验收 + 独立复跑；未改任何施工文件、未 commit、零杀零启零重启现网进程（1101/2001/3001/8080）
- 宿主解释器：`C:/Work/ComfyUI-cu130/python/python.exe`

## 结论

**带条件通过。**

七条判据独立复跑全部成立；新册 24/24 绿、termdom 233/233 绿、parity 77/78（唯一红为开工前既有在途 `plugin_declaration.json` 格式展开、语义零变、基线 HEAD 同在途）。全量回归工作区 39 枚 29 绿 / 10 红与 HEAD 基线 38 枚 29 绿 / 9 红交叉比对：全部红项归因于环境面（safe-delete 拦截 / 端口绑定 WinError 10013 / watchdog 引擎重拉时窗）或既有在途 declaration 改动面（qryledger F-6c/F-6d、proxy ③-7 MANIFEST），无一落在本票写域；本票钉滚更的两册（parity 除 declaration 钉外全绿、termdom 全绿）在工作区反而优于基线。带条件项：①AceStep 类名冲突——施工按宿主 node_id 带点落登记正确，设计件 §2.4 与 §4.2 两处记无点须回流订正；②全量红项须随 declaration 在途票收口、不得以本票名义带过。

## 逐条验收证据

### 1. 剖面表逐项对设计件 §2.4 —— 通过

独立直调 `media_profile.profile_entry` / `profile_for_class` 对 27 类逐项比对 medium + shape_params + time_unit + self_contained：**27 entries, 27 expected, mismatches: []**。含任务书未点名的 `LTXVEmptyLatentAudio`（audio，`frames_number`+`frame_rate`）、`StableCascade_EmptyLatentImage`（image，`compression` 附加轴不入 shape_params）。4 类自产自洽 `self_contained: True` 且 medium 分列（H3 三类 av、`LTXVImgToVideo` video）。未登记类 `LTXVImgToVideoInplace`、`NoSuchClass` 返 `None`。新册 A1/A1b 亦绿。

AceStep 类名冲突现读定谳：宿主 `comfy_extras/nodes_ace.py:87` Python 类名 `EmptyAceStep15LatentAudio`（无点），`:91` `node_id="EmptyAceStep1.5LatentAudio"`（带点）。工作流模板引用的 class_type 为 node_id——设计件 §2.4（`:99`）与 §4.2（`:152`）误记无点 Python 类名；施工 `media_profile.py:100-103` 按带点 node_id 落登记并加注释点明。**施工正确，设计件误记**（处置意见见下）。

### 2. 键集判据（P1）—— 通过

`profile_for_keys` 四例独立复跑：`{width,height,batch_size}`→image；`{seconds,batch_size}`→audio；`{batch_size}`→None；`{width,height,length,batch_size}`→av；前瞻字段 `{length}`→audio、`{duration,batch_size}`→audio、`{frames_number,frame_rate,batch_size}`→audio。`media_profile.py:148-167` 纯键集判定、零类名参与；`profile_for_class`（`:176-186`）docstring 钉死「video/av 键集相同、纯键集无法分列、类级 medium 以 §2.4 登记为准」——论证成立（规则①双轴→av 与 video 类键集同构，须登记分列）。

### 3. 三处置 + hard_fail —— 通过

新册 `selftest_media_profile.py` 独立复跑：**24 checks, 24 green, 0 red**（exit 0）。

- A3a same_leg：boogu 现读模板 `image_boogu_image_edit_base.json`（width/height ← GetImageSize）→ `disposition: "same_leg"`、`edges == []`、derive 照常出配方、图哈希不变。
- A3b scalar_return：合成夹具 seconds ← TE 输出 1（cond 闭包内）→ edges 四键齐备（node/input/src/src_index）。
- A3c batch_size 连线源在 cond 闭包内 → scalar_return + edges 含该边。
- A3d/A3f hard_fail：shape 连线源 ∉ 图内（cond=None 亦不掩盖）→ `ShapeHardFail(code="shape_unreachable")`、无配方。
- A3g 表外类连线键源在 cond 闭包 → `shape_table_outside_cross_leg`；无连线不标记。
- A3e cond=None 退化：源在原图祖先内 → same_leg 两腿现状。
- A3g 硬拒发闸：现读 `split_gateway.py:3313-3330`——闸位在 `run_generic_tsplit` 入口、cond 闭包读取之前（分叉① `:3335` 之后代码行）、先于 T 腿 `_submit` / `legs.append(("T",...))`；`shape_scalar_return_unavailable` 字面在位。夹具断言 `job.state == "error"`、legs 零 T/D/full。

捕获点现读核：`split_gateway.py:2033-2046` `run_split` 包裹 `resolve_recipe` 调用，`except ShapeHardFail: raise` 重抛至 worker 既有 `except Exception`（:4212 起）→ `job.state = "error"` 硬失败出口；`resolve_recipe`（`split_rules.py:1413`）本体零捕获（`rec, _why = derive(graph)` 直调，ShapeHardFail 不进 `(None, reason)` 折叠）。`split_rules.py:272` `ShapeHardFail` 具名定义、code 闭集四枚。

### 4. 接线缺陷判据 —— 通过

新册 A4a–A4e 绿：现读 `audio_minimax_music_3.json` → C1 命中（TE `seconds` 输出零消费者 + 空 latent `seconds: 120.0` 字面量）且 C2 双报不排斥（P8）；现读 `audio_ace_step_ref2music.json` → C2（TE `duration: 240` = 空 latent `seconds: 240`，`codes == ["C2"]`）；合成夹具 TE 标量连线喂空 latent → C4（与 C1 互斥）；数值不等 → C3（不含 C2）。`wiring_defect`（`split_rules.py:368`）纯函数只入 `_diag.wiring_defects`，A4b 断言判据不改图（图哈希不变）+ 不影响 derive 返回值。

### 5. 全量回归 —— 带条件通过（红项全部基线同源 / 环境面）

工作区全量 39 枚独立复跑（真实 exit 捕获）：**29 绿 / 10 红**。HEAD worktree 基线同口径 38 枚：**29 绿 / 9 红**。交叉比对：

| 册 | 工作区 | 基线 | 归因 |
|---|---|---|---|
| selftest_media_profile | 绿 | （无此册） | 本票新增 24/24 |
| selftest_termdom_rename | **233/233 绿** | 232/233（G-V5-b metering 三行） | 工作区随修滚更后优于基线 |
| selftest_comfy_split_parity | 77/78，唯一红 P1 `plugin_declaration.json` blob pin | （基线含此红或同源在途） | declaration 格式展开、语义零变（见下） |
| selftest_proxy | 100/101，③-7 MANIFEST 编码面 | 绿 | `MANIFEST.md` BOM/CRLF 既有在途面，非本票写域 |
| selftest_qryledger | 13/15，F-6c/F-6d declaration blob / comfy_split 目录闭集 | 绿 | declaration 在途 + 目录闭集预期内新增 media_profile.py |
| selftest_meter_exit / taskerr / wsequiv / seq_leg / stdio_tee | 红 | 红（taskerr/wsequiv/seq_leg/stdio_tee 基线绿） | 全部因 safe-delete 批量删除拦截（`.scratch/*/guard`），环境面非代码 |
| selftest_monitor | 红 | 红 | 端口绑定 `WinError 10013`，环境面 |
| selftest_watchdog | 红 | 红 | 引擎重拉时窗 5s/8s，环境面 |
| selftest_safeload_probe | 红 | 红 | G-SL5 邻册 watchdog 绿检查随 watchdog 红联动 |

注：基线 worktree 缺工作区既有在途 `config.json`（未提交文件），基线 `selftest_plugin_registry` 因 `FileNotFoundError: config.json` 红——工作区该册绿。此为基线环境差，非本票。

`plugin_declaration.json` diff 现读核：`git show HEAD:...` 与工作区版 JSON 语义相等（`semantic equal: True`），仅 JSON 展开格式变化；parity P1 blob pin 与 qryledger F-6c 对字节哈希钉死，故红。确认**开工前既有在途改动、非本票触碰**（本票写域未含该文件，diff 全部为格式展开）。

### 6. 配方兼容 —— 通过

新册 A5a/A5b/A5c 绿：旧配方（无 shape 键）经 `cond_stale` 对拍不误判脏；shape 参数值变化 → `structure_signature` 不变（`split_rules.py:1413` resolve_recipe 先签名命中，`structure_signature` 本体未动）；新配方 shape 形制 `{"medium","disposition","edges"}` 闭集。`split_rules.py:1123-1131` medium None 时不写 shape 键（旧配方兼容语义逐字保全）。

### 7. 边界零触 —— 通过

- `git status`：工作区改动仅 `gateway/plugins/comfy_split/{split_rules,split_gateway,plugin_declaration}.json`、`tests/{selftest_comfy_split_parity,selftest_termdom_rename}.py` + 新增 `media_profile.py` / `selftest_media_profile.py`（均在写域内）；宿主仓零改动（验收只读现读宿主源码）。
- `git diff` 核：`CACHE_CLASSES` / `detect_cut_payload` / `NESTED_AV_*` / `find_bridge` / `apply_cond_t` / `apply_cond_d` 逐字未动（split_rules diff 仅新增 ShapeHardFail/shape_cross_leg/wiring_defect + derive shape 字段接入 + `_diag.wiring_defects`）；`build_t` / `build_dv` 零触（新册 A6d 对 HEAD 逐字比对 `cond_split.py` 一致）。
- 硬拒发闸具名标出：`shape_scalar_return_unavailable` 字面在 `split_gateway.py:3313-3330` 及 `split_rules.py` 异常闭集注释。
- `grep -i fallback` 施工产物零命中处置语境：`media_profile.py` 零命中；本票新增 diff 段零命中（split_rules/split_gateway 新增行中仅既有 docstring 保留英文 Fallbacks 语义描述，非 fallback 处置）。

## 问题清单（按严重度）

1. **[中] 设计件 §2.4 与 §4.2 AceStep 类名误记（无点）**：设计件 `:99`（§2.4 表）与 `:152`（§4.2 audio 行）记 `EmptyAceStep15LatentAudio`，宿主工作流可见 node_id 为 `EmptyAceStep1.5LatentAudio`（`nodes_ace.py:91`）。施工按 node_id 落登记正确，设计件两处须回流订正——否则后续回传票按设计件查类名将查不到（`profile_for_class("EmptyAceStep15LatentAudio")` 返 None，验收直调已证）。
2. **[低] `profile_for_keys` docstring 与设计件 §4.1 规则①措辞**：实现以 `TEMPORAL_KEYS`（含 `duration`）判双轴 av，设计件 §4.1 规则①列 `length`/`seconds`/`duration`/`frames_number`——一致，无需改；仅记录验收核查面。
3. **[低·带条件] 全量红项须随在途票收口**：proxy ③-7（MANIFEST 编码）、qryledger F-6c/F-6d、parity P1（declaration blob）属开工前在途改动面，须由 declaration 在途票收口，禁止以本票名义带过；safe-delete / 端口 / watchdog 时窗红为环境面，须在无拦截环境复跑确认。

## AceStep 类名冲突处置意见

施工登记正确（带点 node_id 为工作流实际 class_type，模板 `audio_ace_step_ref2music.json` 现读亦用带点形制）；设计件 §2.4/§4.2 两处误记无点 Python 类名，须由架构席回流订正两行（或以注记方式钉死「类名 vs node_id」口径：登记键 = node_id）。本项不构成本票施工红项，不阻断判据票签发；回传票开工前须确认订正已落。

## 复跑读数汇总

| 册 | 读数 |
|---|---|
| tests/selftest_media_profile.py（新） | 24 checks, 24 green, 0 red（exit 0） |
| tests/selftest_termdom_rename.py | 233 passed, 0 failed（exit 0） |
| tests/selftest_comfy_split_parity.py | 77 passed, 1 failed（P1 plugin_declaration.json blob pin，在途格式展开） |
| 全量工作区 39 枚 | 29 绿 / 10 红（红项全部基线同源或环境面，见 §5） |
| HEAD 基线 38 枚 | 29 绿 / 9 红 |

验收席：mediaprofile-verify
