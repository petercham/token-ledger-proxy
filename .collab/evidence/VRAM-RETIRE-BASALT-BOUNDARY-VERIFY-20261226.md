# VRAM 退役与 Basalt 分层 VRAM 保护边界核查（只读调查）

- 调查席：vram-basalt-boundary-verify（只读调查席）
- 日期：2026-12-26
- 纪律：全程只读——零改代码、零进程操作（零重启/杀进程）、零 `/free`、零 git 写、零提交；唯一写入＝本报告与回流件。`C:/Work/LLM/Basalt/` 侧只读，未读 `api-key.txt`/`team-keys.txt`。所有结论以本席现读（git diff HEAD、Get-CimInstance Win32_Process、nvidia-smi、文件现读）为准；历史调查件仅作线索定位。

## 结论速览

| 核查面 | 结论 |
|---|---|
| 1 Basalt 分层保护载体 | **配置文件驱动**：`launch/glimmer-1.5-30b-0.10.0.json`（`gpu:"0"` + `engine.vram-reserve-mib: 700`），`start-basalt.bat:32` 钉死默认配置；现岗 PID 89372 命令行实参与配置逐项一致，**无 `--vram-headroom`（该旗标属 ComfyUI 宿主侧）** |
| 2 退役 diff 触及面 | **13 个 M 文件对 `headroom\|reserve-vram\|vram-headroom\|basalt\|--gpu\|highvram\|lowvram\|normalvram` 零命中**（`git diff HEAD` 全量 grep 计数 0，tests diff 亦 0）；`vram` 命中全部落在网关显存准入腿退役本身 |
| 3 网关剩余 VRAM 面 | `_resident_observe` 只落归因行永不拒；RAM 腿 `/free` 仅置段宿主卸载旗标、消费须等下次 prompt；**全部 `/free` 目标面只限段宿主（1101/2001/3001），网关代码对 8787 零动作面** |
| 4 Pro5000 双实例事实 | 2001（75644）+ 3001（61892）+ Basalt（89372）同卡 GPU0 现读属实；`samecard_gate` 申报 `value=true` 现读、diff 未动；退役未新增任何同卡提交/回收动作 |
| 5 入链边界 | **边界确认：退役只动网关显存准入腿，Basalt 分层 VRAM 保护宿主侧 flag/配置与网关零交集**。13 个 M 文件按两票切分时无任何文件横跨 Basalt 保护面，可按原票切分入链 |

---

## 一、Basalt 机制本身：分层 VRAM 保护的载体

### 1.1 启动配置（只读现读）

`C:/Work/LLM/Basalt/launch/glimmer-1.5-30b-0.10.0.json`（413 字节，mtime 2026-12-23 15:37:40）：

```json
{
 "version": 2,
 "models": [
  {
   "model": "C:/Work/LLM/models/Basalt-pack/Muse-Glimmer-1.5-30B-NVFP4-DFlash.basalt",
   "alias": "muse-glimmer-1.5-30b",
   "gpu": "0",
   "max-context": 262144,
   "kv": "int8",
   "vision": "dynamic",
   "max-running": 8
  }
 ],
 "engine": {
  "vram-reserve-mib": 700,
  "ram-reserve-mib": 2048
 },
 "server": { "host": "127.0.0.1", "port": 8787 }
}
```

- **钉卡载体**：`models[0].gpu: "0"`（`:7`）——GPU0 钉卡写在配置文件，不在命令行直写。
- **VRAM 保护载体**：`engine.vram-reserve-mib: 700`（`:15`）——引擎保留 700 MiB 显存；RAM 侧 `ram-reserve-mib: 2048`（`:16`）。
- **Basalt 侧无 `--vram-headroom`**：该旗标是 ComfyUI 宿主（`main.py` → DynamicVRAM 保留额度）的启动参数，与 Basalt 引擎无关；历史调查件 `.collab/evidence/PRO5000-MUTUAL-IGNORANCE-AND-DYNAMIC-LOAD-KNOBS-20261226.md` §1.3 链 B 的 `headroom 2→12` 是 **2001/3001 ComfyUI 宿主**的静态兜底（`start_comfyui_tv.bat:105` / `start_comfyui_vae.bat:66`），不是 Basalt 自身 flag。派单背景中「宿主 `--vram-headroom 2→12` 静态兜底」的「宿主」指 ComfyUI 宿主，本席现读确认此分账。

