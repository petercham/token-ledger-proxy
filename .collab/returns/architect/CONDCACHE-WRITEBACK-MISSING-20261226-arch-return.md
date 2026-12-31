# CONDCACHE-WRITEBACK-MISSING 架构回流件（2026-12-26）

根因已定

- 调查席：condcache-writeback-arch（架构席）。HEAD `f12fcf3`。全程只读：
  零进程操作、零代码/配置改动、零提交请求、零 `/free`、零 git 写；
  明文 key 全程未碰。

## 结论摘要

写回唯一调用点 `split_gateway.py:3985`（`cond_cache_store`）在第一笔未命中路
**未被执行**；唯一与全部实测事实相容的解释是其上游门 `keep_map` 为空——
搬运段 `shutil.copyfile`（:3974）抛 `OSError` 被 `except OSError: pass`
（:3977）静默吞掉。开关 / `cfp` / 盘水位 / sweep 淘汰 / 落错目录 /
`_te_sm_observe` 绕过逐项现算排除（最强反证：索引仍存 14 条已于
2026-12-25 过期 TTL 的旧条目，任何一次 `store` 都会回收它们；索引 mtime
仍为清盘时刻 12:30:29）。**非去拦回归**：`ba3fe8e`（VERIFY7 写回成立）
与 `f12fcf3` 写回块逐字一致（仅多 `sm=` 观测参数）。具体 `OSError` 类型
落在网关进程 stdout（看门狗 `CREATE_NEW_CONSOLE` 不落文件），本轮无法回溯，
故开票为纯可观测化（归因行 + 测试钉），不预设异常类型。

## 交付件

| 件 | 路径 | 字节数 |
|---|---|---|
| 调查报告 | `.collab/evidence/CONDCACHE-WRITEBACK-MISSING-INVEST-20261226.md` | 13191 |
| 施工票 | `.collab/tickets/TK-DEF-CONDCACHE-WRITEBACK-20261226-1-condcache-writeback-missing.md` | 6547 |

票面四字段自包含（目标 / 规格 / 验收标准 / 边界）；写域限
`gateway/plugins/comfy_split/split_gateway.py`（写回段邻域）+ `tests/`；
验收含：未命中路复制失败归因行 + `store` 不调用 + 任务面续行、复制成功
对照格零漂移、parity/termdom 现算滚更、真机写回（含 scalars）与命中侧
T 腿零提交判据挂账部署后另验。

## 未证项（挂账）

1. 3974 复制失败的具体 `OSError` 类型与路径——归因行落盘后下一轮未命中
   路实跑定谳；若证实确定性异常，根因修复另开票。
2. 命中侧 T 腿零提交、仅 D+B 的真机判据——依赖写回先恢复，验证席复跑坐实。
