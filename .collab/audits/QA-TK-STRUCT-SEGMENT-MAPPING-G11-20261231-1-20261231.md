# QA 独立验收结论：TK-STRUCT-SEGMENT-MAPPING-G11-20261231-1（G-11 段别与实例映射表）

G11-MAPPING-QA: FAIL-带必改

- 席位：QA 席（g11-mapping-qa2）
- 验收对象：工作树 `docs/STRUCTURE.md` 未提交 diff（施工席 g11-mapping-eng 回流件）
- 设计件：`.collab/architect/G-11-instance-segment-mapping-design-20261231.md`（盲审 PASS）
- 验收方式：独立现读，不采信施工席自报；2026-12-31

## 逐条核验（设计 §七 8 条 + 主理人疑点）

1. **diff 射程（§七-7）— 通过**：`git diff --name-only` 恰 `docs/STRUCTURE.md` 一件；`git diff --numstat`＝27 insertions / 0 deletions；逐行通读为纯增量：§七.7 权威面表 +1 行（第 127 行）、§七.7 之后新增 §七.8 子节（第 131 行起），无其他段落改动，G-12 的 §一～§七.7 内容零触。`git diff -- tests/ MANIFEST.md` 空。
2. **§七.8 与设计 §四草案逐字比对（§七-1/2/3/4/5/6）— 通过**：机械比对（§七.8 起至文件尾 vs 设计 §四 fenced 草案）：逐字 MATCH，主表三行（comfy-A 1101/D、comfy-B 2001/T、comfy-V6 3001/V）、非段别实例表（comfy-1001 1001/dit/video/0）、注记①～⑤ 全部照录无删改；§七.7 新增行与设计 §四末行逐字一致。
3. **config.json 现读对位（§七-1/2）— 通过**：`backend_plugins[0].guard_entries` 三行逐字段对位（名/端口/role/use/enabled/launch 脚本名 `start_comfyui*.bat`）；`guard_services` comfy-1001（1001/dit/video/0，Pro5000 与 LLM 共卡）对位。§七-2 Pro5000 共卡注记在位。
4. **gateway_tiers.yaml 现读（§七-3/4/5）— 通过**：3001 在任一档位表缺位（仅 1101/2001/1001）；gen-image 2001 `vport: null`（行 33，语义注记行 10-11、23-32）；`local-split`（行 41-50）hosts A(D)/B(T+V) 双 vport null，仅历史注记未与现行三分并列；1001 在 gen-image 档内（行 39，vport 1001）与 config use=video/enabled=0 并存，处置如实。
5. **行号引用属实性 — 通过**：`split_gateway.py:139-147`（D/T/V 段别注＋URL 默认 1101/2001/3001）；`cond_split.py:2`（T 图 TE）；`stage_timing.py:15`（TE / 采样 / VAE 解码 / 封装压片）；`gateway_tiers.yaml:10-11, 23-32, 41-50` 行号均对位。注记①「仓内无一处单行展开 T＝文本编码」经 grep 复核属实（`文本编码` 全仓仅命中 §七.8 本表两处）；§七.6 引用准确（§七.6 实为「包边界防漂移机检」，其「先查代码后查文档」原则在位）。
6. **落后 grep（§七-8）— 通过**：`comfy-A` 命中 §七.8 主表（第 140 行）；§七.7 权威面表含段别映射行。

## 必改（1 条）

**必改 1 — 注记⑤「（§八）」悬空引用（位置：`docs/STRUCTURE.md` §七.8 注记⑤，第 155 行）**

问题：注记⑤称「档位表与 config 的 use 口径差异登记为发现项（§八）」。现读 `docs/STRUCTURE.md` 顶层章节：`## 一`～`## 七`，§七 子节止于 §七.8——**全文件无 §八**。该引用指向不存在的章节，读者无法定位发现项去向。设计件 §八（发现项 1）确有此登记，但 STRUCTURE.md 内裸写「（§八）」未指明所指文件，属悬空引用。

订正方向（二选一，择一即可）：(a) 改为指向设计件全路径，如「登记为发现项（设计件 `.collab/architect/G-11-instance-segment-mapping-design-20261231.md` §八）」；或 (b) 去掉章节引用，改述为「登记于 G-11 设计件 §八」。订正后保持注记⑤其余口径不动（不裁定、不并列）。

注：其余 6 条核验通过；必改 1 条订正后可复验（仅需 grep §八 引用复核 + diff 仍为纯增量）。本票纯文档，无需探活、未改代码/配置/服务。
