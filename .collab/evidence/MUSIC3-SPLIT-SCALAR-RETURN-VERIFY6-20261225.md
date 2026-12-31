# MUSIC3 分段标量回传真机实跑验证（第 6 轮·重启装载豁免修复）— 证据（2026-12-25）

- 执行席：music-cond-exempt-verify6（部署 + 真机验证席，串行单席独占）
- 仓根：`C:\Work\Projects\token-ledger-proxy`；宿主：`C:\Work\ComfyUI-cu130`（1101 D/full、2001 T、3001 V）；网关 8080
- 入链依据：commit `e4a61bfc5f8b0823bf70466506bf87dc742d770d`（2026-12-25 13:30:11，`split_rules.py` 新增 `_is_scalar_shape_edge` 三要素纯函数 + `cond_split_info` 双扫描豁免插入；`13→15.seconds` 连线态图判 `disposition=scalar_return`）。
- 凭据：指纹 `514c6a7e`（label「机主」）——明文仅从 `data/direct-keys.json` 运行时读入环境变量、只进请求头，**本证据零明文 key**。生成上限 1 次、零改代码、零改 config 业务键、零 push；8080 重启为唯一进程动作（宿主 1101/2001/3001 全程未触碰）。

## 判定总览

**三锚点全部未达成（红点）——唯一 1 次提交在受理后 0.1s 内以 `submit_rejected` 炸穿（`shape cache scalar miss @15.seconds`），legs 空、三宿主零提交、产物零新增。** 豁免修复已装载并生效（配方已判 scalar_return、走 T 段分叉① 命中侧），但命中侧 cond_cache 条目无 `scalars` 子面 → `_scalars_to_rewrites` 抛 `ShapeHardFail`，零 D 腿提交。失败形态由 VERIFY5 的 A/B 两腿兜底收窄为「命中侧 scalars 缺位硬拒」。按纪律停手：未追加第二次提交。

## 1. 重启前后 PID / 启动时间

| 时点 | 8080 PID | 启动时间 | 备注 |
|---|---|---|---|
| 重启前 | 43816 | 2026-12-25 13:06:45 | 早于入链 13:30:11，未装载豁免修复 |
| 停旧 | 43816 | — | `Stop-Process -Force` 后确认 `OLD_43816_EXITED`；端口被新进程接管 |
| 重启后 | 80364 | 2026-12-25 13:51:52 | 晚于入链 13:30:11 ✓；父进程 `cmd.exe /c start-proxy.bat --no-pause`（看门狗拉起，命令行 `collector_proxy.py --config config.json`，与既有启动形制一致） |

验活（重启后）：`/health` → HTTP 200 `{"ok":true}`；`/comfy/ports` 带机主 key → **200**，无头 → **401**。

## 2. 前置门（重启前后两采，零提交前）

| 门 | 重启前 | 重启后（提交前） | 结论 |
|---|---|---|---|
| GPU1（GPU-32e1a01e-0bf0-63f6-6b92-8bbf16b32da8）free ≥ 16,384 MiB | 23,657 MiB（total 24,564 / used 482） | 23,657 MiB（提交前 13:52:29 现采同读） | ✓ |
| GPU1 compute apps 占用者 | 仅 68176 `C:\Work\ComfyUI-cu130\python\python.exe`（1101） | 同（68176，未变） | ✓ 无外来占用 |
| 1101 / 2001 / 3001 `/queue` | 均 `{"queue_running": [], "queue_pending": []}` | 均空 | ✓ |
| 2001 `GET /object_info/SaveScalarProbe` | HTTP 200 | HTTP 200 | ✓ |
| `plugin_declaration.json` split_switch | `"split_switch": {"value": true}` | 同（:136-138） | ✓ |
| 8080 `/comfy/ports` | 带 key 200 / 无头 401 | 带 key 200 / 无头 401 | ✓ |
| cond_cache `index.json` 基线 | entries 18，`any scalars: False` | 同（18 / False） | 基线记录 |

- 守护在岗（config comfy-A enabled=1）：全程未为腾显存停任何宿主，未改 enabled；GPU1 free 由驻留感知准入 + AB 回收腿承接，本席未自行停宿主。

## 3. 提交（唯一 1 次）

- 提交时刻：2026-12-25 13:52:36；prompt_id：**`1810d09502e8426a9631aa61654af95a`**
- 受理响应：HTTP 200 `{"prompt_id": "1810d09502e8426a9631aa61654af95a", "node_id": "1810d09502e8426a9631aa61654af95a"}`
- 提交图：复用 VERIFY5 `submit_graph.json` 原图（sha256 `1d7d4574…f0f`，与 `.scratch/MUSIC3-SPLIT-WINDOW-VERIFY5-20261225/submit_graph.json` 逐字节一致），副本落 `.scratch/MUSIC3-SPLIT-SCALAR-RETURN-VERIFY6-20261225/submit_graph.json`。caption/lyrics 沿上轮真实文本，seed 0 / max_duration 120.0 / cfg 1.7 / top_k 50；节点 9 seed 0 / steps 30 / cfg 1.7 / euler / simple / denoise 1.0；节点 15 `seconds: ["13", 1]` 连线态原样。
- 提交后零重提、零补提（锚点红即停手）。

