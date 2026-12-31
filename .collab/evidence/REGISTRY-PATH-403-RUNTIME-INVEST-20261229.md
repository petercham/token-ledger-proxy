# REGISTRY-PATH-403-RUNTIME-INVEST-20261229 · A 侧 403 `registry_path_unset` 运行态只读排查报告

- 排查席：issue403-runtime-invest（只读运行态排查席 / software-team-engineer）
- 查收时点：2026-12-29T05:46:24Z（2026-12-29 13:46:24 +0800）起；落盘时点见 §10 自证
- 工作仓：`C:/Work/Projects/token-ledger-proxy`，HEAD `9f562992db280af9b331d96dcdfc6cc6710657e2`
- 上游查收报告：`.collab/inbox/ISSUE-REPLY-403-INTAKE-20261229.md`（41972 B，查收时点 2026-12-29T05:43:51Z）
- 纪律与写面：全程只读。零改任何代码/配置/日志、零重启或杀任何进程、零向 8080/8787/1101/2001/3001 发任何 HTTP 请求、零 git 写操作、零写 GitHub。唯一写入文件＝本报告。
- 证据标注约定：**【直证】**＝本次现读直接取得（进程内存/文件系统/控制台缓冲/代码行）；**【推断】**＝由直证按代码逻辑或时间戳推得，未在目标时刻直读捕获；**【不可得】**＝本席权限/留痕所限无法取得。

---

## 一、核心判定（先给结论）

1. **申报段已现效、且装载无缺位**：8080（PID `85248`，启动于 2026-12-29 04:57:42 +0800＝2026-12-28T20:57:42Z）进程环境块中 `GATEWAY_DECLARATION` **不存在**（直读 66 条环境变量，零命中）【直证】，故 `plugin_declaration.py:25-26` 取缺省路径 `C:\Work\Projects\token-ledger-proxy\gateway\plugins\comfy_split\plugin_declaration.json`（6936 B，mtime 2026-12-25 21:31:55 +0800，sha256 `b7a677ec074638914c1b2031270dbacfbffc67224548e8ddfe63e5df64207d0e`）。8080 现役控制台直证启动行 `[gateway] plugin declaration degraded C:\Work\Projects\token-ledger-proxy\gateway\plugins\comfy_split\plugin_declaration.json: ... -- last-good kept, 现腿照跑`——申报件按此精确路径装载【直证】；`declared_paths()` 每次守卫换代直开同一文件【直证】。
2. **403 真因不是「申报段未装载」，也不是「实例名映射不位」，而是 `models.yaml` 形状拒**：`C:/Work/ComfyUI-cu130/ComfyUI/custom_nodes/ComfyUI-Roundabout/models.yaml` 存在（42763 B，mtime 2026-12-28 11:25:24 +0800），YAML 可正常 `safe_load`，但含 `mode: music` 条目，超出 `registry_face.py:76` `_MODE_CLOSED = ("image", "video", "audio")`；`registry_face.py:136-156` `_entry_shape_bad` 在 `ace-step-1.5-turbo-ref`（models.yaml:898-901）处抛 `ValueError`，`registry_load()`（:270-271）返回 `state=None, why="shape/parse rejected: entry \`ace-step-1.5-turbo-ref\` mode 'music' outside ['image', 'video', 'audio']"`【直证（本席同环境独立复算＋8080 现役控制台同字面行）】。
3. **A 侧所见 `registry_path_unset` 是硬编码掩盖真实 `fwhy` 的扁平 403**：`split_gateway.py:788-791` 已取 `face, fwhy = _registry_weight_face()`，但 `face is None` 分支硬编码 `{"error": "registry_path_unset", "unlock_ref": "registry_path_declare"}`，`fwhy` 未透传【直证】。故 403 字面上「申报段缺位」与实际「models.yaml 形状拒」不一致；8080 控制台的 `[gateway] intake refused ... (registry_path_unset: )` 同样只打 error 名、不打 fwhy【直证】。
4. **时点对位**：`models.yaml` 的 `mode: music` 条目在 Roundabout 仓 HEAD `bcc79aa227d8a0313d72d8bb12ffa3163931fe5a`（提交时间 2026-12-24 20:01:22 +0800）即已存在【直证】，文件 mtime 2026-12-28 11:25:24 +0800 早于 A 侧两发（本地 01:30:23、13:10:09）与两次 8080 启动（12-28 17:31:21、12-29 04:57:42）【直证】，因此两发时 `registry_load()` 均处于 shape/parse rejected 态【推断（R2 当刻控制台已滚新不可直读，由未变文件＋相同代码推得；本发当刻有控制台直证）】。
5. **实例名映射存在词汇分叉，但不构成 403 原因**：申报键 `comfy-A/B/V6` 与运行态宿主名 `D/T/V` 按端口一一对应（1101/2001/3001），另在 `plugin_declaration.py:737/748-760` 的漂移校验中表现为「申报六键与现腿合成分不咬合」【直证】；而准入闸 `_registry_gate` 不按实例名取段，而是对三实例权重集取并集（`split_gateway.py:753`），故映射分叉不导致 `face is None`【直证】。本发 403 在入队前返回，实际未落到任何实例【直证】。

