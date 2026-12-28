# 施工票 TK-MAINT-GATEWAY-MODELS-UNIFIED-ADDRESSING-20261228-1：网关唯一权重寻址

- 票号：TK-MAINT-GATEWAY-MODELS-UNIFIED-ADDRESSING-20261228-1
- 日期：2026-12-28
- 修订记录：
  - 2026-12-28 修订 1（接续修订席）：闭合 QA 审计 `.collab/audits/QA审计-网关唯一权重寻址-20261228.md` 必补 B-1～B-3 与主理人两项技术定案。修订落点：§二规格补键表（`image2text`）与硬路径键类 junction 处置、`.gitignore` 单文件例外（甲案）；§2.2 批次重构为三阶段执行序（dry-run→主理人核对→开窗批量，禁自行开窗）与 B 级全量映射表（SD-ComfyUI 93 文件口径）；§2.3 宿主目录处置三类定案；§2.5 写域补 `.gitignore` 例外一行与 junction 换向；§2.6 未证项收敛（U-4/U-5/U-6 定案关闭，U-3 升硬门）；§三验收判据扩展名闭集写死与 junction/豁免目录口径。直接在原件上订正，无平行版本文件。
  - 2026-12-28 修订 2（接续修订席）：闭合 QA 复审 `.collab/audits/QA复审-网关唯一权重寻址-必补闭合-20261228.md` 必补 C-1（.gitignore 例外形制订正）——§2.1-1 与 §2.5 处方由「:10 后增一行例外」订正为「改 :10 一行为 `gateway/models/*` + 增一行否定例外」，注明现行 :9-10 原文与订正后两行全文；验收判据 §三-7 不动。直接在原件上订正，无平行版本文件。
  - 2026-12-28 修订 3（接续修订席）：闭合阶段 1 dry-run 回流件 `.collab/returns/engineer/回流件-TK-MAINT-GATEWAY-MODELS-UNIFIED-ADDRESSING-20261228-1-阶段1-dryrun.md` 与对账报告的停手上报项，按主理人裁定逐字执行：(1) U-3 cosyvoice 裁定关闭——消费方现证为 `ComfyUI_FL-CosyVoice3`（非 TTS-Audio-Suite），硬路径 `folder_paths.models_dir/cosyvoice`（`utils/model_manager.py:39,46`；三节点 `models_dir/cosyvoice/speaker`；零键枚举命中），搬入 `gateway/models/cosyvoice/` 后 cu121 `models/cosyvoice` 换 junction 指向网关同名目录，插件代码零改；(2) U-2 IndexTTS-2.5 裁定关闭——主权重硬锚相对路径 `models/TTS/IndexTTS-2.5`（`model_loader.py:49,61-68`，非键枚举），cu130 `models/TTS` 搬入 `gateway/models/TTS/` 后换 junction 指向网关（不再删除宿主目录），A 级原「TTS 搬空后删除」口径作废，与 embeddings junction 同口径；(3) §2.3 去重口径收窄为「同一网关目标路径 + 同 sha256 才去重」，不同文件名同内容件一律保留（25 组重复哈希含 119 件 cond/facade 同哈希组不得全局去重）；(4) NAS 只读禁令明文化（权威 yaml NAS 附加行仅只读引用，任何阶段零 NAS 写入/删除/改动）。落点：§2.1-3 junction 闭集增 `models/TTS`（cu130）与 `models/cosyvoice`（cu121）；§2.2 A 级 TTS 与 B 级 cosyvoice 处置由删除改 junction；§2.3 去重收窄 + NAS 禁令；§2.6 U-2/U-3 标记裁定关闭；§三-5 去重判据同步收窄；§三-2 junction 排除口径现行已笼统排除全部 junction，覆盖新增 TTS/cosyvoice junction，不动。三阶段执行序与窗口约束零改。设计原件 `.collab/architect/设计-网关唯一权重寻址-20261228.md` 同步订正 §2.4/§2.6/§四/§七 的 TTS/cosyvoice 删除口径为 junction 与 U-2/U-3 关闭状态。直接在原件上订正，无平行版本文件。
