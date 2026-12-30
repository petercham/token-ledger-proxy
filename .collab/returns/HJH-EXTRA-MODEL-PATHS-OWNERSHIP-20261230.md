# 归属修正件：`gateway/models/extra_model_paths.yaml` HJH 五键混入票 1 提交 `19adcdd`

- 归属修正件席：data-defs-migrate-eng（software-team-engineer 工程师席）
- 日期：2026-12-30
- 性质：**归属登记修正件**，非代码改动。唯一写入为本件；不改提交历史、不改 `extra_model_paths.yaml` 内容、不回退该枚至工作树。
- 依据：票 1 QA 验收报告 `.collab/audits/QA-验收-TK-STRUCT-PLUGINS-HOIST-20261230.md`（107 行 / 16,575 B，sha256 `8d884896395303d3494432f37b2d6c36197993caefc27ccc8440413e33662d4c`）；拆票 v2.1 票 1 禁止触碰面（`.collab/architect/结构原则拆票-models-plugins-data-archive-20261230-v2.1.md`，472 行 / 50,495 B，sha256 `7ff96146b3f9790c7985b5cf8dc60afd8590ae9806ea731d6d66086e4e62341f`）。

## 1. 混入 diff 现读定谳（`git show 19adcdd -- gateway/models/extra_model_paths.yaml`）

- 仅一枚 hunk（`@@ -50,6 +50,19 @@`），**+13 行**，无其他改动、无删除行。
- 内容为 HJH 五键：`birefnet`（BiRefNet 自带后端键，含本地 `BiRefNet` 首行 + NAS UNC 追加行）+ `ViT` / `dlib` / `FaceRestore` / `Rembg`（HJH 四键，键名现读 `model_nodes.py get_path` 键名，大写独立键 `Rembg` 不改小写 `rmbg`），含 NAS UNC 路径与宿主 junction 耦合注释。
- `git show 19adcdd` 全量名录中该文件为唯一落在票 1 禁止触碰面（`gateway/models/`）内的条目。

## 2. 归属登记

- **归属**：HJH 启用链（`hjh-enable-eng` 20261228，在途工作），非票 1（`TK-STRUCT-PLUGINS-HOIST-20261230-1`，plugins 提升 + G-7 步骤 2/3 B 叶退役）射程。
- **入链缘由（如实登记，不掩饰）**：HJH 启用链在途工作树残留的 `gateway/models/extra_model_paths.yaml` 未提交改动，被票 1 施工席 `git add` 误带入 `19adcddfeb5631fc9c5ee8aa7386735ad12ac6f5`。票 1 QA §7 定性一致：该 diff 属 HJH 启用链待确认收尾，按 G-1 核对件 §③-1 / §④ 应保留工作树未提交、待票 2 / HJH 链单提交处理。
- **内容判定**：纯新增键表、无业务逻辑、与 HJH 启用链一致，**内容无害**；越界在归属（禁止触碰面），不在内容质量。

## 3. QA 签锚点与必改判定原文引用

票 1 QA 总判词：`PLUGINS-HOIST-QA: PASS-带必改`。

§7 必改判定原文引用（逐字摘录）：

> **唯一必改＝★ 出界点**：`19adcdd` 混入 `gateway/models/extra_model_paths.yaml` HJH 五键 diff（+13 行），该文件在票 1 禁止触碰面（`gateway/models/`）内，按 G-1 核对件（§③-1、§④）应保留工作树未提交、待票 2 / HJH 链单提交处理。内容无害但归属越界，须主理人派单闭合（处置口径见 §7，QA 只给技术判定与风险，不改写提交历史）。

处置口径原文引用（§7 推荐项，逐字摘录）：

> **（推荐）保持已提交内容、另行登记归属修正件**：不回退历史（回退会连带撤销已验收的搬迁提交、成本高且无收益）；由主理人派单落归属修正件（登记本 diff 归属 HJH 启用链、补 QA 签锚点或确认 HJH 链已含随修），并在票 2（models 提升）前复核 junction 目标与 NAS 路径。

本件即该推荐口径的落地：归属已登记（§2）、QA 签锚点已补（本节）、处置结论为**归属已登记、内容保持、无需回退**。

## 4. 现状态与票 2 前置确认

- **现状态**：五键已提交入 `19adcdd` 并随 HEAD 在岗，内容无害；工作树已跟踪面零残留未提交 HJH diff（QA §8 现读一致）。
- **票 2 前置确认**（`TK-STRUCT-MODELS-HOIST-20261230-1`，拆票 v2.1 票 2）：
  - 五键内容本身**不随票 2 改动**：票 2 只改 `extra_model_paths.yaml` `:6` 注释（`gateway/models/<子目录>` → `models/<子目录>`）与 junction 派生面（宿主侧 `extra_model_paths.yaml` 派生件 `gateway:` 段路径重指 + 每宿主 `models/<子目录>` junction 目标重指）。
  - 票 2 施工前须复核：五键 NAS UNC 路径与 junction 目标现状（`birefnet` / `ViT` / `dlib` / `FaceRestore` / `Rembg` 宿主 junction），并按拆票 v2.1 票 2「前置实读」要求在窗口前列出 junction 清单与 yaml 派生清单。
  - 票 2 仍为人类闸（停机窗口确认），本件不解除该闸。

## 5. 自证

- 施工前 HEAD `19adcddfeb5631fc9c5ee8aa7386735ad12ac6f5`，已跟踪工作树干净。
- 本件为唯一写入；未执行 `git rebase` / `reset` / `amend`；未修改 `gateway/models/extra_model_paths.yaml`；未回退该枚至工作树；未外发。
- 提交形制：本件独立单提交（提交信息含 `HJH-EXTRA-MODEL-PATHS-OWNERSHIP`），与票 4 迁移提交分开。
- 投递前对账：本件未引用 claim 登记表（claim-commitment-governance `templates/claim-register.md` 实例件）内主张，全部锚点为本仓 git 现读与 QA 验收件逐字引用；如实登记缺槽行例外——内部归属修正件，不外发、不引用外部契约主张。

— data-defs-migrate-eng，2026-12-30
