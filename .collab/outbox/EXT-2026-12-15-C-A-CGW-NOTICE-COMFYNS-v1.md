# EXT-2026-12-15-C-A-CGW-NOTICE-COMFYNS-v1 · 致 A 面 · 生成域命名域整改上线知会（`/comfy/*` 换面）

体例＝对外交接件（沿本仓 outbox EXT 先例）。性质＝**变更知会**（非新契约）：接口面值真源＝`EXT-2026-12-15-C-A-CGW-API-DOC-v2.1.md`（随发）；本件只述「址／名／窗」三要素＋查询面语义＋A 侧必做切改与复跑断言。

全部面值＝本轮成稿时对**运行中进程**现网对读截取，零凭记忆、零猜测。取证锚＝git HEAD `d26445d`；8080 现听 pid＝`26428`（`netstat` 现跑直证）；该实例起动＝2026-12-15 22:28:06 滚码换代后首实例（刀一载荷 commit `cff7c69`＋主理 config 笔 `route_prefixes=["/comfy","/facade/status"]`）。凭据一律占位符 `<API_KEY>`，零明文入件。

---

## 一、址＝新主面与全量前缀清单

### 1.1 查询主面（实例数／占用活数据）

- **新主名＝`GET /comfy/status`**（带 key）。本轮现跑（pid 26428）全量：

      {"ports": [{"vport": 1101, "open": true, "upstream_up": true, "role": "D"}, {"vport": 2001, "open": true, "upstream_up": true, "role": "T"}, {"vport": 3001, "open": true, "upstream_up": true, "role": "V"}], "in_flight": {"1101": 0, "2001": 0, "3001": 0}, "role": "local-split", "last_good": "gen-image"}

  别名 `GET /facade/status` 同窗回包**字节对等**（本轮 Content-Length 均 303、body 逐字同）。

- 旧名 `GET /facade/status` **在岗且同 handler**（过渡别名腿，见三）。

### 1.2 生成域对外可达 11 路＝全部换挂 `/comfy` 前缀

| 新面（现跑可达性直证） | 旧面现状（本轮现跑） |
|---|---|
| `POST /comfy/prompt` | 旧裸名 `/prompt` 不再命中门＝落透传腿 |
| `GET /comfy/history` · `GET /comfy/history/{pid}` | 旧裸名 `/history` → 404 上游形制（Q11 直证） |
| `GET /comfy/queue` | 旧裸名 `/queue` 同上 |
| `GET /comfy/view` | 旧裸名 `/view` 同上 |
| `GET /comfy/object_info` | 旧裸名 `/object_info` 同上 |
| `GET /comfy/system_stats` | 旧裸名 `/system_stats` 同上 |
| `POST /comfy/free` | 旧裸名 `/free` 同上 |
| `POST /comfy/interrupt` | 旧裸名 `/interrupt` 同上 |
| `GET /comfy/ws`（101 握手直证＋首帧 `status` 直证） | 旧裸名 `/ws` → 404 上游形制（W2 直证） |
| `GET /comfy/status` | `GET /facade/status`＝**在岗别名**（见三） |
| `GET /comfy/ports` | 旧裸名 `/ports` → 404 上游形制（Q12 直证） |

**必做切改（A 侧硬项）**：除 `/facade/status` 外，旧裸名十路**刀一上线即失面**，无别名兜底——门层申报已改单枚前缀 `/comfy`。A 侧对生成域的一切请求须改挂 `/comfy/` 前缀。旧裸名现在的回包形制＝透传腿上游 404 `{"error": {"message": "not found"}}`（Server 头双枚直证：内核 `Python/3.11.5`＋上游 `Python/3.13.14`），**非**插件三段体 404——见到该形制即说明仍打在旧裸名上。

---

## 二、名＝命名域规范依据（白纸）

依据＝用户三裁 **D-20261215-ROUTEDOM**（DECISIONS.md 在册·commit `250e011`）：

1. **裁定①**：facade 族对外面全部改挂 `/comfy/*`（本插件别名＝`comfy`）。
2. **裁定②**：`/v1/*`＝**LLM 域专属命名空间**——A 侧不得对 `/v1` 下的任何生成域路径持任何预期；`GET /v1/ports` 一类路径在 ComfyUI 侧零承诺（现网＝透传腿 404）。
3. **裁定③**：`/comfy/*` 走 **`{插件别名}/*` 统一入列规范**＝门层申报只挂**单枚前缀**（本插件＝`/comfy`）；未来多插件各占各别名前缀、各申报各的单枚。据此，`gate_registry.door_hit` 的前缀语义机械覆盖全部 `/comfy/*`，新增生成域路无需再逐枚申报。

