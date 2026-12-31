# Pro5000 双实例互不知情与网关加载前旋钮调查（只读）

- 调查席：pro5000-mutual-invest（只读调查席）
- 日期：2026-12-26
- 纪律：全程只读——零改代码、零重启、零杀进程、零发请求、零提交生成任务；唯一写入＝本报告。所有结论独立现读核对（2026-12-26 现场读数 + 代码/日志行级现读），不转述旧回执当证据；旧证据件仅作线索定位，结论均以本席现读行号复核。
- 现读基线：工作区 `C:\Work\Projects\token-ledger-proxy`；宿主 `C:\Work\ComfyUI-cu130`（`c{1101,2001,3001}-console.log`、`start_comfyui*.bat`）；宿主源码 `C:\Work\ComfyUI-cu130\ComfyUI`（v0.44.2）；`data/gateway_profile.json`（built_at 2026-12-15）；`nvidia-smi` 现读；`Get-CimInstance Win32_Process` 现读。

---

## 〇、结论速览

| 调查 | 结论档位 | 一句话 |
|---|---|---|
| 一、Pro5000 双实例互不知情是否导致过卡死 | **部分证实**（机制成立，但历史卡死主因另有其因：宿主内存未释放/旗标跳过卸载 + `--vram-headroom` 静态兜底缺位期） | 2001（T）与 3001（V）确同卡 GPU0、彼此独立进程、宿主间零互知属实；但日志面零 OOM 行、零进程死亡行，历史「卡死」证据链指向的是 RAM pinned 副本不回落（dynamic VRAM 旗标消费跳过卸载）与 2026-12-17 headroom=2 期的 Basalt OOM-killed（启动 bat 注释自证），而非双实例按本地 free 读数互相踩踏的显存争抢。 |
| 二、网关加载前可动旋钮 | **可控面仅三项**：`/free` 时机（段内/失败/让路/AB 预回收）、提交时机（串行化 + samecard 闸）、准入判定（RAM 减项式 + 显存驻留感知）；**不可控面**：分页大小/流式方式/分层策略（宿主内部自决，启动 flag 静态） | 网关提交 prompt 时没有任何参数能指定分页大小或流式方式；`--vram-headroom`/`--highvram`/dynamic-VRAM 开关只在启动时定格，运行期不可改；「同权重不 /free、异权重先 /free」在 VRAM 腿已有（驻留感知准入），在 RAM 腿**没有**（`_pre_submit_calibrate` RAM 不足时无条件 `_free(host_url)`，不查 `_HOT`）。 |

---

## 调查一：Pro5000 双实例互不知情是否导致过卡死

### 1.1 GPU 归属现读核对（2001/3001 同卡属实；GPU0 上还有 Basalt LLM）

**`data/gateway_profile.json`（档案面）**：

- `:7-19` gpus[0]：`index: 0`，`uuid: "GPU-885ea2f3-310c-da44-3ac1-a9ee5f4302e7"`，`name: "NVIDIA RTX PRO 5000 72GB Blackwell"`，`vram_mib: 73415`。
- `:60-82` hosts T：`url: "http://127.0.0.1:2001"`，`gpu_uuid: "GPU-885ea2f3-310c-da44-3ac1-a9ee5f4302e7"`（GPU0），launch 含 `--vram-headroom 2`（档案值；实跑已改 12，见 §2.2）。
- `:84-106` hosts V：`url: "http://127.0.0.1:3001"`，`gpu_uuid: "GPU-885ea2f3-310c-da44-3ac1-a9ee5f4302e7"`（GPU0），launch 含 `--highvram`。
- `:37-58` hosts D：1101 → `GPU-32e1a01e-0bf0-63f6-6b92-8bbf16b32da8`（GPU1 RTX 4090），**与 Pro5000 不同卡**。

**`nvidia-smi` 现读（2026-12-26）**：

```
index, uuid, name, memory.total [MiB], memory.used [MiB], memory.free [MiB]
0, GPU-885ea2f3-310c-da44-3ac1-a9ee5f4302e7, NVIDIA RTX PRO 5000 72GB Blackwell, 73415 MiB, 47906 MiB, 24308 MiB
1, GPU-32e1a01e-0bf0-63f6-6b92-8bbf16b32da8, NVIDIA GeForce RTX 4090, 24564 MiB, 14180 MiB, 9959 MiB
```

`--query-compute-apps`（GPU0 三枚）：

