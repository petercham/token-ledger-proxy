G13-SCATTER-DESIGN-QA: FAIL-带必改

# G-13 散件清理设计件盲审审计结论

- 审计席：QA（g13-scatter-design-qa2，接续上一席零落盘，独立现读）
- 被审件：`.collab/architect/G-13-scatter-cleanup-design-20261231.md`（104 行，2026-12-31）
- 审法：盲审——不采信设计件现读结论，逐项自行现读核实（命令＋结果摘要见 §二）
- 结论：**FAIL-带必改**。四件裁定大体自洽，但存在 1 处漏订正的现读引用面（使写域闭集不闭合）、1 处重启口径自相矛盾（与 §〇 结论冲突、验收 #3 的探活时点无定义）、2 处验收清单计数/判据错误（按现状即判红）。

---

## 二 逐项现读证据（命令＋结果摘要）

### 2.1 §一 的 4 件现态

| 件 | 现读命令 | 结果 | 与设计件对照 |
|---|---|---|---|
| `.miora` | `git ls-files --error-unmatch` / `stat -c%s` / `python3` 读前 200 字节 | 441 字节；`error: pathspec ... did not match`（未跟踪）；首 4 字节 `01010201`，内嵌 `0015d6d4-4ca7-4fd0-805e-82f5ed822b91`，`Page 1` 标记在 offset 57 | 一致。文件名引用面：`grep -rn "制定模块功能划分矩阵" README.md MANIFEST.md docs/ gateway/ plugins/ tests/` 零命中（全仓 grep 因 `.git` 扫描超时未完，但生产面＋文档面已核零） |
| `tests/spike_ws_bridge.py` | `git ls-files -s` / `stat` / 文件头 | `100644 fcb79f135ced...`，16,895 字节；文件头 B-UNIGW-8188-HANDLER-20261215 S-3「spike＝不入产码路径」 | 一致 |
| spike 引用面 | `grep -rn "spike_ws_bridge" --include="*.py" .`（Grep 工具） | 仅 2 处：`plugins/comfy_split/split_gateway.py:8489`、`gateway/collector_proxy.py:154`；`grep -rn "import spike\|from spike" gateway plugins tests --include="*.py"` 零命中 | 一致（除两处注释外无 import） |
| `plugins/comfy_split/admin/` | `git ls-files -s` / `stat` | `admin.html` 4,924 字节（blob `2728356d`）、`admin.js` 5,604 字节（blob `b594c515`），均已跟踪 | 一致。旧路径 `gateway/plugins/*`：`git ls-files` 零命中（已提升失效） |
| `docs/*.png` | `git ls-files -s docs/*.png` | 三件均已跟踪（`monitor-hardware.png` `1ffd133f`、`monitor-ledger.png` `debf7b69`、`savings-calculator.png` `3b2c070e`） | 一致 |
| docs png 引用面 | `grep -rn` 三文件名（`*.{md,py,html,js,json,yaml,yml,txt}`） | `README.md:14/18/172`、`MANIFEST.md:44/45/47/310/311/337`、`CHANGELOG.md:289/305`；另 `.collab/` 两件历史件（产品级文档新鲜度审计:43、治理盘点:51）＋回流件 1 处 | 设计件「全仓 grep 零漏」表述不完整：`.collab/` 历史件未列，但其「只增不改不回改」处置与 spike 的 .collab 引用同理，可补一句登记即可（见必改 4） |

### 2.2 admin 运行时服务方式

- `grep -rn "_ADMIN_DIR"` 全仓：**仅** `split_gateway.py:7210` 定义、`:8331/:8333` 两处消费（`h_admin_page` 内 `open(os.path.join(_ADMIN_DIR, "admin.html"/"admin.js"))`）；`:7209` 为注释。**无第二读取点**，设计件 §三末行与 §2.3 定谳成立。
- `h_admin_page`（`:8322`）每请求现读两文件，`except` 分支返回 500 `admin_asset_missing`（`:8335-8340`）；`__BOOT__` 注入 `split_switch` JSON。路由 `app.router.add_get("/comfy/admin", h_admin_page)` 在 `:8423`，与设计件一致。
- **新增现读命中（设计件未见）**：`tests/selftest_switchctrl.py:408` `open(os.path.join(PKG, "admin", "admin.js"))`（`PKG = plugins/comfy_split`，`:45`），且 `tests/` 内 `"admin"` 字面唯一命中即此一行；`selftest_switchctrl.py:289-299` S3g/S3h 对 GET /comfy/admin 的 200＋BOOT 注入断言（经 `_build_app` 装载、读 `_ADMIN_DIR`）。**admin 目录名是测试册的直接路径依赖**——见必改 1。

