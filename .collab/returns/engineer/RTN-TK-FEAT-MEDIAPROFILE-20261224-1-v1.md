# 回流件：TK-FEAT-MEDIAPROFILE-20261224-1 介质剖面判据票

- 回流型：**完成**（施工 + 自测完成；全量复跑 39 枚中 3 枚既有红经基线对照
  证明非本票引入，明细见 §五——验收⑤口径如实登记，不虚报全绿）
- 票号：TK-FEAT-MEDIAPROFILE-20261224-1（介质剖面 / shape 一致性判据票）
- 施工席：工程师席（mediaprofile-eng）
- 日期：2026-12-24
- 写域：`gateway/plugins/comfy_split/**`、`tests/**`、`.collab/**`（本票回流件）
- 零 commit、零现网进程触碰（1101/2001/3001/8080 零杀零启零重启）、零他人派发

## 一、剖面表落点与字段钉死（R1）

落 `gateway/plugins/comfy_split/media_profile.py`（新模块，10203 字节，零
import）。`PROFILE` 登记 27 类：

- **image 8**：`EmptyLatentImage` / `EmptyFlux2LatentImage` / `EmptySD3LatentImage` /
  `EmptyHunyuanImageLatent` / `EmptyChromaRadianceLatentImage` /
  `EmptyHiDreamO1LatentImage` / `EmptyQwenImageLayeredLatentImage`（`layers`
  附加轴不入 shape_params）/ `StableCascade_EmptyLatentImage`（`compression`
  附加轴不入 shape_params）——shape_params 均为 `("width", "height")`，
  time_unit=None
- **video 6**：`EmptyLTXVLatentVideo` / `EmptyCosmosLatentVideo` /
  `EmptyHunyuanLatentVideo` / `EmptyHunyuanVideo15Latent` /
  `EmptyMochiLatentVideo` / `EmptyARVideoLatent`——`("width", "height",
  "length")`，time_unit="帧"
- **audio 6**：`EmptyMiniMaxMusic3LatentAudio` / `EmptyLatentAudio` /
  `EmptyAceStepLatentAudio` / `EmptyAceStep1.5LatentAudio` / `EmptyYuE2LatentAudio`
  ——`("seconds",)`，time_unit="秒"；`LTXVEmptyLatentAudio`——
  `("frames_number", "frame_rate")`，time_unit="帧+帧率"（`audio_vae` 非
  标量配置不入 shape_params）
- **av 1**：`EmptyMiniMaxH3LatentAV`——`("width", "height", "length")`，
  time_unit="帧（24 fps，17k+5 网格）"
- **表外 2**（medium=None、shape_params=()）：`EmptyLatentHunyuan3Dv2` /
  `EmptyTrellis2LatentStructure`
- **自产自洽 4**（self_contained=True）：`MiniMaxH3ImageToVideo` /
  `MiniMaxH3ReferenceToVideo` / `MiniMaxH3UnifiedToVideo`（av）、
  `LTXVImgToVideo`（video）

每条字段钉死：`medium` / `shape_params`（不含 batch_size——批轴由调用侧按
§6.6 并入 `shape_params ∪ {batch_size}` 遍历）/ `time_unit` /
`self_contained`。未登记类 → `profile_entry` / `profile_for_class` 返 None。

**与设计件冲突订正（现读为准，回流报告）**：设计件 §2.4 表记
`EmptyAceStep15LatentAudio`（无点）；宿主现读 `comfy_extras/nodes_ace.py:87`
类名为 `EmptyAceStep1.5LatentAudio`（带点），模板 `audio_ace_step_ref2music.json`
实连带点类名。登记以宿主现读为准（带点），代码注释钉死出处。

## 二、判定纯函数（R2）

- `profile_for_keys(key_set)`（media_profile.py）：键集纯函数，判定顺序
  双轴（width+height+任一时间轴）→av、仅空间→image、仅时间→audio、无轴→
  None；`batch_size` 不参与介质判定。读数：`{width,height,batch_size}`→
  image；`{seconds,batch_size}`→audio；`{batch_size}`→None；
  `{width,height,length,batch_size}`→av；前瞻字段 `duration` /
  `frames_number` / 单 `length`→audio；`{resolution,batch_size}`→None。
  **video 类键集（width/height/length）与 av 类键集相同**——纯键集判据无法
  分列 video/av，故 `profile_for_class` 以 §2.4 登记 medium 为准（验收①
  逐项对 §2.4、验收②键集四例分立钉死两面）；类名只作登记键。
