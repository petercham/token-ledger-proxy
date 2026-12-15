# 完工回传（回流四型＝完成·现场格补录后转完成型）TK-UNIGW-OBSFACE-20261215-1

- 席位＝engineer（工程席·一票一新鲜实例＝eng-obsface）·回流时戳＝2026-12-15（施工笔当轮）
- 票面真源＝`.collab/tickets/TK-UNIGW-OBSFACE-20261215-1-obs-selfrender.md`（rev-2 票前复核在册＝锚点行号现读复核一致：COMPONENTS :49-52 两枚起笔现读／drop 腿 :108-111／去重律 :113-118／plugin_declaration.py 段键闭集 :146-149／comfy_gateway `/facade/status` :5045 `//ports` :5054 在册／monitor.js PLUGIN_META :664＋renderPlugins :665-715＝票体四字段零改＝如实申报）
- 租约对钉（leases.jsonl 两笔照登）＝
  - 笔一 ts=`2026-12-15T03:12:19Z`·lease hash `1b8cf279956de2d1106240accfe5d1ee98717ffaed93ee5fef670c21c1eca628`·countersign `architect:b6c58ef4522a2995`·path_globs＝["gateway/observability_container.py","gateway/plugin_registry.py","gateway/plugins/comfy_split/**","monitor/monitor.js","tests/**"]
  - 笔二 ts=`2026-12-15T03:12:19Z`·lease hash `7487dbf5e1edeb1330f9ee2c5ee280ebc0e14b8c6f356d205fbddcda16551877`·countersign `architect:727bbb8989954b18`·path_globs＝[".collab/returns/engineer/"]
- 起笔现读＝ANCHOR＝`0992874`（架构席流程批现势）；起笔跟踪面零脏；CONTRACT_ID/CONTRACT_FACE 三钉起笔现值＝`backend-plugin/v2`（v2→v3 起点对位✓沿票 rev-2①）
- claim 登记表零引用＝投递前对账槽行不适用＝如实申报

## 零、回流态呈报（v1 段＝部分完成时点原样随册＝转完成型见 §五补录＝append-only 随正案型）

落码／随码／commit／夹具预演＝完成段全部落定；现场格 G-O1/G-O3（内核滚码系）＋G-O2 现场夹具＋G-O6（主理运行期）＝受阻段＝单一阻塞点＝config.json 键 `backend_plugins` **运行副本**现值仍 v2 旧七 hint 旧九前缀（现读直证），该文件 gitignored 且不在笔一 path_globs 射程＝本席零触白纸。求助包四字段已经 SendMessage 具名呈主理（W3-8·阻塞点／已试路径＝开工即呈＋租约现读复核／所需主理动作＝代笔滚运行副本＋docs 随修段＋名册行＋批准滚码跑现场格／等待熔断语义＝候笔即跑不收口）。

## 一、写集自证（施工笔 `ec775bf30a983020f9c08eb11cff9d26a4b41e2e`＝恰十枚全在租约射程）

```
gateway/observability_container.py            S-1 COMPONENTS 扩 fetch-frame＋SECTION_META_KEYS 滚 source_face
gateway/plugin_registry.py                    S-3 observability 形状闸扩 source_face＋CONTRACT_FACE→v3
gateway/plugins/comfy_split/plugin_declaration.py   S-3 CONTRACT_ID→v3＋自校验辅钉同势
gateway/plugins/comfy_split/plugin_declaration.json S-4 contract v3＋七节 hint→fetch-frame＋source_face＋前缀扩两枚
monitor/monitor.js                            S-5 fetch-frame 臂＋PLUGIN_META 滚＋fail-soft
tests/selftest_plugin_registry.py             S-6 Z1-Z5 臂＋good_decl observability 参数化
tests/selftest_observability_container.py     S-6 T1b 装配臂＋T2 闭集滚＋T3 JS 锚＋旧 hint 负锁
tests/selftest_monitor.py                     S-6 G-O3 前端镜像钉四枚
tests/selftest_consume_legs.py                C8 对位滚钉两枚（载荷后现值现算沿 OBSFIX/NEEDLE 先例）
tests/selftest_comfy_split_parity.py          P1 parity 随钉重编译随笔（b0e2879 先例）
```

