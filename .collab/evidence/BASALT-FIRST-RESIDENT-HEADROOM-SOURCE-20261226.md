# Basalt 第一居民边界：ComfyUI 宿主 `--vram-headroom` 拉起 flag 来源核查（只读调查）

- 调查席：basalt-headroom-source-verify（只读调查席）
- 日期：2026-12-26
- 纪律：全程只读——零改文件（报告与回流件除外）、零进程操作（零重启/杀进程）、零 `/free`、零 git 写、零提交。`C:/Work/LLM/Basalt/` 侧只读，未读 `api-key.txt`/`team-keys.txt`；`C:/Work/ComfyUI-cu130/` 宿主仓只读。现读锚：`Get-CimInstance Win32_Process`（2026-12-26 10:56 CST）、文件现读与 `md5sum`/`stat`。
- 上位件：`.collab/evidence/VRAM-RETIRE-BASALT-BOUNDARY-VERIFY-20261226.md`（15,691 B，md5 `231149464718b8c09761037b3450bc7c`，本席复核一致）。本票只攻其未证两项：①看门狗 comfy 拉起 flag 来源逐行核；②档案 launch 过期追溯。本票不重复其已证面（退役 diff 零交集、Basalt 配置载体、网关 `/free` 目标闭集），仅在现读与上位结论冲突处订正——**无冲突**。

## 结论速览

| 核查面 | 结论 |
|---|---|
| 1 拉起 flag 来源链 | **宿主 bat 硬编码**：看门狗 `launch_guarded` 只 Popen `config.json` 里 `launch.cmd` 的 `cmd.exe /c <bat>`（A/B/V 三枚 bat），flag 在 bat 启动行内写死；`data/gateway_profile.json` 的 `hosts[].launch` 与 `config.json`/`plugin_declaration.json` 的 `launch_flags_mirror` 均为**只读描述/镜像面，无任何执行消费点**（本仓 grep 零命中）。档案 headroom 2 **不参与重拉** |
| 2 现岗实参与启动先后 | 61892（3001）`--highvram --vram-headroom 12` 起于 2026-12-22 23:59:47；75644（2001）`--vram-headroom 12` 起于 2026-12-24 19:59:08；22464（1101）无 headroom 起于 2026-12-25 15:56:27；89372（Basalt）`--vram-reserve-mib 700 --gpu 0` 起于 2026-12-25 22:26:15。**Basalt 非进程启动顺序上的第一居民**（比两宿主晚 1–3 天），其「第一居民」事实含义＝**钉卡优先＋reserve 语义优先＋看门狗 family 排序（LLM 先 ComfyUI 后）**，非启动先后 |
| 3 headroom 语义 | `cli_args.py:177`：`--vram-headroom`（GiB，`type=float`）＝DynamicVRAM 维持的额外空闲额度，「even counting VRAM from other apps」；`main.py:296` `int(args.vram_headroom * 1024**3)` 传入 `init_devices`。`--highvram` 下 DynamicVRAM 关（`cli_args.py:339`），headroom 对 3001 **实际不生效**（bat 注释 `:43-44` 自证，但 `:66` 仍写了 `--vram-headroom 12`）。Basalt `vram-reserve-mib`（`flags.toml:351-353`）＝**Basalt 自留**（expert-cache auto 尺寸减项 + 模型地板），**非对他者的预留**；两者语义面不相交、叠加生效 |
| 4 网关剩余显存面 | `gateway/` 全仓 grep `headroom\|reserve\|vram\|VRAM` 逐命中判定：无任何向宿主下发显存参数的执行面（无启动行拼接、无 `/prompt` 图内显存节点、无 flag 注入）；剩余面＝`_resident_observe` 归因行（永不拒）+ RAM 腿 `/free` 旗标（只限段宿主）+ `safety_lines.py` 残留 `vram_lines` 段（`danger_waterline_mib` 71367，**退役后无读点**，仅形状校验）+ 观测上报（`vram_total_gb`/`vram_free_gb` 只读）+ `launch_flags_mirror` 描述面 |
| 5 风险定性 | 档案 headroom 2 过期＝**死数据**（无执行消费点，重拉走 bat 的 12）；活风险面＝`config.json` 与 `plugin_declaration.json` 两处 `launch_flags_mirror` 同样停在 2（描述面失真），另 3001 `--highvram` 下 headroom 12 空写（设计意图未实现）。本票零改，只登记风险与建议 |

