# 派单 v2（零停机版）：票 2 models/ 提升平级

- 票号：`TK-STRUCT-MODELS-HOIST-20261230-1`
- 票面来源：拆票 v2.1（`.collab/architect/结构原则拆票-models-plugins-data-archive-20261230-v2.1.md` L142-197，终审 PASS 件，本体不改写）。
- 派单版本：v2（零停机版）。v1 停机窗口框架作废，本派单以用户 2026-12-30 零停机裁定为准。
- 席位：`software-team-engineer`，一票一新鲜实例，只在租约路径集内写。
- 基线（主理人 2026-12-30 18:48 现读）：HEAD `89bd4dc`；`git status --porcelain -- gateway/models models` 空；`models/` 不存在；`gateway/models` 563 文件 / 71 目录（含根目录，顶层子目录 41）；`.gitignore` L18-19 仍为 `gateway/models/*` 与 `!gateway/models/extra_model_paths.yaml`；`git ls-files gateway/models` 仅 `extra_model_paths.yaml` 1 件；`gateway/models/extra_model_paths.yaml:6` 注释锚在场；G-1 在途 diff 已入链（干净）。

## 一、零停机裁定与技术依据（不得凭此另行推导停机）

用户裁定（2026-12-30）：搬迁 models 不需要停 8080；重启 1101/2001/3001 也不需要停 8080；所有 MMD 类探活可在 8080+8787 在场下完成；ComfyUI 加载权重不锁死 SSD 源文件；**根本一个 ComfyUI 实例都不需要停，迁移 models 本来就不需要停实例**。

