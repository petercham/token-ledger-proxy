# 编译期定案主张核实证据件

核实对象（主张）："ComfyUI 分段实例策略在环境探测完就编译好了，运行时网关只需要 /free 来配套保障"。

核实方式：只读现读（读文件 / grep / git ls-files）。未修改任何文件（本证据件除外）、未重启/杀进程、未提交请求。
工作区：`C:/Work/Projects/token-ledger-proxy`。

---

## 结论先行（分面判定）

| 面 | 判定 | 一句话 |
|---|---|---|
| 1 编译产物 `data/gateway_profile.json` | **部分属实** | 档案确载宿主/卡/启动 flag 面，但无"加载方式/分页/流式"策略字段；且**写侧未实现**，只读现成产物 |
| 2 宿主启动 flag | **属实** | 分页/分层策略以 `--vram-headroom` / `--highvram` 等启动 flag 静态定案，运行时无改法 |
| 3 分段策略面 | **部分属实** | 宿主映射来自 profile（热读），但切分推导来自代码内静态表、samecard/车道为运行时动态 |
| 4 运行时可控旋钮 | **部分属实** | 网关对宿主加载无分页/流式参数可传；但运行时职责不止 /free（还有准入拒发、提交时机、shrink、samecard 顺延） |

**总判定：主张方向成立、字面过强。** "加载策略编译期定案、运行时改不了"属实；"运行时只需要 /free"不属实——运行时还有 RAM 准入拒发与提交时序决策，/free 只是其中一枚动作。

---

## 一、编译产物：`data/gateway_profile.json`（全 466 行已读）

### 1.1 顶层结构（锚点：`data/gateway_profile.json:1-139`）

- `version: 1`、`built_at: "2026-12-15T01:42:01+0800"`、`fingerprint`（:2-4）——带构建戳与指纹，形制上是"编译产物"。
- `gpus`（:7-32）：两卡，`index` / `uuid` / `name` / `vram_mib` / `sm` / `speed_index` / `speed_bias` / `matmul_tflops` / `mem_gbps` / `attn_ms`。GPU0 = RTX PRO 5000 72GB, sm120, 73415 MiB；GPU1 = RTX 4090, sm89, 24564 MiB。
- `ram_total_gb: 63.1`（:33）、`comfyui_version: "0.44.2"`（:34）、`disk_read_gbps`（:35）、`ram_free_th: 10.0`（:36）。
- `hosts`（:37-107）：三行 D(1101) / T(2001) / V(3001)，每行 `name` / `url` / `services` / `listen` / `gpu_uuid` / **`launch`** / `watch`。launch 原文：
  - D（:46-51）：`--preview-method auto --cuda-malloc --use-ck-attention`——**无任何 vram flag**。
  - T（:68-75）：同上 + **`--vram-headroom 2`**。
  - V（:92-98）：同上 + **`--highvram`**。
  - `watch`（:52-58 等）：启动脚本路径 + `grace_s` + `args: ["--no-pause"]`。
- `layouts`（:108-134）：`day: [D, T]`；`surge: [D, {name: C, url 1001, services [D,T,V], launch … --highvram}]`（:125-131）。
- `surge_gate`（:135-138）：`gpu_name_hint: "PRO 5000"`、`vram_free_above_gb: 50.0`。
- `k_table: null`（:139）；`model_manifest`（:140-465）：52 枚模型 `name`/`dir`/`size`/`head1m` 清单。

### 1.2 有没有"加载方式/分页/流式"策略字段

**没有。** 全文字段闭集里不存在 `lowvram` / `normalvram` / `reserve_vram` / `page` / `stream` / `paging` / `load_mode` 之类键。唯一与加载策略沾边的载体是各宿主 `launch` 数组里的启动 flag（见 1.1）。换言之：分页/分层策略不是以"策略字段"落档，而是以"启动参数字符串"落档。

### 1.3 写侧：未实现，只读现成产物

