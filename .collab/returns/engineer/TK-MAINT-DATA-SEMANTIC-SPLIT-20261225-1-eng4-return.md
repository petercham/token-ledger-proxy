# 回流件：TK-MAINT-DATA-SEMANTIC-SPLIT-20261225-1 停机窗口执行（--apply + 重启 + A-1..A-7）

- 回流席：工程师席 `data-semantic-split-eng-4`（唯一新鲜实例·串行独占）
- 票：`TK-MAINT-DATA-SEMANTIC-SPLIT-20261225-1`（票件 md5 `97b24a28ea1020a9209ff7e8815f5ebf` 已读；前席回流件 eng-3 已读：parity 78/0、watchdog 95/0、condcache 6/0、termdom 232/1 唯一红 G-V5-b 为搬迁前预期红，基线 HEAD 233/0）
- 派发形制：本回流件先落骨架、逐阶段写实；验收结果直接写本文件（不指望 8080 停机后消息通道可用）。**不 commit、不 push**。
- 宿主纪律：1101/2001/3001 全程零操作（验收时复核 PID 与阶段 0 一致）。

## 阶段 0：落盘准备与只读复核（零进程操作）

- [ ] 回流件骨架已落盘（本文件）
- [ ] 验收清单已落盘：`.scratch/TK-MAINT-DATA-SEMANTIC-SPLIT-20261225-1/acceptance-checklist.txt`（待填）
- 只读复核读数（待填）：源 `data/comfy-split-leg` 文件数 / `.work/` 文件数 / `data/gateway_profile.json` 缺位 / 8080、8787 LISTENING PID / 看门狗进程存活

## 阶段 1：停机（只停 8080 与看门狗）

- [ ] 看门狗先停、8080 后停，停后确认端口 down
- 停机时刻与 PID（待填）

## 阶段 2：搬迁

- [ ] `python .scratch/TK-MAINT-DATA-SEMANTIC-SPLIT-20261225-1/migrate_data_semantic_split.py --apply`
- 脚本 rc / 对拍报告（待填）；搬迁后只读复核（源空壳文件数=0、profile 字节、`.work` 文件数=171、gauges 缺位、三缓存 index 前缀与 entries 数）（待填）

## 阶段 3：重启

- [ ] 8080 重启（实际启动命令来源：待填；确认 LISTENING 且启动时间晚于搬迁时刻）
- [ ] 看门狗重启（待填；8787 恢复情况）
- 宿主三端口 PID 复核（待填）

## 阶段 4：A-1..A-7 验收（逐格）

- A-1 搬迁对拍（待填）
- A-2 三缓存索引对拍（待填）
- A-3 进程环境读回（待填）
- A-4 看门狗 profile 命中（待填）
- A-5 三缓存命中复核（限一次提交；提交前确认 split_switch 状态）（待填）
- A-6 四册复跑（termdom G-V5-b 应转绿）（待填）
- A-7 零触面核验（待填）

## 阶段 5：收口

- [ ] 回流件逐段补齐；未完成/红格如实标红
- [ ] 不 commit、不 push（入链另派）
