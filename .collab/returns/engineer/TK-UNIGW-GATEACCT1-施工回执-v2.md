# 完工回传（回流四型＝完成）TK-UNIGW-GATEACCT-20261215-1（换窗重做笔 v2）

- 席位＝engineer（工程席·一票一新鲜实例＝eng-rework·D-20261215-SEATVOID 换窗重做窗）·回流时戳＝2026-12-15（本施工笔当轮）
- 票面真源＝`.collab/tickets/TK-UNIGW-GATEACCT-20261215-1-gate-ledger-leg.md`（rev-2 现读起笔＝票体四字段零改＝如实申报）
- 换窗白纸＝原窗生产笔 `540367a`（QA 节点4 绿7黄0红0 已收口 9251e38）经用户裁定 D-20261215-SEATVOID 判窗不可观测无效，由主理 revert＝回滚笔 `f944263`；本回执＝重做窗完工件（v2）
- 租约对钉（两笔 ts＋hash 行随回执白纸）：
  - 笔一＝leases.jsonl `"ts": "2026-12-15T02:04:32Z"`·lease hash `841c3f1d34e38d5c244d0454bf025517ea185e6d622b45d0bf46763dcdac4d53`·countersign `architect:7a89d5e59167a613`·path_globs＝["gateway/collector_proxy.py","gateway/gate_registry.py","tests/**"]
  - 笔二＝leases.jsonl `"ts": "2026-12-15T02:04:25Z"`·lease hash `061b4f085f482dd075d9c8cb8068590bd164faba0615038aea0ca78a779399ba`·countersign `architect:c855c08d7c6b7148`·path_globs＝[".collab/returns/engineer/"]
- 起笔现读＝HEAD `f944263`（两 revert 笔已入场＝91c4210 BATPY 撤＋f944263 GATEACCT 撤）＝collector_proxy 2926 行／gate_registry 644 行＝pre-540367a 形状确认；起笔跟踪面 untracked 三枚（他席验收件/回执/spike 测试件）零触碰零 add
- 可观测纪律（派工文书随登）＝落码完成/C8 绿/全册 selftest 读数/滚码窗/逐格读数各步 SendMessage(main) 回传在途＝全程无长静默段
- claim 登记表零引用＝投递前对账槽行不适用＝如实申报（本回执主张出处＝仓内现读＋命令现跑读数）

## 一、写集自证（`git show --name-only cad991b`＝恰四枚·全在笔一租约面内）

```
gateway/collector_proxy.py        (_gate_account 单点写包装＋send_response 覆写两约束＋两门分流支收口改线＋/ws 零记白纸)
gateway/gate_registry.py          (甲案＝register_gate 在册 dict insert-only 插 "gate_key": gate_key)
tests/selftest_consume_legs.py    (C8 对位滚钉两枚＋随修注)
tests/selftest_proxy.py           (keydist＋WLRETIRE 族针 3→4 随修注)
```

写域外零写入＝零申报（docs/ 随修段＝票 §二「代写通道」＝非本席写面＝未写＝候主理/架构通道处置随报）。

## 二、交付笔与重做窗对钉法（换窗自证＝非 cherry-pick）

- commit＝`cad991b`（署名 engineer·标题含票号＝全文见 commit message）
- 重做窗落码＝从 f944263 基线三段刀面（甲案键／_gate_account 单点包装＋send_response 覆写两约束／族针随修）独立落定＝落码后 `git hash-object` 现算＝collector_proxy `775a9b80c94ea38e89eb81d1b5e00cde8cde7da1`／gate_registry `30de95b1fa36df343f436e8b01d4e7d45e3641fe`＝与 C8 随修注面值及 540367a blob 恒等＝`git diff f944263..cad991b` 只含四枚租约面文件（＝载荷形制复现白纸在册）
- C8 滚钉面值：collector_proxy `746846ad…`/2926 → `775a9b80c94ea38e89eb81d1b5e00cde8cde7da1`/2991；gate_registry `9e007e88…`/644 → `30de95b1fa36df343f436e8b01d4e7d45e3641fe`/651（甲案同形滚＝载荷后现值现算＝随修注入 tests 件白纸＝合法改码非弱化＝零回改承诺对象沿 OBSFIX/NEEDLE/CTKEYS 先例形制）
- selftest_proxy 族针随册＝keydist `callsites`/`view_sites` 3→4＋WLRETIRE `identites` 3→4＝_gate_account 第四枚正格调用点沿现册 `key_identity(authv, cfg, client_ip(self))` view 形制（intent「每调用点携 client_ip＋零 old 形」保持＝old_sites 照钉 0）

