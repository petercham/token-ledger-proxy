# 完工回传（回流四型＝完成）TK-UNIGW-GATEACCT-20261215-1

- 席位＝engineer（工程席·一票一新鲜实例＝engineer-2）·回流时戳＝2026-12-15（施工笔当轮）
- 票面真源＝`.collab/tickets/TK-UNIGW-GATEACCT-20261215-1-gate-ledger-leg.md`（rev-2 现读起笔＝票体四字段零改＝如实申报）
- 租约对钉（两笔 ts＋hash 行随回执白纸）：
  - 笔一＝leases.jsonl `"ts": "2026-12-15T00:15:13Z"`·lease hash `841c3f1d34e38d5c244d0454bf025517ea185e6d622b45d0bf46763dcdac4d53`·countersign `architect:7a89d5e59167a613`·path_globs＝["gateway/collector_proxy.py","gateway/gate_registry.py","tests/**"]
  - 笔二＝leases.jsonl `"ts": "2026-12-15T00:15:17Z"`·lease hash `061b4f085f482dd075d9c8cb8068590bd164faba0615038aea0ca78a779399ba`·countersign `architect:c855c08d7c6b7148`·path_globs＝[".collab/returns/engineer/"]
- 起笔现读＝ANCHOR `4149bf1`（seat-permissions engineer 行注入笔＝转正轮 ANCHOR 21d2c9c 之后只前进该装配笔）；起笔跟踪面零脏（untracked 枚＝裁面/回执/票面/preseed 备份等＝写域外或他席＝零触碰零 add）
- 起笔基线读数（与派工文书恒等✓）＝requests 册 2516→现场复跑现读持续增长（滚码前最后快照 2901 行／seq 尾 6372／kind 零命中）；daily_report 内存复算基线（滚码前现读）gen=5,222,130／gen_ms=60,453,695／prompt=283,558,374／new_prompt=14,664,026（派工文书值 gen=4,605,596… 系 00:15 窗读＝当日服务在线持续增长＝口径随登）；8080 pid=56940 在场✓
- claim 登记表零引用＝投递前对账槽行不适用＝如实申报（本回执主张出处＝仓内现读＋命令现跑读数）

## 一、写集自证（`git show --name-only 540367a`＝恰四枚·全在笔一租约面内）

```
gateway/collector_proxy.py        (_gate_account 单点写包装＋send_response 覆写两约束＋两门分流支收口改线＋/ws 零记白纸)
gateway/gate_registry.py          (甲案＝register_gate 在册 dict insert-only 插 "gate_key": gate_key)
tests/selftest_consume_legs.py    (C8 对位滚钉两枚＋随修注)
tests/selftest_proxy.py           (keydist＋WLRETIRE 族针 3→4 随修注)
```

写域外零写入＝零申报（docs/ 随修段＝票 §二「代写通道」＝非本席写面＝未写＝候主理/架构通道处置随报）。

## 二、交付笔

- commit＝`540367ad9bbbb3b9d87da4232908724ddb57d297`（署名 engineer）
- 完工 HEAD＝`540367a`（`git rev-parse --short HEAD` 现跑）
- C8 滚钉面值：collector_proxy `746846ad…`/2926 → `775a9b80c94ea38e89eb81d1b5e00cde8cde7da1`/2991；gate_registry `9e007e88…`/644 → `30de95b1fa36df343f436e8b01d4e7d45e3641fe`/651（甲案同形滚＝载荷后现值现算＝随修注入 tests 件白纸＝合法改码非弱化＝零回改承诺对象沿 OBSFIX/NEEDLE/CTKEYS 先例形制）
- selftest_proxy 族针随册＝keydist `callsites`/`view_sites` 3→4＋WLRETIRE `identites` 3→4＝_gate_account 第四枚正格调用点沿现册 `key_identity(authv, cfg, client_ip(self))` view 形制（intent「每调用点携 client_ip＋零 old 形」保持＝old_sites 照钉 0）

## 三、形制落点（对票 §一＋rev-2② 裁面逐款）

