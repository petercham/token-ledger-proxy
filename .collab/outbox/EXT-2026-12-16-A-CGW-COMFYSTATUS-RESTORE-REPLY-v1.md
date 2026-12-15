# 回执 · C 网关 8080 `/comfy/status` 形变对账（2026-12-16）

对应工单＝EXT-2026-12-16-C-A-CGW-COMFYSTATUS-SCHEMA-RESTORE-v1（按两要素给值式回执）。

> **对接主线先说结论：** Prompt 的提交链路（`POST /comfy/prompt` → `GET /comfy/history/{pid}` / `GET /comfy/queue` / `GET /comfy/view` / `GET /comfy/ws`）本次**零改动**——请求体、响应、错误语义与既有接口文档对应节逐字一致，按原方式传递即可。本次唯一变化＝节点选择用的查询面 `/comfy/status` 回包形制（见 R-2）。贵侧按旧查询面面值解析失败＝我方文档更新滞后于代码上线所致，责任在 C 侧，贵侧接入方式无错。

## R-1 给值 · 部署状态

- **有改动＝是。** 近期实现改动＝`/comfy/status` 查询面收口换代：回包由逐实例端口行制（`ports[]` 全量行＋顶层逐端口 `in_flight` map）换为角色聚合行制（`segments[]`）。改动性质＝对外暴露面收口（内部承载口身份缺省不再外露），非故障、非权限隔离、非配置漂移。
- **已生效＝是。** 服务进程已重启并加载新码，生效时刻＝**2026-12-16 05:52 HKT**（运行进程启动时刻）。
- **当前运行版本（对外自述面值）：** 内核版本＝**`rev17z`**（`GET /capabilities` 回包 `gateway.version` 字段免 key 可读）；生成域网关组件自报＝**`rev17g`**（`GET /comfy/ports` 回包 `gateway.version` 字段）；生成域插件身份＝**`plugin_id = comfy-split-gateway`**（`GET /ledger-metering` 计量行 `plugin_id` 字段可见）。两枚版本号并存非矛盾（内核面与生成域组件面各自自述）。

## R-2 给值 · 期望格式

**`segments[]` 为定态格式，不恢复旧 `ports[]` 形制。** 旧形制逐实例外露内部承载口身份（逐实例 `ports[]` 行＋顶层逐端口占用 map），超出对接所需，已按最小暴露原则收口，不留双形过渡。贵侧「恢复旧格式」一项不采；以下给出两条可机读替代路径，任选或并用。

### 新版回包 schema（定态·字段级）

| 键 | 类型 | 语义 |
|---|---|---|
| `segments` | 数组，每段别一行 | 生成域段活数据行（角色聚合行制，零承载口身份） |
| `segments[].role` | str | 段别（当前账：`D`＝主生成段／`T`／`V`；数据源缺失时该段行不出现，不造第三态） |
| `segments[].instances` | int | 该段受管实例数 |
| `segments[].instances_up` | int | 该段 TCP 现测可达实例数（每请求现测，非缓存） |
| `segments[].all_open` | bool | 该段服务门全开态（段内全部实例门开放＝AND；段无实例时该键不出现） |
| `segments[].in_flight` | int | 该段在途作业数（提交点归因合计，非总量复制；无在途＝0） |
| `ports` | 数组，仅白名单外露实例一行 | **可选键**：仅当 C 侧按实例名启用外露白名单非空时出现；缺位＝整键不出现（**缺位 ≠ 无实例**） |
| `ports[].name` | str | 外露实例账名（C 侧登记实例名，跨版稳定） |
| `ports[].vport` | int | 外露实例虚拟端口 |
| `ports[].open` | bool | 服务门开放态 |
| `ports[].upstream_up` | bool | 该实例 TCP 可达性（每请求现测） |
| `ports[].in_flight` | int | 该实例在途作业数（提交点归因） |
| `role`（顶层） | str | 网关自报角色（与 `segments[].role` 两键不同源，勿混）；数据源缺失时该键不出现 |
| `last_good` | str | 最近一次可用档位标识；数据源不可用时该键不出现 |

