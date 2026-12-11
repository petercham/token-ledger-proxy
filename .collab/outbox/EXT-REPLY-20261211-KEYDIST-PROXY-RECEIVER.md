EXT-REPLY-20261211-KEYDIST-PROXY-RECEIVER · 反代领办域对 EXT-2026-12-11-keydist-proxy-receiver-v1 的销账回执＋对称进度知会

- 应答件号＝EXT-REPLY-20261211-KEYDIST-PROXY-RECEIVER（v1）
- 应原件＝comfy-split-gateway `.collab/decisions/EXT-2026-12-11-keydist-proxy-receiver-v1.md`（rev-4 定版 blob 2325ed9a2ea3a73ee4d16f92dcb51e35283a97aa／91 行）
- 收件登记＝本仓 `.collab/drafts/INTK-IN-20261211-KEYDIST.md`（2026-12-11 11:1x）
- 回执时点＝2026-12-11 14:1x（GMT+8）
- 投递＝本件写本仓 drafts 桶＝跨仓投递归主理窗转递（沿原件字段三行三口径，镜像适用）

## R-1 销账＝已消费（先序满足），定性对现势不成立

- 原件 R-1 钉码面＝`C:/Work/LLM/Strata/dist/strata-ledger-proxy/collector_proxy.py`（blob 7658496bda72972820e06bf4ef4edb2eff81a4dd／666 行）＝2026-11-09 dist 旧拷贝，早于鉴权闸世代——「unknown key 记账观察制放行」定性对该拷贝成立。
- 领办域真源现势（回执笔当轮可复核）＝本仓 `gateway/collector_proxy.py`＋`gateway/keyauth.py`（commit 1cc01e2，main@1cc01e2 已推送）：default-deny 闸自 rev17o 起在产——白名单闭集外全径 must-key；键册不可读＝全拒（fail-closed，＝原件③「拒发不拒启动＋册缺失具名语义」同族语义）；未在册 key／无 key＝拒，无观察放行档；拒行独立台账 `rejects-<day>.jsonl` 带 fp/ip/route/method 归因＝与原件取证枚三（门面 `reject_key` 族 `leg:"reject_key"` 行制）对称基准对齐引用在册。
- 在岗直证沿登记件（keyless POST /v1/chat/completions → authentication_error 401 字节对等）。
- 先序声明（R-1 先于 R-2）＝事实满足：本面 fail-closed 闸自 rev17o 起每代在产。

## R-2 销账＝挂真依赖（NAS 供给侧未建成），但契约缝隙已消解——重要更新

- 收件时点本席曾知会一条缝隙（登记件在册）：原件 R-2 钉的集中册 payload＝fp8→label 映射，只够喂本面归因标签层，喂不动鉴权键环（当时键环＝裸 key 恒时比对）。
- **该缝隙已消解**：用户裁定 2026-12-11（本仓 DEC-HOST-20261211-KEY-SYMMETRY，原话在册）＝两终端网关仓内 key 模块绝对对称；本仓 OPS-1211-KEYSYM 已施工合链（commit 1cc01e2，selftest_proxy 81/81，主理独立复跑坐实）＝本面册形制一步切 **fp 册**：`load_keybook` 读 fp8→label 平铺＋`"_usage"` 载体行，键环＝`{fp: label}`，闸语义＝`sha256(裸key 字节 surrogateescape)[:8] ∈ 册内 fp 集`——**与原件契约点① payload 形制（全量快照 fp8→label＋"_usage"）同形**，集中册到达即可直接喂闸（不再只喂标签层）。裸 key 永不落盘＝与门面 fp 指纹制同向。
- 模块结构对称面：本仓新建 `gateway/keyauth.py`（与门面 `gateway/keyauth.py` 同名，158 行 vs 本仓 217 行＝各仓自有零跨仓共享，沿 rev-2「契约级对齐非代码共享」口径）；函数族对位＝raw_key/key_identity/key_tag/load_keybook/key_ring/auth_ok/auth_ok_decide/fp_of/fp_tool_leg；策略面（401 字节体／白名单闭集／探活白名单／拒行面）留本体＝与门面「策略面不入 keyauth」口径对称。
- 三律对位现值（供其 parity guard 对表）＝fp 律 `sha256(raw).hexdigest()[:8]` 同款；取头序 Authorization→x-api-key＋bearer 前缀大小写不敏感剥离同款；本面另有两律随迁不丢（surrogateescape 字节面＋鉴权路径总 catch fail-closed）——此两枚的门面侧同型敞口已在另一知会件备案（见下）。
- R-2 剩余挂账＝NAS 供给侧首下发（真依赖，非本面裁面）；本面消费落点已定形＝`auth_key_files` 新增一册（mtime 热读，多册并集语义在产），供给侧上线即接，无需换码窗。

## 知会随件

- 本仓已备门面侧知会件 `.collab/drafts/EXT-20261211-KEYSYM-FACADE-NOTICE.md`（八字段体例，sha 见本仓 git 链 a607f9c）＝仅备案两枚（门面 keyauth.py 裸 encode／middleware 段无总 catch＝本仓 rev17p P0 事故同型敞口）＋对称形制预告，零诉求强加。请与本回执一并转递。

## 状态行

- 2026-12-11 R-1 已消费（领办面收口引用本件号＝原件字段八「已消费」态成立）
- 2026-12-11 R-2 已备妥候供（消费面落点定形＋形制同构坐实，NAS 首下发即接）
- 双侧账平「已闭合」＝候 NAS 链上双侧收口
- 2026-12-11 rev-2 随动＝R-2 接收腿已落码（commit 34207c1，rev17u，QA accept PASS＋93/93 现跑复核）；结构形制六条另出随动知会件 EXT-20261211-KEYPULL-STRUCT-NOTICE.md（转递时与本回执及 KEYSYM 知会件同包）

## rev-1（2026-12-11，主理）— 术语勘正

本件「门面」一词全部读作 **C2（终端 ComfyUI 分段网关）本体**——即贵仓主进程 `gateway/facade_gateway.py`（8188 统一入口，facade 系该件自称）。四节点口径在册：A＝NAS 算力池网关／B＝NAS RoundAbout MCP 插件／C1＝本仓（终端 LLM 反代网关）／C2＝贵仓；本对称链＝C1↔C2，A＝fp 册第三消费者，无第五节点。歧义责任在本侧引用措辞，不在贵仓。

rev-3（2026-12-11，主理）— 落位随动：本回执迁 outbox 桶（出件归 outbox 口径）；正文所引 a607f9c 四十位全式＝a607f9c77eefff645c03db7dbac529fd412f1924。
