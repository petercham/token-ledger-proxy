# QA 节点4 独立验收判词 · TK-UNIGW-REGCONSUME-20261217-1（注册表直消费·控制面六件＋申报两笔）

- 验收席＝QA（本窗新实例＝qa4·fresh 视角·不采信工程席自读数·全部现跑）·2026-12-17
- 被验笔＝载荷 `89f07bb576bd4432f04c92d9189aeed528da4dec`（八枚）＋回执笔 `e3c4846da7b7cb62d3aa0ea88ebe2675fc44e226`（回执本件一枚）·前笔锚 `085ba41`
- 票面真源＝`.collab/tickets/TK-UNIGW-REGCONSUME-20261217-1-registry-direct-consume.md`（released·票体四字段＋租约段全读）
- 租约对钉＝`.collab/ledger/leases.jsonl` 现读直证：line 54 ts 2026-12-17T04:41:42Z engineer 臂 hash `0a30e565…` 五目 path_globs＋line 55 architect 臂 hash `a9d32967…` 对表读数件一枚＋line 56/57 `lease_amend` 两笔（HU-REGCONSUME-1 甲案扩 `plugin_declaration.py`／HU-REGCONSUME-2 甲案扩 parity 册·均 signed_by lead）＝与回执 §头逐字段恒等✓
- 裁决件＝`.collab/decisions/HR-20261217-REGISTRY-CONSUME.md`（不转存不转义裁文现读）；AC/条目真源＝`.collab/drafts/PRDDOC/产品需求书-v0.2-增补段.md` 第七节＋7.5（条目28–33＋AC-1~6/8 全文现读）
- 现场红线＝8080 生产面零触·config.json 零触·生产申报件（git-tracked plugin_declaration.json）零写·RoundAbout 真表只读零写（读前后 sha256＋mtime＋size 三项恒等自证在册）·全部夹具居系统 temp·探针落 `.scratch/TK-UNIGW-REGCONSUME-20261217-1/`
- claim 登记表引用申报＝本判词零引用 claim 登记表实例件（全部主张挂仓内现码现读＋现跑读数）＝投递前对账槽行义务不适用＝如实申报沿前票同判在册
- 状态账本如实登记：states.json 无本票条目迁移（迁移登记债沿册归主理 B2 面＝本席不碰账本）

## 总结论

**总判＝通过（收口门绿）· 实施面红 0 · 缺陷按表呈报 3 枚（两枚观察级＋一枚字面形制级·均不终裁）· 观察 4 目 · 候主理验收窗三锚（AC-1/AC-2/AC-8 活体臂）**

控制面六件实施面零红项：八册独立复跑全绿、代码纯度对租约八枚零越界、禁动面零差分、不转存/不转义两硬闸独立取证绿、黑盒探针十一臂全绿（含 fail-closed 与直通模旁路两臂）。活体三锚需 8080 换码窗＝候主理验收窗＝如实登记不假报。

## A. 逐项 AC 判定（票面③＋PRDDOC 增补段·逐项通过/不通过＋证据读数）

### AC-1 同图一致＝语义级通过（构造性）· 同 seed 产物 sha 对活体臂候主理窗
- 复跑 R2 渲染腿七臂绿（device_weights 覆盖落图/bindings 节点路径注入/defaults 四层叠加/缺位值条目 defaults 胜出/模板缓存零污染/档位 0.6 容差三臂/vram_adaptive 申报取数臂）＝本席现跑；
- R6 合并语义三臂绿＝顶层键 local 浅覆盖/models 按名合并/同名条目浅合并 `{**基,**local}`＝与 registry_face 模块头 W-1 对表照登值逐条恒等；
- 现码直读：`get_path/set_path` 严格末跳必命中已存在键（host 白纸照登）＋`build_graph` effective＝defaults∩bindings∪values 逐键 set_path 失败静默＝host log.warning 语义零变＝host loader 语义级 parity 臂在册；
- 同注册名经 `/comfy/generate` 与实例侧同名提交同 seed 产物逐字节 sha 对＝需 8080 换码窗真宿主提交＝候主理验收窗（回执 §二如实申报未完面在位，本席不强求）。

