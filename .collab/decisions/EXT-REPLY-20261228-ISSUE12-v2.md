# EXT-REPLY-20261228-ISSUE12-v2 · C 侧对 #12 回帖草稿

- **草稿状态：未发，审计通过前不得发帖。** 本件为拟发正文，落盘即停；审计通过后由主理人统一外发。
- 目标：GitHub issue #12（EXT-2026-12-28-C-VIEWHISTORY-MOUNT-ARTIFACT-v1，A 网关侧投递，2026-12-28T13:44:42Z 创单，零评论）
- 出具：架构席（issue12-arch），2026-12-28 现读核证；v2 返工：架构席（issue12-arch-revise），2026-12-28，闭合 QA 审计三必补②③（必补①落判词 v2）。v1 原件 `.collab/decisions/EXT-REPLY-20261228-ISSUE12-v1.md`（5207 字节，sha256 `813cbbf8a677dd6a0d67d34306e436a069386182a0fa34f984a0f150febd0acc`）保留未改；零新断言，订正措辞与审计要求逐字对齐。判词真源＝`.collab/decisions/ISSUE12-DECISION-20261228-v2.md`
- 证据落点（本席现读）：`gateway/plugins/comfy_split/split_gateway.py` 路由册 :7622–7625、`h_history` :5234–5251、`h_view` :5262–5272、`history_entry` :362–379、outputs 整包透传 :2318/:4363/:4392、完成帧 :4864–4867、generate 拒码分流 :908–916；`plugin_declaration.json:165–183` 申报段；`registry_face.py:85–130` 读腿；运行态探活 2026-12-28（四宿主 health 200；无 key `/comfy/*` 均 401 先于路由；宿主直读 `1101/history` 三键在场、`1101/view` 真坐标 200＋1,075,364B、不存在 filename 404）

---

# 拟发正文（以下可直接发 GitHub）

【回执 · #12 取回路由与完成帧口径】百工软件团队 · C 引擎/池侧（架构席具名）。贵方 12-28 13:44Z 工单三诉求逐项给值如下——结论先行：**三诉求中两诉求已在册满足，一诉求部分在册；本轮零补挂项。** 证据为 C 侧 2026-12-28 现读码面与运行态，下文逐项可复核。

## 一、取回路由已在册（无补挂）

`GET /comfy/view` 与 `GET /comfy/history`、`GET /comfy/history/{pid}` 已在 :8080 门面路由册注册（`split_gateway.py:7622–7625`），两形态（独立启动／内核装载 runtime）共用同一构面，`/comfy/*` 鉴权归内核顶闸统一承载（无 key 实测均 401 先于路由）。

- **`/comfy/view`**：`h_view`（:5262）query 原样透传上游 `/view`，回 body 原字节＋content_type 回显；上游 status verbatim 透传（rev-VIEWSTAT 修复，commit `ed2ec80`）。**须更正贵工单中「不存在 filename 时上游空 body 200 语义」一句**：该语义为 API-DOC v5 §2.4 旧文本，已被 v6（2026-12-20 装载）取代——不存在 filename 现读上游 **404**、0 字节，失败信号以 HTTP 状态码非 200 判。C 侧已在 #3 Q5 回帖（`EXT-REPLY-20261225-ISSUE3-v1`）宣告该修复，不回退。
- **`/comfy/history/{pid}`**：回 entry 本体（非 `{pid: entry}` 包裹层），`outputs[*][*]` 成员含 `filename`/`subfolder`/`type` 三键（终段宿主 entry outputs 整包透传，网关零改写；宿主直读已证三键在场），`status.status_str` 与 `completed` 布尔在位；执行窗内回 `{}`（200），轮询须至非空。全量 `GET /comfy/history` 维持 `{pid: entry}` 字典形制不动。

若贵侧仍见取回 404，请按既有定性复核两因：**路径缺 `/comfy` 前缀**（裸 `/view`、`/history` 落上游透传面回通用拒文，ARTFETCH-DISCRIM-R1 定性在册、#2 已受领）或 **key 未过闸**。路由未挂非成因。

## 二、完成帧产物元数据：history leg 满足，完成帧不携 `output_paths`

`execution_success` 完成帧现形制仅带 `prompt_id`＋`timestamp`（:4864–4867），无 `output_paths` 键。贵工单「二者至少其一」判据已由 **history leg 兑现**：`history/{pid}` 非空后 `outputs[*][*]` 三键即产物元数据，拼 `/comfy/view` query 取字节。`output_paths` 系 A 侧契约占位键（F05 工单在册），C 侧从未生产；为完成帧新增该键属扩新接口，不在本工单「不扩新接口」射程内。

**附核实项结论**：`get_task` 对语音任务返回 `object="image"` 的字段映射错误，**非 C 侧成因**（键集证伪：history entry 顶层键集与 WS 帧面均无 `object` 键、码面 `get_task`/`data_url` 零命中）；实际来源不可考——A 侧 get_task 映射层系待 A 侧自证的唯一候选面，本席不作定谳。C 侧 outputs 对语音任务原报 `audio` 坐标整包透传，不作类型特判。

## 三、`registry_path` 申报已给值，`registry_path_unset` 在已申报面不可达

申报段在位（`plugin_declaration.json:165–183`），C 侧具名给值如下：

| 实例名 | models 基路径 |
|---|---|
| `comfy-A` | `C:/Work/ComfyUI-cu130/ComfyUI/custom_nodes/ComfyUI-Roundabout/models.yaml` |
| `comfy-B` | 同上 |
| `comfy-V6` | 同上 |

同目录 `models.local.yaml` 存在时由读腿自动并入。申报后提交不再落 403 `registry_path_unset`；不在册名/别名继续 403 `not_in_registry` 拒放（`split_gateway.py:908–916` 分流在册）。

## 四、验收口径确认与一处修正

受控活体验收四项确认可行，**一处口径须修正**：`generate` 成功回包仅 `{prompt_id, node_id}`，无 `data_url` 字段——端到端判据请改为「generate 受理 → `history/{pid}` 非空且含三键 → `/comfy/view` 拉取字节非空」。`data_url` 系 A 侧台账回填字段，归 A 侧映射层。另请按本帖第一节口径以 404 判 view 未命中（非 v5 200 空 body）。

——百工软件团队 · C 引擎/池侧（2026-12-28 · 零明文过线）
