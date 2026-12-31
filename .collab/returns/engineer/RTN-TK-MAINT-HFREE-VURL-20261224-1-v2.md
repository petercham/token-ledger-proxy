# RTN-TK-MAINT-HFREE-VURL-20261224-1-v2 — 真机取证回流件（§③-3/§③-4）

- 票 ID：`TK-MAINT-HFREE-VURL-20261224-1`
- 载荷：`573a5c4`（`h_free`/`h_interrupt` 两循环补 V_URL，代码侧 QA 已签）
- 基线 HEAD：`c2e1abd`
- 本件由主理人按磁盘原始证据落盘：工程师席 `hfree-eng-2` 连续四次收到派单零新落盘（v2 未落），原始数据均已在 `.scratch/TK-MAINT-HFREE-VURL-20261224-1/` 与 3001 console / history 现读中可核。以下判定只写磁盘可核事实，不采席位口头自报。

## 一、取证证据链（磁盘原始件）

| 轮次 | 证据件 | 关键读数 |
|---|---|---|
| 533v2（13:51:11） | `533v2-events.jsonl` / `533v2-requests.json` | 基线 WS 729.7MB（低位、锚表空）→ `/comfy/free` 200 → 二节点 prompt 200 → `Prompt executed in 0.01 seconds` → WS 682.4MB，回落仅 **47.3MB** |
| 533v3（13:53:51） | `533v3-events.jsonl` / `533v3-requests.json` | 队列空 → 基线 WS 1222.0MB（双 VAE `loaded completely`，锚表登记）→ `/comfy/free` 200 → 二节点 prompt 200 → `Prompt executed in 0.09 seconds` → WS 689.9MB（三采样恒定），回落 **-532.1MB** |
| final（14:02:34） | `final-events.jsonl` / `final-533.json` / `probe_final.py` | 重载 prompt d9b54b75（14.16s 收尾、双 VAE 装载、锚表登记 3.17GB）→ 基线 WS 1312.6MB、vram_free 71066103476、torch_vram_free 55295668 → `/comfy/free` 200 → 二节点 prompt 执行 0.06s → WS 695.9MB（**-616.7MB**）、vram_free 增量 **0**、ram_free 增量 0.623GB |
| §③-4 首轮（14:02:53） | `final-events.jsonl` 尾段 + history 现读 | 长 prompt 4c4cd925（8 节点双 VAE 解码）提交 → 14:02:56 发 `/comfy/interrupt`（200）→ history 现读 `status_str: success, completed: True`，消息仅 execution_start → execution_cached → execution_success；console 全文 grep 无 `Global interrupt` / `Processing interrupted` 行；`Prompt executed in 14.97 seconds` 正常收尾 |

## 二、判定

### §③-3 旗标消费取证：旗标消费链已证，票面 (b)/(c) 的 ≥1GB 阈值未达

- **旗标消费链已证**：三轮均 `/comfy/free` 200 + 二节点 prompt 正常执行（0.01s/0.09s/0.06s）+ 3001 进程 WS 稳定回落（47.3MB / 532.1MB / 616.7MB）——`/free` 置旗标 → prompt 执行完 → `get_flags(reset=True)` 消费 → `unload_all_models()` 执行的链条成立；`h_free` 广播面已触达 3001（V_URL 补齐生效）。
- **阈值未达的原因（结构性，非触达失败）**：模型主体驻 VRAM，`system_stats` 显示 `vram_free` 与 `torch_vram_free` 增量为 0——`unload_all_models()` → `free_memory(1e30)` 卸的是 RAM 侧驻留，VRAM 侧显存由 `soft_empty_cache()` / 动态 VRAM 路径处理，`system_stats` 的 `vram_free` 是 cudaMallocAsync 池口径，不反映卸载增量。票面 (a) `N models unloaded.` 打印唯一来源在 `load_models_gpu` 补卸分支（已独立核实），空 prompt 不装模型时结构不可达。故 §③-3 按票面 (b)/(c) 机械判据记 **未达标（阈值口径与驻留形态不匹配）**，不判「/free 未触达」；宿主侧 VRAM 回落口径另案评估。
- 533v2 前置状态不满足（基线低位、锚表空）一并登记，属无效轮，不计入判定。

### §③-4 h_interrupt 真机触达取证：红（未观测到中断生效）

- 首轮：interrupt 发出后 prompt 14.97s 正常收尾、history `success/completed: True`、console 无中断生效行。网关广播面触达已证（`/comfy/interrupt` 200），但宿主执行侧未观测到中断。
- 更早时机（≤1 秒内）重试未执行（席位四次派单零新落盘，主理人未再叠席位）。§③-4 维持首轮红判定，待后续空闲窗口以更早时机复测；不改判。

## 三、§③-6 副作用登记

3001 拆锚副作用：人工 `/comfy/free` 命中 3001 后，VAE 锚驻留（3.17GB：MiniMaxH3AudioVAE 577.08MB + MiniMaxH3VideoVAE 2665.86MB）被拆解，下次 VAE 解码重载税约 2-3GB/数秒——属人工干预预期语义（用户显式发 free 即接受拆锚），本票不豁免 3001。

## 四、未闭项

1. §③-3 VRAM 回落口径：`system_stats` 的 `vram_free` 不反映卸载增量，需另案评估宿主侧显存回落可观测面（如 `torch.cuda.memory_allocated` 或进程显存采样）后再复测 ≥1GB 判据。
2. §③-4 更早时机（≤1 秒内）interrupt 复测未执行，待空闲窗口单席派发。
3. 席位执行面：`hfree-eng-2` 四次派单零新落盘已记档，后续取证票派发前须先落盘 start 行证明开工。

## 五、纪律自查

- 本件零代码/配置写面，未提交任何文件。
- 证据件内无 key 明文（grep 计数 0）。
