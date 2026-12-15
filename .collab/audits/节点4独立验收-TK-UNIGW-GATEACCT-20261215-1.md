# QA 节点4 独立验收判词 · TK-UNIGW-GATEACCT-20261215-1（内核记账腿扩面·门命中流量入 requests 册·kind 行制）

- 验收席＝QA 分票席位（qa-gateacct 新实例·fresh 视角）·当轮现跑（判词窗链顶现读＝`a1ee277`；被验施工笔＝`540367ad9bbbb3b9d87da4232908724ddb57d297`）
- 票面真源＝`.collab/tickets/TK-UNIGW-GATEACCT-20261215-1-gate-ledger-leg.md`（blob 现算 `6e76c0d713c7d098d6afe11ed5883d80158d47ea` 现读在场·含 rev-2①②③ 裁面与租约面值段）
- 租约对钉＝leases.jsonl 现跑 tail 直证两笔：笔一 ts 2026-12-15T00:15:13Z·hash `841c3f1d34e38d5c…`·countersign `architect:7a89d5e59167a613`·path_globs＝["gateway/collector_proxy.py","gateway/gate_registry.py","tests/**"]；笔二 ts 2026-12-15T00:15:17Z·hash `061b4f085f482dd0…`·countersign `architect:c855c08d7c6b7148`·path_globs＝[".collab/returns/engineer/"]＝与回执 §头两笔面值逐字段恒等✓
- 施工回执件＝`.collab/returns/engineer/TK-UNIGW-GATEACCT1-施工回执-v1.md`（只读消费·自报读数供对拍·本件读数为真源）
- 纪律自报＝全程只读验收＋无害夹具请求（401 拒样×2 属夹具级）；零改码零 add 零 commit；不杀服务不重启不改 config 不种 key；本席零 scratch 新工件（复算全走 stdin 现跑不落盘）；不 push。
- claim 登记表零引用＝投递前对账槽行不适用＝如实申报（主张出处＝仓内现读＋命令现跑读数）。

## 总结论

**红 0 · 黄 0 · 绿 7（V-1…V-7 全臂）· 备注 5 · 观察 3 · 放行（收口门绿）**

## 验收臂逐枚读数（全当轮现跑·不复用工程席读数）

### V-1 写域对账＝绿
- `git show --stat 540367a` 现跑＝写集恰四枚：`gateway/collector_proxy.py`（+77/-…）／`gateway/gate_registry.py`（+9）／`tests/selftest_consume_legs.py`（+10）／`tests/selftest_proxy.py`（+11）＝四枚全在租约笔一 path_globs 射程（collector_proxy/gate_registry exact＋tests/** _glob）✓
- 租约外零写＝diff 名册零第五枚✓；`git diff HEAD 540367a -- gateway/collector_proxy.py gateway/gate_registry.py` 空＝工作树两枚与 commit 逐字节同态✓（HEAD a1ee277 仅装配笔）。
- untracked 一枚 `tests/spike_ws_bridge.py`（mtime 12-15 03:16＝早于本施工笔）＝B-UNIGW-8188-HANDLER S-3 先行验证件（文件头白纸自述）＝非 540367a 写集非 GATEACCT 产物＝入备注 N5 归主理处置。

### V-2 代码形状复核＝绿（四要点逐款现读）
1. **_gate_account 单点写**＝定义 :1886（类内）；`recorder.write` 全册现跑计数＝门路唯一产点 :1920（在包装 finally 内）＋LLM 面 :2571 现势零触（diff 零行）＝POST 门分流支 :2348／GET 门分流支 :2716 两腿共用同一包装调用＝**禁两腿各写成立**（两腿各写＝两枚 recorder.write＝现册不存在该形制）；t0 前置于分发/relay 前（:1913 `t0 = time.monotonic()` 在 try 前首行区）✓；fail-soft＝finally 内再兜一层吞一行归因永不 raise（:1930-1933）✓。
2. **gate_registry 甲案在册插键**＝register_gate :277-286 现读＝`_DOORS[gate_key] = {"gate_key": gate_key, "target": …}` insert-only 首位插键＋判词三条随注白纸在册；**door_roster :623-636 现读**＝快照逐键构造 `{target,prefixes,kind,open}`＝`gate_key` 键不入快照＝只读面零破坏直证✓；**_entity_shape :207 现读**＝校验入参实体 dict（非在册 dict）＝形状闸零撞✓；乙案反扫私有面＝码面零在场（无 `_DOORS` 反扫腿）✓。
3. **send_response 覆写两约束**＝类内覆写 :1860-1862＝`self._resp_status = code` ＋ `super().send_response(code, message)` 双参完整转发（insert-only·标准库出口语义零改写）；类属性初值 None :1845；**约束①**＝包装首行 `self._resp_status = None` 复位（:1912 具名注「防 keep-alive 上笔残值串账」）✓；**约束②**＝写行时仍 None → `"status": st if st is not None else "no_response"`（:1926 字符串沿票 §一② 闭形）✓；三出口汇聚现读＝`_send_fixed` :2128 `self.send_response(status)`／`_start_chunked` :2144 同／ws 101 直调 :2071＝全汇覆写点✓。
4. **/ws 零记白纸**＝包装 docstring 白纸注释（:1898-1901）＋`if st != 101` 守卫具名注（:1917）＋GET 分流支随注（:2713-2714）三处在场✓；`send_response(101` 全册现跑计数＝**1**（唯一产点＝_gate_dispatch upgrade 臂）＝守卫无误杀面✓；门路异常臂（502 系）全经 `_send_fixed` 落 `_resp_status`＝status 采集闭形✓。

