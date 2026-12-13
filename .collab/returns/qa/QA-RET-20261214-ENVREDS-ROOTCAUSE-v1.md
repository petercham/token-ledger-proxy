# QA 另案挖根因回执 · 两枚 G4 环境层红（GS4NAME 节点4 伴生登记之另案）

- 落位＝主理誊录（host·2026-12-14·原判词＝qa-defect-env-reds 消息在册·审计零写盘故按回执固化入册＝收口时点主理裁）
- 判据链＝审计直修双轨档三条件齐：成文判据（QA 审计发现）∧真根因钉死（E1/E2 探针闭环）∧零契约变更（只改 tests/ 夹具）⇒ 直修通道（intk 号租约 tests/ 两枚），不立缺陷票。

## 回执正文（誊录）

【两环境读数对照】本机默认 python 3.13.14（psutil 缺位）＝monitor 81/81＋observability 21/21 全绿；仓根 .venv 3.11.5（psutil 7.2.2 在岗）＝monitor 79/81＋observability 19/21 确定性红。读数不一致完全随环境分档；工程席 GS4NAME 回执全绿＝跑在无 psutil 解释器面（现场复绿直证）。五枚涉事面 54b70a7/HEAD/worktree 三处逐枚哈希恒等＝读数差与码面变更零相关。

【机理钉死（探针直证）】monitor_ext._sample() :359-365 `disk` 键＝状态机第二拍产物（首拍只存 _prev_disk 不出键，次拍才出速率键＝设计本意）。两册夹具均「不启动 SAMPLER 线程直调 _sample() 做键集差断言」：selftest_monitor :1498-1525 keysA 首拍（无 disk）/keysB 次拍（多 disk）→ =={gate,gate_at} 在岗机必红；observability T5 四连拍同理（k1−k0＝{plugin_sections,disk} 必红、T5-3 回环同理）。psutil 缺位走 :317 error 臂 disk 永不出键＝全绿。A 键集数对读补强：在岗 15 vs 缺位 10（同码同夹具）。E2 修向验证＝键集差测量前插一拍弃样暖机（或等价 prev 四字段复位）→ 在岗机四失败腿全转绿＋缺位机断言不变仍绿＝两向机械不变。

【定性】档 (a) 纯机器环境形态·守卫册自身形制缺陷（夹具未中和 Sampler 首拍暖机态与在岗机可选键族；册出生即带形制缺陷，历轮回执跑在缺位面被掩盖）。排除 (b) 册演化未随（disk 两拍系存量稳定行为·git log -S "_prev_disk" 仅 17d5e2c 纯搬迁笔早于全部内核票）；排除 (c) 码面缺陷（disk 两拍纪律＝契约合法行为·生产态 SAMPLER 常跑 disk 恒在·monitor.js 长期消费）。

【修法方向】tests/selftest_monitor.py :1494-1526 夹具段＋tests/selftest_observability_container.py sample_json/T5 夹具段＝键集差测量前各加一拍弃样暖机 _sample()（或等价复位 Sampler 四个 prev 字段）。

【流程观察（点名不立判据）】历轮 G4 回执未记解释器与 psutil 在场性＝读数可比性缺口＝后续回执口径顺带补记。

【探针清洁】两探针落 %TEMP%/qa-envreds-probe-20261214/ 跑毕已 rm 清净核验；仓零触。
