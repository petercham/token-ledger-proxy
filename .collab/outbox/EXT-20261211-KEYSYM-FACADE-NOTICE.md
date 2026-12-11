# EXT-2026-12-11-KEYSYM-FACADE-NOTICE-v1 — 本仓 key 模块对称裁定＋门面两律缺口知会单（知会性·零诉求强加）

体例＝百工他域工单规范卷八字段（技法域真源＝该卷 references 面本体；本件实战件落位＝本仓 ．collab／drafts／ 桶，投递时点与方式归主根窗）。入线四词预核＝本仓无该词表放行登记在册（沿先例），不适用申明一行。

## 字段一：编号族

- 件号＝EXT-2026-12-11-KEYSYM-FACADE-NOTICE-v1（v1 起 append-only；修订走 v2 新件或件尾 rev 段，正文不回改）。
- 一号一单：本件三诉求项（R-1／R-2／R-3）同领办域、同响应面（其收口登记面）、同时效（其下一收口拍）＝并单合规。
- 落盘面名＝EXT-20261211-KEYSYM-FACADE-NOTICE.md（主根窗指定名；与件号同语义，配对段判据不受影响）。

## 字段二：领办域具名

- 领办域＝ComfyUI 分段网关仓（工作根 C:／Work／Projects／comfy-split-gateway），该仓主根会话窗及其架构席领办；非泛指——门面 gateway／keyauth.py 的搬家票 TK-KEYAUTH-20261211 与契约真源 TK-KEYDIST-20261211-design 均在该面在册（本侧经裁定件引用登记）。
- 领办域判定依据＝本仓裁定件 DEC-HOST-20261211-KEY-SYMMETRY：.collab／decisions／DECISIONS.md blob 90085e469f3fa482fdd0caa6f1479fb2d51b9e42／158 行／裁定节起于 :151（当轮现读）。其中门面仓两实然形制（fp 册＋"_usage"＋策略面不入 keyauth）逐节在册＝该仓为对拍另一侧的具名领办域。

## 字段三：效力域声明五行

- 行一＝本席写权域止于本包：本件及其挂钩票草稿全部居本仓声明闭集内（.collab／drafts／、.collab／tickets／drafts／、.collab／architect／）。
- 行二＝目标域零写权申明：本仓对 comfy-split-gateway 仓内一切路径零写；只读取证不禁（本件全部对面读数＝当轮只读命令现取，见字段五）。
- 行三＝跨仓投递动作归主理人主根窗：本仓义务止于成文＋登记＋呈递主理人；投递时点与方式归主根窗另排（用户转递口径在裁定件通道行在册）。
- 行四＝消费判据归属被领办域：该仓收口必列项与否、两律补装的票型与落点形制＝其面设计权；本仓不越权裁，本件零诉求强加。
- 行五＝失效发现面＝随动账：本仓对门面 keyauth.py 钉值／行号两栏随动账登记责任在本仓；钉值或行号分叉的我方发现面责任在我方（本件字段五即现跑账）。

## 字段四：诉求体闭集四型

- R-1＝随动知会：本仓已裁／已开工事项告知其消费面，不要求动作。内容＝用户裁定「两终端网关 key 模块绝对对称」（同名模块、同函数族、同册形制、同 fail-closed 语义、同归因形制）；本仓将提取 gateway／keyauth.py（与其仓内同名件＝结构对称，各自仓内、禁跨仓共享文件）；本面册形制一步切 fp 册（fp8→label 平铺＋"_usage" 载体行，锚＝NAS 快照 payload 形制，与其册同形）；本面搬家函数族＝raw_key／key_identity／key_tag／load_keybook／key_ring／auth_ok／auth_ok_decide＋fp_of／fp_tool_leg，策略面（白名单闭集／401 报文／探活 IP／拒行分账）留 collector_proxy 本体＝与其「策略面不入 keyauth」口径对称。以上形制供其后续票对齐，落点形制归其面自定。
- R-2＝仅备案（P0 同型敞口提示）：门面 keyauth.py 的 encode 防线缺口——key_fp_from_headers（:140）与 fp_of（:149）均为裸 encode()，非 ASCII header 值在该路径可致 UnicodeEncodeError 抛入鉴权链。本仓事故形态在册＝rev17p 血案：compare_digest 收非 ASCII str 抛 TypeError、一次请求级异常整连接 drop 无 HTTP 响应（客户端读作「网关死了」RemoteDisconnected），修复两律＝字节面比对（bytes＋surrogateescape）＋鉴权路径总 catch fail-closed（真源票 OPS-1208-GWKEYAUTH 及其 P0 追补，blob 见字段五）。门面侧 fp 计算异常若逃逸＝同族形态（500／断连族）。仅备案＝不要求动作；该面是否补、如何补归其裁。
- R-3＝仅备案（P0 同型敞口提示）：门面鉴权调用链总 catch 缺口——装载腿 keys_load 有 try（keyauth.py :85-88／:97-100），但 auth_key_middleware（facade_gateway.py :2341 起）整段无 try／except（当轮现读计数＝0）＝fp 计算或查集异常无 fail-closed 包装。本面对照实然＝auth_ok 总 catch 包装（异常→False→干净 401）＋key_identity 总 catch（401 拒行路径异常→("none","none") 不 drop socket）。同上，仅备案不要求动作。
- 闭集外自造＝无。响应面与型匹配：R-1／R-2／R-3 均知会类＝响应面见字段七「无动作面」具名申明。

