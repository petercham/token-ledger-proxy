G13-SCATTER-DESIGN-REVERIFY: PASS

# G-13 散件清理设计件复验结论

- 复验席：QA（g13-scatter-design-reverify，只读复验，不施工、不改被验件、不重启服务）
- 被验件：`.collab/architect/G-13-scatter-cleanup-design-20261231.md`（115 行，含订正记录）
- 依据：盲审审计件 `.collab/audits/QA-G-13-SCATTER-DESIGN-20261231.md` §三 4 条必改
- 审法：逐条 grep/Read 设计件自报落点核实文字；关键事实（`selftest_switchctrl.py:408` 直读点、evidence/tests 计数、spike blob）现读复核
- 结论：**4 条必改全部闭合**。订正未引入新矛盾（重启口径四处现自洽：§〇 同窗原子、§2.3 本票不单独重启＋窗口外至多暂存态、§四 #3 探活前置＝换件窗口重启完成、§四 #7 施工不重启除换件窗口）。

---

## 一 逐条判定

### 必改 1 —— 写域漏订正 `tests/selftest_switchctrl.py:408`：**闭合**

- §三 写域表 L87 新增路径订正行：`tests/selftest_switchctrl.py:408` `os.path.join(PKG, "admin", "admin.js")` → `os.path.join(PKG, "web", "admin.js")`（含 PKG＝`plugins/comfy_split`、`:45` 锚点与 FileNotFoundError 说明）——与盲审「应改为哪」逐字对位。
- §四 #5（L99）增 `tests/selftest_switchctrl.py` 自跑全绿（S3g/S3h/S6a+ 断言在位）。
- §三末行 L91 改写为「`_ADMIN_DIR` 之外尚有测试册直读点 `selftest_switchctrl.py:408`，已列入写域；若施工再发现新读取点，停手报主理人，不得自行扩面」；L89 禁改行同步收窄为「`tests/selftest_*.py` 除上表 `selftest_switchctrl.py:408` 一行外禁改」——写域闭集自洽。
- 现读复核：`tests/selftest_switchctrl.py:408` 确为 `admin_js = open(os.path.join(PKG, "admin", "admin.js"), ...)`（S6a+ 静态 fetch 钉），设计件落点非空写，必改事实成立且订正对位。

### 必改 2 —— admin 重启口径矛盾＋验收 #2/#3 判据：**闭合**

- §〇 L9 已删「改后不重启即生效」，改写为「模块级常量，生效须进程重载——本票改动须与 8080 换件窗口同窗原子落盘（文件先迁、代码后改的中间态禁入）」。
- §2.3 L59「重启裁定」改写为「本票不单独重启；`git mv`＋代码改动须在主理人换件窗口同窗落盘，窗口外施工至多落「文件已迁＋代码已改但未探活」的暂存态，回流件须登记「待换件窗口探活」；验收 #3 的探活时点＝换件窗口重启 8080 之后；禁止文件先迁、代码后改的中间态」。
- §四 #2（L96）第三条判据改为 `grep -n '"admin")' plugins/comfy_split/split_gateway.py` 零命中（或 `grep -n '_ADMIN_DIR = '` 仅一行且值 `"web"`）——`"admin.html"`/`"admin.js"` 因 `.html`/`.js` 中缀不命中该字面、`admin/*` 注释无引号，判据不再误伤。
- §四 #3（L97）增「探活前置＝换件窗口重启 8080 完成」。
- 四处互相核对：§〇 同窗原子 ↔ §2.3 本票不单独重启＋暂存态 ↔ §四 #3 探活前置 ↔ §四 #7「施工全程不重启 8080（除主理人换件窗口）」——**不再自相矛盾**；§2.3 与 §四 #3 均保留「禁止中间态」约束，闭合。

### 必改 3 —— evidence 与 tests 计数漂移：**闭合**

- §一 L23 evidence 计数改为「现存 169 个文件，其中 67 个已跟踪、102 个未跟踪」。
- §2.2 验收口径 L43 改为「`tests/*.py` 计数由 50 件降至 49 件（全 `selftest_*.py`）；`tests/acceptance/sentcheck.py` 不动」。
- §四 #1（L95）增 `git ls-files -s .collab/evidence/spike_ws_bridge.py` blob 哈希 `fcb79f135ced...` 与迁前一致。
- 现读复核：`git ls-files -s tests/spike_ws_bridge.py` = `100644 fcb79f135cedeaebc2567fc015d0e751e7287087`；`git ls-files .collab/evidence` = 67；`git ls-files -o --exclude-standard .collab/evidence` = 102；`find .collab/evidence -type f` = 169；`ls tests/*.py` = 50；`ls tests/selftest_*.py` = 49。**订正值与现读全数一致**。

### 必改 4 —— docs png 引用面漏列 `.collab/` 历史件：**闭合**

- §一 #4（L18）补「`.collab/` 历史件 3 处（产品级文档新鲜度审计:43、治理盘点:51、G-12 回流件:22）不回改」——与盲审现读命中的三处同号同位。
- §2.4（L75）引用订正表后增「`.collab/` 既有件零回改，回流件登记「docs png 已迁至 `docs/assets/`」一行」。
- §三禁改行 L89「全部 `.collab/` 既有件」亦与之呼应，无矛盾。

---

## 二 附记

- 设计件订正记录（L107-115）逐条自述的落点与本复验逐行核实结果一致，无落点虚报。
- 盲审观察项 1、2、4 亦已采纳（§四 #1 `ls *.miora` 零命中、#4 `grep -c "docs/assets/" README.md` == 3、#3 回流登记「写面探活归下次换件窗口」）；观察项 3、5 非阻施工，不在本复验范围。
- 本复验仅确认 4 条必改闭合；不构成施工验收结论（施工后仍须按 §四 全清单独立验收）。
