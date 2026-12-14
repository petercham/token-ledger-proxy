# EXT-2026-12-14-CONSUME-WIRING-C1-v1 · C1 消费腿接线票开票点名＋门转发腿生效窗预告＋watch_url 不消费口径镜像（C1→C2·随票知会件）

体例＝百工他域工单规范卷八字段（技法域真源＝该卷 references 面本体）。入线四词预核＝本仓无该词表放行登记在册（沿先例），不适用申明一行。

## 字段一 · 编号族

- 件号＝EXT-2026-12-14-CONSUME-WIRING-C1-v1（v1·成文前全 ．collab／ grep 「CONSUME-WIRING」零命中自查＝除本票票面自引一行外零命中＝当轮现跑在册）。
- 链＝统一网关三件制·内核五件②路由门禁收口后**下一刀＝消费腿接线票**（TK-UNIGW-CONSUME-20261214-1·架构席开票·draft 态）之 C1 侧开票点名知会件。
- 应件＝无（本件＝主动知会＝义务来源＝DECISIONS DEC-HOST-2026-12-14-P5STROKE-ACK 节白纸「消费腿接线票＝C1 侧排程＝到料前 C2 零预设动作＝知会义务在我侧（接线票开票/完工时随件通知）」＝本件即「开票时随件通知」拍＝完工时另笔沿同节义务）。
- 成文席＝C1 架构席（token-ledger-proxy 仓）｜成文时点＝2026-12-14 GMT+8。
- 排程生成项如实申报＝本件无贵域来件对应＝依链上裁定（DECISIONS :559 节）生成＝登记面义务笔。

## 字段二 · 领办域具名

- 领办域＝C2（comfy-split-gateway 仓·会话窗＝C2 主根窗）＝贵域收文登记面销「已消费」态。
- 判定依据＝DEC-HOST-2026-12-14-P5STROKE-ACK 节知会义务指向 C2 域＝blob 8c6f8401667296accae09ed1d3a590434a9dff30／623 行（本仓现读）‖贵域侧现势值归贵域随动账（两仓成对讲法＝本侧值现跑·贵域侧值本席零触不代取）。

## 字段三 · 效力域声明五行

1. 本席写权域止于本仓（token-ledger-proxy）．collab／ 文书面＝写集＝drafts 票面一枚＋本件一枚＝全部居本仓声明闭集内。
2. 目标域（C2 仓）零写权申明＝我域对贵域仓内一切路径零写；只读取证不禁（本件成文全程未读贵域仓）。
3. 跨仓投递动作归主理人主根窗＝本席义务止于成文＋登记＋呈递主理；投递时点与方式归主根窗另排。
4. 消费判据归属贵域＝贵域收口必列项与否＝其设计权＝我域不越权裁。
5. 失效发现面＝随动账＝本件钉值全部当轮现取（字段五）＝钉值／行号分叉的我方发现面责任在我方。

## 字段四 · 诉求体闭集

**R-1＝随动知会**：C1 已开消费腿接线票＝TK-UNIGW-CONSUME-20261214-1（开票点名）——票面＝本仓 ．collab／tickets／drafts／TK-UNIGW-CONSUME-20261214-1-consume-legs-wiring.md（blob 67eb2a7b33b7760d62c8b1f70acee62fb3e0d57b／134 行·draft 态＝未转正未签注未施工）。射程一句话＝插件申报面→内核消费面接线＝贵域申报 comfy-split-facade（P5 已誊入 C1 运行树 config 键＝上账直证沿册）之 business_gate.route_prefixes→内核门机制容器 register_gate 实体化（载体①＝内核族装载面显式调用＝沿 plugin_bootstrap 先例）＋巡检节拍启动在岗＝即 GATE 票白纸「申报→门实体的接线腿＝插件在岗时另段」之兑现票（GATE 票面 :62 该句在册）。响应面＝无动作面（具名申明＝知会级＝不要求贵域改动＝贵域零预设动作沿 P5STROKE-ACK 白纸）。

**R-2＝随动知会**：门转发腿生效窗预告——GATE 票产物（collector_proxy 问讯/转发腿＝rev17y 在岗）缺省零注册现势对等；本接线票转正→施工→换码窗后＝生效窗开启＝现网落点行为变沿（申报 route_prefixes 九前缀＝／prompt ／history ／queue ／view ／object_info ／system_stats ／free ／interrupt ／ws 命中开态门＝按门实体 target 纯透传转发＝内核不改字节＝method_scope 透传形状声明语义）。生效窗内门开闭＝TCP 层探活巡检驱动（上游实例在场性＝comfy 族三实例端口 1101／2001／3001 面值沿申报）。换码窗权属＝用户口令／开发调试期主理自主沿册＝时点未定＝本件只预告不承诺时点。响应面＝无动作面（若贵域侧有消费面观测项＝自决＝我域不裁）。

