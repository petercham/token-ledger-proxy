# G-13 散件清理设计件

- 编号：G-13（治理盘点 `.collab/architect/治理盘点-落盘错位与分包模块划分-20261230.md` §⑥）
- 架构席设计 · 2026-12-31 · 只出设计，不施工
- 基线现读：HEAD `e318598`（G-3 闭合后）；主理人派单现读基线已逐项复核一致，复核结果见 §一。

## 〇 一句话结论

四件均可纯文件操作闭合，唯一需改代码的动作是 `_ADMIN_DIR` 一行读取路径；模块级常量，生效须进程重载——本票改动须与 8080 换件窗口同窗原子落盘（文件先迁、代码后改的中间态禁入）；spike 用 `git mv` 迁入 `.collab/evidence/` 保留跟踪；.miora 删除（先快照）；docs 图片 `git mv` 入 `docs/assets/` 并订正 3 处引用面。写域闭集见 §三，验收清单见 §四。

## 一 现读核实结果（设计依据，全部为 2026-12-31 现读）

| # | 件 | 现态 |
|---|---|---|
| 1 | `制定模块功能划分矩阵.miora` | 仓根**未跟踪**（`git ls-files --error-unmatch` 失败），441 字节。二进制：首字节 `01 01 02 01`，内嵌会话 UUID `0015d6d4-4ca7-4fd0-805e-82f5ed822b91`（即本团 session id），随后 `Page 1` 标记——Miora 文档本体，文本不可回读。全仓 grep 文件名零命中（无引用）。盘点 L-17。 |
| 2 | `tests/spike_ws_bridge.py` | **已跟踪**（`100644 fcb79f1`），16,895 字节。文件头自述 B-UNIGW-8188-HANDLER-20261215 S-3 先行验证件、「spike＝不入产码路径」。代码引用面：仅两处**注释指针**——`gateway/collector_proxy.py:154`、`plugins/comfy_split/split_gateway.py:8489`（「形制真源＝tests/spike_ws_bridge.py W3（已过闸）」）；**无任何 `import spike`**（全仓 `--include=*.py` 实跑零命中）。`.collab/` 引用面：ADR-WSEQUIV、票 B-UNIGW-8188-HANDLER §S-3、治理盘点 L-16、两枚收口登记。`tests/` 现 49 件 `selftest_*.py`＋本件＋`tests/acceptance/sentcheck.py`。 |
| 3 | `plugins/comfy_split/admin/` | `admin.html`（4,924 字节）、`admin.js`（5,604 字节），均**已跟踪**。旧路径 `gateway/plugins/comfy_split/admin/` 已随票 1（`19adcdd`）提升失效。**运行时服务方式（关键未核实项，已定谳）**：见 §三。 |
| 4 | `docs/*.png` | `monitor-hardware.png`、`monitor-ledger.png`、`savings-calculator.png`，均**已跟踪**。引用面（全仓 grep 零漏）：`README.md:14/18/172`（相对路径 `docs/*.png`）、`MANIFEST.md:44/45/47`（§2 清单行）＋`MANIFEST.md:310/311/337`（§2.15/§2.17 来源行）、`CHANGELOG.md:289/305`（历史条目）；`.collab/` 历史件 3 处（产品级文档新鲜度审计:43、治理盘点:51、G-12 回流件:22）不回改。 |

落位先例核实：

- `.archive/` 已整体 gitignore（`.gitignore:11`，票 5），磁盘保留 `config-bak/` 一目录——先例为「整目录摘索引、磁盘保留」，但其内容是**已跟踪过的历史件**；.miora 从未跟踪过，无索引可摘。
- `.collab/evidence/` 现存 169 个文件，其中 67 个已跟踪、102 个未跟踪（G-14 批量入链前置 G-4/G-5/G-6）；`git check-ignore` 无命中——**该目录不被忽略，可正常 `git mv` 入链**。盘点称「约 88 件未跟踪」与现读 102 件有小差（时间差），不影响裁定。
- 仓根无 `web/`；`monitor/` 前端件（`monitor.html`/`monitor.js`/`monitor.css`）先例为「前端件就近插件/域目录」，非顶层分面。

## 二 逐件处置表（裁定）

### 2.1 `.miora` —— **删除**（施工前先快照）

裁定：删除，不归档。

