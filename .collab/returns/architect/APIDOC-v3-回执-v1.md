# APIDOC-v3 回执 v1 · 架构席 · 接口文档 v3 生产级重写完工

成品＝`.collab/outbox/EXT-2026-12-16-C-A-CGW-API-DOC-v3.md`＝**421 行／24,198 字节**；
成品全文 sha256＝`81708da36345e4fce1945f6f50f525c8345bf70f89410aef0a3272d71538400f`；
件内自哈希（口径＝末行之前全文含上行行末换行·不含末行）＝`76261a62f7bcab3c9ae2f0d4f2f588625360a34efaead4efb19b3d3805b218f9`＝落盘后现算回填＋复算恒等直证（复算脚本与 v2.2 收账先例同款：head -n 420 面入哈希·哈希行不计入哈希面）。

## 噪声自审计 grep 读数（成品全文·grep -cE·全部零命中）

清除模式逐项读数（0＝零出现达标）：

- 票号族：`TK-`=0 `OPS-`=0 `INTK-`=0 `INTK`=0
- commit/哈希引用：`commit`=0（哈希串扫描＝全文 16+ 位十六进制仅四枚＝prompt_id 样例三枚＋自哈希行一枚，零 commit 哈希）
- 过程词：`刀一`=0 `刀二`=0 `取证`=0 `现读`=0 `直证`=0 `随滚`=0 `合链`=0 `租约`=0 `签注`=0 `沿册`=0 `挂账`=0 `如实登记`=0 `候A`=0 `退场`=0 `换面`=0 `作废`=0 `取代`=0 `变更史`=0 `勘正`=0 `白纸`=0 `缺位`=0 `口径`=0 `面值`=0 `在册`=0 `钉死`=0 `热读`=0 `版本针`=0 `活体`=0 `现码`=0 `现网`=0 `现听`=0 `遮位`=0 `epoch 臂`=0
- 判词/回执引用：`判词`=0 `回执`=0
- 内部代码行号：`:[0-9]{3}`=0
- C 侧内部路径：`config.json`=0 `collector_proxy`=0 `comfy_gateway`=0 `keyauth`=0 `\.py`=0 `scratch`=0 `config-bak`=0 `data/`=0（正则 `(gateway|data|archive|tests)/` 面命中＝仅 `/gateway/status` 路由名两处＝对外路名非仓路径）
- pid/取证时刻/工具名：`netstat`=0 `mtime`=0 `pid [0-9]`=0 `sha 前`=0（`pid` 词面命中全部＝prompt_id/history/{pid} 路由与字段语义名）
- 版本沿革：`v2.0`=0 `v2.1`=0 `v2.2`=0 `取代声明`=0（沿革节零载，收尾一行＝版本面值 rev17z＋基准日 2026-12-16）
- facade 字样＝**1 处**＝§2 过渡兼容注一行具名（`GET /facade/status`＝`/comfy/status` 等价别名·将退役）＝任务指令许可的唯一具名处

## 面值取证面（只读探针·零写路径·零提交作业）

- 活体＝8080 单听（1101/2001/3001 三 vport 在听直证）；内核版本面值 `rev17z`＝`GET /capabilities` 回包 `gateway.version` 现跑直证（4243 字节·两条 capabilities 字节对等）。
- 内核 401 逐字体＋`WWW-Authenticate: Basic realm="gateway"`＋Content-Length 82＝现跑直证；非豁免路无 key 全 401（/comfy/* 九路探测＋/history /queue /ports /v1/ports /watchlist /ledger-metering /metrics /v1/models 全 401 同体）。
- 生成域门闸 401 四具名 message 面值＝现码逐字直证（`gateway key ledger not available`／`no gateway key provided`／`gateway key not registered`／`gateway key gate error`）；带 key 现网触达腿＝明文 key 已焚＝沿 QA 窗读数＋A 侧持 key 复跑口径（文内以事实陈述呈现，不带取证过程语）。
- `/comfy/status` 行键 role D/T/V＋逐 vport in_flight＋queued 键不含＝现码构造直证；`/comfy/ports` 虚拟 8188＋`dit_ports:[]`＋`routable:false`＋rev17g＝现码直证；错误臂三段体 404/405/502 逐字＝现码直证；shape 族两式＋权重族扁平两式（`weights`/`unlock_ref`/`nodes` 键面）＝现码直证；history entry `prompt[1]="gateway"`＝现码直证；`generated_at` epoch int＝现码直证＋`/gateway/status` 现跑直证。
- 路由册在册闭集＝现码 `_build_app` 逐枚直证（11 路＋过渡别名一枚）＝与文内全表逐路对位。
- 样例凭据/键标签占位符化＝`<API_KEY>`／`<label>`／`<fp8>`；prompt_id 样例沿用既有交接件真实样例值。

## 落位与纪律

- 落位三枚＝outbox 成品一枚＋本回执一枚＋`.collab/architect/三书新鲜度审计-20261216.md`（另任务）。
- 只读探针取证窗落 `.scratch/ARCG-APIDOCv3-1216/`；零写路径零提交作业；不 commit 不 push（主理收账）。
- 明文 key 已焚＝带 key 面未复打＝沿 QA 窗读数＋A 侧复跑口径如实呈现，禁造数零违例。