### V-3 G-A5 全册回归（anaconda `C:\ProgramData\anaconda3\python.exe` 现跑）＝绿·零新增红
consume_legs **12/12**（含 C8 五钉对钉臂本体在绿内）＋gate_registry **8/8**＋proxy **94/94**＋plugin_registry **45/45**＋comfy_split_parity **51/51**＋watchdog **63/63**＋observability_container **22/22**＋watch_guard_contract **22/22**＋daily_report **20/20**＋seq_leg **8/8**＋bzone_hooks **7/7**＋env_profile **17/17**＋keys_pull **11/11**＋llm_probe **6/6**＋monitor **81/81**＋registry **6/6**＋meter_exit 收尾段 **[PASS] g6 exit 0**＋gateway_status **18/18**＝基线全绿口径＝**零新增红**✓（meter_exit 清理腿删 `.scratch/TK-METEREXIT-SYM-20261212-1/guard` 被本机权限闸拒＝环境层先验在册沿回执 §六同款＝本席未绕闸未重试＝入备注 N4）。

### V-4 G-A2 记账零污染复算＝绿（只读现跑·不看绝对值）
- 现读 `data/requests-2026-12-15.jsonl` 全册 3170 行＝req 面（`not r.get("kind")`）3144 行＋kind 面 26 行；
- daily_report :141-143 现腿口径复算：req 面四值 `(gen=5,501,950／gen_ms=64,700,849／prompt=306,616,227／new_prompt=15,842,852)` vs 全体行四值 `(5,501,950／64,700,956／306,616,227／15,842,852)`＝**gen/prompt/new_prompt 逐值恒等**＝gen_ms 差 −107ms 只在全体面（gate 行 gen_ms 不入 req 聚合）＝diff 只 events 面✓（工程席基线绝对值随流量漂移＝本席以 req vs 全体两口径自对等为准＝口径白纸随登）；
- gate 行 26 枚 token 键（gen/prompt/cached/new_prompt）在场性现跑＝**零命中**✓；gate 行键并集＝`{fp,gate_kind,gen_ms,ip,kind,method,plugin_id,route,seq,src,status,ts}`＝新键只 **plugin_id/gate_kind/gen_ms/kind 四枚**（seq 现制 seq_leg 面/ts/src/method/route/fp/ip/status 与现册同名同实）✓；
- daily_report.py `git diff 540367a~1 540367a -- reporting/daily_report.py`＝空＝过滤腿 :141 `req = [r for r in rows if not r.get("kind")]` 现读在场**未被改动**✓。

### V-5 G-A3 越权面零动复跑＝绿
- 不带 key `POST /prompt`（8080 现网无害夹具请求）＝**401**＋body 字节面与 `_AUTH_401_BODY` 恒等现跑✓；rejects 册 50→**51**（+1 行 auth_reject）；requests 册 3172→**3172 零新增**✓；
- `_AUTH_ALLOW` :1179／`_PROBE_ALLOW_ROUTES` :1190 现读＝闭集名册与票 rev-2① 面值同（diff 面零触）＝零扩✓；顶闸先于门分流构造零动（POST :2312 闸在前、门问讯 :2340 在后现读）✓；
- 附直证＝无 key `GET /ws` 亦 401＋rejects 册 route "/ws" 行在场（seq=70）＝门前面腿现律✓。

### V-6 G-A1 门命中行在场＋G-A4 册零行＝绿
- **G-A1**：现册 tail 直证 kind 行制行在场＝POST /prompt 200 行 `{kind:"gate", method:"POST", route:"/prompt", fp:"b9734232", plugin_id:"comfy-split-facade", gate_kind:"handler", status:200, gen_ms:14}`＋GET /history/<pid> 24 轮询行同制（plugin_id/gate_kind/status/gen_ms 键齐）✓；fp 与回执 §四焚后登记 key fp8 对位✓；route 面值闭集＝`{"/prompt","/history/…"}`＝**query 不入账**直证✓；另一枚 POST /prompt `status:401` 行＝门面腿拒样（facade key not registered）经 send_response 采集入册＝handler 非 2xx status 采集活证（非缺陷＝形状直证）；服务腿册 `facade_task_metering.jsonl` 两腿行沿册＝任务级零入内核册白纸沿票 §一①（grep 内核册任务级键零在场＝gate 行键并集已证）。
- **G-A4**：现册 route "/ws" 行计数现跑＝**0**✓（该窗工程席 101 活体握手＋本席无 key 401 笔均已发生＝零行跨印证）；白纸注释三处在场见 V-2④；101 唯一产点现跑计数＝1✓；口径登记＝101 活体握手本席 QA 窗未亲再跑（再跑需种 key＝触 key 面违只读红线＝承工程席夹具窗直证＋B-UNIGW-8188-HANDLER 终局验收（#62）既验 ws 链＝册零行＋码面两臂系本席亲测）。

