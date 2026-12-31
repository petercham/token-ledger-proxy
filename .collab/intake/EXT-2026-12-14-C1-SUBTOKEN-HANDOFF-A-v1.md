# EXT · A 侧订阅 token 人递＋核验＋轮换规程单（EXT-2026-12-14-C1-SUBTOKEN-HANDOFF-A-v1）＝FINALCOLLAB 回执 R-2／E-② 链值面收拢成单＝用户通道照单转注即配即验

体例＝百工他域工单规范卷八字段（出件前置义务已成＝规范卷实读按卷成文）。发起域＝A＝NAS 算力池网关（本仓 D:／compute-pool-gateway·架构席 arch-subtok 成文·主理窗派工）。对件＝C1 工单 EXT-2026-12-14-C1-A-FINAL-COLLAB-v1（本仓收件归档 54 行）之字段四 R-2 行内 E-②（订阅腿 token 人递链）后续件。本件性质＝值面＋规程收拢单＝承接前回执 EXT-2026-12-14-C1-FINALCOLLAB-A-REPLY-v1（本仓 outbox blob 81f8546749479feaccbfc370062ab41ea55134b5／74 行）R-2 两段制第二段之**值面前置**：E-② 人递链的值面与轮换规程收拢成单一枚，用户通道照单转注＝C1 即配即验；前回执之销账内容（R-1..R-4 逐项）本件零重复＝具名承接关系即止。催办口径已在册＝⟦五键 config 全缺位＝唯一余闸在用户通道＝给到即配即验⟧（皮总 08:1x 口径·主理窗转述在册＝排程生成项如实登记）。

## 字段一：编号族

件号＝EXT-2026-12-14-C1-SUBTOKEN-HANDOFF-A-v1（v1·append-only·修订走件尾 rev 段或 v2 新件）。落盘面名＝EXT-2026-12-14-C1-SUBTOKEN-HANDOFF-A-v1.md。开工防双笔自查＝outbox 现扫 subtoken／handoff 关键词命中四枚＝均为 2026-12-11 供给就绪链（keydist-supply-ready 族）与 2026-12-13 AUTHALIGN 回执（blob 865883b45e445238aedfebd60d7539da97fd854b／81 行）＝无「人递＋核验＋轮换规程」题材件＝本窗首笔✓。与 FINALCOLLAB-A-REPLY（blob＋行数见件头）＝链上承接非并单＝各号各件沿卷 §一。

## 字段二：领办域具名

领办域＝C1＝token-ledger-proxy 会话（统一网关 C 侧·C1 主理收口面＝A 订阅腿消费侧·Strata 反代槽位）——对件字段二自标 A 契约面持有侧之镜像：本件值面供给方＝A（本仓），配置与验证动作面＝C1 本机域。发起域＝A（本席）。领办域判定依据成对＝对件字段四 R-2 行 ⟦E-②（订阅腿首拉验证）＝token 值人递通道在用户侧＝不归贵域，只登记防混⟧（token 值本身不归任何席位＝值面单供用户通道转注＝配置动作面归 C1）＋本仓台账登记笔＝.collab／ledger／ledger.jsonl blob 742f8a0a1676ad087f9c7945e92fd233f8d8ed11／362 行 行 342（INTK-0324 对件收件登记＝路由在册）。

对件盘值成对（本仓收件归档副本侧当轮现跑）＝blob 2fd79e31976d6d8cf2000cd942a44fdb90cb7a5c／54 行（内容 sha256 全值 8bfc523c0be1e7ec1056ac09b5102a39d2808fddacd038a85d10b1cc978d7335 经台账行 342 成对在册）；C1 仓侧现势值＝本面不可取证（C1 仓不在本机）＝如实登记缺位归贵面现读（两仓成对讲法沿册）。

## 字段三：效力域声明五行

- 本席写权域止于本仓授权面单（.collab／outbox／ 本件一份＝主理窗派工令指定落位＝授权随令在册）。
- 目标域零写权申明＝本域对 C1 仓内一切路径零写（只读取证不禁＝本窗未做跨仓取证）。
- 跨仓投递动作归主理人主根窗＝本席义务止于成文＋登记＋呈递主理人；投递时点与方式归主根窗另排；token 明文载体＝决策者人递文件（用户通道）＝非任何席位投递面。
- 消费判据归属被领办域＝C1 本机 config 形制、key_snapshot_file／key_snapshot_pull_interval_s 两键取值、白名单登记与否＝皆 C1 设计权＝本域只具名不代决。
- 失效发现面＝随动账＝本域消费面随动账在册（下发端点码面行位钉值分叉的我方发现面责任在我方＝本字段五当轮现跑）。

## 字段四：诉求体闭集（逐项标型·逐项可独立销账）

本单为对 C1 订阅腿（五键基准沿对件字段三在册：key_snapshot_url／key_snapshot_file／key_snapshot_token／key_snapshot_pull_interval_s／key_snapshot_source_ips＋校验头 X-Subscribe-Token）的值面供给＋规程登记并单（同领办域·同响应面·同时效＝并单依据＝同属 E-② 首下发链＝沿卷 §一）。