| PID | 进程 | 角色 |
|---|---|---|
| 61892 | `C:\Work\ComfyUI-cu130\python\python.exe` | 3001 V 段宿主（命令行现读：`main.py --listen 127.0.0.1 --port 3001 --preview-method auto --cuda-malloc --use-ck-attention --highvram --vram-headroom 12`） |
| 75644 | `C:\Work\ComfyUI-cu130\python\python.exe` | 2001 T 段宿主（命令行现读：`main.py --listen 127.0.0.1 --port 2001 --preview-method auto --cuda-malloc --use-ck-attention --vram-headroom 12`） |
| 89372 | `basalt.exe --serve --model ...Muse-Glimmer-1.5-30B-NVFP4-DFlash.basalt --vram-reserve-mib 700 --ram-reserve-mib 2048 --max-context 262144 --kv int8 --max-running 8 --vision --gpu 0 --grammar on` | **Basalt LLM（8787），`--gpu 0` 钉 GPU0** |

GPU1 仅一枚：PID 22464 = 1101 D 段宿主（`venv_cu130_sm89`，`--port 1101`）。

**FACT**：2001 与 3001 同卡 GPU0（Pro5000）属实；GPU0 上第三居民是 Basalt LLM（`--gpu 0` 钉卡，`C:\Work\LLM\Basalt\launch\glimmer-1.5-30b-0.10.0.json:7` `"gpu": "0"`，`config.json:7` upstream `http://127.0.0.1:8787`）。「双实例互不知情」的**结构前提**成立：两个独立 `python.exe main.py` 进程，各自独立的 `comfy.model_management` 全局态（`current_loaded_models`、`vram_state`、`MAX_PINNED_MEMORY` 均为进程内变量），宿主间无共享内存、无 IPC、无互锁文件——互知只能经网关中介或 nvidia-smi 现读。

### 1.2 历史卡死证据面：日志里没有 OOM，没有进程死亡

三宿主 console 日志（现读行数：c1101 14516 行 mtime 2026-12-26 06:25；c2001 9357 行 mtime 2026-12-25 19:11；c3001 8364 行 mtime 2026-12-25 15:33）全量 grep：

| 检索词 | c1101 | c2001 | c3001 |
|---|---|---|---|
| `out of memory` / `CUDA error` / `torch.OutOfMemory` / `cuMemAlloc` | **0** | **0** | **0** |
| `MemoryError` / `Killed` / `process died` | **0** | **0** | **0** |
| `N models unloaded` 计数分布 | 21 次，**全部 `0 models unloaded`** | 0 次 | 1 次，`0 models unloaded` |
| `Freeing` | 0 | 0 | 0 |

**FACT**：在可检索的历史日志面内，没有任何一枚 CUDA OOM 行、没有进程被杀/死亡的宿主侧记录。`models unloaded` 的唯一打印源是下一次装载显存不足时的补卸分支（`ComfyUI/comfy/model_management.py:1008-1011`），且全部打出 0 枚——即补卸分支从未成功卸过一枚模型。这与既有 `MEMLEAK-宿主内存未释放-调查-20261224.md` §1.1 的清点方向一致（本席独立复跑计数：c1101 21 次全 0 / c2001 0 次 / c3001 1 次全 0），但本席不依赖该回执，计数以本次 grep 为准。

看门狗 `logs/ledger-watchdog.log`（21226 行，mtime 2026-12-26 06:26）：`relaunch issued` 共 1687 次，其中 comfy 宿主重拉仅少数几条（如 `:20961` `[2026-12-24 10:48:32] guard[comfy-A] relaunch issued`、`:20964` `[2026-12-24 10:48:38] guard[comfy-B] relaunch issued`、`:21022` `[2026-12-24 19:59:07] guard[comfy-B] relaunch issued`、`:21154` `[2026-12-25 15:56:26] guard[comfy-A] relaunch issued`），其余绝大多数为 8080 代理与 8787 引擎重拉；日志无任何内存压力/OOM 阈值行（grep `avail|FreeRAM|memory pressure|WorkingSet|OOM` 仅命中 3 行 `[server] thinking budget` 噪声行）。**看门狗只探端口**（`gateway/ledger_watchdog.py` `guard_cycle` 端口探活形制），端口活着即健康——历史「卡死」在日志面表现为「端口仍在岗、内存撑满、靠人工强制关掉才释放」，与 2026-12-24 10:55 现读（FreeRAM 42.62 GB、python WS 最高 1.31 GB、1101/2001 强制关掉后才释放、看门狗重拉）一致。

### 1.3 机制分账：「互不知情踩踏」与「泄漏未释放」是两条不同的链

#### 链 A：宿主内存未释放（dynamic VRAM 旗标消费跳过卸载）——有代码级证据，主因