### V-7 C8 钉对位现算比对＝绿
- `selftest_consume_legs.py` ZERO_TOUCH 现读两钉面值＝proxy `775a9b80c94ea38e89eb81d1b5e00cde8cde7da1`/2991＋gate_registry `30de95b1fa36df343f436e8b01d4e7d45e3641fe`/651＝**与回执 §二面值逐字符恒等**✓；
- 本席现算＝`git hash-object` 两枚＝`775a9b80…`/`30de95b1…` 恒等＋行数现跑（rb 行计数＝与 c8 校验腿同形制）＝2991/651 恒等✓；commit 内 blob＝`git rev-parse 540367a:…` 同值＝钉＝载荷后现值＝**对位滚钉非弱化**（随修注白纸在册＝形制沿 OBSFIX/NEEDLE/CTKEYS 先例）；其余三钉（plugin_registry/hook_registry/observability_container）零触（diff 零行）✓；c8 校验腿本体在 V-3 12/12 绿内。
- 口径勘注＝派工文书「sha256+行数」措辞 vs C8 机构实际面＝`git hash-object`（blob sha1）＋行数＝机构真源沿 OBSFIX/CTKEYS 收口件同款（回执面值与该机构面恒等）＝登记级非缺陷。
- 随修针面复核＝selftest_proxy keydist `callsites`/`view_sites` 3→4＋WLRETIRE `identites` 3→4＝本席现跑 grep `key_identity(authv, cfg, client_ip(self))` 计数＝**4**／`cfg, client_ip(self))`＝**4**／old 形制照钉 0 在 94/94 绿内＝族针随册非弱化✓。

## 备注（入案不阻断）

- **N1 状态链缺口归主理**＝该票 states.json 现读 state=1（ticket_established）＝节点 2/3 签字链未在册＝工程席迁移呈 REJECT rc=2 如实留痕（沿 CTKEYS 判例形制）＝本件＝节点4 验收结论输入件＝推态归主理按签链补跑＝非码面缺陷。
- **N2 docs 随修段未落**＝票 §二 代写通道（docs/unigw-architecture.md 记账段补一行）现读 grep「kind 行制」零命中＝回执已如实随报候主理/架构通道处置＝非工程席写面＝登记级。
- **N3 现场滚码中断窗 ≈9 秒**＝回执 §四自报（08:31:21–08:31:30 看护重拉）＝滚码换码窗固有工序沿册＝服务现势在岗（本席 401 夹具笔现网活证）＝登记级。
- **N4 环境层先验残留在册**＝selftest 自带清理腿删 `.scratch/TK-METEREXIT-SYM…/guard`、`.scratch/OPS-1123-GWSTATUS` 被本机权限闸拒＝先验在册非本票产物＝本席两轮遭遇均未绕闸＝候主理处置沿回执 §六。
- **N5 untracked `tests/spike_ws_bridge.py`**＝B-UNIGW-8188-HANDLER S-3 spike 验证件滞留工作区（tests/ 面＝非 .scratch 落位）＝非 GATEACCT 写集＝候主理裁定去留（删除或入册）。
- **G-A6 闭态格＝口径白纸格不判红**＝回执如实登记「未跑摘 runtime 臂」（服务在线不造闭态扰动）＝票 G-A6 白纸「夹具读数留册即可」在册＋§一③ 闭态落穿现 LLM 面记账腿零改现读直证（:2571 现势＋diff 零触＋门落穿路 `return self._pass_post(body)` / GET relay 零改）＝与闭态白纸对等✓。

## 观察项移交（登记·非判据）

- 门面 handler 若返回 fixed status＝字面 101（非 upgrade 臂）会被零记守卫吞行＝现申报面闭集三形状无该形制＝YAGNI 级观察不预建。
- 本窗 gate 行 26 枚全夹具/探针笔＝巡检走 `_PROBE_ALLOW_ROUTES` 豁免不入门＝门流量量级白纸沿票 §一⑤ 无刷屏直证。
- /ledger-recent 面 raw 分页不滤 kind＝该页出 gate 行（现制口径如实＝回执已白纸随登＝报表 req 面零污染另证于 V-4）。

## 席位申报

- 判词归签字席＝本件为节点4 独立验收结论输入件；收口（登记件＋DECISIONS＋MANIFEST＋推态）归主理笔。
- 本席全程只读：零改码零 add 零 commit；判词件落 `.collab/audits/` 不 commit＝host 收口笔带（沿先例）。
- 现场红线遵守＝8080/看护/三腿/8787 零触碰（只读＋无害 401 夹具笔）；config/key 面零改零种零焚。

（节点4 独立验收判词·完）