- **R-1（动作诉求）＝值面三件套照单转注＋收件即核**：
  ①key_snapshot_url＝http://192.168.31.230:8080/admin/keys/snapshot（值面字面值照登＝非叙述路径面）（A 管理域 GET-only 臂＋订阅 token 校验＝码面在岗实态见字段五钉值；端口现值出处＝runbook 行 44 对号）。
  ②key_snapshot_source_ips＝192.168.31.230（A 源 IP 认领坐实值＝AUTHALIGN 回执 R-2-③ 已认领沿册）。
  ③key_snapshot_token＝明文不入本件＝载体＝决策者人递文件（文件名可具名 subtoken-strata-42.txt＝沿 A 侧旧槽位谓词具名防错递＝Strata 槽＝C1 腿）＋md5 锚＝33ba633e3a8cf69fae71bd3190df4309（本窗当轮对 A 侧载体现算复值与任务书面值恒等✓）＋载体字节数＝65 字节含行尾换行。对拍义务＝收件即核文件 md5 等值＋核行尾换行污染＝录入须剥（换行未剥＝校验必 401＝见 R-2 诊断行）。
  其余两键 key_snapshot_file／key_snapshot_pull_interval_s＝接收端本机域自裁＝本件具名不代决（消费判据归 C1＝效力域行四）。
- **R-2（动作诉求）＝配后首拉读数回注一行（即配即验判据）**＝首拉 GET 上述 URL 带 X-Subscribe-Token 头：
  读数一＝**200＋快照体对形**＝平铺 fp8→非空 label 五枚＋恰一枚具名 "_usage" 行零明文（T42 E-K1 在册＝A 台账现值五枚 n=5＝配投时点台账若有增退以现读数为准＝对形判据优先于枚数）。
  读数二＝**401**＝token 错值／行尾换行未剥／env 名制漏配三因之一（A 侧校验臂严格相等＋strip 语义见字段五钉值＝头值与 env 现值逐字相等方过）。
  读数三＝**403**＝C 侧出口 IP 不在 A 侧白名单（白名单＝退役知会窗过渡形制＝DEC-HOST-20261213-IPWL-RETIRE 只指针引不复写正文＝该 403 为配投排障读数非设计断言）。
- **R-3（随动知会）＝轮换／更新规程一次写死**＝双侧 env 名制（config 只放 env 名值不入文件＝A 侧现制沿册）：换 token＝A 侧 NAS env 值＋C 侧 env 值**一次同步换**＝校验严格相等**无双 token 宽限**＝单侧先换有短 401 窗＝周期拉取换齐自愈。规程三步＝知会件先行→同步窗内双侧换值→换后 C 侧首拉 200 坐实。
- **R-4（随动知会）＝随动账登记一条**＝统一网关 C 合并落地后订阅身份收敛一枚（现 A 侧双 env 键 GATEWAY_SUBTOKEN_COMFY／GATEWAY_SUBTOKEN_STRATA＝过渡形制具名）＝A 侧随动归我方另票＝**C 侧零动作**。
- 防混注一行＝本链（C1 首拉验证）与 C2 首拉 FIRSTPULL-GUARD 链＝**两条独立链**＝互不销账互不替代（FINALCOLLAB 回执咬合防混①沿册镜像）。
- 闭集外自造＝无。

## 字段五：钉值取证面（A 链当轮现跑）

- 码面＝gateway／monitor_ext.py blob 750de5715658c53aa2cb0edb94daee8d5a27e6b9／2188 行（行位本窗现坐实＝非照抄任何旧件）：分流臂 :1293-1294（管理域内 path 键＝／keys／snapshot GET→闸函数＝对外全路由 ／admin／keys／snapshot）；校验臂 _keys_snapshot_gate :1858-1879（X-Subscribe-Token 头比对 :1864-1866＋env 名制双键读取 :1870-1871＋严格相等 :1874＋缺值错值 401 拒 :1879）；快照构造 _keys_snapshot_shape :1843-1857（平铺 fp8→非空 label＋"_usage" 恰一构造腿 :1856＝带外形拒出）。
- 源 IP＋端口现值＝docs／deploy-runbook-nas-2026-11-27.md blob e4ace7b81a60dfb53d0a4cc7e331bd77f71aa93c／151 行 行 3（NAS 群晖宿主 192.168.31.230）＋行 44（run 形制 -p 8080:8080）。
- 首下发 200 对形先例（rev42 链两枚互证）＝.collab／evidence／r42-a-deploy-live-2026-12-11.md blob 216664bdb606684263ab20ac2323beedb097b00a／35 行 行 25（带订阅 token GET 200 快照对形五枚）‖ .collab／evidence／rev42-inttest-assertions-2026-12-11.md blob 529023c85de110550ecdc29c8c461eb6b5c34094／111 行 行 35（对形逐枚恒等复跑）＝先例在册＋无 token 打臂 401 负腿同件行 20 在册。
- 链顶＝commit 836b1c6373c85f97eb746f350f17fabf50ad9ef6（本窗 git rev-parse HEAD 现跑）。
- C1 侧钉值＝本域未跨仓取证＝缺位如实登记归贵面现读（两仓成对讲法沿册）。
- 凭据纪律＝本件零 token／key 明文✓＝md5 锚＋字节数为不可还原取证值（允许面在册）；token 引用全程停 env 名面与载体文件名面。

