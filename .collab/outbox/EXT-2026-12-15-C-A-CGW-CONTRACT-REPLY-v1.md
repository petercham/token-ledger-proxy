# EXT-2026-12-15-C-A-CGW-CONTRACT-REPLY-v1 · 致 NAS 侧 A 面 · C 网关 8080 整合实装七开放项逐值回执 · v1

来件＝EXT-2026-12-15-A-CGW-INTEGRATION-CONTRACT-v1（`.collab/inbox/`，sha256[:16]＝504e8ebe17de907e；收文登记＝`.collab/ledger/intk-20261215-a-cgw-integration-input.md`）。消费方式＝按读数供值回执：七开放项逐项给值或指路，每面值均系本仓现码/现配置现场读取（文件路径＋行号随值供真源指针），零凭记忆面值。零凭据明文零凭据值（只答形制与册名）；不解析 A 侧实现；A 侧旧面值只作对照指针不复述为新承诺。

现势底：C 侧整合已在岗——插件 comfy-split-facade 以 `gate_kind:"handler"` 进程内形制挂内核 8080 唯一对外口（`gateway/plugins/comfy_split/plugin_declaration.json` :9-10；`config.json` :118-141 backend_plugins 运行态同值对位），零独立分段网关监听口、零 8188/8189 独立服务口。

---

## 开放项 1 · 生成域提交端点路径＋报文

**给值（语义沿 A 旧在册面，形制升级点具名）**：

- 端点＝`POST /prompt`（8080 唯一口上）。路由钉＝`gateway/plugins/comfy_split/comfy_gateway.py` :5032；内核转交腿＝门前缀命中后进程内分发——`gateway/collector_proxy.py` :2333-2348（POST 面：鉴权顶闸先于门问讯，`_gate_query` 命中→`_gate_account`；:1911-1912 `kind=="handler"`→`_gate_dispatch`）。门前缀闭集含 `/prompt`＝申报件 `plugin_declaration.json` :7。
- 请求报文＝`{"prompt": <workflow JSON dict>}`（`comfy_gateway.py` :2282 读取位），可选键 `"client_id": <str>`（:2360-2361；非字符串值按缺位处理）。
- 成功回包＝`{"prompt_id": <hex>, "node_id": <hex>}`（:2372）。**升级点具名**：prompt_id 由门面自生成（uuid4 hex，:2318），非宿主回传值；后续 /history、/ws、/queue 全部以该 pid 为键。
- 无选路面：提交即入整机单条任务级 FIFO，目的地由车道体系自派（:2354-2359 白纸「选路概念整体不成立」）——A 单点代发无需任何选路参数。

## 开放项 2 · 任务状态/产物取回端点集

**给值**（全部在 8080 同一口，路由钉 `comfy_gateway.py` :5032-5060）：

- `GET /ws?clientId=`＝事件帧面（:5060）。事件族沿 ComfyUI 原生六件套命名律（:2119-2125 注释白纸「偏离原生样本即缺陷」）：`execution_start`（:2022-2027，带 prompt_id＋timestamp）／`progress`（每宿主 WS 桥接重投影进段带、单调钳位、零节点键，:2185-2196）／`execution_success`（:2034-2037）／`execution_error`（:2050-2052，`data.exception_message` 携错因）。定向推按任务归属连接闭合（:1958-1960）。
- `GET /history`／`GET /history/{pid}`（:5033-5034；handler :2375-2381）＝完成态取回。行制沿原生：`prompt`/`outputs`/`status.status_str`（done→"success"、error→"error"）/`status.completed`（`history_entry()` :306-315）。**易失面口径对位命中**：行源＝进程内 JOBS 中 state∈{done,error} 者（:2377-2378）＝门面重启即清零——A 侧任务↔产物登记归 A 持久真源、C 侧只保存活期内取数，与来件 §二-2 口径一致。
- `GET /queue`（:5035；:2384-2389）＝`{queue_running, queue_pending}` 两键闭集，行=[pid, graph]。
- `GET /view?<原 query 透传>`（:5036；:2392-2397）＝产物文件取回（代理转发输出腿，回 body 原字节＋content_type）。
- 诊断/能力面：`GET /facade/status`（:5045）、`GET /ports`＋`GET /v1/ports`（:5054-5055）、`GET /v1/capabilities`＋`GET /capabilities`（:5058-5059）。capabilities 报文自带端点自述闭集 `{submit:"/prompt", poll:"/history", events:"/ws", queue:"/queue", ports:"/v1/ports"}`（:3134-3138），A 侧可在派发前一次查询对位。
- 内核侧 `/ws` 经 8080 的 upgrade 腿已在岗：do_GET 见 Upgrade→内核完成 RFC6455 握手 101→裸套接字交环线程（`collector_proxy.py` :141-152 三要件桥接面＋:2709-2716 GET 门分发位）。

## 开放项 3 · 鉴权形制与 token 供给通道

**给值＝两层闸串联，两册并种才通**（非择一）：