对外语义影响：`/comfy/*`＝ComfyUI 分段网关插件面的**唯一命名域**；LLM 面维持 `/v1/*`＋内核自述路不变。两面互不侵入。

---

## 三、窗＝过渡窗（只覆别名一枚，限期在岗）

- **在岗别名**＝`GET /facade/status` → 同 handler、回包字节对等（本轮直证）。申报件 `plugin_declaration.json` `business_gate.route_prefixes` 现读＝`["/comfy", "/facade/status"]`（第二枚＝过渡补枚）。
- **退场条件**＝**A 侧确认切改到 `/comfy/status` 后**，该别名由**另笔退役刀**退场（C 侧不擅拆）。A 回话前该路零断言变化。
- **不在窗内**：旧裸名十路已即时退场（无一/二枚别名），不属过渡窗覆盖；控制面三枚 `GET /comfy/report`、`POST /comfy/stop`、`POST /comfy/switch` **退场不更名在岗**＝现跑 404 `route_not_registered` 具名（Q15/Q16/P5 直证），属**预期**（注册层 default-deny，非回归）。
- 其余 facade 遮位/对内死注册（`/facade_status` 等）维持「在册不可达」口径，随**刀二**（术语迁移）清算退场。

---

## 四、查询面语义白纸（`/comfy/status` 各键怎么读）

- `ports[]`＝一行一被管实例（本轮三行）。行键：`vport`／`open`（守该实例的门开态；无门守时＝主门语义 true）／`upstream_up`（每请求一次新鲜 TCP 探活）／**`role`（新增·段别）**。
- **`role` 行键对位**＝`D`→1101、`T`→2001、`V`→3001（值源＝申报 `config.json` `guard_entries[].role` 按 port 对表，现读 `comfy-A/1101/D`、`comfy-B/2001/T`、`comfy-V6/3001/V`）。
  **A 侧取实例数口径**＝按 `role == "D"` 筛 `ports[]` 行数＝主生成段（DiT）实例数。**不得**以 `ports[]` 总行数当 DiT 实例数（三行含 T/V 段）。
  `role` 键形制＝缺源即缺键（不造别名）；三行齐出＝本轮直证。
- **`in_flight`＝逐 vport 案一口径**＝键＝vport 字符串、值＝该 vport 中段运行作业数（按提交点登记表 `job.legs` 中段归属计数）。本轮三 vport 全 `0`。**非**「自账总量复制填充」（旧形制已退役）。
- **`queued` 键缺位＝如实白纸**：本面**不含** queued 语义，A 侧不得据缺位推断「无排队」；排队面真源现缺＝**另票候裁**（如需排队可观测性请回话开票）。
- 顶层 `role: "local-split"`＝插件自报角色（与行键 `role` 两键不同源、不同语义，勿混）；`last_good: "gen-image"`＝档位表 last_good 键直读（表缺席时该键保持缺席＝缺位不猜）。
- 本面每请求现算，非缓存对象复用。

---

## 五、勘正沿面（A 侧解析器必读·沿 API-DOC v2.1 V 表）

