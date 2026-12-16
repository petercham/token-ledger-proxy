# TK-UNIGW-UPLOADR-20261216-1 · /comfy/upload/image 补注册（A 侧 UPLOADROUTE 工单消费）

- Status: closed-pending-A（刀体上线＋活体全链闭环＋文档随滚＋回执落 outbox＝C 面全部动作完毕；候 A 侧 F-03/F-04 复跑过账＝D3-R1 复证判据成对后置闭）
- 类型: 缺陷补注册（路由册缺位）＝BugFix 档·小刀
- 输入件: .collab/inbox/EXT-2026-12-16-C-A-CGW-UPLOADROUTE-v1.md（A 侧草案·自哈希 2638a1cc 主理复算恒等＝归一 LF 口径吻合）
- 判责: Q-2 给值定论＝**遗漏**（契约「base64 inline 必支持」承诺与路由册之间的缝隙），非有意不露出——/comfy/* 命名空间 default-deny 是注册纪律不是排除声明，upload 属消费链刚需腿。
- 主理探针直证（2026-12-16 16:4x HKT，一次性 key 验毕已焚）:
  - 带 key `POST /comfy/upload/image`（空体＋json 体两式）→ 404 `route_not_registered`＝注册层缺位属实；
  - 裸 `/upload/image` → 404 `not found`（内核面）＝命名空间外无遮蔽；
  - 上游 1101 原生 `POST /upload/image` 空体 → 400＝ComfyUI 原生承接臂在岗（校验族 4xx＝已注册判据成立）。

## 要件一（刀体·工程席租约）

1. `gateway/plugins/comfy_split/comfy_gateway.py`：
   - 新增 `h_upload` handler：转发至 `A_URL` 受管宿主 `/upload/image`（A_URL＝`_URLS["A"]` 对表值现腿，禁硬编码端口字面；LoadImage 属采样器祖先必落 A 段＝上传落点与 A 段执行宿主同源）。
   - 转发姿势＝**原样字节透传**：`body = await request.read()` ＋ 原 `Content-Type` 头（含 boundary）→ `sess.post(A_URL+"/upload/image", data=body, headers={"Content-Type": ct})`；上游回包 status＋body verbatim 透传（JSON 含 `name`/`subfolder`/`type`＝A 消费 `name` 回填 `/comfy/prompt`，形制不得改写、不得重打包 multipart）。
   - 网关层无法解析 multipart（空体/非 multipart）→ 400 具名校验臂（不猜上游错误形制）；上游不可达 → 502 具名（沿现码 h_* 错误臂惯例）。
   - 路由册注册 `app.router.add_post("/comfy/upload/image", h_upload)`；裸 `/upload/image` 维持不注册（命名空间纪律）。
   - 硬律：码面零端口字面；宿主只走既有对表/选择腿值流转。
2. `tests/selftest_termdom_rename.py`：
   - 路由册静态闭集钉随滚（在册 12→13 枚含 POST /comfy/upload/image）；
   - 新臂钉：注册存在性＋空体校验臂＋转发臂（上游 stub 回 name 恒等透传）。
3. 完工两册全绿（termdom 现 55/0 基线＋新钉；parity P1/P2 blob 钉红属预期＝随滚值归主理）。
4. 零 git 写；只写租约两文件＋回执（落 .collab/returns/engineer/）。

## 要件二（主理随滚·零代刀）

- parity blob 钉随滚；三段序滚码上线（看护 bind 直证在岗→只杀 8080）；活体验收＝带 key 真 multipart 上载小图→200 含 name→该 name 提交 `/comfy/prompt` 图可执行（全链闭环）。
- 文档随滚：APIDOC v4 append rev-UPLOADROUTE 段（新路由入对外闭集＝25 枚；multipart 字段名 image、应答 name 字段、受册 base_url 滚值带 /comfy 前缀指引）；契约 §九 rev-UPLOADROUTE 登记。
- 回执 outbox：R-1＝探针前后 http_code 对照（404→400/200 判据链）＋路由册摘录；R-2＝Q-2 口径给值＝遗漏已补，A 侧按申明滚受册 base_url 前缀段（A 代码零改动兑现候 A 侧复验）。

## 验收挂钩

A 侧 F-03/F-04 复跑过账＝本票闭（FIX-D3 §五 D3-R1 复证判据消费件号成对）。