---

## 一、拉起 flag 来源链：宿主 bat 硬编码，档案与镜像零执行面

### 1.1 看门狗拉起构造：只 Popen 一枚 bat

`gateway/ledger_watchdog.py` 全文 grep `headroom|reserve|vram|VRAM` **零命中**——看门狗代码不拼 ComfyUI 命令行、不读任何 flag 数组。

- `read_guard_services`（`:482`）与 `read_declared_guard_groups`（`:545`）只从 `config.json` 解析 `guard_services` / `backend_plugins[*].guard_entries`，经 `_validate_guard_item`（`:398`）把每条 `launch.cmd`（argv 列表）原样存为 `svc["cmd"]`（`:411-414`、`:429`）。
- `launch_guarded`（`:690`）唯一拉起构造点：`subprocess.Popen(svc["cmd"], **popen_kwargs)`（`:733`）；`guard_cycle`（`:986` 起）在端口不通＋冷却过后调用之（`:1119`）。
- Basalt 同形：`guard_services[0]` `llm-basalt`（`config.json:48-68`）拉起 `cmd.exe /c C:\Work\LLM\Basalt\start-basalt.bat --no-pause`，cwd `C:\Work\LLM\Basalt`。

### 1.2 `config.json` 的拉起表：三宿主全部指向 bat（现读）

| 条目 | 端口 | launch.cmd（`config.json` 行号） | 指向 bat |
|---|---|---|---|
| `llm-basalt` | 8787 | `:57-62` | `C:\Work\LLM\Basalt\start-basalt.bat` |
| `comfy-A` | 1101 | `:201-206` | `C://Work//ComfyUI-cu130//start_comfyui.bat` |
| `comfy-B` | 2001 | `:226-231` | `C://Work//ComfyUI-cu130//start_comfyui_tv.bat` |
| `comfy-V6` | 3001 | `:251-256` | `C://Work//ComfyUI-cu130//start_comfyui_vae.bat` |

四条均无任何 `--vram-headroom` 等 flag——flag 全部在 bat 内。

### 1.3 宿主 bat 启动行（只读现读，flag 值源头）

- **2001** `C:/Work/ComfyUI-cu130/start_comfyui_tv.bat:105`：`... main.py --listen 127.0.0.1 --port 2001 --preview-method auto --cuda-malloc --use-ck-attention --vram-headroom 12`；注释 `:101-103`（VRAMQUOTA-1218：headroom 2→12 = Basalt 同卡 co-tenant budget；Basalt 动态生长需 ~10–14 GB 空闲；2026-12-17 staged TEs 囤积 68 GB+ 致 Basalt OOM-killed）。bat mtime 2026-12-19 09:44:56，md5 `8d0ecf4b2ffaa399b517098ddbb2a073`。
- **3001** `C:/Work/ComfyUI-cu130/start_comfyui_vae.bat:66`：`... main.py --listen 127.0.0.1 --port 3001 --preview-method auto --cuda-malloc --use-ck-attention --highvram --vram-headroom 12`；注释 `:64-65`（同卡 co-tenant budget，highvram 钉驻留保留）。bat mtime 2026-12-19 09:44:56，md5 `936e0e794dafa2edf586ca6046df78eb`。
- **1101** `C:/Work/ComfyUI-cu130/start_comfyui.bat`：无 `--vram-headroom`（注释 `:96-98`：2026-11-30 移除——1101 在 4090、Basalt 在 Pro5000，highvram 时 headroom 管理器本就关闭）。
- **Basalt** `C:/Work/LLM/Basalt/start-basalt.bat:32` 钉死默认配置（上位件 §1.2 已证）；启动行只传 `--config`/`--python`，VRAM 保护由 `launch/glimmer-1.5-30b-0.10.0.json:15` 的 `engine.vram-reserve-mib: 700` 承载（md5 `d06d951564738adb6477b64131050196`，mtime 2026-12-23 15:37:40）。

### 1.4 档案 `hosts[].launch`：无执行消费点（死数据定谳）

`data/gateway_profile.json`（mtime 2026-12-24 10:29:49，md5 `d0fe733f9ab51763e4ee27c6651017e2`）hosts 段现值：