零触面坐实＝`docs/**`／`config.json`（gitignored 运行件）／`data-defs/`／`start-proxy.bat`／`gateway/collector_proxy.py`／`gateway/gate_registry.py` 全程零写入（`git show --name-only`＝上列十枚零越界）。

## 二、刀面六段落点（对票 §一逐款）

1. **段1 组件枚举**＝`COMPONENTS` 扩 `fetch-frame: frozenset()`；七枚旧 hint 名零入枚举（守卫册 T2 负锁格直证 hits=[]）＝K-6 镜像律。三处一体之名册面（data-defs/render-hint-components.md）＝docs 同族代写通道随报（§五）。
2. **段2 数据腿走门路**＝申报 `route_prefixes` 扩两枚 GET 只读前缀 `/facade/status` `//ports`＝在册路由面值直传（comfy_gateway :5045/:5054）；`_AUTH_ALLOW`/`_PROBE_ALLOW_ROUTES` 两豁免闭集零触＝default-deny 零放宽（collector_proxy 全程零改直证）。观察容器禁读插件账零动＝切缝① T4 面照绿。
3. **段3 契约 v2→v3 三处一体**＝内核校验器（plugin_registry：键在场即非空字符串闸＝null/空串/非字符串＝drop 单条律沿 gate_target 先例＝与插件侧 `check_shape` 同势 Z4 格对拍）＋插件自校验器（CONTRACT_ID→v3＋段键闭集扩 `source_face`）＋docs 契约文档＝**本席未写**（租约白纸）＝G-C1 三钉同源机检现红如实登记（`doc='v2' kernel='v3' plugin='v3'`＝docs 版本行未滚＝候主理笔随修段即闭格＝勿本席动 docs）。
4. **段4 申报七节滚**＝hint 全滚 `fetch-frame`；`source_face`＝status-ports / status-unified / status-hosts / lanes-diag → `/facade/status`（三节共面对位票面）＋status-capability → `/ports`＋report-tenants / ws-events 缺位＝纯元数据卡现势合法（票 §一③ 缺位律）；`shape_policy_ref` 策略指针照携不解释；section_id 去重律零改。
5. **段5 前端腿**＝renderPlugins 增臂＝`render_hint === "fetch-frame"` AND source_face 非空→`fillFrameCard` 经同口（8080，凭据沿 apiKey 现制 Bearer）自取 JSON→标量/数组通用渲染（复用 scalars/arrays 规则＝对象值不入值列）；取数失败＝该卡 sub 一行 `unavailable`＝fail-soft 只坏本卡；分支只按内核组件词汇＝守卫册新钉 grep 零域字面（七枚旧 hint＋段名＋`facade` 字面全文件零命中＝hits=[]）。
6. **段6 随码**＝三册随码＋C8 滚钉两枚（plugin_registry `19be48b4…`/281＋observability_container `8ba3e4b2…`/138）＋P1 parity 随钉（plugin_declaration.py `87ca15de…`＋plugin_declaration.json `c6b23e54…`＝P3 重编译随笔绿）。

## 三、验收格读数（G-O1..O5；G-O6 归主理运行期）