---

## 二、本机身份与 8080 进程现读

### 2.1 本机 IPv4【直证】

`ipconfig` 现读：无线局域网适配器 WLAN 的 IPv4 地址＝`192.168.31.148`，掩码 `255.255.255.0`，默认网关 `192.168.31.1`。与 A 帖 §2.4 调用目标 `http://192.168.31.148:8080` 一致。

### 2.2 端口 LISTENING 与进程【直证】

`netstat -ano` 现读：

| 端口 | 地址 | 状态 | PID |
|---|---|---|---|
| 8080 | `0.0.0.0:8080` | LISTENING | `85248` |
| 8787 | `0.0.0.0:8787` | LISTENING | `61004`（Basalt serve，LLM 原生端） |
| 1101 | `127.0.0.1:1101` | LISTENING | `81472` |
| 2001 | `127.0.0.1:2001` | LISTENING | `100324` |
| 3001 | `127.0.0.1:3001` | LISTENING | `89284` |

`Get-CimInstance Win32_Process` 现读 PID `85248`：

- Name：`python.exe`；ExecutablePath：`C:\ProgramData\anaconda3\python.exe`
- CreationDate：`12/29/2026 04:57:42`（本地 +0800＝`2026-12-28T20:57:42Z`）
- CommandLine：`"C:\ProgramData\anaconda3\python.exe"  gateway\collector_proxy.py --config "C:\Work\Projects\token-ledger-proxy\config.json"`
- ParentProcessId：`72248`；父进程：`cmd.exe /c C:\Work\Projects\token-ledger-proxy\start-proxy.bat --no-pause`，CreationDate `12/29/2026 04:57:42`
- `start-proxy.bat` 现读：不设 `GATEWAY_DECLARATION`；仅设 `PY` 后 `cd /d "%~dp0"` 并执行 `"%PY%" gateway\collector_proxy.py --config "%~dp0config.json"`。
- 插件装载链：`gateway/plugin_bootstrap.py:175-186` 在同进程内 `import plugins.comfy_split.plugin_declaration` 与 `import plugins.comfy_split.split_gateway as _plugin_runtime`，随后 `start_runtime(...)`；`split_gateway.py:7892-7894` 打印 `[gateway] runtime in-process: no TCPSite, zero listener ...`。故 split_gateway / registry_face / plugin_declaration 与 403 均发生在 **PID 85248（8080）进程内**。

### 2.3 进程环境变量 `GATEWAY_DECLARATION`【直证，非推断】

以 `OpenProcess(PROCESS_QUERY_INFORMATION|PROCESS_VM_READ)`＋`NtQueryInformationProcess(ProcessBasicInformation)`＋`ReadProcessMemory` 只读解析 PEB→RTL_USER_PROCESS_PARAMETERS→Environment（UTF-16LE）块：