- 配套设计：`.collab/architect/设计-网关唯一权重寻址-20261228.md`（机制核实与形制全文以设计件为准，本票为自包含施工约束）
- 普查基线：`.collab/evidence/WEIGHTS-INVENTORY-GATEWAY-MODELS-20261228.md`
- 席位：施工席执行，QA 席独立验收；主理人裁决停机窗口（修订 1：U-4/U-5/U-6 已由主理人/架构席定案关闭，见 §2.6）。

## 一、目标

实现「网关唯一权重寻址」：整台终端所有 ComfyUI 后端（cu130、cu121、SD-ComfyUI）的权重寻址只走 C 网关 `gateway/models/` 一条路径；宿主本地不持实体权重；宿主 `extra_model_paths.yaml` 只指网关（零 `//NAS`、零宿主本地绝对路径直指）；NAS 共享目录仅出现在网关权威文件 `gateway/models/extra_model_paths.yaml` 中。收归范围：embeddings（含 facade_* 运行产物，换 junction 承载）、TTS、八单体（background_removal/latent_upscale_models/photomaker/sams/ultralytics/upscale_models/vae_approx/veda + rmbg 键目录）、cu121 cosyvoice、SD-ComfyUI `models/` **93 个文件全量**（>0 字节 74 个，含 internlm VLM `image2text/`、硬路径键类 `bert-base-uncased`/`clipseg`/`rembg`/`facexlib`/`insightface`/`grounding-dino`）。LLM `C:/Work/LLM/` 排除；SD-Share/AI-Service/LoRA-scripts 训练产物本轮不搬；`configs/` 采样 yaml 与 `models/.cache/` HF 缓存索引排除收归保留宿主本地。

## 二、规格

### 2.1 落点与形制（以设计件 §三全文为准，本节为施工约束摘要）

1. **网关权威文件**：新建 `C:/Work/Projects/token-ledger-proxy/gateway/models/extra_model_paths.yaml`，单段 `gateway`，含 `base_path: .`、`is_default: true`、内置键（`folder_paths.py:25-67` 闭集）+ 插件自定义键（`TTS` 大写、`voices`、`veda`、`rmbg`、`ultralytics`、`yolo`、`ipadapter`、`sams`、`image2text`）的网关相对目录行，以及 NAS 附加行（`controlnet`/`clip_vision`/`upscale_models`/`sams` 同键多行绝对路径，取自 SD-ComfyUI/cu126 现行 yaml 实证目录）。**硬路径键类（`bert-base-uncased`、`clipseg`、`rembg`、`facexlib`、`insightface`、`grounding-dino`）不设 yaml 键**（插件以 `models_dir/<键>` 硬路径读，yaml 键无效，设计 §2.4 证据链）——靠宿主 `models/<键>` junction 承载。**同键必须合并为单键多行**（`yaml.safe_load` 重复键后者覆盖前者）；落盘前以 `python -c "import yaml; yaml.safe_load(open(...))"` 自验无重复键、无解析错误。**入仓（B-3 甲案；修订 2，C-1 订正）**：现行 `.gitignore:9-10` 原文为注释行 + `gateway/models/`（目录忽略）；订正形制为将 `:10` 改为 `gateway/models/*`（忽略目录内容、不忽略目录本身），紧随其后增一行否定例外 `!gateway/models/extra_model_paths.yaml`——订正后两行全文为 `gateway/models/*` + `!gateway/models/extra_model_paths.yaml`（仅此一文件例外，目录内实体仍全部忽略）。QA 沙箱实测此形制 yaml 可见、实体仍忽略；现行「只增否定行」形制因 git 不遍历被忽略目录而无效，禁照旧执行。权威文件须入仓（验收 §三-7 `git ls-files` 可见，判据不动）。
2. **宿主 yaml**：三宿主根新建/覆盖 `extra_model_paths.yaml`，单段 `gateway`，`base_path: C:/Work/Projects/token-ledger-proxy/gateway/models`，键表与权威文件网关相对目录部分**逐字一致**，NAS 附加行全部剔除，零 `is_default`、零绝对路径条目、零 `//NAS`。cu130/cu121/SD-ComfyUI 三份键表逐字相同。
3. **junction 处置（修订 1；修订 3 增 TTS/cosyvoice）**：cu130 现有 5 条 junction（`checkpoints`/`diffusion_models`/`loras`/`text_encoders`/`vae` → `gateway/models/<同名>`）**保留**；新增 junction 仅限硬路径键类与 embeddings 及修订 3 裁定关闭的硬路径目录：cu130 `models/embeddings`（主理人定案）与 cu130 `models/TTS`（U-2 裁定关闭，IndexTTS-2.5 硬锚 `models/TTS/IndexTTS-2.5`，`model_loader.py:49,61-68`，非键枚举）与 cu121 `models/cosyvoice`（U-3 裁定关闭，`ComfyUI_FL-CosyVoice3` 硬路径 `folder_paths.models_dir/cosyvoice`，`utils/model_manager.py:39,46`）与 SD-ComfyUI `models/image2text`、`bert-base-uncased`、`clipseg`、`rembg`、`facexlib`、`insightface`、`grounding-dino` 改 junction 指向 `gateway/models/<同名>`；**yaml-only 键（veda/rmbg/ultralytics/yolo/ipadapter/sams/内置键等）禁止新建 junction**——TTS 与 cosyvoice 虽为硬路径目录但其 yaml 键（`TTS`）照常保留，junction 仅承载宿主本地硬路径读（插件代码零改）。宿主本地 `clip`/`unet` 空目录与 0 字节占位文件删除；一切仅占位/空的非 junction 子目录在搬空后删除（设计 §2.6(a)），`configs/` 与 `.cache/` 排除收归保留宿主本地（设计 §2.6(b)）。
4. **网关目录补建（C 级）**：`gateway/models/` 补建设计件 §四 C 级全部子目录（键表目录 + 硬路径键类目录 `bert-base-uncased`/`clipseg`/`rembg`/`facexlib`/`insightface`/`grounding-dino` + `image2text`/`cosyvoice`），每个目录建 1 个 0 字节占位文件（形制 `put_<键>_here`，沿用现行 `clip`/`unet` 占位命名）。

