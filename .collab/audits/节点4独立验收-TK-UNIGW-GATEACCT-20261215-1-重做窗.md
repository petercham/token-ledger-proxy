# QA 节点4 独立验收判词 · TK-UNIGW-GATEACCT-20261215-1（重做窗·内核记账腿扩面·kind 行制）

- 验收席＝QA 分票席位（qa-rework 新实例·fresh 视角·不采信工程席自读数）·当轮现跑·2026-12-15
- 换窗白纸＝本窗＝D-20261215-SEATVOID（DECISIONS.md :931-936 现读）用户裁定换窗重做序列③「新 QA fresh 窗重验节点4」；旧窗判词件（qa-gateacct·曾入册 9251e38）已随收口笔被 revert＝69fc633 撤面＝本件＝重做窗唯一有效判词输入
- 被验施工笔＝`cad991b96932c1c96ee135dafbeb59d3802d3c97`（换窗重做笔·标题含票号＋SEATVOID 白纸）
- 票面真源＝`.collab/tickets/TK-UNIGW-GATEACCT-20261215-1-gate-ledger-leg.md`（正文＋rev-2①②③ 全读·§二 写域扩面裁（甲案＋send_response 采可两约束）现读在岗）
- 租约对钉＝`.collab/ledger/leases.jsonl` 现跑 grep 直证：笔一 line 37 ts 2026-12-15T02:04:32Z·hash `841c3f1d34e38d5c…cdac4d53`·countersign `architect:7a89d5e59167a613`·path_globs=["gateway/collector_proxy.py","gateway/gate_registry.py","tests/**"]；笔二 line 36 ts 02:04:25Z·hash `061b4f085f482dd0…99ba`·countersign `architect:c855c08d7c6b7148`·path_globs=[".collab/returns/engineer/"]＝重做窗续租两笔（overlap_waiver 白纸「同票续租 state=1」在册）＝与回执 v2 §头两笔逐字段恒等✓
- 施工回执件＝`.collab/returns/engineer/TK-UNIGW-GATEACCT1-施工回执-v2.md`（只读消费·自报读数供对拍·本件读数为真源）
- 纪律自报＝全程只读＋无害夹具（401 拒样×1 夹具级→rejects 册 88→89 如实随登）；零改码零 add 零 commit 不 push；8080（pid 44352）/看护/三腿/8787 零杀零重启；config/key 面零触；本席夹具面＝无新落盘工件（复算全走 stdin）
- claim 登记表零引用＝投递前对账槽行不适用＝如实申报（主张出处＝仓内现读＋命令现跑读数）

## 总结论

**红 0 · 黄 0 · 绿 6（V-1…V-6 全臂）· 备注 5 · 观察 2 · 总判＝通过（收口门绿）**

## 验收臂逐枚读数（全当轮现跑·不复用工程席读数）

