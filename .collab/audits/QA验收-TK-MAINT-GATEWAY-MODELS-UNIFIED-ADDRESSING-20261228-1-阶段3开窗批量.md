# QA 独立验收：TK-MAINT-GATEWAY-MODELS-UNIFIED-ADDRESSING-20261228-1 阶段 3 开窗批量

- 席位：QA 席（gateway-addr-stage3-verify）
- 日期：2026-12-28
- 验收对象：施工席回流件 `.collab/returns/engineer/回流件-TK-MAINT-GATEWAY-MODELS-UNIFIED-ADDRESSING-20261228-1-阶段3-开窗批量.md`（8,216 字节）与阶段 1 清单 `.collab/evidence/搬迁清单-TK-MAINT-GATEWAY-MODELS-UNIFIED-ADDRESSING-20261228-1-DRYRUN-20261228.tsv`（116,869 字节，451 件 + 表头）
- 判据真源：票（修订 3，21,202 字节）§三 8 项
- 纪律：只读验收，零改文件、零进程操作、零 git 写；不采信施工席转述，全部结论独立现读/现测。

## 判词：通过可收尾

八项判据全部独立复验通过；唯一留主理人裁定的事项为本票提交（票 §2.5 本票不提交，git 写归主理人），未证项 U-1/U-2（qwen3_tts 消费方）/facexlib/image2text 消费方维持未证、未写成定案。无失败项，无回滚建议。

## 逐项验收

### §三-1 枚举可见 —— 通过

现测 1101/2001/3001 三宿主 `/models/{embeddings,veda,ultralytics,sams,TTS}`：

| 宿主 | embeddings | veda | ultralytics | sams | TTS |
|---|---|---|---|---|---|
| 1101 | 288 | 2 | 2 | 1 | 57 |
| 2001 | 288 | 2 | 2 | 1 | 57 |
| 3001 | 288 | 2 | 2 | 1 | 57 |

抽查实体名：veda 含 `minimax_h3_t2va_veda_8nfe_600step_preview_fp8.safetensors`（+ 占位）；sams 仅 `sam_vit_b_01ec64.pth`；ultralytics 含 `yoloe-26s-seg.pt`；TTS 含 `IndexTTS-2.5\...` 树（57 项，硬锚 junction 可达）；embeddings 含 `cond3_s4242.safetensors` 等。embeddings 枚举 288 与网关侧实体 288 对位（见 §三-5 说明）。
宿主日志：c1101/c2001/c3001 三份各 33 条 `Adding extra search path`，非网关行零命中；`embeddings/TTS/veda/ultralytics/sams` 均指向 `C:\Work\Projects\token-ledger-proxy\gateway\models\<键>`。
cu121/SD-ComfyUI 无在岗进程已独立现测确认（8188/1001/10002/20002/40002 无 LISTENING），按 O-3 以 junction/yaml 形制替代枚举核查（见 §三-2/§三-3），junction 目标可达性抽查：cu121 `models/cosyvoice` 含 `Fun-CosyVoice3-0.5B`，SD `models/image2text` 含 `internlm-xcomposer2-vl-7b`，`models/rembg` 含 `isnet-*.onnx`。

### §三-2 宿主本地零实体 —— 通过

PowerShell 排除全部 Junction/SymbolicLink 后递归清点三宿主 `models/`（含 `configs/`、`.cache/` 豁免目录内文件一并清点，权重扩展名闭集 `.safetensors/.ckpt/.pt/.pth/.pt2/.bin/.pkl/.sft/.onnx`）：

| 宿主 | 非 junction 文件总数 | 权重扩展名命中 | 零字节文件 |
|---|---|---|---|
| cu130 | 18 | 0 | 0 |
| cu121 | 11 | 0 | 0 |
| SD-ComfyUI | 11 | 0 | 0 |

configs 三处各 11 文件在位（独立复验，施工席登记清单误入 configs 已移回属实）；网关侧 `configs/` 目录不存在。`git status` 未见宿主实体残留（宿主仓外）。

### §三-3 yaml 形制 —— 通过

grep 现测：三宿主 yaml `//NAS` 零命中、`is_default` 零命中、宿主本地绝对路径（`C:/Work/ComfyUI*`、`C:/Work/SD-ComfyUI`）零命中，`base_path` 仅 `C:/Work/Projects/token-ledger-proxy/gateway/models`；权威文件 `base_path: .`、`is_default` 在位，NAS 形制仅在权威文件（10 行 `//NAS65A682/...`）。
`yaml.safe_load` 无重复键检测（自定义构造器）四份全部通过，单段 `gateway`。

### §三-4 网关键表覆盖 —— 通过

设计 §四 C 级 33 目录逐项核：全部存在且非空；占位形制抽查（clip_vision/controlnet/embeddings/sams/veda/ultralytics/image2text/cosyvoice/bert-base-uncased/clipseg/rembg/facexlib/insightface/grounding-dino/TTS/yolo/ipadapter）均为 `put_<键>_here` + 实体；全 33 目录占位文件 38 个，全部 0 字节。网关 `gateway/models/` 共 40 子目录 + 权威 yaml。