### 2.3 落位先例

- `.collab/evidence/`：`find` 现存 **169** 个文件（设计件写 148）；`git ls-files` **67** 个已跟踪（一致）；未跟踪 **102**（设计件写 81；`git ls-files -o --exclude-standard`）。`git check-ignore .collab/evidence/*` exit 1 无命中——可 `git mv` 入链，设计件该结论成立，但计数漂移（见必改 3）。
- 仓根无 `web/`（`ls -d web` 报错）；`monitor/` 在岗且含 `monitor.html/js/css`，先例成立。
- `.gitignore:11` `.archive/` 整体忽略（一致）；`.scratch/` 在 `.gitignore:27` 命中——设计件 §2.1 快照落 `.scratch/G-13/` 不入链成立。

### 2.4 处置表与写域闭集

- 四件裁定（删 .miora / spike 迁 evidence / admin 迁 web / png 迁 assets）方向自洽；spike「tests 计数 50→49」口径经现读订正：`ls tests/*.py` = 50 件（含 spike＋49 枚 `selftest_*.py`），迁后 `selftest_*.py` 仍 49、`tests/*.py` 变 49（见必改 3）。
- `plugin_declaration.py` 搜 `admin|spike`：仅 `/comfy/admin/...` 路由字面与写面注释，无 admin 目录路径登记——§2.3「零 plugin_declaration.py」成立。
- `docs/STRUCTURE.md`：`:12` docs 区「截图配图」类别语义、`:63`「14 件 `.md`＋3 张截图」——设计件「STRUCTURE.md 零改动」成立（png 仍在 `docs/` 子树）。插件 `.py` 计数现读 `git ls-files "plugins/comfy_split/*.py"` = 17，`web/` 非 `.py` 不影响，§2.3 理由成立。
- **写域闭集不闭合**：见必改 1（switchctrl 未列）。

### 2.5 §四验收清单可执行性