- T（2001）`launch` `:68-75`：`--preview-method auto --cuda-malloc --use-ck-attention --vram-headroom 2`（**已过期**，与现岗 12 不符）；
- V（3001）`launch` `:92-98`：`... --highvram`（无 headroom，与 bat 的 `--highvram --vram-headroom 12` 不一致）；
- D（1101）`launch` `:46-51`：无 headroom（与 bat 一致）。

消费点排查（本仓 grep）：

- `split_gateway.py` 对档案 hosts 仅取 `h["name"]` / `h["url"]`（`:181-182`），全文 grep `launch` 无 flag 消费（仅头注 `:36-37` 描述「script holds all params」与 role 自报注释）；`gateway/` 全仓 grep `"launch"` / `launch_flags` 除 `ledger_watchdog.py` 解析 `guard_services`/`guard_entries` 与 `split_gateway.py` 头注外无 flag 读取。
- 结论：**档案 `hosts[].launch` 与 `hosts[].watch.script` 均为描述/观测面**——看门狗重拉走的是 `config.json` 的 bat 路径，不读档案；重拉 2001 仍得 bat 的 `--vram-headroom 12`，**不会降级为档案的 2**。档案过期对运行态零影响。

### 1.5 `launch_flags_mirror`：描述面，非执行面

`config.json:305-327` 与 `gateway/plugins/comfy_split/plugin_declaration.json:160-164` 各有一份 `launch_flags_mirror`（comfy-B 均为 `--vram-headroom 2`，comfy-V6 无 headroom）。唯一消费＝`plugin_declaration.py:403-408` 形状闸（`{name: 旗标字符串数组}` 校验，描述性＝不落行为，模块头 `:10-12` 自证「引用制照登」）。两处现值与 bat（12 / highvram+12）不一致，属**描述面失真**，不影响拉起。

**拉起 flag 来源链定谳：`config.json` guard 条目 → 看门狗 `launch_guarded` Popen → `cmd.exe /c <宿主 bat>` → bat 启动行硬编码 flag。** 档案与镜像两面均不在链上。

---

## 二、现岗进程实参与启动先后：Basalt 非启动首发

`Get-CimInstance Win32_Process` 现读（2026-12-26 10:56 CST，PID 四枚逐字）：

| PID | 端口 | CreationDate | 命令行 flag 实参（逐字） |
|---|---|---|---|
| 61892 | 3001 | 2026-12-22 23:59:47 | `...venv_cu130_sm120\Scripts\python.exe main.py --listen 127.0.0.1 --port 3001 --preview-method auto --cuda-malloc --use-ck-attention --highvram --vram-headroom 12` |
| 75644 | 2001 | 2026-12-24 19:59:08 | `...venv_cu130_sm120\Scripts\python.exe main.py --listen 127.0.0.1 --port 2001 --preview-method auto --cuda-malloc --use-ck-attention --vram-headroom 12` |
| 22464 | 1101 | 2026-12-25 15:56:27 | `...venv_cu130_sm89\Scripts\python.exe main.py --listen 127.0.0.1 --port 1101 --auto-launch --preview-method auto --cuda-malloc --use-ck-attention`（无 headroom） |
| 89372 | 8787 | 2026-12-25 22:26:15 | `basalt.exe --serve --model ...Muse-Glimmer-1.5-30B-NVFP4-DFlash.basalt --vram-reserve-mib 700 --ram-reserve-mib 2048 --max-context 262144 --kv int8 --max-running 8 --vision --gpu 0 --grammar on` |

- **headroom 实际值：12（2001 与 3001），非档案的 2**；1101 无 headroom（其卡为 4090，与 Basalt 不共卡）。
- **启动先后：3001（12-22）→ 2001（12-24）→ 1101（12-25 15:56）→ Basalt（12-25 22:26）**。Basalt 是 GPU0 上**最后**上岗的进程（比 2001 晚约 26.5 小时、比 3001 晚约 3 天），「第一居民」在进程时序上**不成立**。
- 「Basalt 第一居民」的事实含义须按三层理解：①**钉卡优先**——Basalt 配置 `models[0].gpu: "0"`（`launch/glimmer-1.5-30b-0.10.0.json:7`）+ 现岗 `--gpu 0`，GPU0 归 Basalt 钉死，ComfyUI 同卡实例（2001/3001）经 bat `CUDA_VISIBLE_DEVICES` 钉 Pro5000 UUID 共享该卡；②**reserve 语义优先**——Basalt 引擎自留 700 MiB（§三），ComfyUI 宿主以 headroom 12 GiB 让路（§一.3 注释：Basalt 动态生长需 ~10–14 GB 空闲）；③**看门狗排序**——`ledger_watchdog.py:489-491`（`read_guard_services` docstring）与 `config.json:48-68`（`llm-basalt` 排在 `guard_services` 首位）保证冷启动时 LLM family 先于 ComfyUI family 拉起（`wait_for` 型启动排序），但现岗四进程均非本轮冷启动顺序的产物（各自 mtime/CreationDate 跨多天）。
- 订正派单背景口径：Basalt 侧无「headroom」概念，实际保护值是 `--vram-reserve-mib 700`（上位件 §1.3 已订正，本席现读一致）。