1. **宿主 `/free` 只置旗标**：`ComfyUI/server.py:1294-1313` `POST /free` 仅 `prompt_queue.set_flag("unload_models", …)` / `set_flag("free_memory", …)` 后返回 200，不立即卸载。
2. **消费点在下一次 prompt 执行完之后**：`ComfyUI/main.py:435-447`，`flags = q.get_flags()` 出现在 prompt 执行完成分支内；只有 `unload_models` 为真才 `unload_all_models()`（`model_management.py:2171-2173` = `free_memory(1e30, device)` 全设备）。宿主空闲时发 `/free` = 旗标挂起，**再无 prompt 则模型永久驻留**。
3. **dynamic VRAM 模型在旗标消费时显式不卸**：`model_management.py:914-918`：
   ```python
   if current_loaded_models[i].model.is_dynamic() and for_dynamic:
       #don't actually unload dynamic models for the sake of other dynamic models
       #as that works on-demand.
       memory_required -= current_loaded_models[i].model.loaded_size()
       memory_to_free = 0
   ```
   2001 启动日志现读：`c2001-console.log:17` `[INFO] Set vram state to: NORMAL_VRAM`、`:20` `[INFO] Enabled pinned memory 25862.0`——dynamic VRAM 启用（`comfy/cli_args.py:336-339` `enables_dynamic_vram()`：非 `--highvram`/`--novram`/`--gpu-only`/`--cpu` 即启用），staged 权重以 pinned RAM 副本常驻系统内存（Windows 上限 `MAX_PINNED_MEMORY = ram * 0.40`，`model_management.py:1646-1650`）。日志尾部现读 c2001 行 9329-9355：`Model Flux2TEModel_ prepared for dynamic VRAM loading. 8998MB Staged.` / `Model MiniMaxMusic3TEModel ... 8758MB Staged.` / `Model MiniMaxMusic3 prepared ... 4685MB Staged.` 每轮重复 staged、无卸载行。
4. **网关成功路径基本不发 `/free`**：`_free` 本体 `split_gateway.py:2141-2145`（`_post(base, "/free", {"unload_models": True, "free_memory": True})` 吞异常）；全部调用点仅：`:1947` `_pre_submit_calibrate` RAM 不足段内回收、`:2373` `_ab_pre_b_reclaim`（AB 两腿 A→B 预回收）、`:4264` `_run_h3_three_leg` T→D 过渡、`:4433` `_post_failure_unload`（失败路径，dispatcher except `:4869`）、`:6550` `_yield_reclaim`（闸拒让路路径）。成功尾唯一内存腿 `_gap_shrink_reclaim`（`:4475` 起，dispatcher 成功分支 `:4853`）只对 `seg == "T"` 发 `/te-pinvalve/shrink`，且仅当 `avail_phys_gb() < line_A_safe` 时发刀，宽松时 `skipped_waterline` 零 POST。D/A/V/full 成功尾无内存归还腿。

**结论链 A**：多模型轮换时 pinned RAM 副本逐枚累积、任务间隙不回落 → 系统内存撑满；杀进程是唯一即时释放手段。这是「卡死」的主因机制，与双实例是否互知**无关**（单实例同样成立）。

#### 链 B：同卡三方（2001 + 3001 + Basalt）显存争抢——headroom=2 期有事故，headroom=12 期已静态兜底

`start_comfyui_tv.bat:80-105` 注释自证（本席现读）：

```
rem 2026-11-15 --vram-headroom 2: Strata safety cushion (user mandate). DynamicVRAM
rem will try to keep 2GB of the Pro5000 completely free at all times, even counting
rem Strata's usage; TE working-set watermark shrinks accordingly. During the 10s
rem highvram A/B the card got down to 88MiB free with TE+Strata coexisting - never again.
...
rem VRAMQUOTA-1218: headroom 2->12 = co-tenant budget for Basalt (same Pro5000).
rem Basalt dynamic growth (KV slots) needs ~10-14GB free; 2GB only protected ComfyUI itself.
rem 2026-12-17 17:2x incident: staged TEs (ACE15+H3) hoarded to 68GB+, Basalt OOM-killed.
```

**FACT**：2026-12-17 17:2x 曾发生过 staged TE 囤积至 68GB+ 导致 Basalt OOM-killed——这是**同卡第三居民（LLM）**被 ComfyUI 宿主 staged 权重挤死的事故，机制是「宿主本地 free 读数（含他进程占用）未被 `--vram-headroom 2` 充分预留」，而非 2001 与 3001 之间互相踩踏。处置是把 2001 的 `--vram-headroom` 从 2 提到 12（`start_comfyui_tv.bat:105` 现行启动行），并给 3001 也加 `--vram-headroom 12`（`start_comfyui_vae.bat:66`），`--vram-headroom` 在 `main.py:296` 经 `comfy_aimdo.control.init_devices((d.index, int(args.vram_headroom * 1024 ** 3)) ...)` 注入 DynamicVRAM 的保留额度——**静态启动 flag**，运行期不可改。

