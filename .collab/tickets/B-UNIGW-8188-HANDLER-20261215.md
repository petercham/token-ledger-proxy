# B-UNIGW-8188-HANDLER-20261215 — 门面腿 handler 化：8189 真实口退场、8188 虚拟口归位内核门表

- 席位＝架构席（开票＋票面全权）＝2026-12-15
- **本件＝作废另立**：原票面系主理人亲笔草稿，经用户裁定（2026-12-15
  03:03）主理人亲笔部分全部不作数——本票由架构席整体重写：结构、措辞、
  三段拆分、验收格均为架构席自主产出。原稿中经现场核对有效的发现已吸收
  进本稿（吸收处不再标"复核"，即本票正文）。
- 裁定依据：主理人裁定开发目标＝"ComfyUI 分段以纯插件形态挂在整合网关内，
  不出现第二个真实网关服务"；用户裁定语＝"明知道有问题还问我要不要改"
  ＝本票直开、不再呈问。
- 状态＝**转正生效·S-1 放行**（主理裁定 2026-12-15＝重写票面转正生效，
  工程席按 §二 S-1 段施工＝gate_registry kind/alive 形状＋collector_proxy
  分发分支＋C8 钉对位滚；契约 v2 判词认可＝S-2 时随三处一体走）
- 薄刀并入登记（主理裁定 2026-12-15 回执在册）：WINLESS W-1（logf
  NameError 兜底）＋BANNER B-1（_rst_noise_at 跨线程白纸）并入本票 S-1
  租约面；CONTRACTID C-1（三钉一致性机检）＋C-2（内核注释面值滚 v1）＋
  WDDEDUP D-2（重复启动一行 LOG）并入 S-2 契约三处一体票；WDDEDUP D-1
  （看护单点缓解＝计划任务拉起 console.bat）＝**暂缓呈拍挂账**＝涉用户
  环境自启面＝用户在场再裁＝本票及 RETRO 票均不动。

## 一、病灶与白纸对位（全部现读直证，行号＝2026-12-15 现势）

1. **名实不符本体**：申报件 `gateway/plugins/comfy_split/plugin_declaration.json`
   business_gate 携 `gate_target=http://127.0.0.1:8188`（虚拟管理口身份）＋
   `gate_serve=http://127.0.0.1:8189`（真实回环监听口）。8188 全机零监听
   ＝"虚拟端口"只有申报面值、无任何承载；实际承载＝8189 真实端口上的
   独立进程（`comfy_gateway.py` 5129 行，自带 aiohttp AppRunner＋TCPSite
   绑定腿 :5093/:5100，`--port` 现势覆 8189＝main :5027/:5035，
   `_SERVE_PORT` 模块缺省 8188＝:238）。此即用户两轮点名的本体。
2. **内核白纸早已承诺终态**：`gate_registry.py:349-356` C1 宿主形制白纸
   ＝"C1 宿主＝单端口 ThreadingHTTPServer＝无虚拟端口 site 面＝门开态＝
   注册表内健康标志＝零新监听套接字"；另一关联白纸块 `:94-97`。本票＝
   该白纸的兑现票。`_DOORS` 实体现形状（:102-103 注释＋register_gate
   落册 :237-241）＝`{target, prefixes, patrol_s, probe_timeout_s,
   obs_ttl_s, open}`＝确无 kind 字段＝S-1 加形描述成立。
3. **relay 现腿可供体**：`collector_proxy.py` `_gate_relay` :1748（method/
   path+query/body 零改写透传）／event-stream 腿 :1768-1769（ctype 含
   event-stream→`read1`＋`_start_chunked` :1845＋`_pump` :1886）。
4. **门面 ws 面两枚**：`comfy_gateway.py` `h_ws` 定义 :3150、
   `_door_ws_bridge` 定义 :4432（两枚 aiohttp WebSocketResponse handler）。
5. **看护面现势**：`config.json` guard_services（:48 起）comfy-leg 条目
   （:110-128）port=8189＋windowless=1＝8189 挂在 TCP 探测面上＝与"虚拟口
   无真实服务端口"裁定直接冲突，S-2 后该条目退场（申报 guard_entries 腿
   已在岗＝S67 消费腿）。
6. **契约伴随律现势**：`docs/backend-plugin-contract.md` :25-26/:105-106
   ＝gate_target/gate_serve 均**可选**、gate_serve 伴随 gate_target、
   三级派生链 gate_serve→gate_target→config upstream（:60）。缺 serve 回退
   target 这条路**现契约已合法**＝S-2 申报面退 serve 键不需要为此改契约
   形状律（见 S-2 契约判词）。