---

## 三、headroom 语义实证：只在 DynamicVRAM 生效，reserve 是 Basalt 自留

### 3.1 ComfyUI `--vram-headroom` 定义（宿主源码现读）

`C:/Work/ComfyUI-cu130/ComfyUI/comfy/cli_args.py:177`：

```python
parser.add_argument("--vram-headroom", type=float, default=0, help="Set the amount of vram in GB for DynamicVRAM to maintain as extra headroom above default. ComfyUI will try and keep this much VRAM completely free and unused, even counting VRAM from other apps.")
```

- 单位 **GiB**（`type=float`）；`main.py:296`：`comfy_aimdo.control.init_devices((d.index, int(args.vram_headroom * 1024 ** 3)) for d in ...)`——按设备传给 DynamicVRAM（aimdo）初始化。
- 语义：DynamicVRAM 维持的**额外空闲额度**，计入他进程占用——即 ComfyUI 自身装载/采样规划按「总显存 − headroom」可用，**不抢 Basalt 的生长空间**。`main.py:82` 的 `simple_vram_headroom`（`args.reserve_vram`，`cli_args.py:176`，单位 GB，OS/他软件预留）为另一旗标（`--reserve-vram`），现岗三宿主均未用。
- **仅 DynamicVRAM 生效**：`cli_args.py:339` `enables_dynamic_vram()` 返回 `not disable_dynamic_vram and not highvram and not gpu_only and not novram and not cpu`——**`--highvram` 排他关闭 DynamicVRAM**。故 3001（`--highvram --vram-headroom 12`）的 headroom 12 **空写不生效**（bat 注释 `:43-44` 亦自证「headroom only exists inside dynamic VRAM; highvram disables that manager」）；2001（无 highvram）headroom 12 实际生效。3001 的让路实际靠 VAE 钉驻留量小（bat `:9` 注释：视频 VAE int8 2.8 GB + 音频 VAE 0.6 GB ≈ 3.4 GB 上限）+ 网关 RAM 腿分流，而非 headroom。

### 3.2 Basalt `vram-reserve-mib` 语义（Basalt 侧 flags.toml 现读）

`C:/Work/LLM/Basalt/runtime/basalt-v0.10.0-windows-x64/data/flags.toml:351-353`：

```
vram-reserve-mib.flag = {value = "N", type = "int", default = 0, label = "reserve"}
vram-reserve-mib.help = "VRAM left free on the primary GPU for graphs, scratch and the head when --expert-cache auto sizes the tier. The value given is kept on every model (0 included); unset, each model leaves its own spare. A model raises a value below the floor it needs (128 MiB; 256 on Windows and WSL2) and the start log says so"
```

- 语义：**Basalt 自留**——主 GPU 上为图/scratch/head 保留的显存，`--expert-cache auto` 尺寸减项（`:349`：auto = weights/session 之后剩下的再扣 reserve）。**不是对他者的预留**（不保护 ComfyUI 的装载空间），也不约束 ComfyUI 的占用。
- 与 `ram-reserve-mib`（`flags.toml:181-183`：「RAM left free for the rest of the system」）分账：RAM reserve 是对系统他者的预留，VRAM reserve 是 Basalt 引擎内部自保。现岗 Basalt `--vram-reserve-mib 700`（来自配置 `:15`）+ `--ram-reserve-mib 2048`（配置 `:16`）。

### 3.3 覆盖关系判定