### AC-2 热改零重启（≤5s）＝进程内通过 · 8080 pid 零变活体臂候主理窗
- 复跑 R1b/R1c 绿＝注册表增名/改名→下一守卫拍回显变（dt<5s 钉）＋摘名旧名 resolve 缺位；R1d 坏形（aliases 非数组）具名拒＋last-good 保上一份合法面；R1e 申报缺位具名 `registry_path_unset`；
- QA 探针独立臂：P4a 撤申报节→403 具名＋P7 查询面整键缺位；回装下一守卫拍恢复（R5c 恒等钉绿）；
- (mtime_ns,size) 守卫＝命中一次 os.stat 零开零解析（现码 :201-277 直读＝_WEIGHTS_CACHE 四槽先例逐字）＝热改下一读拍生效＝P-2 秒级机制面构造性成立；
- 8080 pid 零变＋真注册表热改活体传导＝生产面＝候主理换码窗。

### AC-3 零镜像（不转存硬闸）＝通过（本席独立取证）
- 本席现跑票面原串 grep：`git grep -l -E '"?(workflow_template|node_id_path|bindings)"?' -- '*.yaml' '*.json' ':!…/plugin_declaration.json'` ＝**零命中（rc=1）**＝我方册面无注册数据副本；
- 补臂①：`git grep -l -i 'capabilities|aliases' -- 'data/**/*.yaml' 'data/**/*.json'` ＝零命中＝注册数据不落我方 data/；
- 补臂②：族册 `gateway_weights.yaml` grep `capabilities|aliases|bindings` ＝**0**（rc=1）＝族册不吸收注册数据（票边界白纸直证）；申报节 grep `safetensors|weights_register` ＝0（rc=1）＝申报只携路径值不携权重白名单；
- 守卫缓存＝(mtime_ns,size) 装载缓存非镜像册（三问②口径）；`git diff 085ba41..e3c4846 -- gateway_weights.yaml …` 禁动面**零差分**（本席现跑空输出）。

### AC-4 零翻译（不转义硬闸）＝通过（本席独立取证＋真表词汇抽查）
- 本席现跑 `git grep -c 'alias_map\|capability_map\|synonym' gateway/` ＝**零命中（rc=1）**；
- R3b/R3c 逐字节透传钉绿（含日文 `フィクス`＋`fxt%IMG%` 特殊字符夹具）＋R7b 同词表 AST 外文本面补臂绿＝本席复跑在列；
- **QA 真表抽查臂**（只读）：RoundAbout 真表 models.yaml 抽三枚别名（`birefnet-remove-bg`/`seedvr2-upscale`/`seedvr2-video-upscale`）经读腿回读逐字节原样✓＋能力词汇闭集七枚（text-to-image…video-to-video）面值原样零映射；
- QA 探针 P2b/P7b：非 ASCII 别名（`QA 名`/`ｑａ%`）提交面受理 200＋查询面 aliases 逐字节恒等✓。

### AC-5 整图路零回归＝码面通过 · 整图提交活体冒烟臂候主理窗
- 六册基线只增不减全部本席现跑：registry_consume 30/0（新）、termdom 67/0（路由册 16→17 相对式成立）、parity 55/0（P0 恰 16 文件＋P1 三钉滚更＋新目钉）、consume_legs 17/17、monitor 92/92、obs 26/26、＋邻面 switchctrl 23/0、plugin_registry 53/0、facade_route_arm 12/0；
- **h_prompt 禁动面 C9 钉复核（本席独立现算跨笔对拍）**：`085ba41` 与 `89f07bb` 两笔 h_prompt AST 段 sha1 **均＝`315d406a3de9f45bdce8ae3aa26c5d22027eeb96`/108 行**＝跨笔段哈希恒等＝现腿字节零动直证（不只采信回执）；
- `_weights_gate` 派发位改法直证：h_prompt :2708／`_intake_submit` :836 两调用位名与挂点位零动，改动发生在其 callee 派发层（=设计语义＝见 AC-8）；
- 禁动面零差分现跑：`git diff 085ba41..e3c4846 -- gateway_weights.yaml split_rules.py monitor/ collector_proxy.py keyauth.py config.json data/ docs/` ＝空输出；
- 整图提交活体冒烟一轮零变＝8080 真宿主面＝候主理换码窗。

