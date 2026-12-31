# cond_cache 写回缺位执行机制调查（2026-12-26）

> 席位：condcache-writeback-mechanism-invest（只读轮；唯一写操作＝本报告）
> 仓根：`C:/Work/Projects/token-ledger-proxy`；代码面：`gateway/plugins/comfy_split/split_gateway.py`（mtime 2026-12-26 15:34:06）
> 现读时刻：2026-12-26 16:00–16:03（只读命令：Get-NetTCPConnection / Get-Process / ls / python 只读解析；零杀进程、零 prompt 提交、零文件改动、零 git 操作）

## 结论首行

**根因候选已定：T 宿主缓存全命中时搬运缺位提前 `return run_generic_ab`，写回段（:3969–4008）根本不执行——不是逐枚 copyfile OSError，不是 `cond_cache_store` 拒存。** 部署证据件 §六的二分（「逐枚 copy 失败或 store 拒存」）漏了这条第三路径；本报告以 `COMFY_OUT/conditioning/` 现存文件 + `EMBEDS` 零目标件 + 搬运缺位 `return` 三证钉死。

## 1. 写回块可达性（file:line）

`run_generic_tsplit`（`split_gateway.py:3761`）流程分两大段：

1. **分叉① cond_cache 检索**（:3795–3846）：开关开且 `cfp` 非空 → `cond_cache_lookup(cfp)`（:3817）。命中且键集与配方 `refs` 全等 → 逐枚从缓存根 `shutil.copyfile` 到 `EMBEDS`（:3827–3835），全成功置 `cache_hit=True`（:3836–3837）；复制中断 → 清理瞬时件、判缺降级 `cache_hit=False`（:3838–3846）。**本笔目标指纹 `2a89b75336ee5c5e6e48dbae` 在索引缺位（见 §3），故 `hit=None`，`cache_hit=False`。**
2. **未命中执行段**（:3852 `if not cache_hit:`）：`_aux_pick("T")` → `apply_cond_t` → `_submit`（:3904）→ `_wait`（:3909）→ **搬运段**（:3935–3964）→ **写回段**（:3969–4008）→ 退出 `if` 后 D 腿（:4010 起）。

搬运段逐 ref 按推定名 `COMFY_OUT/conditioning/<base>_00001_.safetensors` 点验（:3938–3939）：

- **缺位 → `return run_generic_ab(job, recipe, lane)`（:3940–3943）**，注释明写「去拦（TK-FEAT-TE-SM-ADAPT-UNBLOCK-20261226-1）：搬运缺位统一两腿兜底」。**该 `return` 在写回段 :3969 之前，整段写回连同后续 D 腿一并退出。**
- 搬运 `copyfile` 失败 → 同样 `return run_generic_ab`（:3951–3956）。
- 仅两枚都搬运成功才落到写回段（:3969 起）。

故写回块**不是无条件位于 T 腿提交/等待之后**：它位于搬运段之后，而搬运缺位/复制失败是 `return` 式提前退出点。**没有「缓存命中时直接跳过下载/写回」的 cond_cache 侧分支**（cond_cache 命中走 :3852 整体跳过是另一条合法路径：命中时已有保温件、写回本无必要）；真正的缺位路径是**宿主侧 execution_cached**——见 §2。

`cond_cache_store`（:3576）唯一调用点在写回段（:3999）；`cond_cache_lookup` 命中侧刷新 ts 并重写索引（:3549–3550），但本笔 `hit=None`，故 lookup 不写索引——与索引 mtime 恒定自洽。

## 2. embeds 来源与宿主缓存命中的填充行为