- 读出环境变量 **66 条**，含 `COMFY_ROOT=C:/Work/ComfyUI-cu130/ComfyUI`、`GATEWAY_PROFILE=C:/Work/Projects/token-ledger-proxy/data/gateway_profile.json`、`GATEWAY_WORK=C:/Work/Projects/token-ledger-proxy/.work/comfy-split-leg`。
- **`GATEWAY_DECLARATION` 零命中【直证】**；大小写含 `DECLAR` 的变量零命中。
- 依 `plugin_declaration.py:25-26`：`DECLARATION_PATH = os.environ.get("GATEWAY_DECLARATION", os.path.join(HERE, "plugin_declaration.json"))`，其中 `HERE = gateway/plugins/comfy_split`。故现效申报文件路径＝`C:\Work\Projects\token-ledger-proxy\gateway\plugins\comfy_split\plugin_declaration.json`【直证（进程环境读）＋代码缺省路径（直证），二者合成的路径解析结论标推断】。
- 交叉印证【直证】：本席独立子进程（同样未设 `GATEWAY_DECLARATION`）导入 `plugin_declaration` 实算 `DECLARATION_PATH = C:\Work\Projects\token-ledger-proxy\gateway\plugins\comfy_split\plugin_declaration.json`，`exists=True, size=6936`；8080 现役控制台启动行逐字打印该路径。

---

## 三、现效 declaration 文件现读摘录

### 3.1 文件指纹【直证】

| 项 | 值 |
|---|---|
| 路径 | `gateway/plugins/comfy_split/plugin_declaration.json`（仓库相对）＝`C:\Work\Projects\token-ledger-proxy\gateway\plugins\comfy_split\plugin_declaration.json` |
| 字节数 | `6936` |
| mtime | `2026-12-25 21:31:55.362552000 +0800`（`2026-12-25T13:31:55Z`） |
| sha256 | `b7a677ec074638914c1b2031270dbacfbffc67224548e8ddfe63e5df64207d0e` |
| 对照本机磁盘同路径 | **同一文件**（`ls -la` / `stat` / `sha256sum` 均指向该唯一件；仓库内无第二份生效 declaration） |

### 3.2 `registry_paths` 段（:165–183）逐行原样摘录【直证】

```json
   165	  "registry_paths": {
   166	    "instances": [
   167	      {
   168	        "name": "comfy-A",
   169	        "models": "C:/Work/ComfyUI-cu130/ComfyUI/custom_nodes/ComfyUI-Roundabout/models.yaml",
   170	        "vram_gb": 24.0
   171	      },
   172	      {
   173	        "name": "comfy-B",
   174	        "models": "C:/Work/ComfyUI-cu130/ComfyUI/custom_nodes/ComfyUI-Roundabout/models.yaml",
   175	        "vram_gb": 71.7
   176	      },
   177	      {
   178	        "name": "comfy-V6",
   179	        "models": "C:/Work/ComfyUI-cu130/ComfyUI/custom_nodes/ComfyUI-Roundabout/models.yaml",
   180	        "vram_gb": 71.7
   181	      }
   182	    ]
   183	  },
```

三实例 `models` 值**逐字同一**：`C:/Work/ComfyUI-cu130/ComfyUI/custom_nodes/ComfyUI-Roundabout/models.yaml`，与 C 侧 #12 回帖 `8155868469` §三所报路径逐字一致【直证】。

### 3.3 同文件其它关键段【直证】

- `split_switch.value = true`（:136-138）→ `_split_switch_face()`（`split_gateway.py:7168-7200`）为真，`_weights_gate()`（:729-731）进入 `_registry_gate()`。
- `guard_entries` 三行（port 1101/2001/3001，name `comfy-A`/`comfy-B`/`comfy-V6`，enabled 1），`launch_flags_mirror` 三键同为 `comfy-A`/`comfy-B`/`comfy-V6`。
- `declared_paths()`（`registry_face.py:85-130`）实算【直证】：`why=None`，返回三条 `{"name": "comfy-A"|"comfy-B"|"comfy-V6", "models": "C:/Work/.../models.yaml", "local": "C:/Work/...\\models.local.yaml", "vram_gb": 24.0|71.7|71.7}`。`local` 三枚均非空（同目录 `models.local.yaml` 存在，自动并入）。
- 「plugin declaration degraded（六键不咬合、last-good kept）」仅出在 `plugin_declaration.py:702-745` `check_guard_face` 的 watch 合成分漂移校验（:737），属 F-4 降格不阻塞；`declared_paths()` 直开 `DECLARATION_PATH` 读 JSON，不消费该漂移缓存【直证】，故不影响申报段生效。

---

## 四、三实例 models.yaml 存在性与形状（逐实例）

三实例申报 `models` 路径为同一本机文件，故逐枚检查结果相同【直证】：