## 二、三段拆分（硬闸顺序＝S-3 不过闸不接 S-1，S-1 不绿不接 S-2）

### S-3 先行验证件（tests/spike_ws_bridge.py，验证件不入产码路径）

现码事实基线：内核已有 event-stream chunked 供体腿（:1768-1769）；内核
ws 升级**实现面＝零**——grep `Upgrade|websocket|101` 现势三枚命中均非
实现（`gate_registry.py:57` C2 宿主硬依赖具名注释／`collector_proxy.py:170`
逐跳头名册字面／`ledger_watchdog.py:835` 文案），内核确无 RFC6455
握手/帧编解码。桥接形状三要件（**全部绿才算过闸**）：

1. 跨线程调用：ThreadingHTTPServer 工作线程 → 常驻 asyncio 环线程
   （`run_coroutine_threadsafe`），拿回流式分片迭代器；
2. event-stream：异步分片 → 同步宿主 chunked 逐段写；中途客户端断开＝
   腿不死、环不泄（cancel＋队列排空可证）；
3. WebSocket：宿主 `do_GET` 见 Upgrade → 内核侧完成 RFC6455 握手
   （101＋Sec-WebSocket-Accept）→ 裸套接字交环线程＋帧编解码（掩码/分片/
   close/ping）双向对真 ws 客户端往返绿。

S-3 现跑状态登记：三格 PASS（工程席正按同款"主理人亲笔作废"裁定重写
覆盖 `tests/spike_ws_bridge.py`，**引用以最终版为准**；G-B 系列开工前置
＝最终版三格复跑绿）。

不过闸处置＝退回 A 现状（8189 维持），本票挂起并登"虚拟口不可达"结论
带 S-3 失败证据，另呈用户。

### S-1 门实体 handler 形状（写面＝gate_registry＋collector_proxy）

设计判词（架构席定形，工程席照形施工）：

- **门实体加判别键 `kind`**：`"url"`（缺省＝现势零变）| `"handler"`。
  `_DOORS` 落册增携 kind；`door_roster()`（:555-562）快照随携 kind
  （只读面零破坏）。
- **register_gate 对 handler 门**：不跑 `_probe_tcp`（TCP 在场性对进程内
  运行时不适用）；实体须携 `alive`＝零参 callable（runtime 存活探针）＝
  缺该键＝坏形 drop＋一行归因（沿"实体坏形＝drop"现律）。
- **巡检腿按 kind 分派**：`url` 门＝现腿逐字不动；`handler` 门＝开态判定
  ＝`alive()` 返回真值，探针自身异常＝视闭＋一行归因（永不 raise 律随迁）；
  开闭差分、翻转一行归因、TTL 读数腿全部共用零改。default-deny 闭态零
  委托律随迁不变。
- **collector_proxy 命中腿分派**：`door_hit` 命中后按 kind 走——`url`＝
  `_gate_relay(target)` 现腿零改；`handler`＝进程内分发。分发形状声明：
  内核把工作请求（method／path+query／头／已读 body）交给 handler 门面，
  响应形状闭集三枚：①整响应（status+headers+body bytes）；②流式（逐段
  bytes 分片＋收口，宿主侧落 `_start_chunked`+`_pump` 同款 chunked 写）；
  ③升级（ws：见 S-3 形状③）。method/path+query/头/body 零字节改写＝
  透传形状声明随迁不变。
- **租约**：gate_registry 与 collector_proxy 均为在途 blob 钉盯件＝
  C8 五件套对位滚钉（沿 OPS-1214-NEEDLE/OBSFIX 先例）。

### S-2 facade 运行时折进内核＋8189 退役（写面＝comfy_split 插件侧＋plugin_bootstrap＋申报件）

- **插件入口重构（插件侧）**：`comfy_gateway.py` main() 拆出
  `start_runtime(cfg) -> handle` / `stop_runtime(handle)`——环线程＋路由册
  ＋车道状态＝现势模块级状态原样随迁，**不重写 5129 行语义腿**；
  运行时侧新增 handler 适配器＝把内核工作请求喂 aiohttp router、把
  aiohttp Response/WebSocketResponse 折回 S-1 响应闭集三形状。
  TCPSite 绑定腿（:5093/:5100）退场＝AppRunner 无 site 在岗（或等价内部
  dispatch，工程席选型、过 G-B2/G-B3/G-B4 对位为准）。
