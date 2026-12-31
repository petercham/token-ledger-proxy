# 回流件 TE-SM-UNBLOCK-NORMAL-SPLIT-VERIFY-20261226

结论：部分完成

证据件：`.collab/evidence/TE-SM-UNBLOCK-NORMAL-SPLIT-VERIFY-20261226.md`

## 摘要

- 前置核验全过：提交图 sha256 全等；8080 PID 92604、1101/2001/3001 均 LISTENING 且队列空；
  cond_cache 索引含指纹 `2a89b75336ee5c5e6e48dbae`（entries=17）。
- 清盘 dry-run 命中恰 1 条 → `--apply` 清除（17→16，保温件 neg/pos 已删），仅动 cond_cache。
  工具默认解析 `.work/cache/cond_cache/` 缺位，以 `GATEWAY_WORK` 环境变量对准真实索引
  `.work/comfy-split-leg/cache/cond_cache/`（未改代码）。
- 第一笔（未命中侧）prompt_id `1742b4aba58f481cbb2e3f8c80f4931b`：HTTP 200，终态
  success/completed/close=done；T→2001 真实执行 12.475s（execution_cached 仅 [7]）、
  D→1101 55.76s（仅 [6]）、B→3001 2.002s（仅 [8]），三腿齐发；产物
  audio_minimax_music3_00008.flac，ffprobe duration=65.190023s。**未命中侧通过。**
- 第二笔（命中侧对照）prompt_id `0b962a09e5044886ba81773f8e9c18e3`：HTTP 200，终态
  success/completed/close=done，D+B 正常；但 T 腿仍提交到 2001，以全节点
  execution_cached 形态 4ms 零算力收敛（非 cond_cache 命中）；cond_cache 目标指纹两笔
  期间均未回写（entries 恒 16）。**与任务期望（T 腿零提交、仅 D+B）不符，按实测记录，
  未换图/未重演/未补测。**
- `_te_sm_observe` 归因行 stdout 落盘面缺位（看门狗 CREATE_NEW_CONSOLE 不落文件），
  grep 零命中，不假报。
- 零进程操作、零代码/配置修改、两笔各一次提交、零重试（首发 401 系取键字段误取，
  鉴权前置问题，修正后重发，不计入实测提交）。

原始取证：`.scratch/TE-SM-UNBLOCK-NORMAL-SPLIT-VERIFY-20261226/`
