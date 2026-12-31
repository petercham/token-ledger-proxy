# REGISTRY-STATUS-INPROCESS-VERIFY-20261230 — 进程内验活（registry_load + handler mock）

- 验活席：regsync-v2-deploy-verify（只读 + 进程内执行；未重启进程、未改生产代码/配置、未 git 写、未外发、未提交生成）
- 承接：.collab/evidence/REGISTRY-STATUS-POST-RESTART-20261230.md（HTTP 腿 401 阻塞结论不变；本件为进程内补验，不覆写上一件）
- 解释器口径：基座 `C:/ProgramData/anaconda3/python.exe`（aiohttp 3.8.5 / yaml 6.0 在岗；默认 workbuddy python 3.13.12 无 yaml，首跑 ModuleNotFoundError 后换解释器，未改任何文件）
- 导入约定现读：`gateway/plugins/comfy_split/` 为 sys.path 根（split_gateway.py:95/101 `import plugin_declaration` / `import registry_face` 平铺导入；测试册 selftest_registry_hash_content_sync.py:13-15 同口径）。`main()` 有 `if __name__ == "__main__"` 闸（:9050），import-safe。

## 1. 进程内 registry_load() 生效面

调用：`sys.path.insert(0, gateway/plugins/comfy_split)` → `import registry_face` → `registry_load()`（返回 `(guard, state|None, why)`，registry_face.py:245）。

完整输出原文（脱敏：仅条目名/计数/状态/mode；路径为申报面已公开值）：

```
state_is_None= False
why= None
guard_type= tuple
instances= ['comfy-A', 'comfy-B', 'comfy-V6']
instance comfy-A: entry_count=43
  ace-step-1.5-turbo in comfy-A: True   mode='audio'
  ace-step-1.5-turbo-ref in comfy-A: True   mode='music'
  yue2-3b in comfy-A: True   mode='audio'
instance comfy-B: entry_count=43  （三枚同上）
instance comfy-V6: entry_count=43  （三枚同上）
total_entry_count= 129
union_entry_count= 43
ace-step-1.5-turbo in union: True
ace-step-1.5-turbo-ref in union: True
yue2-3b in union: True
last_rejections_count= 0
last_rejections= []
```

判定：
- state 非 None（无整份拒）∧ why 为 None：**PASS**
- last_rejections() 计数 0、内容 []：**PASS**
- 三枚在生效面条目名中（entry_names 并集）：**PASS**（条目存在性口径）
- ⚠️ 模式面如实登记（不影响条目存在性，但与任务「mode: music」表述需区分）：生效面合并后（基表 models.yaml ∪ local models.local.yaml 浅覆盖，registry_face.py 头 W-1 语义）：
  - 基表 models.yaml 三枚 mode 均为 `music`（:801 / :901 / :990）。
  - models.local.yaml 覆盖：ace-step-1.5-turbo → `audio`；yue2-3b → `audio`；ace-step-1.5-turbo-ref → 无 local 覆盖（仍 `music`）。
  - 故生效面仅 ace-step-1.5-turbo-ref 为 `mode: music`，其余两枚为 `mode: audio`。此为 local 层既有覆盖，非本票引入；若判据要求「生效面 mode 仍为 music」则两枚不合——本席只报事实，建议主理人确认判据口径（条目在册 vs mode 值）。

## 2. 进程内 handler 逻辑（mock request 直调，零网络、零写盘）

- 鉴权前置：`_content_sync_caller_ok`（split_gateway.py:7665–7678）只读 `request.headers["User-Agent"]` 与 `request.get("client_ip")`，不触文件/网络。`h_admin_registry_status`（:7804）鉴权通过后只读：`declared_paths_ex()` → `registry_load()` → `_registry_status_load_state()`（:7698，内调 `_registry_weight_face()` :736 刷新逐条 skip 清单）→ `_registry_status_file_hash()`（:7714，读字节 + fstat）→ `_registry_status_guard_generation()`（:7727）→ `_registry_status_semantic_hash()`（:7739）→ `_sync_effective_names()`（:7632）→ `last_rejections()` → `_registry_status_content_hashes()`（:7756）。**整条链只读**，可安全 mock。
- Mock 构造：FakeRequest（headers 含 `User-Agent: NASGateway/1.0`，`get("client_ip")` 返回 `127.0.0.1`）；为使 IP 腿通过，进程内将 `cg._plugin_decl.DECLARATION_PATH` 指到系统临时目录内一份申报副本（仅 `sync_caller_ips` 追加 `127.0.0.1`，其余与现行申报逐字同构）。未改仓内任何文件；进程退出即弃。
- 结果：**status=200**，完整响应 JSON 原文：