| 申报实例名 | models 路径 | 文件存在 | 字节 | mtime | sha256 | YAML 解析 | 形状（registry_face.py:205-281） |
|---|---|---|---|---|---|---|---|
| `comfy-A` | `C:/Work/ComfyUI-cu130/ComfyUI/custom_nodes/ComfyUI-Roundabout/models.yaml` | 是 | 42763 | 2026-12-28 11:25:24.129471300 +0800 | `725ab5b35269a21c7ce9d20cb833c5d8fc6a2aa992a54f65d5e239f0fa70ca62` | `yaml.safe_load` 成功（顶层 dict，15 枚 models） | **拒**：`shape/parse rejected: entry \`ace-step-1.5-turbo-ref\` mode 'music' outside ['image', 'video', 'audio']` |
| `comfy-B` | 同上 | 是 | 42763 | 同上 | 同上 | 同上 | 同上 |
| `comfy-V6` | 同上 | 是 | 42763 | 同上 | 同上 | 同上 | 同上 |

- 自动并入的 `models.local.yaml`（`registry_face.py:124-127`、`:246-252`）：`59355 B`，mtime `2026-12-17 22:27:43.069020900 +0800`，sha256 `044243b6b3970c09500c52abc308c7c0d1f06b430f62dea6d593a6f7a90b0e59`，YAML 可解析；合并后总条目 **43**，形状拒条目恰 **1** 枚：`ace-step-1.5-turbo-ref`（models.yaml:898-901，workflow `audio_ace_step_music_ref.json`）。【直证】
- 形状闭集锚：`registry_face.py:76` `_MODE_CLOSED = ("image", "video", "audio")`；`:142-144` 对 `mode` 做闭集校验；`:136-156` 其余校验（workflow 非空、字段类型、aliases、capabilities）通过。
- 潜在连坐【直证（静态枚举）】：models.yaml 另有两枚 `mode: music` 条目——`ace-step-1.5-turbo`（:797-801，workflow `audio_ace_step_music.json`）与 `yue2-3b`（:986-990，workflow `audio_yue2_text2music.json`）。`registry_load()` 在首枚坏条目即 raise 中断，故即使仅修 `ace-step-1.5-turbo-ref`，另两枚仍会触发同一形状拒。
- 版本溯源【直证】：Roundabout 仓 HEAD `bcc79aa227d8a0313d72d8bb12ffa3163931fe5a`（`models.yaml` 末次提交 `bcc79aa 2026-12-24 20:01:22 +0800 update`）中 `ace-step-1.5-turbo-ref` 的 `mode: music` 已在册（HEAD:878）；工作区未提交差异仅新增 `utility-seedvr2-upscale-video`（`mode: video`，+23 行），非拒因。
- `registry_load()` 实算【直证（独立子进程，与 8080 同 env/同文件）】：`guard` 含三实例 `(mtime_ns, size)`，`state=None`，`why="shape/parse rejected: entry \`ace-step-1.5-turbo-ref\` mode 'music' outside ['image', 'video', 'audio']"`，并打印 `[gateway] registry face rejected: ...`（print-once，:275-279）。

---

## 五、装载与拒发日志、与两发时点对位

### 5.1 磁盘日志与控制台落位说明

- `data/ledger-service.log`（46769 B，mtime `2026-12-29 04:57:43`）仅记 watchdog 的服务启动行，**无** `[gateway] registry ...` 归因行【直证】。
- `logs/ledger-watchdog.log`（2333765 B，mtime `2026-12-29 13:48:47`）与 `data/` 下 `rejects-*`/`gate-events-*` 均无 `registry face` 字样【直证】。
- 原因【直证（代码）】：`gateway/ledger_watchdog.py:722-727` 对 windowed 8080 使用 `CREATE_NEW_CONSOLE` 且不重定向 std，`start-proxy.bat` 无重定向；故 `[gateway] registry face rejected`、`[gateway] intake refused` 等 print-once / 拒发行只落在 8080 标题控制台窗口，不落磁盘日志。
- 本席以 `FreeConsole`＋`AttachConsole(85248)`＋`CreateFileW("CONOUT$", GENERIC_READ, ...)`＋`ReadConsoleOutputCharacterW` **只读**取得该控制台屏幕缓冲（120×30，29 行非空，无时间戳）【直证】。

### 5.2 现役 8080（PID 85248）控制台逐字摘录【直证】

