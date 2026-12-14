# TK-UNIGW-OBSFIX-20261214-1 缺陷票（薄票）：观察容器归因去重——同款 drop 只在状态变更时打一行（_attribute 兑现自声明契约）

- Status: **draft**（架构席开票 2026-12-14·候票前复核＋候裁转正·排刀未启）。
- 票型＝**缺陷票（薄票·微档）**——用户报障在册＝DECISIONS DEC-HOST-2026-12-14-CONSUME-CLOSED 节后继点名行白纸「OBSFIX 观察容器归因不刷屏＝_attribute 违自声明 transition 口径＝薄票当轮开」。
- 起草席位／修票权席位＝architect
- 止痛归因声明＝**适用**（缺陷票）＝现网 8080 启动后控制台每秒刷 7 行 〔obs-container〕 plugin comfy-split-facade: render_hint … outside kernel component set -> section … dropped ＝日志刷屏面；功能零影响（drop 判定本身设计内＝COMPONENTS 闭集只 {metric-card, multi-sparkline}＝申报面值不在集内＝逐拍拒收＝设计内行为）。
- 三问可答字段＝根因＝gateway/observability_container.py 〔_attribute〕 :60-62 实现＝裸 print 零去重，注释自声明「状态变更才一行＝沿 REG 归因不刷屏口径」＝**违自声明契约**；调用频度＝monitor/monitor_ext.py Sampler 采样拍 :483 每秒调 assemble_sections() 一次＝每拍对 7 个不合规 render_hint 全量重校验＋逐段调 _attribute＝每拍 7 行。
- 三域归属＝内核观察面（日志卫生＝归因频度形制）。
- 威胁实例背书＝现网控制台每秒 7 行直证（用户报障在册）；推演面＝观察归因被刷屏淹没＝真状态变更行不可见＝观察面失效（本票即封堵）。
- 产品闸状态＝判定件指向＝DECISIONS DEC-HOST-2026-12-14-CONSUME-CLOSED 节后继点名行＋OBS 票 TK-UNIGW-OBS-20261213-1 码面注释 :61（自声明口径＝契约在场）。
- 产品符合性确认＝零用户可见功能变化＝plugin_sections 输出结构/内容逐字节不变（只变归因行**频度**＝首见一行＋状态变更一行）；obs 守卫册 21 格断言语义不变＋去重回归加项随册。
- 前端三闸输入声明＝不适用（非前端类·申报一行）。
- 编号自查＝tickets／drafts／DECISIONS／MANIFEST 四路现跑 grep OBSFIX＝**仅 DECISIONS:660 一处点名**（沿册＝本票即该点名兑现）＝票号可用。
- 开端读数（起笔当轮现读·覆写 host 11:47 采集值）：ANCHOR＝4b2c1a1（HEAD）；gateway/observability_container.py blob a7a86fda／**110 行**；tests/selftest_observability_container.py blob f23e853e／**337 行**；monitor/monitor_ext.py blob 01e475ef／539 行（禁动面）；gateway/gate_registry.py blob bdf90652／567 行（禁动面＝先例参照只指不搬）；gateway/plugin_bootstrap.py blob c6dad5dc／209 行（禁动面）；gateway/collector_proxy.py blob feb2e9c9／2651 行（GATEWAY_VERSION rev17y＝禁动面·版本针归 OPS-1214-NEEDLE 另票＝**本票零 bump**）。
- 现钉核验直证＝起笔当轮现跑 obs 守卫册＝**21 passed, 0 failed exit 0**＝先验绿在册（无先验红随码义务）。
- countersign 呈报值＝族体 sha256("TK-UNIGW-OBSFIX")[:16]＝**dc4e985bf90711fc**；含顺位后缀现算 sha256("TK-UNIGW-OBSFIX-20261214-1")[:16]＝**31d05633b505c338**

## ① 目标

让观察容器归因兑现其 :61 自声明口径＝同款归因签名只在**首见／状态变更**时打一行；申报面变化（修好再坏／换了新坏值）后重新可打。drop 判定、plugin_sections 输出、fail-soft 永不 raise 三面对等零变。

