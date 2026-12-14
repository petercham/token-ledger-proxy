# OPS-1215-CONTRACTID-RETRO — 三处一体契约钉补立票面

- 席位＝架构席（补立·2026-12-15）＝对已入场生产改动追认票面
- 覆盖笔＝2b5b441（插件侧自校验器 CONTRACT_ID 滚 v1：三处一体补第三处）
- 性质＝主理人亲笔已入场改动补立；票面署名＝架构席，供工程席对位复审＋QA 验收。

## ① 病灶

- CTKEYS 契约 v0→v1 转正时"三处一体"只滚了两钉（契约文档
  docs/backend-plugin-contract.md ＋内核校验器语义），**漏滚第三处＝插件侧
  自校验器** `plugin_declaration.py:28 CONTRACT_ID`。
- 后果＝插件侧 `check_shape` 用 CONTRACT_ID="backend-plugin/v0" 自拒 v1 申报
  走 last-good 回退（用户日志复现），内核 validate 对同件 PASS＝两侧对同申报
  判定相反＝三处一体律被破坏。

## ② 修法（2b5b441 现势）

- `plugin_declaration.py:28 CONTRACT_ID` 滚 "backend-plugin/v1"＋随码注；
  修后插件侧 check_shape PASS、内核 validate PASS＝两侧一致。

## ③ 设计缺陷认定与整改要求（架构席判词·要求工程席改）

- **缺陷 C-1（三处一体无机械钉＝连漏两次）**：契约版本一致性纯靠人工滚钉，
  本次是第二次漏（CTKEYS 转正首次漏第三处）。整改＝在守卫册（plugin_registry
  消费面或独立 selftest）加一枚**三钉一致性机检**：断言
  ①契约文档版本行、②内核 plugin_registry 装载面认的契约面值、
  ③插件侧 CONTRACT_ID 三者同源等值；任一不等＝selftest 红。落 tests/ 共写域
  走 C1。此项入本票默认射程（防再漏＝本票存在意义）。
- **缺陷 C-2（内核侧文档串面值滞后）**：`plugin_registry.py` 文件头/函数 doc
  仍写 "backend-plugin/v0"（:2/:15/:57/:91 现读），与 CONTRACT_ID 实际 v1
  不符＝纯注释面滞后、不触行为，但误导对位。整改＝工程席随下一票把内核侧
  注释面值滚 v1（零行为面）。

## ④ 验收格

- G-C1 三钉一致性机检绿（缺陷 C-1 整改后新增）：契约文档版本行＝内核认值＝
  plugin_declaration.CONTRACT_ID 三者逐字等值。
- G-C2 申报判定一致：内核 `validate_plugin_declaration` 与插件侧
  `check_shape` 对同一份 v1 申报件结果同为 PASS（现跑直证）。
- G-C3 回归：`selftest_plugin_registry.py` 全绿＋`selftest_consume_legs.py`
  全绿；parity P1 plugin_declaration.py 钉随 2b5b441 已滚
  （deb27886→12dfc578）＝现读对等。