## 字段五：钉值取证面（全部当轮只读现跑；两仓成对讲法）

- 门面 gateway／keyauth.py＝blob f9f610110f81aebaef9befd0d16feb9906071ea9／158 行（该仓只读现跑 git hash-object＋wc）；该件最近笔 commit e6241e834fd76cca6e4a0180e007e92dc92d9f13（2026-12-11 10:34:05 +0800，面单含 gateway／keyauth.py＝git log -1 pathspec 现读）。本侧成对值＝本仓裁定件对同件「158 行」描述同栏并列（DECISIONS.md blob 90085e469f3fa482fdd0caa6f1479fb2d51b9e42／158 行文件／对拍节 :151 起）＝引用即漂移防御：其面取件以该仓现势 blob 为准，本侧行号仅作本链取证锚。
- 门面 gateway／facade_gateway.py＝blob 2bfc03b08f1833e1afb5676d9f01d7512c6c9939／4793 行；auth_key_middleware 段现读起行 :2341（该仓现势 blob 钉下有效；本仓无该件副本＝成对以本侧裁定件「门面 gateway／keyauth.py 158 行」登记句并列）。
- 本仓真值面（供其对账）：gateway／collector_proxy.py blob 1de1db2e7160986805b92dd8177f0ac43c71da8a／2011 行；key 族行号＝_raw_key :670／key_identity :684（fp 律 :698）／key_tag :714／_load_keybook :741（:770）／_key_ring :774／_auth_ok :830／_auth_ok_decide :843（:854-856）／--fp :1934；GATEWAY_VERSION rev17s（:90）；ANCHOR 0561495。
- 本仓 P0 两律真源票＝.collab／tickets／OPS-1208-GWKEYAUTH.md blob 89be86bfb71403dc199fa76be9b58cd4528ef89d／200 行（rev17p 事故形态与两律修复口径在该票在册）。
- 取证命令形制（其面复跑对账）：

        git hash-object gateway／keyauth.py
        wc -l gateway／keyauth.py
        git log -1 --format="%H %ad" -- gateway／keyauth.py

  （命令面斜杠按各仓实际路径还原＝上述叙述面全角斜杠纪律不外推至命令段。）

## 字段六：依据链

- DEC-HOST-20261211-KEY-SYMMETRY：DECISIONS.md blob 90085e469f3fa482fdd0caa6f1479fb2d51b9e42／158 行／节起 :151；关键行引文 ⟦现在的目的是 LLM 反代网关和 ComfyUI 分段网关，两款终端侧的网关都把 key 模块做成可复用的模块（不提取出来），来确保契约面、结构都一致，做到"绝对对称"。这样 NAS 侧算力池网关接入和3端架构的后期维护更简单⟧；通道行 ⟦门面面对称差额（两枚律细节）＝本面出知会交接件经用户转递，本面零写门面仓⟧；纵深行 ⟦本面既有纵深不得丢（对称时随迁）＝OPS-1208 P0 两律：surrogateescape 字节面比对＋鉴权路径总 catch fail-closed（rev17p 血案教训在册）⟧。
- 本仓挂钩票草稿＝.collab／tickets／drafts／OPS-1211-KEYSYM.md（三律对称表③节＝本件 R-2／R-3 的本侧成对展开；盘 blob 四十位＋行数随主理登记笔入链后回注本件 rev 段＝草稿态暂缺＝如实登记）。
- 关联件（对面仓侧，本侧不钉其行号）＝EXT-2026-12-11-keydist-proxy-receiver-v1（rev-2「契约级对齐非代码共享」口径）／TK-KEYAUTH-20261211／TK-KEYDIST-20261211-design——具名引用，其钉值归其链。