## 三、形制落点（对票 §一＋rev-2② 裁面逐款）

1. **甲案落码**＝`register_gate` 在册 `_DOORS[gate_key]` 首位插 `"gate_key": gate_key`＝身份载体键随注三条判词在册（door_roster 逐键构造零触＝只读面零破坏；_entity_shape 校验入参非在册 dict＝形状闸零撞；乙反扫驳回／丙 bootstrap 不采）。
2. **单点记账律**＝`_gate_account(gd, route, authv, body)` 单点写包装＝POST/GET 两门分流支共用＝finally 收口经 `self.recorder.write` 写一行＝禁两腿各写沿现 LLM 面先例；t0 前置于分发/relay 前。
3. **send_response 覆写两约束落位**＝类内 insert-only 覆写存 `self._resp_status`＋`super().send_response(code, message=None)` 双参完整转发；约束①＝门分支进入即 `self._resp_status = None` 复位（包装首行＝keep-alive 复用防串账）；约束②＝写行时仍 None（dispatch 早退臂）→ status 记 `"no_response"` 字符串沿票 §一② 闭形。
4. **行制**＝`kind:"gate"`＋{ts,src,method,route(path 原值不含 query＝query 不入账),fp,ip,plugin_id(门键经在册 gate_key 正门取),gate_kind("handler"|"url"),status,gen_ms}＝新键只四枚✓；带 kind 行天然归 events 面＝token 统计零污染真源＝现读直证见 §四 G-A2。
5. **/ws upgrade 零记白纸**＝`_resp_status == 101`（101 唯一产点＝upgrade 臂）→ 零行；docstring 白纸注释在场（沿 do_GET 透传零记先例口径具名区分）＋分流支随注白纸。
6. **闭态/越权面零动**＝door_hit None→upstream 现 LLM 面记账腿现势零改；401 拒行仍 rejects 册现律；`_AUTH_ALLOW`(:1179)/`_PROBE_ALLOW_ROUTES`(:1190) grep 零扩（diff 面零触✓＝`git diff` 该两面命中 0）。
7. **fail-soft**＝Recorder 现制之外包装 finally 再兜一层吞一行归因＝记账腿永不 raise 破请求腿。

## 四、G-A 逐格读数（QA 独立复跑前＝本席申报载体，不自判合格）

现场滚码实绩＝撤 36108（10:15:06 taskkill 单点）→看护 10:15:08 按新码重拉 pid=44352（anaconda3 python 同载体）＝**服务中断窗 ≈2 秒**（如实报·登记级秒位✓）；三腿 1101/2001/3001＋8787 全程零触在岗。

