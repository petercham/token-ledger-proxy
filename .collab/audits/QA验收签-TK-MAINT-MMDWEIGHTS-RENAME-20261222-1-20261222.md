# QA验收签-TK-MAINT-MMDWEIGHTS-RENAME-20261222-1 · 工程师席回流件独立验收（QA 席·沈得严·新鲜实例 mmdrename-qa）

- 日期＝2026-12-22 · 席位＝QA（独立验收·未参与本票实现）· 载体＝租约段＋B5 · 本件居 `.collab/audits/`（本席写域）
- 验收对象＝`.collab/returns/engineer/RTN-TK-MAINT-MMDWEIGHTS-RENAME-20261222-1-v1.md`（完成型回执·现读全文 58 行）
- 票面判据权威源＝`.collab/tickets/TK-MAINT-MMDWEIGHTS-RENAME-20261222-1-mmd-weights-rename.md` §③（现读全文）
- 载荷＝工作区未提交改动（票面纪律不 commit）＝ANCHOR `a11a89b` 现读吻合（`git rev-parse --short HEAD`）＝staged 面 M×3＋R×1 对 §② 五件闭集
- 验收方式＝全程只读＋两册测试独立复跑（parity 系统 python／termdom cu130 解释器）＋git 只读（diff/show/ls-files/hash-object）＋env.py 直跑；零 commit、零 stash、零文件改动（除本签）

## 总判定

**通过·签**（L1 交付级判定；附 1 黄项观察 H-1〔config.json 镜像滞后·他票写域〕＋3 项登记级观察，不构成退回输入）。

票面 §③ 六条判据：1/2/3/4/5/6 六枚全绿。工程师席自报读数（parity 59/0、termdom 233/0、四枚钉值、weights 段 81 枚恒等、rename 98% 在册）逐条独立复跑全数吻合，零照单全收项。过程注记（stash 对照/pop 复原/中途旧名残留即时改写）终态残留核验零残留（stash 链空＋活引用零命中双直证）。

## 判据逐项判定（现算＝逐处贴行）

### §③-1 历史保真 ＝ 绿

- `git diff HEAD -M --summary` 现读＝`rename gateway/plugins/comfy_split/{gateway_weights.yaml => mmd_weights.yaml} (98%)` 在册（与回执 §二-1 申报吻合）。
- `git diff --cached --name-status -M` 现读＝`R098` 状态在册（staged 面）。
- 不 commit 纪律下 `git log --follow` 不可用＝票面 §③-1 原文写 `git log --follow` 在册，主理人派工单已裁定口径改为 rename 检测直证（staged R＋-M summary 双在册＝改名记录可见性等价满足）。
- 注：rename 相似度 98%＝唯一差异头注 :1 一行（回执 §三申报吻合）。

### §③-2 活引用清零 ＝ 绿（附 H-1 镜像观察）

- `grep -rn "gateway_weights" gateway/ tests/ --exclude-dir=__pycache__` 现跑＝**exit 1 零命中**（与回执申报吻合；中途残留即时改写后终态零命中直证）。
- `GATEWAY_WEIGHTS` env 名恒等现读＝env.py :32/:36 两处＋comfy_gateway.py :461 注释一处＝C-1 不改前提兑现（用户裁定 2026-12-22 23:47 白纸在册·回执 §头）。
- 仓根扩扫（排除 .git/.collab/archive/.scratch/__pycache__）＝`config.json:274` 一枚残留＋三枚 config.json.bak-* 备份件（登记级）。见 H-1。

### §③-3 parity 全绿 ＝ 绿