- `profile_for_class(class_type)`：登记键查表，未登记 → None。
- `shape_cross_leg(g, sampler, cond)`（split_rules.py:287）：采样器
  `latent_image` 上游 ∈ 剖面表（medium 非 None）时遍历 `shape_params ∪
  {batch_size}`：连线且源 ∈ cond 闭包 → 跨腿边 `{"node","input","src",
  "src_index"}`；源 ∉ 闭包或字面量 → 同腿；返回 `(medium,
  cross_leg_edges, same_leg)`。自产自洽 → medium 返登记值、无跨腿边。
  **cond=None**：退化 closure 空集不判跨腿；连线源 ∉ 图内 → raise
  `ShapeHardFail(code="shape_unreachable")`。表外类（未登记或 medium=None）
  入参含连线键且源 ∈ cond 闭包 → raise
  `ShapeHardFail(code="shape_table_outside_cross_leg")`；源 ∉ 闭包或无连线
  → 不标记。
- `ShapeHardFail`（split_rules.py:272）：携带 `code`（闭集四枚）与 `edges`；
  `derive` raise、`resolve_recipe` 零捕获。

## 三、三处置 + hard_fail 实测夹具读数（验收③）

- **same_leg**：`image_boogu_image_edit_base.json`（width/height ←
  `GetImageSize`，源 ∉ cond 闭包）→ `{"medium": "image",
  "disposition": "same_leg", "edges": []}`，derive 照常出配方。
- **scalar_return**：合成夹具——空 latent `seconds` 连线源在 cond 闭包内
  （TE 节点输出 1）→ `disposition: "scalar_return"`，edges 含四键齐备边
  `{"node": "15", "input": "seconds", "src": "13", "src_index": 1}`。
- **batch_size 连线**（P9）：`batch_size` 连线源在 cond 闭包内 → 跨腿处置
  `scalar_return`，edges 含该 `batch_size` 边。
- **hard_fail**：跨腿边源 ∉ 任何可执行节点集（源 id `999` ∉ 图内）→
  `derive` raise `ShapeHardFail(code="shape_unreachable")`，异常携带边清单，
  不出配方；表外类连线键源在 cond 闭包 → `shape_table_outside_cross_leg`；
  表外类无连线 → 不标记、配方无 shape 键。
- **cond=None**：纠缠图（cond_split_info 返 None）且 shape 连线源在原图祖先
  内 → `disposition: "same_leg"`、两腿现状；源 id 不在图内 → raise
  `ShapeHardFail(code="shape_unreachable")`。
- **硬拒发闸**：`scalar_return` 配方经 `run_generic_tsplit` → raise
  `ShapeHardFail(code="shape_scalar_return_unavailable")`，`job.legs` 无
  `("T", ...)` / `("D", ...)` / `("full", ...)` 行，`job.state == "error"`。

## 四、接线缺陷判据读数（R4 / 验收④）

`wiring_defect(g, sampler)`（split_rules.py:355），识别 only，只入
`_diag["wiring_defects"]`，不改图（图哈希不变）、不影响 derive 返回值；
C1 优先、允许与 C2/C3 双报、C1 与 C4 互斥。TE 标量输出登记表
`te_scalar_outputs`（media_profile.py）：`MiniMaxMusic3TextEncode` 输出 1、
`YuE2GenerateMusic` 输出 1。

- `audio_minimax_music_3.json` 现读模板 → **C1**（TE `seconds` 输出零消费者
  + 空 latent `seconds: 120.0` 字面量）+ **C2** 双报（TE `max_duration`
  120.0 = 空 latent 字面量）
- `audio_ace_step_ref2music.json` 现读模板 → **C2**（TE `duration: 240` =
  空 latent `seconds: 240`）