### 1.2 启动脚本（只读现读）

`C:/Work/LLM/Basalt/start-basalt.bat`：

- `:32` `if not defined CFG set "CFG=%ROOT%\launch\glimmer-1.5-30b-0.10.0.json"`——无 `--config` 时恒起 glimmer 配置（注释 `:30-31` 自证 2026-12-23 显式钉死）。
- `:147`（后台）与 `:151`（前台）启动行：`"%BASALT%" serve --config "%CFG%" --python "%PY%" %KEYARG%`——**启动行只传 `--config`/`--python`，不注入任何 VRAM 旗标**；VRAM 保护全部由配置文件承载。

### 1.3 现岗进程命令行（Get-CimInstance Win32_Process 现读）

- **PID 89372** `basalt.exe --serve --model ...Muse-Glimmer-1.5-30B-NVFP4-DFlash.basalt --vram-reserve-mib 700 --ram-reserve-mib 2048 --max-context 262144 --kv int8 --max-running 8 --vision --gpu 0 --grammar on`——与配置文件逐项一致（`gpu:0` → `--gpu 0`，`vram-reserve-mib:700` → `--vram-reserve-mib 700` 等），证实引擎将配置展开为旗标、**现岗 headroom/reserve 实际值 = 700 MiB**（派单背景「headroom 实际值」口径订正：Basalt 侧无 headroom 概念，实际保护值是 `vram-reserve-mib 700`）。
- **PID 9964** `basalt.exe serve --config "C:\Work\LLM\Basalt\launch\glimmer-1.5-30b-0.10.0.json" --python "...\.venv\Scripts\python.exe"`——第二枚同配置实例（配置驱动形制，与 `start-basalt.bat` 启动行同形）。

### 1.4 分层保护分账（本席定谳）

Basalt 分层 VRAM 保护由**两层宿主侧机制**构成，网关不在其中：

1. **Basalt 引擎自保层**：配置 `vram-reserve-mib: 700`（引擎内部保留额度）+ `gpu: "0"` 钉卡——载体 = `launch/*.json` + `start-basalt.bat`，**网关零触达**。
2. **ComfyUI 宿主让路层**：2001/3001 启动 `--vram-headroom 12`（DynamicVRAM 保留额度，防 staged TE 囤积挤死 Basalt）+ 3001 `--highvram` 驻留——载体 = `C:/Work/ComfyUI-cu130/start_comfyui_tv.bat` / `start_comfyui_vae.bat`，**网关零触达**（网关不写 bat、不拼宿主启动行）。

---

## 二、退役 diff 触及面：13 个 M 文件逐命中判定

### 2.1 关键词全量 grep（`git diff HEAD`，计数 0）

```bash
git diff HEAD | grep -ciE 'headroom|reserve-vram|vram-headroom|basalt|--gpu|highvram|lowvram|normalvram'
# → 0
```

`tests/` 子集单独复核亦为 0。**13 个 M 文件无任何一行新增/删除命中 Basalt 相关旗标、钉卡参数或启动面。** 主理人初筛结论独立复核成立。

### 2.2 `vram` 命中分账（全部落在退役腿本身）

`git diff HEAD` 中 `vram` 命中文件闭集：`gateway/plugins/comfy_split/split_gateway.py`、`safety_lines.py`、`gateway_safety_lines.yaml`、`tests/selftest_pre_submit_calibration.py`、`tests/selftest_resident_admission.py`、`tests/selftest_comfy_split_parity.py`、`tests/selftest_termdom_rename.py`。逐项：

