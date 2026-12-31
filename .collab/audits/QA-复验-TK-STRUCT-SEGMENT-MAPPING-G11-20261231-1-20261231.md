G11-MAPPING-QA-REVERIFY: PASS

# QA 复验结论：G-11 必改 1 订正（TK-STRUCT-SEGMENT-MAPPING-G11-20261231-1）

- 复验对象：工作树 `docs/STRUCTURE.md`（未提交），订正 §七.8 注记⑤ 悬空引用。
- 原验收结论件：`.collab/audits/QA-TK-STRUCT-SEGMENT-MAPPING-G11-20261231-1-20261231.md`（FAIL-带必改 1）。
- 施工回流件：`.collab/returns/engineer/TK-STRUCT-SEGMENT-MAPPING-G11-20261231-1-ENGINEER-RETURN.md`（订正记录已追加）。
- 复验方式：独立现读，边界只读（未改任何文件、未重启服务、未碰凭据）。

## 1. 必改 1 闭合核验 — 闭合

- 现读 `docs/STRUCTURE.md:155` 注记⑤全文：末句已改为「档位表与 config 的 use 口径差异登记为发现项（见 G-11 设计件 §八：`.collab/architect/G-11-instance-segment-mapping-design-20261231.md`），本表不裁定。」悬空「（§八）」已清除；`grep -c "（§八）" docs/STRUCTURE.md` = 0（exit 1）。
- 引用目标属实：现读设计件 `G-11-instance-segment-mapping-design-20261231.md:90` 确有「## 八、发现项与未决（超出本票射程，如实登记，不裁定）」；第 1 条（行 92）登记的正是 `gateway_tiers.yaml` `gen-image` instances 含 1001（vport 1001）而 `config.json` `comfy-1001` use=video、enabled=0 的档位表与 config use 口径差异发现项。

## 2. 订正零副作用 — 零副作用

- `git diff --name-only` 恰 `docs/STRUCTURE.md` 一件；`git diff --stat`：`1 file changed, 27 insertions(+)`，diff 全文为纯增量（无 `-` 删除行），§七.8 两表、注记①～④、标题、§七.7 新增行（行 127）均在岗，订正仅限注记⑤引用一处。未提交 git、未重启服务。

## 3. 抽查未漂移 — 命中

- `comfy-A` 命中 `docs/STRUCTURE.md:140`（§七.8 首表 D 段行）；§七.7 权威面表含段别映射行（行 127）。

## 结论

G11-MAPPING-QA-REVERIFY: PASS — 必改 1 闭合，订正零副作用。结论归签字席按表 2-3 落账，本件为 QA 复验事实面。