- headroom 12 GiB（2001）与 Basalt reserve 700 MiB **语义面不相交**：headroom 约束 ComfyUI 自身装载规划（给 Basalt 留生长空间），reserve 约束 Basalt 自身 expert-cache 尺寸（给自家图/scratch 留空间）。两者叠加生效，无重复、无抵消。
- headroom 12 GiB 是否覆盖 Basalt 需求面：按 bat 注释 `:102`（Basalt 动态生长需 ~10–14 GB 空闲）与 VRAMQUOTA-1218 口径，12 GiB 属「同卡 co-tenant budget」静态兜底——**对 2001 生效、对 3001 空写**（§3.1）；Basalt 自身的 700 MiB reserve 与之无关，**不应被 headroom 12「覆盖」或「代替」**（用户裁定「别把 Basalt 的分层 VRAM 保护运行机制搞丢」——两层独立，勿合并）。

---

## 四、网关侧剩余显存面：零下发面

`gateway/` 全仓 grep `headroom|reserve|vram|VRAM` 逐命中判定（本席逐项分类）：

| 命中面 | 判定 |
|---|---|
| `ledger_watchdog.py` | **零命中**——不拼启动行、不读 flag（§一.1） |
| `split_gateway.py` | `_resident_observe`（`:1813` 起）归因行 only：只读 `_hot_lookup` + `_weights_extract`，落一行 `leg:"resident"`，永不拒、不读 GPU free/total、不做容量断言（`:1819` docstring）；`:431-435` `_HOT` 驻留账本消费点改 RAM 腿；`:1788`、`:6256`、`:6300`、`:6400`、`:6450`、`:6486`、`:6516` 均为退役后注释登记「VRAM 调度归宿主」；`:6886-6893` 观测上报 `vram_total_gb`/`vram_free_gb`（只读换算）；`:4244` 注释提及 3001 `--highvram` 契约门 |
| `split_gateway.py` `/free` | `_free`（`:2119-2121`）只 `_post(base, "/free", {"unload_models": True, "free_memory": True})` 置段宿主卸载旗标；调用点全限段宿主（上位件 §3.3 闭集 1101/2001/3001，不含 8787）；不传任何显存参数 |
| `safety_lines.py` | 头注 `:30-32` 退役登记；`TOP_KEYS`/`_ANCHORED_SECTIONS`（`:47-54`）仍含 `vram_lines` 段形状校验 |
| `gateway_safety_lines.yaml` | `vram_lines:`（`:107`）残留 `danger_waterline_mib: 71367`（ctx「Pro5000 危险水位/门拒发线」）与 `v768_activation_safe_mib`——**退役后无读点**（上位件 §2.2：`d_floor_mib()` 单读点已摘；本席 grep 确认 `danger_waterline` 在 `gateway/` 内除 yaml 本身外无代码引用）——属遗留登记面，非执行面 |
| `plugin_declaration.json` / `config.json` | `launch_flags_mirror`（`plugin_declaration.json:160-164` / `config.json:305-327`）：描述面，唯一消费＝`plugin_declaration.py:403-408` 形状闸（§一.5） |
| `collector_proxy.py` | `:816-851` 观测上报 `vram_total_gb`/`vram_free_gb`（只读）；`:1417-1453` 声明面 `vram_gb`（gpu_bind 语义分立） |
| `profile.py:158-160` | `surge_gate` 判据：`vram_mib − vram_free_above_gb`（档案观测面读数，非下发） |
| `registry_face.py` / `plugin_declaration.py:519-555` | `vram_gb` 申报档位匹配（取数面，`select_tier` 容差匹配），非宿主下发 |
| `gateway_tiers.yaml:25` / `split_graphs.py:68-69` | 注释面（Basalt idle VRAM 辅助定位 / 3001 `--highvram` 契约门） |

**网关对 GPU0 显存「只用剩下的」不做任何反向决策**：无启动 flag 注入、无 `/prompt` 图内显存节点、无 `/free` 显存参数、无容量拒发（显存腿已退役）。`vram_lines` 残留段与 `launch_flags_mirror` 失真为只读登记面，网关代码不据此动作。

---

## 五、风险定性与未证项

### 5.1 风险定性：档案过期＝死数据；两处镜像失真与 3001 空写＝登记风险