| 文件 | diff 内容 | 判定 |
|---|---|---|
| `split_gateway.py` | `_calibrate_vram_or_reject` 改形 `_resident_observe`（永不拒）；摘 `_d_floor_mib()` / `_gpu_free_mib_by_uuid()` / `_gpu_total_mib_by_uuid()` / `_resident_note()` / `_admission_reject()`；`_tier_door_lines` 门行水位旁报摘除；新增 RAM 分流 `_ram_reclaim_consume`；`_HOT`/`_hot_lookup` 保留 | 网关显存准入腿退役本体；**不触宿主 flag/档案/看门狗拉起参数** |
| `safety_lines.py` | 摘 `d_floor_mib()` 单读点（原 `:157-162`）；头注改写 | 网关侧读点摘除 |
| `gateway_safety_lines.yaml` | 摘 `vram_lines.d_floor_mib`（16384）条目；`danger_waterline_mib` 保留 | 网关安全单面值摘除 |
| 4 枚 tests | 随退役滚更（G5 臂改「vram leg retired」等） | 测试面随动 |

其余 6 个 M 文件与 VRAM 零交集：

- `gateway/ledger_watchdog.py`：仅 `split_profile_face` 的档案路径改读 `data/gateway_profile.json`（+`GATEWAY_PROFILE` 环境变量优先）——**看门狗拉起参数零改**（`start_engine` 及 Basalt/ComfyUI 拉起面不在 diff 内）。
- `gateway/plugins/comfy_split/env.py`：`PROFILE_PATH`/`work_dir()` 缺省落点迁 `REPO_ROOT/data/` 与 `.work/`（DATA-SEMANTIC-SPLIT 票）。
- `gateway/plugins/comfy_split/plugin_declaration.py`：`RUNTIME_ENV` 的 `GATEWAY_WORK`/`GATEWAY_PROFILE` 路径值迁址（只换值不删键）。
- `gateway/plugins/comfy_split/plugin_declaration.json`：**不在 M 列表**（`git diff HEAD -- plugin_declaration.json` 空输出）——`samecard_gate` 申报未动。
- `.gitignore`：仅 `.work/` 忽略行（DATA-SEMANTIC-SPLIT 票）。
- `tests/selftest_te_sm_adapt_v2.py`、`tests/selftest_watchdog.py`：TE-SM 去拦票与看门狗随动，关键词零命中。

### 2.3 档案 `data/gateway_profile.json`（只读核）

- mtime **2026-12-24 10:29:49**（早于退役施工，`data/` 在 `.gitignore` 内不在 diff 面），hosts launch 数组现读：T（2001）`--vram-headroom 2`（`:73-74`）、V（3001）`--highvram`（`:97`）——**档案记录已过期**（现岗进程实跑 headroom 12，见 §三.2），但该过期系历史遗留、与本 diff 无因果；本席不据档案定现岗事实，只据进程现读。
- `gateway_profile.json` 的 hosts 段**不含 Basalt**（仅 D/T/V 三宿主），网关侧无 Basalt 启动参数面可被误改。

---

## 三、网关侧剩余 VRAM 面核查

退役后网关仍保留的 VRAM 相关动作逐项核查：

### 3.1 `_resident_observe`（新形制，`split_gateway.py` 退役 diff 新增）

- 只读 `_hot_lookup(host_url)` + `_weights_extract(graph)`，落一行 `leg:"resident"` 归因行（`hit: same/different/none`），**永不抛异常、永不拒发、不读 GPU free/total、不做容量断言**（docstring 明文）；同/异权重知识只在 RAM 腿决定 `/free`，本腿**不触 `/free`**。显存不足下沉为宿主装载/采样失败面——与退役设计 §1.4 一致。
- `_HOT` 驻留账本（`:437`）与 `_hot_lookup`（`:1778`）保留在位，消费点由 VRAM 腿改为 RAM 分流。