- 系统 python 跑 `tests/selftest_comfy_split_parity.py` → **59 passed, 0 failed**（exit 0·与回执申报吻合）。
- P1 blob pin 十七枚全 PASS 直读＝四枚滚更钉值独立现算吻合：
  - env.py 钉 `86f35020…`＝`git hash-object` 现算 **86f35020e234d3e1bd7ed143244236f293dcd2ce** ✓
  - mmd_weights.yaml 钉 `507d61ad…`＝现算 **507d61ad4d5438e424919e6d229bde93b7be3b9c** ✓（回执 §二-3 申报 507d61ad…吻合）
  - comfy_gateway.py 钉 `3b0f21e2…`＝parity 判定 PASS（P1 双口径 raw/norm·LF 归一态命中）✓
  - plugin_declaration.json 钉 `c69f3899…`＝parity 判定 PASS（同上口径）✓
- 钉值注记：comfy_gateway.py/plugin_declaration.json 两枚工作区 raw hash-object（923f7f46…/e2fc2825…）与钉面值不等＝parity P1 采用 raw/norm 双口径（:685-687 现读 `h_raw == pin or h_norm == pin`·LF 归一态判定）＝钉值系 LF 归一口径在册（沿 :509/:522 先例注「LF 单态＝git hash-object 口径」）＝判定合法。

### §③-4 热改语义零变 ＝ 绿

- env.py 直跑（cd 插件目录 `python -c "import env; print(env.WEIGHTS_PATH)"`）：
  - 缺省＝`C:\Work\Projects\token-ledger-proxy\gateway\plugins\comfy_split\mmd_weights.yaml`（指向新名 ✓）
  - `GATEWAY_WEIGHTS=X:\tmp\custom_weights.yaml` 设 env 后＝`X:/tmp/custom_weights.yaml`（env 覆盖语义恒等 ✓·沿 TIERS_PATH 先例形制）
- env.py diff 逐行核＝:35 缺省字面改＋:31-33 注块随改（含原注路径失准勘正·票面 §②-2 候工程师席勘细面取建议案）＋随登票号一行；`_tier_window_s`/`_profile_raw`/`comfy_root` 函数体零触（diff 无函数体 hunk）＝热改即生效语义零变直证。

### §③-5 条目恒等 ＝ 绿

- `git show HEAD:gateway/plugins/comfy_split/gateway_weights.yaml` 的 `weights:` 段 vs 新文件 `weights:` 段 diff＝**零输出**（exit 0）。
- 行数对读＝旧段 82 行／新段 82 行（weights: 行＋81 枚 file 条目·`grep -c "file:"`＝81 现跑吻合）。
- 81 枚条目逐字恒等直证（与回执 §二-5 申报吻合）。

### §③-6 零行为改动 ＝ 绿

- comfy_gateway.py diff 逐 hunk 核＝**恰两 hunk 全为注释行**：
  - :459 段注块（Truth source 路径改名＋勘正·重排两行）
  - :664 段「族册 gateway_weights.yaml」→「族册 mmd_weights.yaml」
  - 四枚状态常量（_WEIGHTS_CACHE/_WEIGHTS_REJECT_STAMP/_WEIGHTS_ABSENT_STAMP/_WEIGHTS_OBSERVE_STAMP）/_weights_shape_ok 及准入腿/三 handler＝diff 零触直证。
- termdom 册（cu130 解释器 `C:\Work\ComfyUI-cu130\venv_cu130_sm120\Scripts\python.exe`）→ **233 passed, 0 failed**（与回执 §二-6 申报吻合）。
- plugin_declaration.json diff＝恰一 hunk＝:114 policy_books 数组第二元素改名；strategy_refs 余键（door_semantics/shape_policies）/余两元素（gateway_tiers.yaml/gateway_safety_lines.yaml）/DECLARATION_ATTACHMENTS 白名单零触直证。
- 回执 §二-6 如实登记项复核：系统默认 python 无 aiohttp 该册 import 期崩＝施工前后基线一致（stash 对照验证在册）＝非本票引入＝归因自洽（本席以 cu130 解释器跑全绿直证，未复跑 stash 对照）。

## 零越界核验（票面 §④ 写域闭集）