### 2.2 收归批次与顺序（三阶段执行序，修订 1，设计件 §四）

**阶段 1（零搬迁、零停机）**：施工席只做 dry-run 清单 + sha256 对账报告落盘（搬迁清单逐文件：源路径、目标路径、字节数、sha256；含 §2.6 未证项 U-1/U-2/U-3 核查结论与 `facexlib`/`image2text` 消费方定位结果）。**阶段 2**：主理人核对对账结果——未核对不得开窗。**阶段 3（单席开窗，A+B 一并批量 + C 级补建）**：窗口内固定顺序：**停机 → 搬迁 → sha256 去重（先于删除） → 宿主目录处置 → yaml 切换 → 重启与枚举验收**。**施工席禁止自行开窗**；杀进程与搬迁必须在同一自包含单元内完成（见 §2.4）。

- **A 级**：cu130 `models/embeddings/`（289 文件）→ `gateway/models/embeddings/` 后 **宿主目录改 junction 指向网关**（主理人定案，`env.embeds()` 零改，`gateway/plugins/comfy_split/env.py:102-103`）；cu130 `models/TTS/`（56 文件）→ `gateway/models/TTS/` 后 **宿主目录改 junction 指向网关**（修订 3：U-2 裁定关闭，IndexTTS-2.5 主权重硬锚 `models/TTS/IndexTTS-2.5`，`model_loader.py:49,61-68`，非键枚举；原「TTS 搬空后删除」口径作废，与 embeddings junction 同口径，`TTS` 键 yaml 条目照常保留）。前置：确认网关队列无在飞分段任务。
- **B 级（全量映射表，>0 字节口径现读，设计 §四）**：cu130 八单体（`background_removal`/`latent_upscale_models`/`photomaker`/`sams`/`ultralytics`/`upscale_models`/`vae_approx`/`veda` 各 1 个 >0 字节文件）搬入网关同名目录后删除宿主目录；cu121 `models/cosyvoice/`（19 文件）→ `gateway/models/cosyvoice/` 后 **宿主目录改 junction 指向网关**（修订 3：U-3 裁定关闭，消费方现证为 `ComfyUI_FL-CosyVoice3`（非 TTS-Audio-Suite），硬路径 `folder_paths.models_dir/cosyvoice`，`utils/model_manager.py:39,46`；三节点 `models_dir/cosyvoice/speaker`；零键枚举命中；插件代码零改；原「删除宿主目录」口径作废）；SD-ComfyUI `models/` **93 文件全量**按设计 §四 B 级全量映射表处置——`image2text`(19，VLM 2 份 `.bin` 合计 17,333,741,190 字节) 搬入 `gateway/models/image2text/` 后宿主改 junction；`bert-base-uncased`(4)/`clipseg`(8)/`rembg`(7)/`facexlib`(1)/`insightface`(10)/`grounding-dino`(4) 硬路径键类搬入网关同名目录后宿主改 junction；`controlnet`(7)/`loras`(1)/`vae`(1)/`sams`(1) 搬入后删除宿主目录；`configs`(11) 排除保留；仅占位/空子目录删除。三宿主 `configs/` 与 cu130 `.cache/` 排除收归保留宿主本地。
- **C 级**：§2.1-4 目录补建，随阶段 3 同窗口（目录先建、实体后搬）。