```json
{"ok": true, "hash_algorithm": "sha256-raw-bytes", "registry_version": null, "load_state": "ok", "last_good": false, "detail": "", "guard_generation": "3dde1570e8a589990b4fe0c6a61a4244f055fece2804b0bcc1d07f339517f171", "guard": [{"name": "comfy-A", "models": "C:/Work/ComfyUI-cu130/ComfyUI/custom_nodes/ComfyUI-RoundAbout/models.yaml", "models_mtime_ns": 1798428324129471300, "models_size": 42763, "local": "C:/Work/ComfyUI-cu130/ComfyUI/custom_nodes/ComfyUI-RoundAbout\\models.local.yaml", "local_mtime_ns": 1797517663069020900, "local_size": 59355, "vram_gb": 24.0}, {"name": "comfy-B", "models": "C:/Work/ComfyUI-cu130/ComfyUI/custom_nodes/ComfyUI-RoundAbout/models.yaml", "models_mtime_ns": 1798428324129471300, "models_size": 42763, "local": "C:/Work/ComfyUI-cu130/ComfyUI/custom_nodes/ComfyUI-RoundAbout\\models.local.yaml", "local_mtime_ns": 1797517663069020900, "local_size": 59355, "vram_gb": 71.7}, {"name": "comfy-V6", "models": "C:/Work/ComfyUI-cu130/ComfyUI/custom_nodes/ComfyUI-RoundAbout/models.yaml", "models_mtime_ns": 1798428324129471300, "models_size": 42763, "local": "C:/Work/ComfyUI-cu130/ComfyUI/custom_nodes/ComfyUI-RoundAbout\\models.local.yaml", "local_mtime_ns": 1797517663069020900, "local_size": 59355, "vram_gb": 71.7}], "declared_paths": [{"name": "comfy-A", "models": "C:/Work/ComfyUI-cu130/ComfyUI/custom_nodes/ComfyUI-RoundAbout/models.yaml", "models_sha256": "725ab5b35269a21c7ce9d20cb833c5d8fc6a2aa992a54f65d5e239f0fa70ca62", "local": "C:/Work/ComfyUI-cu130/ComfyUI/custom_nodes/ComfyUI-RoundAbout\\models.local.yaml", "local_sha256": "044243b6b3970c09500c52abc308c7c0d1f06b430f62dea6d593a6f7a90b0e59", "vram_gb": 24.0}, {"name": "comfy-B", "models": "C:/Work/ComfyUI-cu130/ComfyUI/custom_nodes/ComfyUI-RoundAbout/models.yaml", "models_sha256": "725ab5b35269a21c7ce9d20cb833c5d8fc6a2aa992a54f65d5e239f0fa70ca62", "local": "C:/Work/ComfyUI-cu130/ComfyUI/custom_nodes/ComfyUI-RoundAbout\\models.local.yaml", "local_sha256": "044243b6b3970c09500c52abc308c7c0d1f06b430f62dea6d593a6f7a90b0e59", "vram_gb": 71.7}, {"name": "comfy-V6", "models": "C:/Work/ComfyUI-cu130/ComfyUI/custom_nodes/ComfyUI-RoundAbout/models.yaml", "models_sha256": "725ab5b35269a21c7ce9d20cb833c5d8fc6a2aa992a54f65d5e239f0fa70ca62", "local": "C:/Work/ComfyUI-cu130/ComfyUI/custom_nodes/ComfyUI-RoundAbout\\models.local.yaml", "local_sha256": "044243b6b3970c09500c52abc308c7c0d1f06b430f62dea6d593a6f7a90b0e59", "vram_gb": 71.7}], "single_source_file": true, "current_registry_sha256": "725ab5b35269a21c7ce9d20cb833c5d8fc6a2aa992a54f65d5e239f0fa70ca62", "effective_semantic_sha256": "040e72da959a38f61e66bed4a410e4f2f9c8883358b27a8d5a40aafa80b6d58b", "effective_from": "file", "entry_count": 43, "per_instance_entry_count": {"comfy-A": 43, "comfy-B": 43, "comfy-V6": 43}, "entry_names": ["ace-step-1.5-edit", "ace-step-1.5-ref2music", "ace-step-1.5-turbo", "ace-step-1.5-turbo-ref", "ace_step_1_m2m_editing", "ace_step_edit", "drama3-edit", "drama3-voice", "flux2-klein-image-edit-turbo", "flux3-klein", "h3c-flf2v", "h3c-i2v", "h3c-mref", "h3c-r2v", "h3c-t2i", "h3c-t2v", "indextts2-5-voice", "krea2-int8", "minimax-h3", "minimax-h3-edit", "minimax-h3-edit-sm120", "minimax-h3-edit-vpack", "minimax-h3-edit-vpack-sm89", "minimax-h3-lift", "minimax-h3-lift-edit", "minimax-h3-lift-edit-sm120", "minimax-h3-selflift", "minimax-h3-selflift-edit", "minimax-h3-selflift-edit-sm89", "minimax-music-3", "minimax_h3_i2v", "minimax_h3_mref", "minimax_h3_r2v", "minimax_h3_t2v", "p-h3-image", "qwen-image-2.1", "qwen-image-2.1-turbo", "qwen3-tts-voice-design", "utility-birefnet-remove-background", "utility-sam3-segment", "utility-seedvr2-upscale", "utility-seedvr2-upscale-video", "yue2-3b"], "rejection_count": 0, "entry_rejections": [], "content_hashes": {"weight_registry_sha256": "725ab5b35269a21c7ce9d20cb833c5d8fc6a2aa992a54f65d5e239f0fa70ca62", "workflow_registry_sha256": "b7173080df819a209891545bedde768ac6f31366ef1dd8797848d15531535815", "workflow_library_manifest_sha256": "fac2a766cdb181e894ccef1a996b0c551bc4bc8361acd23ad9957751b2d27820"}, "computed_at": 1798531857, "effective_by_s": 0}
```