- 理由：① 从未跟踪，无版本历史可回溯；② 二进制（Miora 格式），文本回读通道不存在——「归档保留」只剩一份无意义的 441 字节二进制躺在 `.archive/`，与 `config-bak/` 的「可复原配置」性质不同；③ 全仓零引用，内容与当前结构无任何指针关系；④ 盘点 L-17 建议「归档或删除」，删除为更干净的一侧。
- 约束：**删除不可复原**。施工前须把该文件原样复制快照到 `.scratch/G-13/`（临时工作物落位），并在回流件登记快照 sha256 与删除前字节数（441）。若施工后发现确需复原，只能从 `.scratch/G-13/` 快照取回——快照随票闭窗清理后即不可复原，此约束须在施工票 §② 白纸。
- 写域：仅该文件本体（`rm`）＋`.scratch/G-13/` 快照（临时，不入链）。零代码、零引用订正。

### 2.2 `tests/spike_ws_bridge.py` —— **`git mv` 迁入 `.collab/evidence/`，保留原文件名与跟踪状态**

裁定：迁入，不删除。

- 理由：① 已跟踪，`git mv` 保留历史链最稳妥，删除会断裂 ADR-WSEQUIV 等引用面所指的「已过闸验证件」回溯链；② 内容是 S-3 三要件（W1/W2/W3）的唯一可执行证据，`collector_proxy.py:154` 与 `split_gateway.py:8489` 两处注释指针把它标为「形制真源」，删后指针悬空；③ `.collab/evidence/` 是证据件既定落位，且不被 gitignore（现读核实），`git mv` 可直接入链，不受 G-14 批量入链射程制约（G-14 管的是未跟踪件，本件已跟踪，迁后仍已跟踪）。
- 落点：`.collab/evidence/spike_ws_bridge.py`（保留原名——ADR-WSEQUIV、两处代码注释、票面均以此名指代，改名反而要四处订正）。
- **引用订正（必做）**：两处代码注释的路径字面 `tests/spike_ws_bridge.py` → `.collab/evidence/spike_ws_bridge.py`（`collector_proxy.py:154`、`split_gateway.py:8489`，各一行注释，仅改路径字面，语义零变）。`.collab/` 内引用（ADR-WSEQUIV:6/70、票 B-UNIGW-8188-HANDLER:53/70、治理盘点:47/83、两枚收口登记）为历史/审计件，**不回改**（只增不改原则），但施工回流件须登记「spike 已迁至 `.collab/evidence/`，旧路径指针为历史快照」一行。
- 验收口径：`git ls-files` 显示新路径且 blob 哈希与迁前 `fcb79f1` 一致；`grep -rn "tests/spike_ws_bridge" --include="*.py" gateway/ plugins/` 零命中；`tests/*.py` 计数由 50 件降至 49 件（全 `selftest_*.py`）；`tests/acceptance/sentcheck.py` 不动。

### 2.3 `plugins/comfy_split/admin/` —— **迁入 `plugins/comfy_split/web/`，改 `_ADMIN_DIR` 一行**

裁定：插件内 `web/` 分面，不建仓根顶层 `web/`。

**运行时服务方式定谳（关键未核实项）**：`split_gateway.py:7210`：

```python
_ADMIN_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "admin")
```

`h_admin_page`（`split_gateway.py:8322`）每请求 `open(os.path.join(_ADMIN_DIR, "admin.html"))` 与 `admin.js`，内联注入 `/*__BOOT__*/null` 与 `__ADMIN_JS__` 后返回 HTML；路由 `app.router.add_get("/comfy/admin", h_admin_page)`（`:8423`）。即：**静态文件读文件、每请求现读、非硬编码、非独立服务**。结论：搬迁**必须同步改代码**，否则 `GET /comfy/admin` 立即 500（`admin_asset_missing`，`:8335-8340`）。改动点唯一：`:7210` 的 `"admin"` → `"web"`。

- 落点裁定：`plugins/comfy_split/web/`。理由：① 插件包自包含——`_ADMIN_DIR` 本就以 `__file__` 派生、注释明写「插件自家目录」；② 仓根顶层 `web/` 会与 `monitor/`（前端件就近域目录先例）形成双轨，`monitor/` 不在 `web/`，admin 单独抽顶层无聚合意义；③ 盘点建议的「独立 `web/` 分面」在插件内以 `web/` 子目录满足「分面」语义（与 `admin/` 同级子目录、与 17 枚 `.py` 分开），且零写域扩面——STRUCTURE.md §五 `plugins/` 行与 §七.1 包域声明（17 枚 `.py` 计数）均不受影响（`web/` 非 `.py`，不计入）。
- 操作：`git mv plugins/comfy_split/admin plugins/comfy_split/web`（整目录，保留跟踪）＋改 `split_gateway.py:7210` 一行。
- **重启裁定：本票不单独重启。** `_ADMIN_DIR` 是模块级常量，改后需进程重载才生效；`git mv`＋代码改动须在主理人换件窗口同窗落盘，窗口外施工至多落「文件已迁＋代码已改但未探活」的暂存态，回流件须登记「待换件窗口探活」；验收 #3 的探活时点＝换件窗口重启 8080 之后。**禁止文件先迁、代码后改的中间态**（中间态 `GET /comfy/admin` 必 500）。施工票须写死「同窗原子」。
- 写域：`plugins/comfy_split/admin/` → `plugins/comfy_split/web/`（`git mv`）＋`split_gateway.py:7210` 一行。零 STRUCTURE.md、零 `plugin_declaration.py`（申报面未登记 admin 路径，现读核实）。