### AC-6 两闸分立（现段口径）＝通过
- 文件准入闸源＝`env.WEIGHTS_PATH`→gateway_weights.yaml（现码 :404/:465 单源直读）；注册名可生成闸源＝申报 `registry_paths`→读腿（registry_face :81-126 直读）；两 grep 数据源互不包含对方数据＝AC-3 补臂②双向直证（族册零注册字段/申报节零权重面值）；
- 措辞时态注记随产品转正批版（PRDDOC AC-6 行下注记＋会签件 §D 在册）＝本席不复写只指。

### AC-8 在册模闸语义＝码面/进程内通过 · 8080 三段路由等价活体臂候主理窗
- 复跑 R4c 册外名 403 `not_in_registry` 面值具名码绿＋R4f 族册观察拍账行分立（`observe_family_book*` 事件名·不拒发不记 `submit_reject_*`）绿；
- QA 探针独立臂全绿：P3 册外语义名 403 `not_in_registry`；P6 在册模下册外权重枚整图 403 `not_in_registry`＋missing 逐枚（weights=['GHOST.safetensors']）；P4b 读腿缺位在册模整图路 fail-closed 403 `registry_path_unset`（沿追加裁定五形制）；P5 直通模 True 册外权重整图受理 200（全闸旁路＝SWITCHCTRL 语义零动）；
- 三段路由等价（进程内臂）：P2 在册名提交 job.kind=split（classify 在岗）＋P4a/P4b/P6 拒路计量行/账行在位；8080 上在册项三段路由行为对读＝候主理换码窗。

### 附判·控制面六件逐项对票面②声明闭集核销
1. `registry_face.py` 单一读腿＝✓（守卫四槽族形制＋last-good＋坏形具名拒＋`declared_paths` 申报面键值零硬编码＋R7a 码面零盘符字面钉绿＋host loader 语义级 parity 臂 W-1 照登）；
2. `POST /comfy/generate`（P-1 甲案）＝✓（路由注册 :4884 `/comfy` 前缀内零扩；`_intake_submit` 受理链共用段＝shape_gate→双模开关→闸派发→size 注入→Job 入栈→计量＝判定/闸/入栈/计量组件全复用＝见 OBS-3 双腿同形注记）；
3. 刀二闸源归一＝✓（`_weights_gate` 变派发位：True 全闸旁路返 None／False `_registry_gate` 注册面权重集判定＋`not_in_registry` 具名拒＋读腿缺位 fail-closed；族册判定本体随名平移 `_family_book_gate` 在册模下 observe=True 观察拍；直通模语义零动＝switchctrl 23/0 复跑直证）；
4. `/comfy/ports`·`/comfy/status` registry 键超集律＝✓（只加顶层 `registry` 键＝INTK-0115 先例沿制；两查询面同一行源 `_registry_rows()`＝R5d 恒等钉＋P7 现键超集对拍绿）；
5. 计量行 reg_name 只增键＝✓（`_metering_submit_row` 可选键只增；family 段别词汇 T/D/V/A/B/full 零改＝R4e 钉＋P8 计量行读数绿）；
6. 守卫＝✓（selftest_registry_consume 30 钉新套＋termdom/consume_legs/parity 随滚全绿复跑）。

## B. 独立复跑读数（anaconda `C:/ProgramData/anaconda3/python.exe`·本席自跑不采信回执）