## 4. 收口事实（计量册 + 网关 history）

计量册 `data/comfy-split-leg/facade_task_metering.jsonl` 行 135240-135241：

```
135240: {"ts": 1798177956, "leg": "submit", "prompt_id": "1810d09502e8426a9631aa61654af95a", "wf_sig": "276c925f3487d03e", "family": ["minimax-music3"], "kind_task": "split", "kind_w": ["unet", "clip", "vae"], "steps": 30, "batch": 1}
135241: {"ts": 1798177956, "leg": "close", "prompt_id": "1810d09502e8426a9631aa61654af95a", "outcome": "error", "lat_s": 0.1, "legs": [], "gpu_s_norm": 0.1}
```

网关 history（带 key 只读）：`status: {"status_str": "error", "completed": true}`；`close: {"outcome": "error", "arm": "submit_rejected", "error": "shape cache scalar miss @15.seconds"}`；`outputs: {}`。准入台账尾行无本轮新增（最后仍为 VERIFY5 的 seg B admitted 行，ts 1798174588）。

## 5. 三锚点逐项读数

### 锚点 ① 2001 T 腿探针读回 TE 实际 seconds —— ✗ 红点（未触达）

- 2001 history 仍 3 条，最新仍为 `21b27973…`（旧条目，`9121 SaveScalarProbe value 30.0`）；本轮窗口内零提交、无 `912<n>` 注入、无探针读回值。
- 原因：`split_gateway.py:3682-3689` 命中侧分支——cond_cache 按 cfp 命中且键集合 → `cond_cache_scalars_lookup(cfp)` 返回无 scalars 子面 → `_scalars_to_rewrites`（:2093-2107）在 T 提交前即抛 `ShapeHardFail(code="shape_scalar_read_miss")`，T 腿未提交。

### 锚点 ② 1101 D 图节点 15 seconds 改写为探针值 —— ✗ 红点（未触达）

- 1101 history 仍 2 条（均为 VERIFY5 两腿兜底条目 `e49ddc32…` / `15307cb5…`）；本轮零提交，无 D 腿采样图、无改写字面量证据。
- 原因：炸穿发生在 D 腿提交前（:3688 命中侧归一），零 D 腿提交。

### 锚点 ③ B 段准入 + legs + 产物 —— ✗ 红点（未触达）

- legs = `[]`（非 `[["T",2001],["D",1101],["B",3001]]`）；B 段准入台账无本轮行；3001 history 仍 29 条，最新仍为旧条目。
- 产物：`C:\Work\ComfyUI-cu130\ComfyUI\output\audio\` 最新仍为 VERIFY5 的 `audio_minimax_music3_00031.flac`（7,360,947 字节，12:56），本轮零新增 → ffprobe 无对象。
- cond_cache `index.json` 提交后复核：entries 仍 18，扫描无 `276c925f` / 本轮 prompt_id / scalars 命中（`any scalars: False` 未变）——本轮未落 cfp 条目、未落 scalars 子面（与「T 腿零提交」一致）。

## 6. 机制归因（只读核证，非推断）

- 豁免修复生效实证：本轮 `kind_task=split`、`wf_sig=276c925f3487d03e`（连线态指纹，与 VERIFY5 同），且错误来自 scalar_return 命中侧分支（`split_gateway.py:3682` `_scalar_return` 命中 → :3688 `_scalars_to_rewrites`），而非 VERIFY5 的 `run_generic_ab` 两腿兜底——修复使配方判 `scalar_return` 且进入 T 段分叉①。
- 炸穿点：`cond_cache_lookup(cfp)` 命中既有条目（键集合），但该条目无 `scalars` 子面（18 条存量全部无 scalars，见 §2 基线）；`_scalars_to_rewrites` 对缺 `15.seconds` edge_key 抛 `ShapeHardFail`，语义为「存量无 scalars 子面条目同此臂·禁回退 T 腿重跑」（:2097-2099 注释）。
- 未覆盖面：命中侧缓存条目由哪一轮写入、为何无 scalars 子面——本席未追溯写入路径（超出验证席授权面）；网关 stdout 不落文件，炸穿前是否打印过 `condcache` 行无现读面。建议由主理人另票定夺：先落一轮未命中侧 T 腿探针跑（冷缓存）写入 scalars，或补存量条目 scalars 回填工序。

## 7. 硬约束自证

- 生成上限 1 次：全程仅 1 次 `/comfy/prompt` 提交（13:52:36）；锚点红后零重提、零补提。
- 零改代码、零改 config 业务键：仅停/拉 8080（看门狗按既有 `start-proxy.bat` 形制拉起），宿主 1101/2001/3001 全程未触碰，未发 `/free` / `/interrupt`。
- 零明文 key：key 仅运行时从 `data/direct-keys.json` 读入环境变量进请求头；本证据与 `.scratch/MUSIC3-SPLIT-SCALAR-RETURN-VERIFY6-20261225/` 临时件只记指纹 `514c6a7e` 与 label。
- 未 commit、未 push。