`start_comfyui_vae.bat:42-47` 注释自证 3001 的 `--highvram` 驻留契约：VAE 加载一次常驻 Pro5000、避重载 churn；`enables_dynamic_vram()`（`cli_args.py:336-339`）对 `--highvram` 返回 False，3001 走全量上卡（日志现读 `c3001-console.log:15` `[INFO] Set vram state to: HIGH_VRAM`、`loaded completely; ... full load: True`）。

#### 链 C：双实例按本地 free 读数互相踩踏（用户假设的机制）——无日志证据

- 三宿主日志零 OOM 行、零 `>0 models unloaded` 行：若 2001 与 3001 曾按各自本地 free 读数同时装载、显存打架，`load_models_gpu` 的补卸分支（`model_management.py:1008-1011`）或 CUDA OOM 行应当出现——**未出现**。2001 的 `--vram-headroom 12` + 3001 的 `--highvram`（全量上卡、VAE 仅 206-2665 MB 级，见 c3001 尾部 `loaded completely; 206.60 MB loaded` / `2665.86 MB loaded`）使 3001 的显存占用量级远小于 2001 的 staged TE 集（8758-14956 MB 级），显存打架的物理量级不成立。
- 网关侧已有同卡互斥闸（见 §2.3）：`samecard_gate` 申报值现读 `plugin_declaration.json:157-159` `"samecard_gate": {"value": true}`（已开闸，非出厂 false），取工前判定（`split_gateway.py:4822-4829`）会顺延同卡 D×非D 冲突任务。`.work/comfy-split-leg/facade_profile_events.jsonl`（mtime 2026-12-26 05:55）中 `samecard_gate_defer` 计数为 0——**闸在岗但历史未触发顺延**（无冲突发生过），不能据此断言「闸救了场」，只能断言「日志面无同卡冲突事件」。

### 1.4 调查一结论（三档判定）

**部分证实**：

- 证实部分：2001（T）与 3001（V）确同卡 Pro5000（GPU0），彼此是独立进程、宿主间零互知（结构事实，§1.1）；GPU0 上另有 Basalt LLM 第三居民（§1.1）。
- 未证实部分：历史「几次卡死」**没有**日志级证据指向「双实例按本地 free 读数动态装载、offload 互相踩踏」——三宿主日志零 OOM 行、零 `>0 models unloaded`、看门狗无内存事件。历史卡死主因分账为：**链 A（宿主内存未释放：dynamic VRAM 旗标消费跳过卸载 + 网关成功路径不发 `/free`，RAM pinned 副本不回落）** 为主；**链 B（2026-12-17 headroom=2 期 staged TE 囤积致 Basalt OOM-killed）** 为同卡显存争抢的唯一在案事故，主体是 LLM 第三居民、非双 ComfyUI 互踩，且已由 `--vram-headroom 12` 静态兜底。
- 机制成立性保留：双实例互不知情 + 各自 dynamic VRAM 内部自决，**在理论上**可造成显存争抢（两个宿主各自读 `get_free_memory` 时看到的 free 已含对方占用，`model_management.py:1821-1869` 的 `get_free_memory` 用 `torch.cuda.mem_get_info` 读卡级 free，含他进程占用——故「各自按本地 free 读数」在显存腿上其实是卡级读数而非进程内读数，踩踏窗口只在「读数→装载」间隔内）；但历史日志无此事件，**不采信「几次卡死都是因为这个吧」**。

---

## 调查二：网关在「加载前」实际能动哪些旋钮

### 2.1 `/free` 决策面：RAM 腿无条件、VRAM 腿已有同权重判定

**`_pre_submit_calibrate`（`split_gateway.py:1922-1967`）六腿统一提交前校准入口**，顺序：

1. 实读 `avail = safety_lines.avail_phys_gb()`（`None` → 落账拒行 + 诚实拒发，fail closed，`:1937-1942`）。
2. 显存腿 `_calibrate_vram_or_reject(seg, host_url, graph)`（`:1943`）。
3. RAM 判定 `_calibrate_ram_ok(avail, pad, footprint)`（`:1944`）：`_calibrate_ram_ok`（`:1741-1746`）纯算式——有标定 `avail - footprint >= pad`，无标定 `avail >= pad`。**不查 `_HOT`、不看同/异权重**。
4. RAM 不足 → `_free(host_url)`（`:1947`，段内回收）→ 睡 `_PRE_SUBMIT_RECHECK_S = 60.0` 秒（`:1731`，`/free` 旗标须下次 prompt 消费 + 回落观察窗）→ 复检 `avail2` 重判 RAM 式（`:1956`）；仍不足 → `_calibrate_reject`（`:1967`，A/D 先 `_yield_reclaim` 让路再拒，T/V/B/full 拒时不让路，`:1763-1771`）。

