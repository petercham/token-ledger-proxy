# 网关归因打印规范（Attribution Logging Norm）

**立规：2026-12-23。缘起：** 8080 控制台刷屏 `[gateway] runtime route error: route_not_registered Not Found`，排查时发现该行只带 `code + detail`、不带 `method/path`，导致无法回答“是谁打的、打的什么接口”；同时全仓 print 形制割裂（`comfy_gateway.py` 72 处 print 仅 21 处带 `flush=True`，`collector_proxy.py` 25 处仅 7 处；`_REJECT_STAMP` / `_WEIGHTS_REJECT_STAMP` / `_GAUGES_REJECT_STAMP` 等 print-once 家族散在各写腿，无统一入口）。本规范把归因打印收敛为单点。

## 规则

1. **单点发出**：网关归因行一律经 `gateway/plugins/comfy_split/comfy_gateway.py` 的 `emit(tag, msg, *, source=None, throttle_s=60.0)` 发出。旧 print 保留（只加不改），新归因一律走 `emit`。
2. **必带来源（统一口径）**：请求类归因的 `source` 字段顺序与取值统一为 `method path ip=… fp=… xff=…`：
   - `ip`＝客户端真实 IP，经内核 `_gate_dispatch` 透传 `req["client_ip"]`（`client_ip()` 单点，`::ffff:` 归一）——与 `auth reject` 日志与 `kind:"gate"` 账本行的 `ip` **同源同律**，不得各自另算；
   - `fp`＝有 key 时的指纹 `sha256(raw)[:8]`，永不落明文 key；
   - `xff`＝转发头在场时取首段，仅作补充归因，不替代 `ip`；
   - 缺位写 `-`，**禁猜**（缺位不猜律）。
3. **必 flush**：`emit` 内部恒 `flush=True`；任何新增裸 `print` 若用于归因，同样必须 `flush=True`。
4. **防刷屏**：`emit` 默认节流 60 秒——同 `(tag, msg, source)` 窗内至多一行，首次必打，窗口关闭后恢复打印。可诊断性保留，不藏错误事实。
5. **应答字节零触**：归因打印只写 stdout，永不改变 HTTP 应答状态码、头与体。

## 形制

```
[gateway] runtime route error route_not_registered Not Found | source=GET /comfy/view/xxx ip=192.168.31.230 fp=2818a2b4
```

- `tag` 形如 `[gateway] <子域>`（如 `runtime route error`、`condcache skip-fingerprint`）。
- `msg` 为具名事实（code + 详情），不写裸异常堆栈。
- `source=` 段为请求类归因的固定序：`method path ip=… [fp=…] [xff=…]`（缺位 `ip=-`、无 key 零 `fp` 段）。

## 现状与迁移

- 已接入：`handle_request` 的 404/405 归因臂（2026-12-23，含 `ip=` 透传补目同日）；内核 `_gate_dispatch` 构造 `req` 时透传 `client_ip`。
- 既有 print-once 家族（`_REJECT_STAMP`、`_DEGRADE_STAMP`、`_WEIGHTS_*_STAMP`、`_GAUGES_REJECT_STAMP`、`_REFLATENT_*_STAMP` 等）保留各自语义，后续新写腿直接用 `emit` 替代新建 stamp。
- 记账面（`requests-*.jsonl` 的 `kind:"gate"` 行）是账本真源，打印规范不替代账本；打印只解决“控制台现场首行即见来源”，账本解决“事后可复算”。

## 验收

- `tests/selftest_facade_route_arm.py`：F1/F4 的 404 臂打印行含 `source=GET <path>`（节流窗内只打一次，F4 不重复打印）。
- `tests/selftest_comfy_split_parity.py`：`comfy_gateway.py` blob 钉随本改动滚更。
