# TK-METEREXIT-SYM-20261212-1 工程席施工回执（eng-metersym1）

- 席位＝eng-metersym1（工程席·执行权）｜开工现读＝HEAD `06d0be7`（git log 当轮现拉坐实）
- 票＝`.collab/tickets/TK-METEREXIT-SYM-20261212-1-metering-exit.md`（转正现钉 sha256[:16]＝`36a2187296aa74d7` 当轮现算对钉 ✓·含随修注①＝写集三枚 exact＋bump rev17u→rev17v 点名）
- 设计＝`.collab/designs/TK-METEREXIT-SYM-20261212-design.md`（sha256[:16]＝`bc60b4ac6393cf55` 当轮现算对钉 ✓）
- 代码真源对钉开工现读＝`gateway/collector_proxy.py` blob `3296b7beabefd3160e25fb256c8c85686a2ed48f`／1993 行 ✓；`gateway/keyauth.py` blob `148bc0d364e32de748b620af7fcd40d0afb04aeb`／311 行 ✓（零触面）
- 开工门＝`.collab/ledger/leases.jsonl` 尾枚现读对号＝`TK-METEREXIT-SYM-20261212-1`／seat=engineer／ts 2026-12-12T17:59:20Z／hash 面值 `9057d64392d8b4cf1b1d207b74d0acb3b6f46f506dda840a1550de859011fe1f` ✓照登；seat-permissions.json 现读＝`.collab/config/seat-permissions.json` 在岗（随修注①③两面皆现读已执）
- 上游件知悉＝QA 票前回执 `.collab/returns/qa/TK-METEREXIT-SYM1-prereview-receipt.md`（红0黄三已随修闭·G2/G5 登记级观察在册）；姊妹先例＝C2 仓 TK-METERPUSH-20261212-1 票＋facade_meter_exit_guard_selftest.py（游标六格断言族形制真源·只读对照）

## 施工范围（租约三枚 exact）

1. `gateway/collector_proxy.py`＝do_GET 局部径一枚＋游标/replay 读函数一枚＋config 门/体量读值＋envelope 装配＋GATEWAY_VERSION bump（:104 rev17u→rev17v）
2. `tests/selftest_meter_exit.py`＝新守卫册（G1–G6 免真机判据格）
3. `tests/selftest_proxy.py`＝仅版本针改钉段（KEYPULL 族＋keydist ③-8 两面 rev17u→rev17v 同笔）

硬禁照登＝Recorder 写段全族／行字段构造／三闭集／keyauth 全件／两既有读面／Gate／转发段／data/** 零触；seat-permissions 配置零改；账本零手写行。

## 施工节账（append-only·每节一 commit）

- [x] 节0＝回执骨架落盘（本笔）
- [ ] 节1＝collector_proxy.py 施工（端点＋游标读函数＋config 门＋envelope＋bump :104）
- [ ] 节2＝tests/selftest_proxy.py 两面对钉同笔（rev17u→rev17v 计数针随动）
- [ ] 节3＝tests/selftest_meter_exit.py 新守卫册（G1–G6）
- [ ] 节4＝守卫册自跑＋邻面回归（selftest_proxy.py 全量＋keyauth 相关册）全绿读数入账
- [ ] 节5＝零污染自证＋完工收线节（commit 链＋各钉值＋push 状态）

（回执骨架·后续节 append）