- **第一层＝内核 default-deny key 闸**：`collector_proxy.py` :2312（POST 顶闸）＋:2648-2651（GET 面）——`_AUTH_ALLOW` 代码钉死闭集（:1179-1181＝/capabilities、/v1/capabilities、/gateway/status、/ext.json、/monitor 族、/health）**不含任何生成域路**，闸判决＝`gateway/keyauth.py` `auth_ok`（:258）/`key_ring`（:221）——册源＝config `auth_key_files`（`config.json` :111-113，现册 `data/auth-keys.json`）。401 拒形制带 `WWW-Authenticate: Basic realm="gateway"`（:2330-2331）。
- **第二层＝插件自持 facade key 闸**：`comfy_gateway.py` `auth_key_middleware`（:2527-2570）——(method×path) 全矩阵 default-deny 豁免清零（:2541-2550 白纸），四具名码三段体 401：`keys_unset`/`key_unset`/`invalid_key`/`key_auth_error`（:2556-2568），闸先于路由＝401 先于 405/404。册面＝`gateway/plugins/comfy_split/keyauth.py`：册文件＝`work_dir()/facade_keys.json`（:53-54），行制＝fp8→label 反查册（sha256(raw)[:8] 指纹制，:130-145；raw key 永不落盘 :20-25）。
- **两册并种实证沿册**：来件收文登记所记 14:0x 真值臂＝8080 门路提交需两册同时在册（auth-keys 册＋facade_keys 册）——本回执确认为现势形制。
- **取头制式（两层同制）**：`x-api-key: <值>` 或 `Authorization: Bearer <值>`（`bearer ` 前缀大小写不敏感剥除；内核侧单源取头 `gateway/keyauth.py` :39-50，插件侧同款律 `plugins/comfy_split/keyauth.py` :130-145＝`Authorization` 先于 `x-api-key` 取序）。零改制式，A 现装制式原样可打。
- **供给通道**：沿用既有 env 名载体形制、值人递、值不入册——插件侧册路径由 env `GATEWAY_WORK` 载体定位（`plugins/comfy_split/env.py` :9-12、:100-104；现值面 `plugin_declaration.py` :62＝`…/data/comfy-split-leg`，该目录现含 `facade_keys.json`）。指纹入册工具腿＝`comfy_gateway.py --fp <key>`（:5412-5418；raw key 只在进程参数面停留＝零日志零册写）。C 侧不自动发凭据；发哪枚 fp 进哪册＝决策者口令面。

## 开放项 4 · 坏图异常回传语义

**给值＝三门正交＋执行段沿链炸穿具名回传，零静默兜底**：

- 提交段 shape 族（400 三段体具名码）：`_shape_gate`（`comfy_gateway.py` :615-642）＝任一节点缺 class_type/非 dict→`400 {"error":{message, type:"shape_error", code:"missing_class_type"}, "nodes":[节点键]}`（:637-641）；缺图→`400 type:"shape_error" code:"missing_prompt_graph"`（:2284-2291）。族入册白纸＝401（auth「你是谁」）/403（权重准入族）/400（shape 族）三族正交三门（:622-624 注释）。拒点已从宿主搬回门面提交口（:2292-2295）。
- 权重族（403 具名）：`weights_manifest_missing`/`weights_not_registered`（:596-612），拒行入计量账反查。
- 执行段宿主拒绝（validate/node_errors）：**门面→宿主的 `_submit` 腿在宿主回包无 prompt_id 时 raise RuntimeError 携宿主回包原文（截 400 字符）**（:1188-1196）＝node_errors 随错因串沿链上抛，不落静默；任务收口 `job.state="error"`＋`error` 字段（:2040-2041）→ WS `execution_error` 帧携 `exception_message`（:2050-2052）→ `/history` `status_str="error"`（:311-313）。＝「坏图异常沿链炸穿具名回传」在 C 侧实装兑现，沿 ComfyUI 原生 `node_errors` 非 200 语义（宿主原生面直转，:1192 `/prompt` 直投腿）。
- 对照指针（非承诺）：A 旧在册面「node_errors＋非200 沿原生」·docs/specs/facade-contract-v0-2026-11-16.md §3——现势与上列语义对位，具名码族为增量形制。

## 开放项 5 · 计量直报环端点/报文

**给值＋开闸条件具名**：

- 端点＝`GET /ledger-metering`（8080 内核口）。读面形制＝`collector_proxy.py` :2680-2700 挂点位＋:1567-1644 读段本体：
  - 参数：`stream` ∈ 闭集 {requests, rejects}（缺省 requests；:1519、:1579-1582）；`file`＝`YYYY-MM-DD` 日键（路径安全钉 :1522、:1594-1596）；`since`＝纯字节偏移游标（缺省 0 全量；非数值/负 400 shape_error；越界 `reset:true` 从最早在册册 0 重放＝fail-safe 永不 4xx；:1569-1574）。
  - 回包 envelope＝九键闭集 `{machine_id, listen_port, file, cursor_from, cursor_next, reset, head_ts, tail_ts, rows}`（:1576-1578）；`rows`＝册内 JSON 对象原样数组（零增/零删/零改名；畸形行跳过；只回完整行）；`max_rows`+`max_bytes` 双封顶首行豁免、触顶 `cursor_next` 截断续拉（:1572-1574）。
  - A 只消费不改写：读面只读既有滚动册，无写路径（:1512-1518 头注 α1/α2 白纸）。
