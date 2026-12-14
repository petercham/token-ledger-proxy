# 完工回传（回流四型＝完成）TK-UNIGW-MMDINT-20261214-1 工序④ 申报面两键对位滚＋parity 随钉重编译

## 回流头

- 票 ID：TK-UNIGW-MMDINT-20261214-1（工序④＝P4-DECL-ROLL）
- 席位 ID：engineer（eng-p4decl）
- 实例 ID：eng-p4decl（一票一新鲜实例＝M-B..M-E/M-F 旧实例未复用）
- 回流态：完成
- 迁移登记：4→5 归主理窗登记（本席无 ledger 写权＝不手改账本＝回流件随件呈请，沿 M-F 先例）
- 完工 HEAD：`41bd4da`（起笔现读 `ff171b9`＝链上 456d22e 为 CTKEYS 知会勘正他席笔＝非本席笔＝如实照登）
- commit：一枚＝`41bd4da`〔TK-UNIGW-MMDINT-20261214-1〕〔P4-DECL-ROLL〕前缀在册＋Refs trailer 带足＋零 amend／零 rebase／不 push

## ⓪ 租约与冲突呈报史（开工序实登）

1. 首发租约（countersign `architect:d9dd11e6ab8683f1`）＝REJECT exit 2：`tests/**` 与在飞票 TK-UNIGW-CTKEYS-20261214-1 租约目交集＋同席在飞臂（W7-BATCH-01）双触发；具名形制 `tests/selftest_comfy_split_parity.py` 先被写域子集校验拒（域行字面 `tests/**` 非 fnmatch＝形制勘正沿 76d8757 先例）；
2. 四字段求助包如实呈主理（未自裁 allow-overlap）；
3. 主理裁路线 (2)＝豁免签发落账＝租约 hash `8ce6ebdaaf1c4286b306fa92fc757487d4cfc98a9a5d045c9db66aa0a95213f1`·path_globs＝`gateway/plugins/comfy_split/**`＋`tests/**`·overlap_waiver 三钉（CTKEYS 验收闭窗 0cb2ebf＋状态机 state=1 无收口座不伪造＋NEEDLE/76d8757 先例）＝本席凭在册租约开闸落码。

## ① 完成范围（写面 exact＝三枚）

### 1a. `gateway/plugins/comfy_split/plugin_declaration.json`＝两键对位滚

- business_gate 段加 `"gate_target": "http://127.0.0.1:8188"`（虚拟身份口＝裁三口径）＋`"gate_serve": "http://127.0.0.1:8189"`（服务腿实回环口＝MFLAUNCH 编译件 §一择定值）＝面值与编译件 §四逐字节对表；
- 伴随律满足＝target 在场；键序沿编译件示例（method_scope 后追加）；
- 其余字节零动＝diff 面 `3+/1-`（method_scope 行仅加尾逗号）＝LF 保持零行尾漂移；
- 沿滚更制报新值：blob `aebab42d0190c1ffc11507f5844506a6c429b6f5`/137 → **`8100b05aca0946c126c62df28dd7af663dbd2077`/139**；
- `contract` 字段保持 `backend-plugin/v0` 零滚＝契约 v1＝向后兼容超集（契约 §五 :79 白纸「v0 形制申报继续合法·零滚更义务」＝本票射程＝两键滚＝契约版本字段滚不在单上＝零扩面如实呈；若主理判 v1 标应滚＝随节点4 呈裁）。

### 1b. `gateway/plugins/comfy_split/plugin_declaration.py`＝**解冻随滚登记**（:92 闸判定＝现读直证）

- **判定＝会整拒**：该闸 `set(bg) != {"route_prefixes","method_scope"}` 严格等式＝带两键申报即入 errors＝`load_declaration` 形状失配臂＝整拒降格（last-good 保旧＋drifts 归因＋事件行入账）＝两键在场申报在插件侧装载面必被拒＝**此即插件席票射程所在**；
- 处置＝按票面口径同步滚该行为四键闭集对齐契约 v1：新增模块常量 `BG_KEYS_CLOSED`（四枚 frozenset＝与内核主钉 `plugin_registry.BG_KEYS_CLOSED` ac287885 同势同名）＋判式滚 `set(bg) - BG_KEYS_CLOSED`＋两可选键在场非空辅钉（`_nonempty_str` 级）；
- 自限律保持＝本装载器「只查字符串等同＋非空＋闭集形状」白纸自限（件内 :7-13 头注）＝URL scheme 形状闸与伴随律主钉归内核装载腿（plugin_registry :77 `_url_face`＋:129 伴随臂）＝插件侧零扩面不复写 URL/伴随判据（判定权双证：内核 X1-X6 册在岗＋插件侧只闭集＋非空）；
- 解冻登记：blob `9dba5a815c39c16e55b440d14b6d403abe8ac648`/434 → **`deb2788648c3f35765b1855e6a726ecfe4edd399`/445**（diff 面 15+/4-＝全居 business_gate 段＋常量段＝其余节零触）。

