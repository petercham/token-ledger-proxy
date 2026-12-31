# ISSUES-DISPOSITION-20261225 — issues 处置备忘（架构席）

- 处置席：issues-disposition-arch（架构席·本轮唯一在席）
- 处置时刻：2026-12-25（本机现读）
- 仓库：`C:\Work\Projects\token-ledger-proxy`，HEAD `85b47d37f69ca9512416dfdc3e41269f0398f6b3`
- 纪律：只处置与落草稿——零发 GitHub、零改业务代码、零 commit、零现网进程操作。全部读数独立现读，未转述查收报告为结论。
- 读取路径：三件查收报告全文读毕（`ISSUE-INTAKE-20261225.md` R1、`-R2.md`、`-ERRATA-11.md`）；未鉴权公开 REST API 现读 #3/#6/#8/#10/#11 正文与评论（缓存 `.scratch/issues-disposition-20261225/`，不入链）；本仓码面、计量册/败因册、宿主三册控制台日志、既有证据件现读核证。

## §一 处置表

| # | 方向 | 现态 | 处置判词 | 草稿路径 | 剩余缺口 |
|---|---|---|---|---|---|
| 11 | A→C（ERRATA 定谳） | open，评论 0 | **回帖**（五项事实读数，含不可得具名） | `.collab/decisions/EXT-REPLY-20261225-ISSUE11-v1.md` | 宿主 400 JSON 体（node_errors）查无落盘点；控制台日志无时间戳，±60s 只能序列锚定 |
| 10 | A→C | open，A 侧 `8014894118` 待答 | **回帖**（产生点定位＋日志缺口＋复验口径） | `.collab/decisions/EXT-REPLY-20261225-ISSUE10-v1.md` | 入站图谱/交接日志查无落盘点（内存 JOBS）；双 prompt 真机复验列待用户授权项 |
| 3 | A→C | open，C 已回待确认 | **确认**（Q5 修复宣告；Q1/Q3 不可考维持） | `.collab/decisions/EXT-REPLY-20261225-ISSUE3-v1.md` | Q1/Q3 结构性不可考（未过网关/内存 history） |
| 6 | A→C | open，C 已回待确认 | **确认**（413 排产确认；不关单） | `.collab/decisions/EXT-REPLY-20261225-ISSUE6-v1.md` | 32 MiB 覆写未施工（待立 C 内薄票）；现行 1 MiB 默认 |
| 8 | A→C | open，C 已回待确认 | **确认**（收口确认；败因不可考维持） | `.collab/decisions/EXT-REPLY-20261225-ISSUE8-v1.md` | 败因逐字时点断代（败因册 12-20 起算） |
| 4/7/9 | A 侧已关单 | closed（2026-12-24T22:28Z 批量） | 采认关单，无待办 | — | — |

## §二 #11 处置要点（证据落点）

两臂计量册配对行 `facade_task_metering.jsonl:135231–135234`：submit 行在场（网关受理闸全过）→ close 行 `legs: []`、lat_s 0.7/0.6；败因册 `task-errors-2026-12-24.jsonl:7–8`：`error_class: HTTPError`、`arm: submit_rejected`。码面链：`h_prompt`（:4843）受理体仅 `{"prompt_id","node_id"}`；`_submit`→`_post`（:1843）`urllib` 遇 HTTPError 即抛、从不读响应体。宿主 `c1101-console.log:12788–12847`：5 个 `LoadAudio 64` 校验块，逐字 `Invalid audio file: //nas65a682/ai/Resource/b-input/77cf47cb…mp3`；output 9001＝分段臂 A 腿 save 桥（`apply_a`），output 74＝直投整图——两臂同节点被拒。**400 产生层定谳＝D 段宿主 1101 同步校验拒**，非网关同步拒发（网关 400 为具名 `error.type/code` 形制）、非异步执行窗内拒。节点 64 路径：宿主 input 根无该件、宿主配置无 `extra_model_paths.yaml` 与 nas65a682 映射；本席未做 UNC 现网探测（只读纪律），判定只依据宿主校验结果。

## §三 #10 处置要点（证据落点）

码面：`h_prompt`（:4736）只取 `body.get("prompt")`，无 caption 读/写；`_metering_submit_row` 只落 `wf_sig`/族/kind/steps，caption 明文从不入册；`apply_a`（`split_rules.py:1251`）只摘解码侧、注入 save 桥，cond 闭包原样保留。防护在位：cond_fingerprint 第六型 None 出口（commit `3792aa8`，`CONDCACHE_TEXT_KEYS={caption,lyrics}` 空串→不可缓存）＋e0d8 名单门（commit `3a58418`）；现读 `data/comfy-split-leg/cache/cond_cache/` 37 件无 `e0d8*`。**产生点定谳＝入站图到达网关前已空串**（B→C 交付之前），非 facade、非 conditioning-cache 键取。入站图谱/交接日志查无落盘点：`Job.graph_frozen` 仅存内存 `JOBS`（:329），重启即清；12-22 D 腿 `/history` 间接读数见 `.collab/evidence/MUSIC3-A侧issue9-10-提示词旁路归因-20261222.md`。双 prompt 真实 MCP→B→C 复验需真机生成，列待用户授权项（口径已在草稿预声明）。

## §四 #3/#6/#8 处置要点

- **#3**：Q5 修复 commit `ed2ec80`（`h_view` `status=r.status`，:4874–4884）已入链；装载直证见 #6 线程 `7886262272`（19:55 HKT，现读 404/200＋7,615,501B）。草稿只宣告修复＋维持 Q1/Q3 不可考。
- **#6**：A 侧 `7879121246` 第四节采认 32 MiB、请排产覆写 `client_max_size`；全仓 grep 零覆写＝现行 1 MiB 默认。草稿确认排产口径、明确不单方关单；覆写施工待立 C 内薄票。
- **#8**：C 侧两轮回执已入链（`310764b`/`a11a89b`），四项索取回执在册；败因逐字时点断代（败因册起算 2026-12-20）维持。草稿为收口确认，剩余事实待贵方具名指出。

## §五 缺口清单（挂账）

1. **#11**：宿主 400 JSON 响应体（node_errors 结构）无任何捕获点（`_post` 不读 HTTPError 体）——若 A 侧需逐字段明细，只能由 C 侧立票补捕获位（同步 400 全文落盘）后重发；宿主日志无时间戳，±60s 片段只能序列锚定。
2. **#10**：入站图谱/交接日志无落盘点（内存 JOBS 律）；双 prompt 真机复验待用户授权。
3. **#6**：32 MiB `client_max_size` 覆写未施工（薄票待立）；`client_max_size` 覆写后装载与探针读数待补。
4. **#3/#8**：Q1/Q3 与 F-16 败因逐字为结构性时点断代（未过网关任务/内存 history/败因册上线前），无补救路径，维持不可考口径。
5. **#11 节点 64**：本席未对 `//nas65a682/...` 做现网探测（只读纪律），文件本身存在性未核；判定只依据宿主校验结果。

## §六 发布门

全部五件草稿为**未发**状态。主理人验落盘后另派审计席审；审计通过前任何草稿不得发帖。本备忘与草稿零 commit、零业务代码改动。
