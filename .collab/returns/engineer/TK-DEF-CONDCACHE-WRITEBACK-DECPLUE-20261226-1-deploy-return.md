部署换件成功，两笔真机判据全绿

- 席位：部署席 condcache-writeback-decouple-deploy
- 日期：2026-12-26
- 票：TK-DEF-CONDCACHE-WRITEBACK-DECPLUE-20261226-1（部署段）
- 证据件：`.collab/evidence/CONDCACHE-WRITEBACK-DECPLUE-DEPLOY-VERIFY-20261226.md`

## 换件

- 前置核：8080 现岗 94608 启动 15:39:55 早于 `split_gateway.py` mtime 16:20:24，判定须换件。
- `cmd //c "taskkill /PID 94608 /F"` 单杀 8080；看门狗拉起新 PID 52796，启动 16:30:07 > mtime，已加载新件；五端口监听恢复。
- 三宿主（1101/2001/3001）PID 与 Basalt（basalt.exe 9964 / serve 89048）全程未变；未杀看门狗、未发 `/free`、未 git stage/commit/push。

## 清盘

- `GATEWAY_WORK=<仓根>/.work/comfy-split-leg` dry-run `--fp 2a89b75336ee5c5e6e48dbae`：零命中（exit 2，索引 16 条不含该指纹），属预期，跳过 `--apply`。

## 第一笔（未命中路，prompt_id `1b241af3565b46debeb937059ed619de`）

- 终态 done（lat 17.2s），legs `[["T", 2001], ["D", 1101], ["B", 3001]]`，D 腿真实执行。
- B 腿产物 `audio_minimax_music3_00011.flac` ffprobe duration 31.277279 > 0。
- 索引回写：entries 16 → 3，mtime 16:31:08 晚于提交 16:31:06；`2a89` 条目含 `scalars {"15.seconds": 31.28}`。
- 归因落盘 `writeback-attribution.log` 两行 `transport backfilled`（@negative / @positive `_00002_`）可读。

## 第二笔（命中侧，prompt_id `0a118f879b9d4701acd60fdc927d5995`）

- 终态 done（lat 3.5s），计量账 legs 仅 `[["D", 1101], ["B", 3001]]`，无 T 腿条目；宿主 2001 history 无本笔条目。
- D 腿条目 `04e61cec` 节点 15 `seconds` 字面量 31.28。
- B 腿产物 `audio_minimax_music3_00012.flac` ffprobe duration 31.277279 > 0。

## 收尾

- `git status` 已改集合未变（3 文件）；宿主与 Basalt PID 终态未变。
- 明文 key 仅进程内按指纹 `514c6a7e` 解析，零落盘、零打印、零写进证据件/回流件。
- 备注：提交脚本轮询 history 首次用了未鉴权的 `/history/{pid}`（401/404 误判超时），计量账与鉴权 `/comfy/history/{pid}` 复核坐实两笔终态；第二笔脚本已修正端点后重跑仍因响应为单条目体误判超时，终态以计量账 + 鉴权 history + 宿主 history 三源复核为准，两笔均零重试、零补提交。