### 1c. `tests/selftest_comfy_split_parity.py`＝P1 钉随新 blob 重编译

- 两枚钉滚：`plugin_declaration.py` 钉 → `deb27886…`、`plugin_declaration.json` 钉 → `8100b05a…`（PINNED 字典两行＝其余 13 枚恒等钉零动＝沿滚更制先例）；
- 该枚自身新值：blob `eb2c1d7ec829cd0ed1cef7258dfd00363982a3c7`/222。

## ② 未完范围／阻塞点

无（工序④射程全核销）。登记级两呈＝
1. `contract` 字段面值滚否呈裁（见 1a 末段）＝本席按单零扩面；
2. 运行态 config.json 侧 `backend_plugins` 键注册（申报入内核装载链的运行态滚键）归主理射程＝本席只落申报面文件＝运行态零触＝如实呈。

## ③ 验收自测读数（申报载体·结论权在 QA/主理面）

1. **基线现跑（改前）**＝parity 51/51＋plugreg 33/33＋consume 12/12 全绿＝起点全绿直证；
2. **新形制下现跑（改后＋commit 后各一轮＝两轮同读数）**＝`tests/selftest_comfy_split_parity.py` **51 passed, 0 failed exit 0**（P0 15 枚闭集＋P1 blob 恒等 15/15 含两枚新钉）＋`tests/selftest_plugin_registry.py` **33 passed, 0 failed exit 0**＋`tests/selftest_consume_legs.py` **12 green, 0 red exit 0**＝内核守卫册零破；
3. **消费直证格（内核装载腿现读该申报文件）**＝主仓 python 直调 `plugin_registry.validate_plugin_declaration(json.load(申报文件))`＝**PASS 过闸（非 drop）**；读数＝`gate_target: http://127.0.0.1:8188`／`gate_serve: http://127.0.0.1:8189`／四键在场 `{gate_serve, gate_target, method_scope, route_prefixes}`；S-2 三级链首臂派生直证＝`gate_serve 在场→target＝http://127.0.0.1:8189`（纯函数面＝零起服务零端口触碰）；
4. **插件侧闸随滚直证**＝GPY（`C:\Work\ComfyUI-cu130\python\python.exe`）现读新申报经新 `check_shape`＝**errors 空（过闸）**＝:92 解冻生效直证；py_compile 编译面 OK；
5. **禁动面 blob 恒等直证（16 枚现算）**＝13 枚未滚转递件（含本体 `fc033632`/comfy_gateway）＋内核两件 `plugin_registry ac287885`/`plugin_bootstrap 187e9cb`＋`collector_proxy 86995707`＝全 OK 零漂移；`config.json*`/`docs/**`/C2 仓零写。

## ④ 边界申报

- 写域＝租约 `8ce6ebda…` path_globs 内三枚代码件＋本回执（`.collab/returns/engineer/` 沿本票在飞租约笔 15:13:27Z）；`docs/**`、`config.json*`、C2 仓（comfy-split-gateway）、仓根 `tests/` 其余件、他票票体＝零写；
- 票体四字段零改；票面目标/规格/验收/边界未触；
- 临时工作物＝`.scratch/TK-UNIGW-MMDINT-20261214-1/`（编译校验 cfile）＝用毕已删＝仓内零残留；
- 零明文 key（两键＝回环 URL 面值＝非 key）；零 amend／零 rebase／零 --no-verify／不 push；
- 同席多实例＝零发现（本席开工前 CTKEYS 窗已闭＝主理白纸 0cb2ebf＝豁免笔三钉在册＝非并发写者）；
- 求助包一发（租约冲突＝已裁已闭）；同类失败连发＝零；
- claim 登记表零引用＝投递前对账槽行不适用＝如实申报（本回执主张全部为现跑读数＋blob 现算＝无账本外状态源引用）。

（完工回传·完成型·完）
