# TK-UNIGW-UPLOADR-20261216-1 施工回执 v1

- 席位＝工程师席（eng-uploadr·一票一新鲜实例·单票当值）· 租约＝`gateway/plugins/comfy_split/comfy_gateway.py`（新增 `h_upload` handler＋路由册注册一行）＋`tests/selftest_termdom_rename.py`（路由册静态闭集钉随滚＋新臂钉）
- 回流型＝**部分完成**（四型之部分完成：刀体两文件全绿落盘；parity P1 blob 钉随滚在主席租约外＝如实呈报待主理随滚＝见 §三）
- 票面真源＝`.collab/tickets/TK-UNIGW-UPLOADR-20261216-1-comfy-upload-route.md`；输入件＝`.collab/inbox/EXT-2026-12-16-C-A-CGW-UPLOADROUTE-v1.md`（A 侧草案·归一 LF 口径主理复算在册）
- 定性随票＝Q-2 给值＝**遗漏**（契约「base64 inline 必支持」承诺与路由册之间的缝隙）＝本刀补注册腿；`/comfy/*` default-deny 属注册纪律非排除声明＝不放宽沿现册
- claim 登记表引用申报＝本回执零引用 claim 登记表实例件（全部主张挂仓内现码现读＋现跑读数）＝投递前对账槽行义务不适用＝如实申报沿 12-15/12-16 回执同判在册
- 零 git 写（无 add/commit/amend/rebase）＝改动面由主理收账滚码窗另择

## 一、改动点位清单（文件×位置×性质＋改前改后各一行）

### 1. `gateway/plugins/comfy_split/comfy_gateway.py`（+34 行·两处于 `git diff -U0` 直证）

**(1a) `h_upload` handler 新增（同族转发臂聚段＝挂 `h_view` 与 `h_object_info` 之间，diff 段 `@@ -2342,0 +2343,31 @@ async def h_view`）**

- 改前（该位现势＝`h_view` 收尾后直落 `h_object_info`）：
  ```python
  async def h_object_info(request):
      async with request.app["sess"].get(A_URL + "/object_info") as r:
  ```
- 改后（新臂首两行＋原 `h_object_info` 保持原位）：
  ```python
  async def h_upload(request):
      body = await request.read()
      ct = request.headers.get("Content-Type", "")
      if "multipart/" not in ct:
          return web.json_response(
              {"error": {"message": "missing multipart body",
                         "type": "shape_error",
                         "code": "missing_multipart_body"}}, status=400)
      try:
          async with request.app["sess"].post(
                  A_URL + "/upload/image", data=body,
                  headers={"Content-Type": ct}) as r:
              out = await r.read()
              return web.Response(body=out, status=r.status,
                                  content_type=r.content_type
                                  or "application/json")
      except Exception:
          return web.json_response(
              {"error": {"message": "upstream unreachable",
                         "type": "upstream_error",
                         "code": "upstream_unreachable"}}, status=502)
  ```

- 要件对位：`body = await request.read()`＋`request.headers.get("Content-Type","")`＝原样字节透传（含 boundary 零重打包）；Content-Type 缺位或不含 `multipart/` → 400 三段体具名 `missing_multipart_body`／`shape_error`（沿现码 400 三段体形制＝`h_prompt` 缺图拒体同族）；上游 `status`＋`body` verbatim 透传（`web.Response` 零改写）；`sess.post` 段包 try/except → 502 具名 `upstream_unreachable`／`upstream_error`（沿 `h_*` 错误臂惯例＝对位 `_door_forward` 502 形制）。
- 上方注释一枚中文块（沿现风格）＝A 段宿主同源律（LoadImage 属采样器祖先＝上传落点与 A 段执行宿主同源）＋透传形制不得改写＋裸 `/upload/image` 不注册＝命名空间纪律。

**(1b) 路由册注册（`_build_app` 段，diff 段 `@@ -4141,0 +4173,3 @@ def _build_app`）**

- 改前：`    app.router.add_post("/comfy/prompt", h_prompt)` 后直落 `    app.router.add_get("/comfy/history", h_history)`
- 改后：`app.router.add_post("/comfy/prompt", h_prompt)` 之后插
  ```python
  # rev-UPLOADROUTE（TK-UNIGW-UPLOADR-20261216-1）＝POST /comfy/upload/image
  # 补注册（消费链刚需腿＝A 段宿主同源）；裸 /upload/image 维持不注册。
  app.router.add_post("/comfy/upload/image", h_upload)
  ```

**硬律自查＝码面零端口字面**：新码段（handler＋注册行＋注释）无任何端口数字入码，宿主只走 `A_URL`（`_URLS["A"]` 对表值现腿＝`_profile_apply` 刷新臂在岗＝禁硬编码端口语义不破）；`git diff` 摘录直证。裸 `/upload/image` 零注册＝命名空间纪律保持（现册无该腿＝刀面未新增）。

### 2. `tests/selftest_termdom_rename.py`（+117 行／−3 行）

