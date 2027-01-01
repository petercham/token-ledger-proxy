# QA 独立验收：8080 `/comfy/v1/*` 能力面转发腿施工票 1

- 票号：`TK-FEAT-COMFY-V1-FORWARD-20270101-1`
- 验收席：质量席（comfy-v1-forward-t1-qa，独立验收，只读，不改代码/测试/设计件，未手拉进程、未重启 8080、未 git commit/push）
- 日期：2027-01-01
- 依据件：设计件 `.collab/architect/COMFY-V1-FORWARD-DESIGN-20270101.md`；回流件 `.collab/returns/COMFY-V1-FORWARD-T1-return-20270101.md`；工作树现读（`git status` / `git diff` / `git diff --stat`，HEAD `036ab60`）
- 复跑环境：基座 anaconda `/c/ProgramData/anaconda3/python.exe`（3.11.5，aiohttp 在岗；系统默认 python 无 aiohttp，与回流件运行口径一致）

## 结论先行：通过（可入链 + 进票 2）

六项验收要点逐项通过。parity 册唯一红格 `P1 blob pin mmd_weights.yaml` 经现读定谳为 **HEAD 既存过期钉，非本票引入**（见 §四），不构成本票不通过理由；该红格另票处置（与回流件 §四.3 申报一致）。无必补项。

---

## 一、写域闭集 — 通过

`git diff --name-only` 现读仅 3 件已跟踪改动，全部在票面闭集内：

| 文件 | diff | 核实 |
|---|---|---|
| `plugins/comfy_split/split_gateway.py` | +48 行 | 仅新增 `h_v1_forward`（5355-5378）+ `_build_app` 4 枚路由注册（8468-8471），纯新增 hunk，无既有行改动 |
| `tests/selftest_comfy_split_parity.py` | +7/-1 | 仅 `split_gateway.py` blob 钉滚更（`7c0313b3…` → `98182a54…`，随修注） |
| `tests/selftest_termdom_rename.py` | +30/-2 | 仅 T-0 闭集钉滚更（`V1_FORWARD_LEG` 并入 `expect_off`、T0a 20→24、新增 T0g 三钉） |

新建件：`tests/selftest_comfy_v1_forward.py`（未跟踪，A-3 自测册）；回流件 `.collab/returns/COMFY-V1-FORWARD-T1-return-20270101.md`（未跟踪）；设计件 §1.1 文案订正（见 §六）。

禁动面零 diff（现读 `git diff -- gateway/collector_proxy.py plugins/comfy_split/plugin_declaration.json plugins/comfy_split/mmd_weights.yaml` 输出 0 行）：`gateway/collector_proxy.py`、`plugin_declaration.json`、`mmd_weights.yaml` 零触；diff 内无 `_DOOR_NATIVE`、`h_view` 改动（`h_v1_forward` 仅邻接插入于 `h_upload` 之后、`h_object_info` 之前）。

注：工作树另有未跟踪件 `.collab/eng/YUE2-COVER-*`（4 枚 RUN + 1 枚 8080-SEG-VERIFY）、`.collab/audits/COMFY-V1-FORWARD-DESIGN-*`（设计审计件）、设计件本体——系前期 YUE2 轮次与设计审计阶段既存未跟踪件，非本票 tracked diff，不计入本票写域判定。

## 二、handler 语义 — 通过

现读 `h_v1_forward`（`split_gateway.py:5355-5378`）逐条核对：

- **目标固定 D_URL**：`url = D_URL.rstrip("/") + upstream_path`，模块级现值（`:145` `D_URL = _URLS.get("D", ...)`），无硬编码端口字面、无按 model 查段、无 T/V 回落。
- **剥 `/comfy` 前缀一次**：经 `_strip_alias_prefix(request.path)`（`:6795`，单点语义：`path[len(_ALIAS_PREFIX):]`），`{id}`/`{model_id}` 与 `query_string` 原样拼接（`:5358-5359`）。
- **body 原样字节**：`await request.read() if request.can_read_body else None`，`data=body` 零解析零改写。
- **头只转发 Content-Type**：`headers` 仅在 `Content-Type` 在场时写入该键；`Authorization`/`x-api-key`（及一切其他头）不转发。
- **响应 verbatim**：`web.Response(body=out, status=r.status, content_type=r.content_type or "application/json")`；`allow_redirects=False`，不代轮询。
- **D 不可达 502 具名三段体**：`except Exception` → `web.json_response({"error": {"message": "upstream unreachable", "type": "upstream_error", "code": "upstream_unreachable"}}, status=502)`，与 `h_upload`（`:5338`）惯例同形。
- **无二次鉴权**：handler 内无任何 key 校验（顶闸先行，KEYGATE 退役后全矩阵覆盖）。

观察项（不阻断）：响应 `content_type` 在上游返回 `None` 时兜底 `application/json`（非纯 verbatim 的唯一一处）；F-4 自测仅覆盖 `application/json` 情形。属回流件已申报的既有惯例取舍，留票 2 真机面观察。

## 三、路由注册 — 通过

`_build_app`（`:8468-8471`）逐枚核对，4 枚齐全、无 DELETE、无通配、无裸 `/v1`：