**同权重判断面 `_HOT`（`:437`）/ `_hot_register`（`:451-480`）/ `_hot_lookup`（`:1774-1802`）**：

- `_HOT[host_url] = {"names": names, "ts": …, "pid": pid}`，仅在各腿 `_wait` 成功返回点写入（八挂点：`:3976`/`:4220` T 腿、`:2411`/`:2572`/`:4126`/`:4301` D/A 腿、`:4332` V 腿、`:4378` full 腿），`names` 由 `_weights_extract(graph)`（`:606-622`，扫图内所有 `*.safetensors/.ckpt/.pt/.pth/.gguf` 字面量，排除 `facade_*` 内部件）提取，`internal` 参数排除网关自产件；PID 指纹来自 `safety_lines._pid_listening_on(port)`，缺指纹不建账。整表替换（一个宿主只留最后一发成功身份集）。
- `_hot_lookup`（`:1774-1802`）以 PID 指纹校验：PID 变/读不到 → 作废清键、返回 `resident_stale`，调用方回落水位闸。无 TTL、无「之前好过就信」。
- **唯一消费点是 VRAM 腿** `_calibrate_vram_or_reject`（`:1805-1919`）：指纹可信命中同权重（`set(want) == set(entry.names)`）→ 直接放行、零 free 判定（`:1820-1828`）；指纹可信命中异权重 → 有标定且 `footprint * 1024 <= 卡总量` 放行、无标定/总量缺位放行标 `capacity:"unmeasured"`（不做容量断言）、footprint 超卡总量 → 拒发 `unlock_ref="resident_capacity"`（`:1829-1894`）；无账本/作废 → 全卡 `min(free)` 对照 `_d_floor_mib()` 水位闸（`:1898-1914`）。驻留分支**显存语境禁发 `_free`**（docstring `:1815-1816`），但 RAM 段 `/free` + 复检在 `_pre_submit_calibrate` 原样保留（`:1815-1816`）。
- **缺口定谳**：`_HOT` 能支撑「同权重不 /free、异权重先 /free」的**判定输入**（`_hot_lookup` + `_weights_extract` 已能区分同/异），但 **RAM 腿的 `/free` 决策没有接上这个判定**——`_pre_submit_calibrate:1947` 的 `_free(host_url)` 在 RAM 不足时无条件发出，不论当发权重与驻留权重是否相同；同权重命中时 RAM 减项式仍按 `footprint` 全额扣减（footprint 是当发图 loader 枚的 gauges `max`，`_gauges_footprint_for` `:1600-1615`，不因驻留而豁免）。`tests/selftest_resident_admission.py:14-15` 的六格之一甚至**明文断言**：同权重命中 + RAM 吃紧（avail < PAD）→ RAM 段 `_free` 一发合法（`free_calls == [host_url]`）——即现行设计把「同权重 RAM /free」定为合法行为，**与用户裁定「同权重不 /free」相冲突**，若要改裁定，须改 `_pre_submit_calibrate` 的 RAM 分支 + 该自测册格 1 反臂。

### 2.2 分页/流式旋钮：不存在外部指定面，全部宿主内部自决 + 启动 flag 静态

**宿主侧机制（`ComfyUI/comfy/model_management.py`）**：

- VRAM 状态机 `VRAMState`（`:45-51`：DISABLED / NO_VRAM / LOW_VRAM / NORMAL_VRAM / HIGH_VRAM / SHARED），由启动 flag 定格（`set_vram_to`，`:59-60`）；2001 现读 `NORMAL_VRAM`（`c2001-console.log:17`），3001 现读 `HIGH_VRAM`（`c3001-console.log:15`）。
- Dynamic VRAM 启用条件 `comfy/cli_args.py:336-339` `enables_dynamic_vram()`：非 `--highvram`/`--gpu-only`/`--novram`/`--cpu` 即启用。2001 启用（日志 `prepared for dynamic VRAM loading. NNNMB Staged.`，打印源 `comfy/model_patcher.py:2120`）；3001 因 `--highvram` 禁用，走 `full load: True`。
- Staging 机制：`load_models_gpu`（`model_management.py:939-1039`）在装载前按 `total_memory_required` 调 `free_memory(..., for_dynamic=free_for_dynamic, pins_required=...)`（`:1000-1004`），再按 `free_mem < minimum_memory_required` 补卸（`:1008-1011`）；`lowvram_model_memory` 计算（`:1021-1030`）决定每模型上卡多少（`model_load(lowvram_model_memory, ...)` `:1034`）；dynamic 模型权重按需流式进出（`model_patcher.py:2090-2124` 的 `move_weight_functions` + backup 机制，`partially_unload` `:2131-2156` 的 vbar+backups 卸载路径）。**分层/分页粒度（`lowvram_model_memory`、pinned 预算、vbar free）全部由宿主在装载时按 `get_free_memory` 现读自算**，网关提交的 prompt 图里没有任何字段能指定。
- 保留额度：`EXTRA_RESERVED_VRAM`（`:877-885`，默认 Windows 600 MiB + 16GB+ 卡 +100 MiB；`--reserve-vram` 可覆盖）；`--vram-headroom`（`cli_args.py:177`）经 `main.py:296` 注入 `comfy_aimdo.control.init_devices((index, headroom_bytes))` 作为 DynamicVRAM 的保留额度。两者均为**启动 flag**。
- Pinned 内存上限 `MAX_PINNED_MEMORY`（`:1646-1652`，Windows `ram * 0.40`，日志现读 25862.0 MiB）为进程启动时按系统 RAM 定格。

