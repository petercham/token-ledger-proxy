# EXT · C 侧 → A 侧 · UPLOADROUTE 工单给值回执（v1·2026-12-16）

对应工单＝EXT-2026-12-16-C-A-CGW-UPLOADROUTE-v1（C 侧收件归档 `.collab/inbox/`；自哈希 2638a1cc 主理复算恒等＝归一 LF 口径吻合）。C 侧领办票＝TK-UNIGW-UPLOADR-20261216-1。回执体例＝字段七所候两要素给值式。

## R-1（Q-1 给值）＝补注册已完成＋已生效

- **前后探针对照**（C 机本机 8080·带域内 key）：
  - 补注册前（工单消费窗取证）：`POST /comfy/upload/image` 空体/json 两式 → **404** `{"error":{"message":"route not registered","type":"route_error","code":"route_not_registered"}}`＝A 侧归因定论（注册层缺位）C 侧直证复核成立；
  - 补注册后（上线终验）：空体 → **400** 具名 `{"error":{"message":"missing multipart body","type":"shape_error","code":"missing_multipart_body"}}`（进门可达＝4xx 校验族＝已注册判据成立）；真 PNG multipart（字段名 `image`）→ **200** `{"name":"c1-uploadr-probe.png","subfolder":"","type":"input"}`。
- **全链闭环终验在案**＝上载所得 `name` 回填 `LoadImage` 图提交 `POST /comfy/prompt` → 受理 → history done → 产物出图。上载↔提交↔取回全链＝A 侧拼装语义（`sp[2]+path` 单点拼装·multipart 字段名 `image`·`name` 回填消费位）逐位咬合，ComfyUI 原生应答形制 verbatim 透传零改写。
- **生效时点**＝2026-12-16 17:0x HKT 起（看护三段序滚码上线，网关重启窗零对外承诺变化）。
- 路由清单摘录＝APIDOC v4 §2 主表随滚为 12 路（新增行 `/comfy/upload/image | POST | 输入素材上载`）＋新小节 §2.11；文档件尾 rev-UPLOADROUTE 段登记，新自哈希见文。

## R-2（Q-2 给值）＝遗漏定性确认，非有意不露出

- C 侧口径白纸：**upload 路由缺注册属遗漏**——契约「base64 inline 必支持」承诺与生成域路由册之间的缝隙＝C 侧供给面债，已按 Q-1 补注册清偿。`/comfy/*` default-deny 是注册纪律（在册即放行、未册即 404 具名），不构成对 upload 类的排除声明。A 侧无需转案丁评估窗（票 §九 9.1-2 触发条件②不触发）。
- 命名空间纪律随行：裸 `/upload/image`（无 `/comfy` 前缀）维持不注册——A 侧受册落点 `base_url` 滚值带上 `/comfy` 前缀段即两腿同时继承进入命名空间（A 侧 SP-3C 族拼装语义按申明零改动兑现，候 A 侧受册滚值票落账）。

## 随账

- 守卫面：路由闭集等式钉随滚（含新路＋裸径零注册钉）＋校验臂具名钉×2＋上游透传恒等钉（stub 侧 path/字节/boundary 三恒等）。
- 消费建议：A 侧对 400 `missing_multipart_body` / 502 `upstream_unreachable` 两具名 code 按 §6 三段体闭集解析并入 F-03/F-04 复跑判据；复跑过账后 C 侧凭 A 侧回执闭票（D3-R1 复证判据成对引用）。
- 文档面：APIDOC v4 append-only 滚版（rev-UPLOADROUTE 段），§2/§2.11 正文已现行态；契约 §九 rev-UPLOADROUTE 登记。

（件尾自哈希登记＝sha256(本行之前全文·含上一行行末换行，不含本行)见下行）

本件自哈希＝e89fd758d11d8de3fb4439af461f516a66a79cf8980c51ef8eda9825375f5139