| 方法 | 路由 | 核实 |
|---|---|---|
| POST | `/comfy/v1/audio/music` | 在位 |
| GET | `/comfy/v1/audio/tasks/{id}` | 在位 |
| GET | `/comfy/v1/models` | 在位 |
| GET | `/comfy/v1/models/{model_id}` | 在位 |

注册全部为 `add_post`/`add_get` 逐枚调用，无 `add_route`/通配写法；`DELETE /comfy/v1/audio/tasks/{id}` 未注册（内核无 `do_DELETE`，另票）。

## 四、独立复跑与红格归因 — 通过（红格＝既存红）

| 命令 | 结果 |
|---|---|
| `python tests/selftest_comfy_v1_forward.py` | **12 passed, 0 failed**（exit 0；F1×4 路径剥前缀、F2 body 逐字节、F3 头白名单、F4 200/404/500 透传、F5 502 三段体、F6 query 原样 + GET `data=None` 全绿） |
| `python tests/selftest_termdom_rename.py` | **235 passed, 0 failed**（exit 0） |
| `python tests/selftest_comfy_split_parity.py` | **93 passed, 1 failed**（exit 0，见下注；唯一失败 `P1 blob pin mmd_weights.yaml`，`split_gateway.py` 钉 PASS） |
| `python -m py_compile plugins/comfy_split/split_gateway.py` | OK（exit 0） |

注：parity `main()` 丢弃 `p6` 返回值，进程 exit 恒 0，判据以 `RESULT:` 行（93/1）为准——已按此口径判读，与回流件 §四注记一致。

### 红格归因定谳：既存红（HEAD 已过期，非本票引入）

现读证据链：

1. 钉值（工作树与 HEAD 相同）：`tests/selftest_comfy_split_parity.py:226` `"mmd_weights.yaml": ("9bb863cf433ef02240864253fef661f1a1793ea4", "M-C")`——`git show HEAD:tests/selftest_comfy_split_parity.py` 同行同值，本票 diff 未改该钉。
2. HEAD blob 本就不等钉值：`git rev-parse HEAD:plugins/comfy_split/mmd_weights.yaml` = `5d8edca4e3088300c87fdb33843ae9e802f894fa`（parity norm 态现算 `5d8edca4`，与复跑 `got 06aaf057/5d8edca4` 的 norm 态一致）≠ 钉值 `9bb863cf…`。即 HEAD（`036ab60`）本身已与该钉不符。
3. 工作树文件与 HEAD 恒等：`git hash-object plugins/comfy_split/mmd_weights.yaml` = `5d8edca4…`，与 HEAD blob 一致；`git diff --name-only` 不含 `mmd_weights.yaml`。
4. 分叉源头：`git log --oneline -2 -- plugins/comfy_split/mmd_weights.yaml` 首行为 `8fd76ad docs: YuE2 cover 补齐（sheetsage2 权重登记）…`——该提交改了 `mmd_weights.yaml` 未随滚 parity 钉。

**定谳：`P1 blob pin mmd_weights.yaml` 为 HEAD 既存过期钉，与本票无关；本票未触该文件、未改该钉。** 处置归另票（主理人/QA 按另票滚钉），不计入本票必补项。`split_gateway.py` 钉现算复核：`git hash-object plugins/comfy_split/split_gateway.py` = `98182a54e78d6a0ef14f017f7cfc8b4892a6ce85`，与新钉值一致（HEAD 旧值 `7c0313b3…`）。

## 五、T-0 钉 — 通过

- 关闸 24 / 开闸 25：复跑行 `PASS T0a … + v1-forward4 (24)`；`T0d` delta 恒为仅 `{/comfy/metering}`（`paths_on - paths_off == {"/comfy/metering"}`），开闸 = 24 + 1 = 25。`V1_FORWARD_LEG`（4 枚）已并入 `expect_off`。
- method×path 四组在位钉：`PASS T0g v1-forward method x path pins (4 registered)`（POST audio/music、GET tasks/{id}、GET models、GET models/{model_id} 四组逐组断言）。
- DELETE 反向钉：`PASS T0g DELETE cancel leg zero-registered (no do_DELETE)`（含全册零 DELETE 断言）。
- 裸 `/v1` 零注册钉：`PASS T0g bare /v1/* zero-registered (namespace discipline)`。

## 六、设计文案订正 — 通过

- §1.1（设计件 `:23`）已改：「一枚函数服务全部 **4 路**」（原 5 路），行号落位 `h_upload` 之后、`h_object_info` 之前。
- 全件精确检索 `5 路|五路|全部 5|5枚路由|五枚` 零命中（exit 1）；`4 路`/`4 枚` 在 §〇、§1.1、§1.2、§六.1 A-1、§八票表一致在位。无其他 5 路残留。

## 七、结论

**通过（可入链 + 进票 2）。** 本票施工与回流件自报读数经独立复跑全部复现（v1-forward 12/12、termdom 235/235、parity 93/1 且 split_gateway 钉绿、py_compile OK）；写域闭集、handler 语义、4 枚路由、T-0 钉、设计文案订正六项逐项通过。唯一红格 `mmd_weights.yaml` 钉为 HEAD 既存过期（`8fd76ad` 改文件未滚钉），另票处置。部署验收（单杀 8080 + V-1～V-5 真机）归票 2 `TK-DEPLOY-COMFY-V1-FORWARD-20270101-1`，本验收不含。