**网关提交面**：`_submit`（`split_gateway.py:1991-1999`）只发 `{"prompt": graph, "client_id": cid}`（`front=True` 时加 `front` 键），**无任何分页/流式/分层参数**。grep `split_gateway.py` 中 `reserve_vram`/`vram_headroom`/`highvram`/`dynamic`/`staging`/`page` 均无提交期可写面（仅注释/档案引用）。宿主 `POST /prompt` 的 body 解析面无此类字段。

**定谳**：网关提交 prompt 时**不能**按内存实际情况动态指定「分页大小/流式方式」。可控面只有：①`/free` 时机（发/不发、发给哪个宿主、发后是否等消费）；②提交时机（串行化/顺延、准入拒发）；③启动 flag（静态，改 bat 须重启宿主）。「动态决定使用多大的分页来执行流式」在网关侧**不可实现**——分页大小是宿主 `load_models_gpu` 内部 `lowvram_model_memory` 的函数，唯一外部可调的近似杠杆是 `--vram-headroom`（静态）与提交前 `/free`（腾显存/清 pinned 旗标）。用户裁定中「动态决定分页大小」一句须订正为「网关只决定是否先 /free + 是否放行提交；分页大小交宿主内部自决，宿主只保证 headroom 保留额度」。

### 2.3 同卡多实例协调面：网关侧已有互锁，但射程有限

**已有协调面（现读证据）**：

1. **P5GATE 同卡对互斥闸**（`split_gateway.py:4640-4795`）：判定语义 = 同一 `gpu_uuid` 上「D 段工作 × 非 D 段工作（T/V/AUX）」互斥；T×V 同卡并行 = 拆段流水设计面，**不在闸射程**（`:4642-4644`，G-3）；在岗常驻 LLM（Basalt 8787）= 本闸放行侧（`:4644-4645`，LLM 对位互斥归看门狗 `card_exclusion_block`）。信号源两枚：①同 uuid 他 lane `busy` 旗（`:4752-4758`）②`_AUX_GATE` aux 归属挂记（`:4759-4765`，`_aux_gate_mark` `:4716-4723` / `_aux_gate_release` `:4726-4735` 纯 dict）。动作面：取工前判定（`_lane_worker` `:4822-4829`）冲突则不 pop 顺延（队头零扰动）+ `samecard_gate_defer` 归因一行。开关 `samecard_gate` 申报值现读 `plugin_declaration.json:157-159` = `true`（已开闸）。`.work/comfy-split-leg/facade_profile_events.jsonl` 中 `samecard_gate_defer` 计数 0 = 闸在岗、历史未触发（无冲突事件，非「闸救场」证据）。
2. **看门狗卡互斥**（`gateway/ledger_watchdog.py:937-975` `card_exclusion_block`）：仅 D 段宿主重拉前探测同卡 LLM 居民（`llm_resident_on` `:883-`，`nvidia-smi --query-compute-apps` 一次性只读探针，三态 fail-open），LLM 在岗则 hold 重拉——**只管拉起，不管运行期提交**。
3. **显存准入是卡级读数**：`_calibrate_vram_or_reject` 无驻留命中时取全卡 `min(free)` 对照 `_d_floor_mib()`（`:1898-1914`，`_gpu_free_mib_by_uuid` `:6344-6362` 调 `nvidia-smi --query-gpu=uuid,memory.free`），即准入已按卡级 free 判定（含他实例占用），但**不按段宿主 GPU uuid 归因**（docstring `:1806-1809` 明言「段宿主 GPU 归因面缺位（host_url 不携 uuid）= 全机最小值保守向」）。

