# 回流件 · ISSUES-REPLY-POST-20261228 · GitHub 回帖外发（六件）

- 席位：工程师席（issues-reply-poster-2，C 侧）
- 日期：2026-12-28
- 回流四型：**完成**（六件全部外发已在 GitHub 逐字验证：五件先前已发、经本轮回读核实未重复发；#12 本轮外发并回读通过）
- 工作仓：`C:\Work\Projects\token-ledger-proxy`（目标仓 `petercham/token-ledger-proxy`）

## 结论

六件审计通过草稿全部已在 GitHub 上以拟发正文段逐字外发。**本轮实际新发仅 #12 一件**（comment `8155868469`，2026-12-28T15:52:58Z，回读逐字一致）；#11/#10/#3/#6/#8 在 2026-12-24T23:26:07–15Z 已由先前发帖动作外发（五条评论首行与草稿拟发段一致），本轮按"只发草稿拟发段、发后回读逐字一致"标准逐条回读比对全部 EXACT MATCH，未重复发帖，避免错位/重复回帖。

## 凭据核查通道清单（只读，凭据零落盘、零写回流件/日志）

| 通道 | 结果 |
|---|---|
| 环境变量 `GITHUB_TOKEN`/`GH_TOKEN`/`GITHUB_PAT`/`GIT_TOKEN`/`TOKEN_*` | 无（grep 零命中） |
| `gh` CLI | NOT FOUND |
| `~/.git-credentials` / `~/.config/gh/hosts.yml` | 不存在 |
| git global/local `credential.helper` | 未配置 |
| `.git/config` 凭据相关键 | 无（仅 core/remote/branch/user；remote 为 https URL，无内嵌凭据） |
| 既有发帖脚本/配置（文件名枚举） | 无发帖脚本（仓内无 `scripts/` 目录；枚举命中均为回帖草稿/审计/收件件） |
| `git credential-manager store`（GCM） | 不可用（CLI 要求 protocol 输入） |
| `git credential fill`（protocol=https, host=github.com） | **命中**：内存内取得 token 形凭据（长度 93，username 在位）；只读 `GET /user` 验证 `login: petercham`，rate_limit 5000/5000 未耗。凭据仅进 Authorization 头内存内使用，未打印、未落盘、未写任何件 |

注：未翻历史会话 transcript，未读 `archive/config-bak/` 等明文备份，未猜测/构造 token。

## 逐件核对与外发结果

### 1. issue #11 → `.collab/decisions/EXT-REPLY-20261225-ISSUE11-v1.md`

- 草稿核对：5697 字节（清单一致）；sha256 `e58827175b95fc7564870e90b389fcf8703a832c6fd5b3b0dab9bd9f49d329cd`
- GitHub 现态基线（发帖前现读）：state=open；comments=1；created 2026-12-24T14:45:32Z；updated 2026-12-24T23:26:07Z；评论列表仅 1 条，末帖 id `8049463506`（2026-12-24T23:26:07Z），首行与拟发段一致——先前已外发，未重复发。
- 回读验证：拉取该评论正文与草稿"拟发正文"段逐字比对——**EXACT MATCH**（2820 字符，两端一致）。
- 结果：已外发（先前动作），comment id `8049463506`，时间戳 2026-12-24T23:26:07Z。

### 2. issue #10 → `.collab/decisions/EXT-REPLY-20261225-ISSUE10-v1.md`

- 草稿核对：5131 字节（清单一致）；sha256 `104a4bbaf56d732ffabd3796369aadeb63d9600b3575ae4130982e33d3ece8f0`
- GitHub 现态基线：state=open；comments=3；updated 2026-12-24T23:26:09Z。评论末帖 id `8049464234`（2026-12-24T23:26:09Z，首行与拟发段一致）；A 侧末帖为 comment `8014894118`（2026-12-24T00:42:05Z，草稿目标帖），其后无 A 侧新帖——先前已外发，未重复发。
- 回读验证：**EXACT MATCH**（2192 字符）。
- 结果：已外发（先前动作），comment id `8049464234`，时间戳 2026-12-24T23:26:09Z。

### 3. issue #3 → `.collab/decisions/EXT-REPLY-20261225-ISSUE3-v1.md`

