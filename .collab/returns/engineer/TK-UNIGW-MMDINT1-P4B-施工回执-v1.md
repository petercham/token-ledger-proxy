# 完工回传（回流四型＝完成）TK-UNIGW-MMDINT-20261214-1 快刀〔P4B-CONTRACT-ROLL〕申报 contract 字段 v0→v1 单行滚＋parity P1 随钉

## 回流头

- 票 ID：TK-UNIGW-MMDINT-20261214-1（快刀〔P4B-CONTRACT-ROLL〕＝工序④后续作）
- 席位 ID：engineer（eng-p4b）
- 实例 ID：eng-p4b（一票一新鲜实例＝P4-DECL-ROLL 旧实例 eng-p4decl 未复用＝票间串行沿册）
- 回流态：完成
- 迁移登记：归主理窗登记（本席无 ledger 写权＝不手改账本＝回流件随件呈请）
- 起笔现读：`41bd4da`（HEAD 现读＝工序④笔＝≥41bd4da 票面前置满足）
- 完工 HEAD：`d7da0d3`（commit 一枚〔TK-UNIGW-MMDINT-20261214-1〕〔P4B-CONTRACT-ROLL〕前缀在册＋Refs trailer 带足＋不 push）
- 违纪如实登记一枚＝首笔 `b8b259e` 落链时消息面混入字面 at 字符（`git commit -m @'…'@` here-string 形制缺陷＝树对象零差）＝处置＝amend 只改消息文本＝amend 前后 tree hash 恒等直证（`dd40c81662b1782a6a24961c525cb0353eba510b` 两读同值）＝重做笔消息面 `grep -c '@'` 现跑＝0＝沿 HOOK 6d8cbd4「amend 只改 subject 文本＝树对象零改＝如实登记」先例＋GS4NAME 44f9540「amend 纯消息合规」白纸在册＝原笔未 push 零外泄＝不静默

## ⓪ 租约沿用（零新签）

- 沿工序④在飞租约：hash `8ce6ebdaaf1c4286b306fa92fc757487d4cfc98a9a5d045c9db66aa0a95213f1`·path_globs＝`gateway/plugins/comfy_split/**`＋`tests/**`·countersign `architect:d9dd11e6ab8683f1`（leases.jsonl 2026-12-14T15:59:09Z 笔现读）；
- 同票续作＝零新签＝回执注明沿用（主理票面白纸）；本回执落 `.collab/returns/engineer/`＝沿本票 15:13:27Z returns 租约笔（P4DECL 先例同款）。

## ① 完成范围（写面 exact＝两枚）

### 1a. `gateway/plugins/comfy_split/plugin_declaration.json`＝contract 字段单行滚

- 附挂节首字段面值 `"contract": "backend-plugin/v0"` → `"backend-plugin/v1"` 单行滚；
- 主理裁依据照登＝申报已带 v1 专属键 gate_target/gate_serve（工序④所加）＝标 v0＝申报自相矛盾；契约 §五 白纸该字段＝插件侧自洽动作；
- 其余字节零动＝diff 面 `1+/1-` 恰一行＝JSON 解析合法性现跑 OK；
- blob `8100b05aca0946c126c62df28dd7af663dbd2077`/139 → **`eac93545888e093c2600cae3a7ffa91c187f1bfe`/139**（行数不变）。

### 1b. `tests/selftest_comfy_split_parity.py`＝P1 该枚钉随滚重编译

- PINNED 字典 `plugin_declaration.json` 钉 `8100b05a…` → `eac93545…` 单行滚＝其余 13 枚恒等钉零动（含工序④两枚新钉 `deb27886`/`8100b05a→eac93545` 中只动后者）；
- 该枚自身新值：blob `eb2c1d7ec829cd0ed1cef7258dfd00363982a3c7`/222 → **`cb0ee0c38f0e52024429a6504b719983b7a4ef1f`/222**（行数不变）。

## ② 未完范围／阻塞点

无（快刀射程全核销＝一处自洽滚）。

## ③ 验收自测读数（申报载体·结论权在 QA/主理面）

1. **改后＋commit 后现跑（两轮同读数）**＝`tests/selftest_comfy_split_parity.py` **51 passed, 0 failed exit 0**（P1 含新钉 `eac93545` 恒等绿）＋`tests/selftest_plugin_registry.py` **33 passed, 0 failed exit 0**＋`tests/selftest_consume_legs.py` **12 green, 0 red exit 0**＝三册全绿＝票面验收束读数齐；
2. **内核装载腿消费直证**＝主仓 python 现调 `plugin_registry.validate_plugin_declaration(json.load(新申报))`＝**PASS 过闸（返回有效 dict 非 drop）**·contract 面值现读 `backend-plugin/v1`·gate_target/gate_serve 两键在场＝契约 v1 申报在内核装载面合法消费直证；
3. **禁动面 blob 恒等直证**＝13 转递枚（除本刀滚枚外全部 pin 面现算）＝`env/profile/stage_timing/cond_split/split_graphs/split_rules/safety_lines`＋三 yaml＋`plugin_declaration.py deb27886`＋`keyauth 4d395226`＋`facade_keys.example.json a400b2cc`＋本体 `comfy_gateway fc033632`＝**14/14 pin 恒等 0 漂移**（含工序④解冻枚）；内核三件现算＝`plugin_registry ac287885`／`plugin_bootstrap 187e9cb`／`collector_proxy 86995707`＝票面指名禁动枚全恒等；
4. **写面 exact 两枚直证**＝`git show --stat HEAD`＝恰两文件各 `1+/1-`＝`git diff HEAD~1 HEAD --numstat` 同读数；tracked 面 commit 后干净。

## ④ 边界申报

- 写域＝租约 `8ce6ebda…` path_globs 内两枚（`gateway/plugins/comfy_split/plugin_declaration.json`＋`tests/selftest_comfy_split_parity.py`）＋本回执（returns 租约笔沿册）；
- `docs/**`、`.archive/`、`config.json*`、仓根 `tests/` 其余件、他票票体、plugin_registry/plugin_bootstrap/collector_proxy＝零写；票体四字段零改；
- 临时工作物＝`.scratch/TK-UNIGW-MMDINT-20261214-1/`（消息文件＋tree hash 登记）＝用毕已删＝仓内零残留；
- 零明文 key；除 ①违纪登记那枚 amend（纯消息面＝先例白纸合规）外零 amend／零 rebase／零 --no-verify／不 push；
- 同席多实例＝零发现（P4DECL 窗已闭＝41bd4da 在链＝本席为其后续串行刀）；
- 求助包＝零发（无授权外阻塞）；同类失败连发＝零；
- claim 登记表零引用＝投递前对账槽行不适用＝如实申报（本回执主张全部为现跑读数＋blob 现算＝无账本外状态源引用）。

（完工回传·完成型·完）
