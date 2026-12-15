# QA 节点4 独立验收判词件 · TK-UNIGW-MMDINT-20261214-1（MMD 内核整合·G 系验收格直证）

- 判词席位＝QA（qa-mmdint-node4·fresh 独立窗·不采信任何回执自读数与前任窗夹具作判据，全部现跑现读；前任窗夹具仅做对比登记）
- 验收对象态＝票 Status=active（本判词为收口输入·不归 QA 滚 Status）
- 判词现跑现场＝主仓 HEAD e41ae31（git 现读）＋插件腿仓 HEAD bb64df4（只读零写·现读）＋ANCHOR（票面头部全串 ea3bbdad…06933）现读验真：cat-file 存在＋subject＝MMDINT-ADJ 落账笔 ✓ 与票面 rev-1 开端读数对位
- 夹具落位＝.scratch/TK-UNIGW-MMDINT-NODE4-QA/4c_* （本窗现跑件·gitignored 在册）
- 总判＝**PASS-with-notes**：G1-G8 八格判绿（逐格条件见下），G2/G3/G7/G8 各带现场态与票面预期差异如实登记；工序序历史时序差如实登记（不构成修票理由·三条判据＋归因白纸）；零修票触发（证伪条件现行面未命中）。
- claim 登记表零引用＝投递前对账槽行不适用＝如实申报（与票 §五 同口径）。

---

## G1 守卫册全绿 ＝ PASS

现跑（anaconda 基座口径 C:\ProgramData\anaconda3\python.exe·全部本窗现跑·exit 码现读）：

| 册 | 结果 | exit |
|---|---|---|
| tests/selftest_plugin_registry.py | 53 passed, 0 failed | 0 |
| tests/selftest_consume_legs.py | 12 checks, 12 green, 0 red | 0 |
| tests/selftest_comfy_split_parity.py | 51 passed, 0 failed（P0 恰 15 枚闭集＋P1 逐枚 blob 恒等＋P2 import 闭包＋P3 行为基线全绿） | 0 |
| tests/selftest_watchdog.py | 70 passed, 0 failed（并票态＝S-7 加项在场绿＝原 48＋S67 新 15＋WDGRACE 重塑 7） | 0 |

点名邻册随跑：selftest_watch_guard_contract 22/22 exit 0；selftest_gate_registry 8/8 exit 0；selftest_llm_probe 6/6 exit 0；selftest_proxy 首跑 88/94（六枚全为 gate 时序族格：fifo order／queue_wait_ms／gate-events 两枚／queued ext／3rd stream heartbeats），复跑 **94/94 exit 0**＝时序敏感 flaky 复跑坐实（沿 S67 回执 93/94→94/94 同款先例＝如实登记非掩盖）。

S-4/S-5/S-7 加项在场直证：consume_legs :32-33 具名 W1/W2/W3 三级链臂＋:409/:442 臂体在场绿；watchdog 册 70 枚含顺序钉／撞名三臂／禁探活两臂（与 S67 笔 1203646 自述格数对位＝现跑非采信）。

与前窗夹具对比登记：4c_* 各册结果与 *_out4b 尾行零差（parity 51／plugreg 53／watchdog 70／consume 12）＝前窗读数与现窗一致＝差异登记＝零。

## G2 写面 exact（子刀逐枚核）＝ PASS（带登记）

现读 git diff --name-only ANCHOR..HEAD = **128 枚**——该区间横跨多票（B-UNIGW-8188-HANDLER／GATEACCT／OBSFACE／FRAMENAN／WDGRACE／CTKEYS／OPS 族），故按票面 G2 语义「子刀逐枚核」执行：