### 2.3 搬迁与去重硬约束

- **dry-run 先行（阶段 1）**：搬迁脚本先以 dry-run 模式输出搬迁清单（源路径、目标路径、字节数、sha256）并落 `.collab/evidence/`（或 `.scratch/<票号>/`），主理人核对后方可开窗执行实搬（§2.2 三阶段执行序，禁止自行开窗）。
- **sha256 先于删除**：每文件搬入网关后立即算 sha256 并与源清单比对；**网关侧 sha256 校验通过前，禁止删除宿主侧源文件**。
- **去重口径收窄（修订 3，主理人技术定案）**：去重仅限**同一网关目标路径 + 同 sha256** 才去重（典型：cu130 与 SD-ComfyUI 的 `sams/sam_vit_b_01ec64.pth` 同目标 `gateway/models/sams/` 同 sha256，搬迁时只留一份），宿主侧重复件删除时须在去重清单中登记（保留件路径、删除件路径、共同 sha256）。**不同文件名、内容相同的件一律保留**——清单内 25 组重复哈希（含 119 件 cond/facade 同 sha256 组，如 `cond3_s4242.safetensors` 与 `cond3_s4243.safetensors`，字节相同但节点按名选取）**不得**按哈希全局去重；禁止再以「同 sha256 只留网关一份」作全局口径。NAS 路径一律禁止动：NAS 仅出现在网关权威 yaml 附加行中为只读引用，任何阶段零 NAS 写入/删除/改动（禁令，见 §四边界）。
- **搬迁方式**：先拷后删（`robocopy` 或等效）；禁止 `Move-Item` 一步到位（删除不可逆）。回流件须登记实际搬迁方式。
- **宿主目录处置三类定案（设计 §2.6）**：(a) 搬空/仅占位/空的非 junction 子目录删除，**禁止保留空壳目录**；(b) `configs/` 采样 yaml 与 `models/.cache/` HF 缓存索引排除收归、保留宿主本地；(c) 硬路径键类与 `embeddings` 搬迁后改 junction 指向网关同名目录（不删除）。

### 2.4 停机窗口硬约束

- **杀进程与搬迁必须在同一自包含单元内完成**：停机窗口内一次性完成该批的杀宿主 → 搬迁 → 去重 → 目录处置 → yaml 切换 → 重启，**禁止跨窗口拆分**（如先杀后搬、隔夜再重启）。
- **只杀宿主，不杀看门狗/8080**：停机仅针对宿主 ComfyUI 进程（cu130 的 1101/2001/3001、cu121 与 SD-ComfyUI 若在岗的进程）；**禁止杀 `ledger_watchdog.py` 与 8080 网关进程**；8080 `/health` 在窗口内须持续可达，以日志佐证。cu121/SD-ComfyUI 无在岗进程时须逐宿主登记探活确认证据（O-3），不得以「无进程」跳过探活登记。
- **看门狗 enabled 处置**：若看门狗会拉起宿主，停机前须按既有先例暂停对应宿主的 enabled（仅三字段），窗口结束后再恢复并逐段探活；暂停/恢复动作须在回流件中逐条登记。
- **重启探活**：重启后逐宿主 HTTP 探活（200），再做 §三枚举验收；探活失败即按 §四回滚预案恢复。