- 全仓 `Glob **/probe_gateway*` = **无文件**；`git ls-files | grep -i probe_gateway` = **无**。
- `profile.py:13` 仍写"指纹/机型变化的人工换代通道＝重跑 probe_gateway.py"，`env.py:76` 报错文案也指向 `python probe_gateway.py --comfy-root …`——但该脚本不在本仓。
- 仓内 `gateway_profile` / `GATEWAY_PROFILE` 的全部命中均为**读侧**：
  - `gateway/plugins/comfy_split/env.py:24-25`：`PROFILE_PATH = os.environ.get("GATEWAY_PROFILE", os.path.join(REPO_ROOT, "data", "gateway_profile.json"))`（缺省路径真源）。
  - `gateway/plugins/comfy_split/profile.py:82-116`：`load_full()` 只 `json.load` + 环回/指纹校验，零写盘。
  - `gateway/plugins/comfy_split/split_gateway.py:216-275`：`_profile_refresh()` 只 stat + 读 + `_profile_apply()`（:178-186），只改内存 `_HOSTS/_URLS`。
  - `gateway/ledger_watchdog.py:815-816`：`split_profile_face()` 读 `GATEWAY_PROFILE` 或 `config` 旁 `data/gateway_profile.json`，只读面。
  - 其余命中均为 `tests/` 夹具注入与 `archive/` 旧配置备份。
- `.gitignore` 含 `data/`（:6）——产物本身未入版本库，与"现成产物只读"一致。

**面 1 判定：部分属实。** 档案结构与"编译产物"形制相符，但加载策略未以策略字段编译进档案（只镜像启动 flag），且本仓无写侧，"编译"发生在仓外、不可复核。

---

## 二、宿主启动 flag：静态定案，运行时改不了

### 2.1 `plugin_declaration.py` 的 `RUNTIME_ENV` 与宿主 flag 无关

`gateway/plugins/comfy_split/plugin_declaration.py:113-120`：

```python
RUNTIME_ENV = {
    "COMFY_ROOT": "C:/Work/ComfyUI-cu130/ComfyUI",
    "GATEWAY_WORK": "C:/Work/Projects/token-ledger-proxy/.work/comfy-split-leg",
    "GATEWAY_PROFILE": ("C:/Work/Projects/token-ledger-proxy/data/"
                        "gateway_profile.json"),
    "PYTHONUNBUFFERED": "1",
}
RUNTIME_ARGS = {"host": "127.0.0.1", "port": None, "role": "local-split"}
```

只注入网关自身进程环境（COMFY_ROOT / GATEWAY_WORK / GATEWAY_PROFILE / PYTHONUNBUFFERED），**不含任何 ComfyUI 宿主 flag**。宿主 flag 的唯一仓内出处是 `data/gateway_profile.json` 的 `launch` 数组（见 1.1：T `--vram-headroom 2`、V `--highvram`、D 无 vram flag）。

### 2.2 实际启动走 config → .bat，flag 在仓外脚本里

`config.json` 的 `guard_services`（现读）三枚 ComfyUI 相关条目只有 `comfy-1001`：`cmd: [cmd.exe /c C:\Work\ComfyUI-cu130\start_comfyui_pro5000_dit.bat --no-pause]`。看门狗 `gateway/ledger_watchdog.py:690-739`（`launch_guarded`）只按 `launch.cmd` 拉起脚本，**不拼装 ComfyUI 参数**。D/T/V 宿主的 `.bat`（profile `watch.script`：`start_comfyui.bat` / `start_comfyui_tv.bat` / `start_comfyui_vae.bat`）位于 `C:/Work/ComfyUI-cu130/`，**不在本仓**，flag 取值以仓外脚本为准；档案 `launch` 数组在本仓无任何消费代码（grep `launch` 于 `gateway/` 无读 `prof["launch"]` 的命中），属镜像/记录面。

### 2.3 flag 闭集核查

`gateway/` 内 `--lowvram` / `--normalvram` / `--reserve-vram` = **零命中**；`--highvram` / `--vram-headroom` 只出现在 `data/gateway_profile.json`。即：本仓代码里不存在任何运行时改 flag 的通道——flag 是进程启动参数，宿主起来之后无法经 HTTP 改加载模式（见面 4 的 HTTP 闭集）。

**面 2 判定：属实。** 分页/分层策略以启动 flag 静态定案，运行时不可改。附注：flag 真源在仓外 `.bat`，档案 `launch` 是否与之逐字一致未在本仓证实（见未证项）。

---

## 三、分段策略面：哪部分编译期定案、哪部分运行时动态

### 3.1 切分推导 = 代码内静态表（非 profile）

`gateway/plugins/comfy_split/split_rules.py:1128-1205` `derive(g)`：从图推导配方——`find_samplers` 找唯一采样器 → `ancestors`/`descendants` 切 A/B 闭包 → `detect_cut_payload`/`find_bridge` 按 `CACHE_CLASSES`（静态类表）选桥 → `cond_split_info`/`shape_cross_leg`/`wiring_defect`。`classify`（:1442）、`resolve_recipe`（:1465）同源。**全程不读 profile**：T/D/V 切法是按节点类静态律推导的，不是档案里编好的分段表。