## ② 规格（写集闭集 exact·两枚）

    gateway/observability_container.py            ← S-1 归因去重（形制＝候裁 J-1）
    tests/selftest_observability_container.py     ← S-2 守卫册随钉＋去重回归加项

- **S-1**（本体＝observability_container.py）：
  1. assemble_sections 内三处归因调用（装载失败兜底 :79-80／render_hint 越集 :91-93／section_id 撞名 :97-99）改**先攒后发**＝段循环内只收集归因消息，循环尾（或异常路径单点）统一经去重闸门发出；plugin_sections 返回值与遍历顺序零变。
  2. 去重闸门＝模块级记忆面＋签名＝格式化后消息全文；**每拍以当拍签名集整体替换记忆集**＝当拍新现（不在上拍集内）才打一行；消失签名自动摘除＝修复后再犯重新可打＝transition 语义。零线程竞态面＝记忆面只在装配拍内读写（Sampler 单线程调＝monitor_ext.py :483 唯一节拍调用点现读在册；即便并发＝集合替换为原子赋值＝最坏多打一行＝永不 raise 不破 fail-soft）。
  3. 记忆面暴露可重置形制（如 〔_ATTR_SEEN〕 set＋清集经模块属性可达）＝守卫册 reset_state() 随钉调用面；禁新增公开 API＝守卫册经既有属性名读取/清集。
  4. 码面零新 import（stdlib 面不变＝T4 import 闭集守卫零触）；零新键字样入码面（T2 键形常量闭集守卫零触＝去重用 set()/frozenset 零键名）。
- **S-2**（守卫册随钉＋加项）：
  1. reset_state()（:84）增清观察容器记忆面一行（S-1.3 形制对位）＝各 T 段归因在场断言（:303 collides／:314 outside kernel／:323 zero sections 支）语义不变＝每 fixture 首调＝状态变更＝照打。
  2. **加项**（新 T 段或 T6 内加格·工程席落位自裁·具名回执）＝去重回归直证三拍：同 config 连调两次＝第二次输出**零归因行**（去重直证）；改 config 修好问题段→再调＝零归因行（消失摘默默面）；再改回坏值→调＝归因行**重现**（transition 再武装直证）。加项计数变化＝守卫册总格数变化具名登记（现 21 格＝加项后读数随回执）。