### 2.5 写域（租约声明）

- 允许写：`C:/Work/Projects/token-ledger-proxy/gateway/models/`（权威 yaml、新目录与占位文件、搬入实体）；`C:/Work/Projects/token-ledger-proxy/.gitignore`（改 `:10` 一行为 `gateway/models/*` + 紧随其后增一行 `!gateway/models/extra_model_paths.yaml`，B-3 甲案 / C-1 订正，例外范围仅此一文件）；`C:/Work/ComfyUI-cu130/ComfyUI/extra_model_paths.yaml`（新建）；`C:/Work/ComfyUI-cu121/ComfyUI/extra_model_paths.yaml`（新建）；`C:/Work/SD-ComfyUI/ComfyUI/extra_model_paths.yaml`（覆盖现行）；三宿主 `models/` 下被收归子目录的搬空/删除、`clip`/`unet` 等空目录删除与硬路径键类/`embeddings` 目录换向为 junction；`tests/` 夹具（若需新增 yaml 形制自测，经 C1 增删改）；搬迁清单与回流件落 `.collab/evidence/` 或 `.scratch/<票号>/`。
- **明确禁改**：ComfyUI 源码（`folder_paths.py`/`utils/extra_config.py`/`main.py` 等）；`custom_nodes/` 全部插件代码（TTS-Audio-Suite、Veda、RMBG、IPAdapter_plus、IndexTTS 等）；网关业务代码（`gateway/` 下 `.py`，含 `env.py` 的 `embeds()`——U-4 已由 embeddings junction 定案关闭，零改代码）；`docs/`、`.archive/`、`audits/`；cu126.deprecated 与 SD-webui 三包的 yaml；`C:/Work/LLM/` 实体；`configs/` 采样 yaml 与 `models/.cache/` HF 缓存索引（排除收归，禁删禁搬）；git 写操作（本票不提交，提交由主理人另行裁定）。

### 2.6 未证项前置核实（阶段 1 必做，核实不通过则停手上报）

- **U-3（已裁定关闭，修订 3）**：cu121 cosyvoice 定位机制已现证——消费方为 `ComfyUI_FL-CosyVoice3`（非 TTS-Audio-Suite），硬路径 `folder_paths.models_dir/cosyvoice`（`utils/model_manager.py:39,46`；三节点 `models_dir/cosyvoice/speaker`；零键枚举命中）。处置：搬入 `gateway/models/cosyvoice/` 后 cu121 `models/cosyvoice` 换 junction 指向网关同名目录，插件代码零改（§2.1-3/§2.2 B 级）。U-3 硬门以此裁定关闭，阶段 1 回流件已登记证据。
- **U-1（维持未证）**：insightface 硬路径（`IPAdapterPlus/utils.py:163`）——阶段 1 grep 核实并登记结论；未核实登记未证，不阻塞其他批次（insightface 按硬路径类改 junction 处置）。**U-2（已裁定关闭，修订 3）**：IndexTTS-2.5 主权重硬锚相对路径 `models/TTS/IndexTTS-2.5`（`model_loader.py:49,61-68`，非键枚举）。处置：cu130 `models/TTS` 搬入 `gateway/models/TTS/` 后换 junction 指向网关（不再删除宿主目录，§2.1-3/§2.2 A 级）。`TTS/qwen3_tts/` 消费方阶段 1 未定位，登记未证，不阻塞搬迁。
- **U-4/U-5/U-6（已定案关闭，修订 1）**：U-4 embeddings 换 junction（`env.embeds()` 零改）；U-5 `rembg` 硬路径非键（`WAS_Node_Suite.py:5843`），改 junction；U-6 internlm VLM 落 `gateway/models/image2text/`，宿主改 junction。阶段 1 须登记 `facexlib`/`image2text` 消费方定位结果（未定位登记未证，不阻塞搬迁）。U-2/U-3 现由修订 3 裁定关闭（见上）；U-1 现行状态维持。