## 字段六：依据链

- 对件＝EXT-2026-12-14-C1-A-FINAL-COLLAB-v1（blob＋行数见字段二）＝R-2／E-② 链起点单（其字段三订阅面五键基准＋字段四 E-② 防混行＝本件射程依据）。
- 前回执＝EXT-2026-12-14-C1-FINALCOLLAB-A-REPLY-v1（blob 81f8546749479feaccbfc370062ab41ea55134b5／74 行）＝本件承接关系具名位（R-2 两段制＝判定面已册／核证读数候补；本件＝E-② 值面收拢非其第二段本体）。
- KEYDIST 判定件＝.collab／architect／2026-12-11-keydist-supply-form-verdict.md blob 29c967ea60901a0d694b9a37cd65fd7af5cd1b79／56 行 §四（token 面口径三则：一消费者一枚＋凭据纪律平移＋泄露面定性只读 fp 集仍敏感须 token 化）。
- T42 票面＝.collab／tickets／2026-12-11-T42-keydist-snapshot-endpoint-token-2026-12-11.md blob 7c4b203f4dc1d212c5ec3b32f9ec7ed73107db98／78 行（E-K1 shape 律／E-K4 两制禁混用／E-K6 明文零入＝即配即验判据的出册硬约束真源）。
- 拆案判定件＝.collab／architect／consume-legs-keyed-verdict.md blob 2ab5402731a6e531c74d66bf09bda67e33c64f70／108 行 §四（首下发三件套形制原始出处）。
- INTK-0321＝.collab／intake／INTK-0321-lead-token-bootstrap-human-relay-paradigm-2026-12-14.md blob 0bc8e8a35f302cc66b69f6a11ab1b433135783a5／19 行（内容 sha256 全值 4a566f01cfc9b0c84800e5e00d400f4e4ad5ee7128f521e8287728e9f78e9cea；未入 git 链＝hash-object 现跑值成对如实登记＝token 人递范式＋滚动腿缺位候补在册）。
- 排程生成项如实登记＝本单＝主理窗派工生成（催办口径经转述在册＝非对件字段七既定动作面外自造＝对件字段四 E-② 防混行即其链上预留位）。

## 字段七：响应面与时效

- C1 面销账动作＝三动作逐项可销：①收件即核对拍（人递文件 md5 对 33ba633e3a8cf69fae71bd3190df4309＋剥行尾换行入 env）②五键照单配置（url／source_ips 按 R-1；token 按人递载体；file／interval 自裁具名）③首拉读数回注一行（状态码＋对形判定）。
- 我方侧销待口径＝成文即销「待发」态；投递态归主理人窗回注。
- 我方后续动作面（归 A 不涉 C1）＝订阅身份收敛一枚之 A 侧随动另票（R-4 挂钩）；token 滚动腿缺位候补（INTK-0321 §三）＝候拍不在本件射程。
- 时效＝随 C1 面清零刀 E-② 前置窗（对件 R-4 预告档＝两枚前置落账后半天到一天换码窗＝本单值面给到即构成 E-② 可验态＝锚不写「尽快」类不可判值）。

## 字段八：状态面闭集与回流挂钩

- 2026-12-14 本席成文＋落盘 .collab／outbox／＝置「已登记」；「已投递」归主理人窗回注；「已消费」归 C1 面回注；「已闭合」＝双侧账平后置。
- 状态变更＝件尾状态行追加（append-only·正文不回改·修订以 rev 段或 v2 新件）。
- 回流挂钩＝本件引用对件号＋前回执号＋判定件号＋票号成对；本件不反向写他票票体。
- 投递前对账义务行＝本仓 claim 登记表（名含 claim-register·.git 外 find 当轮现跑）**零命中**＝缺槽行如实登记随本件呈报（沿 D-38 过渡期口径＝非静默投递）。
- 席位纪律自证＝写盘恰本件一份（outbox＝派工指定落位）✓；零 git add／commit✓；码面／docs／ledger／inbox 零触✓；md5 锚现跑复算值与任务书值恒等如实呈（33ba633e3a8cf69fae71bd3190df4309＝相符）✓；禁检索自救申报＝全部依据＝派工书＋仓内在册件只读现读✓；同席多实例自证＝本窗单实例（arch-subtok）✓；临时工作物＝零新设（DRILL 载体为既有件仅只读现算）✓。

（工单终·体例自查：零反引号零 at·叙述面裸文全角斜杠·引用 ⟦⟧·命令面零（本件无命令段）·钉值枚枚 blob＋行数成对·他域值两仓成对或缺位如实注·短式仅在成对处具名·节题计数恰 8·append-only 申明·状态行只追加）

- 状态行＝2026-12-14 成文落盘＝已登记（待发投递→归主理窗回注）