```
selftest_registry_consume.py       RESULT: 30 passed, 0 failed     ✓（新套全绿）
selftest_termdom_rename.py         RESULT: 67 passed, 0 failed     ✓（路由册钉计数 17）
selftest_comfy_split_parity.py     RESULT: 55 passed, 0 failed     ✓（P0 恰16＋P1 现算钉对读：97b01b3b/e5184650/a4690f0e 逐枚恒等）
selftest_consume_legs.py           17 checks, 17 green, 0 red      ✓（C9 h_prompt 段哈希恒等）
selftest_switchctrl.py             RESULT: 23 passed, 0 failed     ✓（邻面零回归）
selftest_plugin_registry.py        RESULT: 53 passed, 0 failed     ✓（内核装载腿对 registry_paths 顶层节零野键闸直证）
selftest_monitor.py                92/92 PASS                      ✓（只增不减）
selftest_observability_container.py RESULT: 26 passed, 0 failed    ✓（只增不减）
selftest_facade_route_arm.py       RESULT: 12 passed, 0 failed     ✓（邻面补跑加档）
```

P1 钉 blob 本席 `git rev-parse 89f07bb:…` 现算对读：comfy_gateway `97b01b3b`／plugin_declaration.py `e5184650`／plugin_declaration.json `b5adb1ee`→钉值 a4690f0e 系 canonical 重排形制（parity 册内算）＝册内自洽绿。

## C. 代码纯度·租约越界核（C 段）

