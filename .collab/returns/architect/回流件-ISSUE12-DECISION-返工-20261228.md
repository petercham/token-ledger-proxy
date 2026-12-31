# 回流件 · ISSUE12 判词/草稿返工（闭合 QA 审计三必补）

- 回流席：架构席（issue12-arch-revise），2026-12-28
- 审计报告：`.collab/audits/QA审计-ISSUE12-20261228.md`（15382 字节，sha256 `806b23b1…af1`，审计席已留痕）
- 交付物（v2 新文件，原件保留未改，零新断言）：
  - 判词 v2：`.collab/decisions/ISSUE12-DECISION-20261228-v2.md`（15006 字节，sha256 `2e589d0e4aa9d11ee2ebaa17cc6181fecb6542af10ac0d3377db2280cb9f6803`）；v1：13837 字节，sha256 `6d175803356804d1d4e055fb355be1c41c4ccd0be26012613ba956dc1f90c049`（返工后复算一致，确认未改）
  - 草稿 v2：`.collab/decisions/EXT-REPLY-20261228-ISSUE12-v2.md`（5520 字节，sha256 `d7b2e57d290dfd2683064d834ae6a7841165bfc9e8878b9d626b16a72564e90d`）；v1：5207 字节，sha256 `813cbbf8a677dd6a0d67d34306e436a069386182a0fa34f984a0f150febd0acc`（返工后复算一致，确认未改）
- 纪律：只改上述两件，零改源代码、零重启、零进程、零 commit、零 push、零写 GitHub。草稿 v2 状态头「未发，审计通过前不得发帖」维持。落盘即停，候 QA 重审。

## 必补① 判词 §2.1 grep 措辞订正

- 审计要求：改为「码面（`gateway/`＋`tests/`）grep `output_paths` 零命中；文档命中仅限 A 侧工单原件与已入链回帖/intake 转述件，C 侧从未生产该键」，保持「系 A 侧契约占位键」定性。
- 现读复核证据（本席独立 grep，未采信审计转述）：`gateway/`、`tests/` 两域 `output_paths` 零命中（Grep count 无匹配）。`.collab/` 命中文件共 12 个：`inbox/EXT-2026-12-17-C-F05ARTIFACTEVIDENCE-v1.md`、`inbox/EXT-2026-12-18-C-SIDE-PRODUCER-ISSUES-TICKET-v1.md`、`inbox/EXT-2026-12-19-CB-AUDIOARTIFACT-TICKET-v1.md`、`intake/INTK-0118-f05evidence.md`、`intake/INTK-0119-f05evidence-b.md`、`decisions/EXT-REPLY-20261225-ISSUE3-v1.md`、`outbox/EXT-REPLY-20261219-AUDIOARTIFACT-4Q-v1.md`、`outbox/EXT-REPLY-20261220-ISSUE7-REACHABILITY-v1.md`、被审两件 v1、审计报告与首轮回流件。命中面与审计要求一致，码面零命中属实，采审计措辞无硬套。
- 订正后措辞摘录（判词 v2 §2.1 第 2 条）：「**码面（`gateway/`＋`tests/`）grep `output_paths` 零命中**；文档命中仅限 A 侧工单原件与已入链回帖/intake 转述件（返工现读复核命中清单见回流件：……），C 侧从未生产该键（……）。`get_task`/`data_url` 在码面（`gateway/`＋`tests/`）亦零命中。」（§2.2「系 A 侧契约占位键」定性未动。）

## 必补② 附核实项降级（判词 §2.4 与草稿 §二同步）

- 审计要求：降级为「非 C 侧成因（键集证伪：history entry 顶层键集与 WS 帧面均无 `object` 键、码面 `get_task`/`data_url` 零命中）；实际来源不可考——A 侧 get_task 映射层系待 A 侧自证的唯一候选面，本席不作定谳」；草稿 §二同步，禁保留旧定谳句。
- 现读复核证据：`history_entry` :362–379 顶层键仅 `prompt`/`outputs`/`status`（+`close`）；WS 帧 :4864–4867 仅 `type`/`data`；`gateway/`、`tests/` grep `get_task`/`data_url` 零命中；`split_gateway.py` 内 `"object"` 键仅 :7334 审计行（admin 审计面，非 history/帧面）与 :5306–5307 `/object_info` 路由；`object="image"` 字面全仓 `.collab` 仅见被审两件 v1、审计报告与首轮回流件，F05 工单与 AUDIOARTIFACT 工单原文均无该字面（Grep 无匹配）。键集证伪属实，来源归因无证据支撑。
- 订正后措辞摘录：判词 v2 §2.4 第 2 条与草稿 v2 §二附核实项结论均为「**非 C 侧成因（键集证伪：history entry 顶层键集与 WS 帧面均无 `object` 键、码面 `get_task`/`data_url` 零命中）；实际来源不可考——A 侧 get_task 映射层系待 A 侧自证的唯一候选面，本席不作定谳**」。两处措辞一致（判词另补 F05/AUDIOARTIFACT 工单原文无 `object="image"` 字面与 A 侧码面不在本仓不可核的依据句，属证据陈述非新断言）。判词 §2.4 首行「结论：非 C 侧成因」未变。

## 必补③ 草稿 §一「两层闸」口径订正

- 审计要求：订正为「`/comfy/*` 鉴权归内核顶闸统一承载（无 key 实测均 401 先于路由）」，与判词口径对齐。
- 现读复核证据：判词 §1.1 闸面行与 §1.2 差集表「§1.1 两层 key 闸」行已载 rev-KEYGATE 后内核单一顶闸口径、表述清楚，无需订正。码面 `_build_app()` :7591–7596 注释现读属实：「rev-KEYGATE……插件侧 key 闸退役……`/comfy/*` 鉴权归内核闸统一承载」；middlewares 仅 `profile_refresh_middleware`＋`door_routing_middleware`（routing innermost），路由册 :7622–7625 属实。草稿旧措辞「`/comfy/*` 两层闸内」确与之矛盾。
- 订正后措辞摘录（草稿 v2 §一）：「两形态（独立启动／内核装载 runtime）共用同一构面，**`/comfy/*` 鉴权归内核顶闸统一承载（无 key 实测均 401 先于路由）**。」grep 复核 v2「两层闸」零命中。

## 观察项处置（4 条非必补）

- 观察①（§2.1 措辞偏窄）：并入必补①，已闭合。
- 观察②（判词验收口径 :108「（:288–290 v5/v6）」应为 v5 :290／v6 :299 行号串写）：非必补，**本轮未订正**——主理人铁律「禁止引入审计未指出的新断言；闭合措辞须与审计要求逐字对齐」，行号笔误订正非三必补所列，按指令未动，留痕在此供 QA 重审知悉。
- 观察③（1101/history `outputs` 成员含 `metadata` 超集键，「含三键」为下限口径；执行窗 `{}` 轮询与 v5 §2.3 一致）：非必补，**未动**——现有「含三键」下限表述已与审计判定无误一致，改动无谓。
- 观察④（草稿 §一两形态共用构面属实；未载 :7584–7596 闸面行号，:7622–7625 行号引用正确）：非必补，**未动**——必补③订正后闸面口径已明，补行号非必补所列。

## 未闭合项

- 无三必补外未闭合项。草稿 v2 维持「未发」；待原 QA 审计席重审通过后，主理人将与已审 PASS 的 #11/#10/#3/#6/#8 五份草稿一并外发 GitHub。观察②行号笔误按上文说明未订正，非必补。
