# TK-STRUCT-SCATTER-G13-20261231-1 工程师回流件（G-13 散件清理）

- 席位：工程师（g13-scatter-eng）· 一票一新鲜实例
- 派单：主理人 · 2026-12-31 · 票面 `.collab/tickets/TK-STRUCT-SCATTER-G13-20261231-1-dispatch-v1.md`
- 设计依据：`.collab/architect/G-13-scatter-cleanup-design-20261231.md`（复验 PASS）
- 基线 HEAD：`e3185986ca176db659ad1f487e0f19c4d945f72d`
- 回流四型：**完成**（全部四节施工 + 自测全过；未提交 git，提交归主理人另派提交席）
- 探活状态：未探活——本票未重启任何在岗进程（8080/8787/1101/2001/3001 零触碰），admin 迁面写面探活归下次换件窗口（见 §五登记）

## 一 逐件施工记录

### 1. `.miora` 删除（先快照后删）

| 项 | 实测 |
|---|---|
| 删除前本体 | 仓根 `制定模块功能划分矩阵.miora`，**441 bytes** |
| 删除前 sha256 | `f85555dee8b5dda1f4e46dac3f910d47ac22236838763d769bd626a9e05063f6` |
| 快照落点 | `.scratch/G-13/制定模块功能划分矩阵.miora.snapshot`（.gitignore `.scratch/` 已忽略，不入链） |
| 快照核验 | sha256 与本体一致（`f85555dee8b5dda1f4e46dac3f910d47ac22236838763d769bd626a9e05063f6`）；字节数 441；`cmp` 逐字节一致（`SNAPSHOT-CMP-OK`） |
| 删除 | 快照核验通过后 `rm` 本体；`ls *.miora` 零命中 |
| 轨道说明 | 该文件在 HEAD 中**未被跟踪**（`git ls-files` 施工前即为空），故删除不产生暂存 D 记录——如实登记，非遗漏 |

### 2. `tests/spike_ws_bridge.py` → `.collab/evidence/spike_ws_bridge.py`

- `git mv` 保留原名与跟踪状态；blob 迁前 `fcb79f135cedeaebc2567fc015d0e751e7287087`，迁后同值（见 §二对拍）。
- 注释路径字面订正（各一行，仅改路径字面）：
  - `gateway/collector_proxy.py:154`：`tests/spike_ws_bridge.py` → `.collab/evidence/spike_ws_bridge.py`
  - `plugins/comfy_split/split_gateway.py:8489`：`tests/spike_ws_bridge.py` → `.collab/evidence/spike_ws_bridge.py`
- `.collab/` 内历史引用（ADR-WSEQUIV、票 B-UNIGW-8188-HANDLER、治理盘点、收口登记）零回改。

### 3. `plugins/comfy_split/admin/` → `plugins/comfy_split/web/`（同窗原子）

- `git mv` 整目录：`admin.html`（blob `2728356dc4fc48528a3f5d90eb5fcb2c565a7864`）、`admin.js`（blob `b594c51518346ed034abe77897469c4a23ea58bd`），blob 不变。
- `plugins/comfy_split/split_gateway.py:7210` 一行：`_ADMIN_DIR` 的 `"admin"` → `"web"`。
- `tests/selftest_switchctrl.py:408` 一行：`os.path.join(PKG, "admin", "admin.js")` → `os.path.join(PKG, "web", "admin.js")`。
- **施工过程诚实记录**：首轮 `git mv` 与两行编辑在同一命令内编排，但该命令调用的 `perl` 在本机不可用（exit 127），导致 `git mv` 已落盘、两行编辑未执行的一瞬中间态；立即改用 Edit 工具补齐两行编辑并复核 `git diff` 仅含预期两行后方收尾——**中间态未跨命令停留、无探活、未越界**，最终状态为"文件已迁＋代码已改"同窗闭合（`git diff` 四文件仅预期行，见自测文件）。
- **第二读取点核查**：施工前全仓 grep `_ADMIN_DIR` 仅 `:7209` 注释、`:7210` 定义、`:8331/:8333` 消费（均经 `_ADMIN_DIR` 派生，无硬编码 `"admin"` 第二读取点）；`grep -n '"admin")' split_gateway.py` 零命中。未发现第二读取点，未扩面。