1. **凭据形制（正确写法）**＝生成域路用**裸 key**：`x-api-key: <API_KEY>` 或 `Authorization: Bearer <API_KEY>`（两种本轮各回 200 等价）。**用 Basic 包裹喂门＝401 `invalid_key`**——本轮直证：`curl -u <API_KEY>: /comfy/status` → `401 {"error":{"message":"facade key not registered","type":"auth_error","code":"invalid_key"}}`。fp 律＝`sha256(裸 key 字节)[:8]`。
2. **`GET /comfy/ports` 的 `dit_ports: []` 是退化形制，不得据以判「无 DiT 实例」**（现跑直证 `dit_ports: []`＋`routable: false`＝整合态行源退化）。生成域实例数／占用真值**只认 `GET /comfy/status`**。
3. **`generated_at` 已换 epoch 秒**（票裁定四）：`GET /gateway/status` 现跑 `generated_at: 1797345472`＝**整数 epoch**，**勿再作日历串解析**（旧值 `"2026-12-15 20:43:41"` 那类字符串＝装载态 stdlib 显示层 era 污染面值·OPS-1216 环境层在册另案）。计量册行 `ts` 与 `file=` 日键仍显示 `2026-12-15` 形制＝同显示层污染，历元真值以 epoch 字段（`created`/`server_time`）为准。
4. **控制面三枚退场 404 具名属预期**：`GET /comfy/report`、`POST /comfy/stop`、`POST /comfy/switch` → `404 {"error":{"message":"route not registered","type":"route_error","code":"route_not_registered"}}`（本轮直证）＝整合态零消费者的死注册随刀退场，**非**回归、**非**闸拒。
5. **`plugin_id` 面值未变**＝计量 `kind:"gate"` 行现读仍 `"plugin_id": "comfy-split-facade"`（身份面值随**刀二**滚，史行不回改）；但行内 `route` 面值**已随命名域滚**＝现跑实测行样例：

      {"ts": "2026-12-15 22:38:55", "src": "proxy", "method": "GET", "route": "/comfy/status", "fp": "<fp8>", "ip": "127.0.0.1", "plugin_id": "comfy-split-facade", "gate_kind": "handler", "status": 200, "gen_ms": 16, "kind": "gate", "seq": 28086}

   A 侧若按 `route` 前缀做归因过滤，须改按 `/comfy/` 前缀。
6. **`/comfy/metering`（插件侧计量腿）现跑 404**＝该路注册受进程 env 闸 `GATEWAY_METER_EXIT` 控（未开＝route absent＝404），与 A 侧在用的**内核计量出口 `GET /ledger-metering`（在岗·带 key 200）两条不同腿**；A 侧消费面维持 `/ledger-metering` 零变化。

---

## 六、A 侧复跑断言（销账要件三）

C 侧销账三要件＝①刀一上线（已达）②本知会＋文档换面（随发）③**A 侧复跑断言**。断言口径（三条全绿即销账）：

1. `GET /comfy/status` 带裸 key → **200**；
2. `ports[]` 三行 **`role` 键在位**（`D`/`T`/`V` 三值各一行）；
3. 按 `role=="D"` 筛行数 **对申报恒等**＝1（现申报 `guard_entries` D 段一枚 comfy-A/1101），且 `ports[]` 总行数对申报恒等＝3。

复跑命令族（凭据自携、值不入件）：

    curl -s -i -H "x-api-key: <API_KEY>" http://<C机>:8080/comfy/status      # 200·role 三行
    curl -s -H "x-api-key: <API_KEY>" http://<C机>:8080/facade/status        # 别名·与上行字节对等
    curl -s -o /dev/null -w "%{http_code}\n" -H "x-api-key: <API_KEY>" \
         http://<C机>:8080/history                                           # 404＝旧裸名已退场（预期）
    curl -s -i -X POST -H "x-api-key: <API_KEY>" http://<C机>:8080/comfy/stop # 404 route_not_registered（预期）

C 侧取证转录（脱敏）＝`.scratch/ARCG-TERMDOM-1215/probe-transcript-r3*.txt`（七组探针·只读 GET/无害 405-400-404 形制，零写路径、零提交作业、8080 进程与看护零触）。

## 投递前对账申明（照席位「投递前对账」条目自跑）

本仓 `find -iname "*claim-register*"` 本轮现跑**零命中**＝无 claim 登记表实例件＝本件零引用该表主张＝槽行义务未触发，沿 D-38 过渡期口径（沿三枚 12-15 件同判在册）。

## 纪律行

- 零凭据明文零凭据值（键值不入件·fp8 按 `<fp8>` 脱敏）；
- 面值全为现网现跑截取（含双 Server 头归因直证），零预改零猜测；未达面值（history entry 样例·queued 面）如实标缺位不补写；
- 退场枚与别名窗如实分列，不把「在册」写为「对外承诺」；
- 本席零投递动作（投递归主理转递窗）；A 侧实现未解析。

（件尾自哈希见下行）
本件自哈希登记＝sha256(本行之前全文·含上一行行末换行，不含本行)＝fb9883c5834c9d7651e294c779092927289df1050fefc8c08d13f5db66d722d5（口径如上·成文落盘后现算回填）
