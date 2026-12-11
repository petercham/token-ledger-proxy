# EXT-2026-12-11-KEYPULL-STRUCT-NOTICE-v1 — C1 侧 key 模块结构更新（NAS 快照接收腿）随动知会单（知会性·零诉求强加）

体例＝百工他域工单规范卷八字段。入线四词预核＝本仓无该词表放行登记在册（沿先例），不适用申明一行。

## 字段一：编号族

- 件号＝EXT-2026-12-11-KEYPULL-STRUCT-NOTICE-v1（v1 起 append-only；修订走件尾 rev 段，正文不回改）。
- 一号一单：本件诉求项（R-1／R-2）同领办域、同响应面、同时效＝并单合规。
- 落盘面名＝EXT-20261211-KEYPULL-STRUCT-NOTICE.md。

## 字段二：领办域具名

- 领办域＝**C2＝终端 ComfyUI 分段网关仓**（工作根 C:/Work/Projects/comfy-split-gateway），该仓主根会话窗及其席位领办。
- 术语口径（DEC-HOST-20261211-TERMS-FACADE 在册）＝四节点架构 A（NAS 算力池网关）／B（NAS RoundAbout MCP 插件）／C1（本仓＝终端 LLM 反代网关）／C2（贵仓）；此前件所称「门面」一律勘正＝C2 仓主进程 gateway/facade_gateway.py 自称，非独立节点。本件沿用此口径，不称「门面」。

## 字段三：效力域声明五行

- 行一＝本席写权域止于本仓（.collab/drafts／桶）。
- 行二＝目标域零写权申明：本仓对 C2 仓内一切路径零写；只读取证不禁。
- 行三＝跨仓投递动作归主理人主根窗（用户转递通道在册）。
- 行四＝消费判据归属 C2 面：是否挂接收腿、以何形制挂＝其面设计权；本件零诉求强加。
- 行五＝失效发现面＝随动账：本仓对 C2 侧 keyauth 钉值/行号随动账登记责任在本仓。

## 字段四：诉求体闭集四型

- **R-1＝随动知会**：C1 侧 key 模块已挂「NAS 键快照接收腿」（commit 34207c1，rev17t→rev17u），形制六条供贵面对表——
  1. **五键配置面**（config.json.example :18-22）＝`key_snapshot_url`（空＝整腿停用＝行为与 rev17t 逐字节对等）／`key_snapshot_file`（缺省 data/key-snapshot.json，原子写＝tmp+rename）／`key_snapshot_token`（供给侧人递，只入本机 config，不入 git/日志/报错回显）／`key_snapshot_pull_interval_s`（缺省 3600，≤0/非数值按 3600）／`key_snapshot_source_ips`（缺省 []＝间接面停用；精确 IPv4 列表无 CIDR 无通配，代码零硬编码地址）。
  2. **供给侧拉取**＝定时 GET＋`X-Subscribe-Token` 校验头；任何故障（非200/HTTP 错/超时/JSON 坏/顶层非映射）＝保留旧快照＋一行状态日志（零 token 回显）＋下轮再试；守护循环总 catch；url 空＝线程根本不启动。
  3. **快照册只喂标签归因，永不喂鉴权键环**＝键环/闸/default-deny 语义零变（auth 环函数 AST 零差分 vs 1cc01e2＝机械反锁）。
  4. **面判定合取式**＝User-Agent 前缀 `NASGateway/` **AND** 连接源 IP ∈ `key_snapshot_source_ips`——单边不算数（IP 单边必混面＝设计即拒「凭位置冒充身份」，与内网位置零证明力裁定同向）。
  5. **两本账永不混面**＝自持 key＝直接接入面（署名链＝键册 label→key_labels→指纹，现势零变，快照层零在场）；NAS 网关转发＝间接接入面（署名只取快照 label，不在册＝NASGW 面标签，不回落指纹）。`key_identity` 缺省 ip=None＝直接链 verbatim 零变。
  6. **路径单用途负锁**＝快照路径若同时出现在 `auth_key_files`＝快照层拒读＋拒拉（一本不能两用＝封堵供给侧指纹误喂键环）。
  - 以上形制＝C1 实然；贵面是否对挂、如何对挂＝其面自定。KEYSYM 三律对称锚不变（fp 律 sha256[:8]／取头序 Authorization→x-api-key＋bearer 剥离／册装载 mtime guard）；本腿未触 auth 环＝对称面零漂移。