1. **甲案落码**＝`register_gate` 在册 `_DOORS[gate_key]` 首位插 `"gate_key": gate_key`＝身份载体键随注三条判词在册（door_roster 逐键构造零触＝只读面零破坏；_entity_shape 校验入参非在册 dict＝形状闸零撞；乙反扫驳回／丙 bootstrap 不采）。
2. **单点记账律**＝`_gate_account(gd, route, authv, body)` 单点写包装＝POST（:2342 附近）/GET（:2712 附近）两门分流支共用＝finally 收口经 `self.recorder.write` 写一行＝禁两腿各写沿 :2508 先例；t0 前置于分发/relay 前。
3. **send_response 覆写两约束落位**＝类内 insert-only 覆写存 `self._resp_status`＋`super().send_response(code, message=None)` 双参完整转发；约束①＝门分支进入即 `self._resp_status = None` 复位（包装首行＝keep-alive 复用防串账）；约束②＝写行时仍 None（dispatch 早退臂）→ status 记 `"no_response"` 字符串沿票 §一② 闭形。
4. **行制**＝`kind:"gate"`＋{ts,src,method,route(path 原值不含 query＝query 不入账),fp,ip,plugin_id(门键经在册 gate_key 正门取),gate_kind("handler"|"url"),status(int 或 error 字符串沿现制),gen_ms}＝新键只 plugin_id/gate_kind/gen_ms/kind 四枚✓（gen_ms 沿现 LLM 册同名键）；带 kind 行天然归 events 面＝token 统计零污染真源＝现读直证见 §四 G-A2。
5. **/ws upgrade 零记白纸**＝`_resp_status == 101`（101 唯一产点＝upgrade 臂）→ 零行；包装 docstring 白纸注释在场（沿 do_GET 透传零记先例 :2578-2580 具名区分＝透传 GET 零记不变＝本票只记门命中 GET）＋分流支随注白纸。
6. **闭态/越权面零动**＝door_hit None→upstream 现 LLM 面记账腿现势零改；401 拒行仍 rejects 册现律；`_AUTH_ALLOW`(:1179)/`_PROBE_ALLOW_ROUTES`(:1190) grep 零扩（diff 面零触✓）。
7. **fail-soft**＝Recorder 现制之外包装 finally 再兜一层吞一行归因＝记账腿永不 raise 破请求腿。

## 四、G-A 逐格读数（QA 独立复跑前＝本席申报载体，不自判合格）

现场滚码实绩＝撤 56940（08:31:21 taskkill）→看护 08:31:24 检出 DOWN 按新码重拉 pid=36108（anaconda3 python＝与旧单点同载体）→08:31:30 8080 服务恢复（401 字节面正常应答）＝**服务中断窗 ≈9 秒**（如实报）。

| 格 | 判据 | 读数 | 判定 |
|---|---|---|---|
| G-A1 | 夹具一笔成功提交→内核册 POST /prompt＋GET /history 两行 kind 制在场 | 夹具 EmptyImage→SaveImage 经 8080＝prompt_id `5f923a49e6244f76b27be6a24215fbd5` POST 200→`{"kind":"gate","method":"POST","route":"/prompt","fp":"b9734232","plugin_id":"comfy-split-facade","gate_kind":"handler","status":200,"gen_ms":14}`＋GET /history/<pid> 同制行（24 轮询各一行）；服务腿 metering submit/close 两腿行在场（outcome=done lat_s=2.0 legs=[["full",1101]]）；prompt_id grep 内核册＝任务级零落（白纸✓＝只 route 面值行含 pid 于 route 串内） | 直证在册 |
| G-A2 | 报表 token 段对等＝kind 行不入 req 面 | 只读复算法（daily_report :141-142 现腿归因）＝当日册 req 面 token 四值 (5,264,190／61,032,541／289,019,627／14,866,727) vs 全体行四值 (5,264,190／61,032,648／289,019,627／14,866,727)＝gen/prompt/new_prompt **逐值恒等**＝gen_ms 差 −107ms 只在全体面（gate 行 gen_ms 不入 req 聚合＝diff 只 events 面✓）；gate 行零 token 键（gen/prompt/cached/new_prompt 在场性＝False）✓；/ledger-recent 页现制＝raw 分页不滤 kind＝该页 50 行窗出 gate 行 14 枚＝白纸随登（现制口径如实） | 直证在册 |
| G-A3 | 不带 key 打 /prompt＝401＋rejects 一行＋requests 册零新增该行 | 401＋WWW-Authenticate 在场；rejects 册 48→49（该行 seq=65 末行现读）；requests 册行数 2969→2969 零新增；`_AUTH_ALLOW`/`_PROBE_ALLOW_ROUTES` grep 零扩 | 绿 |
| G-A4 | /ws 握手绿＋册零行＋码面白纸 | 101 Switching Protocols＋Sec-WebSocket-Accept sha1/GUID 现算恒等✓；握手前后 requests 册行数零增；白纸注释随码在场 | 绿 |
| G-A5 | 回归点名全绿＋tests/ 不新增红 | consume_legs **12/12**＋gate_registry **8/8**＋proxy **94/94**＋plugin_registry **45/45**＋parity **51/51**＋watchdog **63/63**＋obs_container **22/22**＋watch_guard_contract **22/22**＋daily_report **20/20**＋seq_leg 8/8＋bzone_hooks 7/7＋env_profile 17/17＋keys_pull 11/11＋llm_probe 6/6＋monitor 81/81＋registry 6/6＋meter_exit 全 PASS（清理段见 §六）＝**零新增红** | 直证在册 |
| G-A6 | 闭态臂口径白纸 | 本窗未摘 runtime（服务在线＝不造闭态扰动）＝夹具期门表现势＝handler 开态；闭态白纸口径沿票＝夹具读数留册即可不判红＝如实登记「未跑摘 runtime 臂」 | 如实登记（未跑＝口径白纸格） |