### V-1 写域对账＝绿
- `git show --stat cad991b` 现跑＝写集恰四枚：`gateway/collector_proxy.py`(+77/-…)／`gateway/gate_registry.py`(+9/-1)／`tests/selftest_consume_legs.py`(+10/-2)／`tests/selftest_proxy.py`(+11/-3)＝四枚全在租约笔一 path_globs 射程（两 exact＋tests/**）✓；名册零第五枚✓
- 工作树同态＝`git diff cad991b -- gateway tests` 空＋`git diff HEAD --stat` 空＋`git status --porcelain` 仅 untracked（回执/旧窗残留/spike 件）＝四枚与 commit 逐字节同态✓
- 换窗复现白纸（不判据·对拍面）＝本席 hash-object 现算两载荷 blob 与旧窗 QA 已验值恒等（见 V-3）＝「载荷形制复现非 cherry-pick」成立（commit 消息自述三段自证在册）

### V-2 代码形状＝绿（四要点逐款现读）
1. **_gate_account 单点写**＝定义 :1886 类内；`recorder.write` 门路唯一产点 :1920（包装 finally 内）＋LLM 面 :2571 现势零触（diff 零行）；POST 门分流支 :2348／GET 门分流支 :2716 两腿**共用同一包装调用**＝「两腿各写」形制零在场（现册无第二枚门路 write）＝单点记账律成立✓；t0 前置于分发/relay 前（:1909 try 前）✓；fail-soft＝finally 内再兜一层吞一行归因永不 raise（:1930-1933）✓
2. **gate_registry 甲案**＝register_gate :277-286 diff 现读＝`_DOORS[gate_key] = {"gate_key": gate_key, "target": …}` insert-only 首位插键＋判词三条随注白纸；**door_roster :623-636 现读**＝快照逐键构造只出 {target,prefixes,kind,open}＝gate_key 不入快照＝只读面零破坏直证✓；乙案反扫 `_DOORS` 私有面＝码面零在场✓
3. **send_response 覆写两约束**＝类属性初值 `_resp_status = None` :1845；覆写 :1860-1862 `self._resp_status = code` ＋ `super().send_response(code, message)` 双参完整转发（insert-only）；**旧面白纸**＝`git show f944263:gateway/collector_proxy.py | grep -c "def send_response"`＝0 vs 现面＝1＝覆写为本笔新增直证；**约束①**＝包装首行 :1908 复位 None（防 keep-alive 残值串账）✓；**约束②**＝:1926 `st if st is not None else "no_response"` 字符串沿票 §一② 闭形✓
4. **/ws 零记白纸**＝包装 docstring 白纸注释 :1898-1901＋`if st != 101` 守卫 :1917 具名注＋GET 分流支随注三处在场；`send_response(101` 全册现跑计数＝**1**（唯一产点＝_gate_dispatch upgrade 臂 :2071）＝守卫无误杀面✓；`_AUTH_ALLOW`/`_PROBE_ALLOW_ROUTES` diff 面零扩✓

### V-3 C8 钉现算＝绿
- 工作树现跑 `git hash-object`＝collector_proxy `775a9b80c94ea38e89eb81d1b5e00cde8cde7da1`/2991 行＋gate_registry `30de95b1fa36df343f436e8b01d4e7d45e3641fe`/651 行
- 对位 `tests/selftest_consume_legs.py` :85/:104 两钉面值（sha＋行数）＝**逐字符恒等**✓（随修注合法改码非弱化＝沿 OBSFIX/NEEDLE/CTKEYS 族先例形制）

### V-4 全册 selftest＝绿·零新增红（anaconda `C:\ProgramData\anaconda3\python.exe` 十八册当轮现跑）
consume_legs **12/12**＋gate_registry **8/8**＋proxy **94/94**＋plugin_registry **45/45**＋comfy_split_parity **51/51**＋watchdog **63/63**＋observability_container **22/22**＋watch_guard_contract **22/22**＋daily_report **20/20**＋seq_leg **8/8**＋meter_exit **[PASS] g1…g6 六枚全 PASS**（见备注 N1 环境层清理腿）＋bzone_hooks **7/7**＋env_profile **17/17**＋keys_pull **11/11**＋llm_probe **6/6**＋monitor **81/81**＋registry **6/6**＋gateway_status **18/18**＝**零新增红**✓

### V-5 零污染复算＝绿（只读现跑·当日册）
- `daily_report.py` :141 过滤腿现读＝`req = [r for r in rows if not r.get("kind")]` 在岗未被改（该件最后 commit＝a376461 DAYPROC＝cad991b 写集零含 reporting/）✓
- 当日册现跑复算＝4146 行（req 面 4053＋kind 面 93）；**token 三值 req vs 全体逐值恒等**＝gen 6,647,620＝6,647,620／prompt 371,530,767＝371,530,767／new_prompt 24,366,942＝24,366,942；gen_ms 差 216ms 只在全体面（gate 行 gen_ms 不入 req 聚合＝diff 只 events 面＝构造性不破账直证）✓
- 93 枚 kind=gate 行零 token 键（gen/prompt/cached/new_prompt/decode_tok_s 在场性＝0）✓；kind 分布＝{gate:93} 无杂种✓；route 含 /ws 命中 **0**✓

