# CONDCACHE-WRITEBACK 部署换件＋真机判据证据件（2026-12-26）

> 部署席自包含单元：单杀 8080 换件（加载写回归因行代码）＋票 §③-5 真机判据实跑。
> 结论：**第一笔未命中路执行成功但索引未回写（2a89 仍缺位）→第二笔按纪律停手未提交。**
> 归因行结论三选一：**stdout 不可回读**（`condcache writeback` 痕迹落盘面零命中；OSError 类型未定谳、写回未恢复）。

## 一、基线（2026-12-26 15:39 现读）

| 项 | 读数 |
|---|---|
| `git status --short` tracked 脏面 | 3 枚 M：`gateway/plugins/comfy_split/split_gateway.py`、`tests/selftest_comfy_split_parity.py`、`tests/selftest_termdom_rename.py`；未跟踪含 `tests/selftest_condcache_writeback.py`（与任务描述一致） |
| `split_gateway.py` mtime | 2026-12-26 15:34:06 |
| 8080 LISTENING PID | 92604，启动 2026-12-26 10:44:48（早于代码 mtime＝跑旧代码，换件必要） |
| 1101 / 2001 / 3001 LISTENING PID | 22464（12-25 15:56:27）/ 75644（12-24 19:59:08）/ 61892（12-22 23:59:47） |
| 提交图 sha256 | `1d7d457413d99b07e5174819b22fa81f0956aa346aa01531d1663e0f06e06f0f`（match=True，提交前复核） |
| 索引基线 | `.work/comfy-split-leg/cache/cond_cache/index.json` entries=16，mtime 12:30:29，2a89 缺位 |
| 直通 key | 来源 `data/direct-keys.json`（平铺 `{<raw key>: <label>}`，key 为 JSON 键），按 sha256 前 8 位指纹 `514c6a7e` 进程内解析命中恰 1 枚；**明文值全程未打印、未落盘、未写脚本文件**（驱动脚本只存指纹常量） |

## 二、清盘前置（换件前）

```
GATEWAY_WORK=<仓根>/.work/comfy-split-leg python gateway/plugins/comfy_split/condcache_purge_tool.py --fp 2a89b75336ee5c5e6e48dbae
[condcache-purge] --fp 按指纹点删模式 fp=2a89b75336ee5c5e6e48dbae（不连带毒清单）
[condcache-purge] --fp 指纹不在 index＝零命中，零删面 fp=2a89b75336ee5c5e6e48dbae
exit=2
```

命中 0 属预期（现索引 2a89 已缺位）→ **跳过 `--apply`**，已是未命中态。只动 cond_cache，未触 ditout/reflatent。

## 三、单杀换件

- `cmd //c "taskkill /PID 92604 /F"` → 成功终止 PID 92604（kill_exit=0）；3 秒后 8080 下线，三宿主仍 LISTENING、PID 未变。
- 轮询首查（≤3s）恢复：8080 LISTENING **PID 94608**，启动 **2026-12-26 15:39:55**，晚于代码 mtime 15:34:06 → 换件确认。
- 看门狗自动拉起；宿主（1101/2001/3001）、看门狗、basalt.exe 零触；零 `/free`。

## 四、第一笔：未命中路（prompt_id `740c688894f04707bc6c2affa7baaf15`）

提交经 `POST /comfy/prompt`（`X-Api-Key` 直通头，key 进程内解析），HTTP **200**，prompt_id 上列。
（注：驱动首版误用 `/prompt` 返 404 未受理，修正端点后为同一笔的首次有效提交；轮询首版未带鉴权误判超时，终态以带 key 复查 `/comfy/history/<id>` 为准——任务未重提交。）

