# S6b 判据面值滚新回执（QA 席 aggkey-qa）— admin.js fetch 调用位闭集钉

- 受命＝主理人派单（滚动 selftest_switchctrl.py 的 S6b 判据面值·tests/ 写权 QA 席）
- 租约写域＝tests/selftest_switchctrl.py（本票唯一代码面）＋本回流件；零 commit。

## 背景与施工前读数（现跑直证）

- 工程师席于管控页 admin.js 新增「校验」按钮逻辑：带输入 key fetch `GET /comfy/ports`（只读、零新增端点），用于校验 key 是否命中插件面册。admin.js 现势含两枚 fetch 调用位：①split-switch POST（既有）②/comfy/ports GET（新增校验）。
- 解释器谱系＝anaconda（`C:\ProgramData\anaconda3\python.exe`，aiohttp 在场谱系；仓缺省 `python` 无 aiohttp＝import 即中止，沿 ENV-MEMO-S2 在册谱系事实）。
- 施工前基线＝**22 passed / 1 failed**；唯一红＝S6b（旧判据「恰一枚 fetch 且必为 split-switch」被新校验调用位合法破面＝判据面值需滚新，非行为缺陷）。

## 施工内容（tests/selftest_switchctrl.py 单面）

1. **S6b 判据滚为「fetch 调用位闭集钉」**：
   - 闭集＝`{"/comfy/admin/split-switch", "/comfy/ports"}`——逐 fetch 行经 `fetch\(\s*["\']([^"\']+)["\']` 静态提取 path 字面，提取集须恰等于该两枚；`len(fetch_lines) == 2`；提取失败（动态拼接）记 `<dynamic>` 即判红＝动态拼接面不容 sneaking in。
   - 保留零 monitor/ext 面判据（`fetch("/monitor` / `fetch("/ext` 零在位）。
   - **/comfy/ports 只读判据**＝全件 `method`＋`POST` 同字样行位互证：method POST 字样行号须恰为 `split-switch 调用位行号 + 1`（现势 admin.js 写法：fetch( 行下一行 `method: "POST"`）＝method POST 只许挂在 split-switch 调用位上＝/comfy/ports 行零 POST 字样＝该面只读直证。
   - rec 描述文本同步滚新＝"S6b admin page: fetch call-site closed set = {/comfy/admin/split-switch (POST), /comfy/ports (GET)} (zero write aimed at monitor face)"。
2. 判据语义只滚面值闭集，零放宽「两面分治」精神；零裸 key 字面入 tests。

## 施工后读数

- 全册亲跑＝**23 passed / 0 failed**（S6a 两枚 monitor.js/ext.js 零 POST 调用位钉保持绿＝工程师席对 monitor 面零触核对在案 ✓）。
- 施工过程一次自校：初版 post_lines 同位断言（== [split_line]）对钉现势写法差一行，改为 split_line + 1 紧邻语义并如实登记（行位钉对现势 admin.js 排版敏度＝登记级观察，见下）。

## 登记级观察（不阻塞）

- post_lines==split_line+1 为行位紧邻钉：若工程师席将来调整 admin.js 排版（如 method 与 fetch 同行/换行重排），该行位钉可能需随滚。备选变体＝按「fetch 调用位区间内扫 method POST 字样」的块级提取，现势两调用位块形简单未采＝YAGNI，登记候滚。
- 若将来 admin.js 出现动态拼接 path 的 fetch（如 `fetch(BASE + path)`），本判据按设计判红（`<dynamic>`）＝届时须按票裁滚判据变体，勿在本判据面放行动态面。

## 交付清单

- `tests/selftest_switchctrl.py`（S6b 判据滚新·唯一代码面改动）
- 本回流件