- 合成夹具 TE 标量输出连线喂空 latent → **C4**（与 C1 互斥）
- 合成夹具数值不等（duration 240 ≠ seconds 120.0）→ **C3**（不含 C2）
- 施工中修正两处判据误报：①C1 按标量输出索引查消费者（TE 输出 0 有消费者
  不误判丢弃）；②C2/C3 候选限定 cond 闭包内含 "TextEncode" 的节点（闭包内
  `VHS_LoadAudio` 的 `duration: 0` 非 TE 声明，不入对照）。

## 五、验收 1–7 复跑读数

宿主解释器 `C:/Work/ComfyUI-cu130/python/python.exe`（aiohttp/yaml 在岗；
仓内 parity 册 P3 同口径）。新册 `tests/selftest_media_profile.py`：
**24 checks, 24 green, 0 red**（A1 剖面表 / A2 键集 / A3 处置+硬拒发闸 /
A4 C1–C4 / A5 配方兼容 / A6 边界静态钉）。

| 验收 | 读数 |
|---|---|
| ① 剖面表逐项对 §2.4 | 新册 A1/A1b 全绿（27 类 medium/shape_params/self_contained + 时间轴单位钉 + 未登记类 None） |
| ② 键集断言四例 | 新册 A2 全绿 |
| ③ 三处置 + hard_fail + batch + cond=None + 硬拒发闸 | 新册 A3a–A3h + 硬拒发闸格全绿 |
| ④ C1–C4 判据 | 新册 A4a–A4e 全绿 |
| ⑤ 全部 38+1 枚全量复跑 | 39 枚复跑：**36 枚全绿**；3 枚含红经 HEAD worktree 基线对照证明非本票引入（见下） |
| ⑥ 旧配方无 shape 键对拍兼容、shape 不进签名 | 新册 A5a–A5c 全绿 |
| ⑦ 边界零触 | 新册 A6a–A6d 全绿（CACHE_CLASSES/detect_cut_payload/NESTED_AV_*/find_bridge/apply_cond_t/apply_cond_d 与 HEAD 逐字未动；cond_split.py 与 HEAD 逐字未动；硬拒发闸具名字面在位；新增代码段 fallback 词零命中） |

**⑤ 既有红归因（基线对照，HEAD worktree 18e111a 独立复跑）**：

- `selftest_comfy_split_parity.py`：P1 钉 `plugin_declaration.json` 红——该文件
  开工时 `git status` 已 M（他人在途改动，非本票写域）；基线 HEAD 全绿。
- `selftest_proxy.py`：`keydist ③-7 encoding guard` 红——判据查
  `MANIFEST.md`（工作面全 LF 换行漂移），非本票文件；基线 HEAD 101/101 全绿。
- `selftest_safeload_probe.py`：G-SL5 `neighbor selftest_watchdog.py green`
  红——**基线 HEAD 同样红**（既有缺陷，与本票无关）。
- `selftest_termdom_rename.py`：本票合法改码（derive / run_generic_tsplit /
  cond_fingerprint 切段）触发的 4 项函数体哈希钉已随修滚更（G-L6 / G-D6
  zero_pins / tsplit pin 三处，cond_fingerprint 的 _body3 钉零滚核验）→
  滚更后 **233 passed, 0 failed**（基线 232 passed, 1 failed：G-V5-b 既有红
  在工作面亦绿，属他人在途改动副作用）。

## 六、捕获点与硬拒发闸具名标出位置

- **捕获点**：`run_split`（split_gateway.py:2017）包裹 `resolve_recipe` 调用
  （:2045）——`try/except ShapeHardFail: raise` 如实重抛，冒泡至
  `_lane_worker` 既有 `except Exception`（:4212 起）→ `job.state = "error"`。
  零 passthrough、零 `run_generic_ab`；炸穿律边界明示：仅针对 shape 数据
  管线异常，不触既有 `run_generic_ab` / `run_passthrough` 执行腿兜底面
  （T 宿主缺位 / 桥件缺失等）。
- **硬拒发闸**：`run_generic_tsplit`（split_gateway.py:3303）入口即检
  `recipe["shape"]["disposition"] == "scalar_return"`（:3318–3330，具名字面
  `shape_scalar_return_unavailable`），先于 cond_cache 分叉①（:3321 起）与
  T 腿 `_submit` / `legs.append(("T", ...))` 之前触发，零提交。回传票落地后
  删除该闸、接管执行腿。