## 字段七：响应面与时效

- 领办域内销账动作＝**无动作面**（R-1／R-2／R-3 全为知会类：随动知会＋仅备案；其收口是否列项、两律是否补装、以何票型补＝其面自定＝字段四行型匹配申明）。
- 我方侧销待口径＝成文即销「待发」态（本件成文＋本仓登记完成＝我域义务面完成态）。
- 投递态归主理人窗登记（用户转递通道在裁定件在册）。
- 时效＝随领办域下一收口拍／其 KEYAUTH／KEYDIST 族后续票窗口；禁「尽快」类表述。

## 字段八：状态面闭集与回流挂钩

- 状态行（append-only）：
  - 2026-12-11 本席成文＋落盘＝置「已登记」。
  - 「已投递」归主理人窗回注；「已消费」归领办面回注；「已闭合」＝双侧账平后置。本仓禁回注前两者。
- 回流挂钩：本件若被本仓票链消费（如 OPS-1211-KEYSYM 完工收口引用）＝票链侧回流件引用本件号＋盘 blob 成对；本件不反向写他票票体。

（rev 段预留：后续修订在件尾续 rev 段，段间互不回改。）

---

## rev-1（2026-12-11，主理）— 术语勘正：「门面」＝C2 分段网关本体，非独立节点

用户四节点架构口径在册：A＝NAS 算力池网关／B＝NAS RoundAbout MCP 插件／C1＝终端 LLM 反代网关（本仓）／C2＝终端 ComfyUI 分段网关（领办域 comfy-split-gateway 仓）。本件及关联件全部叙述中「门面」一词勘正口径＝**C2 仓内主进程 `gateway/facade_gateway.py`（8188 统一入口，辖分段实例 20003-D／20004-T／20006-V）＝C2 自身**，非第五节点、非 A／B 任何一侧；该词沿自该件自称（facade），本侧引用造成歧义责任在本侧成文。字段二领办域／字段四 R-2／R-3 所指涉对象按本勘正统一读作「C2（门面进程 facade_gateway.py）」。四节点对位重申：本件对称链＝C1↔C2 互对拍，A＝fp 册第三消费者，B 与本链无关。

rev-2（2026-12-11，主理）— 落位随动：本知会件迁 outbox 桶（出件归 outbox 口径），正文不回改。

rev-3（2026-12-12，主理收线拍）— 状态面收口＋随动账更正登记。①C2 领办面回执件＝EXT-REPLY-20261211-KEYSYM-C2-ACK（其仓 outbox 原件；本仓归档＝.collab/inbox／ 同名件，盘 blob 现算见收线登记笔）＝R-2／R-3 两枚敞口对钉属实坐实（其仓现跑 keyauth.py blob f9f610110f81aebaef9befd0d16feb9906071ea9／158 行与我件字段五同值）。②其面处置＝TK-KEYSYM-20261211-P0TWOLAW 补装票全链闭环＋换码窗 23:49 新码在产＝本件「已消费」态由领办面回注成立（2026-12-11）；本侧领办面收口引用＝置「已闭合」（双侧账平：C2 两律在岗＝OPS-1208 纵深随迁项对称达成）。③随动账更正枚收讫：其仓 gateway／facade_gateway.py 现名＝gateway／comfy_gateway.py（C2RENAME 迁移票 rename 链连续，auth_key_middleware 起行仍 :2341＝本件行号引用零漂移，仅文件名字面换代）；现势钉值＝comfy_gateway.py blob d756933cf00f6933cf094c115e2fb5bebc225815（rev-1 随动枚）／keyauth.py blob 49bd57ae56292d458f3a4dca1c41ab80db3de2af；历史 facade 名引用零回改、以本枚登记换代。