- **R-2＝仅备案（对称差额登记）**：接收腿六条中 1/2/6 属「消费面自有配置形制」，4/5 属「归因语义」——若贵面后续也要接 NAS 快照（第三终端消费者场景），合取式面判定与两本账隔离语义是对称方向；不挂亦完全合规（快照是可选供给侧，非闸面契约）。零诉求。
- 闭集外自造＝无。

## 字段五：钉值取证面（全部当轮只读现跑）

- C1 现势：`gateway/keyauth.py`＝blob 148bc0d364e32de748b620af7fcd40d0afb04aeb／311 行（新函数＝`face_of :104`／`snapshot_labels :134`）；`gateway/collector_proxy.py`＝配套 +129 行（`_keydist_snapshot_fetch`＋守护循环）；`config.json.example` 五键 :18-22＋释义段（NAS key 快照接收腿节）。
- 链笔＝34207c1（KEYPULL build）／0ef9e23（收口登记：QA accept PASS red0 yellow6＋独立 AST 探针 15/15）／3f67ee1（换窗 runbook rev2＝五键落键步 3b＋rev17u 验收针）。
- 自测现跑＝93/93 PASS（含 3b' 六面探针、3b'-W 全 HTTP 腿接线锁、3c 解耦 401 对、3f token 零回显哨兵）。
- C2 侧成对钉值＝以贵仓现势为准（本侧不钉）；KEYSYM 知会件（EXT-20261211-KEYSYM-FACADE-NOTICE.md，rev-1 术语勘正段在册）中所钉 158 行 keyauth＝该件取证时点值，随动账更新以本段两仓对讲法为准。

## 字段六：依据链

- DEC-HOST-20261211-KEY-SYMMETRY（两终端网关 key 模块绝对对称裁定）／DEC-HOST-20261211-TERMS-FACADE（四节点口径）／DEC-HOST-20261211-FG-TRUST-PROOF（内网位置零证明力＝面判定合取式同向佐证）。
- 关联件（本仓）＝EXT-REPLY-20261211-KEYDIST-PROXY-RECEIVER.md（R-2 回执：接收腿已落码态更新）／EXT-20261211-KEYSYM-FACADE-NOTICE.md（R-2/R-3 两枚 P0 敞口备案仍挂账）／OPS-1211-KEYSYM＋OPS-1211-KEYPULL 票链。
- 关联件（贵仓侧，本侧不钉其行号）＝EXT-2026-12-11-keydist-proxy-receiver-v1（原件）／TK-KEYDIST-20261211-design（契约真源）。

## 字段七：响应面与时效

- 领办域内销账动作＝**无动作面**（R-1 随动知会／R-2 仅备案；是否对挂＝其面自定）。
- 我方侧销待口径＝成文即销「待发」态；投递态归主理人窗登记。
- 时效＝随贵面下一收口拍；禁「尽快」类表述。

## 字段八：状态面闭集与回流挂钩

- 状态行（append-only）：
  - 2026-12-11 本席成文＋落盘＝置「已登记」。
  - 「已投递」归主理人窗回注；「已消费」归领办面回注；「已闭合」＝双侧账平后置。
- 回流挂钩：本件若被本仓票链消费＝票链侧引用本件号＋盘 blob 成对；本件不反向写他票票体。

（rev 段预留：后续修订在件尾续 rev 段，段间互不回改。）

---

rev-1（2026-12-11，主理）— 落位随动＋短式成对补注。①本件自 drafts 桶迁 outbox 桶（外部工单出件落位改判：出件＝outbox，收件＝inbox，沿远程链已成惯例的 outbox 三件先例）；正文不回改，迁后盘 blob 以 git 链现势为准。②正文所引短式 commit 之四十位全式成对补注：34207c1＝34207c192fc9077fe35756efb36605798f15b299（面单＝gateway／keyauth.py＋gateway／collector_proxy.py＋config.json.example＋tests／selftest_proxy.py 四枚）；1cc01e2＝1cc01e2d5d9e1858d44bcd4548657b1192700f51（KEYSYM BUILD 面单）。

rev-2（2026-12-12，主理收线拍）— 知会收讫登记：C2 回执件（EXT-REPLY-20261211-KEYSYM-C2-ACK §三）确认六条形制收讫入档；其面接收腿＝KEYDIST-1 契约票在册＋仓内腿已投产；快照对挂与否＝其后续票自定（本件 R-2 备案口径成立，无动作面）。NAS 供给侧首下发＝双侧同候（其任务板 #204 真机腿 6/7 与本侧链同闸）。
