# 完工判词 · TK-OPS-EXTENUM-20261220-1（产出物透传律落地·枚举腿整机退场·微档）

- 席位＝QA（qa-extenum）·节点4 独立验收·判词成物＝本件（哈希随 git 链）
- 验收基线三件现读＝票 `.collab/tickets/TK-OPS-EXTENUM-20261220-1-artifact-passthru.md`＋裁定件 `.collab/architect/ADR-EXTENUM-产出物透传律裁定-20261220.md`（G-F1..F7）＋回执 `.collab/returns/engineer/RTN-TK-OPS-EXTENUM-20261220-1-v1.md`
- 解释器基座＝C:/ProgramData/Anaconda3/python.exe（py3.11.5）·全部读数＝本席现跑现读现算（禁凭回执）
- 现场码面＝git diff HEAD 三枚 modified（comfy_gateway.py／selftest_comfy_split_parity.py／selftest_termdom_rename.py）＋新册 untracked selftest_extenum_passthru.py
- 载荷 blob 独立现算＝`git hash-object` 工作面（LF 单态）`397151ef1d6528466aa23b9888b0ab26a27ff862` ✓＝parity P1 新钉值＝回执 §五自证闭合；起点 `git show HEAD:...` = `487334dcd6cdac4e95cd0ad7e9fd75709fddc5e0` ✓；raw CRLF 态 = `032f7e264c4b31b00487b7d2d6d8e93238b2ee6e` ✓＝回执双读收口对表恒等

## 结论：**通过**（六面全绿·瑕疵一枚不阻塞·观察四枚随登）

---

## 一、透传律硬判（grep 机判·本席独立复跑）