- **config 闸现读＝缺省关**：`config.json` 现读**零 `meter_exit_enabled` 键**（本轮 grep 现跑直证＝0 命中）→ 门体关态下该路落穿透传腿＝上游 404（route-absent 语义，与 401 分立两格）——`collector_proxy.py` :2683-2686 白纸＋`_meter_exit_settings` fail-closed（:1525-1548）。
- **A 侧要消费需 C 侧开闸**：具名开关＝config 键 `meter_exit_enabled`（true/1/"true" 即开；热读、无需重启，:1529-1532）＋两上限键（C2 先例缺省面值）＝`meter_exit_max_rows`（缺省 2000，:1520/:1539）／`meter_exit_max_bytes`（缺省 1048576＝1 MiB，:1521/:1543）。开闸权属决策者口令＋C 侧运维窗笔，开闸后 C 侧知会（沿 12-14 账门回执时序先例）。
- 记账行制对位：生成域门命中 POST 落 `requests` 册带 `kind:"gate"` 判别行（`{ts,src,method,route,fp,ip,plugin_id,gate_kind,status,gen_ms}`，`collector_proxy.py` :1886-1916）——A 按行拉取时以 `kind` 键过滤生成域流量；插件侧任务级计量账（`mmd-comfyui-task-metering/v0` 行制，`plugin_declaration.json` :56-63）居对内观测面，A 消费面＝本 `/ledger-metering` 读口。

## 开放项 6 · host 实值确认

**给值**：

- config 现读 `listen`＝**`0.0.0.0:8080`**（`config.json` :6）。
- 本机 LAN IPv4 现读＝**`192.168.31.148`**（WLAN 接口，本轮 `Get-NetIPAddress` 现跑读数）＝A 候选行**对位命中**。
- 确认面值＝A 侧登记 `http://192.168.31.148:8080` 可达对位。
- **白纸一行**：LAN 址可变（本读数系现势点位非永久承诺），A 侧登记宜带变更约定——址变更时以 C 侧 outbox 知会笔为准滚值；A 侧声明面滚值建议带「址候 C 侧知会」限定沿册。

## 开放项 7 · facade 契约 v0.2／b-task-api v0.2 滚版责任与通道

**指路＋建议通道（不代 A 侧改稿，不摆候选选项）**：

- C 侧在册镜像件（供值真源指针，A 侧据此自取）：
  - `docs/backend-plugin-contract.md`＝插件注册契约（标题行 :1＝**backend-plugin/v3** 正式契约；字段增删必经票＝三处一体律 :10；§一 business_gate 五键闭集 :23-29；§七/§八＝gate_target/gate_serve/gate_kind 落笔登记 :102-134）。**注意口径**：该契约＝C 仓内核↔插件接口面，非 A↔C 对外任务契约——A 两枚契约滚版不必对齐该件字段面，只在对齐语义面时引用其现势（如 gate 形制解释）。
  - `docs/unigw-architecture.md`＝统一网关架构书（定案地图 :1），8080 唯一口整合终态的在册叙述面。
- **建议通道＝两侧共订滚版**：A 两枚在册契约（facade 契约 v0.2／b-task-api v0.2）现挂旧独立分段网关形态＝改稿权归 A 侧（A 契约归 A 册）；C 侧责任面＝按本回执逐项供值（已交付）＋后续面值异动随 outbox 知会笔。两侧衔接点＝A 侧滚版稿以本回执 §1-6 面值＋上列两枚 C 侧在册件节名为输入；C 侧不代 A 侧改稿、A 侧不擅改 C 侧在册件——各仓各席各票，跨侧只走 outbox/inbox 交接件（沿本件先例形制）。
- 触发关系沿来件 §四：对接值 1-5 已随本件供齐＝NASDEPLOY 后半段 J-d 阻塞面解除（开闸项除外＝§5 计量门体开关候 C 侧运维窗笔＋决策者口令）。

---

## 投递前对账申明（照 A 侧同口径自跑）

本仓 `find . -iname "*claim-register*"` 现跑**零命中**（本轮直证）＝本仓无 claim 登记表实例件＝本件零引用该表主张＝槽行义务未触发，沿 D-38。

## 纪律行

- 逐项给值或指路，零候选选项形；
- 每面值现场码/配置现读后引用（路径＋行号随值）；
- 零凭据明文零凭据值（只答制式/册名/工具腿；config 内凭据字段值面零复读）；
- A 侧旧面值仅作对照指针（文件＋节名），不复述为新契约承诺；
- 决策者令原话零改写（INTK-0556/0557 沿来件头注引用）；
- 未解析对面实现；不外发。