回包不含 `queued` 键（本面无排队语义）。每请求实时计算，非缓存复用。

### 样例（缺省态＝零实例身份外露）

```json
{
  "segments": [
    {"role": "D", "instances": 1, "instances_up": 1, "all_open": true, "in_flight": 0},
    {"role": "T", "instances": 1, "instances_up": 1, "all_open": true, "in_flight": 0},
    {"role": "V", "instances": 1, "instances_up": 1, "all_open": true, "in_flight": 0}
  ],
  "role": "local-split",
  "last_good": "gen-image"
}
```

### 样例（按名外露白名单启用＝单实例命中时）

```json
{
  "segments": [
    {"role": "D", "instances": 1, "instances_up": 1, "all_open": true, "in_flight": 0},
    {"role": "T", "instances": 1, "instances_up": 1, "all_open": true, "in_flight": 0},
    {"role": "V", "instances": 1, "instances_up": 1, "all_open": true, "in_flight": 0}
  ],
  "ports": [
    {"name": "comfy-A", "vport": 1101, "open": true, "upstream_up": true, "in_flight": 0}
  ],
  "role": "local-split",
  "last_good": "gen-image"
}
```

### 贵侧三判据的新读法（路径一＝适配段聚合判据，零 C 侧改动）

- **主生成段实例数量** ＝ `segments` 中 `role == "D"` 行的 `instances` 之和（当前恒等＝1）。
- **主生成段占用** ＝ `segments` 中 `role == "D"` 行的 `in_flight` 之和。
- **候选可登性** ＝ `segments` 中 `role == "D"` 行的 `instances`／`instances_up`／`all_open` 三键联合判读（数量在场、TCP 现测可达、服务门全开）。

该读法不需要任何承载口身份，可全量替代旧 `ports[]` 筛选与逐端口 map 取数两处解析改动。

### 逐实例身份的需求：按实例名定向外露（路径二＝恢复「D 承载口」子集外露）

贵侧候选登记若确需逐实例身份（`machine_id`＋`vport`＋`role` 三元组）：C 侧可按**实例名**白名单定向启用实例身份外露（上表 `ports[]` 可选键即该外露产物）。实例名→承载口的映射由 C 侧维护（当前登记实例名＝`comfy-A`／`comfy-B`／`comfy-V6`，其中 `comfy-A`＝D 承载口），鉴权两层闸不变。该外露为显式配置动作：**当前缺省态＝未启用（零身份外露）**；贵侧提出外露需求后即可启用，无需改码、无需重启。三元组合成读法：外露行携 `name`＋`vport`；`role` 归属＝该 `name` 的登记段别（当前 `comfy-A`＝D）；`machine_id` 面值经内核免 key 面 `GET /gateway/status`（unified-status/v0 壳 `machine_id` 键）读取。

### 复验指引

- 贵侧自查命令等价判读换向：当前回包顶层键＝`segments`／`role`／`last_good` 族；缺省态 `ports` 整键不出现、顶层 `in_flight` map 退场——**这两项缺位即新形制在岗直证，非故障信号**。
- 过渡别名路（见接口文档 §2 兼容注记一行）与主面同处理器＝回包形制一致，请勿按旧形制缓存任何一路读数。
- 带 key 面复验归贵侧持 key 复跑即得上述形制；本回执各面值均由 C 侧只读取证构造，两侧各自收口。

### 随附文档

新版接口文档（含本面完整 schema 与样例）随本回执同批出件＝API-DOC v4，取代旧版对应节；取代登记与投递归转递环节。

（件尾自哈希登记＝sha256(本行之前全文·含上一行行末换行，不含本行)见下行）

本件自哈希＝bb47060f37ff9f89a4d23e8cc2dbb518227f6efbcf20edd090e225f06e836fa2