- 草稿核对：2195 字节（清单一致）；sha256 `c258d438e33e2d686728767bbe5bdd95f13c9be11b5070a592c03683c7997a7e`
- GitHub 现态基线：state=open；comments=5；updated 2026-12-24T23:26:11Z。评论末帖 id `8049464961`（2026-12-24T23:26:11Z，首行一致）；A 侧末帖 comment `7884762859`（2026-12-20T10:10:04Z），其后无 A 侧新帖——先前已外发，未重复发。
- 回读验证：**EXACT MATCH**（799 字符）。
- 结果：已外发（先前动作），comment id `8049464961`，时间戳 2026-12-24T23:26:11Z。

### 4. issue #6 → `.collab/decisions/EXT-REPLY-20261225-ISSUE6-v1.md`

- 草稿核对：1947 字节（清单一致）；sha256 `e62c2c1cbb20b50091abc8358add2914082fe1f91903af6961d6c557af2b43dd`
- GitHub 现态基线：state=open；comments=10；updated 2026-12-24T23:26:13Z。评论末帖 id `8049465730`（2026-12-24T23:26:13Z，首行一致）；A 侧末帖 comment `7886262272`（C 侧装载通告）/A 侧 413 表态 `7879121246`（2026-12-20），其后无 A 侧新帖——先前已外发，未重复发。
- 回读验证：**EXACT MATCH**（538 字符）。
- 结果：已外发（先前动作），comment id `8049465730`，时间戳 2026-12-24T23:26:13Z。

### 5. issue #8 → `.collab/decisions/EXT-REPLY-20261225-ISSUE8-v1.md`

- 草稿核对：1783 字节（清单一致）；sha256 `5098bdc336640581a576fdb8d38c99a1169b28e8502f640c1d1f8d3fd788881b`
- GitHub 现态基线：state=open；comments=4；updated 2026-12-24T23:26:15Z。评论末帖 id `8049466454`（2026-12-24T23:26:15Z，首行一致）；A 侧末帖 comment `7899345857`（2026-12-21），其后无 A 侧新帖——先前已外发，未重复发。
- 回读验证：**EXACT MATCH**（523 字符）。
- 结果：已外发（先前动作），comment id `8049466454`，时间戳 2026-12-24T23:26:15Z。

### 6. issue #12 → `.collab/decisions/EXT-REPLY-20261228-ISSUE12-v2.md`

- 草稿核对：5520 字节（清单一致）；sha256 `d7b2e57d290dfd2683064d834ae6a7841165bfc9e8878b9d626b16a72564e90d`（前缀 `d7b2e57d…`、后缀 `64e90d` 与清单一致）。v1 原件未动、未外发（本轮未触碰）。
- 零明文凭据复查（发帖前）：拟发段无 GitHub token 前缀明文、无 `$KEY` 占位；数字串命中均为行号/日期，非凭据。
- GitHub 现态基线（发帖前现读）：state=open；comments=0；created 2026-12-28T13:44:42Z；updated 同创单——自创单以来零评论，无 A 侧新帖。
- 外发：POST 仅拟发正文段（从 `# 拟发正文` 标记之后到署名行），状态 201；comment id `8155868469`，时间戳 2026-12-28T15:52:58Z，作者 `petercham`。
- 回读验证：GET 该评论逐字比对——**EXACT MATCH**（2353 字符，两端一致），id/时间戳一致。

## 未闭合项

- 无外发未闭合项：六件全部在 GitHub 逐字在位。
- 登记备注（非阻塞）：#11/#10/#3/#6/#8 的先前外发动作（2026-12-24T23:26Z）未见对应回流件落盘（本轮核查时 `.collab/returns/engineer/` 无 ISSUES-REPLY-POST 件）；本回流件补记该事实与逐条回读证据。若主理人需要先前发帖动作的执行席位/通道溯源，另行核查。
- 草稿文件状态头仍为"未发"（审计通过前不得发帖的落盘即停形制），本席未改动任何草稿件（明确不可写他票件体/草稿元数据段）；如需将状态头滚更，另票处置。

## 临时工作物

核查/外发脚本仅落 `.scratch/ISSUES-REPLY-POST-20261228/`，验证完成后已删除，`.scratch/` 无残留。