| # | 判据 | 现读判定 |
|---|---|---|
| 1 | 6 件新路径 blob 哈希逐一一致；.miora 不在 `git status` | 可复算（`git ls-files -s` 对拍迁前哈希）。**但 `.miora` 删除后不出现于 `git status` 本就是未跟踪件的删除——判据正确但需补 `ls *.miora` 零命中**（见观察项） |
| 2 | grep 零命中三条 | 前两条可复算；第三条 `grep -rn "comfy_split/admin\|\"admin\"" plugins/comfy_split/split_gateway.py` **会误伤**：`:7209` 注释含「admin/* 写面」字面、`:8331/:8333` 含 `"admin.html"`/`"admin.js"`——按字面写死判据施工后仍有命中（见必改 2） |
| 3 | admin 探活 GET 200＋BOOT 注入 | 与 §2.3「不重启」矛盾：`_ADMIN_DIR` 模块级常量（`:7210`），改完不重载不生效；文件先迁而代码后改的中间态必 500（设计件自认）。探活时点须以「主理人换件窗口重启后」写死，§2.3 现行「不重启」表述与 §〇「改后不重启即生效」直接冲突（见必改 2） |
| 4 | README 三图新路径存在＋`ls docs/assets/` 三件 | 可复算。建议补 `grep -c "docs/assets/" README.md` == 3 |
| 5 | `selftest_*.py` 计数 49 不变；`from \.` 零命中 | 现读：`ls tests/selftest_*.py` = 49（一致）；`grep -rn "from \." gateway/ plugins/` 零命中（一致）。但判据未覆盖 admin 迁后 `selftest_switchctrl.py` 必须随订正——否则该册直接 FileNotFoundError（见必改 1） |
| 6 | 回流件含快照 sha256＋441；`.scratch/G-13/` 快照在位 | 可复算（`.scratch/` 已 gitignore）。建议验收加 `sha256sum .scratch/G-13/*.miora` 与回流登记值对拍 |
| 7 | 全程不重启 8080（除换件窗口） | 与 #3 的换件窗口重启并存，需写死「施工提交与重启同窗原子」——设计件 §2.3 已写「同窗原子」但 §四 #3/#7 未回引该约束（见必改 2） |

### 2.6 悬空引用与计数漂移

- 行号核对：`split_gateway.py:7210`（定义）、`:8322`（`h_admin_page`）、`:8423`（路由）、`:8489`（spike 注释）、`collector_proxy.py:154`（spike 注释）、`README.md:14/18/172`、`MANIFEST.md:44/45/47/310/311/337`、`CHANGELOG.md:289/305`、`.gitignore:11/27`——全部现读命中，无悬空。
- 计数漂移：① `.collab/evidence/` 现存 169（设计件 148）、未跟踪 102（设计件 81）——已跟踪 67 一致；② `tests/` 现状为 50 件 `*.py`（49 枚 `selftest_*.py`＋spike），设计件 §2.2 验收口径「由 50 件降至 49 件（全 `selftest_*.py`＋`acceptance/sentcheck.py`）」措辞错位——`acceptance/sentcheck.py` 不在 `tests/*.py` 计数内，迁后 `tests/*.py` 为 49（全 `selftest_*.py`），见必改 3。

---

## 三 必改项（逐条：错在哪、应改为哪）

### 必改 1 —— 写域漏订正 `tests/selftest_switchctrl.py:408`（写域闭集不闭合）

- **错在哪**：设计件 §2.3/§三 把 admin 迁 `web/` 的写域定为「`git mv`＋`split_gateway.py:7210` 一行」，并在 §四 #5 声称「`selftest_*.py` 计数 49 件不变」即可；但现读 `tests/selftest_switchctrl.py:408` 直读 `os.path.join(PKG, "admin", "admin.js")`（`PKG=plugins/comfy_split`，`:45`），admin 目录改名后该册 `open()` 必抛 `FileNotFoundError`，S6a+ 静态 fetch 钉全红。设计件全文未检索 `tests/` 内 `"admin"` 引用面。
- **应改为哪**：§三 写域表新增一行「注释/路径订正：`tests/selftest_switchctrl.py:408` `os.path.join(PKG, "admin", "admin.js")` → `os.path.join(PKG, "web", "admin.js")`」；§四 #5 增「`tests/selftest_switchctrl.py` 自跑全绿（S3g/S3h/S6a+ 断言在位）」；§三末行「第二读取点」句改为「`_ADMIN_DIR` 之外尚有测试册直读点 `selftest_switchctrl.py:408`，已列入写域；若施工再发现新读取点，停手报主理人」。

### 必改 2 —— admin 重启口径自相矛盾＋验收 #2/#3 判据写死错误

- **错在哪**：三处互相打架——① §〇「改后不重启即生效」；② §2.3「重启裁定：不重启……改为施工后须由主理人按既有换件窗口重启 8080 后探活」；③ §四 #3 以「换件窗口后」为探活前置。现读事实：`_ADMIN_DIR` 是模块级常量（`:7210`），改完不重载不生效；文件先迁代码后改的中间态 `GET /comfy/admin` 必 500 `admin_asset_missing`（设计件自认 `:8335-8340`）。「不重启」与「重启后探活」不能并存为施工裁定——要么本票不含重启、探活验收挂起至换件窗口，要么本票含换件窗口。另 §四 #2 第三条 grep 判据按字面误伤：`:7209` 注释含 `admin/*`、`:8331/:8333` 含 `"admin.html"`/`"admin.js"`，施工后仍命中，非零。
- **应改为哪**：§〇 删除「改后不重启即生效」，改写为「唯一需改代码的动作是 `_ADMIN_DIR` 一行；模块级常量，生效须进程重载——本票改动须与 8080 换件窗口同窗原子落盘（文件先迁、代码后改的中间态禁入）」；§2.3「重启裁定：不重启」改写为「重启裁定：本票不单独重启；`git mv`＋代码改动须在主理人换件窗口同窗落盘，窗口外施工至多落「文件已迁＋代码已改但未探活」的暂存态，且回流件须登记「待换件窗口探活」；验收 #3 的探活时点＝换件窗口重启 8080 之后」；§四 #2 第三条判据改为 `grep -n '"admin")' plugins/comfy_split/split_gateway.py` 零命中（或 `grep -n '_ADMIN_DIR = ' ...` 仅一行且值 `"web"`）；§四 #3 增「探活前置＝换件窗口重启完成」。

### 必改 3 —— 计数漂移：evidence 与 tests 计数口径

- **错在哪**：① §一「`.collab/evidence/` 现存 148 个文件，其中 67 个已跟踪、81 个未跟踪」——现读 `find` 169 个、`git ls-files` 67 个已跟踪、`git ls-files -o --exclude-standard` 102 个未跟踪（67＋102＝169）；② §2.2 验收口径「`tests/` 计数由 50 件降至 49 件（全 `selftest_*.py`＋`acceptance/sentcheck.py`）」——`acceptance/sentcheck.py` 在 `tests/acceptance/` 子目录，不计入 `tests/*.py`（现读 `ls tests/*.py`＝50：49 枚 `selftest_*.py`＋spike）；迁后 `tests/*.py`＝49（全 `selftest_*.py`）。
- **应改为哪**：§一 evidence 计数改为「现存 169 个文件，其中 67 个已跟踪、102 个未跟踪」；§2.2 验收口径改为「`tests/*.py` 计数由 50 件降至 49 件（全 `selftest_*.py`）；`tests/acceptance/sentcheck.py` 不动」；§四 #1 增「`git ls-files -s .collab/evidence/spike_ws_bridge.py` blob 哈希 `fcb79f135ced...` 与迁前一致」。

### 必改 4 —— docs png 引用面漏列 `.collab/` 历史件（「全仓 grep 零漏」不实）

- **错在哪**：§一 #4 称「引用面（全仓 grep 零漏）」只列 README/MANIFEST/CHANGELOG，但现读 `grep` 三文件名命中 `.collab/architect/产品级文档新鲜度审计-20261216.md:43`、`.collab/architect/治理盘点-落盘错位与分包模块划分-20261230.md:51`、`.collab/returns/engineer/TK-STRUCT-STRUCTURE-EXPAND-G12-20261231-1-ENGINEER-RETURN.md:22` 三处历史件。处置（只增不改不回改）与 spike 的 .collab 引用同理，但设计件未登记，施工回流件会漏记「旧路径指针为历史快照」。
- **应改为哪**：§一 #4 补「`.collab/` 历史件 3 处（产品级文档新鲜度审计:43、治理盘点:51、G-12 回流件:22）不回改」；§2.4 引用订正表后增一行「`.collab/` 既有件零回改，回流件登记「docs png 已迁至 `docs/assets/`」一行」。

---

## 四 观察项（非阻施工）

1. §四 #1「`.miora` 不在 `git status`」判据对未跟踪件删除成立，但建议加 `ls *.miora` 零命中＋回流件登记删除前字节 441（设计件 §2.1 已要求登记 sha256，与 §四 #6 一致）。
2. §四 #4 建议补 `grep -c "docs/assets/" README.md` == 3（现读 `README.md:14/18/172` 三处均 `docs/*.png`）。
3. §四 #3 POST 写面「不在本票实测写」处置可接受（GET 200 为在岗证据），但建议回流件登记「写面探活归下次换件窗口」以防验收口径被误读为写面已验。
4. §2.3 落点理由（插件内 `web/` 不建顶层）现读支撑成立（仓根无 `web/`、`monitor/` 前端先例）；若主理人坚持顶层 `web/`，§五 未决项已写扩面要求，可接受。
5. §一 #1「全仓 grep 文件名零命中」仅覆盖生产面＋文档面（全仓 grep 因 `.git` 扫描超时未完）；现读证据表明无引用，风险低。

---

## 五 结论

**G13-SCATTER-DESIGN-QA: FAIL-带必改** —— 4 条必改（写域漏 `selftest_switchctrl.py:408` / admin 重启口径矛盾＋验收 #2 #3 判据 / evidence 与 tests 计数漂移 / docs png 引用面漏列 .collab 历史件）。闭合后可 PASS。