- **终态**：8080 history `status_str=success, completed=true`，`close.outcome=done` ✓
- **产物**：节点 35 → `audio/audio_minimax_music3_00010.flac`（落 `C:\Work\ComfyUI-cu130\ComfyUI\output\audio\`），ffprobe `duration=65.190023, size=7360947`，**> 0 ✓**
- **腿序列**（三宿主 history 新增条目按时间戳与图归属）：
  - **T 腿 → 2001**：子 prompt `5cd2cdae-a2ec-4ef2-9c20-80346f65c7b6`，图＝7 CLIPLoader / 13 MiniMaxMusic3TextEncode / 10 ConditioningZeroOut / 9101,9102 SaveConditioning / 9121 SaveScalarProbe；`execution_cached` **全部 6 节点**，execution_success 仅 2ms（**2001 宿主侧 prompt 缓存全命中，非真实执行**）；9121 回传 `scalar [31.28]`。
  - **D 腿 → 1101**：子 prompt `6f5f3709-977a-4fb0-a1ed-0ddd346d984a`，图含 9 KSampler（seed=0, steps=30, cfg=1.7）/ 15 EmptyMiniMaxMusic3LatentAudio（seconds←[13,1]）；`execution_cached` 空集、55.5s **真实执行**；9001 落 `facade_740c688894f0_ab_00001_.latent`（本笔上游前缀）。
  - **B 腿 → 3001**：子 prompt `e8f6862b-cdda-4a5c-8f9e-b8b2b0660e30`，图含 8 VAELoader / 12 VAEDecodeAudio / 35 SaveAudio；真实执行，出 00010 产物。
  - 任务描述期望"T 腿真实执行"未兑现：T 腿为宿主侧缓存收敛（与前案命中侧 0b962a09 同形），非本笔缺陷——T 腿执行与否不影响写回段触发（写回在搬运段之后、`cfp` 非空时执行，见 §六代码面）。
- **索引回写**：提交前后复读——entries 恒 **16**、mtime 恒 **12:30:29**、2a89 恒缺位；`cond_cache/` 目录无 2a89 / 740c 相关新文件。**写回未恢复。**
- **归因行可读性**：`condcache writeback` 在落盘面零命中——`task-errors-2026-12-26.jsonl` grep 计数 0；`data/*.log`、`logs/*`、`.work/comfy-split-leg/*.jsonl` 无含该串文件。归因行只 print 到网关 stdout，看门狗 `CREATE_NEW_CONSOLE` 不落文件 → **stdout 不可回读，OSError 类型未定谳**（不复现也未证）。

## 五、第二笔：命中侧复跑——停手未提交

第一笔确认索引未回写 2a89 → 按任务纪律**停手**：无保温件必走未命中路，重复无意义。**第二笔零提交**。命中侧判据（T 腿零提交、legs 仅 `[["D",1101],["B",3001]]`、D 图节点 15 `seconds` 字面量 31.28、ffprobe > 0）**未实跑**，无实测值可报。

## 六、代码面佐证（只读）

写回段 `split_gateway.py:3970–4004`：`cfp` 非空时逐枚 `shutil.copyfile(EMBEDS/emb → CONDCACHE_ROOT/emb)`，失败 print `condcache writeback copy failed @<key> <keep> (<exc>)` 并续行不入 keep_map；keep_map 空 print `condcache writeback skipped: keep_map empty (cfp=...)`；`if keep_map` 才 `cond_cache_store(...)`。本笔索引未变 ⇒ 逐枚 copy 失败（归因行 stdout 不可读）或 store 拒存——**本轮无法区分**，留待带 stdout 落盘的复跑定谳。

## 七、现场复核（15:57）

- 8080 LISTENING PID 94608（15:39:55）晚于代码 mtime ✓；1101/2001/3001 PID 22464/75644/61892 未变 ✓
- 索引最终读数：entries=16、mtime 12:30:29、2a89 缺位
- 零 commit / 零 push；零重试（有效提交各一笔）；零 `/free`；宿主/看门狗/basalt 零触

## 八、取证件

`.scratch/CONDCACHE-WRITEBACK-DEPLOY-20261226/`：`run_deploy_verify.py`（key 只存指纹）、`miss-run2.log`、`miss-history.json`、`host-{1101,2001,3001}-history.json`。