```text
[gateway] plugin declaration degraded C:\Work\Projects\token-ledger-proxy\gateway\plugins\comfy_split\plugin_declaration.json: 条目 comfy-A 申报六键与现腿合成分不咬合; 条目 comfy-B 申报六键与现腿合成分不咬合; 条目 comfy-V6 申报六键与现腿合成分不咬合 -- last-good kept, 现腿照跑（F-4 降格不阻塞）
[gateway] runtime in-process: no TCPSite, zero listener (virtual door face = kernel gate registry table; bind face 127.0.0.1 -> D=http://127.0.0.1:1101 T=http://127.0.0.1:2001 V=http://127.0.0.1:3001)
[plugin-bootstrap] plugin runtime loaded in-process (kind=handler door face armed, standalone process form retired)
[gate-registry] gate 'comfy-split-gateway' registered: kind=handler prefixes=['/comfy', '/facade/status'] (closed until the alive probe says otherwise)
[proxy] unified gateway on 0.0.0.0:8080  native -> http://127.0.0.1:8787  |  gate comfy-split-gateway [/comfy,/facade/status]  records in C:\Work\Projects\token-ledger-proxy\data
[gate-registry] gate 'comfy-split-gateway' opened (the in-process runtime answered the alive probe) — one line per flip
[gateway] registry face rejected: shape/parse rejected: entry `ace-step-1.5-turbo-ref` mode 'music' outside ['image', 'video', 'audio']
[gateway] intake refused 0a3d268f11b24d6d8625a7c533d189e7 (registry_path_unset: )
...
[gateway] intake refused 1ca498dd4b674020b2c93b7ef2818309 (registry_path_unset: )
```

关键事实：
- 控制台**存在**申报件装载痕迹（精确路径），且**存在** `[gateway] registry face rejected: shape/parse rejected: ...`——这是 `fwhy` 的真实归因行【直证】。
- 控制台**无** `[gateway] registry face unset: declared registry_paths section absent`（`registry_face.py:220`）与 `[gateway] registry weight face degraded`（`split_gateway.py:770`），排除「申报段缺位」与「权重面空集」【直证】。
- 两行 `intake refused ... (registry_path_unset: )` 括号内冒号后为空（无 weights 列出），与 `split_gateway.py:5183-5185` 打法一致，对应扁平 403 体【直证】。

### 5.3 与两发时点对位【直证＋推断】

`data/ledger-service.log` 现读启动行：`[2026-12-28 17:31:21] ... pid=80332`（上一代 8080）、`[2026-12-29 04:57:43] ... pid=85248`（现役）。

`data/requests-2026-12-29.jsonl` 现读 `status=403` 全量仅 3 行（均 `POST /comfy/prompt`、`fp=2818a2b4`、`ip=192.168.31.230`、`plugin_id=comfy-split-gateway`、`gate_kind=handler`）：

| 本地时点 | 行号 | seq | 对应 8080 PID | 与 A 侧时点对位 |
|---|---|---|---|---|
| `2026-12-29 01:30:21` | 4419 | 932324 | `80332`（12-28 17:31:21 起） | R2 驱动钟 `2026-12-28T17:30:23Z`＝本地 `01:30:23`，差 2s；task `t-c49bf0baca3b5f03`【直证对位】 |
| `2026-12-29 05:06:42` | 15623 | 943528 | `85248`（04:57:42 起） | A 侧两发之间的另一次同形 403（本席不对 A 侧台账作归属裁断）【直证存在】 |
| `2026-12-29 13:10:06` | 60407 | 988312 | `85248` | 本发驱动钟 `2026-12-29T05:10:09Z`＝本地 `13:10:09`，差 3s；task `t-59bf5363bfa5a8dc`【直证对位】 |

- 现役 PID 85248 启动（04:57:42）之后，`requests` 恰有 2 条 `/comfy/prompt` 403（05:06:42、13:10:06），控制台恰有 2 行 `intake refused`（`0a3d268f...`、`1ca498dd...`）【直证】；两行按时间顺序与两条 403 一一对应属【推断（控制台无时间戳，但行数与时窗精确吻合）】。最后一行 `1ca498dd...` 对应本发 13:10:06 403【推断（同序）】。
- R2 当时 PID 80332 的控制台已随进程退出滚新，其 `registry face rejected` 行不可直读【不可得】，但 `plugin_declaration.json`（12-25 21:31:55）、`models.yaml`（12-28 11:25:24）与代码（`registry_face.py` mtime 12-24 12:52、`split_gateway.py` mtime 12-26 16:20）均早于 PID 80332 启动（12-28 17:31:21）与 R2 发射（12-29 01:30:23），故同一形状拒在 R2 时成立【推断】。