| 位置 | 性质 | 内容 |
|---|---|---|
| 册头 docstring T-0 格＋新增 rev-UPLOADROUTE 段 | **注释随滚＋新格登记** | T-0 面值措辞 13→14 枚随滚；新增 rev-UPLOADROUTE 钉说明（T0f／T10a／T10b 三格口径＋活体全链归主理验收窗申明） |
| 顶部 import 段 | **依赖补齐** | 补 `threading` ＋ `from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer`（沿 meter_exit/gate_registry/llm_probe 先例形制） |
| `CUT2_EXIT`/`STATUS_FACE` 后 | **新面值集** | `UPLOAD_LEG = {"/comfy/upload/image"}` 一枚＋注释点名本票号 |
| `t0_router_closure` 闭集应到集 | **静态闭集钉随滚** | `expect_off = RENAMED_11 \| TRANSITION_LEG \| STATUS_FACE \| UPLOAD_LEG`；格名读数改 `...(14)`（在册 13→14 枚含 POST `/comfy/upload/image`＝沿现臂列法补枚） |
| `t0_router_closure` 尾（T0e 后） | **新钉 T0f** | method×path 注册存在性钉＝`("POST","/comfy/upload/image") in method_paths` ＋裸 `/upload/image` 零注册（命名空间纪律直证） |
| `t1_t5_runtime_face`（T5 之后） | **新钉 T10a×2＋T10b** | (a) 空体无 CT／json CT 两式 → fixed 400 三段体 `missing_multipart_body`／`shape_error`；(b) in-process `ThreadingHTTPServer("127.0.0.1", 0)` 上游 stub 收 multipart 回 `{"name":"foo.png","subfolder":"","type":"input"}` → 门面 200 回同体 verbatim ＋ stub 侧 `path=="/upload/image"`／收字节恒等（含 boundary 原样）／CT 恒等＝透传恒等钉；`cg.A_URL` 临时对表后 `finally` 复位（夹具面非断言面）＋`shutdown()/server_close()` 收口 |

现钉零弱化直证：T0a 只随滚应到集（闭集等式仍等号＝加一枚即红＝非放宽）；T0b/T0c/T0d/T0e、T1-T9h 全臂零动（`git diff` 直证＝本册改动面＝docstring＋import＋UPLOAD_LEG＋T0a 两行＋T0f 新臂＋T10 新臂＋import）。

## 二、自测读数（anaconda 口径＝`/c/ProgramData/anaconda3/python.exe`＝OPS-1215-BATPY-1 缺省序真主）

| 册 | 读数 |
|---|---|
| `tests/selftest_termdom_rename.py` | **RESULT: 59 passed, 0 failed**（基线 55/0＋新钉四枚＝T0f／T10a×2／T10b 全 PASS；T0a 新面值 14 枚 PASS） |
| `tests/selftest_comfy_split_parity.py` | **RESULT: 50 passed, 1 failed**（唯一红＝`P1 blob pin comfy_gateway.py`＝预期红＝见 §三） |

新钉读数行逐条（现跑贴值）：

```
PASS  T0a route closure env-off == renamed11 + alias + status + upload (14)
PASS  T0f upload leg registered POST /comfy/upload/image + bare /upload/image zero-registered
PASS  T10a upload no-ctype-empty face -> 400 named missing_multipart_body
PASS  T10a upload json-ctype face -> 400 named missing_multipart_body
PASS  T10b upload passthrough: 200 + stub body verbatim + stub saw path/bytes/CT identity
```

## 三、P1 blob 钉随滚＝主理随滚笔（本席租约外零触·如实呈报）

本次合法改码后现值现算（`git hash-object`＝与 P1 `git_blob_sha1` 口径对表）：

- `gateway/plugins/comfy_split/comfy_gateway.py`
  `4332fdbdb9922b65a46a5eb07330f09abd4e9a60` → **`fa510ca0a8b0f26cb7e25b7bfb6547d30fbe8d40`**
  （parity 现跑读数＝`got fa510ca0/fa510ca0`＝raw 与 LF 归一双态恒等直证）
- `tests/selftest_termdom_rename.py` 改后 blob＝**`b7c6022ad61be6280663626ad429f65f219539ae`**（该册无 pin 钉＝仅入提交链对账面）

`tests/selftest_comfy_split_parity.py` PINNED 表不在本票租约路径闭集＝本席零触碰（边界申明在册）。P1 该枚红＝改码后载荷与旧钉不咬合的**预期态**、非缺陷；沿 TERMDOM/EXPVIZ「载荷后现值现算滚更」先例口径归主理随滚笔随提交滚钉＝滚钉后 parity 应回 51/0。

## 四、要件三降级申明（如实登记）

票要件 3(b) 两条腿本席按现册先例取**不降级**处置：现册邻面存在 in-process `ThreadingHTTPServer` 上游 stub 先例（`selftest_meter_exit.py:83`／`selftest_gate_registry.py:132`／`selftest_llm_probe.py:95`／`selftest_keys_pull.py:97`），故 (b) 钉成**透传恒等**（stub 收 multipart 回 `{"name":"foo.png"}` → 门面回同体＋200＋stub 侧字节/CT/path 恒等），未降级为「注册存在性钉」；注册存在性另独立成 T0f（method×path 面）＝两钉并存。活体全链（带 key 真 multipart 上载小图 → `name` 回填 `/comfy/prompt` 可执行）归主理验收窗（票 §要件二）＝本册零真机依赖。

## 五、边界申明与零触直证

- 只写租约两文件＋本回执一件＝`git status --porcelain` 直证 tracked 改动面恰两枚（` M gateway/plugins/comfy_split/comfy_gateway.py`／` M tests/selftest_termdom_rename.py`），其余 `??` 项（inbox 输入件／票面／`.playwright-cli/`／`config.json.pre-expviz-20261216`）＝开工前已在场非本席产出；
- `plugin_declaration.json`／`config.json`／契约／APIDOC／申报件／parity 册／仓根 `tests/` 他册全零触碰；
- 零 git 写；无 amend/rebase/无票提交触发（commit-audit 面未触）；
- 跨席交互＝只经主理人（本回执经 `.collab/returns/engineer/` 落件＋一条消息回执）；未自行检索补上下文（受控查证工序步未启用＝本票注入面自足）；
- 要件 1/2/3/4 全部落码＋自查读数随附；要件外＝parity 重钉呈报如上。