### 2.4 `docs/*.png` —— **`git mv` 迁入 `docs/assets/`，订正引用面**

裁定：迁入 `docs/assets/`。

- 操作：`mkdir -p docs/assets` ＋三件 `git mv`（保留跟踪、blob 哈希不变）。
- 引用订正（必做，逐件）：

| 文件 | 行 | 订正 |
|---|---|---|
| `README.md` | 14、18、172 | `docs/monitor-hardware.png` 等 → `docs/assets/monitor-hardware.png` 等（3 处） |
| `MANIFEST.md` | 44、45、47 | §2 清单行路径 `docs/*.png` → `docs/assets/*.png`（3 处） |
| `MANIFEST.md` | 310、311、337 | §2.15/§2.17 来源行路径同上（3 处） |

- **不改**：`CHANGELOG.md:289/305` 为历史条目（2026-11-05/11-17 事件记录），只增不改原则，保留旧路径字面；验收 grep 时须区分「现行引用面零旧路径」与「CHANGELOG 历史行豁免」。`docs/STRUCTURE.md:12/63` 的 docs 行描述「截图配图」为类别语义，无具体路径，**不改**；§五 `docs/` 行计数「14 件 `.md`＋3 张截图」口径不变（截图仍在 `docs/` 子树下，`ls docs/` 计数口径不变，子目录不改变计数语义）——**STRUCTURE.md 零改动**。`.collab/` 既有件零回改，回流件登记「docs png 已迁至 `docs/assets/`」一行。
- 验收口径：`grep -rn "docs/\(monitor-hardware\|monitor-ledger\|savings-calculator\)\.png" README.md MANIFEST.md` 零命中；`docs/assets/` 三件 blob 哈希与迁前一致；`ls docs/assets/` 三件齐全。

## 三 写域闭集（施工票照此定边界）

| 类别 | 文件集 |
|---|---|
| 删除 | `制定模块功能划分矩阵.miora`（1 件） |
| `git mv` | `tests/spike_ws_bridge.py` → `.collab/evidence/spike_ws_bridge.py`；`plugins/comfy_split/admin/` → `plugins/comfy_split/web/`；`docs/monitor-hardware.png`、`docs/monitor-ledger.png`、`docs/savings-calculator.png` → `docs/assets/` |
| 代码改动 | `plugins/comfy_split/split_gateway.py`：`:7210` `_ADMIN_DIR` `"admin"` → `"web"`（一行）；`:8489` 注释路径字面订正（spike 新址） |
| 注释订正 | `gateway/collector_proxy.py:154` 注释路径字面订正（spike 新址） |
| 引用订正 | `README.md` 3 处、`MANIFEST.md` 6 处（docs/assets 新址） |
| 路径订正 | `tests/selftest_switchctrl.py:408` `os.path.join(PKG, "admin", "admin.js")` → `os.path.join(PKG, "web", "admin.js")`（PKG＝`plugins/comfy_split`，`:45`；admin 迁 `web/` 后该册必 FileNotFoundError） |
| 临时快照 | `.scratch/G-13/`（.miora 施工前快照，不入链） |
| **禁改** | `docs/STRUCTURE.md`、`plugins/comfy_split/plugin_declaration.py`、`CHANGELOG.md`、`docs/product-requirements.md`、全部 `.collab/` 既有件、全部路由注册（`:8411-8423`）；`tests/selftest_*.py` 除上表 `selftest_switchctrl.py:408` 一行外禁改 |

施工席写域外任何改动＝越界。`_ADMIN_DIR` 之外尚有测试册直读点 `selftest_switchctrl.py:408`，已列入写域；若施工再发现新读取点，停手报主理人，不得自行扩面。

## 四 验收清单（供 QA 盲审与施工验收）