**禁动面**＝gateway/collector_proxy.py（rev17y 禁动·版本针归 OPS-1214-NEEDLE）／gateway/gate_registry.py／gateway/plugin_bootstrap.py／gateway/plugin_registry.py／gateway/hook_registry.py／gateway/keyauth 族／gateway/env 族／gateway/watchdog 族／keys_pull／monitor/monitor_ext.py（调用频度＝采样拍设计内＝不在本票射程＝归因侧去重即封堵）／monitor/monitor.js／monitor.html／config.json*／data/**／data-defs/**（注记只指不搬＝本票零注记义务沿 OBS 先例）／docs/**／CHANGELOG.md（版本零 bump＝零登记义务＝登记归主理收口笔）／MANIFEST.md／tests/selftest_proxy.py／tests 其余各册。

## ③ 验收标准（全机械可判）

- G1 python tests/selftest_observability_container.py exit 0（原 21 格零红＋S-2.2 加项在场绿＝总格数具名随回执）；
- G2 git diff --name-only ANCHOR..HEAD＝恰两枚 ⊆ S-1/S-2（exact）；
- G3 git diff ANCHOR..HEAD -- gateway/collector_proxy.py monitor/monitor_ext.py gateway/gate_registry.py gateway/plugin_bootstrap.py gateway/plugin_registry.py config.json 输出**空**（禁动面直证）＋五件 blob 恒等现跑（feb2e9c9／01e475ef／bdf90652／c6dad5dc／324e91c5）；
- G4 python tests/selftest_proxy.py exit 0（94/94 现针 rev17y 零触补跑不回退）；
- G5 邻面回归不回退＝selftest_plugin_registry 24／selftest_gate_registry 8／selftest_plugin_bootstrap（INTK 在册册）／selftest_gateway_status 18 补跑全绿；
- G6 现网对读（生效窗＝重启后）＝8080 控制台同款 drop 行＝启动首拍一行、后续拍**零刷屏**＝用户报障症状消失直证（回执附读数；换码窗归 ops 工序另笔）。

**灰度判据（票内声明字段）**＝零行为面变化免灰度（plugin_sections 结构逐字节对等＝G1 加项直证；唯一变＝归因行频度＝日志卫生面·沿 G4PRIORRED 节点6 测试面免灰先例口径＋G6 现网对读兜底）。
**证伪条件（票级）**＝G1 红或原 21 格断言被弱化（改断言本体）＝回退修票；G3 非空或 blob 变＝越界＝回退；G6 仍刷屏＝去重未生效＝收口门回退。

## ④ 边界约束

- 本票零契约零 API 变＝assemble_sections 签名/返回值/异常面逐字节对等；COMPONENTS／SECTION_META_KEYS 两常量零触；
- 禁动采样拍与调用频度＝每秒重装配本身设计内（观察面实时性来源）＝本票只封归因频度＝monitor_ext 射程外白纸；
- 禁 import gate_registry／keyauth 等先例件＝先例只指不搬（形制参照＝gate_registry 开闭差分 one line per flip 口径＋keyauth SNAP_STATE/KEYS_STATE 状态变量口径）；
- commit subject 前缀 〔TK-UNIGW-OBSFIX-20261214-1〕＋禁 at＋不 push（主理冻结）＋Refs 三钉（DECISIONS CONSUME-CLOSED 后继点名行 · OBS 票面 :61 口径出处 · countersign 对钉行）。

## 五、租约＋countersign（呈报字段）

- seat=engineer；path_globs＝gateway/observability_container.py·tests/selftest_observability_container.py（exact 两枚）；
- deny_globs＝gateway/collector_proxy.py·gateway/gate_registry.py·gateway/plugin_bootstrap.py·gateway/plugin_registry.py·monitor/**·config.json*·data/**·data-defs/**·CHANGELOG.md·MANIFEST.md·docs/**·tests/selftest_proxy.py·.collab/decisions/**；
- countersign 呈报＝dc4e985bf90711fc（族体）／31d05633b505c338（含后缀照登）；租约候架构签注后实例化；
- 架构席本票笔写域＝.collab/tickets/drafts/ 票面一枚＝零越界。
- claim 登记表零引用＝投递前对账槽行不适用＝如实申报。

## 六、候裁面（呈裁·本席不自拍）

1. **J-1 去重实现形制**（三枝均手段级＝零契约零 API 触·写域不变·断言语义不变＝呈主理直裁）：
   - **甲（倾向枝）＝当拍签名集整体替换记忆集**＝模块级 set 记忆当拍在报坏签名；当拍新现才打；消失自动摘除＝再犯重新可打＝transition 天然＝零悬挂态零老化逻辑（S-1.2 描述即此枝）；
   - 乙＝keyauth SNAP_STATE 式逐签名状态 dict（{sig: 在报与否}）＝可加「修复一行」反向归因（drop 消失时打一行 recovered）＝多一行可见面＝防反向刷屏需同闸＝形制争议面呈裁；
   - 丙＝挂 REG 装载快照版本（last-good 换代才清记忆＝沿 gate_registry 差分口径）＝申报未变整拍静默最省；但坏集不变而装载器抖动（last-bad 边沿）时签名记忆随快照版本走＝语义间接＝实现复杂度高于甲＝呈裁比较。
   三枝共同硬钉＝首见必打一行／同款复拍必零打／修复再犯必重新可打／守卫册三拍直证（S-2.2）落同一断言面。

**不挂候裁面（点名勿呈）**＝采样拍频度（射程外白纸＝④条二）；版本针（归 OPS-1214-NEEDLE）；申报面值本身是否应扩 COMPONENTS（comfy-split-facade 七段用卡不在闭集＝**申报面整改归 C2 插件侧另案**＝本票只治刷屏不治拒收＝观察缺失不阻塞沿 OBS fail-soft 设计白纸）。

（票体完）

## rev-1（append·转正前随修笔·2026-12-14·正文不回改）

- 票前复核判词＝红0黄1绿放行（qa-obsfix-prev 在册）。
- **J-1 落裁＝采甲**（当拍签名集整体替换记忆＝transition 天然零老化）＝主理直裁在册；:71 四句硬钉（首见必打一行／同款复拍必零打／修复再犯必重新可打／守卫册三拍直证同断言面）沿册不变。
- **Y1 随修＝③G5 点名行滚更说明一行**＝原行册名「selftest_plugin_bootstrap（INTK 在册册）」＝全仓零命中＝不存在册名＝滚更为 **tests/selftest_llm_probe.py**（plugin_bootstrap 面现势守卫本体＝:51 BOOT_FILE 指 plugin_bootstrap＋T4 段 :311/:320/:330 import 根闭集格在岗＝CONSUME 随修枚 6 格在册可判）＝滚更性质＝点名精度修正·册名实存性现跑坐实（ls tests 直证四册在场＝selftest_llm_probe／selftest_plugin_registry／selftest_gate_registry／selftest_gateway_status＝G5 其余三点名册零触）。
- 观察四枚处置登记（不随修·归施工窗）＝O1 记忆面属性直触形制（如 _ATTR_SEEN 字样读法沿 prg._DECL_CACHE 先例）归施工席落字；O2 加项三拍间隙禁触 reset_state＝S-2.1 纪律覆盖照施；O3 去重闸只罩容器三处归因（REG 族归因射程外）白纸沿票面边界；O4 G6 现网对读归节点4。

## rev-2（append·节点5 租约签注笔登记·2026-12-14·正文不回改）

- **签注已出＝lease-issuer.py 实例化笔在岗**（架构席 countersign 唯一生产权履行·载体真源＝skills/sop/scripts/lease-issuer.py＝leases.jsonl 只经该件生产禁手写补录沿册）。
- 租约现势末行读数（.collab/ledger/leases.jsonl 现跑 tail 直证·该面居 gitignore 域不入 commit＝沿 LLMPROBE 先例 fbfd0b0 口径）：
      ts＝2026-12-14T04:05:03Z／ticket_id＝TK-UNIGW-OBSFIX-20261214-1／seat_id＝engineer
      path_globs＝["gateway/observability_container.py", "tests/**"]
      lease hash＝5023dc7d456bb6bdeb352d75fc171619f3f3f1a31c690e57c9c514bca1b32749
      countersign＝architect:31d05633b505c338（含后缀值＝§五 呈报对钉✓）
- 交集闸读数＝INFLIGHT 在飞分母 **0** 笔（收口两源剔除后＝前序二十一票收口登记命名件全在岗＝零冲突零同席并存＝REJECT 零触发）。
- **path_globs 实例化形制随修登记（如实不静默）**＝票面 §五 呈报「exact 两枚」中 tests/selftest_observability_container.py 单枚**越出 engineer 写域行**（seat-permissions engineer 行该面＝tests/** 通配行＝签发面写域子集校验 REJECT exit 2＝首跑试针直证）＝实例化改沿全链先例形制（REG/HOOK/OBS/GATE/CONSUME 二十一票一律 tests/**）＝票面 exact 语义不落租约面而由 **G2 验收臂（diff 恰两枚 exact）承束**＝租约面 tests/** 射程内 B5 写侧仍逐票校「路径∉当票租约」＝弱化零。
- 签注前置自检＝J-1 已落裁采甲（rev-1 在册）＋票前复核绿放行（红0黄1·Y1 已随修）＝签注窗开合规；ANCHOR（签注轮）＝36049a8（转正随登补笔＝链顶现读）。
- 施工席＝engineer 新实例（待主理派发）；deny 面沿 §五 呈报入 B5 消费（lease-issuer 只生产四字段＝deny_globs 由 seat-permissions 行供写侧＝形制沿册）。
