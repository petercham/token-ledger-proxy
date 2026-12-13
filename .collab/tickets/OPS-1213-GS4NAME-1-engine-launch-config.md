# OPS-1213-GS4NAME-1 维护票（薄票）：GS-4 弃权臂夹具残留退役键名 engine_launch_config 清算＋注释随动

- Status: **正式**（主理转正 2026-12-14·搬桶 tickets/ 随转正笔·候施工排刀）。
- 票型＝**维护票（微档·施工票通道·测试面）**——邻注候观升格立票（收口登记白纸「下回随册顺手清」＝本次随册兑现）。
- 起草席位／修票权席位＝architect
- **开工前自查（码面现读·起草当轮实跑）**＝`grep engine_launch_config gateway/collector_proxy.py`＝**零命中**＝码面不再读该键（rev17l `10f8a9b` 废解析腿在册＝G4PRIORRED 票 D-1 行同源）→ 测试桩键名＝**纯历史名残留**；GS-4 弃权臂语义靠「读不到→available None」仍真（码面 available 腿现读 :883 `live = _engine_live_snapshot(cfg)`＝live 源＝/metrics 实读＝启动配置键零参与）。
- 开端读数（起笔当轮现读）：ANCHOR＝`07b2d5f`（HEAD）；`tests/selftest_gateway_status.py`（blob `a665e7e2…`／**190 行**）残留三面现锚＝**:49**（stub docstring「name returned for use as e.g. engine_launch_config」）／**:154**（弃权臂桩喂 `"engine_launch_config": "missing.json"`）＋:152 注释「两源皆不可得（闸关＋启动配置读不到）」＋:158 rec 文案「no readable launch config」随动面；`tests/selftest_registry.py`（blob `453593ec…`／**210 行**）**:175** 注释「gate off; no engine_launch_config -> slots None」。
- 编号自查＝tickets＋drafts＋ledger＋全 `.collab/` grep＋`git log --all --grep`＝"OPS-1213-GS4NAME" 当轮现读**零命中**＝票号可用。
- countersign 呈报值＝族体 `sha256("OPS-1213-GS4NAME")[:16]`＝**`c871ac7e99d81d60`**；含顺位后缀现算 `sha256("OPS-1213-GS4NAME-1")[:16]`＝`f47a83376ef2e499`
- 候裁点＝一枚（清算深度＝S-1 甲/乙）＝见 §六
- 候处置完成条件＝无此类登记
- 止痛归因声明＝不适用（非缺陷票·守卫全绿在册＝G4PRIORRED 收口 GS 18/18）
- 三问可答字段＝豁免申报一行＝机制本体真源＝`收口登记-TK-DEF-20261213-G4PRIORRED.md` 邻注候观行（残留名定性＋「下回随册顺手清」）＋G4PRIORRED 票 D-1（退役链钉 `10f8a9b` rev17l）
- 三域归属＝测试面（守卫册文案/夹具形制）
- 威胁实例背书＝不适用（零行为面）；推演面一枚＝退役名在桩喂位存续＝后人误以为该键仍有消费方＝复活死腿误导（本票即封堵）
- 产品闸状态＝判定件指向＝`收口登记-TK-DEF-20261213-G4PRIORRED.md`＋`DECISIONS` rev17l 裁（engine readings come from /metrics·G4PRIORRED 票 D-1 引）
- 产品符合性确认＝零用户可见行为变化（测试文案/夹具形制·断言语义不变）
- 前端三闸输入声明＝不适用（非前端类·申报一行）

## ① 目标／② 规格（写集闭集 exact·两枚）

```
tests/selftest_gateway_status.py   ← S-1 :49 docstring 例名随动＋:152/:154/:158 弃权臂清算（深度＝候裁 S-1）
tests/selftest_registry.py         ← S-2 :175 注释随动（gate off; no engine_launch_config -> slots None → 现语义措辞）
```