### 3.2 RAM 腿 `_pre_submit_calibrate` 的 `/free` 分流（退役后新形制）

RAM 不足时按驻留集三支分流：

- **同权重命中**：不发 `/free`，直复检（不睡）；
- **异权重命中**：`_ram_reclaim_consume(host_url)`——`_free` + 空 prompt 提交消费旗标（`_AB_PRE_B_RECLAIM_GRAPH` + `_wait(timeout=120)`），消费失败吞异常归因、复检自判；
- **无账本/作废**：现行 `_free` + 睡 `_PRE_SUBMIT_RECHECK_S`（60.0s）复检。

`_free` 本体（`:2119-2123`）只 `_post(base, "/free", {"unload_models": True, "free_memory": True})` 吞异常——**只置宿主卸载旗标**（宿主侧消费点在下次 prompt 执行完之后，`ComfyUI/main.py:435-447` 先例），**不触显存调度**（不读/不写任何 VRAM 参数）。

### 3.3 `/free` 目标面只限段宿主，无全卡广播、无 Basalt 端口面

`_free(` 全部调用点现读（`split_gateway.py`）：

| 调用点 | 目标 | 判定 |
|---|---|---|
| `:1864` `_ram_reclaim_consume` | `host_url`（段宿主） | 段内 |
| `:1923` `_pre_submit_calibrate` 无账本支 | `host_url`（段宿主） | 段内 |
| `:2351` `_ab_pre_b_reclaim` | `dit_url`（D 段） | 段内 |
| `:4196` pipe3 | `aux_url` | 段内 |
| `:4365` 失败回收 | `_LEG_RECOVERY` 表内段宿主 `url` | 段内 |
| `:6395` `_yield_reclaim` | `host_url`（段宿主） | 段内 |
| `h_free`（`:5235`） | 显式闭集 `(D_URL, T_URL, V_URL)` = 1101/2001/3001（`:142-144`） | 三段宿主闭集，**不含 8787** |

- 全文 grep `8787` 在 `split_gateway.py` **仅两行注释**（`:4576-4577`：Basalt 8787 = samecard 闸放行侧、网关码面对 8787 零在岗信号腿）——**网关对 Basalt 端口零请求面**。
- 结论：`/free` 不误伤 Basalt 驻留；`_resident_observe` 不读 GPU 面；RAM 腿分流只在段宿主间动作。

---

## 四、Pro5000 双实例事实复核

### 4.1 现岗三居民（nvidia-smi + Win32_Process 现读）

GPU0（`GPU-885ea2f3-310c-da44-3ac1-a9ee5f4302e7`，RTX PRO 5000 72GB）compute-apps：

| PID | 进程 | 命令行现读 |
|---|---|---|
| 61892 | `python.exe main.py` | `--port 3001 ... --highvram --vram-headroom 12` |
| 75644 | `python.exe main.py` | `--port 2001 ... --vram-headroom 12` |
| 89372 | `basalt.exe` | `--vram-reserve-mib 700 ... --gpu 0`（见 §1.3） |

GPU1（RTX 4090）：仅 1101（22464）。**2001 + 3001 同卡 + Basalt 第三居民属实**；2001/3001 实跑 headroom 均为 12（档案 `headroom 2` 已过期，见 §2.3）。

### 4.2 samecard 闸与提交时机

- `plugin_declaration.json:157-159` `"samecard_gate": {"value": true}` 现读在位，**不在 diff**。
- `_lane_worker`（`:4732`）取工前 `_samecard_gate_conflict(lane)` 判定（`:4754-4756`），冲突则不 pop 顺延；闸射程 = 同 uuid 上 D 段 × 非 D 段（`:4574-4575`）；T×V 同卡并行 = 拆段流水设计面、**不在闸射程**（G-3，`:4575-4576`）；Basalt 8787 = 闸放行侧永真（`:4576-4577`）。
- 退役 diff 对 `_samecard_gate_conflict`/`_lane_worker` **零行为改动**（仅两行注释内 `_want_admission_ledger` 引用清理）——退役后网关**不新增**任何同卡提交/回收动作；显存不足不再网关拒发、交宿主 DynamicVRAM 保留额度（headroom 12）消化，与历史链 B 的静态兜底口径一致。

