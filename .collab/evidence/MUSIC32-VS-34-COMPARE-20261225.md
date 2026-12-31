# MUSIC 00032 vs 00034 对比定谳（只读调查）

- 日期：2026-12-25
- 席位：music32-34-compare-invest（只读对比调查席）
- 纪律：只读检索 + 本报告落盘；零生成、零重启任何进程、零改 config/代码、零使用任何 key。
- 结论先行：**同一原图 + 同一节点 13 入参；00034 真重算；时长差来自 TE 自回归采样在两宿主上的停步帧发散（2001 停 784 帧≈31.28 s，1101 停 1632 帧≈65.19 s），与分段/串行路径无关——同一 seed 在两宿主上实测不复现。**

## 一、证据件与出处

| 件 | 绝对路径 | 字节数 | 角色 |
|---|---|---|---|
| VERIFY7 证据 | `C:\Work\Projects\token-ledger-proxy\.collab\evidence\MUSIC3-SPLIT-SCALAR-RETURN-VERIFY7-20261225.md` | 8,963 | 00032（分段）一手证据 |
| 串行基线证据 | `C:\Work\Projects\token-ledger-proxy\.collab\evidence\MUSIC3-SERIAL-BASELINE-VERIFY-20261225.md` | 6,925 | 00034（串行）一手证据 |
| 计量册 | `C:\Work\Projects\token-ledger-proxy\data\comfy-split-leg\facade_task_metering.jsonl` | — | 两 prompt_id 的 submit/close 原始行（行 135242-135243、135246-135247） |
| 原提交图 | `C:\Work\Projects\token-ledger-proxy\.scratch\MUSIC3-SPLIT-SCALAR-RETURN-VERIFY6-20261225\submit_graph.json` | 2,498 | 两边共用原图，sha256 `1d7d457413d99b07e5174819b22fa81f0956aa346aa01531d1663e0f06e06f0f`（本席现算复核一致；VERIFY7 §1 与串行基线 §一同载此哈希） |
| 2001 宿主日志 | `C:\Work\ComfyUI-cu130\c2001-console.log` | 1,129,213 | T 腿 AR 进度（行 9296） |
| 1101 宿主日志 | `C:\Work\ComfyUI-cu130\c1101-console.log` | 1,855,927（读后）/ 1,832,259（基线锚） | 串行整图 AR 进度（行 13580）与 Prompt executed 行（13590） |

prompt_id 记录出处：

- 00032 `24ba9756338c4e6f9aa0b14844275675`：计量册行 135242（submit, ts=1798183374）与 135243（close, lat_s=76.3）；VERIFY7 §4 转录一致。串行基线 §二表亦列此行（`24ba9756`，split，76.3，T/D/B）。
- 00034 `43c0e195587f4b18afa908ae5c7c89bd`：计量册行 135246（submit, ts=1798186112）与 135247（close, lat_s=59.1）；串行基线 §三/§四转录一致。宿主原生 prompt_id `3cfac95b-19e1-4d7d-97a4-08e7377689c6`（串行基线 §四）。00032 宿主侧三条 prompt_id（T `ee8fd33f…`、D `a9e28664…`、B `fadba2bb…`）见 VERIFY7 §4 注与 §5。

## 二、wf_sig 独立复核

计量册两行 submit 均现读为 `wf_sig: 276c925f3487d03e`（family `["minimax-music3"]`、kind_w `["unet","clip","vae"]`、steps=30、batch=1 逐项相同）。计量册全量含此 wf_sig 的 submit 共 6 次（串行基线 §二载 5 次 split、串行此前零提交；本席 grep 计数 6，含本轮 43c0e195 一次 passthrough）。**wf_sig 相同，独立复核成立，不采信转述。**

## 三、入参逐项对照表

原图节点 13（MiniMaxMusic3TextEncode）现读（`submit_graph.json`）：caption=`upbeat pop song, catchy chorus, female vocals, energetic drums and synth bass`；lyrics=8 行歌词（原图全文）；seed=`0`；max_duration=`120.0`；cfg_scale=`1.7`；top_k=`50`；clip=`["7",0]`。