- staged 面＝M comfy_gateway.py／M env.py／R gateway_weights→mmd_weights（R098）／M plugin_declaration.json／M parity 册＝**恰 §② 五件闭集**·零越界。
- 兄弟册零触：`git diff HEAD --stat -- gateway_tiers.yaml gateway_safety_lines.yaml`＝**零输出**。
- 仓外件零触：deny_globs 三 ComfyUI 目录零触面（本票 diff 全在仓内）；现网进程零触（工程师席自证零杀零启·本席验收全程零进程操作）。
- 工作区其余 M/?? 件归属判定（越界排除）：
  - `.gitignore`（unstaged M·gateway/models/ 行）＋`tools/migrate-mmd-models.ps1`（untracked·23:48:39）＋`gateway/models/` 七子目录（23:47）＝**刀二 TK-MAINT-MMDMODELS-CENTRAL 并行票域**（RTN-TK-MAINT-MMDMODELS-CENTRAL 回流件在册·`.gitignore` 改动行内票号自指直证）＝非本票载荷。
  - `config.json`＝git-ignored（.gitignore:4 在册）·非 tracked 面改动·mtime 20:01:18 早于本票施工窗＝非本票触面。见 H-1。
  - `.collab/` 各 ?? 件＝他票在册产物（票面/设计稿/裁决件/证据件/回流件）＝非本票载荷。

## 过程注记终态残留核验

- stash 链：`git stash list`＝**空**（零残留·回执 §三「stash 链终态 0 残留验证在册」吻合）。
- 中途旧名残留即时改写：终态活引用零命中（§③-2 直证）＝改写兑现。
- pop 后 rename 对拆散复原：staged 面 R098 状态在册（§③-1 直证）＝复原兑现。

## 纪律自证（QA 席）

- 本席仅新落本件（`.collab/audits/` 写域闭集）；代码域/docs/票面/回流件零触碰；验收全程零 commit、零 add、零 stash、零文件改动。
- git 全程只读（diff/show/ls-files/hash-object/stash list）；测试实跑两册（parity 系统 python·termdom cu130 解释器）；env.py 直跑两拍（缺省＋env 覆盖）。
- 不引用账本外状态源；所有判据挂仓内现读锚（命令＋读数在册）。
- 判词归签字席沿册：本件＝QA 独立验收结论件（节点 4 判词面），状态机登记归主理 B2 `state-transition.py`，本席不碰 states.json。
- 投递前对账槽行＝不适用申明：本件零引用 claim 登记表实例件内主张（全部主张挂仓内现读锚＋git 历史直证＋本席亲跑读数），如实申报沿 KEYGATE/REFWIRE 先例句式。

## 观察登记汇总（黄 1·登记级 2·均非退回输入）

| # | 级别 | 内容 | 处置建议 |
|---|---|---|---|
| H-1 | 黄 | `config.json:274` 镜像 policy_books 数组第二元素仍为旧名 `gateway_weights.yaml`（申报件已改 `mmd_weights.yaml`）＝镜像滞后。config.json 属 git-ignored 运行面·票面 §④ 写域闭集未含 config.json＝非本票越界；沿 PLUGCARD 先例「config.json backend_plugins 与申报件同拍」义务＝镜像同步面滞后观察（内核装载真源为 config.json backend_plugins 热读腿·镜像滞后或致运行面申报件与申报件文件面值不一） | 候主理裁「运行树 config.json 镜像同步」一笔（沿 PLUGSEM/PLUGCARD 先例形制）；本签不阻断（票面写域闭集未含 config.json·工程师席未动合规） |
| OBS-1 | 登记 | 仓根三枚 `config.json.bak-*`／`config.json.pre-expviz-*` 备份件含旧名字面＝登记级历史备份零触面（票面 §①-4 登记级命中零触律在册） | 备查即可 |
| OBS-2 | 登记 | comfy_gateway.py/plugin_declaration.json 两枚钉值系 LF 归一口径（parity P1 raw/norm 双口径判定·工作区 raw hash 与钉面值不等但判定 PASS）＝沿 :509/:522 先例「LF 单态＝git hash-object 口径」在册 | 备查即可 |

（QA 验收签·通过·完·状态机登记候主理 B2 面）