| 格 | 判据 | 读数 | 判定 |
|---|---|---|---|
| G-O1 | 滚码重启后 `[obs-container].*dropped`＝0＋/ext.json plugin_sections＝7 | 候主理滚运行副本＋滚码窗（内核现读＝config 运行副本仍 v2＝装配腿现读直证七节旧 hint） | **候主理面** |
| G-O2 | source_face 空串/非字符串＝该段 drop＋归因一行＋还原复装 last-good 不破 | 夹具探针预演（.scratch probe_go2.py 四拍）：BEAT1 sections=7 attrib=[]／BEAT2 空串＝`dropped declaration index [0]` 一行＋sections=0／BEAT2B 非字符串同款／BEAT3 还原 sections=7＝复装不破；守卫册 Z2 四臂（空串/空格/int/null）＋Z3 缺位合法＋Z arms never raise 全绿 | 预演绿·现场夹具格候滚码窗复跑 |
| G-O3 | 带 key 8080 GET /facade/status＝200＋ports[]/in_flight 键＋GET /ports＝200＋无 key＝401＋前端零段名字面分支 | 前端镜像钉＝**绿**（monitor 册四枚＝臂在场/PLUGIN_META/fail-soft/零域字面 grep 空）；网络两格（200/401）候门开态＝运行副本扩前缀＋滚码后即跑（key 面沿阅后即焚纪律＝fp8 种入→用→焚→sha 恒等反归主理/QA 现场窗） | 前端半格绿·网络半格候主理面 |
| G-O4 | 五册点名＋全册不新增红 | anaconda 解释器现跑＝plugin_registry **52P/1F**（1F＝G-C1 docs 行未滚＝非新增红＝三钉滚动态如实红随主理笔闭）／observability_container **26/0**／comfy_split_parity **51/0**／consume_legs **12/0**／monitor **85/0**；其余册＝bzone 7/0·daily_report 20/0·env_profile 17/0·gate_registry 8/0·gateway_status 18/0·keys_pull 11/0·llm_probe 6/0·meter_exit exit 0·registry 6/0·seq_leg 绿·watch_guard_contract 22/0·watchdog 63/0·**proxy 94/94 exit 0**（首跑 gate 族四枚时序闪红→同树复跑两回 94/94 exit 0×2＝时序敏感白纸随册登记沿先例） | 绿（G-C1 例外白纸在册） |
| G-O5 | CONTRACT_ID 两钉 grep 同势 v3＋docs 行未滚如实呈 | 内核 `CONTRACT_FACE="backend-plugin/v3"`＋插件 `CONTRACT_ID="backend-plugin/v3"`＋申报件 `contract="backend-plugin/v3"`＝三钉（码面两枚＋申报附挂）同势✓；docs 行现读＝`契约版本＝**backend-plugin/v2**`＋标题行 v2＝**未滚如实呈候主理代写通道**＝G-C1 现红即该格缺口直证 | 两钉绿·docs 随修段呈报 |
| G-O6 | 页面 fetch-frame 卡真数据＋断源臂 unavailable | 归主理运行期面（派工文书白纸＝本席不实弹） | 归主理 |

## 四、纪律回执

- 租约写域：施工笔十枚全落笔一射程；本回执落笔二射程；零越界被拒记录；config.json／docs／data-defs／bat／collector_proxy 零触（写域外零写入＝申报零）。
- commit＝单 pathspec 紧邻 commit＋零 add -A／零 amend／零 --no-verify／不 push（主理冻结）；标题含票号〔TK-UNIGW-OBSFACE-20261215-1〕；Refs trailer 随标题行。
- 状态机＝`state-transition.py --from 1 --to 2 --kind signoff --sign 工程师交付签` 现跑＝**REJECT**（签字集合缺席＝['产品交付签','架构PRD接收签','QA可验收性签'] exit=2）＝沿 CTKEYS/GATEACCT 判例留 state=1 白纸收口＝收口真相源＝git 链＋本回执＋QA 判词件＝不伪造迁移。
- 可观测回传＝开工读数／落码完成＋自检读数／commit＋求助包四枚 SendMessage 在链（main＝team-lead 同通道）＝零长静默。
- 同类失败连 N 律＝proxy 首跑红未连发照旧＝先取 baseline 对拍（HEAD worktree 0992874 现跑 94/94）再复跑＝非重试自救。
- 夹具＝`.scratch/TK-UNIGW-OBSFACE-20261215-1/`（probe_go2.py＋baseline worktree）＝批毕即删归主理收口窗指令（前窗两枚他票 scratch 删除请求遭拒＝本席不擅删他席工作物＝如实登记）。
- 求助包＝一发具名四字段在册（W3-8）＝阻塞点单一＝config 运行副本＋docs/名册随修段＝候主理代写通道＋滚码批准。

## 五、现场格补录（主理四笔 f110304 落账＋滚码窗后现跑＝转完成型依据·2026-12-15 当轮）

