# 回流件：TK-DEF-CONDCACHE-WRITEBACK-20261226-1 部署换件＋真机判据

结论首行：停手上报

## 摘要

- **换件完成**：单杀 8080 旧 PID 92604（10:44:48，早于代码 mtime 15:34:06）→看门狗拉起新 PID **94608**（15:39:55，晚于代码 mtime）；三宿主 PID 22464/75644/61892 全程未变；宿主/看门狗/basalt 零触，零 `/free`。
- **清盘前置**：dry-run 命中 0（exit=2，2a89 已缺位属预期），跳过 `--apply`。
- **第一笔未命中路**：prompt_id `740c688894f04707bc6c2affa7baaf15`，HTTP 200，终态 success/completed、`close=done`；D 腿（1101）真实执行 55.5s、B 腿（3001）出产物 `audio_minimax_music3_00010.flac` ffprobe duration=65.190023 > 0；T 腿（2001）为宿主侧 prompt 缓存全命中收敛（2ms，9121 回传 scalar 31.28）。**索引未回写：entries 恒 16、mtime 恒 12:30:29、2a89 恒缺位**——写回未恢复。
- **归因行结论：stdout 不可回读**——`condcache writeback` 在 `task-errors-2026-12-26.jsonl`（计数 0）、`data/*.log`、`logs/*`、`.work/comfy-split-leg/*.jsonl` 落盘面零命中；归因行只 print 网关 stdout（看门狗 CREATE_NEW_CONSOLE 不落文件），OSError 类型未定谳。
- **第二笔命中侧：停手未提交**（第一笔未回写保温件，无保温件必走未命中路，重复无意义）；命中侧判据未实跑，无实测值。

## 证据件

`.collab/evidence/CONDCACHE-WRITEBACK-DEPLOY-VERIFY-20261226.md`（基线／清盘原文／PID 时间线／第一笔腿序列与索引前后读数／归因行可读性结论／现场复核全载）

原始取证件：`.scratch/CONDCACHE-WRITEBACK-DEPLOY-20261226/`（`run_deploy_verify.py` 只存指纹常量、key 进程内按指纹 `514c6a7e` 解析未打印未落盘）

## 纪律自证

零 commit / 零 push；有效提交各一笔、零重试；明文 key 全程不打印/不落盘/不写脚本文件；零 `/free`。