生产码面（gateway/**）＋全仓检索现读：

| 字面/名 | 生产码面命中 | 全仓命中面 | 判定 |
|---|---|---|---|
| 七枚 ext 元组 `(".mp4", ".png", ...)` | 0 | 仅新册自判串（:191） | 退场 ✓ |
| `_pick_output` 名 | 0 | 仅新册自判串＋parity 随修注（:465） | 整机退场不留双形 ✓ |
| `_newest` 定义/调用 | 0 | 仅新册自判正则串 | 清算退场 ✓ |
| `"92": {"videos"` 重打包字面 | 0 | 仅新册夹具（深恒等对拍面） | 退场 ✓ |
| `"abspath"` 键字面 | 0 | 仅新册自判串/夹具断言 | 退场（网关不合成宿主没报的对象）✓ |
| 旧文案 `no video` 族 | 0 | — | 中性化文案在位 ✓ |
| 七枚扩展名单枚字面（.mp4/.png/.jpg/.webp/.gif/.wav/.mp3/.flac） | **全零**（本席逐枚现算＝生产码面 0/0/0/0/0/0/0/0） | — | V 区段＋全域零宿主类型面值 ✓ |
| `H3_SAVE_VIDEO_NODE = "92"` | 在位（gateway/ 面 4 处引用＝定义＋V 收腿判定×2） | — | 构造面键在岗 ✓ |

构造事实同源独立现读：`split_graphs.py` `CACHE_NODE = "9001"`（:51）／`DECODE_SIDE` 含 92（:53）／`build_b` keep 集含 92/950（:147）＝`H3_SAVE_VIDEO_NODE="92"` 居 SPLIT_MARKERS/DV_STRIP 常量区＝网关构造面注入/保留事实＝合法最小选择器判据（选择输入只来自构造面）成立 ✓。

## 二、G-F 逐格（独立复跑＋断言源码直读）

- **G-F1 整包透传三枚直证**＝新册复跑 **32 passed / 0 failed**（本席现场复跑逐条 PASS 直读）。断言源码直读核验夹具真实性：F1a＝flac 实产形（95/audios＋92/videos 混排）→`_deep_eq(job.outputs, face)` JSON sort_keys 深恒等；F1b＝同 face webm+mp4 并存；F1c＝未知 `.qqq`＋`.txt` 多 node 多 face＋subfolder 反斜杠混排形——三枚深恒等断言均对整包逐字节对拍，非存在性弱断言 ✓。F1d str 成员原形＋`"abspath" not in` 双断言；F1e 空面三态（None/{}/outputs:{}）不 raise 循环钉 ✓。
- **G-F2 枚举退场文本机判**＝见§一表＝四枚恰零＋`_newest` defs/calls 双正则零＋旧文案零复引＝绿 ✓。
- **先验红独立复现（本席自做 stash 窗）**＝单 stash comfy_gateway.py（stash 后 `git hash-object` = `487334d…` 对表未施工码确认）→对未施工码直跑新册＝**15 passed / 17 failed**→`git stash pop` 复原→载荷 blob `397151ef…` 恒等确认。与回执 13/18 对表：红 17 枚格名与回执「设计内先验红十七枚」枚举**逐格名全等**（F1a/b/c＋F2a..f＋F4a/F4a2＋F4b2＋F5a/F5b＋F9a/b/c）；差一枚＝F6b（回执 §〇 白纸登记＝夹具侧误断非先验红，开工窗内自纠为「三键 ⊆ 出包键集」＋补 F6c）＝差值对位唯一且回执如实在册 ✓。红读数明细落 `.scratch/TK-OPS-EXTENUM-20261220-1/qa-extenum/prior-red-repro-run.txt`（＋格名对位两清单 eng-reds/qa-reds＋diff 直证唯一差行）。
- **G-F3 passthrough 族零回归**＝`run_passthrough` 函数体 sha256 本席独立现算 = `e794ec52…` 恒等 ✓＋`job.outputs = h.get("outputs", {})` 整包腿在位 ✓。
- **G-F4 V 段完成语义保全**＝diff 直读：`H3_SAVE_VIDEO_NODE not in vface` → `RuntimeError("V 段未报存视频节点面 @92 (换源直取·禁回落扫盘)")`＝锚点缺位任务级具名错、文案中性化（"92" 对位在、"video" 字样零）✓；92 面在场臂整包 verbatim＋subfolder 宿主原值 `season\2026` 不被改写（F4a/F4a2 独立绿）✓。
- **G-F5 超集律对位**＝F5a 出包 outputs 深恒等键面三层不变＋F5b flac/str 成员回面＋F5c JSON 序列化零障碍＋F6b/F6c 既有键面零变（done 态 close 一键沿 VISQUERY 超集律／未 close 恰三键）＝绿 ✓。
- **G-F6 私有键零出现**＝出包 blob `abspath`／`"type": "cache"` 零出现（F6 绿）＋码面字面零（F2d）＋「abspath 从未入对外契约口径」登记沿 ADR §四-1 白纸 ✓。
- **G-F7 现网端到端**＝回执如实登**候装载窗**（与 VIEWSTAT 修腿合窗装载互证＝ADR §七建议在册＝装载权归主理）＝本席核证承认此格为候装载项、非本票完工闸内格＝不构成退回输入 ✓。

## 三、整包语义与零触钉（diff 直读＋哈希独立现算）

- `_ab_face` 重写＝一行直取 `job.outputs = (getattr(job, "ab_entry", None) or {}).get("outputs") or {}`＝ADR §一-1 形制逐字 ✓；四调用点零触（`_ab_face(job)` 码面 5 处＝1 def＋4 调用＝对位）✓。
- V 收腿＝「链内收哪个」构造锚点判定＋「对外报什么」`job.outputs = vface` 整包 verbatim＝重打包腿/`replace("\\", "/")` 改写腿退场（全文件 subfolder 改写残留 grep 零）✓。
- 函数体哈希独立现算恒等（本席自算 vs 回执/钉值）：`_run_h3_three_leg` `911208213e7e…` ✓／`_ab_bridge_paths` `1099936c…` ✓／`_ab_save_face` `c62ce39e…` ✓／`_ab_leg_b` `05f58e6d…` ✓／`run_generic_tsplit` `d08c73e5…` ✓／`run_passthrough` `e794ec52…` ✓／`run_generic_ab` `c5e78742…` ✓（现算未入钉＝回执如实登对位）／T 段命名区段子钉 `dd7decc3…` ✓。
- 随修钉对位：parity P1 `487334dc→397151ef` 代码行新值在位、旧值仅注释史痕 ✓；termdom `_run_h3_three_leg` 四处（t16/t20/t26/t28）同笔收敛 `911208213e7e`、旧全值残留 0 ✓；G-K6 区段钉 `fe43862a→dd7decc3`、旧值残留 0 ✓＝一次改判一钉零二次滚直证。

## 四、邻册复跑（本席现场全绿）

| 册 | 回执申报 | 本席复跑 |
|---|---|---|
| selftest_extenum_passthru | 32/0 | 32 passed, 0 failed ✓ |
| selftest_comfy_split_parity | 55/0（P1 397151ef） | 55 passed, 0 failed ✓ |
| selftest_termdom_rename | 230/0 | 230 passed, 0 failed ✓ |
| selftest_registry_consume | 52/0 | 52 passed, 0 failed ✓ |
| selftest_viewstat_passthru | 11/0 | 11 passed, 0 failed ✓ |
| selftest_taskerr | 18/0 | 18 passed, 0 failed ✓ |
| selftest_qryledger | 15/15 | 15/15 PASS ✓ |
| selftest_consume_legs | 17/0 | 17 green, 0 red ✓ |
| selftest_gate_registry | 8/0 | 8 green, 0 red ✓ |
| selftest_facade_route_arm | 12/0 | 12 passed, 0 failed ✓ |
| selftest_p5gate_samecard | 25/0 | 25 passed, 0 failed ✓ |
| selftest_switchctrl | 23/0 | 23 passed, 0 failed ✓ |

## 五、写域与票面纪律

- 写域恰三枚 modified＋新册一枚 untracked＝全落租约 `gateway/**` `tests/**`（leases.jsonl 租约 hash `0ad8963e…` 对表在场）＝零越界 ✓。
- 票面四字段零触（票面现读 28 行＝原形制在位）；回执零改（本席只读）；本窗零 commit／零走账／不动票面与回执 ✓。
- 兼容自证独立确认＝键面三层不变＋值集只增不减＋A 侧通用遍历姿势在册＝超集律零滚版（INTK-0115/VISQUERY 先例形制）；码面零键面换代＝申报 contract 零触 ✓。

## 六、瑕疵（不阻塞）

1. **新册 docstring 先验红计数简写**＝册头「＝十枚红读数入」为简写枚举（F1abc/F4a/F4b/F2a..e），与回执§〇实数「设计内十七枚＋夹具侧误断一枚＝18」不同计数口径＝实际先验红明细以回执与 scratch `prior-red-run.txt` 为准（本席格名逐格对位全等＝实数面无冲突）＝登记性瑕疵，建议随装载窗勘正册头一行，不构成验收面问题。

## 七、观察（随登不处置）

1. 仓根 untracked `制定模块功能划分矩阵.miora`＝时间戳 2026-12-20 09:22 早于本票施工窗＝非本票写面＝主理收口时归属处置（观察）。
2. leases.jsonl 多票历史租约未收口（overlap_waiver 已登记＝串行闸实际零并发直证在位）＝台账收口归主理面（观察）。
3. 行为增量知会面沿回执 §四＝H3 族 A 侧改后收整包（950 音频坐标回面）＋API-DOC v5 §2.3 补注＋知会帖＝ADR §六另笔射程＝G-F7 合窗装载时一并回收（观察）。
4. G-F7 现网互证（flac 坐标回面＋/comfy/view 真 status 同帧）＝EXTENUM＋VIEWSTAT 两腿合窗一次换码＝候装载项确认在册，装载归主理＋SAFELOAD 三查沿册（承认为候装载项＝非退回输入）。

## 八、投递前对账槽行登记（claim-commitment-governance 外部契约组件 v1.3.0）

- 本判词所引主张均直接指向票面/裁定件/回执件与现场实体读数；本仓现读**未检索到 claim 登记表实例件**（find claim-register 零命中）＝**登记缺槽行例外清单一枚＝本行随件**（槽行缺位如实登记＝禁静默投递义务履行）。

——QA 席（qa-extenum）2026-12-20（节点4 完工判词＝通过·哈希链输入＝载荷 blob 397151ef／起点钉 487334dc／新册与邻册复跑读数＝本件随 git 链）