1. **跟踪保留**：`git ls-files` 显示 6 件新路径（spike 1＋admin 2＋docs png 3），blob 哈希与迁前逐一一致；`.miora` 不在 `git status`（未跟踪删除后消失）；`ls *.miora` 零命中；`git ls-files -s .collab/evidence/spike_ws_bridge.py` blob 哈希 `fcb79f135ced...` 与迁前一致。
2. **引用零失效**：`grep -rn "tests/spike_ws_bridge" --include="*.py" gateway/ plugins/` 零命中；`grep -rn "docs/\(monitor-hardware\|monitor-ledger\|savings-calculator\)\.png" README.md MANIFEST.md` 零命中；`grep -n '"admin")' plugins/comfy_split/split_gateway.py` 零命中（或 `grep -n '_ADMIN_DIR = '` 仅一行且值 `"web"`）。
3. **admin 探活**（探活前置＝换件窗口重启 8080 完成）：`GET /comfy/admin` 返回 200 且响应体含 `/*__BOOT__*/` 已注入的 `split_switch` JSON（非 500 `admin_asset_missing`）；`POST /comfy/admin/split-switch` 写面行为不变（不在本票实测写，探活只读 GET 即可——写面断服务红线以 GET 200 为在岗证据，写面实测归后续换件验收）；回流件登记「写面探活归下次换件窗口」。
4. **docs 渲染**：`README.md` 三张图新路径文件存在；`ls docs/assets/` 三件齐全；`grep -c "docs/assets/" README.md` == 3。
5. **无回归**：`tests/` 内 `selftest_*.py` 计数 49 件不变；`tests/selftest_switchctrl.py` 自跑全绿（S3g/S3h/S6a+ 断言在位）；`grep -rn "from \\." gateway/ plugins/` 零命中不变（本票未动 import 面）。
6. **快照登记**：回流件含 .miora 施工前快照 sha256 与字节数 441，`.scratch/G-13/` 快照在位。
7. **服务安全**：施工全程不重启 8080（除主理人换件窗口），无凭据接触。

## 五 未决项

- 无阻塞未决。两项口径已在设计内定死：① admin 落点 `plugins/comfy_split/web/`（非仓根 `web/`）——若主理人坚持顶层 `web/`，须另行修订本设计（`_ADMIN_DIR` 改为绝对派生或相对 `../../web`，且 STRUCTURE.md §五/§七.1 须同步扩面，写域扩大）；② spike 迁入 `.collab/evidence/` 不入 G-14 射程（已跟踪件），若主理人裁定 `.collab/` 全部件统一 G-14 批量入链，本件 `git mv` 的入链时机须与 G-14 对齐——现读 `.collab/evidence/` 已有 67 件已跟踪，`git mv` 入链与 G-14 互不冲突，默认按本设计执行。

## 订正记录

2026-12-31 依 QA 盲审 `.collab/audits/QA-G-13-SCATTER-DESIGN-20261231.md`（`G13-SCATTER-DESIGN-QA: FAIL-带必改`）4 条必改就地订正（原文件改，不另起 v2）：

- 必改 1：§三写域表新增 `tests/selftest_switchctrl.py:408` 路径订正行（`"admin"` → `"web"`）；§四 #5 增 `selftest_switchctrl.py` 自跑全绿；§三末行改为「`_ADMIN_DIR` 之外尚有测试册直读点 `selftest_switchctrl.py:408`，已列入写域；若施工再发现新读取点，停手报主理人」。
- 必改 2：§〇删「改后不重启即生效」，改写为模块级常量生效须进程重载、同窗原子落盘；§2.3「重启裁定：不重启」改写为本票不单独重启、窗口外至多暂存态、探活时点＝换件窗口重启后；§四 #2 第三条判据改 `grep -n '"admin")' …` 零命中（或 `_ADMIN_DIR = ` 仅一行值 `"web"`）；§四 #3 增「探活前置＝换件窗口重启完成」。
- 必改 3：§一 `.collab/evidence/` 计数改为 169 个文件（67 已跟踪、102 未跟踪）；§2.2 验收口径改为 `tests/*.py` 计数 50→49 件（全 `selftest_*.py`）、`tests/acceptance/sentcheck.py` 不动；§四 #1 增 `git ls-files -s` blob 哈希 `fcb79f135ced...` 一致。
- 必改 4：§一 #4 补 `.collab/` 历史件 3 处不回改；§2.4 引用订正表后增 `.collab/` 既有件零回改、回流件登记一行。
- 观察项采纳：§四 #1 补 `ls *.miora` 零命中、#4 补 `grep -c "docs/assets/" README.md` == 3、#3 回流登记「写面探活归下次换件窗口」。