| 格 | 判据 | 读数 | 判定 |
|---|---|---|---|
| G-A1 | 夹具一笔成功提交→内核册 POST /prompt＋GET /history kind 行在场＋key fp 阅后即焚 sha256 恒等 | 夹具 EmptyImage→SaveImage 经 8080 两轮（10:16 轮 prompt_id `a3be3bc476ae47eb95a52f4b35f493c0`／10:19 轮 `720c831ea681476aa6663a7de0cf19b3`）＝POST 200＋内核册行 `{"kind":"gate","method":"POST","route":"/prompt","fp":"e800f999","plugin_id":"comfy-split-facade","gate_kind":"handler","status":200,"gen_ms":31,"seq":7296}`＋GET /history/<pid> 同制行在场（两腿各成行）；服务腿 metering submit/close 两腿行在场（如实随登：本轮 close 腿 `outcome=error lat_s=0.2 legs=[]`＝服务腿任务级面读数非本票验收判据＝G-A1 判据＝POST 200 成功提交＋两 kind 行在场＝在场✓；原窗同夹具 done 形制在册 v1 §四）；prompt_id 任务级零落内核册（白纸✓）；key 面＝自造 raw fp8 种双册→用毕 preseed 回写→postseed sha256 恒等（auth-keys `723194b7…501b0e`／facade_keys `d48ff5c1…0a226` 与种前逐字节恒等）→焚后反证同 key GET /history＝401；明文零留盘（rawkey.tmp 即焚） | 直证在册 |
| G-A2 | 报表 token 四值 req vs 全体只读复算恒等＋gate 行零 token 键 | 只读复算（daily_report :141-142 现腿归因）＝当日册 req 面 vs 全体面 (gen 6,373,976＝6,373,976／gen_ms 87,140,098 vs 87,140,268 差 −170ms 只在全体面／prompt 351,976,230 恒等／new_prompt 23,845,799 恒等)＝token 三值逐值恒等＝gen_ms 差值只在 events 面（gate 行 gen_ms 不入 req 聚合＝diff 只 events 面✓）；67 枚 gate 行零 token 键（gen/prompt/cached/new_prompt 在场性＝[]）✓；/ledger-recent 页现制 raw 分页不滤 kind＝白纸随登（现制口径如实） | 直证在册 |
| G-A3 | 不带 key 打 /prompt＝401＋rejects 只增＋requests 册零新增该行 | 401＋`WWW-Authenticate: Basic realm="gateway"` 在场；rejects 册 86→87；requests 册 3874→3874 零新增；`_AUTH_ALLOW`/`_PROBE_ALLOW_ROUTES` diff 面零扩 | 绿 |
| G-A4 | /ws 101＋册零 kind 行＋码面白纸 | `HTTP/1.1 101 Switching Protocols`＋Sec-WebSocket-Accept sha1/GUID 现算恒等✓；握手前后 requests 册该连接 kind 行零增（册同期 +1 行＝他用户 LLM req 面行 fp=514c6a7e kind=null 归因在册＝非 ws 产物）；gate 行 route 含 /ws 命中 0；白纸注释随码在场 | 绿 |
| G-A5 | 全册 selftest 零新增红（anaconda 解释器） | consume_legs **12/12**＋gate_registry **8/8**＋proxy **94/94**＋meter_exit g1..g6 全 PASS＋parity **51/51**＋plugin_registry **45/45**＋watchdog **63/63**＋daily_report **20/20**＋obs **22/22**＋watch_guard **22/22**＋seq_leg 8/8＋bzone_hooks 7/7＋env_profile 17/17＋keys_pull 11/11＋llm_probe 6/6＋monitor **81/81**＋registry 6/6＋gateway_status 18/18＝**零新增红**（解释器＝C:\ProgramData\anaconda3\python.exe 现跑） | 直证在册 |
| G-A6 | 闭态臂格口径白纸（不跑） | 沿 v1 判例＝服务在线不造摘 runtime 扰动＝闭态白纸口径沿票（门落穿 upstream＝现 LLM 面形状）＝夹具读数留册不判红＝如实登记「未跑摘 runtime 臂」 | 如实登记（口径白纸格） |

- 门表 kind=handler 活体正证＝G-A1 直证行 `gate_kind:"handler"`＋`plugin_id:"comfy-split-facade"`＋status 200 全链＝甲案身份键经门 dict 正门取数实锤（plugin_id 非空＝gate_key 键在场消费直证）。
- key 面阅后即焚全程见 G-A1 格（fp8＝e800f999／03d11c62 两枚登记，明文零留盘）。

## 五、迁移登记如实呈（脚本装载态申报）

本仓现读无 `skills/sop/scripts/` 装配面（find 零命中＝脚本归宿主装配面）＝state-transition.py 不可现跑＝如实呈报不伪造登记＝沿 CTKEYS 判例该票 states.json 现势仍 state=1（票面 rev-2① 白纸）＝本席义务面＝**本回执＝完成型回流件落盘**（四型闭集＝完成）＋迁移登记候主理按签链走账。同形呈一次不连发（R-2 语义）。

## 六、边界申报与运行残留

- 越界零申报＝四枚写笔全在笔一租约 path_globs；回执落笔二租约面；`.scratch/TK-UNIGW-GATEACCT-20261215-1/` 夹具面沿票 rev-2③ 白纸（不入租约＝批毕即删纪律随报）。
- `.scratch/TK-UNIGW-GATEACCT-20261215-1/` 本窗自有夹具＝随回执落盘后请求清理（受本机 safe-delete 闸辖＝若拒＝如实随报候主理处置）；他票残留 `.scratch/TK-METEREXIT-SYM-20261212-1/guard`（selftest_meter_exit 自带清理腿被闸在册）非本席产物零触碰。
- config.json 运行件零触✓（写集四枚外零写）。
- 现场窗＝8080 中断 ≈2 秒（10:15:06–10:15:08）＝滚码换码窗唯一中断段；看护/三腿/8787 零杀✓。
- 门流量量级白纸复核＝本窗新增 gate 行 67 枚全部夹具笔（10:16–10:19 窗）＝巡检探针走豁免不入门＝零刷屏✓。
- docs 随修段（票 §二 记账段补一行）＝代写通道非本席写面＝未写＝随报候处置（沿 v1 同笔口径）。