### §三-5 去重对账 —— 通过

清单 451 件分布 A 345 / B 32 / B-SD 74，与回流件一致；清单内同哈希组 25 组涉及 316 件，最大组 119 件（cond/facade）。独立分层抽查 25 件网关侧 sha256 + 字节数（种子 20261228，A/B/B-SD 各 7 + 必含 VLM 两份 `.bin`（9,983,919,738 / 7,350,094,452 字节）、sams 保留件、campplus_cn_common.bin、photomaker-v2.bin）：25/25 一致，0 错配、0 缺失。
embeddings 289 条目网关侧全量存在性核对：缺失 0、清单外实体 0、无重复目标；清单 289 条目 = 288 实体 + 1 占位（`put_embeddings_or_textual_inversion_concepts_here`，0 字节）；网关侧文件总数 290 = 288 实体 + 2 占位（另含 C 级补建的 `put_embeddings_here`）；枚举 288 与网关实体 288 对位。
sams：清单两行同目标同 sha256 `ec2df627...`；网关侧仅 1 份实体，sha256 现算与清单一致，单份去重成立；25 组同哈希不同名件（如 cond3_s4242/cond3_s4243）网关侧双双在位，未全局去重。
附注（不影响判词）：清单 451 件存在性全量核查仅 11 件缺失，恰为 B-SD `configs/` 11 件——施工席已登记并已移回宿主（§三-2 现测三处各 11 在位、网关无 configs 目录），系清单口径偏差已纠正的预期缺失，非搬迁失败。

### §三-6 无回归 —— 通过

现测：1101/2001/3001 `/models` 均 HTTP 200；8080 `/health` 返回 `{"ok":true}`（200）。看门狗双实例在岗（PID 70988、53292，均 `ledger_watchdog.py`）。8080 当前监听 PID 52796（`gateway\collector_proxy.py`），启动时间 2026/12/26 16:30:07——与回流件登记「首次 kill 误触 PID 31652、看门狗自愈拉起新 proxy PID 52796」一致，当前进程为自愈后实例且健康；误触影响面评估：窗口内 `/health` 未断（回流件登记 + 现测健康），无残留异常。`config.json`：`git diff -- config.json` 为空，`backend_plugins[0].guard_entries[0..2].enabled` 现值均为 1，已恢复且与基线无漂移。

### §三-7 权威文件与宿主键表一致 —— 通过

机械 diff（解析后键集合与值逐键比对）：三宿主键数 31 与权威 31，键集合一致；值不一致键仅 `clip_vision/controlnet/upscale_models/sams` 四键——逐键核对系权威文件多行 NAS 附加行，宿主值为权威网关相对行子集（`set(宿主) ⊆ set(权威)`），即「剔 NAS 行后逐字一致」成立。
`.gitignore:10-11` 现行形制为 `gateway/models/*` + `!gateway/models/extra_model_paths.yaml`，与修订 2/C-1 一致。`git add --dry-run gateway/models/extra_model_paths.yaml` 探测可入仓（add 成功）；实体 `sams/sam_vit_b_01ec64.pth` 被 :10 忽略。`git ls-files` 权威 yaml 为空（本票未提交，判据以 check-ignore/dry-run 为准，未执行 git add 写索引）。

### §三-8 未证项登记 —— 通过

回流件 U-1 维持未证（insightface 硬路径已证、调用链深层未核实）、U-2 已裁定关闭（修订 3）但 `TTS/qwen3_tts/` 消费方未定位登记未证、U-3 已裁定关闭、U-4/U-5/U-6 定案关闭、facexlib/image2text 消费方未定位登记未证——与现行事实一致，无未证项写成定案。junction 现测在位（见下）。

## 附加独立核查

- 新增 junction 10 条全部 `LinkType=Junction`，Target 逐条指向 `gateway/models/<同名>`：cu130 `embeddings`、`TTS`；cu121 `cosyvoice`；SD-ComfyUI `image2text`、`bert-base-uncased`、`clipseg`、`rembg`、`facexlib`、`insightface`、`grounding-dino`。既有 5 条（checkpoints/diffusion_models/loras/text_encoders/vae）保留在位。
- yaml-only 键（veda/rmbg/ultralytics/yolo/ipadapter/sams）未建 junction，与票 §2.1-3 一致。
- 权威 yaml 与三宿主 yaml 时间戳均为 2026-12-28 14:44:03，回流件 14:50:40，窗口时序自洽。

## 结论

判词：**通过可收尾**。必补项：无。提交动作留主理人裁定（本票 git 写域外）。未证项 U-1、qwen3_tts 消费方、facexlib/image2text 消费方维持未证登记，不阻塞收尾。