主理人现读宿主源码核实（`C:\Work\ComfyUI-cu130\ComfyUI\`，2026-12-30）：

1. `main.py:242` 启动时只调用一次 `apply_custom_paths()`（定义于 `main.py:137`），`utils/extra_config.py:6` `load_extra_path_config` 解析 yaml 后把绝对路径写入内存字典 `folder_names_and_paths`（`folder_paths.py:382` `add_model_folder_path`）。运行中改 yaml 对在跑进程**不生效**，只为下次重启准备。
2. 取权重文件时 `folder_paths.py:450` `get_full_path` 每次现查 `os.path.isfile`；junction 是文件系统层重定向 → **重指 junction 对在跑进程立即生效，无需重启**。
3. 文件名列表缓存 `folder_paths.py:493-517` 用目录 mtime 校验；重指后目标目录 mtime 变化 → 缓存自动失效重扫，不挡新寻址。
4. 8080/8787 与权重寻址无关：`gateway/`、`plugins/`、`tests/` 代码零 `gateway/models` / `extra_model_paths` 引用（主理人 grep 现读）。

**结论口径（派单定死，席位不得改口径）：**

- 零停机：全程不杀、不重启 1101/2001/3001/8080/8787，不动看门狗，不调 `guard_entries`。探活一律在服务在场下做。
- 探活分两层：① junction 层（8 个目录）当场实证——重指后经宿主接口或 `get_full_path` 等价路径验证真实权重文件命中新路径；② yaml 层（33 个仅 yaml 暴露的目录）只验宿主 yaml 文件内容改对（行 2 `base_path`），运行中进程内存仍为旧绝对路径，**不要求、不宣称运行中生效**；下次自然重启时自动生效。回执必须分层表述，禁止把 yaml 行改了写成"宿主已切换"。
- 停机窗口、宿主停机顺序、回滚决策人三项真人闸在零停机下消解；回滚同样零停机可逆（见 §五），决策权归席位按验收结果自决。

## 二、搬前盘点（施工第一步，不动任何服务）

1. 对 `gateway/models` 全量 sha256 盘点，落 `.scratch/MODELS-HOIST-before.sha256`（格式：`<sha256>  <相对 gateway/models 的路径>`，UTF-8）。预期约 7–10 分钟（预查抽样吞吐 1.18 GB/s，外推 7.2 分钟）。盘点只读，服务在场下做。
2. 同时落盘目录结构盘点 `.scratch/MODELS-HOIST-before-tree.txt`（`find gateway/models -type d` 排序 + 每顶层子目录文件数/字节），供回滚比对。
3. 盘点完成后在回执中报行数与总字节（应为 563 行、512,108,938,830 B）；对不上先停手回报主理人，不得自行继续。

## 三、搬迁与重指顺序（核心：逐子目录改名即重指）

严禁"整根改名后批量重指"——会让 8 个 junction 同时悬空。正确顺序：

1. **逐个子目录改名**：对 41 个顶层子目录逐一 `Move-Item gateway/models/<名> → models/<名>`（同卷 rename，数据不动；先建仓根 `models/` 空目录）。改名是目录级原子操作，单目录瞬间完成。
   - 8 个 junction 目录（`BiRefNet`、`checkpoints`、`diffusion_models`、`embeddings`、`loras`、`text_encoders`、`TTS`、`vae`）**改名后立即重指对应 junction**（删旧 junction、建新 junction 指向 `C:\Work\Projects\token-ledger-proxy\models\<名>`），再继续下一个。每个 junction 的悬空时间压到单个重指的秒级。
   - 其余 33 个目录改名后无 junction 动作，直接下一个。
   - junction 重建方法：PowerShell `New-Item -ItemType Junction`（宿主侧只读预查已列 8 个目标，见 `.collab/audits/MODELS-HOIST-PRE-SURVEY-20261230.md` §3）。建 junction 前必须复核目标子目录已在新位置存在；重指后当场 `Get-Item` 复读 `.Target` 确认指到 `models\<名>`，记录进回执。
2. **整根收尾**：41 个子目录全部改名后，`gateway/models/` 应只剩 `extra_model_paths.yaml`（唯一跟踪件）。此时用 `git mv gateway/models/extra_model_paths.yaml models/extra_model_paths.yaml` 把跟踪件搬入新位置；`gateway/models/` 空目录由文件系统删除（`git mv` 目录整体搬迁的等价做法，权重实体走文件系统 rename、跟踪件走 `git mv`，禁止把权重文件 `git add`）。
   - 注意：若先 `git mv gateway/models models` 会把整个目录（含 563 个忽略文件）作文件系统移动，junction 悬空窗口变大；故本派单改用逐子目录 rename + 最后 `git mv` 单跟踪件。搬迁后 `git status` 应仅显示 `extra_model_paths.yaml` 的 rename（R100）与 `.gitignore` 修改。
3. **宿主 yaml 改行**：改 `C:\Work\ComfyUI-cu130\ComfyUI\extra_model_paths.yaml` **仅行 2** `base_path: C:/Work/Projects/token-ledger-proxy/gateway/models` → `base_path: C:/Work/Projects/token-ledger-proxy/models`。禁止手改其余键表（逐字誊写派生原则）。改后回读全文逐行核对除行 2 外无任何字节变化，并把改动前后 diff 写进回执。改动前先备份原文件到 `.scratch/extra_model_paths.host.bak`（仓外宿主文件，备份落仓内 `.scratch/`，回滚用）。

## 四、仓内改动

1. `models/extra_model_paths.yaml`：仅 `:6` 注释「网关相对目录（= gateway/models/<子目录>）」改「网关相对目录（= models/<子目录>）」。`:8` `diffusion_models: |` 键行、`base_path: .`、各键相对子目录名一律不触碰。
2. `.gitignore`：L18 `gateway/models/*` → `models/*`；L19 `!gateway/models/extra_model_paths.yaml` → `!models/extra_model_paths.yaml`。其余行不动。
3. 裁定翻新：新建 `.collab/architect/裁定翻新-票2-models落点-20261230.md`，标注 `TK-MAINT-GATEWAY-MODELS-UNIFIED-ADDRESSING-20261228-1` 与 `TK-MAINT-MMDMODELS-CENTRAL-20261222-1` 的落点由 `gateway/models/` 改 `models/`，本票为翻新依据。**禁止回改两件原票/原设计件**（历史件只读）。
4. 文档面：主理人现读已确认 `docs/`、`MANIFEST.md`、`gateway/*.py`、`tests/*.py` 均无 `gateway/models` 引用 → 本票无文档改动面。席位施工前自行复核一次；若复核发现新引用，只改现行表述、历史叙述保留，并在回执报出。

## 五、探活与验收（全程服务在场）

1. **junction 层实证（8 目录）**：对每个 junction 抽 1 个真实权重文件（优先各目录下最大文件），用宿主接口（经 8080 转发 `/object_info` 或宿主 `/system_stats` 后的模型列表接口）或等价 `os.path.isfile` 经 junction 路径验证命中。证据落回执：文件相对路径 + 命中结果。`/system_stats` 200 仅证明进程活着，不算寻址实证——必须有文件级命中证据。
2. **yaml 层**：仅回读宿主 yaml 行 2 为新值 + 除行 2 外无变化（见 §三.3）。不做"运行中生效"宣称。
3. **仓内验收命令**：
   - `git check-ignore -v models/checkpoints` 应命中 `models/*`；
   - `git ls-files models` 应仅 `models/extra_model_paths.yaml`；
   - `git status` 应仅含预期改动（R100 yaml + `.gitignore` + 新裁定件）；
   - `python -c "import yaml; d=yaml.safe_load(open('models/extra_model_paths.yaml',encoding='utf-8')); print(d['gateway']['base_path'], d['gateway']['is_default'])"` 应输出 `. True`（注：票面原验收命令取 `is_default`，仓内 yaml :5 有 `is_default: true`；宿主 yaml 无此键，两者口径不同，勿混）。
4. **搬后盘点对等**：对 `models` 全量 sha256 复核，与 `.scratch/MODELS-HOIST-before.sha256` 逐行比对（路径前缀 `gateway/models/` → `models/` 归一后应全等）。563 行全等才算通过；任一不等停手回报，不得自行"修复"（权重内容纯搬迁，禁止重压缩/转码/改名）。
5. **服务在场确认**：探活期间 1101/2001/3001 `/system_stats`、8080 `/health`、8787 均 200（在场探活，不重启）；一次分段实跑（`split_switch=true`）若能经 8080 正常完成则作为收尾证据，能完成则做、做不到须写明原因，不得伪造。

## 六、回滚（零停机可逆）

任一验收项失败即停手回滚，顺序：逐个 junction 重指回 `gateway/models/<名>` → 逐个子目录改名回 `gateway/models/<名>`（同卷 rename）→ 宿主 yaml 行 2 还原（用 `.scratch/extra_model_paths.host.bak`）→ 仓内 `git checkout -- .gitignore models/extra_model_paths.yaml` + `git mv` 还原跟踪件。回滚后按 §五.1/§五.3 复验恢复，方可报回滚完成。回滚决策席位自决，不等人类确认。

## 七、红线

- 不杀、不重启、不调看门狗、不动 `config.json`、不碰 `plugins/`、`gateway/` 内核代码、`data/`、`.keys/`、`data-defs/`、`archive/`、`.collab/` 历史件（除本派单新建的裁定翻新件）。
- 权重文件内容纯搬迁；禁止 `git add` 权重文件；禁止复制后删源（C 盘仅剩 64.45 GB ≪ 512.1 GB，复制峰值不可行，只许同卷 rename）。
- 凭据面零触碰；回执禁止回显任何 key 值；回执禁止贴全文，结论 + 路径 + 证据摘要。
- 施工提交：单提交 `git commit`（`git mv` 跟踪件 + `.gitignore` + yaml 注释 + 裁定翻新件），提交信息含票号；宿主 yaml 与 junction 为仓外物理改动，不进提交，回执单独列证据。
- 回执落 `.collab/returns/TK-STRUCT-MODELS-HOIST-20261230.md`，含：盘点行数/字节、逐 junction 重指记录（.Target 复读）、宿主 yaml diff、验收命令输出摘要、探活证据（分两层）、分段实跑结果、提交 hash。

## 八、预估

盘点约 10 分钟（可提前、只读）；改名 + 重指约 3–5 分钟；探活约 5 分钟；仓内改动与提交约 10 分钟。合计约 30 分钟，服务全程不停。