- M-B c605512＝env/profile/stage_timing＋parity 开册＝恰 comfy_split/**＋parity ✓
- M-C 9c53874＝四 py＋三 yaml＋parity ✓
- M-D 0a629f8＝申报/键叶四枚＋parity ✓
- M-E 1cdb9af＝comfy_gateway.py＋parity ✓
- M-F 4f75443＝零码面（DECISIONS＋drafts＋回执治理面）✓
- P4-DECL 41bd4da／P4B d7da0d3＝plugin_declaration.json/.py＋parity（=comfy_split/**＋parity）✓
- S67 1203646＝ledger_watchdog＋selftest_watchdog＝恰 S-6/S-7（候裁③并票态＝写集在册白纸 §②）✓
- MMDINT 全部笔合扫（13 枚具名笔）＝仅触 gateway/plugins/comfy_split/**＋tests/selftest_comfy_split_parity.py＋tests/selftest_watchdog.py＋.collab/** 治理面＝**零越界**

登记一＝S-1/S-2/S-4/S-5 落码归 **CTKEYS 另票**（4fc4530 触 plugin_bootstrap/plugin_registry/consume_legs/plugin_registry 册＝该票写面）＝票面 §② 预列「主仓写面」两枚在 MMDINT 区间未由 MMDINT 笔触＝工序②「CT 票先于/同窗于 S-1」兑现形态＝CTKEYS 独立票已闭（0cb2ebf 节点4 验收笔在册）＝如实登记非违例。
登记二＝S-3 版本针枚（rev17z→rev18a）现读**未滚**＝collector_proxy 现面仍 rev17z（/capabilities 现读直证 rev17z＋selftest_proxy 版本钉格绿）＝候裁④（归 NEEDLE 另票或随票）＝收口面未落＝观察登记（非回归）。
登记三＝与前任窗夹具 g2_diff_names_win4b.txt 对比＝128 vs 127 枚，差＝quoting 转义形制差＋一枚前窗后新治理笔（LEGFAC 票面入册）＝代码面名单恒等。

## G3 禁动面核 ＝ PASS（面值滚更登记）

票面 G3 面值＝ANCHOR 开端读数。现读 blob 对表（ANCHOR→HEAD·短哈希 8 位）：

| 件 | ANCHOR 面值 | HEAD 现面 | 判定 |
|---|---|---|---|
| gateway/hook_registry.py | d66a46bd | d66a46bd | **恒等** ✓ |
| gateway/keys_pull.py | daa6c772 | daa6c772 | **恒等** ✓ |
| gateway/gate_registry.py | bdf90652 | 30de95b1 | 漂移——归因＝**外票**：B案 S-1（56f9584 handler 门形状）＋GATEACCT（cad991b kind 行制）＋b0e2879 日志面＝各票节点4 已闭面在册；**MMDINT 笔零触**（子刀合扫直证） |
| gateway/observability_container.py | a7a335ac | 8ba3e4b2 | 漂移——归因＝OBSFACE 票 ec775bf（另票载荷）；**MMDINT 笔零触** |
| gateway/ledger_watchdog.py | d37e1fb2 | f1c67ed4 | 漂移——**授权态**＝候裁③并票落码（§①′ 白纸「并票则退禁动入写集」＋S67 笔 1203646 具名）＝S-6 在册非违禁动 |

判定口径＝MMDINT 射程内禁动零触（直证）；票面字面 blob 面值系开工轮快照，已被后续独立票合法滚更＝逐枚归因具名登记如上。§④ 条三「内核零 MMD 端口字面」守卫：现跑 grep 内核五件 8188/8189 字面＝命中**全为注释/docstring 内票名引用**（B案票名字样），码面语义零端口字面；ledger_watchdog 消费腿读键不读端口名＝selftest_watchdog 禁探活两臂绿直证。

## G4 现网对读（带 key·现跑）＝ PASS

key 现读自 dispatch 点名的 scratch 对接 key 文件（本件不抄明文·只引文件指针）·对 127.0.0.1:8080 带 x-api-key 头现跑：

- GET /history = **200**／4889B 活数据（直证①症状消失）
- GET /queue = **200**／空队结构体
- GET /system_stats = **200**／1217B（comfyui 实读）
- GET /object_info = **200**／3,960,557B
- GET /facade/status = **200**／264B＝三 vport（1101/2001/3001）open＋upstream_up·in_flight 全 0·role=local-split·last_good=gen-image（MMD 通直证＋三 vport up）

MMD 读面与 8188 现读对拍臂＝**不可现跑**（8188 已退役＝双轨窗已关）＝该臂历史兑现点＝换码窗笔 7a20266（DECISIONS :876「G4 路由格＝带 key 四路 200＝三级链首臂 gate_serve 8189 真通直证」在册）＝登记为随窗已消费非缺失。
SIZEINJ G5 收口格＝已另窗闭（插件仓 bb64df4 收口笔＋判词件 QA-ACCEPT-TK-UNIGW-SIZEINJ-G5.md 在册）＝不重复出图（dispatch 白纸）。

## G5 LLM 侧零回归 ＝ PASS

- 带 key POST /v1/chat/completions = **200**＋真补全体（透传 8787 引擎活链）
- 无 key 探针：GET /history ／ GET /queue ／ POST /v1/chat/completions 三面 = **401** authentication_error＝default-deny 面在场
- GET /capabilities = 200＋rev17z 自报在场
- selftest_proxy 全册复跑 **94/94 exit 0**（首跑六枚 gate 时序格红＝复跑坐实 flaky 沿册登记）

## G6 看护两级对读 ＝ PASS（目标态差登记）

- 看护进程在岗：watchdog pid 12752＋8080 内核 pid 27692（CIM 现读对位 dispatch 面值）
- 最新花名册行（17:02:58 watchdog started）：llm-basalt:8787, llm-strata:8787, comfy-1001:1001, comfy-A:1101, comfy-B:2001, comfy-V6:3001＝顶层引擎模式条目先入册＋**申报组经消费腿进册**（config backend_plugins[0].guard_entries 现读三枚对位）
- **顺序钉直证**：花名册 comfy-A→comfy-B→comfy-V6 与申报面值逐位一致＝组内零重排
- **零双守**：gate-comfy-split 条目＝config/花名册双零命中（摘除在册＝WLDROP d5289be）；comfy 手填 1101/2001/3001 已从顶层摘（550d2e1「摘手填三枚＋comfy-leg 进册」＋config 现读直证）
- 实况对读：1101/2001/3001/8787 现 LISTENING＝roster enabled 项（guards=4＝llm-basalt＋comfy-A/B/V6）与实况一致；comfy-1001/llm-strata enabled=0＝零监听一致
- **ERROR 面**：全量日志 ERROR 83 行·最近一枚＝2026-12-05＝**MMDINT 窗口（12-14/12-15）零 ERROR** ✓
- 登记一＝工序⑤「摘 comfy 手填四枚」现兑现**三枚**＝comfy-1001（enabled=0）顶层残留＝GUARDDECL「只留引擎模式条目」目标态 1/4 未达（非服务态残留＝观察登记候收口窗处置）
- 登记二＝看护日志自报解释器（.venv 路径）vs CIM 现读 pid 12752 命令行＝anaconda 直启——两读法差＝如实登记（换代窗 WDGRACE 收口笔「解释器谱系正常」在册＝非本票射程）

## G7 8188 退役收口直证 ＝ PASS（形态变更登记）

- **8188 端口零监听**：netstat 现读 LISTENING 面无 8188；curl 连接拒（exit 7）＝裁三白纸「不存在真实 8188 服务端口」兑现 ✓
- **MMD 业务经 8080 回归全绿**＝G4 复跑全绿 ✓
- 8189 亦零监听（连接拒）＝登记＝票定 L2「独立回环服务腿」形态已被**后续另票 B案（B-UNIGW-8188-HANDLER-20261215·用户裁定升级）滚为 gate_kind=handler 进程内门**＝config 现读 business_gate＝{gate_kind: handler, gate_target: 127.0.0.1:8188（虚拟身份）, 零 gate_serve}＋8188 身份保留申报面 ✓＝「只剩一个 8080（公网面）」在端口可见面兑现（LISTENING 面：8080 公网＋其余全回环）
- **gate_serve 缺位回退链形态如实登记**：plugin_bootstrap :271-315 三级链在岗（gate_serve 在场→直用／缺 serve→回退 gate_target 面值／俱缺→回退 _config_target_face()）；现 config 缺 gate_serve＝现取 gate_target 虚拟面值＋handler 形状走进程内分派＝回退链代码臂在场（consume_legs W2/W3 臂绿）

## G8 转递防漂移直证 ＝ PASS（漂移归因登记）

现跑逐枚 blob 对表（主仓 HEAD vs 冻结源 插件仓 1d3f4076＝SUPPLYOBJ-MMD-BODY-v1 格一真源）：

- **12/15 枚恒等**（cond_split/env/facade_keys.example/gateway_safety_lines/gateway_tiers/gateway_weights/keyauth/profile/safety_lines/split_graphs/split_rules/stage_timing ✓）
- **3 枚现面漂移·逐枚归因**：
  - comfy_gateway.py fc033632→9506cf0a：MMDINT 收口座现读（git ls-tree 550d2e1）**仍为 fc033632 恒等**＝漂移发生于收口后 OPS/B案窗笔（13f675d windowless 归位＋67f1950/7ab29bb B案 S-2 runtime 形状＝各另票已闭＋parity P1 随修注滚钉在册）
  - plugin_declaration.json aebab42d→c6b23e54／plugin_declaration.py 9dba5a81→87ca15de：＝**本票 P4-DECL/P4B 申报两键对位滚**（票 §② 运行态面白纸射程内合法改码）＋后续另票随修＝parity P1 随钉重编译＝合法改码非弱化（册内随修注白纸具名）
- **本体 fc033632 恒等钉在场**判定＝收口时刻钉在场直证（1cdb9af 落笔＋550d2e1 树面 fc033632）；现面 parity 册钉已随另票滚至 9506cf0a（P1 51/51 绿）＝漂移受治理（随修注＋逐票节点4）＝非裸漂移
- **import 方向机检**：grep import comfy_split 面对内核名册（collector_proxy/plugin_registry/plugin_bootstrap/gate_registry/hook_registry/ledger_watchdog/observability_container/keys_pull/monitor）**零命中**（grep exit 1 直证）＋parity P2 AST 腿 51/51 绿；内核对 comfy_split 仅装载腿两处具名 import（plugin_bootstrap :145/:155）＝**方向单向**＝LLMPROBE G7 先例形制 ✓

## 工序序硬钉·现场态判定 ＝ 不违序（历史时序差如实登记）

- **现场态判定（dispatch 口径）**：工序⑤已到位（8188 零监听＋gate-comfy-split 摘＋手填三枚摘＋申报组接管）＋③④证据齐（G4 现跑全绿＋G6 对读绿）＝**不违序** ✓
- **历史时序如实登记（append-only 不回改）**：工序⑤两动作历史早于④绿——①gate-comfy-split 摘除＝d5289be（12-14 21:36）先于 M-B..M-E 全部转递笔（12-14 22:01 起）＝DECISIONS DEC-HOST-2026-12-14-WLDROP 白纸「摘条目本身无前置依赖（依赖顺序只存在于停 8188 真服务进程一格）＝用户指正成立＝当轮直改」；②停 8188 进程＝用户口令（DEC-HOST-MMDINT-MA「8188 已关」＝工序⑤第一棒已兑现）＝先于③④绿＝**MMD 断供窗 ≈45 分钟**（21:56→00:10 换码窗 G4 四路 200 恢复）DECISIONS :800/:805 如实入账
- **不构成本节点4 修票判红之三判据**（归对应签字席终裁·QA 呈事实）：①动作主体＝用户直裁/口令（DEC-WLDROP＋DEC-MMDINT-MA 两节点在册），票面顺序钉约束的是执行席行为（「③④ 未绿不得动⑤」射程＝席位自主动作＝本窗零证据席位擅动）②后果已闭＝断供窗 45min→换码窗恢复→本窗 G4 复跑全绿③票面 §② 既有「工序序修正呈清」实践先例＝批文/用户裁可滚窗口次序而语义不变
- 登记＝证伪条件「工序⑤先于③④」按字面时间轴曾触发＝但裁决面（用户两节点 DECISIONS）当场改序并接受断供窗口＝收口终裁权归签字席＝本判词呈差不擅裁。

## 灰度回退判据可执行性评估（票 ③ 灰度节）

票面回退判据＝「config 摘 gate_target/gate_serve 键→重启→target 回退 upstream＝现势逐字节对等复原」＝**现势部分可执行·语义已随 B案滚**：现 config 仅 gate_target 一键（gate_serve 缺位态）＋gate_kind=handler——摘 gate_target 键后三级链落「俱缺→回退 upstream」臂（consume_legs W3 恒等钉绿直证臂体在岗）＝回退路径代码面可执行；惟「摘两键复原到 8188 双轨」的历史前提（8188 进程在岗）已随退役永久失效＝回退语义现势＝「MMD 门回退至 upstream 现势＋handler 门摘 kind」＝如实登记＝现窗无 8188 兜底＝回退仅剩代码臂级。

## 现场态与票面预期差异总登记（汇总）

1. 装载形态 L2（独立回环服务腿 8189）→ 现场 gate_kind=handler 进程内门（B案另票＋用户裁定升级＋终局 QA 已闭＝21d2c9c 绿14黄2红0）
2. S-1/S-2/S-4/S-5 由 CTKEYS 另票兑现（票面预列本票写面＝兑现形态差·非违例）
3. S-3 版本针未滚（rev17z 现面＝候裁④收口面未落＝观察）
4. 手填四枚摘三枚（comfy-1001 enabled=0 残留顶层＝目标态 1/4 差）
5. 历史时序⑤先于④（用户直裁归因＋断供窗 45min 已闭＝登记）
6. 看护日志自报解释器（.venv）vs CIM 现读（anaconda）两读法差（非本票射程）
7. 插件腿仓 1d3f407..bb64df4 间声明面滚更（DECLROLL 7843fc3＝9fc4993f 在插件仓现面）＝与主仓 c6b23e54 现面存 contract 面值差＝插件仓台账 2946cf0 已登记「唯一差 contract 面值」＝跨仓声明面差异在册（非本票写面）
8. 前任窗夹具对比＝各册读数与本窗恒等／G2 名单差＝转义形制＋一枚前窗后新治理笔

## 证伪条件逐枚核（票级）

- G4 仍 404＝未触发（全 200）
- G2 越界＝未触发（子刀合扫 exact）
- G5 任一回归＝未触发（复跑全绿＋401 面对位）
- G8 裸漂移＝未触发（漂移三枚全归因具名＋随修注＋随钉）
- 工序⑤先于③④＝历史时序曾触发·用户直裁改序归因在册＝现场态判定不违序（见上节）

## 回执与纪律申报

- 本席写入＝仅本判词件（.collab/audits/ 授权域）＋夹具 .scratch/TK-UNIGW-MMDINT-NODE4-QA/4c_*（gitignored）＝零代码/零 config/零票面写＝不 commit
- 对 8080/看护/comfy 腿只读＝G4/G5 现网读探针＋netstat/CIM 现读＝零写零重启
- key 未外抄入件（引用文件指针）；出网探针仅回环
- claim 登记表零引用＝槽行义务未触发＝如实申报
- 本判词为节点4 输入＝收口/Status 滚更归主理/架构席收口笔
- 敏感值处置申报＝本件成稿过程中一次写入触发敏感内容检测＝用户裁选拒绝对话内分享＝本席未再尝试获取/复述该值＝判词全部以文件指针引用

（判词件完）