- **plugin_bootstrap（内核装载腿）**：申报 business_gate 携 handler 形态
  时 import 插件运行时模块并 `start_runtime`＝插件独立进程退场；`alive`
  探针由 bootstrap 挂进门实体。
  **装载腿 env 载体白纸（主理批复 2026-12-15·S-2 呈件三项之一认可入册）＝
  插件自持形**：运行时 env/args 面值居插件侧模块常量
  `RUNTIME_ENV`/`RUNTIME_ARGS`（plugin_declaration.py 面），bootstrap 只
  `setdefault` 注入＋直递 `start_runtime(cfg)`＝**内核零插件路径字面**＝
  插件身份不出插件件；不破契约 v2 面；C7 白名单扩两枚（comfy_split 两件＝
  plugin_declaration＋运行时模块静态 import 钉对位滚）＝tests/ 共写走 C1；
  **C7 词表约束随账**：装载函数代码面字符串常量零 "comfy" 字面（插件具名
  只许出现在 C7 静态 import 白名单一处＝词表纯度钉在岗＝沿 consume_legs
  C7 现机制零扩）。
- **契约判词（架构席裁）**：申报 `business_gate` 增可选键
  **`gate_kind: "url" | "handler"`（缺省 "url"＝v1 申报逐字合法）＝契约
  v1→v2**（向后兼容超集＝沿 CTKEYS v0→v1 先例形制＝三处一体＝契约文档＋
  内核校验器 plugin_registry＋插件自校验器 plugin_declaration.py 三钉同
  滚，禁再漏钉＝见补立票 OPS-1215-CONTRACTID-RETRO）。handler 模式申报件**删除
  gate_serve 键**（回退链现成＝现契约 :26/:60 已合法，不动形状律）＝
  gate_target 保留＝虚拟口身份不变。gate_serve 语义不另解释＝handler
  模式下该键缺位即终态，不保留历史面值。
- **看护名册**：`config.json` guard_services comfy-leg 条目退场（主理窗
  滚运行件，沿备份先例）；申报 guard_entries（comfy-A/B…）在岗零改；
  8189 从端口探测面清零。
- **门面自报行退场**：`[facade] serve socket 8189 …` 行随 TCPSite 退役
  （13f675d 改准的过渡文案一并消亡）。
- **S-7 守卫钉随票对位**：S67 在册码面守卫钉（`8188/8189/gate_target/
  gate_serve` 字面零命中臂）＝消费腿只读 `guard_entries[].port`、
  gate_target/gate_serve 键零读＝S-2 后两臂语义更强，随票核账不拆。

## 三、验收格（QA 独立跑，全格可执行）

- **G-B1 端口面＋门表面**：内核＋facade runtime 全在岗态下端口探针
  `netstat -ano | findstr ":8189 :8188"`（或 Test-NetConnection 两测）＝
  8189 零监听、8188 零监听、8080 单监听不变；＋`gate_registry.door_roster()`
  读数＝comfy 门在册、kind=handler、open=true＝虚拟口开态＝注册表标志直证
  （落点随 S-1 载荷滚更＝现读 :616 起；原 :555-562 系 b0e2879 时代锚＝
  56f9584 加 kind/alive 快照段后漂移＝坐实清单同口径）。
- **G-B2 行为格**：申报 route_prefixes 闭集九枚现读 declaration.json :7
  ＝`/prompt /history /queue /view /object_info /system_stats /free
  /interrupt /ws`。可执行格＝闭集内 GET 五路（/history /queue /view
  /object_info /system_stats）＋POST 三路（/prompt 带合法 graph 夹具／
  /free／/interrupt）经 8080 与 8189 直连现值逐项对位（状态码＋响应
  形状）。**边界白纸**：`/facade_status` `/ports` 等门面诊断路不在申报
  闭集＝现势经 8080 即不可达（门表命中腿只认闭集）；8189 退役后若需
  保留＝申报件 route_prefixes 随票扩键另裁，不在本票默认射程。
  闭态臂（措辞滚账 2026-12-15＝S-1 落码白纸口径）＝摘 runtime/探针后测＝
  **门闭态＝命中腿返回 None＝门前缀落穿 upstream＝LLM 面 4xx/404 响应
  形状**（default-deny 闭态零委托＝闭＝该门"不在场"＝native 路接住＝
  gate_registry :356"所有门关＝内核在岗＝无第三态"白纸兑现）＝开/闭判据
  ＝响应形状差（Comfy JSON vs LLM 4xx）＋日志面翻转一行归因（巡检拍），
  **响应面不携门语义＝产码不补 502＝架构席裁**；补 502 即改**全体门**闭态
  现码（url 门闭态与 handler 门闭态共用同一 door_hit None 落穿路＝GATE 票
  default-deny 统一语义）＝射程外另案且无现需＝不立刀；502 一行归因只在
  "门在册 kind=handler 而 handler 键缺位/不可调用"格（分发闸 default-deny＝
  S-1 码面白纸已在岗＝非闭态格）。