## 七、行号漂移登记

| 锚点 | 票面/设计件行号 | 现读（施工后） |
|---|---|---|
| `derive` | split_rules.py:892 | split_rules.py:1076 |
| `resolve_recipe` | split_rules.py:1210 | split_rules.py:1413 |
| `cond_split_info` | split_rules.py:797 | 未动（函数体逐字未动） |
| `run_split` | split_gateway.py:2017 | split_gateway.py:2017（未漂） |
| `resolve_recipe` 调用点 | split_gateway.py:2036 | split_gateway.py:2045（捕获点包裹 +9 行） |
| cond_cache 分叉① | split_gateway.py:3311 | split_gateway.py:3321（硬拒发闸 +10 行） |
| T 腿 `_submit` / `legs.append(("T", ...))` | split_gateway.py:3387 / :3388 | 随硬拒发闸整体下移 +10 行 |
| worker `except Exception` | split_gateway.py:4212 | 未漂 |

## 八、与回传票的交接面（三处锚点）

1. **探针注入点**：`run_generic_tsplit` 的 `apply_cond_t` 调用后（:3380
   邻域）、`_submit` 之前——按配方 `shape.edges` 注入探针节点（设计件 §7.2
   固定 id 形制 `912<n>`，UI 行 `{"scalar": value}` 纯回显）。本票硬拒发闸
   删除后在此接管。
2. **读标量点**：T 腿 `_wait` 返回的 history `th` 中读
   `th["outputs"][probe_id]["scalar"][0]`；cond_cache 命中侧走持久化标量
   （设计件 §7.3，索引条目 `scalars` 子面归回传票）。
3. **改写点**：`apply_cond_d` 之后、`_submit(dit_url, dg)` 之前，逐条改写
   `dg[node]["inputs"][input] = value`（连线 `[src, oi]` → 字面量），改写
   对象由配方 `shape.edges` 给出（node/input 四键齐备）。

配方 `shape` 字段形制（设计件 §7.4）：`{"medium", "disposition":
"same_leg"|"scalar_return", "edges": [{"node", "input", "src",
"src_index"}]}`；`medium` None 时配方不写 `shape` 键（旧配方兼容）；
`shape` 不入 `structure_signature`（新册 A5b 断言）。

## 九、写域文件清单

```
 M gateway/plugins/comfy_split/split_rules.py          (+205 行：ShapeHardFail / shape_cross_leg / wiring_defect / derive 接入)
 M gateway/plugins/comfy_split/split_gateway.py        (+28 行：run_split 捕获点 + run_generic_tsplit 硬拒发闸)
?? gateway/plugins/comfy_split/media_profile.py        (新模块 10203 字节)
 M tests/selftest_comfy_split_parity.py                (PINNED 三钉滚更 + media_profile.py 新目 17→18)
 M tests/selftest_termdom_rename.py                    (G-L6 / G-D6 函数体钉随修滚更)
?? tests/selftest_media_profile.py                     (新册 28934 字节，24 checks)
```

`git diff --stat`（已跟踪四件）：294 insertions(+), 10 deletions(-)。
`gateway/plugins/comfy_split/plugin_declaration.json` 为开工前既有在途改动，
非本票触碰。临时工作物仅落仓根 `.scratch/TK-FEAT-MEDIAPROFILE-20261224-1/`
（smoke/diag 已清；`fullrun.log` 全量复跑读数留存于该目录）。

## 十、未决 / 残留

- `EmptyAceStep15LatentAudio` vs `EmptyAceStep1.5LatentAudio` 类名订正（§一）
  建议架构席随修设计件 §2.4 表记（现读宿主为准，本票代码已按现读落）。
- `profile_for_class` 以登记 medium 为准（video/av 键集相同，键集判据无法
  分列）——与票 R2「登记键查表委托」措辞的偏差已在 media_profile.py
  docstring 钉死理由；若架构席裁定改判，验收①/②需同步。
- scalar_return 执行腿（探针 / 读标量 / 改写 / cond_cache 持久化）归紧接
  回传票；本票期间执行侧硬拒发（零提交）。
