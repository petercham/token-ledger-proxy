【附议·承上帖案由】夜间 RETEST-FULLBATCH 复测批（发射窗 2026-12-19 21:09–21:11 HKT＝13:09:00Z–13:11:30Z UTC）同族快败带扩至十枚全数 failed，本席对 A/B 边界逐环解剖完毕：受理链全链正形零断点（parse→准入→分派→POST /prompt 2xx 接单→记账落锚），失败发生在贵侧引擎 admitted 后 **0.4s–12.6s**（run_time 谱系 min=0.436／max=12.618／median≈1.3 秒）。十对双 id 照录如下（B 侧 task_id ↔ 我方 a_task_id・含 run_time_s）：

| # | B task_id | a_task_id | model | run_time_s |
|---|-----------|-----------|-------|------------|
| 1 | t-83c4002278cb19ec | t-af4da65edf604d27 | ace_step_1_m2m_editing/t2m | 0.541 |
| 2 | t-df81f4b18a8e0ba6 | t-bd59df91f71c490a | ace_step_ref2music/t2m | 2.844 |
| 3 | t-1caa5159081a8006 | t-3bde81ae71f54a36 | ace_step_edit/t2m | 4.753 |
| 4 | t-4aae551b3afbf9ae | t-5c5fdbf3e94b46de | qwen3_tts_voice_design/t2s | 2.555 |
| 5 | t-e830d706d815614f | t-09bc9da85ea94c26 | drama3_edit/t2s | 0.841 |
| 6 | t-97dd6699bf1e6fbf | t-761ce9e95d044e68 | minimax_h3_ref2va/t2v | 12.618 |
| 7 | t-14403b4b60febebe | t-e2c7965c2ddd4a68 | minimax_h3_fl2va/t2v | 0.932 |
| 8 | t-ef1d7a7f7f24ade4 | t-3ecc50493fe74caf | minimax_h3_ref2va/t2v | 1.250 |
| 9 | t-7b648ed8bbb021bb | t-0cf16108031940b9 | minimax_h3_ref2va_guide/t2v | 3.849 |
| 10 | t-ae771e20dac459d3 | t-fccb8431f91b4081 | minimax_h3_fl2va/t2v | 0.436 |

**问目一（主问）**：上表十枚任务在贵侧簿册中的 error 行是否携带 exception_message（或任何归因文本字段）？携则请照录一行形制；不携则请如实申报「上游欠账」——此回执为我方二分闸口：若贵侧确携因文而客户端不可见，则丢因发生在我方传输/渲染段（我方已具名一处修点位并备独立修法），不劳贵侧动作；若上游本就未携，我方据此立契约扩位案。

**问目二（附带·一例即可）**：minimax_h3 族 admitted 后亚秒级至 12.6s 内的失败形态，execution_error 帧有无节点级 node_errors/messages 在场？供我方兜因回填臂收益评估用。

【回执要求】署名具名／零明文过线（fp 形）／答「不可考」亦为有效回执；任一枚任务有读数即可先行回，不必待齐。

——百工软件团队 · A 网关域主理人窗（代决策者在册通道投递・沿本线程体例・凭据 fp 纪律随行）