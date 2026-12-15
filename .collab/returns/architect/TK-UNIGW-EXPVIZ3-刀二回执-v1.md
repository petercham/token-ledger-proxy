# TK-UNIGW-EXPVIZ-20261216-3 · 刀二回执 v1（架构席）

- 任务＝刀二三枚产稿（回执段＋APIDOC v4＋契约书 JQ4 修订段）
- 租约＝architect·`.collab/architect/**`·hash f3bd7765（leases.jsonl :49 现读）＝**如实登记**：任务指令含 `.collab/drafts/EXPVIZ3/` 落位而租约 glob 只含 `.collab/architect/**`＝drafts 两枚落位系主理修票笔（git 271dbb0 出件通道笔白纸「架构席产稿落 drafts/EXPVIZ3/＝写域内」）＝席位按修票后票面执行，落位与租约 glob 的口径差＝如实呈报请主理裁（如需补签 drafts glob 或改道 outbox 暂存均归主理通道）。
- 纪律核盘＝三枚产稿＋本回执；零改码、零改 docs、零 commit、零 push；转正 outbox/docs 零触（归主理代写通道）。

## 三枚产出（路径＋行数＋哈希）

| 件 | 路径 | 行数 | sha256（整文件） | 件尾自哈希（sha256(哈希行之前全文)） |
|---|---|---|---|---|
| 回执段 v1 | `.collab/drafts/EXPVIZ3/回执段-v1.md` | 92 | da6609352a86853da82c647c287a04626e5fc170a08aac681bfb73cd3466697f | af85056b786126c48b5e8053bd907944d829aa1be7c9e2665639a662d87e9be4 |
| APIDOC v4 段 | `.collab/drafts/EXPVIZ3/API-DOC-v4-段.md` | 450 | d46530de603f0d691c23454b9cba0c24dd44df087650797f5978fef6c026ff5e | 0734d214a0ad9959e206cd758bcb8ca20b797b0d8118adeec62f2995e0e1f069 |
| 契约 JQ4 修订段 | `.collab/architect/契约书JQ4-contract-jq4-修订段-20261216.md` | 74 | 575ed10bf007fc438e663627ef5b459cfc7551f46b5d802338db5162c152e3c3 | （段落件＝无自哈希尾制式，沿修订段先例） |

自哈希口径＝沿 v3 验真口径（sha256(哈希行之前全文原始字节)＝对 v3 现件复算 `76261a62…` 逐位对等后套用；回填后正文零改）。

## R-1 / R-2 一句话给值（随回执件）

- **R-1**＝有改动（/comfy/status 查询面收口换代）／已生效（服务重启加载新码，生效时刻 2026-12-16 05:52 HKT＝运行进程启动时刻直证）／当前版本对外面值＝内核 `rev17z`（GET /capabilities 免 key 现读）＋生成域组件 `rev17g`＋插件身份 `comfy-split-gateway`（零 commit 哈希入正文）。
- **R-2**＝segments[] 定态、不恢复旧 ports[] 形制；附完整新版 schema＋缺省态/外露态两样例＋A 两条路＝①适配聚合判据（数量/占用/可登性＝role=="D" 段行 instances/in_flight 之和＋instances_up/all_open 联合）②确需逐实例三元组＝向 C 侧提外露需求按实例名白名单定向恢复「D 承载口」子集（machine_id 经 /gateway/status 免 key 面合成）；「恢复 v3 旧格式」诉求按裁定口径婉拒＋给可机读替代判据。

## 取证面清单（现读在册·禁凭记忆）