- **档案 `data/gateway_profile.json` headroom 2 过期＝死数据**：无任何执行消费点（§一.4），重拉走 bat 的 12，零降级风险。mtime 2026-12-24 10:29:49 早于 bat 的 12 改动（VRAMQUOTA-1218，bat mtime 2026-12-19 09:44:56——注：bat mtime 早于档案 mtime，但 bat 内容已含 headroom 12；档案 `built_at` 2026-12-15T01:42:01 亦早于 VRAMQUOTA-1218 改动窗口，档案 `launch` 数组系采集期快照、从未随 bat 订正）。
- **活风险（登记，不施工）**：
  1. `config.json:317-318` 与 `plugin_declaration.json:162` 的 `launch_flags_mirror.comfy-B` 停在 `--vram-headroom 2`，`comfy-V6` 缺 headroom——描述面与 bat（12 / highvram+12）失真；若未来有人据镜像面手改 bat 或重建档案，存在把保护降回 2 的误导路径。
  2. 3001 bat `:66` 的 `--vram-headroom 12` 在 `--highvram` 下空写（`cli_args.py:339`）——VRAMQUOTA-1218 对 V 段的「12 GB for Basalt growth」注释（bat `:64-65`）实际未被机制兑现，V 段让路仅靠 VAE 钉驻留量小（≈3.4 GB）+ RAM 腿分流；若 V 段驻留集扩大，headroom 不会兜底。
  3. `gateway_safety_lines.yaml:107-115` 的 `danger_waterline_mib` 残留段无读点但仍在 `vram_lines` 锚点族校验内——属退役残留登记面，非风险动作面，建议另票清理时一并订正（本票零改）。
- 建议（另票）：订正两处 `launch_flags_mirror` 与档案 `hosts[].launch` 至 bat 现值（B: 12，V: highvram+12）；3001 是否保留 `--vram-headroom 12` 空写（文档化）或移除，交架构席裁定。

### 5.2 未证项（诚实申报）

1. **第二枚 Basalt 实例**（上位件 PID 9964 `serve --config ...` 形制）：本席未复读（派单四 PID 中未含），主/备职责分工未证。
2. **3001 headroom 空写是否曾在运行期被观测到**（如控制台日志 `DynamicVRAM support detected`）：未查日志，仅据源码排他逻辑定谳；bat `:43-44` 注释与源码一致。
3. **Basalt `vram-reserve-mib` 的运行期实际消费**（expert-cache auto 尺寸减项的具体值）：未读 Basalt 启动日志，只证配置/flag 语义与现岗命令行。
4. **headroom 12 兜底有效性**（Basalt 动态生长 10–14 GB 需求的实测）：沿 bat 注释口径保留，本席未实测（零进程操作纪律）。
5. 未运行任何自测（只读调查纪律）。

---

## 证据索引

- 进程现读：`Get-CimInstance Win32_Process` 2026-12-26 10:56 CST（四 PID 命令行 + CreationDate，见 §二表）。
- `gateway/ledger_watchdog.py`：grep `headroom|reserve|vram|VRAM` 零命中；`:398` `_validate_guard_item`、`:482` `read_guard_services`、`:545` `read_declared_guard_groups`、`:690/733` `launch_guarded` Popen。
- `config.json`：`:48-68` llm-basalt、`:201-206` comfy-A、`:226-231` comfy-B、`:251-256` comfy-V6、`:305-327` launch_flags_mirror（md5 `4308b67db44c2dd543388ea52a5956ec`）。
- `data/gateway_profile.json`：`:46-51` D、`:68-75` T、`:92-98` V（md5 `d0fe733f9ab51763e4ee27c6651017e2`）。
- `gateway/plugins/comfy_split/plugin_declaration.json:160-164`（md5 `abda02394d13e0846d26506035b55c7f`）；`plugin_declaration.py:403-408` 形状闸。
- `C:/Work/ComfyUI-cu130/start_comfyui_tv.bat:101-105`（md5 `8d0ecf4b2ffaa399b517098ddbb2a073`）；`start_comfyui_vae.bat:42-44,64-66`（md5 `936e0e794dafa2edf586ca6046df78eb`）；`start_comfyui.bat:96-98`。
- `C:/Work/ComfyUI-cu130/ComfyUI/comfy/cli_args.py:176-177,339`；`ComfyUI/main.py:81-83,296`。
- `C:/Work/LLM/Basalt/launch/glimmer-1.5-30b-0.10.0.json:7,15-16`（md5 `d06d951564738adb6477b64131050196`）；`runtime/basalt-v0.10.0-windows-x64/data/flags.toml:181-183,349,351-353`。
- `gateway/plugins/comfy_split/split_gateway.py:181-182,431-435,1813-1823,2119-2121,6886-6893`；`safety_lines.py:30-32,47-54`；`gateway_safety_lines.yaml:107-115`。
