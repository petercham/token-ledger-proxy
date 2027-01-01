# 复审：8080 `/comfy/v1/*` 能力面转发腿设计件（修订版）

- 日期：2027-01-01（本地）
- 席位：质量席（comfy-v1-forward-reverify）
- 被审件：`.collab/architect/COMFY-V1-FORWARD-DESIGN-20270101.md`（184 行，含顶部修订记录头注）
- 首轮审计：`.collab/audits/COMFY-V1-FORWARD-DESIGN-QA-20270101.md`（结论「有条件通过」，5 项必补）
- 性质：只读复审。未改任何代码/注册表/工作流/权重，未手拉进程，未 git commit/push。全部行号为复审时现读。

## 结论先行

**有条件通过（4 项全数通过；必补 1 订正到位但留 1 处措辞残留）。** 必补 2/3/4/5 订正到位且与现读实测一致；必补 1 路由闭集已收窄为 4 枚、DELETE 全文一致不注册、取消登记未来另票，仅 §1.1 handler 落位注残留一句「一枚函数服务全部 5 路」（设计件第 23 行），与 §1.2 的 4 枚表自相矛盾——该残留不构成施工阻断（路由表、T-0 钉、写域、禁动面均按 4 枚写死），但须派票 1 前顺手改「5 路」→「4 路」。订正该处后可进票 1 施工。

---

## 一、必补 1：DELETE 去留 —— 订正到位（1 处措辞残留）

**通过证据：**

- §1.2 表格只列 4 枚：`POST /comfy/v1/audio/music`、`GET /comfy/v1/audio/tasks/{id}`、`GET /comfy/v1/models`、`GET /comfy/v1/models/{model_id}`，禁通配。
- §1.2 DELETE 裁定收口段（第 36 行）：内核 `collector_proxy.py` 仅 `do_POST`/`do_GET`、无 `do_DELETE`，DELETE 恒落 501；`DELETE /comfy/v1/audio/tasks/{id}` 不注册；经 8080 的任务取消登记未来另票（需补 `do_DELETE` 顶闸腿 + 门分派，属内核面改动）。
- §4.1 取消腿（DELETE）不含、§六.1 A-1b 反向钉 `("DELETE", "/comfy/v1/audio/tasks/{id}")` 零注册、§7.1 票 1 写域不含 `collector_proxy.py`、§八禁动面含 `collector_proxy.py`——全文一致，无 5 枚路由表述残留（全文 grep「5 枚/五枚/全部 5」仅命中 §1.1 一处）。

**未订正项（唯一）：** §1.1 第 23 行「新增 `h_v1_forward(request)`（通用转发腿，一枚函数服务全部 **5 路**）」——应为 4 路。属文案残留，不影响路由闭集与判据；派票 1 前改字即可。

## 二、必补 2：T-0 计数与 method×path 钉 —— 通过

- 现读 `tests/selftest_termdom_rename.py`：`t0_router_closure`（202-229 行）`expect_off` = `RENAMED_11`(11) + `TRANSITION_LEG`(1) + `STATUS_FACE`(1) + `UPLOAD_LEG`(1) + `ADMIN_FACES`(2) + `GENERATE_LEG`(1) + `REGISTRY_SYNC_LEG`(1) + `REGISTRY_HASH_CONTENT_SYNC_LEG`(2) = **20 枚**（T0a 断言文案「(20)」）；T0d 断言开 `GATEWAY_METER_EXIT` 仅 +1 `/comfy/metering` → 开闸 **21 枚**。与设计 §六.1 A-1 订正值一致。
- 设计目标：新增 4 枚后关闸 **24** / 开闸 **25**（T0a 20→24、T0d delta 零变）——算术与基线吻合。
- A-1b method×path 逐方法钉写死：四组在位钉（`("POST", "/comfy/v1/audio/music")`、`("GET", "/comfy/v1/audio/tasks/{id}")`、`("GET", "/comfy/v1/models")`、`("GET", "/comfy/v1/models/{model_id}")`）+ DELETE 反向钉 + 裸 `/v1/...` 零注册钉（命名空间纪律），沿 T0f（235-243 行）先例。写死到位。

## 三、必补 3：V-3 prompt_id 取法 —— 通过