### 3.2 宿主映射 = profile 读侧 + 运行时存活探测

`gateway/plugins/comfy_split/split_gateway.py`：

- `_profile_apply`（:178-186）把 `prof["hosts"]` 装进 `_HOSTS`；`_profile_refresh`（:216-275）按 `(mtime_ns, size)` 热读，`_aux_pick`（:2251-2273）每次取宿主先 `_profile_refresh()`，注释自述"declaration truth source = hot profile"。
- `_aux_declares`（:2220-2224）：宿主行 `services` 含段标签（`T`/`V`/`AUX`）且不含 `D` 才可落辅助段——段宿主映射来自档案 `services` 声明，**不是代码里硬编的端口表**（旧 `D_URL/T_URL/V_URL` 仅作回落，:276-279）。
- `_host_row_sm`（:2227-2237）/`_host_sm`（:2276-2287）：宿主行 `gpu_uuid` join `_PROF["gpus"]` 取 `sm`（TE-SM-ADAPT 预防层），亦读 profile。
- `run_split`（:2290-2329）：H3 标记 → 三段腿；否则 `resolve_recipe` → `run_generic_tsplit`/`run_generic_ab`；miss → `run_passthrough` 整图兜底。

### 3.3 samecard 闸与车道 = 运行时动态

- `_samecard_gate_conflict`（:4738-4766）：判定腿读 `_LANES` busy 旗 + `_AUX_GATE` 归属挂记（两枚运行时 dict），宿主行 `gpu_uuid` 只作 join 键；开关 `samecard_switch_face`（:4665-）热读申报面 `samecard_gate.value`（≤5s）。
- `_lane_worker`（:4800-4857）：一车道一线程、FIFO、取工前先过 samecard 判定（:4822-4829），取工后 `_profile_refresh()` 再 `run_split`。并发/顺延全是运行时状态驱动。

**面 3 判定：部分属实。** 宿主→段的映射是 profile 读侧（热读、可改档案即改映射），但分段切法来自代码静态表，samecard 闸与车道调度是运行时动态决策——"策略在探测完就编译好了"只对宿主映射面成立，对切分与调度面不成立。

---

## 四、运行时可控旋钮复核：无分页/流式参数，/free 不是唯一职责

### 4.1 宿主 HTTP 调用清单（全文件）

网关对宿主只有两枚原语：`_post`（:1980-1984）与 `_get`（:1987-1988）。全文件命中闭集：

| 路径 | 调用点 | 性质 |
|---|---|---|
| `POST /prompt` | `_submit`（:1991-1999） | body 仅 `{"prompt", "client_id", [front]}` |
| `GET /history/{pid}` | `_wait`（:2126） | 只读轮询 |
| `POST /free` | `_free`（:2141-2145） | 固定 `{"unload_models": True, "free_memory": True}` |
| `GET /system_stats` | `_probe`（:2150）、`_host_sm` 快照（:7068）、`h_system_stats`（:5298） | 只读 |
| `GET /object_info` | `h_object_info`（:5292） | 只读转发 |
| `GET /queue` | 门面巡检（:5669、:5822） | 只读 |
| `GET /view?…` | `h_view`（:5249） | 只读转发 |
| `POST /interrupt` | `h_interrupt`（:5326-5330） | 广播给三宿主 |
| `POST /te-pinvalve/shrink` | 失败回收（:4438）、成功尾归还 `_gap_shrink_reclaim`（:4541） | 自定义节点端点（pin 池归还，非加载模式） |

**没有任何"分页大小 / 流式开关 / vram 模式"参数能传给宿主加载**——`_submit` 签名 `(base, graph, cid, front=False)` 只有图与 `front` 优先级位；`_free` 载荷写死。`h_free`（:5303-5316）把调用方 payload 原样广播给 D/T/V 三宿主（透传面，非网关策略旋钮）。

### 4.2 关键三函数签名与调用点