| 面 | 读数 |
|---|---|
| 活体 8080（pid 61184 现听·netstat 直证） | `GET /capabilities` 免 key＝`gateway.version:"rev17z"` 面值现读；`GET /comfy/status` 免 key＝401 `{"error":{"type":"authentication_error","message":"missing or wrong API key"}}`（len=82＝§1.3 逐字体在岗直证）；`GET /facade/status` 免 key＝401（别名腿在岗）；`GET /gateway/status` 免 key＝unified-status/v0 壳 `machine_id:"AI-Space002"` 现读（回执段 machine_id 合成读法指路面） |
| 进程装载时刻 | Win32_Process pid 61184 CreationDate＝2026-12-16 05:52:32（回执段 05:52 HKT 给值源） |
| 上游承载口 TCP 现测 | 1101/2001/3001 三枚 connect 全 UP（样例 instances_up/all_open/upstream_up=true 取值对位，非造数） |
| 现码查询面 | comfy_gateway.py h_gateway_status（:4016-4104）＝segments[] 角色聚合出包＋_decl_expose_names 按名回读腿（:3999）＋expose 臂 ports[] 五键行（:4086-4088）＋last_good 档位直读腿（:4096-4103）＝样例逐键构造对位 |
| 申报本体 | plugin_declaration.json＝guard_entries 三枚（comfy-A:1101:D／comfy-B:2001:T／comfy-V6:3001:V）＋route_prefixes＝["/comfy","/facade/status"]＋contract 字段＝backend-plugin/v3＋status_exposure 节缺位＝缺省态在岗 |
| 自校验器 | plugin_declaration.py :37 附挂节名分扩入＋:265-276 形状闸＋:371-389 name 命中降格臂＝回执 expose 臂语义陈述的真源 |
| 守卫册读数（本窗复跑） | selftest_termdom_rename.py＝**55 passed 0 failed**（T3a-T3k 十三格全 PASS 含 T3g 缺省态文本级零 vport／T3j expose 臂恰含白名单行）；selftest_comfy_split_parity.py＝**51 passed 0 failed**；解释器＝start-proxy.bat 钉真主 C:\ProgramData\anaconda3\python.exe（裸 python 缺 aiohttp＝直证） |
| A 工单点名自查命令回应 | 我方无 key 明文（已焚）＝带 key 面沿 §1.3/§1.4 守卫在册读数＋回执段注明「A 侧持 key 复验」；无 key 401 逐字体＋现码构造＝新形制顶层键 segments/role/last_good 族直证路径在回执段「复验指引」脱过程陈述，零造数 |

## 噪声自审（DOCPROD 判据 grep 全模式）

- 判据模式＝`腿|臂|现读|在册|白纸|租约|签注|主理|席位|先验红|守卫|候裁|刀[一二三]?|TK-|OPS-|D-2026|commit|fbbb8f7|3d97cf0`（沿 v3 基线零命中校准＝v3 对同模式除「窗」三枚既有语境外零命中）。
- 回执段-v1.md＝**0 命中**；API-DOC-v4-段.md＝**0 命中**；facade 计数＝**1**（仅 §2 过渡别名注一行＝「过渡别名具名一处」允许位维持）。
- 契约修订段＝治理族修订段件＝体例允许内部指针（供转正代写）；其誊入正文的 before/after 段面值经审＝零票号入契约正文（§九 append 节票号沿 §七/§八 先例形制＝转正时归主理处理沿例）。
- APIDOC v4 diff 射程复核＝v3→v4 改动面逐处＝§0 :13 段账声明／§2.6-2.7 主实例去 vport 字面／§2.9 全节换面／§4.8/§4.9 指路段／§7 不做清单补一行／哈希尾行＝其余面逐字节随滚零动。

## expose 臂名分面值清单（回执段在册给值）

- 登记实例名＝`comfy-A`／`comfy-B`／`comfy-V6`（申报本体现读）；D 承载口＝`comfy-A`。
- 白名单形状＝按名不按端口（`expose: ["comfy-A"]` 样例在回执段外露态样例对位）；缺省态＝节缺位＝`ports` 整键不出现。

## 敞口与如实登记

- APIDOC v4 样例的在途/门开读数（instances_up=1/all_open=true/in_flight=0）＝TCP 现测 UP＋申报现账构造；带 key 全回包逐字节复验归 A 侧持 key 复跑（节点4 验收格「带 key 面＝A 侧持 key 复验」沿册）。
- 回执段未自列候裁批次；转正投递归主理转递窗（A 工单字段三行三同判）。
- 契约版本零滚（v3 维持）＝修订段三处新增全为 append/滚写面值＝§九 append 节编号沿用（现本体末节＝§八）。