| 项 | 00032 分段（VERIFY7） | 00034 串行（串行基线） | 同否 |
|---|---|---|---|
| 原图 | VERIFY6 `submit_graph.json`（sha256 `1d7d4574…f0f`） | 同一文件，提交前 sha256 复核一致（串行基线 §一） | 同 |
| kind_task | `split` | `passthrough` | 异（执行形态，非入参） |
| legs | `[["T",2001],["D",1101],["B",3001]]` | `[["full",1101]]` | 异（执行形态，非入参） |
| 节点 13 seed | 0（原图） | 0（原图） | 同 |
| 节点 13 max_duration | 120.0（原图） | 120.0（原图） | 同 |
| 节点 13 cfg_scale | 1.7（原图） | 1.7（原图） | 同 |
| 节点 13 top_k | 50（原图） | 50（原图） | 同 |
| 节点 13 caption | 原图全文（VERIFY7 未逐字转录，但提交图为同一 sha256 文件） | 同左 | 同（以哈希同一性坐实） |
| 节点 13 lyrics | 原图全文（同上） | 同左 | 同（以哈希同一性坐实） |
| 节点 9（KSampler）seed/steps/cfg | 0 / 30 / 1.7（原图） | 0 / 30 / 1.7（原图） | 同 |
| 节点 15 seconds | 提交图连线态 `["13",1]`；D 腿执行前被网关改写为字面量 `31.28`（VERIFY7 §5 锚点②，1101 history `a9e28664…`） | 提交图连线态 `["13",1]`，宿主原生解析连线（串行基线 §四，1101 history `3cfac95b…`）；**原图字面量 120.0 未出现在提交图任何位置**——120.0 是节点 13 的 max_duration 上限，不是节点 15 的字面量 | 提交图同；执行图异（改写值来自 2001 探针读回） |

说明：两边“提交图”逐字节同一（同一 sha256 文件），节点 13 入参逐项相同；差异仅在网关分段派生图（D 腿 seconds 改写）与执行宿主。串行基线 §四末行“节点 15 走 `["13", 1]` 连线，由节点 13 的 `max_duration 120.0` 派生时长”与本席现读一致；派单所称“串行应为原图字面量 120.0”系口径误述——原图节点 15 从未有字面量，120.0 是 max_duration，**查不到节点 15 任何一边的 120.0 字面量**（本席明示此项为派单转述不实，以现读为准）。

## 四、AR 停步帧数出处行（宿主日志实测）

TE 自回归采样进度条上限均为 `3001` 帧（max_duration 120.0 对应的帧数上限）。本席用二进制 `sed -n` 逐行提取（`grep`/`read` 无法保留 `\r` 分隔的进度行，已弃用）。

### 2001 T 腿（00032 分段）

- 出处：`C:\Work\ComfyUI-cu130\c2001-console.log` 行 9296（`got prompt` 行 9289 → `Prompt executed in 59.26 seconds` 行 9298），26,403 字节单行，391 个帧标记。
- **停步帧：最大帧 `784/3001`**，末帧上下文：`AR sampling:  26%|██▌       | 784/3001 [00:55<02:37, 14.10it/s]`。
- 换算：784/3001×120.0 = 31.35 s；与探针读回 `scalar [31.28]`（对应 782.26 帧，末帧 782/784 均在 31.27–31.35 s 区间内）与产物 ffprobe 31.277279 s 一致（差 <0.08 s）。T 腿在 2001 上跑完 59.26 s 后提前收尾，未跑满 3001 帧。

### 1101 串行整图（00034）

- 出处：`C:\Work\ComfyUI-cu130\c1101-console.log` 行 13580（`got prompt` 行 13548 → `Prompt executed in 57.51 seconds` 行 13590），19,006 字节单行，268 个帧标记。
- **停步帧：最大帧 `1632/3001`**，末帧上下文：`AR sampling:  54%|██████▍    | 1632/3001 [00:27<00:23, 58.91it/s]`。
- 换算：1632/3001×120.0 = 65.26 s；与产物 ffprobe 65.190023 s 一致（差 0.07 s）。串行整图在 1101 上停步帧约为 2001 的 2.08 倍。

## 五、三个定谳结论

