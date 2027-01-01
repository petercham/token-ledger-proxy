# 回流件：8080 `/comfy/v1/*` 能力面转发腿施工（票 1）

- 票号：`TK-FEAT-COMFY-V1-FORWARD-20270101-1`
- 日期：2027-01-01（本地）
- 席位：工程席（comfy-v1-forward-t1）
- 设计件：`.collab/architect/COMFY-V1-FORWARD-DESIGN-20270101.md`（复审有条件通过，唯一残留文案已订正，见下）
- 性质：施工回流。未部署、未重启 8080、未手拉任何进程、未 git commit/push（留待 QA 验收后入链）。

## 一、回流类型

**完成**（A-1/A-1b/A-3 全绿；A-2 的 split_gateway.py 钉绿；parity 册另有 1 枚与本票无关的存量红，见 §四.3，属 HEAD 既存过期钉，非本票引入）。

## 二、改动清单

### 2.1 `plugins/comfy_split/split_gateway.py`（+48 行）

| 改动 | 位置（施工后现读） | 内容 |
|---|---|---|
| 新增 `h_v1_forward(request)` | 5355-5378（`h_upload` 5318-5338 之后、`h_object_info` 5380 之前） | 通用转发腿，一枚函数服务 4 枚路由：`_strip_alias_prefix` 剥 `/comfy` 前缀一次（`{id}`/`{model_id}` 与 `query_string` 原样带入）；目标固定模块级 `D_URL` 现值（禁硬编码端口字面、不按 model 查段、不回落 T/V）；`request.can_read_body` 判定后 `data=body` 原样字节转发；头只转发 `Content-Type`，剥 `Authorization`/`x-api-key`；`sess.request(method, url, ..., allow_redirects=False)`；响应 `web.Response(body=out, status=r.status, content_type=r.content_type or "application/json")` verbatim；异常 → 502 三段体 `code=upstream_unreachable`/`type=upstream_error`（沿 `h_upload` 惯例）；handler 内零二次鉴权 |
| `_build_app` 注册 4 枚路由 | 8468-8471（`/comfy/admin` 注册行 8463 之后、`return app` 之前，带头注） | `POST /comfy/v1/audio/music`、`GET /comfy/v1/audio/tasks/{id}`、`GET /comfy/v1/models`、`GET /comfy/v1/models/{model_id}`，逐枚注册禁通配；不注册 DELETE（内核无 `do_DELETE`） |

禁动面零触：`gateway/collector_proxy.py`、`plugin_declaration.json`、`_DOOR_NATIVE`、`h_view`/`h_upload`/`h_prompt`/`_registry_h_generate`、RoundAbout 侧文件、权重表、启动脚本均未动。

### 2.2 `tests/selftest_comfy_v1_forward.py`（新建，A-3）

FakeUpstream 夹具（假 sess 记录 method/url/data/headers 并回置备应答；`raise_on_request` 模拟不可达），`h_v1_forward` 直调、不起真进程。格子 F-1～F-6：路径剥前缀（含 tasks 参数原样）、body 零改写（`[Verse]`/`[Chorus]` lyrics 逐字节到达）、头只收 Content-Type 且 auth 头不转发、status 透传 200/404/500 + body/content_type verbatim、上游不可达 502 `upstream_unreachable` 三段体、query 原样 + GET 无 body 时 `data=None`。

### 2.3 `tests/selftest_termdom_rename.py`（T-0 闭集钉滚更，A-1/A-1b）

- 新增 `V1_FORWARD_LEG`（4 枚）并入 `expect_off`；T0a 计数 20→24（文案 `+ v1-forward4 (24)`）；T0d delta 零变（开闸 25）。
- 新增 T0g 三钉：四组 method×path 在位（`("POST", "/comfy/v1/audio/music")`、`("GET", "/comfy/v1/audio/tasks/{id}")`、`("GET", "/comfy/v1/models")`、`("GET", "/comfy/v1/models/{model_id}")`）；反向钉 `("DELETE", "/comfy/v1/audio/tasks/{id}")` 零注册且全册零 DELETE；裸 `/v1/*` 零注册。

### 2.4 `tests/selftest_comfy_split_parity.py`（A-2）

`split_gateway.py` blob sha 钉现算滚更：`7c0313b33b03ece500e1d2a82a669c7f779c6c8d` → `98182a54e78d6a0ef14f017f7cfc8b4892a6ce85`（CRLF→LF 归一态现算，入库 blob 恒 LF；附随修注）。

### 2.5 设计件文案订正

`.collab/architect/COMFY-V1-FORWARD-DESIGN-20270101.md` §1.1 第 23 行「一枚函数服务全部 **5 路**」→「**4 路**」（复审唯一残留，文案级；该文件为未跟踪件，订正不入 `git diff --stat`）。

## 三、自测运行结果

运行口径：基座 anaconda `/c/ProgramData/anaconda3/python.exe`（3.11.5，aiohttp 3.8.5；系统默认 python 无 aiohttp）。

| 命令 | 结果 |
|---|---|
| `python tests/selftest_comfy_v1_forward.py` | **12 passed, 0 failed**（exit 0） |
| `python tests/selftest_termdom_rename.py` | **235 passed, 0 failed**（exit 0；T0a 24 枚、T0g 三钉全绿） |
| `python tests/selftest_comfy_split_parity.py` | **93 passed, 1 failed**（`P1 blob pin split_gateway.py` PASS，98182a54；唯一红格见 §四.3） |
| `python -m py_compile plugins/comfy_split/split_gateway.py` | OK |

## 四、存量红如实申报（非本票引入）

parity 册唯一红格：`P1 blob pin mmd_weights.yaml`（钉值 `9bb863cf…`，工作面 raw/norm 现算 `06aaf057…`/`5d8edca4…`）。核实：`git show HEAD:plugins/comfy_split/mmd_weights.yaml` 的 blob 恒为 `5d8edca4…`，即 **HEAD 本身已与钉值不符**——`8fd76ad`（YuE2 cover 权重登记）改了 `mmd_weights.yaml` 未随滚 parity 钉。本票 diff 未触该文件（写域闭集外），故未越界滚该钉，留主理人/QA 按另票处置。另注：parity `main()` 丢弃 `p6` 返回值，进程 exit 恒 0，判据以 RESULT 行（93/1）为准。

## 五、git diff --stat 摘要

```
 plugins/comfy_split/split_gateway.py       | 48 ++++++++++++++++++++++++++++
 tests/selftest_comfy_split_parity.py       |  7 +++-
 tests/selftest_termdom_rename.py           | 30 +++++++++++++++++-
 3 files changed, 82 insertions(+), 3 deletions(-)
```

另：新建 `tests/selftest_comfy_v1_forward.py`（未跟踪）；设计件文案订正（未跟踪文件）。

## 六、未做事项

- 部署验收归票 2（`TK-DEPLOY-COMFY-V1-FORWARD-20270101-1`）：单杀 8080 换件 + V-1～V-5 真机实跑，本票未做。
- 入链（commit/push）未做，留 QA 验收后由主理人入链。
- `mmd_weights.yaml` 过期 parity 钉未滚（存量红，见 §四），需另票。
