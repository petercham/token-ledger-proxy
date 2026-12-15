# QA 节点4 独立验收判词 · TK-UNIGW-OBSFACE-20261215-1（观察面自渲染腿·契约 v2→v3·Y2 收口）

- 验收席＝QA 分票席位（qa-obsface 新实例·fresh 视角·不采信工程席自读数）·当轮现跑·2026-12-15
- 被验施工笔＝`ec775bf30a983020f9c08eb11cff9d26a4b41e2e`（十枚·标题含票号）＋主理随修腿 `f110304`（docs 三处＋名册行＋config 运行副本滚 v3＝备份 `archive/config-bak/config.json.pre-obsface-roll-20261215`）
- 票面真源＝`.collab/tickets/TK-UNIGW-OBSFACE-20261215-1-obs-selfrender.md`（正文＋rev-2①② 全读·state=1·ledger_hash 56437f433e2eb63c 在册）
- 租约对钉＝`.collab/ledger/leases.jsonl` 现跑 grep 直证：笔一 line 38 ts 2026-12-15T03:12:19Z·hash `1b8cf279956de2d1106240accfe5d1ee98717ffaed93ee5fef670c21c1eca628`·countersign `architect:b6c58ef4522a2995`·path_globs=["gateway/observability_container.py","gateway/plugin_registry.py","gateway/plugins/comfy_split/**","monitor/monitor.js","tests/**"]；笔二 line 39 ts 同·hash `7487dbf5e1edeb1330f9ee2c5ee280ebc0e14b8c6f356d205fbddcda16551877`·countersign `architect:727bbb8989954b18`·path_globs=[".collab/returns/engineer/"]＝与回执 §头两笔逐字段恒等✓（overlap_waiver 白纸「GATEACCT 收口座 4ee015e 落链即满排程闸」在册）
- 施工回执件＝`.collab/returns/engineer/TK-UNIGW-OBSFACE1-施工回执-v1.md`（完成型·只读消费·自报读数供对拍·本件读数为真源）
- 现场现势＝8080 pid=47640（netstat 现读 LISTENING＝滚码后看护重拉系·与回执 `relaunch issued: pid=47640` 直证对位）／1101(53500)／2001(53564)／3001(55304)／8787(42560) 五口齐在＝本席全程只读零杀零重启
- claim 登记表零引用＝投递前对账槽行不适用＝如实申报（主张出处＝仓内现读＋命令现跑读数）

## 总结论

**红 0 · 黄 0 · 绿 8（V-1…V-8 全臂）· 备注 5 · 观察 2 · 总判＝通过（收口门绿）**

## 验收臂逐枚读数（全当轮现跑·不复用工程席读数）

