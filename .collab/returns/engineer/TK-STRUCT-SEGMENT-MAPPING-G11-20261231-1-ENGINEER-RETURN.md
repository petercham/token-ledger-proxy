# 回流件：TK-STRUCT-SEGMENT-MAPPING-G11-20261231-1 施工回流

- 席位：工程席（g11-mapping-eng）
- 票：TK-STRUCT-SEGMENT-MAPPING-G11-20261231-1（G-11 段别与实例映射表）
- 施工依据：`.collab/architect/G-11-instance-segment-mapping-design-20261231.md` §四草案照录
- 日期：2026-12-31
- 结论：**完成**。diff 恰 `docs/STRUCTURE.md` 一件（纯增量 27 行），§七.8 已入；本票未提交 git。

## 前置核验读数

1. 施工前 grep `comfy-A|1101|2001|3001` 于 `docs/STRUCTURE.md`：**零命中**（防重复建表通过）。
2. 现读 §七.7：两列表（权威面 | 载体），文件止于 §七.7；§七.6 实为「包边界防漂移机检」，其末尾及 §七.74 行载「先查代码、后查文档」原则——草案对 §七.6 的引用口径属实，无误引。
3. 现读 `config.json` `backend_plugins[0].guard_entries` 与 `guard_services` 抽查，与设计草案逐行一致：
   - comfy-A：1101 / role D / use generation / enabled 1 / `start_comfyui.bat`
   - comfy-B：2001 / role T / use generation / enabled 1 / `start_comfyui_tv.bat`
   - comfy-V6：3001 / role V / use generation / enabled 1 / `start_comfyui_vae.bat`
   - comfy-1001：1001 / role dit / use video / enabled 0

## 施工内容

- §七.7 权威面表增一行：`| 段别与实例映射 | docs/STRUCTURE.md §七.8（门牌真值回 config.json guard_entries） |`（表末行后，列形一致）。
- §七.7 之后新增 §七.8「段别与实例映射表（G-11）」：照录设计草案——正文、主表三行（comfy-A 1101/D、comfy-B 2001/T、comfy-V6 3001/V）、非段别实例表（comfy-1001 1001/dit/video/0）、注记①～⑤。注记① T 全称口径照录「仓内无一处单行展开『T＝文本编码』全称——本表采用此口径，语义正文回上述指针」，未改写为确定性定义。
- 未改面：`config.json`、`gateway_tiers.yaml`、全部 `.py`、其他 `docs/` 件、仓根白名单文件、MANIFEST.md、tests/ 一律未触；未重启任何服务、未碰进程与凭据。

## 自检证据

1. `git diff --name-only`：恰 `docs/STRUCTURE.md` 一件。
2. `git diff --stat`：`docs/STRUCTURE.md | 27 +++++++++++++++++++++++++++`，`1 file changed, 27 insertions(+)`；`git diff` 人工通读为纯增量，仅 §七.7 一行 + §七.8 新增，无删除/改动其他段落。
3. grep `comfy-A` 命中 §七.8 主表；§七.7 权威面表含「段别与实例映射」行；§七.8 主表三行 + 非段别实例行 + 注记①～⑤齐全。

## 订正记录（QA 必改 1，2026-12-31）

- QA 验收结论件：`.collab/audits/QA-TK-STRUCT-SEGMENT-MAPPING-G11-20261231-1-20261231.md`（FAIL-带必改 1 条）。
- 必改 1：§七.8 注记⑤ 末句「档位表与 config 的 use 口径差异登记为发现项（§八）」——`docs/STRUCTURE.md` 章节止于 §七.8，无 §八，引用悬空；§八 属 G-11 设计件章节。
- 订正前读数：`…差异登记为发现项（§八），本表不裁定。`
- 订正后读数：`…差异登记为发现项（见 G-11 设计件 §八：`.collab/architect/G-11-instance-segment-mapping-design-20261231.md`），本表不裁定。`
- 订正范围：仅注记⑤该一处引用；§七.8 注记①～④ 与两表、§七.7 增行逐字未动。
- 订正后自检：`git diff --name-only` 恰 `docs/STRUCTURE.md` 一件；`git diff --stat` 仍为 `27 insertions(+)`；grep `（§八）` 于 STRUCTURE.md 零命中；未提交 git、未重启服务。