---

## 六、实例名映射落点与对照表（重点）

### 6.1 两套命名与端口对位【直证】

- 申报面（`plugin_declaration.json`）：`registry_paths.instances` 与 `guard_entries`、`launch_flags_mirror` 均使用 `comfy-A` / `comfy-B` / `comfy-V6`。
- 运行态宿主面（`data/gateway_profile.json` `hosts`；`split_gateway.py:142-144`、`:276-279`；8080 控制台 `bind face 127.0.0.1 -> D=... T=... V=...`）：`D` / `T` / `V`。

| 申报键 | 申报 port | 运行态宿主名 | 运行态 URL | 申报 launch / watch script 对位 | 申报 vram_gb | 运行态进程现读 |
|---|---|---|---|---|---|---|
| `comfy-A` | 1101 | `D` | `http://127.0.0.1:1101` | `start_comfyui.bat`；launch flags `--preview-method auto --cuda-malloc --use-ck-attention` | 24.0 | PID `81472`，`--use-ck-attention`【直证】 |
| `comfy-B` | 2001 | `T` | `http://127.0.0.1:2001` | `start_comfyui_tv.bat`；申报 flags 含 `--vram-headroom 2` | 71.7 | PID `100324`，现命令行 `--vram-headroom 12`（profile launch 行仍为 2）【直证】 |
| `comfy-V6` | 3001 | `V` | `http://127.0.0.1:3001` | `start_comfyui_vae.bat`；申报 flags 含 `--highvram` | 71.7 | PID `89284`，`--highvram --vram-headroom 12`【直证】 |

- 命名漂移锚：`plugin_declaration.py:748-760` `_compose_watch_row` 用 `"name": "comfy-%s" % h.get("name")` 生成 `comfy-D`/`comfy-T`/`comfy-V`，与 `guard_entries` 的 `comfy-A`/`comfy-B`/`comfy-V6` 不咬合，触发 `plugin_declaration.py:737` 告警与控制台 `[gateway] plugin declaration degraded ... -- last-good kept`【直证】。此项仅影响 watch 六键漂移归因，**不影响 `registry_paths` 读腿**（见 §3.3）。

### 6.2 准入闸到底取哪个实例的申报段【直证】

- `split_gateway.py:5181` `h_prompt` → `:731 _registry_gate` → `:788 _registry_weight_face()` → `:747 _registry_face.registry_load()`。
- `_registry_weight_face()`（`:736-771`）在 `:753-765` 遍历 `for inst in state["instances"].values():`，对三实例权重集**取并集**构造 `face`，**不按实例名索引、不选 D/T/V**。因此 `_registry_gate`（785-800）判定与「A 侧提交落到 comfy-A/B/V6 哪一枚」无关；三实例申报同一 `models.yaml`，任一实例形状拒即整面 `face is None`【直证】。
- `registry_face.resolve_entry(name)`（`:290-305`）仅用于查询面/注册名解析（`split_gateway.py:803-811 _registry_entry_or_none`、`:814-830 _registry_rows`），按 `state["instances"]` 插入顺序**首见胜出**；若装载成功，三实例同表时首见实例为 `comfy-A`【推断（因当前 `state=None` 无法在现役进程实际命中）】。
- A 侧提交的实际执行落点在准入通过后才由 `split_rules.classify(graph)`（`:5176`）与 `_aux_pick(seg, preferred, sm)`（`:2229-2251`）按 `_HOSTS`（`D/T/V`）选取；**本发在 `:5181-5191` 即返回 403，未入队、未调 `_submit`、未落到任何实例**【直证】。

---

## 七、`fwhy` 未透传事实与 `face is None` 全来源

### 7.1 未透传【直证（代码逐行）】

`split_gateway.py:788-791`：

```python
   788	    face, fwhy = _registry_weight_face()
   789	    if face is None:
   790	        return 403, {"error": "registry_path_unset",
   791	                     "unlock_ref": "registry_path_declare"}
```