### (a) 是否同一工作流 + 同一入参：是（原图同一；执行形态不同）

wf_sig 两边现读同为 `276c925f3487d03e`；两边提交图为同一 sha256 文件；节点 13 六项入参（seed/max_duration/cfg_scale/top_k/caption/lyrics）逐项相同；节点 9 seed/steps/cfg 相同。差异只在执行形态：分段 T 腿在 2001、D 腿在 1101、V 腿在 3001，且 D 腿节点 15 seconds 被探针读回值 31.28 改写；串行整图在 1101 一次跑完、节点 15 保持连线态由宿主原生解析。**结论：同一工作流、同一入参，执行路径不同。**

### (b) 00034 是否真重算（非 execution_cached 回显）：是，真重算

四项实证：① 1101 console 增量段行 13580 有完整 AR sampling 进度（0→1632/3001）与 KSampler 0/30→30/30 进度块（串行基线 §四转录，本席现读行 13580/13590 复核）；② 行 13590 `Prompt executed in 57.51 seconds`（>10 s）；③ 1101 `/history` 末条 `execution_cached` 消息 `nodes: []`（空缓存列表＝无节点命中，串行基线 §四）；④ 全日志 `grep -c execution_cached` = 0（本席现算）。**结论：00034 真重算，非缓存回显。**

### (c) 时长差的机制：TE 自回归采样停步点依赖宿主执行路径的浮点轨迹，同一 seed 在 2001 与 1101 实测发散

实测帧数（见 §四）：分段 T 腿在 2001 上停于 784/3001 帧 → 31.28 s（探针读回 + D 腿改写 + ffprobe 31.277279 s 三方一致）；串行整图在 1101 上停于 1632/3001 帧 → 65.19 s（ffprobe 65.190023 s）。同一 seed=0、同一 max_duration=120.0、同一 caption/lyrics，停步帧相差 848 帧（2.08 倍），差值只能来自 TE 采样收尾判定（stop_token 提前收尾）在两宿主执行路径上对浮点轨迹的敏感性——2001 与 1101 的 TE 执行环境（模型加载/编译路径不同，日志行 9294/13580 附近 `rogues: 1` vs `rogues: 0`、it/s 14.10 vs 58.91 亦显示执行路径不同）使采样轨迹在某帧分叉，触发提前收尾的帧号不同。**结论：时长差不是分段与串行算法的差异，而是同一 TE 在两宿主上停步帧的实测发散；分段侧的 31.28 s 是 2001 上真实停步帧的回传，串行侧的 65.19 s 是 1101 上真实停步帧的原生执行。** 需注明：本席未复现 stop_token 判定代码路径（未查节点 13 实现源码），“stop_token 提前收尾”是基于“未跑满 3001 帧上限 + 探针读回 seconds 与停步帧换算一致”的实证推断；帧数与秒数的一致性为实测，非推断。

## 六、查不到 / 口径纠正清单

1. **派单所称“串行应为原图字面量 120.0”查不到**：原图节点 15 只有连线 `["13",1]`，120.0 是节点 13 的 max_duration 上限。两边提交图均无 120.0 字面量。
2. caption/lyrics 两边未逐字双录：以提交图 sha256 同一性坐实相同（原图全文见 §三），未再逐字比对两份 history 回显（VERIFY7/串行基线证据均未转录节点 13 全文）。
3. 1101 history 末条 `execution_cached nodes: []` 与 00032 三宿主 history 全文只见证据转录，未再现调宿主 /history（本席只读纪律不触宿主）；本席以计量册行 + console 进度行独立复核了核心帧数与时延。
4. 00032 的 D 腿（1101 `a9e28664…`）在 c1101-console.log 中的对应行未单独定位（VERIFY7 证据以 history 转录为准；本席未逐行对号 D 腿时窗，因 1101 日志在 13239 后被宿主重启、VERIFY7 D 腿段在 13191–13236 区间与 VERIFY8 交叠，串行基线 §二已论证归属；本报告不对此下帧数结论）。
5. stop_token 判定源码未查（只读检索未纳入节点实现）；机制结论的“浮点轨迹发散”为实测帧数差的归因，非代码级定谳。