主理四笔收讫＝f110304（docs 三处＋名册行＋config 运行副本滚 v3 镜像＝备份 `archive/config-bak/config.json.pre-obsface-roll-20261215`）；开工读数＝`git log` f110304 在链✓＋config 面现读（contract v3／hint 集合＝{fetch-frame}／source_face 五枚在场／前缀尾三枚含扩两枚）✓＋plugin_registry 滚修后复跑 **53 passed 0 failed**（G-C1 三钉同源转绿直证）✓＋8080 在岗 pid=44352（anaconda 直启 collector_proxy）＝看护锁主 pid=54780 命令面现读确认避让✓。

**滚码窗**＝taskkill 44352 单点 12:15:20.001→看护自动重拉 listen-back 12:15:24.917＝**中断窗≈4.9s（登记级）**＝看护日志 `relaunch issued: pid=47640` 直证；红线坐实＝重拉后名册现读＝8080(47640)／1101(53500)／2001(53564)／3001(55304)／8787(42560) 五口齐在＝看护/三腿/8787 零杀零触。

| 格 | 现场读数（滚码后现跑） | 判定 |
|---|---|---|
| G-O1 | 重启归因面＝watchdog 日志 relaunch 行（19204 行）之后 `[obs-container].*dropped` 计数＝**0**（历史 18093-18099 七枚＝换码前旧 hint 现势随册不入当拍分母）；`/ext.json` 现读 `plugin_sections` 长度＝**7**＝hint 全 fetch-frame＋sids 七枚齐＋faces={/facade/status, /ports, 缺位×2} | 绿 |
| G-O2 | 现场夹具四拍复跑（.scratch probe_go2.py 对滚码后码面）：BEAT1 7/无归因→BEAT2 空串＝`dropped declaration index [0]` 一行归因→BEAT2B 非字符串（int 42）同款→BEAT3 还原 7＝last-good 复装不破＝exit 0 | 绿 |
| G-O3 | 无 key＝`/facade/status` **401**＋`/ports` **401**（default-deny 在岗）；带 key（阅后即焚工序＝fp8 种入两本 fp 册→用→原始字节整体回写焚→**两册 sha256 恒等反证**＝auth-keys `723194b7…` 前后等＋facade_keys `d48ff5c1…` 前后等）＝`/facade/status` **200**＋键面 `in_flight/last_good/ports/role`（ports[]/in_flight 对位 8189 时代读数口径✓）＋`/ports` **200**＋`dit_ports[]` 在场＝工序件 exit 0；前端零段名字面分支＝monitor 册镜像钉 hits=[] | 绿 |
| G-O4 | 五册点名＝container **26/0**／plugin_registry **53/0**（G-C1 随 f110304 docs 笔转绿＝三钉同源 v3 现势）／parity **51/0**／consume **12/0**／monitor **85/0**；全册终读数＝bzone 7/0·daily_report 20/0·env_profile 17/0·gate_registry 8/0·gateway_status 18/0·keys_pull 11/0·llm_probe 6/0·meter_exit exit 0·registry 6/0·seq_leg 绿·watch_guard 22/0·watchdog 63/0·**proxy 94/94 exit 0**（config 滚后终跑＝首跑四枚时序闪红白纸沿册＝终窗两跑全绿）＝**全册零新增红** | 绿 |
| G-O5 | 三钉现势＝kernel `CONTRACT_FACE=v3`＝plugin `CONTRACT_ID=v3`＝申报附挂 `contract=v3`＝docs §五版本行 v3（f110304 随修段）＝G-C1 机检 53/0 直证三处一体闭格 | 绿 |
| G-O6 | 页面格截图＝归主理运行期面（派工白纸沿册）＝本席不实弹 | 归主理 |

随登两腿＝config 运行副本随滚（主理笔 f110304＝镜像我 commit c6b23e54 面值＝备份行在册）＋docs 三处随修段（主理笔 f110304＝G-C1 随修转绿直证＝docs 零触本席纪律全程坐实）。夹具＝`.scratch/TK-UNIGW-OBSFACE-20261215-1/`（probe_go2.py＋go3_keycycle.py＋ext1.json＋baseline worktree）＝批毕即删候主理收口窗指令（他票 scratch 两枚删除请求遭拒案沿册＝本席不擅删）。

（完工回传·完成型·补录后·完）