`fwhy` 在 `:788` 取得后在 `:789-791` 分支中**完全未使用**；`:5183-5185` `intake refused` 打印也仅取 `rej[1].get("error")` 与 `weights`（后者不存在故空），同样不含 `fwhy`。真实 `fwhy` 仅由 `registry_face.py:220`（`registry face unset`）与 `:278`（`registry face rejected`）print-once 单独落到控制台【直证】。

### 7.2 `face is None` 的全部可能来源（即 403 字面歧义集合）【直证（代码枚举）】

`_registry_weight_face()` 仅当 `_registry_face.registry_load()` 的 `state is None` 时返回 `(None, why or "registry_path_unset")`（`split_gateway.py:747-749`）。`state is None` 的来源闭集：

| # | 来源 | `why` 值 | 代码锚 | 本次是否命中 |
|---|---|---|---|---|
| 1 | 申报件读败 / `registry_paths` 非 dict / `instances` 非 list / 合法条目剔后为空 | `"registry_path_unset"` | `registry_face.py:102,105,108,129` → `:214-224`（打印 `[gateway] registry face unset`） | **否**（`declared_paths()` 实算 why=None，控制台无该行） |
| 2 | 全部实例的 `models.yaml` 均 `FileNotFoundError`，无 last-good | `"absent"` | `registry_face.py:238-240,266-267` | **否**（文件存在，42763 B） |
| 3 | 无任何实例成功装载且非 absent（空 models 等） | `"shape rejected: no models defined"` | `registry_face.py:268-269` | **否** |
| 4 | YAML 解析/读取异常、顶层非 mapping、local 非 mapping、条目形状违闭集 | `"shape/parse rejected: ..."` | `registry_face.py:241-258,270-271` → `:275-279`（打印 `[gateway] registry face rejected`） | **是**（`ace-step-1.5-turbo-ref` `mode: music` 越闭集） |

注：`registry_face.py:272-274` 若有 last-good 则 `state` 保旧不为 None，不会触发本 403；`split_gateway.py:766-770` 若 `state` 可用但提权重集为空，返回 `(set(), wwhy)` 而非 `None`，落入 `not_in_registry` 分支而非 `registry_path_unset`【直证】。

---

## 八、A 侧三问逐项给值草案（事实面，非回帖）

