# 回流件：TE-SM-ADAPT 去拦 A-5 闭合复签

- 回流席：te-sm-unblock-a5-sign（验收席，只验不改）
- 日期：2026-12-26
- 票：TK-FEAT-TE-SM-ADAPT-UNBLOCK-20261226-1（A-5 端到端补证复签）

## 交付件

- 验收签：`.collab/audits/QA验收签-TE-SM-ADAPT去拦-A5闭合-20261226.md`
  - 大小：7,393 B
  - md5：`fe11cb47bd7958cdf14152927856a3d1`

## 总判词

**A-5 闭合：通过可入链**（必补 **0**）

## 复签要点（独立现读，零复用部署席读数）

- 换件时序：8080→92604 启动 10:44:48 晚于代码 mtime 10:33:49；`/health` 200；宿主 PID 1101=22464、2001=75644、3001=61892 与部署前一致。
- 唯一提交：计量册末行 close prompt_id `0e26ed778f604bcc8806a0f0aa0c46d9`、`outcome=done`、`lat_s=13.9`、`legs=[["D",1101],["B",3001]]` 不含 T；该 prompt_id 计量册恰 2 行（submit＋close）；task-errors 册该 prompt_id 计数 0。
- 命中判据：cond_cache entries=17、2a89 `scalars={"15.seconds": 31.28}` 零漂移、ts 刷新为 1798253128；1101 history 末条节点 15 字面量 `seconds: 31.28`；2001 history count 仍 12、全量时间戳早于本轮、零本轮 prompt_id 痕迹；产物 ffprobe `31.277279` s。

## 观察项（2，不判红）

1. 2001 history dict 末键与基线不同（插入序非时间序），计数法判据成立；后续口径建议以「计数＋时间戳上界」为准。
2. observe 归因行落盘面缺位（看门狗 Windows CREATE_NEW_CONSOLE 形制），行为级间接取证成立；归因行原文未落文件不判红、本签未虚构。

## 纪律

零改代码、零提交请求、零重启/杀进程、零 /free、零 git 写。入链动作须主理人另行裁定后由入链席执行。
