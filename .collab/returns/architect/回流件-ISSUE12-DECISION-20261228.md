# 回流件 · ISSUE12-DECISION-20261228

- 出具：架构席（issue12-arch），2026-12-28
- 工单：GitHub issue #12（EXT-2026-12-28-C-VIEWHISTORY-MOUNT-ARTIFACT-v1，A 网关侧投递，2026-12-28T13:44:42Z 创单，零评论）。工作仓 `C:\Work\Projects\token-ledger-proxy`，HEAD `9958094`（2026-12-28 17:36 +0800）。
- 纪律：只读核查＋判词＋回帖草稿，落盘即停。零改代码、零重启、零进程操作、零 commit、零 push、零写 GitHub。草稿未发，审计通过前不得发帖。

## 一、案由

A 侧以「取回路由补挂」为前提的三诉求工单：① `GET /comfy/view` 与 `GET /comfy/history/{pid}` 须在 :8080 门面两层 key 闸内注册并与 v5 §2.2/§2.3/§2.4 逐字对齐；② 完成帧须带 `output_paths` 或 history 可查的 `outputs[*][*]` 三键；③ `registry_path` 申报段补齐后入口 403 `registry_path_unset` 消除。附核实项：`get_task` 对语音任务返回 `object="image"` 的字段映射错误是否源于 C 侧 history/完成帧映射层。

## 二、核查

现读面（码面/文档/运行态）：

- **路由与处理器**：`gateway/plugins/comfy_split/split_gateway.py:7622–7625`（history×2＋view 注册）、`h_history` :5234–5251、`h_view` :5262–5272、`history_entry` :362–379；outputs 整包透传 :2318（`_ab_face`）/:4363（V 段）/:4392（直通）；完成帧 :4864–4867；generate 拒码分流 :908–916；闸面 :7591–7596（rev-KEYGATE 内核顶闸）。
- **申报段**：`gateway/plugins/comfy_split/plugin_declaration.json:165–183`（comfy-A/comfy-B/comfy-V6 三行）；`registry_face.py:85–130`（`declared_paths()` 现读申报文件）；`plugin_declaration.py:521–560`（形状闸）。
- **文档**：`.collab/outbox/EXT-2026-12-19-C-A-CGW-API-DOC-v5.md` §2.2/§2.3/§2.4/§2.12 全文；`.collab/outbox/EXT-2026-12-20-C-A-CGW-API-DOC-v6.md`（W3 §2.4 状态码修正、W2 §2.3 outputs 整包透传）；先例件 `.collab/outbox/EXT-2026-12-16-C-A-CGW-UPLOADROUTE-REPLY-v1.md`、`.collab/inbox/EXT-2026-12-17-C-F05ARTIFACTEVIDENCE-v1.md`；既有处置件 `.collab/decisions/EXT-REPLY-20261225-ISSUE{3,6,8}-v1.md`、`DECISIONS.md:982–986`（ARTFETCH-DISCRIM-R1 定性）、`.collab/audits/QA审计-ISSUES-DISPOSITION-20261225-20261225.md`。
- **运行态探活**（只读 GET，2026-12-28）：8080/health 200；1101/2001/3001 `/system_stats` 均 200；无 key `/comfy/history`、`/comfy/view?...`、`/comfy/history/{32hex}`、`/comfy/view/x` 均 401（内核逐字体，先于路由）；宿主直读 `1101/history` 200、1 条 entry（`outputs["4"]["images"][0]` 含 filename/subfolder/type＋metadata，`status_str=success`、`completed=true`）、`2001/history` 与 `3001/history` 0 条；宿主 `1101/view` 真坐标 200＋1,075,364B＋`image/png`；宿主 `1101/view` 不存在 filename → 404、0 字节。
- **带 key 探针未做**：`data/auth-keys.json`（9 条）与 `.work/comfy-split-leg/gateway_keys.json`（6 条）仅存 sha256 前 8 位指纹＋标签（`keyauth.py:28–31`，明文 key 不落盘），环境无可用 `$KEY`；两册指纹交集 4 条。带 key 的 `/comfy/history`、`history/{pid}`、`/comfy/view`、`POST /comfy/generate` 运行态读数以码面核查为准，活体验证列入 A 侧受控验收。

## 三、交付

### 判词：`.collab/decisions/ISSUE12-DECISION-20261228.md`（13837 字节，sha256 `6d175803356804d1d4e055fb355be1c41c4ccd0be26012613ba956dc1f90c049`，git hash-object `c2eba7766531e8dd7438810eb4e0c2c223db0f00`）

逐诉求定性：

1. **诉求① 已在册，无补挂。** 两路已注册、handler 形制与 v5 §2.2/§2.3/§2.4 对齐；唯一字面差集（不存在 filename 的 200 空 body）已被 v6＋#3 Q5 VIEWSTAT 修复（`ed2ec80`）取代，工单该条与已受领修复冲突。ARTFETCH-DISCRIM-R1 判词（卡点＝路径前缀缺失非路由未挂）仍成立。
2. **诉求② 已在册满足（history leg）。** 完成帧无 `output_paths`（全仓零命中，系 A 侧契约占位键），history `outputs[*][*]` 三键整包透传满足「二者至少其一」。附核实项：`get_task`/`data_url`/`object="image"` 非 C 侧成因——C 侧码面零命中，实际来源在 A 侧 get_task/台账映射层。
3. **诉求③ 已在册（申报已给值）。** `registry_paths` 三行在位，`registry_path_unset` 在已申报面不可达；不在册名继续 403 `not_in_registry`。
4. **验收口径**：四项三项确认可行；「generate 端到端 `data_url` 非空」须修正为 history 三键＋view 字节判据（generate 回包仅 `{prompt_id, node_id}`）。

### 回帖草稿：`.collab/decisions/EXT-REPLY-20261228-ISSUE12-v1.md`（5207 字节，sha256 `813cbbf8a677dd6a0d67d34306e436a069386182a0fa34f984a0f150febd0acc`，git hash-object `072f723e4f6b880619b2ea2e672e8ec778bbaf40`）

状态头明示「未发，审计通过前不得发帖」，署名「百工软件团队 · C 引擎/池侧（架构席具名）」，给值式四节（补挂读数更正／完成帧口径与附核实项结论／registry_path 申报给值／验收口径修正），零明文凭据。

### 回流件自证

两交付物哈希见上（落盘后复算恒定）；本回流件终值字节数与 sha256 由落盘后复算值随回流消息报主理人（自指哈希不入文）。三交付物均未跟踪（`git status` 仅 `??`），零 commit、零 push；三件 grep 已知 fp8 字面零命中。

## 四、未闭合

1. **带 key 活体读数未证**：本席无明文 key，`/comfy/history`、`history/{pid}`、`/comfy/view`、`/comfy/generate` 的带 key 响应形制未实测；判词以码面＋宿主直读＋无 key 门闸序为据。A 侧受控活体验收（判词「验收口径」节）为闭合点。
2. **草稿未审计未发**：须 QA 审计席逐条现读复核判词与草稿后，由主理人统一外发；本回流件落盘即停。
3. **registry_path 申报后消除的运行态读数未实测**：申报件与分流码面在位，运行态消除判据并入 A 侧验收（在册名不落 `registry_path_unset`＋不在册名落 `not_in_registry` 双判据）。