## 三、验收标准

1. **枚举可见**：三宿主重启后 `GET /object_info`（或 `/models` 枚举接口）中网关收归权重可见：cu130 `LoadEmbedding` 含网关 embeddings；`TTS` 键枚举含网关 TTS；`veda` 键枚举含网关 veda；`ultralytics` 键枚举含网关 yolo 权重；`sams` 键枚举含网关 sams 权重（Impact-Pack `SAMLoader`）。取证：接口响应片段 + 宿主日志 `Adding extra search path <键> <网关路径>` 行。cu121/SD-ComfyUI 无在岗进程时，枚举验收以「探活确认无进程 + junction/yaml 形制核查」替代并登记（O-3）。
2. **宿主本地无实体权重**：三宿主 `models/` 下（排除全部 junction——既有 5 条 + 新增 embeddings/硬路径键类 junction——并排除 `configs/` 与 `.cache/` 两个豁免目录）`find -type f` 零**实体权重文件**，扩展名闭集写死为 `.safetensors`、`.ckpt`、`.pt`、`.pth`、`.pt2`、`.bin`、`.pkl`、`.sft`、`.onnx`；`.yaml`/`.json`/`.metadata`/`.py`/`.png`/`.webp`/`.txt`/`.md`/`.model` 不计入；宿主侧零字节占位文件须为零，网关侧占位文件豁免。
3. **yaml 形制**：三宿主 `extra_model_paths.yaml` grep 零 `//NAS`、零宿主本地绝对路径直指；`base_path` 仅指向 `C:/Work/Projects/token-ledger-proxy/gateway/models`；NAS 形制仅出现在 `gateway/models/extra_model_paths.yaml`。
4. **网关键表覆盖**：`gateway/models/` 子目录集合 ⊇ 设计件 §四 C 级清单（键表目录 + 硬路径键类目录），每个子目录存在且含占位或实体。
5. **去重对账**：搬迁清单与保留/删除清单双件齐备，逐文件 sha256 比对通过；去重仅限同一网关目标路径 + 同 sha256 只留网关一份（修订 3 收窄口径，不同文件名同内容件一律保留，含 119 件 cond/facade 同哈希组；典型同目标同哈希件如 `sams/sam_vit_b_01ec64.pth` 只留一份）。
6. **无回归**：三宿主重启探活 HTTP 200；8080 `/health` 正常且窗口内未被杀（日志佐证）。
7. **权威文件与宿主 yaml 一致**：宿主 yaml 键表（剔 NAS 行后）与权威文件网关相对目录部分机械 diff 一致；权威文件已入仓（`git ls-files gateway/models/extra_model_paths.yaml` 可见，B-3 甲案）。
8. **未证项登记**：回流件逐项登记 U-1～U-3 的核查结论（已证/未证/停手上报），U-4/U-5/U-6 定案关闭情况；未证项不得写成已定案。

## 四、边界与回滚

- **回滚预案**：每批执行前备份宿主 yaml 旧件（SD-ComfyUI 现行 yaml 必备份）与搬迁前 sha256 清单；任一批验收失败，立即按清单把网关侧新实体移回宿主原路径、恢复 yaml 旧件、重启宿主；回滚动作与结果落回流件。
- **越界即停**：写域外任何写（源码、插件、网关代码、docs、LLM 实体、git）即停手上报；发现未证项核实不通过即停手上报，不自行改方向。
- **NAS 只读禁令（修订 3）**：NAS 路径一律禁止动——权威 yaml 中 NAS 附加行仅为只读引用，任何阶段零 NAS 写入/删除/改动；NAS 形制仅出现在 `gateway/models/extra_model_paths.yaml`，宿主 yaml 零 NAS。
- **禁检索自救**：交接与注入面自足，不得自行检索外部信息补上下文；受控查证工序步（节点 2/3 声明式查证）除外，依据回执件居治理族。
- **产出落件**：回流件落 `.collab/returns/engineer/`（或主理人指定落点），含：dry-run 清单、sha256 对账、停机/重启日志摘录、枚举验收取证、未证项登记、宿主本地零实体核查输出。落盘后报字节数。
