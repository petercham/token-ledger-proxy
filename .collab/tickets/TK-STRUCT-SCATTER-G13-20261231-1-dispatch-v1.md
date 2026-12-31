# TK-STRUCT-SCATTER-G13-20261231-1 施工票（G-13 散件清理）

- 派单：主理人 · 2026-12-31
- 设计依据：`.collab/architect/G-13-scatter-cleanup-design-20261231.md`（115 行，含订正记录）
- 设计盲审：`.collab/audits/QA-G-13-SCATTER-DESIGN-20261231.md`（FAIL-带必改 4 条，已订正）
- 设计复验：`.collab/audits/QA-G-13-SCATTER-DESIGN-REVERIFY-20261231.md`（`G13-SCATTER-DESIGN-REVERIFY: PASS`，4 条必改全部闭合）
- 基线：HEAD `e318598`（G-3 已推送、ahead/behind 0:0）

## 一 任务（按设计件 §二 逐件处置，写域闭集照设计件 §三）

### 1. `.miora` 删除（先快照）
- 施工前先把仓根 `制定模块功能划分矩阵.miora` 原样复制快照到 `.scratch/G-13/`（临时工作物，不入链），回流件登记快照 sha256 与删除前字节数（441）。
- 然后删除该文件本体。删除不可复原——快照随票闭窗清理后即不可复原。

### 2. `tests/spike_ws_bridge.py` → `.collab/evidence/spike_ws_bridge.py`
- `git mv` 保留原名与跟踪状态（blob 哈希与迁前 `fcb79f135ced...` 一致）。
- 两处注释路径字面订正（各一行，仅改路径字面）：`gateway/collector_proxy.py:154`、`plugins/comfy_split/split_gateway.py:8489`：`tests/spike_ws_bridge.py` → `.collab/evidence/spike_ws_bridge.py`。
- `.collab/` 内历史引用（ADR-WSEQUIV、票 B-UNIGW-8188-HANDLER、治理盘点、收口登记）不回改；回流件登记一行"spike 已迁至 `.collab/evidence/`，旧路径指针为历史快照"。

### 3. `plugins/comfy_split/admin/` → `plugins/comfy_split/web/`
- `git mv` 整目录（admin.html、admin.js 保留跟踪、blob 不变）。
- 改 `plugins/comfy_split/split_gateway.py:7210` 一行：`_ADMIN_DIR` 的 `"admin"` → `"web"`。
- 改 `tests/selftest_switchctrl.py:408` 一行：`os.path.join(PKG, "admin", "admin.js")` → `os.path.join(PKG, "web", "admin.js")`。
- **同窗原子**：`git mv` 与代码改动同窗落盘，禁止文件先迁、代码后改的中间态；本票不单独重启 8080；窗口外施工至多落"文件已迁＋代码已改但未探活"的暂存态，回流件登记"待换件窗口探活"。若施工发现 `_ADMIN_DIR` 之外还有第二读取点（现读仅 `:7210` 定义、`:8331/:8333` 消费、`:408` 测试册），停手报主理人，不得自行扩面。

### 4. `docs/*.png` → `docs/assets/`
- `mkdir -p docs/assets`＋三件 `git mv`（monitor-hardware.png、monitor-ledger.png、savings-calculator.png，blob 哈希不变）。
- 引用订正：`README.md` 3 处（:14/:18/:172）、`MANIFEST.md` 6 处（:44/:45/:47/:310/:311/:337）：`docs/*.png` → `docs/assets/*.png`。
- 不改：`CHANGELOG.md:289/305`（历史条目）、`docs/STRUCTURE.md`（零改）、`.collab/` 既有件（零回改，回流件登记"docs png 已迁至 `docs/assets/`"一行）。

## 二 写域闭集（设计件 §三 原文）

| 类别 | 文件集 |
|---|---|
| 删除 | `制定模块功能划分矩阵.miora`（1 件） |
| `git mv` | `tests/spike_ws_bridge.py` → `.collab/evidence/spike_ws_bridge.py`；`plugins/comfy_split/admin/` → `plugins/comfy_split/web/`；三件 docs png → `docs/assets/` |
| 代码改动 | `plugins/comfy_split/split_gateway.py`：`:7210` `_ADMIN_DIR` `"admin"` → `"web"`（一行）；`:8489` 注释路径字面订正 |
| 注释订正 | `gateway/collector_proxy.py:154` 注释路径字面订正 |
| 测试订正 | `tests/selftest_switchctrl.py:408` 路径订正一行 |
| 引用订正 | `README.md` 3 处、`MANIFEST.md` 6 处 |
| 临时快照 | `.scratch/G-13/`（.miora 施工前快照，不入链） |
| **禁改** | `docs/STRUCTURE.md`、`plugins/comfy_split/plugin_declaration.py`、`CHANGELOG.md`、`docs/product-requirements.md`、全部 `.collab/` 既有件、全部 `tests/selftest_*.py`（除 `selftest_switchctrl.py:408` 一行）、全部路由注册（`:8411-8423`） |

写域外任何改动＝越界。

## 三 自测（施工席收尾必跑，输出落 `.scratch/G-13/selfcheck-20261231.txt`）

1. `git ls-files -s` 对拍：spike 新路径 blob `fcb79f135ced...`、admin 两件、docs 三 png 与迁前一致。
2. `grep -rn "tests/spike_ws_bridge" --include="*.py" gateway/ plugins/` 零命中。
3. `grep -n '"admin")' plugins/comfy_split/split_gateway.py` 零命中；`grep -n '_ADMIN_DIR = '` 仅一行且值 `"web"`。
4. `grep -rn "docs/\(monitor-hardware\|monitor-ledger\|savings-calculator\)\.png" README.md MANIFEST.md` 零命中；`grep -c "docs/assets/" README.md` == 3；`ls docs/assets/` 三件齐全。
5. `ls tests/*.py` 计数 49；`ls tests/selftest_*.py` 计数 49；`ls *.miora` 零命中。
6. `tests/selftest_switchctrl.py` 自跑全绿（S3g/S3h/S6a+ 断言在位）。
7. `python3 -m py_compile gateway/collector_proxy.py plugins/comfy_split/split_gateway.py` 通过。
8. `git status` 暂存集恰等于本票写域（git mv R 记录＋上述订正件＋`.collab/architect/G-13-scatter-cleanup-design-20261231.md`、盲审件、复验件、施工票面、回流件）。

## 四 交付

- 回流件：`.collab/returns/engineer/TK-STRUCT-SCATTER-G13-20261231-1-ENGINEER-RETURN.md`，含：逐件施工记录、`.miora` 快照 sha256＋字节数 441、迁移 blob 对拍结果、自测原始输出指针、暂存集清单、"待换件窗口探活"登记、"写面探活归下次换件窗口"登记、spike/docs png 历史指针登记。
- **不提交 git**（提交由主理人另派提交席统一收口）；不重启 8080/8787/1101/2001/3001；不接触任何凭据。