- `_submit`（:1991）：调用点 7 处——`_ab_pre_b_reclaim`（:2375，空图消费）、`_ab_leg_b`（:2403）、`run_generic_ab` A 腿（:2559）、`run_generic_tsplit` T/D 腿（:3961、:4108）、h3 T/D/V 腿（:4212、:4292、:4324）、`run_passthrough`（:4369）。全部先过 `_pre_submit_calibrate`（同段行号 2402/2553/3946/4103/4210/4290/4322/4368）。
- `_pre_submit_calibrate`（:1922-1967）：① 实读 RAM `avail_phys_gb()`，`None` → fail closed 拒发；② `_calibrate_vram_or_reject`（:1805-）显存腿：全卡 free 最小值对照 `_d_floor_mib()`（:6337-6341，值只在 `gateway_safety_lines.yaml`），加驻留感知前段——同权重命中（`set(want) == set(entry["names"])`，:1820-1828）直接放行，异权重做容量预判；③ RAM 不足 → `_free(host_url)`（:1947）+ 睡 `_PRE_SUBMIT_RECHECK_S=60.0`（:1731）复检；④ 复检不过 → `_calibrate_reject` 诚实拒发（A/D 先 `_yield_reclaim` 让路）。**显存拒时不发 /free**（:1943 注释）。
- `_free`（:2141）：调用点——`_pre_submit_calibrate`（:1947）、`_ab_pre_b_reclaim`（:2373，A 腿关闭后 /free + 空 prompt 消费，:2358-2390）、h3 T 腿后（:4264）、失败回收（:4433）、`_yield_reclaim`（:6550）。`_gap_shrink_reclaim`（:4475-）成功尾**禁 /free**，只发 `/te-pinvalve/shrink`（:4486-4488）。

**面 4 判定：部分属实。** "运行时对宿主加载只有 /free（及提交时机）可控"在"无加载模式参数"这一点上属实；但运行时职责不止 /free：还有 RAM/显存准入拒发决策、samecard 顺延、front 优先级、`_ab_pre_b_reclaim` 的 /free+消费时序、`/te-pinvalve/shrink` 归还。/free 是动作之一，不是唯一职责。

---

## 五、订正输入（供 VRAM 退役设计票 / RAM 腿裁量）

1. **VRAM 退役设计票应删什么**（锚点已钉）：`_calibrate_vram_or_reject`（:1805-）的显存水位判定体（`_gpu_free_mib_by_uuid` :6344 / `_d_floor_mib` :6337 消费点）与驻留感知显存容量预判分支。若连驻留感知一起退，**同权重放行**（:1820-1828，`hit=same`）也随之消失——该决策目前住在显存腿里，退役时须显式裁"迁往 RAM 腿 / 随退"，不得静默丢失。
2. **RAM 腿保留什么**：`_pre_submit_calibrate`（:1922-1967）的 RAM 主体——`_pad_gb`（:1735，读 `safety_lines` 的 `ram_floor.safe_mb`）+ `_calibrate_ram_ok`（:1741）+ 不足时 `_free` + 60s 复检 + 拒发（`_calibrate_reject` :1763，A/D 让路）。这是当前唯一"运行时用 /free 配套"的决策链。
3. **"运行时唯一职责是否就是 /free 同权重决策"——否。** 证据：面 4.2 显示运行时除 /free 外还有准入拒发（RAM fail-closed、显存水位）、提交时机（`_ab_pre_b_reclaim` 的空图消费）、samecard 取工顺延（:4822-4829）、shrink 归还。且"同权重决策"当前是显存腿的放行分支，不是 /free 决策——二者不要合并表述。若 VRAM 腿退役后，运行时职责应表述为：**RAM 准入（/free+复检或拒发）+ 提交时序 + samecard 顺延**，/free 只是其中一枚动作。

## 六、未证项清单

1. `probe_gateway.py` 源码不在本仓（Glob / git ls-files 均无），档案的"编译"推导逻辑（GPU 探测、launch 数组来源、k_table 为何 null）**无法复核**——本件只证读侧。
2. 仓外 `.bat`（`C:/Work/ComfyUI-cu130/start_comfyui*.bat`）未读，档案 `launch` 数组与实际启动 flag 是否逐字一致未证；且仓内无代码消费 `launch`，它是否被外部启动器消费未证。
3. ComfyUI 宿主侧 `/free` 旗标消费语义（"下次 prompt 完成时 `unload_all_models`"）仅见网关注释（:2343-2348、:1731-1732），宿主源码未核。
4. `layouts.surge` 的 C 宿主（1001）在 `guard_services` 有启动条目，但网关运行时是否按 `surge_ok`（`profile.py:145-161`）切换布局，调用点未在本轮追完。
5. `k_table: null` 与 `speed_bias`：`split_gateway.py:4623-4628` 注释称 k_table 消费面零消费者、speed_bias 零消费者——本轮未独立复跑 grep 证实，沿用注释记载。
6. `/te-pinvalve/shrink` 端点的宿主侧实现（自定义节点）不在本仓，未核其与 VRAM 加载模式的关系（本件按"pin 池归还"注释定性）。

（证据件结束）