---

## 五、入链边界结论

**边界确认：退役只动网关显存准入腿，Basalt 分层 VRAM 保护宿主侧 flag 与网关零交集。**

证据链：

1. Basalt 保护载体 = `C:/Work/LLM/Basalt/launch/*.json`（`gpu:"0"` + `vram-reserve-mib:700`）+ `start-basalt.bat:32` 钉死默认配置（§1.1-1.2）——**不在本仓 diff 面**（仓外只读核查，mtime 2026-12-23 早于施工）。
2. ComfyUI 宿主让路层 = `start_comfyui_tv.bat` / `start_comfyui_vae.bat` 的 `--vram-headroom 12` / `--highvram`（§1.4、§4.1 进程现读）——**网关代码不拼宿主启动行**，13 个 M 文件无一写 bat/启动参数；`data/gateway_profile.json` launch 数组 mtime 2026-12-24、diff 外未动。
3. 13 个 M 文件对 Basalt 关键词全量 grep 计数 0（§2.1）；`vram` 命中全部落在网关准入腿退役（§2.2）。
4. 网关剩余 VRAM 面只剩归因行与段宿主 `/free` 旗标，目标闭集 1101/2001/3001、对 8787 零请求面（§3）。
5. 13 个 M 文件按两票切分（VRAM 退役：`split_gateway.py` 显存腿段 + `safety_lines.py` + yaml + 3 枚 tests；DATA-SEMANTIC-SPLIT：`env.py`/`plugin_declaration.py`/`ledger_watchdog.py`/`.gitignore` + 随动 tests；TE-SM 去拦段在 `split_gateway.py` 内与退役段同文件但行域不交）——**无任何文件横跨 Basalt 保护面**，`split_gateway.py` 同文件双票切分时显存腿段与 TE-SM 段行域分离（显存腿 `:1778-1960` 区间 / TE-SM `:3714-4078` 区间），互不涉 Basalt。

**入链处置建议**：按原两票切分入链，无需为 Basalt 保护另立处理；`split_gateway.py` 双票同文件时按行域分段提交即可。

## 六、未证项（诚实申报）

1. **档案 launch 过期**：`data/gateway_profile.json` T 段 `headroom 2` 与现岗 12 不一致——本席未追溯档案何时未随动（mtime 2026-12-24 10:29:49），仅证其不在 diff 面；档案是否被看门狗/启动链消费为拉起参数，本席未读看门狗 comfy 拉起构造（`ledger_watchdog.py` 拉起 cmd 构造未逐行核，本轮只核其 diff 与 `start_engine` 函数签名 `:1243`）。
2. **PID 9964 第二枚 Basalt 实例**：与 PID 89372 同配置双开的职责分工（主/备/测试）未证——本席零进程操作未深挖，仅证其启动形制与 `start-basalt.bat` 同形。
3. **看门狗重拉 ComfyUI 宿主的 flag 来源**：`start_comfyui_tv.bat`/`start_comfyui_vae.bat` 内容本轮未复读（历史调查件 §1.3 已现读 `headroom 2→12` 注释与 `:105`/`:66` 启动行，本席以进程现读 12/12 佐证，未独立复读 bat 文件）。
4. **未运行任何自测**：只读调查纪律下未执行测试册；退役施工自验以既有验收签为准（`.collab/audits/QA验收-VRAM准入拒发腿退役-施工-20261226.md`，本席未复读）。
5. **退役后显存不足的实际下沉行为**（宿主装载失败 vs Basalt 被挤）未实测——本调查只证网关动作面边界，不证运行期显存争抢结果；headroom 12 兜底有效性沿历史调查链 B 口径保留。