判定（进程内 handler 逻辑层）：
- `load_state == "ok"`：**PASS**
- `rejection_count == 0` ∧ `entry_rejections == []`：**PASS**
- `current_registry_sha256 == 725ab5b35269a21c7ce9d20cb833c5d8fc6a2aa992a54f65d5e239f0fa70ca62`（与独立重算及上一证据件一致）：**PASS**
- `effective_semantic_sha256` 存在（`040e72da…b6d58b`）：**PASS**
- `entry_count == 43`、`effective_from == "file"`、`single_source_file == true`、三枚 music 在 `entry_names`：**PASS**
- 字段集 20 键，与 handler 定义 :7863–7879 逐键一致：**PASS**
- ⚠️ `registry_version` 为 null：`_SYNC_HIGHEST_VERSION` 为进程内单调守卫，重启复位（split_gateway.py:7306 注释）；本进程从未受理过 registry-sync，故为 None。此为预期进程内初始态，非缺陷；生产进程若亦未受理同步同样为 null（票面未列入达标判据，不记 FAIL，仅登记）。

边界说明：本节为**进程内 mock 直调 handler**，绕过了内核 key 闸（collector_proxy 层）——HTTP 腿是否真正放行仍未验证（见 §3 与上一证据件）。本节证明的是：新代码装载面 + handler 返回值逻辑在当前仓内文件态下全部达标。

## 3. keyauth / collector_proxy 合法测试路径核对（只读机制面，未读任何 key 值）