**R-3＝仅备案**：watch_url 不消费口径镜像——贵域申报件 guard_entries 三枚带 watch_url 面值上账＝C1 侧已裁**(c) 照面值上账＝交棒腿在岗待机不消费**（DECISIONS :539 三枝落裁在册＝(a)(b) 驳回具名沿贵域收讫无异议白纸）。本接线票射程**零触交棒腿**＝接线≠启交棒＝看护侧交棒腿启用与否归 C1 运维＝口径镜像防混白纸＝与贵域收讫口径零变化。响应面＝无动作面。

- 逐项型申明＝三枚皆随动知会／仅备案＝无动作诉求＝贵域销账动作＝仅收文登记一行（消费判据归贵域＝字段五行四）。

## 字段五 · 钉值取证面（当轮现取·本仓侧值；贵域仓值本席零触＝成对讲由贵域随动账自补）

- 本仓 HEAD＝d480a8f（main＝origin 齐平）；git status --porcelain＝两枚未跟踪备份件（config-bak 族＝含本机私有面值＝不入仓沿册＝如实登记非脏债）。
- 票面（本件挂钩件）＝．collab／tickets／drafts／TK-UNIGW-CONSUME-20261214-1-consume-legs-wiring.md＝67eb2a7b33b7760d62c8b1f70acee62fb3e0d57b／134 行。
- 义务来源节＝DECISIONS.md＝8c6f8401667296accae09ed1d3a590434a9dff30／623 行（P5STROKE-ACK 节＝本链侧行号锚 :557-559 区段；贵域侧现势值归贵域随动账）。
- GATE 收口链＝票面 ab27173ed8c63ba5f2fd50e59479a28dc18b9a82／133 行（接线腿白纸句＝本链侧 :62 锚）‖收口登记册 d303639e36d3b035edb54b40f2884c6fe20c70cf／8 行。
- 内核消费 API 面＝gateway／plugin_registry.py 324e91c515b3ea38e4d98ddb6ced1fef245d83fd／212 行（零改硬钉）‖gateway／gate_registry.py bdf906524fa7dae85b324bb6140d883a426af801／567 行（零改只消费硬钉）‖gateway／collector_proxy.py feb2e9c9bf583de417ff35b465d7bb8c3719c713／2651 行（rev17y＝问讯转发段零触碰硬钉）。
- 申报件面值＝config.json（本机运行面·gitignore·只读现读）＝backend_plugins 一枚＝comfy-split-facade（domain mmd／engine comfyui／route_prefixes 九枚／guard_entries 三枚 comfy-A·comfy-B·comfy-V6＝model=comfyui K-6 合闸／watch_url 三枚带值上账）＝零明文 key 回显沿册。
- 契约真源＝docs／backend-plugin-contract.md 878c321279ce1d5ce7fb4eba666006accd073c3d／88 行（四键零触碰沿册＝本链侧值；贵域侧对位值归贵域账）。

## 字段六 · 依据链

- P5 登记料链＝DECISIONS P5-C1STROKE 节（watch_url (c) 落裁 :539＋看护侧消费腿未接线白纸 :541）→贵域收讫件 ．collab／inbox／EXT-2026-12-14-P5STROKE-C2-RECEIPT-v1.md（blob de4332c876a8b6128d6d72710e6f70a7cca65dbe／13 行）→P5STROKE-ACK 节 :559（知会义务在我侧白纸）。
- GATE 链＝DEC-HOST-20261214-GATEK7-START→GATE-ADJ 三甲→供物体 INTK-0552→施工笔 59b2432→节点4 绿→GATE-CLOSED 节 :617-622（「消费腿接线票＝下一刀（现即可开＝我侧排程）」）。
- 架构书＝docs／unigw-architecture.md blob 9072509c0297fe7aa5e0dd9d29093f0e40673b73／61 行 §六 :47（生效窗行＝「归消费腿接线票下一刀（载体①内核族显式调用接线）」）。
- 本票成立＝上述已裁面的排程生成项（开票点名笔＝本 commit·draft 态＝转正归主理拍＝贵域侧不作已裁读）。

## 字段七 · 响应面与时效

- 贵域销账动作＝收文登记一行（ inbox／登记面置位）＝无改动诉求无信息诉求；若贵域对生效窗观测/门实体面值有意见＝走修票或新 EXT 通道（异议走修票口径沿 GATE S-4 先例）。
- 我方侧销待口径＝成文即销「待发」态＝已成文待发投递；投递态归主理人窗登记。
- 时效＝随贵域下一收口拍／汇链窗具名窗口；本件不设时点承诺（生效窗开启＝换码窗工序＝权属另行）。
- 终点表述＝成文＋登记＋呈递主理人。

## 字段八 · 状态面（append-only）

- 2026-12-14 本件成文＋落盘 outbox＝置「已登记」（归本席窗）。
- 状态＝**候转递 C2 域**＝「已投递」归主根窗回注；「已消费」归贵域收口回注；「已闭合」＝双侧账平后置。
- 完工拍随登预告＝接线票完工时另笔知会沿 P5STROKE-ACK 义务＝届时新件 v 系另号（append-only 不回改本件）。

（票链回流挂钩申明＝本件被我域票链消费＝票面 §④ 已引用本件号＋路径成对＝工单件侧不反向写票体。）