- `EMBEDS` 常量：`split_gateway.py:301` `EMBEDS = env.embeds()` → `env.py:102-103` `os.path.join(comfy_root(), "models", "embeddings")`。运行时 `comfy_root` 由 `plugin_declaration.py:114` 的 `RUNTIME_ENV` setdefault 注入为 `C:/Work/ComfyUI-cu130/ComfyUI`，故 `EMBEDS = C:\Work\ComfyUI-cu130\ComfyUI\models\embeddings`。`GATEWAY_WORK` 同理注入 `.work/comfy-split-leg`（:115），故 `CONDCACHE_ROOT`（:3312）＝ `.work/comfy-split-leg/cache/cond_cache`。
- **填充者只有两处**，均为网关本地 `shutil.copyfile`，无任何 HTTP 下载：
  - 命中侧：缓存根 → `EMBEDS`（:3831）；
  - 未命中搬运段：`COMFY_OUT/conditioning/<推定名>` → `EMBEDS`（:3952）。
- 未命中路的源件由 T 宿主（2001）`SaveConditioning` 节点落盘至宿主共享 `output/conditioning/`（`COMFY_OUT`，`env.py:91-92`）。网关 `_submit`（:1969–1977）只 POST `/prompt`，`_wait`（:2094–2116）只轮询 `/history/<pid>`——**网关不下载任何文件**。
- **宿主缓存命中时 `SaveConditioning` 不重执行、不写盘**（ComfyUI prompt 缓存：`execution_cached` 节点跳过执行）。部署证据 §四现读：T 腿子 prompt `5cd2cdae-…` 全部 6 节点 `execution_cached`、2ms。故推定名 `_00001_` 不会由本笔写出；预清理腿（:3894–3902）只删本笔推定名、不补写。
- **现读实证**：`C:\Work\ComfyUI-cu130\ComfyUI\output\conditioning\` 仅存目标指纹的 `_00002_`（2026-12-25 17:40:43）与 `_00003_`（2026-12-26 12:31:14）两对（各 51,249,386 / 80,019,690 字节），**无 `_00001_` 枚**。部署笔提交前预清理腿已删 `_00001_`，宿主缓存命中未补写 → 搬运点验 `isfile` 必为 False → :3943 `return run_generic_ab` → 写回段零执行。`EMBEDS` 内无 `2a89b7*` 件（现读 grep 空；最新 `facade_cfp_*` 件停在 2026-12-19），佐证搬运段在第一枚即缺位退出（第一枚缺位即 return，循环不进第二枚）。

## 3. 现行实况只读核（2026-12-26 16:00–16:03）

| 项 | 现读 |
|---|---|
| 8080 监听 | `0.0.0.0:8080`，PID **94608**，`python`（`C:\ProgramData\anaconda3\python.exe`），StartTime **2026/12/26 15:39:55**——晚于代码 mtime 15:34:06，换件确认（与部署证据 §三一致） |
| `split_gateway.py` mtime | 2026-12-26 15:34:06（未提交写回归因行改动在位） |
| 索引 `entries` | **16**（`__v__=1` 包裹形，`entries` 键下 16 条）；目标指纹 `2a89b75336ee5c5e6e48dbae` **缺位** |
| 索引 mtime | **2026-12-26T12:30:29.531909**，恒定未变 |
| entries 中 ts 晚于 2026-12-26 12:30:29 的新条目 | **无**。最新 ts：`aff769867b128b4d35e8943b` 2026-12-26T06:05:59；其余 15 条 ts ≤ 2026-12-24T22:35:56（14 条 2026-12-22） |
| `cond_cache/` 目录 | 16 条 × 2 枚 `facade_cfp_*_{pos,neg}.safetensors` + `index.json`（6258 B，12:30:29）+ `index.json.bak-orig`（6479 B，2026-12-26 05:55:32，17 条）；无 2a89 / 740c 相关新文件 |
| `EMBEDS` | 无目标指纹件；最新 `facade_cfp_*` 件 2026-12-19 |
| `output/conditioning/` | 仅目标指纹 `_00002_`（12-25 17:40:43）与 `_00003_`（12-26 12:31:14）两对，无 `_00001_` |
| `condcache writeback` 落盘命中 | 仅 `.collab/` 文书（票/审计/证据/回流）命中；`logs/`、`data/*.log`、`.work/*/*.jsonl` 零命中 |

> 附加说明：`aff769867b128b4d35e8943b` ts=06:05:59 晚于 12-22 批次——其 ts 刷新只可能来自 `cond_cache_lookup` 命中侧（:3549–3550），非 `store`；这与「清盘后 store 与 sweep 均未执行」不冲突（lookup 不触发 sweep、只改 ts 并重写索引；索引文件 mtime 恒 12:30:29 说明该次 lookup 重写发生在 12:30:29 之前或该条目 ts 系清盘工具所写——本轮不深挖该条目来源，结论不依赖它）。关键点不变：**无任何 ts 晚于 12:30:29，无新条目**。

## 4. stdout 落盘面确认

8080 拉起链：看门狗 `launch_ledger`（`ledger_watchdog.py:1193`）经 `proxy_launch`（`config.json`）走 `start-proxy.bat` → `collector_proxy.py`。

- `launch_ledger`（:1208–1238）：Windows 分支 `creationflags = _CREATE_NEW_CONSOLE | _CREATE_NEW_PROCESS_GROUP`（:1229–1230），**不设 `stdout`/`stderr`**——注释明写「The titled console window is the log surface」（:1215–1218）；`logf`（`logs/collector-proxy.log`）只在 POSIX 分支设为 stdout（:1232–1234），Windows 下 `logf.close()` 随即关（:1237）。
- 同型 `launch_guarded`（:690–741）windowed 臂亦然：:722–727 只设 `CREATE_NEW_CONSOLE`，注释「the window IS the log surface now, so std goes to the new console, not to guard-*.log」（:723–725）；仅 `windowless` 臂写 `guard-<name>.log`（:707–719）。
- 故网关 `print(..., flush=True)` 的归因行（写回段 :3981/:3988/:3991、拒存 :3598、lookup 拒 :3536）只进 8080 控制台窗口，**无任何文件落盘机制**；控制台窗口关闭即失。部署证据 §六、§四已同读数。
- 捕获下一笔归因行的最小侵入两路径（**本轮未执行**）：
  1. **落盘归因行改走文件**：小补丁把写回段三行 `print` 镜像写固定日志文件（如 `GATEWAY_WORK/cache/cond_cache/writeback-attribution.log`，append + flush），换件后即可回读；侵入面仅归因行、零执行语义。归属：随修复票同批或独立可观测票。
  2. **临时手动带重定向拉起**：单杀 8080 后手工 `start-proxy.bat` 变体 / PowerShell `collector_proxy.py ... > logs/gateway-stdout.log 2>&1`（看门狗轮询到端口关闭会自拉起，故需先停看门狗或接受看门狗先行拉起——操作纪律归主理人裁量；本轮禁止执行）。
  - 备选（非最小）：`launch_ledger` Windows 臂改 `CREATE_NO_WINDOW` + 重定向 `collector-proxy.log`（同 `launch_guarded` windowless 形制 :712–719），但会丢标题窗口身份面（2026-12-06 console-title 裁定），需主理人另裁，不列为本轮推荐。

## 5. 机制裁断

- 部署那一笔索引未回写与「T 腿宿主缓存全命中」**完全自洽**：`cache_hit=False`（cond_cache 索引无 2a89）→ 进未命中段 → `_submit`/`_wait` 成功（宿主缓存全命中、2ms）→ 搬运点验 `_00001_` 缺位（预清理腿已删、缓存命中不写盘）→ **:3943 `return run_generic_ab`** → 写回段 :3969–4008 零执行 → `cond_cache_store` 零调用、索引零变化（entries/mtime/目标指纹三读数一致）。任务终态 done（D 腿 55.5s 真实执行、出 65.19s 产物）亦自洽：`run_generic_ab` 两腿兜底照常出片。
- **根因候选已定**：不是「走到但 copyfile 失败」，是「写回块未走到」——且**不是 cond_cache 命中跳过**（那条是合法路径），而是**宿主 execution_cached 与推定名搬运的耦合**：T 图在宿主侧缓存命中时，`SaveConditioning` 产物不重写，网关按推定名取件必缺位，搬运缺位 `return` 抢在写回之前。部署证据件 §六「逐枚 copy 失败或 store 拒存」二分漏此路径，故此前「需 stdout 证据才能区分」的表述可收窄：**写回段可达性问题已由代码 + 文件现读定谳；stdout 归因行现已无捕获价值**（写回段未执行时三行归因都不会打出，落盘化也无行可落）。
- 剩余未证但不阻塞定性：若宿主未命中（真实执行）时搬运仍缺位/复制失败，写回段同被 `return` 截断——同机制、不同触发面；修复面应一并覆盖（搬运失败后仍有机会从 `output/conditioning/` 既存件或 EMBEDS 既存件回填，而非直接丢写回机会）。另：写回段内逐枚 copyfile OSError / `store` 拒存两分支在本笔未触发，是否真实存在仍未证——但它们已非本笔根因。

## 6. 下一步唯一推荐动作

**开修复票（写回块与搬运缺位解耦）**——不是先做带 stdout 落盘的复跑（写回段未执行时归因行不存在，落盘复跑得不到新证据，属空转）；也不是「换指纹新图做未命中+命中双笔验证」先行（新图未命中时宿主大概率真实执行、搬运可能成功，无法复现本笔的宿主缓存命中触发面，且命中侧 cond_cache 命中本就合法跳过写回，双笔判据与本根因不对齐）。

修复票规格要点（供主理人开票，本席不代裁）：

1. **搬运缺位不再直接丢写回机会**：搬运段（:3935–3964）缺位时，先按既存件回填——`output/conditioning/` 内同 `base` 前缀的既存 `_NNNNN_` 枚（只读点验候选、禁扫盘枚举面除外——需主理人裁定枚举边界）或 `EMBEDS` 内同名既存件；回填成功即照常进写回段，缺位才 `run_generic_ab`。或：搬运缺位 `return` 前先尝试写回已搬运成功的部分（`emb_names` 非空时）。
2. **写回段调用条件解耦**：写回不再只挂在「搬运循环全程无缺位」之后；`cfp` 非空且 `emb_names` 非空即尝试写回（部分成功写部分，索引键集与配方 refs 不合时由 lookup 侧判缺降级——已是既有语义 :3818）。
3. **验收判据**：复跑同指纹 2a89 图（宿主缓存已热）→ 索引出现 2a89 条目 + `cond_cache/` 落 pos/neg 两枚 + 终态 done；再复跑一次 → cond_cache 命中侧 T 腿零提交。写回归因行落盘化（§4 路径 1）可随票同批，作可观测性补强而非前置。
4. **前置条件**：修复票开立前无需 stdout 复跑；施工前需主理人裁定「既存件回填的枚举边界」（推定 `_00001_` 单点验 vs 同前缀有限候选点验）——这是唯一未定规格点。

## 附：证据索引

- 代码：`split_gateway.py:301, 3312, 3527–3551, 3576–3631, 3761–4010`（搬运缺位 :3940–3943、搬运复制失败 :3951–3956、写回段 :3969–4008、store 唯一调用 :3999）；`env.py:66–76, 91–110`；`plugin_declaration.py:113–119`；`ledger_watchdog.py:690–741, 1193–1238`。
- 现读：8080 PID 94608 @15:39:55；代码 mtime 15:34:06；索引 16 条 @12:30:29、目标缺位、最新 ts 06:05:59；`output/conditioning/` 仅 `_00002_`/`_00003_` 两对；`EMBEDS` 无目标件。
- 既有文书：`.collab/evidence/CONDCACHE-WRITEBACK-DEPLOY-VERIFY-20261226.md`（§四 T 腿 execution_cached 全命中 2ms、§六 二分表述被本报告修正）；`.collab/evidence/CONDCACHE-WRITEBACK-MISSING-INVEST-20261226.md`。