| A 侧问项 | 可答值 | 直证/推断 |
|---|---|---|
| **三问① 申报段生效时点**：是否已随换码装载现效？装载完成时点为何？发射时是否已现效？若未装载给排期 | **已装载现效，无「未装载排期」**。现役 8080 PID `85248` 启动＝`2026-12-29 04:57:42 +0800`（`2026-12-28T20:57:42Z`），`plugin_bootstrap.py:175-186` 同进程装载申报件，控制台启动行逐字打印 `C:\Work\Projects\token-ledger-proxy\gateway\plugins\comfy_split\plugin_declaration.json`；申报文件 mtime `2026-12-25 21:31:55 +0800`，早于两次 8080 启动（12-28 17:31:21、12-29 04:57:42）与两发。本发发射 `2026-12-29T05:10:09Z`（本地 13:10:09）时申报段**已现效**（R2 发射 12-28T17:30:23Z 时亦已现效）。`declared_paths()` 按守卫换代直读同一文件，无需另排装载。真正未满足的不是申报段装载，而是 `models.yaml` 形状校验。 | 进程时点/控制台行/文件 mtime/代码＝【直证】；R2 当刻同构＝【推断】 |
| **三问② 运行态现读申报段＋加载日志**：三行摘录、装载痕迹、现读与运行态是否一致、本发时是否为所报路径 | 现读三行逐字：`comfy-A`/`comfy-B`/`comfy-V6` 的 `models` 均为 `C:/Work/ComfyUI-cu130/ComfyUI/custom_nodes/ComfyUI-Roundabout/models.yaml`（§3.2 原样摘录），`vram_gb` 分别 24.0/71.7/71.7。装载痕迹＝8080 控制台 `[gateway] plugin declaration degraded C:\Work\Projects\token-ledger-proxy\gateway\plugins\comfy_split\plugin_declaration.json: ... -- last-good kept` ＋ `declared_paths()` 实算返回三条该路径（`local` 层 `models.local.yaml` 自动并入）。进程环境 **`GATEWAY_DECLARATION` 不存在**（直读 66 条环境变量零命中），故运行态按 `plugin_declaration.py:25-26` 缺省即本机磁盘该同一文件（sha256 `b7a677ec...`），**现读＝运行态实际加载**。本发时运行态读到的申报段值**就是** `C:/Work/ComfyUI-cu130/ComfyUI/custom_nodes/ComfyUI-Roundabout/models.yaml`。但同刻 `registry_load()` 因该文件 `ace-step-1.5-turbo-ref` 的 `mode: music` 越闭集而 `state=None`，控制台实有 `[gateway] registry face rejected: shape/parse rejected: ...`；控制台**无** `[gateway] registry face unset`。 | 环境直读/文件指纹/控制台行/实算＝【直证】；「现读＝运行态加载」＝【直证（缺省路径单源＋控制台路径逐字一致）】 |
| **三问③ 实例名映射落点**：实际落到哪个实例名？申报键与实例名是否一致？准入闸取哪个实例的申报段？ | **本发 403 未落到任何实例**：拒发点 `split_gateway.py:5181-5191` 在入队/执行落点之前，请求零宿主提交【直证】。词汇对照：申报键 `comfy-A`/`comfy-B`/`comfy-V6` 按 port 1101/2001/3001 对应运行态宿主 `D`/`T`/`V`（§6.1 对照表），名称字面不同但端口与启动脚本一一对应；`plugin_declaration.py:737` 的「六键不咬合」漂移源于 `_compose_watch_row` 生成 `comfy-D/T/V`，属 watch 归因降格（last-good kept），不影响 `registry_paths`【直证】。准入闸**不按单一实例名取申报段**：`_registry_weight_face` 遍历三实例 `state["instances"].values()` 取权重并集（`split_gateway.py:753-765`），三实例申报同一 `models.yaml`，故任一实例的形状拒使整面 `face=None`【直证】。若问装载成功后的注册名解析落点，`resolve_entry` 首见胜出＝`comfy-A`【推断】。**结论：非装载缺失、非实例名映射不位；为 `models.yaml` 形状拒＋`fwhy` 未透传。** | 端口对照/拒发时序/并集逻辑＝【直证】；装载成功后首见实例＝【推断】 |

---

## 九、不可得项清单

1. **R2（12-28T17:30:23Z）当刻 8080 控制台原行**：上一代 PID `80332` 已退出、控制台滚新，`registry face rejected` 行不可直读【不可得】；由未变文件 mtime＋相同代码推得同构【推断】。
2. **控制台归因行自带时间戳**：8080 控制台 print 无时间前缀且窗口缓冲仅 120×30，两行 `intake refused` 与 `requests` 两行 403 的逐行 ext↔seq 精确绑定属同数同序推断【不可得（时间戳）／推断（绑定）】。
3. **A 侧 NAS 机运行态与 A 侧自身台账**：本席不代 A 侧访问其 NAS 路径、不改 A/B 码面；A 侧 `task_id` 与 C 侧 `prompt_ext` 的逐笔关联仅靠时点对位，未取得 A 侧回执原文映射表【不可得】。
4. **本发 403 之外的进一步复验/消除判据**：本席严禁向 8080 发任何 HTTP 请求，未做任何同形复验，未验证修复后受理是否消除 403【不可得／不属于本票】。
5. **声明漂移的 watch 六键差异明细**：控制台仅给「申报六键与现腿合成分不咬合」，未逐键列差异；本席仅从 `_compose_watch_row` 与 `guard_entries` 对出命名 `comfy-D/T/V` vs `comfy-A/B/V6` 与 T 段 `--vram-headroom` 2 vs 12 两处可见差异，其余键逐项比对未全枚举【部分不可得】。

---

## 十、自证与纪律核验

- 全程只读：仅写入本报告文件；零代码/配置/日志改动，零进程重启/终止，零 HTTP 请求至 8080/8787/1101/2001/3001，零 git 写操作（`git rev-parse` / `git status` / `git log` / `git show` / `git diff` 均只读），零 GitHub 写操作。
- 控制台读取使用 `AttachConsole`＋`CONOUT$` 只读句柄（`GENERIC_READ`），未向目标控制台写入任何字符。
- 零明文 key/token 输出；仅出现 fp8 `2818a2b4`（A 侧门面令牌指纹，沿查收报告口径）。
- 落盘后字节数／mtime／sha256 由回报消息给值。
