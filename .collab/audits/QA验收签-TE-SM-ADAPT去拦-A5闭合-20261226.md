# QA 验收签：TE-SM-ADAPT 去拦部署后 A-5 端到端补证复签

- 验收席：te-sm-unblock-a5-sign（只验不改：零改代码、零提交请求、零重启/杀进程、零 /free、零 git 写）
- 日期：2026-12-26（全部时间为 +0800）
- 判据源：`.collab/tickets/TK-MAINT-DATA-SEMANTIC-SPLIT-20261225-1-data-runtime-to-work.md` §③-A5（「cond 命中复核：搬迁前已在册指纹的一次请求在搬迁后命中（限一次提交；命中失败则 A-2 复查，禁以『miss 后重演』判绿）」）
- 施工验收（前置）：`.collab/audits/QA验收-TE-SM-ADAPT去拦恢复正常分段-施工-20261226.md`（7,111 B，md5 `ef54e56bed309759913a921ad872661e`，派发前已验盘一致）
- 部署证据（被验对象，零复用其读数）：`.collab/evidence/TE-SM-UNBLOCK-A5-DEPLOY-20261226.md`（7,532 B，md5 `0ebd62b4a142520ad9c80fff80557e97`）＋部署回流 `.collab/returns/engineer/TK-FEAT-TE-SM-ADAPT-UNBLOCK-20261226-1-deploy-return.md`（2,231 B，md5 `44c34bb9f7387d31a02e1583c19f429b`）——派发前现算 md5/字节数逐字一致；本签全部读数为本席独立现读。

## 总判词

**A-5 闭合：通过可入链**（必补 0）。

- 判词限定：本签仅就 §③-A5 端到端补证面（换件时序＋唯一提交＋命中判据＋去拦行为证）出判；入链动作（commit）须主理人另行裁定后由入链席执行，本签不作入链。
- 观察项 2 条（不判红、不虚构）：① 2001 history 末键口径与基线不同但计数未增、基线键仍在册、零本轮 prompt_id 痕迹——计数法判据成立，末键口径差源于 history dict 插入序非时间序，详 §四；② observe 归因行落盘面缺位（看门狗 Windows 控制台形制），行为级间接取证成立，详 §五。

## 一、换件时序复签（独立现读）

| 项 | 本席现读 | 判 |
|---|---|---|
| 五端口 LISTENING | 8080→92604、1101→22464、2001→75644、3001→61892（`Get-NetTCPConnection` + `Get-Process`）；4444 无应答（非本轮面） | ✓ 与部署前宿主 PID 逐字一致（1101/2001/3001 零杀坐实） |
| 8080 PID 92604 启动时间 | `2026-12-26 10:44:48` | ✓ 晚于代码 mtime `10:33:49`（`gateway/plugins/comfy_split/split_gateway.py`）→ 新代码已加载 |
| 8080 `/health` | HTTP 200，`{"ok":true}`（curl 现读） | ✓ |
| 三宿主 `/queue` | 1101/2001/3001 均 `{"queue_running": [], "queue_pending": []}` | ✓ 收尾态空队列 |

## 二、唯一提交事实复签（独立现读）

- `.work/comfy-split-leg/facade_task_metering.jsonl` 末行：`{"ts": 1798253142, "leg": "close", "prompt_id": "0e26ed778f604bcc8806a0f0aa0c46d9", "outcome": "done", "lat_s": 13.9, "legs": [["D", 1101], ["B", 3001]], "gpu_s_norm": 14.2}`——前一行为同 prompt_id 的 `submit`（ts 1798253128），计量册内该 prompt_id 出现恰 2 次（submit＋close），**本轮唯一 1 次提交**，无重复提交痕迹。前两行（`b8617da0…`/`e3d698ec…`）为本轮之前的 120 s 超时 error close，非本轮面。
- `.work/comfy-split-leg/task-errors-2026-12-26.jsonl` 末行仍为 `e3d698ec…`（08:42:00，`no alive auxiliary host declaring T within 120s`），grep 本轮 prompt_id 计数 **0**——该 prompt_id 无 error 行。
- close `lat_s=13.9` 非 120 s 超时形态；`legs` 仅 D/B，**不含 T**。

## 三、命中判据复签（独立现读）

