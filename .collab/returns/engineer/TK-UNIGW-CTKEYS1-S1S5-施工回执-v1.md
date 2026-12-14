# 回流件＝完工回传（回流四型＝完成）TK-UNIGW-CTKEYS-20261214-1 接线码段 S-1/S-2/S-4/S-5

- 席位＝工程师（eng-ctkeys-s）；日期＝2026-12-14
- 票面＝`.collab/tickets/TK-UNIGW-CTKEYS-20261214-1-contract-key-extension.md`（四键闭集＋三级链＋X1-X6/W1-W4 验收格＝落码真源照施工）
- 租约＝hash `50ada976a9501bf9c73f9544c8efbc00bb19c78a849426a11d7ab87636592f78`（path_globs＝gateway/plugin_registry.py＋gateway/plugin_bootstrap.py＋tests/**·overlap_waiver 三钉在册＝主理豁免签发笔 76d8757）
- 起笔现读基线＝ANCHOR `4f75443`（M-F 验收闭笔）；开端三册现跑零先验红＝plugreg 24/24＋consume 8/8＋parity 51/51 exit 0

## 一、分笔 hash

| 笔 | hash | 内容 |
|---|---|---|
| 施工笔 | `4fc4530ad955c200f64ec516d6aea4bd0dee204e` | 四枚写面（S-1/S-2/S-4/S-5）＝〔TK-UNIGW-CTKEYS-20261214-1〕前缀＋Refs 三钉（票号·DEC-DISP-2026-12-14-CTMF·countersign 含后缀 9525f5319e00e238）＝不 push |

（形制如实登记：首笔提交 subject 曾带 here-string 尾 `@` 字符＝当轮 amend 修正＝amend 对象＝本票自身首笔未推送提交＝非 amend 他票史笔＝commit-audit 面如实自呈。）

## 二、落码四件读数

1. **S-1 校验器**（`gateway/plugin_registry.py` 212→**253 行** blob `ac2878858cb0bc83ae5ad23bf7c4b919fcb80ed9`）＝
   - business_gate 键闭集滚四枚 `BG_KEYS_CLOSED = {route_prefixes, method_scope, gate_target, gate_serve}`＝`set(gate) - BG_KEYS_CLOSED` 非空＝该条目 drop（J-1 甲＝与插件侧 `plugin_declaration.py` :92 整拒同势）；
   - 两可选键形状闸 `_url_face()`＝strip 后非空字符串＋`^[A-Za-z][A-Za-z0-9+.\-]*://[^\s]+$` scheme 前缀＝内核零解释（零端口值域/零 host 白名单/零端口语义＝K-6 禁查词表律镜像）；
   - 伴随律＝`gate_serve` 在场且 `gate_target` 缺位＝drop 单条；
   - 全部坏形＝`validate_plugin_declaration` 返回 None（drop 单条永不 raise＝K-6 主钉同面）；
   - 零两键＝v0 形制继续过闸（向后兼容＝现势逐字节对等）。
2. **S-2 接线腿**（`gateway/plugin_bootstrap.py` 209→**234 行**）＝`bootstrap_gates` 逐申报三级链＝`gate_serve` 在场→其面值直用→缺 serve 回退 `gate_target` 面值直用→两键俱缺回退 `_config_target_face()`（本体零改＝只作回退源＝懒读单次）；接线腿零二次防御（形状合法性＝校验器唯一收口）；归因行语义零变（no usable kernel target face 一行＝首枚缺位才发＝幂等面零变）。
3. **S-4 plugreg 册加格**（`tests/selftest_plugin_registry.py` 243→**315 行**）＝X1 两键在场过闸／X2 仅 gate_target 过闸／X3 坏形三臂（int＋空串纯空白＋gate_serve 坏形）drop／X4 孤立 gate_serve drop（伴随律）／X5 零两键 v0 形制过闸／X6 集外未知键 drop（J-1 甲）＋X 系整批装载面永不 raise＋邻居存活格＝**24→33 格 exit 0**；夹具 URL 走 scheme-only 域零端口字面（G5 口径）。
4. **S-5 consume 册加格**（`tests/selftest_consume_legs.py` 489→**618 行**）＝W1 两键在场→target==gate_serve 面值／W2 仅 gate_target→target==gate_target 面值／W3 两键俱缺→target==upstream 逐字节恒等（现网对等硬钉＝C1 夹具零两键保持＝两键臂与零键臂并存不红）／W4 三臂坏形（孤立 serve＋空白 target＋int serve）→装载器 drop→接线零注册＋drop 归因行在场＝**8→12 格 exit 0**；`_decl()` 加 `gate_extra` 夹具臂。
   - **C8 零回改钉随修**＝plugin_registry 钉 `324e91c5/212`→`ac287885/253` 随本票载荷滚更（合法改码非弱化＝形制沿 OBSFIX/NEEDLE 随修先例在册）＝其余四枚禁动面照钉零触。

## 三、验收束现跑读数（全绿）

| 格 | 读数 |
|---|---|
| G1 两守卫册 | plugreg **33 passed 0 failed exit 0**（24 原格＋X 系 9 新格）／consume **12 checks 12 green 0 red exit 0**（8 原格＋W 系 4 新格） |
| parity | `selftest_comfy_split_parity.py` **51 passed 0 failed exit 0** |
| G4 现网对等 | `selftest_proxy.py` **94/94 PASS**＋W3 逐字节恒等格＝现网 config（upstream=8787 单源＋business_gate 零两键）三级链末臂对等直证；引擎模式 guard_services 面零触 |
| 跨册防红 | llm_probe 6/6＋gate_registry 8/8＋bzone_hooks 7/7 全 exit 0（plugin_bootstrap 常量面/词表纯度/import 纯度钉零撞） |
| G2 写面 | 施工笔 diff 恰四枚＝`gateway/plugin_registry.py`·`gateway/plugin_bootstrap.py`·`tests/selftest_plugin_registry.py`·`tests/selftest_consume_legs.py`（`git diff --name-only 4f75443..HEAD` 另现 `.collab/decisions/DECISIONS.md`＝主理登记笔 76d8757/001c002 面＝非本席写＝如实归位呈报） |
| G3 禁动面 | 五枚 blob＋行数恒等现跑＝gate_registry `bdf90652`/567＋collector_proxy `86995707`/2651（rev17z）＋hook_registry `d66a46bd`/111＋plugin_declaration.py `9dba5a81`/434＋plugin_declaration.json `aebab42d`/137 零漂移 |
| G5 端口字面 | 码面两文件 `git diff` 新增行 grep 四位以上数字字面＝**零命中**（豁免集空） |
| G6 转递面 | `git diff -- gateway/plugins/ config.json config.json.example` 空 |
| 零明文 key | 两码面＋两册 diff 新增行 api_key/token/secret/password 字样零命中 |
| 版本针 | J-3 落值不 bump＝rev17z 零触（collector_proxy 零行变直证） |

## 四、悬置与呈报（不归本席射程·如实登记）

1. M-F 呈报「8080 relay 须携 key」条居 collector_proxy 射程＝本刀零触不扩面＝登记在册候主理排程；
2. 现网 config `backend_plugins[0]` 仍 v0 形制（`contract` 附挂＝backend-plugin/v0＋business_gate 零两键）＝申报面两键滚＋config 运行态滚键＝插件席票＋主理两半窗（票 §④ 条 6 白纸）＝本票零触直证；
3. 现读 `guard_services` 六枚 vs MMDINT 开端七枚差一笔＝票面开端已归位登记不属本票射程＝照旧呈差不重复追；
4. claim 登记表零引用＝投递前对账槽行不适用＝如实申报（票面 §一/§五 两处白纸同款）。

## 五、哈希链

- 起笔基线 blob＝plugin_registry `324e91c5…`／plugin_bootstrap `c6dad5dc…`（＝票面开端读数同值直证）
- 载荷后 blob＝plugin_registry `ac287885…`／plugin_bootstrap 现值（`git hash-object` 现算）＝C8 钉随修对表
- 施工笔＝`4fc4530ad955c200f64ec516d6aea4bd0dee204e`（父笔＝76d8757 主理租约登记笔）
- 本回流件落 `.collab/returns/engineer/`＝当票租约 path_globs 外路径＝见回执投递消息内租约面自呈

（回流件完）