### V-6 活体格＝绿（现场服务在岗复跑·无害夹具级）
- 册 tail 现读＝滚码后（≥10:15）gate 行 **67 枚**键面齐（ts/src/method/route/fp/ip/plugin_id/gate_kind/status/gen_ms＋seq＝Recorder 现制）＝缺失枚数 **0**；plugin_id=comfy-split-facade·gate_kind=handler·status 分布 {200:92, 401:1}
- 本席现跑无 key `POST /prompt`→**HTTP 401**＋`WWW-Authenticate: Basic realm="gateway"`＋401 body 现制；rejects 册 88→**89**（只增✓）；requests 册 4181→**4181** 零新增（顶闸先于门分流＝401 不入 kind 面直证）✓
- 册 "/ws" 零行（两形 grep 计数均 **0**）✓

## 备注（入案不阻断）

- **N1 meter_exit 环境层清理腿**＝本席现跑该册 g1..g6 六枚全 [PASS]，但脚本收尾 `shutil.rmtree(.scratch/TK-METEREXIT-SYM-20261212-1/guard)` 被本机 safe-delete 闸拒（bulk confirm 闸＝先验在册环境层＝工程席回执 §六同款）＝末行 GREEN tally 不出＝逐 family 读数全绿成立＝零新增红判定不触；本席未绕闸未重试＝该残留面归主理处置（沿旧窗判例 N4 同款）。
- **N2 旧窗失效工件仍盘上**＝`.collab/audits/节点4独立验收-OPS-1215-BATPY-1.md`（旧窗 qa-batpy 判词·untracked）＋`.collab/returns/engineer/OPS-1215-BATPY1-施工回执-v1.md`＋`TK-UNIGW-GATEACCT1-施工回执-v1.md`（旧窗回执）在场＝SEATVOID「标注不删＝append-only」口径＝处置归主理收口/勘正批（失效标注）＝本席零触碰。
- **N3 docs 随修腿未在场**＝票 §二 代写通道行（kind 行制现势描述）随 9251e38 入场又随 69fc633 revert＝现面 `docs/unigw-architecture.md` 无该行＝回执 v2 如实申报「非工程席写面未写」＝候架构席勘正批（SEATVOID 处置序列④）＝登记级。
- **N4 当日册含旧窗滚码期 gate 行**＝08:34-09:5x 窗 gate 行（含 08:34:33 一枚 door-handler 层 401＝fp 在场＝顶闸已过＝门自身鉴权拒＝形状正常）系旧窗码在场期产物＝data/ 运行册 append-only 不随代码 revert 回滚＝白纸口径如实登记＝不构成数据污染（token 面恒等已在 V-5 直证）。
- **N5 untracked spike 件**＝`tests/spike_ws_bridge.py`（B-UNIGW-8188-HANDLER S-3 先行验证件沿旧窗判例 N5）＝非本笔写集＝归主理处置。

## 观察项移交（登记·非判据）

- 门面 handler 若返回 fixed status＝字面 101（非 upgrade 臂）会被零记守卫吞行＝现申报面闭集三形状无该形制＝YAGNI 级观察不预建（沿旧窗观察同款）。
- 本窗（≥10:15）gate 行 67 枚全夹具笔＋他用户 LLM 流量归 req 面＝巡检走 `_PROBE_ALLOW_ROUTES` 豁免不入门＝门流量量级白纸沿票 §一⑤ 无刷屏直证。

## 席位申报

- 判词归签字席＝本件为节点4 独立验收结论输入件（fresh 窗）；收口（登记件＋DECISIONS＋MANIFEST＋签链＋commit 带本件）归主理笔＝本件落盘不 commit＝候收口笔带（沿先例）。
- 现场红线遵守＝8080（pid 44352 anaconda·Win32_Process 现读）/看护/三腿/8787 零杀零重启；config.json 零触；key 面零触；本席零写生产码。
- 本席夹具面＝stdin 现跑不落盘＝无 .scratch 新工件。

（节点4 独立验收判词·重做窗·完）
