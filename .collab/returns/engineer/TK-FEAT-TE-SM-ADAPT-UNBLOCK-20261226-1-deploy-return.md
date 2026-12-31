# 回流件：TK-FEAT-TE-SM-ADAPT-UNBLOCK-20261226-1 部署（换件＋A-5 命中复核）

- 回流类型：**完成**
- 部署席：te-sm-unblock-deploy-a5
- 日期：2026-12-26
- 依据：QA 验收（7,111 B，md5 `ef54e56bed309759913a921ad872661e`，「通过可部署，必补 0」）＋修订 2 票（14,828 B，md5 `73383fabcf85a44f340e0966ccfc0bce`）——派发前现算逐字一致。

## 换件

- 现岗 8080 PID 83740 启动 2026-12-26 07:10:16 早于代码 mtime 10:33:49 → 判定需杀。
- 10:44:46 `cmd //c "taskkill /PID 83740 /F"` 杀 8080 一枚；看门狗 10:44:48 拉起，新 PID **92604** 启动 10:44:48 晚于代码 mtime；health poll 2（10:44:51）= 200；五端口存活（8080→92604、1101→22464、2001→75644、3001→61892，宿主 PID 零变）。

## A-5 唯一一次提交

- 前置门全绿：split_switch=true、cond_cache.value=true、三宿主队列全空、health 200、GPU1 free=11847 MiB（低于旧地板 16384，核心验收点）、提交图 sha256 `1d7d4574…` 一致、2a89 基线 scalars `{"15.seconds": 31.28}` 在册。
- 唯一一次提交：prompt_id `0e26ed778f604bcc8806a0f0aa0c46d9`，HTTP 200；计量 close `outcome=done`、`lat_s=13.9`、`legs=[["D", 1101], ["B", 3001]]`（不含 T）；2001 history 零新增；1101 节点 15 字面量 31.28；产物 `audio_minimax_music3_00007.flac` ffprobe 31.277279 s；2a89 scalars 零漂移（ts 1798240282→1798253128 命中刷新）。observe 归因行原文落在新控制台窗口未落文件（看门狗 Windows 形制），行为级间接取证全绿，证据件 §五如实登记。

## 交付物

| 路径 | 大小 | md5 |
|---|---|---|
| `.collab/evidence/TE-SM-UNBLOCK-A5-DEPLOY-20261226.md` | 7,532 B | `0ebd62b4a142520ad9c80fff80557e97` |
| `.collab/returns/engineer/TK-FEAT-TE-SM-ADAPT-UNBLOCK-20261226-1-deploy-return.md` | 2,011 B（落盘后现算；本行补入后字节数以回报现算为准） | `c0f1ce26d2ad23f4d968571ab88f80c1`（落盘后现算） |

（临时驱动 `.scratch/TE-SM-UNBLOCK-A5-DEPLOY-20261226/submit_once_a5.py`，仅指纹/状态打印，无明文 key。）

## 总判词

**换件成功 + A-5 全绿。** 零 git 写、提交恰 1 次、零杀非 8080 进程、零 `/free`。