- **G-B3 ws 格**：`/ws`（闭集内）经 8080 握手＋往返对位 8189 直连现值
  （同一 ws 客户端夹具两跑：ping/文本帧往返、服务端推送序对位）。
- **G-B4 event-stream 格**：取数序固定＝先经 8080 `POST /prompt`（夹具图）
  取 prompt_id → `GET /history/{pid}` 带 `Accept: text/event-stream`
  经 8080＝逐段到齐（分段到达可观测＝非一次性整包）＋收口事件终态与
  8189 直连同图跑对位。
- **G-B5 回归（点名清单）**：五枚＝`selftest_gate_registry.py`／
  `selftest_proxy.py`／`selftest_comfy_split_parity.py`／
  `selftest_consume_legs.py`／`selftest_watch_guard_contract.py`
  （申报两键/契约面直接受撞的五枚）全绿；＋tests/ 全册 selftest 不新增
  红；＋P1 parity 对位钉随滚核账（gate_registry/collector_proxy/
  plugin_declaration 三钉滚则 parity 册同笔重编译，沿 b0e2879 先例）。
- **G-B6 看护格**：`config.json` guard_services 现读无 comfy-leg 条目
  （:110-128 退场后）；runtime 死亡＝巡检拍门闭翻转一行归因＋8080 闭集内
  命中落穿 upstream＝LLM 面 4xx/404 形状（闭态口径与 G-B2 闭态臂同式＝
  措辞滚账 2026-12-15）；内核重启＝runtime 随内核重起（看护只守内核一棵）。

## 四、附挂（随票不单刀）＋挂账登记（2026-12-15 滚账）

- **挂账 IN-1 解释器面双载体不对等（主理批复 2026-12-15·S-2 呈件三项之二
  登记）**：S-2 运行时（handler 门＝随内核同进程）吃内核解释器＝
  config `proxy_launch` 钉 anaconda（3.11.5＋aiohttp 3.8.5＝现场真主追正
  ＝S-2 依赖面成立的真因钉）；`start-proxy.bat` 缺省 `.venv` 的**人肉起法**
  与看护起法解释器不一致＝S-2 后若人肉起内核则插件运行时随该解释器走＝
  aiohttp 缺位则装载 fail-soft 降级（门不注册＋一行归因＝申报装载 fail-soft
  律现成）＝**fail-soft 降级白纸认可入册**（人肉路径不保插件路＝白纸即
  免责）；**bat 解释器追正＝另票**（挂账不并入本票＝config 系运行件不入
  git＝本席零触＝主理窗在岗面值已登记于此备核）。
- facade 日志 GBK 注入下双码页混排尾账（serve 行中文一半乱码）——
  1150668 注入 utf-8 后 console.log 非 ASCII 已为 UTF-8 字节，B 落地后
  该腿随门面自报行退场自然消亡，随票销账。
- `watchdog-console.bat` 文案 8188/8189 行随 B 落地再滚终态口径。

## 五、坐实清单（开票笔现读登记）

- gate_registry C1 白纸块行号＝`:349-356`（另一关联块 `:94-97`）；
- comfy_gateway.py 行数＝5129（wc 现跑）；
- 内核 ws 升级实现面零＝grep 三枚命中皆非实现（具名见 S-3 段）；
- h_ws 定义 :3150／_door_ws_bridge 定义 :4432（原稿 :3151/:4434 系
  体内行，本票订正为定义行）；
- door_roster() 落点＝b0e2879 入场后 :555-562＝S-1 载荷（56f9584）后现读
  :616 起（行号随载荷滚更＝引用以现读为准）；
- declaration.json route_prefixes :7／guard_entries :60 起；
- config.json guard_services :48 起、comfy-leg :110-128（含 windowless=1）；
- 契约伴随律/可选性/三级链＝backend-plugin-contract.md :25-26/:60/:105-106。