- **S-1 甲（纯名清算·倾向枝）**＝:49 docstring 例名换现役形制名（如 `engine_live` 对位例或中性 `some_file.json`）；:152 注释改「两源皆不可得（闸关＋engine_live 快照缺位）」；:154 桩键 `"engine_launch_config": "missing.json"` **摘除**（码面零读＝喂缺位文件属无效夹具＝语义由「闸关＋无 engine_live 桩」天然成立）；:158 rec detail 文案随动。
- **S-1 乙（保守名替换）**＝:154 桩键保留但改中性名＋注释说明「占位历史键＝码面零读」（保留夹具形状＝改动更小；防未来码面若复活该键夹具可感＝形制争议面呈裁）。
- 条件条款登记＝若开工当轮码面 grep **重新命中**该键（理论枝＝rev17l 后无回升笔）＝语义面清算另列候裁呈报，不入本票写集。
- 两枝共同硬钉＝**断言本体零改**（`row.get("available") is None` 不动＝rec 名/detail 文案可随动）；GS 18/18 计数零变；`tests/selftest_proxy.py` 及其余册零触。

**禁动面**＝`gateway/**`（码面零触＝自查直证）／`tests/selftest_proxy.py`／`config.json*`（运行树 config.json :189 仍存该键＝**码面零读＝无害残键＝退役归运维窗笔权属用户，不入本票**＝如实登记）／`CHANGELOG.md`（测试文案面零行为变＝零 bump 义务＝空触如实登记沿 SUBLEG/SEQLEG 先例）／`docs/**`／`.collab/**`（票面枚除外）。

## ③ 验收标准（全机械可判）

- G1 `python tests/selftest_gateway_status.py` exit 0（**18/18** 计数不变）；
- G2 `python tests/selftest_registry.py` exit 0（6/6 不变）；
- G3 `git diff --name-only <ANCHOR>..HEAD`＝恰两枚 ⊆ S-1/S-2（exact）；
- G4 `grep -c engine_launch_config tests/selftest_gateway_status.py tests/selftest_registry.py`＝**0**（甲枝）或仅注释占位说明行（乙枝·随裁落定）；
- G5 `git diff <ANCHOR>..HEAD -- gateway/ config.json.example` 输出**空**（码面＋载体零触）；
- G6 回归沿册＝`selftest_proxy.py` 94/94 exit 0 一枚补跑不回退。

**灰度判据（票内声明字段）**＝测试面零行为变化免灰度（沿 G4PRIORRED 节点6 先例口径）。
**证伪条件（票级）**＝G1/G2 红或计数变＝断言被误触＝收口门回退修票；G3 越枚＝回退。

## ④ 边界约束

- 本票零代码零契约＝测试文案/夹具面；
- commit subject 前缀 `[OPS-1213-GS4NAME-1]`＋禁 @＋不 push（主理冻结）＋Refs 三钉（G4PRIORRED 收口登记 · 邻注候观行 · countersign 对钉行）。

## 五、租约＋countersign（呈报字段）

- seat=engineer；path_globs＝`tests/selftest_gateway_status.py`·`tests/selftest_registry.py`（exact 两枚）；
- deny_globs＝`gateway/**`·`config.json*`·`tests/selftest_proxy.py`·`docs/**`·`CHANGELOG.md`·`.collab/decisions/**`；
- countersign 呈报＝`c871ac7e99d81d60`（族体）／`f47a83376ef2e499`（含后缀照登）；租约候架构签注后实例化；
- 架构席本票笔写域＝`.collab/tickets/drafts/` 票面一枚＝零越界。
- claim 登记表零引用＝投递前对账槽行不适用＝如实申报。

## 六、候裁面（呈裁·本席不自拍）

1. **S-1 清算深度**＝甲（纯名清算：docstring 例名随动＋弃权臂桩键摘除＋注释/rec 文案改现语义＝夹具诚实化）／乙（保守名替换：桩键改中性名保留形状＋历史占位白纸）＝呈裁（两枝断言本体零改＝手段级＝候主理直裁）。

**不挂候裁面（点名勿呈）**＝码面零读该键＝自查直证在册（条件条款②已登记理论枝）；config.json :189 残键退役＝运维窗笔权属用户（不入测试票）；GS 断言语义不变＝非语义面清算。

（票体完）

## 主理终裁（append·2026-12-14·DEC-HOST-20261214-GS4NAME-ADJ 誊录指针）

- 清算深度＝**甲**（纯名清算·桩键摘除·夹具诚实化）＝呈拍自检＝两枝均只触 tests/ 零契约零 API＝手段级直裁；乙保守中性名替换保留一个码面不读的假键＝夹具不诚实方向驳回。条件条款（码面 grep 重新命中＝语义面另呈）保持在册。