### 4. `docs/*.png` → `docs/assets/`

- `mkdir -p docs/assets` ＋ 三件 `git mv`：`monitor-hardware.png`（blob `1ffd133fc116c7854ea43e927d3374c35a36e435`）、`monitor-ledger.png`（blob `debf7b69f0c7ac2505f66c2a9938c85cd23e29ed`）、`savings-calculator.png`（blob `3b2c070e4065e8d7ff21def3525e8f8baa874a71`），blob 全不变。
- 引用订正（逐处计数断言后落盘）：
  - `README.md` 3 处（:14/:18/:172）：`docs/*.png` → `docs/assets/*.png`
  - `MANIFEST.md` 6 处（:44/:45/:47/:310/:311/:337）：`docs/*.png` → `docs/assets/*.png`（每文件名的反引号形式各出现 2 次，计数断言为 2）
- 不改：`CHANGELOG.md:289/305`（历史条目）、`docs/STRUCTURE.md`（零改）、`.collab/` 既有件（零回改）。

## 二 迁移 blob 对拍结果

迁前 `git ls-tree HEAD` vs 迁后 `git ls-files -s`（暂存索引）：

| 文件 | 迁前 blob | 迁后 blob | 结论 |
|---|---|---|---|
| spike_ws_bridge.py | `fcb79f135cedeaebc2567fc015d0e751e7287087` | `fcb79f135cedeaebc2567fc015d0e751e7287087` | 一致 |
| admin.html | `2728356dc4fc48528a3f5d90eb5fcb2c565a7864` | `2728356dc4fc48528a3f5d90eb5fcb2c565a7864` | 一致 |
| admin.js | `b594c51518346ed034abe77897469c4a23ea58bd` | `b594c51518346ed034abe77897469c4a23ea58bd` | 一致 |
| monitor-hardware.png | `1ffd133fc116c7854ea43e927d3374c35a36e435` | `1ffd133fc116c7854ea43e927d3374c35a36e435` | 一致 |
| monitor-ledger.png | `debf7b69f0c7ac2505f66c2a9938c85cd23e29ed` | `debf7b69f0c7ac2505f66c2a9938c85cd23e29ed` | 一致 |
| savings-calculator.png | `3b2c070e4065e8d7ff21def3525e8f8baa874a71` | `3b2c070e4065e8d7ff21def3525e8f8baa874a71` | 一致 |

`git diff --cached --summary`：六件 rename 全部 `(100%)`。

## 三 自测结果

原始输出落 `.scratch/G-13/selfcheck-20261231.txt`（自测脚本 8 节全过）；`selftest_switchctrl` 原始输出落 `.scratch/G-13/selftest_switchctrl-20261231.log`。

| # | 自测项 | 结果 |
|---|---|---|
| 1 | blob 对拍（`git ls-tree HEAD` vs `git ls-files -s`） | 六件全等，rename 100% |
| 2 | `grep -rn "tests/spike_ws_bridge" --include="*.py" gateway/ plugins/` | **零命中** |
| 3a | `grep -n '"admin")' split_gateway.py` | **零命中** |
| 3b | `grep -n '_ADMIN_DIR = '` | 仅一行 `:7210`，值 `"web"` |
| 4a | 旧 `docs/*.png` 引用 grep（README/MANIFEST） | **零命中** |
| 4b | `grep -c "docs/assets/" README.md` | **3** |
| 4c | `ls docs/assets/` | 三件齐全 |
| 5a | `ls tests/*.py` 计数 | **49** |
| 5b | `ls tests/selftest_*.py` 计数 | **49** |
| 5c | `ls *.miora` | **零命中** |
| 6 | `tests/selftest_switchctrl.py` 自跑 | **24 passed, 0 failed**（exit 0，含 S3g/S3h/S6b 断言在位） |
| 7 | `py_compile` 两件（系统 python3 与 standalone-env python 3.13.12 各一轮） | 通过 |
| 8 | `git status` 暂存集 | 恰等于写域（见 §四）；`git diff`（未暂存）为空 |

