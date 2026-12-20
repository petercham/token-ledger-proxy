# 完工回传（回流四型＝完成）TK-OPS-EXPWIDE-20261220-1（/comfy/status 外露臂开满＋ports[] 行补 engine 后端键·维护票微档）

- 席位＝engineer（工程席·一票一新鲜实例＝eng-expwide）·回流时戳＝2026-12-20（本施工笔当轮）
- 票面真源＝`.collab/tickets/TK-OPS-EXPWIDE-20261220-1-expose-wide-engine.md`（50 行·本席开工现读 `git hash-object`＝**9fd3011f1f4cdaa32f472d6f2ba85ef61d70dadb**＝票体四字段零改✓·本席零触票面）
- 租约＝主理派发白纸（hash **0fba1f70**·path_globs＝gateway/**、tests/**）＋本席写域自锁＝实写恰五枚＝`gateway/plugins/comfy_split/plugin_declaration.json`＋`gateway/plugins/comfy_split/comfy_gateway.py`＋`tests/selftest_termdom_rename.py`＋`tests/selftest_comfy_split_parity.py`＋`tests/selftest_qryledger.py`＝租约面内零越界（`git diff --name-only` 现跑＝恰此五枚✓）＋本回执＋`.scratch/TK-OPS-EXPWIDE-20261220-1/` 临时工作物（席位守则落位）
- 起笔现读＝HEAD `4372e3e`（＝票 ANCHOR）·开工轮 `git status --porcelain`＝零业务面改动＝清洁窗✓（仅票链 untracked 三枚＋一 .miora 杂物＝与判据无关如实注）
- claim 登记表零引用＝投递前对账槽行不适用（本回执工件零引用 claim 登记表实例件内主张＝沿 TASKERR/QRYLEDGER 先例形制）
- 零 commit／零 push／零入链＝归主理收口；state-transition 账零触✓
- 解释器口径＝基座 anaconda（`C:/ProgramData/Anaconda3/python.exe`·aiohttp 3.8.5 在岗）＝termdom 册头白纸「解释器口径＝基座 anaconda＝邻面回归同口径」；workbuddy 缺省 python 无 aiohttp＝ModuleNotFoundError 一发即切＝零绕行

## 一、先验红读数（改码前定版跑·回执义务项·日志件在 `.scratch/TK-OPS-EXPWIDE-20261220-1/`）

- 形制甲＝T3j 断言先滚七键形制对未施工码 live 树直跑＝**224 passed, 1 failed**（唯红＝T3j＝读数 `ports=[{name,vport,role,open,upstream_up,in_flight}]` 现码六键恰证新断言红）＝`termdom-priorred-sixkeyface.log`
- 形制乙＝全断言面（T3j 七键＋新格 T3l/T3m 落册后）对未施工码（两枚载荷 `git stash` 暂存态）直跑＝**224 passed, 3 failed**（红格＝T3j／T3l／T3m＝全部＝候改码面＝真先验红）＝`termdom-priorred-fullassertface.log`＝stash pop 后载荷面复原✓
- 先验红沿 G4PRIORRED／EXPVIZ 刀一换钉先例形制＝换钉先改验红随码转绿。

## 二、载荷 diff 摘要（文件:行＋blob sha 前 8）

### 载荷①申报面白名单开满
- `gateway/plugins/comfy_split/plugin_declaration.json` :110 恰一行＝`"expose": ["comfy-A"]` → `"expose": ["comfy-A", "comfy-B", "comfy-V6"]`＝其余字节零动（工作区 CRLF 态沿 HEAD 面保持＝160 行 160 CRLF 现测✓）
- blob：HEAD `d3ef951c`（5775 B）→ 工作区 CRLF raw **`69e92ee0`**（5958 B）／LF 入库态 norm **`a7159f80`**（＝parity P1 钉值＝本册 norm 口径沿 p1_blob_pins h_norm 先例）

### 载荷②h_gateway_status 外露臂行补 engine 键
- `gateway/plugins/comfy_split/comfy_gateway.py` :6384-6411 两 hunk 共 **+8 行零删**＝①`name_model = {}` 并行字典＋对表填充两行（沿既有 name_port 同循环＝`isinstance(g.get("model"), str) and g["model"].strip()` 闸）②行构造处 `if nm in name_model: row["engine"] = name_model[nm]`＋三行 rev-EXPWIDE 注记（键语义＝对表身份非连接入口＝端口语义三分沿 ADR-EXPVIZ；model 缺位＝该键缺位＝缺位不猜）
- 零新函数零新腿零其余码面动；码面零端口数字字面沿律（八行新码零数字字面）✓
- blob：HEAD `65aa0224`（7127 行/374841 B）→ **`e22e590f60e18b3503f598504beb59a34ddac81b`**（7135 行/375378 B）
- **换行态如实登记**：Edit 写入中间态曾将本件整文件转 CRLF（raw 漂至 `6557921f`≠钉面）＝本席当轮察觉后复位 LF 单态＝终面 raw==norm==**`e22e590f`**（HEAD 旧面系 LF 单态「LF 单态双态恒等」沿册注）＝双态并收律不破

### 随修钉三枚
- `tests/selftest_termdom_rename.py`：
  - T3j（:343 段）六键恰集滚七键恰集＝{"name","vport","role","engine","open","upstream_up","in_flight"}＋engine 值对表断言（＝同 name 命中申报 `guard_entries[].model`）；夹具 `decl_exp["status_exposure"]` 保持 `["comfy-A","comfy-nope"]` 形制零动（降格臂语义零动）；T3g 缺省态零 vport 身份断言零动✓
  - G-V4 `h_gateway_status` 哈希钉（:3465 段）滚新值＝本册自带 `_hl.sha256(_vq_abody(lines_gw,"h_gateway_status"))` 现算＝`3b8b7a481d53`→**`b7fd4099aa65`**（rev-EXPWIDE 随修注一行在册＝其余八枚零触恒等）
  - 新格 T3l（§F-1/F-2/F-3）＝真件装载臂＝真申报面直指 `pdecl.DECLARATION_PATH` 装载后 `/comfy/status` 出包 `ports[]` 恰三行（comfy-A/B/V6 全名在册）＋逐行七键＋engine 逐行＝申报 model 面值对表；finally 沿 `_pd_path_prev` 先例恢复现场✓
  - 新格 T3m（§F-3 后半）＝engine 缺位夹具（comfy-A 条目 `model` 置 None＝形状律「应缺位 None 或非空字符串」允许）＝该行 engine 键缺位＝缺位不猜＋其余六键照在＋comfy-B 行 engine 照出
- `tests/selftest_comfy_split_parity.py`：P1 `plugin_declaration.json` 钉 `d3ef951c`→**`a7159f80`**（LF 现算＝现读文件字节→norm 口径现算入注；raw CRLF `69e92ee0` 随注沿双态并收先例）＋P1 `comfy_gateway.py` 钉 `65aa0224`→**`e22e590f`**（P1＝逐枚 blob 恒等格＝本票点名写面两枚皆合法改码滚钉＝rev-EXPWIDE 随修注各一行）
- `tests/selftest_qryledger.py` F-6c（:333-350 段）：ANCHOR 历史自证臂语义零动（anchor 面期望 `d3ef951c` 保持＝ANCHOR＝`169619b` 链上旧值）＝work 面期望滚新值 norm `a7159f80`（raw 兜臂 `69e92ee0`）＝rev-EXPWIDE 注随修口径一行＝格名同步改 roll-consistent（原 zero-roll 名不再符实）

## 三、各册复跑读数（载荷＋随修钉终态·日志件在 .scratch 同盒）

| 册 | 读数 |
|---|---|
| **selftest_termdom_rename**（主钉册） | **227 passed, 0 failed**（exit 0＝225 旧格＋T3l/T3m 两新格＝G-V4 随修后恒等面全绿含 T3a-T3f 段哈希/键集臂随跑＝§F-4 兑现） |
| **selftest_comfy_split_parity** | **55 passed, 0 failed**（P0/P1/P2/P3 全格＝两枚滚钉命中） |
| **selftest_qryledger** | **15/15 PASS**（F-6c 随修后绿＝F-6d comfy_split 目录闭集对 ANCHOR 零变✓＝零新文件） |
| selftest_taskerr | 18 passed, 0 failed |
| selftest_p5gate_samecard | 25 passed, 0 failed |
| selftest_registry_consume | 52 passed, 0 failed |
| selftest_switchctrl | 23 passed, 0 failed |
| （另跑邻面保险）selftest_plugin_registry | 53 passed, 0 failed（G-C2 内核 validate＋插件 check_shape 对真件申报同 PASS＝expose 三枚形状闸零触✓） |

派发册内「若某册断言绑死 expose 单枚面值」情形＝未遇：p5gate/registry_consume/switchctrl/taskerr 四册皆真件副本改自身夹具节（samecard_gate/split_switch），expose 面值零绑定＝全绿如实。

## 四、§F 测项逐格自证

- **F-1 ✓** 申报面 expose 三枚全名在册＝真件直读（T3l 前半＝装载面 name 序＝["comfy-A","comfy-B","comfy-V6"]）
- **F-2 ✓** 真件装载后 `/comfy/status` `ports[]` 恰三行＋行键七键恰集（T3l）；先验红面六键读数在册（§一形制乙 T3l 红发）
- **F-3 ✓** engine 值＝申报 `model` 面值逐行等值（T3l 逐行对表断言）；缺 model 夹具＝该键缺位（T3m＝model None 行 engine 键缺位＋六键照在＋邻行不受染）
- **F-4 ✓** segments/顶层键面零变＝T3a-T3f 族随跑全绿（227/0 内）＋V-e5 键集恒等格在锚夹具面（去 status_exposure 节缺省态）键集零变绿＝载荷面 `ports` 只在白名单臂内出＝顶层三标量/segments/last_good/registry 零触
- **F-5 ✓** 缺省态夹具（去 status_exposure 节）＝`ports` 整键不出现沿制零回归＝T3d/T3g 零动全绿
- **F-6 ✓** parity P1／termdom G-V4 滚钉后全册复跑零红（55/0＋227/0）

## 五、遗留如实

1. APIDOC 随滚＝票 §裁定-4 白纸「登记级候排另笔（誊录债不扩本票）」＝本席零触 APIDOC。
2. 现网现效＝申报热读臂（`profile_refresh_middleware`→`_declaration_refresh` mtime 守卫）在岗＝申报热改随下一读面生效零重启（EXPVIZ §五-4 兑现面在册）；engine 键＝码面改动＝8080 门面进程候主理换码窗装载即效＝本落盘窗非现效（沿 TASKERR/QRYLEDGER「只落盘不现效＝换码装载候现效」口径）。
3. `#6` 帖 `7880369555` §三-1 对外承诺两半（白名单开满＋engine 键）＝本票落盘兑现；帖面口径复核归主理对外面。
4. 仓根无 `skills/sop/scripts/` 实体（现读）＝脚本调用点归主理面＝本席零手改账本✓。
5. `.scratch/TK-OPS-EXPWIDE-20261220-1/` 十一枚日志件＝候收口窗清理（临时工作物守则）。