**「彼此不互知」在网关侧是否同样成立？** 不完全成立：网关是唯一中介，`_HOT`（per-host_url 驻留账本）、`_LANES[].busy`、`_AUX_GATE`、`_gpu_free_mib_by_uuid` 卡级读数都在网关进程内，**网关本身知道两宿主都在 GPU0**（`_HOSTS` 档案 join `gpu_uuid`，`_host_sm` `:2276-2287` 先例、`_samecard_gate_conflict` `:4747-4751` 同款 join）。缺口在：①宿主**进程间**互不知（无共享态）；②网关互锁只覆盖 D×非D 取工冲突，**T×V 同卡并行不互锁**（设计明文）；③显存准入不做 host_url→gpu_uuid 归因（全机最小值保守向）；④RAM 腿准入只看系统级 `avail_phys_gb()`，不区分是哪个宿主的 pinned 副本在吃内存（`_pre_submit_calibrate:1937`）。

### 2.4 可控旋钮清单（可控 / 不可控 / 静态）

| 旋钮 | 档位 | 证据 |
|---|---|---|
| `/free` 发给哪个宿主、何时发 | **可控** | `_free` `:2141-2145`；调用点 `:1947`（校准 RAM 不足）、`:2373`（AB 预回收 + 空 prompt 消费）、`:4264`（H3 T→D）、`:4433`（失败回收）、`:6550`（让路）；`h_free` `:5303-5316` 广播 D/T/V 并清 `_HOT` |
| 同/异权重判定输入 | **可控（已有）** | `_hot_lookup` `:1774-1802` + `_weights_extract` `:606-622`；VRAM 腿已消费（`:1820-1894`） |
| RAM 腿按同/异权重决定是否 `/free` | **不可控（缺口）** | `_pre_submit_calibrate:1944-1947` 无条件 `_free`，不查 `_HOT`；`_calibrate_ram_ok:1741-1746` 纯算式 |
| 分页大小 / 流式方式 / 分层策略 | **不可控** | 宿主 `load_models_gpu` `:939-1039` 内部自算 `lowvram_model_memory`；`_submit` `:1991-1999` 无对应参数 |
| `--vram-headroom` / `--reserve-vram` / `--highvram` | **静态** | `cli_args.py:171,176-177`；`main.py:296` 注入；改 bat 须重启宿主（2001 现行 12、3001 现行 12 + `--highvram`） |
| 提交时机串行化（同卡 D×非D） | **可控（已开闸）** | P5GATE `:4640-4795` + 申报 `true`；T×V 并行不在射程 |
| 提交前空 prompt 消费 `/free` 旗标 | **可控（已有先例）** | `_ab_pre_b_reclaim` `:2358-2384`（`/free` + 空 prompt `_wait` 消费） |
| 显存准入按段宿主 GPU 归因 | **不可控（缺口）** | `_calibrate_vram_or_reject:1806-1809` 全机最小值保守向，host_url 不携 uuid |
| RAM 准入按宿主归因 pinned 占用 | **不可控（缺口）** | `avail_phys_gb()` 系统级读数，`_pre_submit_calibrate:1937` |
| 宿主运行期改 VRAMState / dynamic 开关 | **不可控** | `vram_state` 启动定格（`model_management.py:59-60`），无运行期端点 |

---

## 三、对架构席订正的输入建议

1. **RAM 动态决策落点**：`_pre_submit_calibrate`（`split_gateway.py:1922-1967`）的 RAM 分支（`:1944-1958`）——在 `_calibrate_ram_ok` 不通过、发 `_free` 之前，先 `_hot_lookup(host_url)` + `_weights_extract(graph)` 比对驻留集：同权重命中 → 跳过 `_free`（或改判 footprint 豁免驻留部分），异权重 → 发 `_free`（必要时补空 prompt 消费腿，沿 `_ab_pre_b_reclaim:2373-2378` 先例，否则 60s 复检仍可能读到未消费旗标的旧 avail）。注意：`_calibrate_ram_ok` 的 footprint 减项在同权重时是否应豁免，须先裁（现行自测 `selftest_resident_admission.py:14-15` 格 1 反臂明文断言「同权重 RAM 吃紧 → `_free` 一发合法」，改裁定须同步改该册）。
2. **VRAM 腿的 `/free` 决策已闭**：`_calibrate_vram_or_reject` 驻留分支显存语境禁发 `_free`（`:1815`）——用户裁定「异权重先 /free」在 VRAM 腿**没有落地**（异权重只做容量预判塞得下/塞不下，不发 `/free`，依赖宿主下次装载补卸 `model_management.py:1008-1011`）。若要落实「异权重先 /free」，落点是 `_calibrate_vram_or_reject` 异权重分支（`:1829-1894`），但须先裁：发 `/free` 后须等空 prompt 消费才有意义（`main.py:435-447`），且与 `MEMLEAK` 调查 §1.6-1 的 3001 锚驻留契约冲突（3001 `--highvram` + VAE 锚，补发会拆锚重载税）。
3. **分页大小不可动态指定**：订正用户裁定表述——网关可控面收敛为「`/free` 时机 + 提交时机（串行化/准入拒发）」；分页大小/流式方式交宿主内部自决，宿主唯一外部保证是 `--vram-headroom` 保留额度（静态）。若要「动态 headroom」，只能走重启宿主改 bat（`start_comfyui_tv.bat:105` / `start_comfyui_vae.bat:66`）——不建议作为加载前旋钮。
4. **是否需要同卡实例互锁**：P5GATE 已覆盖 D×非D 取工冲突且已开闸（申报 `true`）；T×V 同卡并行是拆段流水设计面，互锁会破坏流水收益——**不建议给 T×V 加互锁**。真正缺口是：①显存准入不按段宿主 uuid 归因（全机最小值保守向，`:1806-1809`）；②RAM 腿不按宿主归因 pinned 占用（系统级 avail）；③`/free` 旗标消费无统一消费腿（仅 AB 预回收一处有空 prompt 消费）。建议架构席优先评估「校准 RAM 分支接 `_HOT` 同/异权重 + `/free` 后空 prompt 消费腿统一化」，而非新立同卡互锁。
5. **卡死主因归宿**：历史卡死主因是 RAM pinned 副本不回落（链 A），不是双实例显存踩踏（链 C 无证据）；「保护内存不要卡死」的有效杠杆是网关侧 RAM 腿的 `/free` 决策 + 旗标消费保障 + 看门狗内存压力巡检（`MEMLEAK` 调查 §1.6-3 方向），不是分页动态化。