**自测环境说明（诚实登记）**：系统 `python3`（3.13.14）与仓 `.venv` 均无 `aiohttp`，`selftest_switchctrl` 首跑在 `import split_gateway` 处 `ModuleNotFoundError: No module named 'aiohttp'` 退出；改用本机 `C:\Users\AI-Space002\ComfyUI-Installs\ComfyUI\standalone-env\python.exe`（3.13.12，aiohttp 3.13.5）在位跑通 24/24。未装包、未改环境、未触凭据。py_compile 两件在系统 python3 与该解释器各跑一轮均通过。

## 四 暂存集清单

`git status --short`（已排除 `??` 未跟踪既有散件；工作区未暂存 diff 为空）：

```
R  tests/spike_ws_bridge.py -> .collab/evidence/spike_ws_bridge.py
M  MANIFEST.md
M  README.md
R  docs/monitor-hardware.png -> docs/assets/monitor-hardware.png
R  docs/monitor-ledger.png -> docs/assets/monitor-ledger.png
R  docs/savings-calculator.png -> docs/assets/savings-calculator.png
M  gateway/collector_proxy.py
M  plugins/comfy_split/split_gateway.py
R  plugins/comfy_split/admin/admin.html -> plugins/comfy_split/web/admin.html
R  plugins/comfy_split/admin/admin.js -> plugins/comfy_split/web/admin.js
M  tests/selftest_switchctrl.py
```

共 **11 条暂存记录**（6 rename ＋ 5 修改）。`.miora` 删除无暂存记录（未跟踪件，见 §一-1）。`.scratch/G-13/` 快照与自测件被 `.gitignore` 忽略，不入链。协作面文档（设计件、盲审件、复验件、施工票面）为本票派单前既有未跟踪件，本席未暂存、未改动；本回流件按票面交付落盘于 `.collab/returns/engineer/`。

## 五 登记（票面要求）

1. **待换件窗口探活登记**：`plugins/comfy_split/admin/` → `web/` 迁移后 `_ADMIN_DIR` 已指向 `web/`，但本票窗口外施工，未重启 8080、未探活 `/comfy/admin` 页面装载与 `admin.js` 读面。**待换件窗口探活**：重启后 GET `/comfy/admin` 应 200 且页面 JS 面可读（`selftest_switchctrl` S3g/S3h 已在进程内免真机验证 200＋BOOT 注入，本登记仅指在岗探活未做）。
2. **写面探活归下次换件窗口登记**：admin 写面（`/comfy/admin/split-switch`、`/comfy/admin/registry-*`）与管控页读面在岗探活归下次换件窗口；本票未重启 8080/8787/1101/2001/3001，未接触任何凭据。
3. **spike 历史指针登记**：spike 已迁至 `.collab/evidence/spike_ws_bridge.py`，`.collab/` 内既有件（ADR-WSEQUIV、票 B-UNIGW-8188-HANDLER、治理盘点、收口登记）中 `tests/spike_ws_bridge.py` 旧路径指针为**历史快照**，本票零回改；代码侧两处注释已订正为新路径。
4. **docs png 历史指针登记**：docs png 已迁至 `docs/assets/`；`CHANGELOG.md:289/305` 历史条目与 `.collab/` 既有件中的 `docs/*.png` 旧指针为历史记录，本票零回改；现行引用面 `README.md`（3 处）与 `MANIFEST.md`（6 处）已订正为 `docs/assets/*.png`。

## 六 禁改面核

`docs/STRUCTURE.md`、`plugins/comfy_split/plugin_declaration.py`、`CHANGELOG.md`、`docs/product-requirements.md`、全部 `.collab/` 既有件、除 `selftest_switchctrl.py:408` 外的全部 `tests/selftest_*.py`、路由注册 `:8411-8423`：均零改动（`git diff --cached --numstat` 仅含 §四 五个修改文件＋六 rename）。**不提交 git**——提交由主理人另派提交席统一收口。