- 设计 §六.2 V-3 写死：完成回包无 `prompt_id`，不从任务回包取；执行全量 `GET 1101/history`，按完成回包产物文件名（`YuE2_cover_*.flac`）在 entries 中定位 `prompt_id` 键；取 `prompt[2]` 渲染图核节点 **25（`YuE2GenerateMusic`）** `inputs.lyrics` 与提交体逐字一致（含 `[Verse]`/`[Chorus]`），且 `status.status_str == "success"`。明确验的是上游渲染后节点 25，而非提交原文回显。
- 现读核实：`gateway/handlers.py:490-508` 完成回包字段为 `id/object/status/created_at/model/output/size`，确无 `prompt_id`；`gateway/tasks.py:36` `prompt_id` 仅进程内 `Task` 字段（`on_submit` 回填），对外回包不暴露。工作流 `workflows.local/audio_yue2_music_cover.json` 节点 `25` 现读为 `class_type: YuE2GenerateMusic`，`inputs.lyrics` 在册（含 `[Verse]`/`[Chorus]` 分段标记）——判据成立。
- 未选 `/roundabout/admin/queue` 的依据成立：`gateway/admin.py:172-198` `queue_status` 仅返回 ComfyUI `queue_running`/`queue_pending` + `task_store.snapshot()` 任务表快照；`tasks.py:101-113` `snapshot()` 含已终态任务但 `sweep(ttl=3600)` 清理终态超 1 小时任务——快照保留期不可保证，history 永久记录稳定性更优。设计「完成态任务不在队列」表述略不精确（完成态任务在 `tasks` 数组内、非 running/pending），但「快照保留期不可保证、history 更稳」的选型结论成立，不构成订正阻断。

## 四、必补 4：V-4 前置断言 —— 通过

- 设计 §六.2 V-4 写死前置断言：完成回包 `data[].url` 须为 `/view` 形制（`.../view?filename=...&subfolder=...&type=...`）才进入 `/comfy/view` 与直连 `1101/view` 双取 sha256 比对；若为 `/v1/audio/files/{name}` 形制（上游 `pipeline.py:1099-1109`：`au.ref` 缺位时产物落网关缓存 store）→ **停手报链**，不以 `/v1/audio/files` 冒充通过；双取通过后另加 ffprobe 可解码、时长 > 0。
- 兜底面已登记出域，断言与处置（停手报链）均写死。

## 五、必补 5：范围声明 + 回滚纪律 —— 通过

- §1.4 范围声明显式：本设计只覆盖三组（`/v1/audio/music` 提交、`/v1/audio/tasks/{id}` 轮询、`/v1/models` + `/v1/models/{model_id}` 模型面）；RoundAbout 其余 `/v1/*`（`routes.py:31-81`：`/v1/images/*`、`/v1/videos/*`、`/v1/audio/speech`、`/v1/audio/files/*`、`/v1/images/files/*`、`/v1/videos/files/*` 等）**出域，另票**。观察项 O-4（`models.local.yaml` 不在申报 `registry_paths.instances` 闭集内）亦已顺带回应。
- §7.2 回滚点写死：换件与回滚纪律＝**单杀 8080 + 看门狗自拉 + 宿主零触**——只杀 8080 进程，段宿主（1101/2001/3001）一律不杀、不手拉；8080 由看门狗自拉恢复，绝不人工拉起；票 1 单提交 `git revert` 后按同一纪律恢复；零数据面改动。§7.1 票 2「单杀 8080 换件（禁手拉段宿主进程）」与之对齐。全文无手拉措辞（仅禁手拉/不手拉的否定形）。

---

## 未订正项清单

1. **§1.1 第 23 行「一枚函数服务全部 5 路」** → 改为「4 路」。唯一残留，文案级，不阻断施工；派票 1 前订正。

## 观察项（不阻断）

- V-3 对 `/roundabout/admin/queue` 的表述可再精确：完成态任务在 `tasks` 数组内可见，但 `sweep(ttl=3600)` 使保留期不可保证；history 选型结论不受影响。
- 首轮观察项 O-1（`h_view` 无 try/except）、O-2（V-5 探活期望码 400 `shape_error`）、O-3（V-2 `reference_audio` 沿 RUN4 现值 `yue2_reference_song.flac`）已在修订版相应节顺带回应，复审确认在位。