---

## 附：检索留痕（只读）

- 现场：`nvidia-smi --query-gpu=index,uuid,name,memory.total,memory.used,memory.free`；`nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name,used_memory`；`Get-CimInstance Win32_Process -Filter "Name='python.exe' OR Name='basalt.exe'"`（PID→端口/启动 flag 对号）。
- 档案：`data/gateway_profile.json` 全读（gpus/hosts/launch 面）；`gateway/plugins/comfy_split/plugin_declaration.json:157-159`（samecard_gate）；`config.json:7,51,71`（8787）；`C:\Work\LLM\Basalt\launch\glimmer-1.5-30b-0.10.0.json:7`。
- 网关代码：`gateway/plugins/comfy_split/split_gateway.py` 锚点 `_HOT:437`、`_hot_register:451`、`_hot_lookup:1774`、`_calibrate_ram_ok:1741`、`_calibrate_vram_or_reject:1805`、`_pre_submit_calibrate:1922`、`_free:2141`、`_weights_extract:606`、`_gauges_footprint_for:1600`、`_ab_pre_b_reclaim:2358`、`_post_failure_unload:4402`、`_gap_shrink_reclaim:4475`、`_AUX_GATE:4659`、`_samecard_gate_conflict:4738`、`_lane_worker:4822`、`h_free:5303`、`_gpu_free_mib_by_uuid:6344`、`_gpu_total_mib_by_uuid:6365`、`_yield_reclaim:6520`、`_submit:1991`；自测册 `tests/selftest_resident_admission.py:1-40`、`tests/selftest_p5gate_samecard.py:1-40`。
- 宿主代码：`ComfyUI/comfy/model_management.py`（`VRAMState:45`、`free_memory:893`、`load_models_gpu:939`、`get_free_memory:1821`、`unload_all_models:2171`、`MAX_PINNED_MEMORY:1646`）；`ComfyUI/comfy/cli_args.py`（`vram_group:169-174`、`--reserve-vram:176`、`--vram-headroom:177`、`enables_dynamic_vram:336`）；`ComfyUI/main.py:82-83,296,435-447`；`ComfyUI/server.py:1294-1313`；`ComfyUI/comfy/model_patcher.py:2120,2131-2156`。
- 日志：`c1101-console.log`（14516 行）/ `c2001-console.log`（9357 行）/ `c3001-console.log`（8364 行）全量 grep `out of memory|CUDA error|MemoryError|Killed|models unloaded|Freeing|Set vram state|Enabled pinned memory|Staged|Prompt executed|got prompt`；`logs/ledger-watchdog.log`（21226 行）grep `relaunch issued` / 内存关键词；`.work/comfy-split-leg/facade_profile_events.jsonl` grep `samecard_gate_defer`（0 次）、`facade_admission.jsonl` grep `"leg": "resident"`（0 行，mtime 2026-12-25 16:09，早于驻留准入 2026-12-25 部署的后续运行窗——如实申报：账本无驻留行不等于功能未生效，系账本 mtime 早于功能入链后的新运行窗）。
- 启动脚本：`start_comfyui_tv.bat:80-105`（headroom 2→12、2026-12-17 Basalt OOM-killed 注释）、`start_comfyui_vae.bat:42-66`（--highvram 驻留契约）、`start_comfyui.bat:75-79`。