- `git show 89f07bb --stat`＝恰八枚：registry_face.py（新）／comfy_gateway.py／plugin_declaration.json／tests/selftest_registry_consume.py（新）／tests/selftest_termdom_rename.py／tests/selftest_consume_legs.py／plugin_declaration.py（HU-REGCONSUME-1 裁扩）／tests/selftest_comfy_split_parity.py（HU-REGCONSUME-2 裁扩）＝**全部落租约五目＋amend 两目射程内＝零越界**；
- deny 面（gateway_weights.yaml/split_rules.py/data/comfy-split-leg/**/monitor/**/collector_proxy.py/keyauth.py/config.json/docs/**）＝`git diff 085ba41..e3c4846` **零差分**现跑直证；
- 回执笔 e3c4846 恰 `.collab/returns/engineer/` 一枚＝租约面内；
- `.collab/architect/registry-consume-对表读数-20261217.md` ＝**未落盘**（本席 find 直证＝git log 全链无此路径）＝工程席跳过属 architect 臂租约边界（白纸正确），但 W-1 工序步「读数落件」半边未完成＝治理件债（见 DEF-1）；
- 夹具零仓内落盘＝registry_consume 全套夹具居系统 temp（回执 §六-8）＋本席探针同款 temp 形制自证。

## D. 黑盒探针（QA 自有夹具·十一臂·与施工席 selftest 零共用夹具面）

探针＝`.scratch/TK-UNIGW-REGCONSUME-20261217-1/qa_probe.py`（start_runtime＋handle_request 生产 middlewares 在岗＝生产形制同源；run_split/run_passthrough 桩＝零真宿主提交；申报夹具＝真件副本指 temp＝生产申报件零写）：

```
P1  无 key POST /comfy/generate        -> 401 key_unset                       PASS
P2  在册语义名提交                      -> 200＋job.kind=split＋job.reg_name   PASS
P2b 非 ASCII 别名（QA 名）提交           -> 200                                PASS
P3  册外语义名提交                      -> 403 not_in_registry 具名            PASS
P4a 申报节撤除→generate                 -> 403 registry_path_unset             PASS
P4b 申报节撤除→在册模整图 /comfy/prompt -> 403 registry_path_unset fail-closed PASS
P5  直通模 True 册外权重整图            -> 200 受理（全闸旁路）                PASS
P6  在册模册外权重枚整图                -> 403 not_in_registry＋missing 逐枚   PASS
P7  /comfy/ports 现键超集只加 registry  -> 键集对拍＋行在位                    PASS
P7b 非 ASCII 别名查询面逐字节恒等        -> aliases byte-identical             PASS
P8  计量行 reg_name 只增键＋family 词汇零改 -> n=2 全挂 qa-img                 PASS
PROBE RESULT: 11 passed, 0 failed
```

形制注记（如实）：初跑两臂 FAIL 系**本席探针读数判据写错**（`/comfy/prompt` 拒形＝扁平 `{error:面值}` vs generate 嵌套 `{error:{code:…}}` 两型），修正取值后复跑全绿＝非实施面缺陷；修前后读数均留档。
只读零写自证臂：真表 models.yaml/models.local.yaml 读前后 sha256＋mtime_ns＋size 三项恒等（RoundAbout 上游零写白纸直证）。

## E. 缺陷与观察（按表呈报·不终裁）

| 编号 | 面 | 定性 | 读数/证据 | 定级建议（候裁） |
|------|----|------|-----------|------------------|
| DEF-1 | 治理件面 | W-1 对表读数件 `.collab/architect/registry-consume-对表读数-20261217.md` 未落盘（architect 臂租约 line55 在册未消费）＝票 §工序步「读数落件＋随码新钉」两半只做其半；随码钉半（R6 三臂＋模块头照登）已绿＝语义锁面不缺 | find/git log 全链零此路径（本席现跑） | 登记级·归开票侧（architect 臂补件或由主理裁定「随码钉即真源」勘正工序步措辞）＝不构成实施面红 |
| DEF-2 | 字面形制面 | 载荷笔 `89f07bb` 报文首/末行各一枚 heredoc 残留 `@`＝报文形制瑕疵（回执观察项④已如实登记；amend 属禁列不自改） | 本席 `git log -1 89f07bb` 现读在位 | 登记级·不归零＝后续收口笔/DECISIONS 侧知悉即可 |
| DEF-3 | 回执措辞面 | 回执 §六-1「族册拒形本体（weights_not_registered/weights_manifest_missing）随名平移零改动**直通模与注册名路照用**」与现面不符：直通模＝全闸旁路（`_weights_gate` 返 None 不触族册）、注册名路＝闸派发同归一（族册仅 observe=True 观察拍）＝两面值现面经提交面**不可达**（grep 调用位＝唯一一处 observe=True）；tests 两面值零引用＝无翻红 | 现码 :630-633 直读＋grep `_family_book_gate(` 恰一处带 observe=True＋grep tests 两面值 0 命中 | 措辞不准确·观察级（代码零改动必要＝观察臂设计即如此；回执一句归开票/回执侧勘正） |
| OBS-1 | 运维观察面 | 刀二在册模下拒面扩大量化：族册白名单 81 枚 vs 注册面权重集 48 枚＝**33 枚族册有而注册面无**（ace_step/boogu/minimax_h3_* 变体等）＝现申报 split_switch.value=false＝换码部署即在册模＝该 33 枚引用图将新拒 `not_in_registry`；**12 月全部账面（requests/rejects jsonl）零实发引用**＝无实发证据＝按票设计（条目33 两闸合一）非回归 | 本席只读量化臂现跑（族册-注册面差集）＋grep data/ 差集枚零命中 | 观察登记·主理换码窗留意（族册观察拍 `observe_family_book` 账行即此窗监测面） |
| OBS-2 | 漂移窗 | workflow 模板文件本体单独漂移＝注册面权重集守卫不即时换绑（下一注册表守卫拍自然换绑＋渲染路 `template_for` 每次现读守卫＝提交语义零漂）＝回执观察项②在册 | 现码 `_REG_FACE` 守卫只随装载守卫换代 | 观察登记·AC-1 语义级兜底沿册 |
| OBS-3 | 维护观察 | 受理链两腿同形制码段并存（h_prompt 本体 vs `_intake_submit` 新腿）＝C9 钉只锁 h_prompt 现形不锁两腿恒等＝未来改 h_prompt 链需人工镜像 `_intake_submit`＝漂移风险；回执「复制判定语义不复制 handler」口径在册 | 现码两腿逐步对读（序列逐字同：shape→kind 定判→闸→size→入栈→计量） | 观察登记·后续若链面再扩可议抽段或加两腿恒等钉（非本票必修） |
| OBS-4 | 新名目面 | `observe_family_book`／`observe_family_book_manifest` 两枚新事件名只入 profile 账（facade_profile_events.jsonl 现成账零第二本账）＝回执观察项①在册 | R4f 复跑绿 | 观察登记 |

## F. 候主理验收窗项（活体三锚·如实登记不强求）

1. **AC-1 活体**＝同注册名经 `/comfy/generate` 与实例侧同名提交同 seed 产物 sha 对（8080 换码窗＋真宿主提交）；
2. **AC-2 活体**＝真注册表热改→≤5s 新名可提交＋摘名拒放＋查询面回显更新＋8080 pid 零变（沿 HOTWIRE ≤5s 读数形制）；
3. **AC-8 活体**＝8080 在册模册外权重图拒放＋在册项三段路由行为现势等价对读；
4. 附＝整图提交活体冒烟一轮零变（AC-5 活体臂）＋文档随滚（APIDOC 路由闭集＋注册名提交节＋MANIFEST 版本针）＝转正批版后投递归主理闸沿票 §④。

---

## 追加段 · REGCONSUME 节点 1-3 QA 侧三签签认（白纸追签·与判词同件 append）

**性质白纸**：本三签＝节点4 验收窗内对节点1（可验收性）/节点2（质量属性审计）/节点3（充分性）三枚 QA 席位签的**追签**（节点4 之后补登记·非时序原生签），沿 SWITCHCTRL 三签先例（`.collab/audits/2026-12-17-SWITCHCTRL-QA席位签-v1.md` 同形制）。效力边界＝签认输入件；判词归签字席、收口（登记＋DECISIONS＋MANIFEST＋APIDOC 随滚＋states.json 迁移）归主理/架构笔，本席不代改票面、不碰账本。

### 一、QA 可验收性签（节点 1 离开·1→2）＝已签

票③验收节 AC-1~6/8 每枚挂「命令＋期望读数」可机械判读——selftest 退出读数（registry_consume 全绿＋termdom 路由册钉计数＋parity 只增不减）、具名 grep 计数（AC-3 原串/AC-4 词表零命中）、段哈希恒等钉（C9）、`git diff` 空输出（禁动面）、401/403 具名码面值对读——形制全部可机判无主观格；活体锚（AC-1 sha 对/AC-2 8080 pid/AC-8 三段路由等价/整图冒烟）归属边界（候主理换码窗）票面白纸声明不混入可判面＝可验收性成立。AC-3 grep 口径「随码细化具名入回执」＝回执 §三 面值原串零细化照登＝口径可判未漂。

### 二、QA 质量属性审计签（节点 2 离开）＝已签

本席节点4 判词件 C 段代码纯度审计（`git show 89f07bb --stat` 恰八枚落租约五目＋amend 两目零越界、deny 面 `git diff 085ba41..e3c4846` 空输出、P1 钉 blob `git rev-parse` 现算对读、h_prompt 段哈希跨笔独立现算恒等＝不采信回执自证、夹具零仓内落盘、RoundAbout 真表只读零写三项恒等自证）＋D 段 QA 自有黑盒探针 P1~P8 十一臂（401 闸先于路由、错体四式 400 具名、册外名/册外权重枚具名拒、fail-closed 两路、直通模旁路、查询面超集只加键＋同行源恒等、非 ASCII 词汇逐字节透传、计量 reg_name 只增键）＝覆盖本票质量形制（写域闭集·单一读腿·两闸数据源互不包含·守卫零重启·不转存不转义两硬闸）无缺项。

### 三、QA 充分性签（节点 3 离开）＝已签

守卫册与 AC 对应性充分——`selftest_registry_consume.py` 30 钉逐枚有 AC 落点（R1a-e→AC-2 热改＋last-good＋申报缺位、R2a-g→AC-1 渲染语义＋W-1 parity、R3a-c→AC-4 词汇贯通、R4a-f→AC-8 提交面六臂＋观察拍分立、R5a-e→fail-closed＋查询面缺位/回装＋同行源恒等、R6a-c→W-1 合并语义随码锁、R7a-b→AC-3/AC-4 静态钉）＋随滚三册（termdom 路由册 16→17 相对式＋consume_legs C9 只增不回改＋parity P0/P1 经 HU-REGCONSUME-2 裁扩判定结构零变）覆盖随滚面＋邻面六册回归只增不减复跑对拍恒等（55/0·17/17·67/0·23/0·53/0·92/92·26/26·12/0）＝AC-1~6/8 覆盖零缺口；观察四目（模板漂移窗/两腿并存/observe 新名目/族册-注册面 33 枚差集）经本窗量化均登记级不构成缺口；DEF-1/2/3 归因＝开票侧/回执侧措辞与登记面，不削弱守卫册对 AC 命题面的充分性。

### 三签效力边界（白纸）

- DEF-1（对表读数件缺件）＝治理件债归 architect 臂＝可补件闭合＝不构成三签回撤输入；DEF-2/3＝字面/措辞级沿册登记；OBS-1~4＝观察登记级＝均不改变充分性结论；
- 同席多并发＝本窗为 REGCONSUME 节点4＋追签单实例；票体四字段与既有件零回改。

## 哈希链（席位侧现读输入面 sha256·本席实算）

- 票面 `.collab/tickets/TK-UNIGW-REGCONSUME-20261217-1-registry-direct-consume.md` ＝ `7fad1f6bc8cb4af4a94df1cc9657c88377b156bd4d39339e7d9eb53b23550b3b`
- 回执 `.collab/returns/engineer/TK-UNIGW-REGCONSUME1-施工回执-v1.md` ＝ `1542f9db623111c0899103edf5e4194de2b86f12977f6cb47cf5a6c902cb78f1`
- PRDDOC 增补段 `.collab/drafts/PRDDOC/产品需求书-v0.2-增补段.md` ＝ `8624e8f58a2962b13a05610a116242eded470ab60aa495fbb22250d958326aed`（与产品签认笔现值 8624e8f5 前缀恒等✓）
- 裁决件 `.collab/decisions/HR-20261217-REGISTRY-CONSUME.md` ＝ `5eabfad4f2ac56e0aad84a453caa8da2f00d3d5c4ff422f44b751bf7c7347d5a`
- 探针件 `.scratch/TK-UNIGW-REGCONSUME-20261217-1/qa_probe.py` ＝ `79182db22321abc3829f6f035c8cc6624726756e6816e2d6ea9c422c4136e94a`
- 现场锚＝本席开窗 HEAD＝`db5391e`（〔产品签认-REGCONSUME〕笔·工作树 tracked 零脏）；载荷笔 `89f07bb`／回执笔 `e3c4846`／前笔锚 `085ba41` 沿本件在册。

## 席位申报

- 本席写域＝`.collab/audits/`（本件）＋`.scratch/TK-UNIGW-REGCONSUME-20261217-1/`（探针取证件·仓根 .scratch 惯例沿册）＋commit 记账；代码域/`docs/`/账本/prd-design drafts 零触；
- commit 自决前缀＝〔QA-REGCONSUME〕；push 不做（沿主理冻结）；
- 状态变更零手改账本（本席不触 states.json/leases.jsonl）；
- 判词效力边界＝验收结论输入件；收口门绿＝主理放行登记＋活体三锚采证＋文档随滚归各自主闸。

（QA 节点4 判词＋三签追签 v1·完）