| 判据 | 本席现读 | 判 |
|---|---|---|
| cond_cache 2a89 条目 | `.work/comfy-split-leg/cache/cond_cache/index.json`：entries 总数 **17**；`2a89b75336ee5c5e6e48dbae` `scalars={"15.seconds": 31.28}` 零漂移、`bytes=102498772`、`sig=null` 不变、`ts` 已刷新为 **1798253128**（= 本轮 submit ts） | ✓ |
| 1101 history 节点 15 字面量 | 只读 GET `/history`：count=8，末条 `b6c0868c-d225-4d46-95fb-29bb3eb40b8f`（success/completed）；节点 `"15"`：`{"class_type": "EmptyMiniMaxMusic3LatentAudio", "inputs": {"batch_size": 1, "seconds": 31.28}}` 字面量在位；latent 输出前缀含 `facade_0e26ed778f60_ab`（本轮 prompt_id 前 12 位，关联坐实） | ✓ |
| 2001 history 零新增 | count 仍 **12**（基线 12）；全量 12 键 `start_ts` 全部 ≤ 1798245510220（早于本轮 submit ts 1798253128）；12 键中无任何条目提及本轮 prompt_id。基线末条 `ee8fd33f-60ba-4454-bf4a-1dc36563a398` 仍在册（start_ts 1798183374970） | ✓ 计数法成立；末键口径差见观察项 ① |
| 产物 ffprobe ≈31.28 s | `C:/Work/ComfyUI-cu130/ComfyUI/output/audio/audio_minimax_music3_00007.flac`（3,369,772 B，mtime 2026-12-26 10:45）；ffprobe `duration=31.277279`（差 0.003 s）；3001 history 末条 `def5b748-17f2-4f9b-b7fe-1cb3db7d8333` outputs 节点 35 指向该产物 | ✓ |

## 四、去拦行为证复签

- 计量 close `lat_s=13.9`（非 120 s 超时）；`legs=[["D",1101],["B",3001]]` 仅 D/B 不含 T；`.work/comfy-split-leg/` 全域 grep `_te_sm_rerun` 零命中（计量册与错误册计数均 0）——无 T 腿重跑、无等待炸穿的间接证成立。
- observe 归因行落盘面缺位复核：`gateway/ledger_watchdog.py:1228-1241`（及 `:122-130` 注释）确认 Windows 下 `creationflags=_CREATE_NEW_CONSOLE|_CREATE_NEW_PROCESS_GROUP` 拉起子进程，POSIX 才重定向 stdout 至 `logs/collector-proxy.log`；现读 `logs/collector-proxy.log` mtime 2026-12-06、三个日志文件 `te-sm-adapt` grep 计数均 0——与部署席诚实登记一致。**判为观察项**：归因行原文未落文件不构成判红依据，行为级证据（2001 零新增＋1101 消费 scalars 字面量＋D/B 一次跑完 close done）已足；本签不虚构归因行原文。
- **观察项 ①（2001 末键口径）**：基线称末条 `ee8fd33f…`，现读 dict 末键为 `e32dcc4e…`（start_ts 1798245510220，属本轮之前）。根因：ComfyUI history JSON 键序为插入序（该键插入序晚于时间序），非本轮新增——计数 12 未变、全量时间戳早于本轮、零本轮 prompt_id 痕迹三证齐备，故计数法判据成立；后续口径建议以「计数＋时间戳上界」为准，不以 dict 末键为准（建议项，不必补）。

## 五、§③-A5 字面逐项对照

1. 「搬迁前已在册指纹的一次请求在搬迁后命中」——2a89 指纹 `scalars={"15.seconds": 31.28}` 零漂移、ts 刷新为本轮 submit ts、2001（T 段宿主）零新增、1101 消费字面量 31.28：**命中成立**。
2. 「限一次提交」——计量册该 prompt_id 恰 submit＋close 2 行，无重复：**成立**。
3. 「命中失败则 A-2 复查，禁以『miss 后重演』判绿」——未触发（命中直证在册）：**不适用**。
4. 去拦核心验收点「GPU1 free 无下限」——部署时 GPU1 free=11847 MiB（低于旧地板 16384 MiB）仍命中：部署席读数在册，本席复签时 GPU1 free=18887 MiB（时点不同，不复用其读数；无下限口径由部署时点读数承担，本席不重验时点值）。

## 六、纪律核验

零改代码、零提交请求、零重启/杀进程、零 `/free`、零 `/interrupt`、零 git 写——本席全程只读（Get-NetTCPConnection/Get-Process、curl 只读 GET、ffprobe 只读、文件只读现读）。输入件 md5/字节数派发前验盘一致。

## 回流

回流件：`.collab/returns/qa/TK-FEAT-TE-SM-ADAPT-UNBLOCK-20261226-1-qa-a5-sign-return.md`