- 门表 kind=handler 确认：现场 pid=36108 装载＝B-UNIGW-8188-HANDLER S-2 后 8189 独立进程退场形制（GATE-20261214 旧「url 门 TCP 探针」归因行属 00:48 旧进程 era＝新码进程 std 走 NEW_CONSOLE 不落 collector-proxy.log＝该 log 停 12-06 沿册）；**活体正证**＝G-A1 直证行 `gate_kind:"handler"`＋`plugin_id:"comfy-split-facade"`＋status 200 全链＝门表 kind=handler opened 在场实锤；401 门面腿拒样透传（`facade key not registered`）＝handler 分发活证。
- key 面（阅后即焚沿 DECISIONS:877 先例）＝自造 raw key fp8 **b9734232** 种双册（auth-keys＋facade_keys）→用毕 preseed 副本回写→postseed sha256 逐字节恒等（auth-keys `723194b7…501b0e`／facade_keys `d48ff5c1…0a226` 与种前同值）→焚后反证＝同 key GET /history＝**401**；明文 testkey.txt 已焚（只留 fp8 登记）；直证物留册 `.scratch/TK-UNIGW-GATEACCT-20261215-1/`。

## 五、迁移登记如实呈（脚本现跑）

`state-transition.py --ticket TK-UNIGW-GATEACCT-20261215-1 --from 4 --to 5 --kind signoff --sign 工程师交付签 --return-type 完成` 现跑＝**REJECT rc=2「当前态=1 与请求离开态=4 不符」**（呈报事件已入 ledger.jsonl＝脚本日志互验面在场）。

原因白纸＝states.json 现读该票 state=1（ticket_established seq=100 hash `2d28f82cf5bc…`）＝节点 2/3/4 签字链（产品/架构/QA 签）未在册＝本席无他席签字权不得伪造签字链推态（零裁量面＝呈拍归主理）。沿 CTKEYS 判例＝seq 95/96 该票同形两拒在册、其现势仍 state=1＝执行席义务面＝**本回执＝完成型回流件落盘**（四型闭集＝完成）＋迁移登记候主理按签链补齐后续跑；本席不连发照旧（R-2 语义＝同形单次呈已留痕）。

## 六、边界申报与运行残留

- 越界零申报＝四枚写笔全在笔一租约 path_globs；回执落笔二租约面；`.scratch/TK-UNIGW-GATEACCT-20261215-1/` 夹具面沿票 rev-2③ 白纸（不入租约＝write-guard 验证运行重定向纪律）。
- 运行残留如实报：selftest_meter_exit/selftest_gateway_status 收尾自清理删除动作被本机权限闸拒（SAFE_DELETE_BULK_CONFIRM_REQUIRED＋Permission rejected）＝`.scratch/TK-METEREXIT-SYM-20261212-1/guard`、`.scratch/OPS-1123-GWSTATUS` 残留在册＝非本席产物（selftest 自带清理腿被闸）＝本席未绕过＝候主理处置；本票自有 `.scratch/TK-UNIGW-GATEACCT-20261215-1/`（留证件＝preseed/postseed/history/ga1 读数）随验收闭窗后可删。
- docs 随修段（票 §二 记账段补一行）＝代写通道非本席写面＝未写＝随报候处置。
- 现场窗＝8080 中断 ≈9 秒（08:31:21–08:31:30）＝滚码换码窗唯一中断段；G-A 夹具笔后续真实 LLM 流量正常入册（req 面持续增长直证）。
- 门流量量级白纸复核＝本窗 gate 行 26 枚＝全部夹具/探针笔（巡检探针走 `_PROBE_ALLOW_ROUTES` 不入门＝零刷屏✓）。