### V-1 写域对账＝绿
- `git show --name-only ec775bf` 现跑＝十枚：`gateway/observability_container.py`／`gateway/plugin_registry.py`／`gateway/plugins/comfy_split/plugin_declaration.json`／`gateway/plugins/comfy_split/plugin_declaration.py`／`monitor/monitor.js`／tests 五册（parity·consume_legs·monitor·observability_container·plugin_registry）＝十枚全落租约笔一射程（两 exact＋comfy_split/**＋monitor.js＋tests/**）✓名册零越界✓
- 工作树同态＝`git diff HEAD --stat -- gateway monitor tests data-defs docs` 空＋`git diff ec775bf f110304 -- gateway monitor tests` 空（＝f110304 只触 docs/data-defs/archive 三面·码面零触✓）＋`git status --short` 仅 untracked 回执一枚（＝候收口笔带·正常态）
- 主理腿面 f110304 三枚＝`docs/backend-plugin-contract.md`＋`data-defs/render-hint-components.md`＋`archive/config-bak/config.json.pre-obsface-roll-20261215`（备份件在册✓）＝恰主理代写通道射程✓

### V-2 契约三处一体＝绿（grep 三源恒等现读）
- docs＝标题行 :1 `插件注册契约 v3（backend-plugin/v3·正式文档）`✓／§一 :34 observability 段 `source_face` 行（可选·非空 URL 面值·内核零解释·缺位律）✓／§四 :79 `门内自渲染路（rev-OBSFACE v3）` 段✓／§五 :84 版本行＝`**backend-plugin/v3**（…v2→v3＝rev-OBSFACE…向后兼容超集）`✓
- 内核＝`plugin_registry.py:171` `if "source_face" in sec and not _nonempty_str(sec["source_face"]): return None` 形状闸在岗✓＋:65 `CONTRACT_FACE = "backend-plugin/v3"`✓
- 插件＝`plugin_declaration.py:151` 段键闭集含 `"source_face"`✓＋:161 check_shape 同款闸（与内核同势 J-1 甲）✓＋:28 `CONTRACT_ID = "backend-plugin/v3"`✓
- 附挂＝申报件 `"contract": "backend-plugin/v3"`✓＝**三钉＋附挂四源同势 v3 恒等**✓；G-C1 机检腿＝plugin_registry 册 53/0 直证闭格（工程席窗曾现红 52/1＝docs 行未滚态＝随 f110304 转绿路径与回执申报吻合）

### V-3 G-O1 现场复证＝绿
- `/ext.json` 现读（curl 8080＝200）＝`plugin_sections` 长度 **7**＝hint 七枚全 `fetch-frame`＋source_face 面值对位（/facade/status×4·/ports×1·缺位×2＝report-tenants/ws-events 纯元数据卡＝契约 v3 缺位律现势合法）✓
- 归因面＝`tail -n +19205 logs/ledger-watchdog.log | grep -c "\[obs-container\].*dropped"`＝**0**（分母起点＝line 19204 `relaunch issued: pid=47640` 现读对位）；历史七枚＝line 18093-18099＝换码前旧 hint 现势随册不入当拍分母（与回执申报恒等）✓
- 主证副证关系白纸＝47640 系看护 launch_ledger Windows 臂（CREATE_NEW_CONSOLE·stdout＝标题控制台非文件）＝grep 零之分母弱＝**绿的主证＝/ext.json 七节全装配直证**（任何节 dropped 则长度<7）＝grep 零为副证（观察＝① 见备注面）

### V-4 G-O3 只读路复证＝绿（key 阅后即焚工序全跑）
- default-deny＝无 key `GET /facade/status`＝**401**／`GET /ports`＝**401**（带 key 后再验一回＝仍 401/401＝闸非一次性）✓
- 豁免闭集 grep＝`_AUTH_ALLOW`（:1179·十枚闭集）／`_PROBE_ALLOW_ROUTES`（:1190·四枚闭集）＝两径 `/facade/status` `/ports` **零入**＝default-deny 零放宽✓
- 带 key（阅后即焚工序＝临时裸 key 只存本进程内存·fp8=`79991f3b` 种入两本 fp 册（auth-keys＋facade_keys）→用→原始字节整体回写→**sha256 恒等反证**＝auth-keys `723194b7…` 前后等＋facade_keys `d48ff5c1…` 前后等）＝`GET /facade/status`＝**200**＋键面 `in_flight/last_good/ports/role`（ports[]=list len 3·in_flight={1101:0,2001:0,3001:0}＝对位 8189 时代读数口径✓）＋`GET /ports`＝**200**＋`dit_ports` 在场✓
- 回执申报 sha 前8（723194b7/d48ff5c1）与本席现读前值恒等＝两册指纹谱系一致✓

### V-5 G-O2 形状闸（QA 自有夹具）＝绿
- 夹具＝`.scratch/TK-UNIGW-OBSFACE-20261215-1-qa/go2_*.json`＋`assemble_sections(cfg_path)` 直驱（reset `_DECL_CACHE/_LAST_GOOD/_ATTR_SEEN`）＝即删；**不采信工程席 probe 读数·本席自有四拍**
- BEAT1 现势＝sections=7·归因 0 行；BEAT2 source_face 空串＝**一行归因** `[plugin-registry] 'backend_plugins': dropped declaration index [0] (shape pre-check or K-6 pin; service never blocked)`；BEAT2B 非字符串（int 42）同款；BEAT2C null 同款；BEAT3 还原＝sections=7 复装＝last-good 律不破✓
- 与工程席夹具读数恒等对拍（BEAT2 `dropped declaration index [0]` 一行＋sections=0→还原 7）✓；守卫册 Z1-Z5 臂（空串/空格/int/null/缺位）＝随 53/0 全绿✓
- 粒度白纸＝drop 粒度＝**申报条目级**（该插件七节全零＝validate 整条 None）非单节级＝沿 gate_target/gate_serve 校验器家族律先例形制（票 G-O2 措辞「该段 drop」与实现「该申报 drop 单条」存在措辞粒度差＝见备注②·不判红＝工程席如实登记 sections=0 未粉饰）

### V-6 G-O4 回归点名五册＋全册＝绿（anaconda 解释器当轮现跑）
- 点名五册＝observability_container **26/0**／plugin_registry **53/0**（G-C1 随 f110304 转绿复证✓）／comfy_split_parity **51/0**／consume_legs **12/0**（C8 零回改钉在内）／monitor **85/0**✓
- 全册＝bzone 7/0·daily_report 20/0·env_profile 17/0·gate_registry 8/0·gateway_status 18/0·keys_pull 11/0·llm_probe 6/0·registry 6/0·watch_guard_contract 22/0·**proxy 94/94 exit 0**（当轮单跑全绿＝工程席首跑四枚时序闪红白纸沿册·本席未复现闪红）·seq_leg **8/8 exit 0**（现跑复证）·meter_exit **g1-g6 全 PASS**·watchdog **63 PASS 0 FAIL**✓＝**全册零新增红**
- exit 码面差异白纸＝meter_exit/watchdog 两册 exit=1＝**平台 safe-delete 闸拦夹具清理腿**（`.scratch/TK-METEREXIT-SYM-20261212-1/guard` 71 档·`.scratch/DEF-QA-CWDEMPTY/selftest` 55 档＞50 阈值需批量确认＝本席删除请求亦遭拒＝平台规则面）＝非测试判定红（全 PASS 直证在册）＝沿 GATEACCT 窗判例口径（备注③）

### V-7 前端镜像钉＝绿
- `monitor.js` 全文件 grep 域字面（`ports_table|hosts_table|capability_cards|lanes_panel|report_rows|event_stream|facade|status-ports|status-unified|status-hosts|lanes-diag|report-tenants|ws-events|status-capability`）＝**hits=[]**（exit=1）＝零段名字面分支入渲染腿✓
- `PLUGIN_META` :667＝六键含 `source_face`（与容器 SECTION_META_KEYS :65-66 同势）✓
- fetch-frame 臂＝:735-737 `sec.render_hint === "fetch-frame"` AND source_face 非空字符串→`fillFrameCard`（:673 取数腿＝同口 fetch＋apiKey Bearer 沿监视页现制＋2500ms AbortController）；取数失败 catch 臂 :715＝该卡 sub 一行 `unavailable`＝fail-soft 只坏本卡✓＝与名册行（data-defs :12）三源同述✓
- 守卫册四枚镜像钉（臂在场/PLUGIN_META/fail-soft/零域字面）＝随 monitor 册 85/0 在场✓

### V-8 config 运行副本对位＝绿
- `config.json` 现读＝`backend_plugins[0]` `contract="backend-plugin/v3"`✓／七节 hint 集＝{fetch-frame}✓／source_face 五枚在场（/facade/status×4＋/ports×1＋缺位×2）✓／`route_prefixes` 尾两枚＝`/facade/status` `/ports`（十→十一枚闭集扩两枚对位票 §一②）✓
- **仓根 declaration 与 config 运行副本深比对＝`json.load` 全等（True）**＝镜像零漂移直证✓（f110304 主理笔面值＝c6b23e54 申报载荷）

## 备注清单（不判红·随收口）

1. **G-O1 grep 分母弱项白纸**＝看护 Windows 臂 CREATE_NEW_CONSOLE＝47640 stdout 落标题控制台非日志文件＝「重启后日志 grep 零」为副证；主证＝/ext.json 七节装配直证＋观察容器归因先攒后发律。该分母形态＝仓现势运行形制（非本票引入）＝如需强 grep 面须另案窗臂形制票（观察①）。
2. **G-O2 措辞粒度差**＝票 G-O2「该段 drop」vs 实现「该申报条目 drop 单条」（validate 整条 None＝沿 gate_target/gate_serve 家族律）＝工程席如实登记 sections=0 未粉饰；收口时建议措辞勘正白纸（措辞滚更载体沿 OPS-1215-BATPY-1 判例 N2 口径）＝行为无需改（观察②）。
3. **meter_exit/watchdog exit=1＝平台 safe-delete 闸**（scratch 清理腿 >50 档批量确认拦截）＝两册判定面全 PASS＝零新增红定性＝沿 GATEACCT 重做窗同判例；两他票 scratch 残留（TK-METEREXIT/DEF-QA-CWDEMPTY）归主理收口窗处置沿册。
4. **回执件 untracked 未 commit**＝`TK-UNIGW-OBSFACE1-施工回执-v1.md` 落笔二租约射程待 commit＝候收口笔带＝正常态登记。
5. **proxy 册时序敏感白纸沿册**＝工程席窗首跑 gate 族四枚闪红→复跑全绿；本席当轮单跑 94/94 exit 0 未复现＝该敏感性沿 NEEDLE/GATEACCT 先例在册＝不构成整改触发。

## 席位申报

- 判词归签字席＝本件为节点4 独立验收结论输入件（fresh 窗）；收口（登记件＋DECISIONS＋MANIFEST＋签链＋commit 带本件）归主理笔＝本件落盘不 commit＝候收口笔带（沿先例）。
- 现场红线遵守＝8080（pid 47640）/看护/三腿/8787 零杀零重启（netstat/日志只读）；config.json 零改（只读现读）；key 册＝阅后即焚工序＝原始字节回写＋两册 sha256 恒等反证（723194b7…/d48ff5c1…）；本席零写生产码。
- 本席夹具面＝`.scratch/TK-UNIGW-OBSFACE-20261215-1-qa/`（ext_qa.json＋go2 夹具六枚）＝批毕即删（已删）；他票 scratch 零触零删（删除遭拒两案如实登记＝平台闸非本席动作）。
- G-O6 页面截图格＝归主理运行期面（派工白纸沿册）＝本席不实弹。

（节点4 独立验收判词·完）