- 内核闸位置：collector_proxy.py `do_POST` :2905 `if path not in _AUTH_ALLOW and not _auth_ok(...) → 401`；`do_GET` :3329–3332 同形制加 probe 豁免腿。
- `_AUTH_ALLOW`（:1573–1575，代码钉死闭集）：`/capabilities`、`/v1/capabilities`、`/ext.json`、`/monitor*`、`/ext.js`、`/health`。**`/comfy/admin/registry-status` 不在内。**
- `_PROBE_ALLOW_ROUTES`（:1589–1590，GET-only + `probe_allow_ips` 精确 IPv4 白名单，`_probe_ip_ok` :1592–1607）：`/v1/status`、`/get_model_info`、`/metrics`、`/slots`、`/gateway/status`。**`/comfy/admin/registry-status` 不在内。** 现行 config.json `probe_allow_ips = ["192.168.31.230"]`（仅报键名与值，无凭据）。
- keyauth.py：`auth_ok` :371 / `auth_ok_decide` :384 / `key_ring` :233 / `load_direct_keys` :274 / `key_identity` :65——只从 `auth_key_files` / `direct_key_files` 读册，无环境变量、fixture key、`127.0.0.1` 豁免或 debug 开关（grep `environ|getenv|127\.0\.0\.1|exempt|bypass` 在 keyauth.py 无命中）。
- 测试豁免的合法路径仅存在于测试进程内：selftest_registry_hash_content_sync.py 用 `start_runtime(cfg={})` + `handle_request`（:204–224）走插件内 dispatch，**不经 collector_proxy 内核闸**；fixture key 为测试自造字面（本件不复述其值）。生产 HTTP 面无对应豁免。
- 结论：**对 `/comfy/admin/registry-status` 的 HTTP 调用无合法免 key 测试路径**。合法方式只有：持有效内核 key（`x-api-key` / `Authorization: Bearer`，keyauth.py:65/371 口径）+ `User-Agent: NASGateway/<ver>` + 来源 IP ∈ `sync_caller_ips`（现行仅 192.168.31.230）。

## 4. 逐项 PASS/FAIL 汇总

| # | 判据 | 结论 |
|---|---|---|
| 1 | registry_load state 非 None ∧ why None | **PASS** |
| 2 | last_rejections() 计数 0 ∧ 内容 [] | **PASS** |
| 3 | 三枚 music 在生效面条目名中 | **PASS**（条目在册；mode 值：仅 turbo-ref 仍 music，其余两枚被 models.local.yaml 覆写为 audio——已如实登记，口径待主理人确认） |
| 4 | handler（进程内 mock）load_state / rejection_count / entry_rejections / current_registry_sha256 / effective_semantic_sha256 达标 | **PASS**（全部命中，完整响应见 §2） |
| 5 | handler 字段集与票面一致 | **PASS**（20 键逐键一致；registry_version=null 属进程内初始态，已登记） |
| 6 | HTTP 腿合法免 key 测试路径 | **无**（§3：不在 _AUTH_ALLOW / _PROBE_ALLOW_ROUTES，keyauth 无豁免机制） |
| 7 | HTTP 腿真实放行（内核 key 闸 + UA∧IP） | **未验证**（承接上一证据件：401 阻塞，未取到真实 HTTP 响应） |

## 5. 下一步建议

1. 进程内逻辑已全部达标：新代码（registry_face 删 `_MODE_CLOSED`、declared_paths_ex/last_rejections、handler 字段集）在当前文件态下可产出达标响应。剩余唯一未验证面 = 生产 HTTP 链路（内核 key 闸）。
2. 建议由持凭席位在 192.168.31.230 上带真实 key + NASGateway UA 打一次真实 GET，对照本件 §2 响应（load_state/entry_count/current_registry_sha256/effective_semantic_sha256 应与进程内读数同拍一致；registry_version 视该进程是否受理过同步而定）。
3. mode 判据口径请主理人确认：若 A 侧 #12 宣称「三枚 mode: music 在生效面」，需先裁定 models.local.yaml 的 audio 覆写是否预期（基表三枚均为 music）。
