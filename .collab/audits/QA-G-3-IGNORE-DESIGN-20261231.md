# QA 盲审：G-3 忽略规则修补设计件

G3-DESIGN-QA: PASS

- 审查对象：`.collab/architect/G-3-ignore-config-bak-pre-design-20261231.md`（94 行，10438 B，实读与派单一致）
- 审查席：QA（g3-ignore-qa），盲审：独立现读事实，未采信设计件自述；只读审查，未改 `.gitignore`、未摘索引、未删/移备份件、未重启服务、未碰凭据与 `config.json`。
- 审查基线：HEAD `791616e`（2026-12-31）；工作树状态仅未跟踪文档件，无在途施工 diff。
- 结论：设计事实与裁定成立，无必改项。以下逐项实读证据；观察项 3 条，非必改。

## 一、逐项核验（实读证据）

### 1. `.gitignore` 第 28 行与六件命中

- `cat -n .gitignore`：第 28 行 `*.bak-*`，无路径前缀；`grep -n 'pre' .gitignore` 零命中——无任何 `*.pre-*` 模式。属实。
- `git check-ignore -v` 六件：前 4 件 `.bak-*` 命中 `.gitignore:28:*.bak-*`（逐件 exit 0）；后 2 件 `.pre-*` 逐件 exit 1（零命中）。属实。
- 现状深度探针：`git check-ignore -v gateway/foo.pre-test` exit 1（未施工前预期零命中）；设计 §六.1 探针表述与新行裸模式语义一致，可检。

### 2. 六件备份（路径 / 字节 / mtime / 跟踪）

`stat` 实读与设计 §1.2 表逐件对等：

| # | 路径 | 字节 / mtime | 跟踪 |
|---|---|---|---|
| 1 | `config.json.bak-C2RENAME` | 7658 B / 2026-12-11 18:39 | 未跟踪 |
| 2 | `config.json.bak-TK-OPS-8` | 7508 B / 2026-12-03 19:02 | 未跟踪 |
| 3 | `config.json.bak-maxinflight10-20261221-12slotwin` | 11118 B / 2026-12-21 17:52 | 未跟踪 |
| 4 | `config.json.bak-maxinflight6-20261221` | 11117 B / 2026-12-21 15:52 | 未跟踪 |
| 5 | `config.json.pre-expviz-20261216` | 13066 B / 2026-12-16 05:51 | 已跟踪 |
| 6 | `.collab/config/seat-permissions.json.pre-batpy-inject-20261215` | 13094 B / 2026-12-15 08:15 | 已跟踪 |

`git ls-files | grep -E '\.(bak|pre)-'` 恰 2 件（第 5、6 件），无第三件。属实。

### 3. 引入提交：`83f08d8` 为 expviz 首次引入（非必改）

- `git cat-file -t`：`83f08d8`＝commit、`a1ee277`＝commit、`9eb0e2a`＝`fatal: Not a valid object name`。派单所引 `9eb0e2a` 非有效对象属实；设计 §1.3-2 订正为 `a1ee277` 成立。
- `git show --stat 83f08d8`：`config.json.pre-expviz-20261216 | 337 ++++`；`git show --name-status 83f08d8 -- <路径>`：`A`；`git log --diff-filter=A -- <路径>`（无 `--follow`）首行即 `83f08d8`。三路证据一致：**`83f08d8` 是该路径的首次引入提交**，设计 §1.2 / §三 引用属实。
- `a1ee277` 之于 expviz：`git log --follow --name-status -M` 显示 rename 链 `archive/config-bak/config.json.pre-wintitle-20261215 → … → config.json.pre-expviz-20261216`，`a1ee277` 是该链祖源（`A archive/config-bak/config.json.pre-wintitle-20261215`），非路径首次引入。故 `--follow --diff-filter=A` 首行 `a1ee277` 系跨 rename 链所致，不推翻 `83f08d8`。设计引用正确，**无须订正**，亦无需在 STRUCTURE.md §四 D-5 注记（同引 `83f08d8`）改动引用；施工订正 D-5 注记时保持该引用即可。
- `git log --follow --diff-filter=A` 第 6 件：`a1ee277`；`git show --name-status a1ee277` 第 6 件为 `A`。属实。

### 4. 裁定合理性

- 仅补 `*.pre-*` 一行：`*.bak-*` 已实测命中 4 件全仓，重复落行判红（§六.5 写域 `+2` 行）可检。属实、合理。
- 通用 vs `config*.pre-*` 限定：深度（第 6 件 `.collab/config/`）、非 config 先例（§5）、误伤可控（逃生口 `!path.pre-*` 预留未预设）三理由均有现读支撑，裁定通用成立。
- 已跟踪 2 件 `git rm --cached` 磁盘保留 vs 保留跟踪：§三 双保回滚价值（磁盘件＋历史链）与跟踪累积复现缺陷类理由成立；§五.2 写死 `git rm --cached` 不得带 `-r`、不得扩面；§七 风险登记写死不得误用 `git rm`（不带 `--cached`）。禁删口径三元组逐件对等可检。
- 未跟踪 4 件 `.bak-*` 磁盘不动：理由（规则层已闭合、移动收益零）成立。
- D-5：`docs/STRUCTURE.md` §四注记与 §七.6 表行双落点实读在位，均引 `83f08d8`、均记「12 行 ≠ 期望 11 行」。§四机检命令现跑实得 **12 行**。设计 §四「摘索引后回落恰十一行、期望值不变、两落点同提交订正」与现读一致；§五.3 将 `docs/STRUCTURE.md` 两落点限定为执行席写域，设计件本身未触 `docs/`（架构席写域不含 `docs/`），合规。

### 5. `.archive/config-bak/` 先例与落点订正

- `.archive/config-bak/` 实读 44 件（`ls` 与 `find -type f` 计数一致）；42 件命中 `\.(pre|bak)-`；非 config 件 `.pre-` 件实读在位：`auth-keys.json.pre-*`、`facade_keys.json.pre-*`、`start_comfyui*.bat.pre-*`、`ledger_watchdog.py.bak-*` 等。设计 §1.4「40 余件」属实。
- 仓根 `archive/` 不存在（`ls: cannot access 'archive'`），盘点 §⑥ G-3 所引 `archive/config-bak/` 落点已失效属实；设计订正为 `.archive/config-bak/` 且本票不向该目录移动任何件，成立。
- 盘点 §② L-04 原文实读：称 5 件「不匹配 `*.bak-*` 模式、`git ls-files` 核实 0 跟踪」——与现读不符（4 件命中第 28 行且未跟踪，第 5 件已跟踪），设计 §1.3-1 作废重述成立；盘点 §⑥ G-3「增补两行」订正为一行成立。

### 6. 验收清单可检性

§六 六条逐条可由施工/QA 现读验证：① `check-ignore -v` 六件＋深度探针；② `ls-files | grep -E '\.(bak|pre)-'` 输出为空＋`git status --short` 无 `.bak-`/`.pre-` 行；③ 磁盘三元组逐件对等＋`.archive/config-bak/` 件数对等（施工前基线可由本件 §1.2/§5 读数复算）；④ §四机检现跑恰十一行＋两落点文本一致；⑤ `git diff --stat` 恰 `.gitignore`（+2）＋`docs/STRUCTURE.md`（两落点）＋2 件索引删除；⑥ 禁动面哈希对等＋无重启记录。`git rm --cached` 不带 `-r` 与禁误用 `git rm` 已写死（§五.2、§七）。验收清单可检，成立。

### 7. 第 6 件性质判定

- 只判性质边界，未回显内容：`grep -c 'derived_from'` 实读命中 1 次，与设计「按文件名与头部 `derived_from` 结构字段判性质」一致；凭据面真源 `.keys/` 实读被 `.gitignore:9` 忽略且 `git ls-files .keys` 零跟踪。判为「配置快照（非凭据面）」可接受。
- 摘索引缩小暴露面：已跟踪件在仓库历史与任何 clone 中可见，摘索引后新 clone 不再含该件，磁盘原件保留回滚价值——「只缩小不扩大」成立。

## 二、观察项（非必改）

- O-1：§2.2-3「全仓现读 `.pre-` 命中集除 `.archive/` 外恰为本票 2 件」在全盘 `find -name '*.pre-*'` 口径下不严：另有 3 件位于 `.scratch/`（`config.json.pre-directleg.bak`、`config.json.pre-restore.bak`、`split_gateway.py.pre-g8`）。但 `.scratch/` 已被 `.gitignore:27` 整体忽略，通用 `*.pre-*` 命中其内文件不改变跟踪状态，不影响裁定；施工验收 §六.1 只以 6 件＋深度探针为准。建议（非必改）：施工票可将该句口径收窄为「受版本管理/未忽略面」表述，避免 QA 现读时误判。
- O-2：设计 §1.2 表行「`git log --follow` 核实」措辞对 expviz 件不够精确——`--follow` 链会溯至 rename 祖源 `a1ee277`，准确核实路径为 `git log --diff-filter=A`（无 follow）或 `git show --name-status 83f08d8`。结论（`83f08d8` 为首次引入）正确，仅核实方法表述可收窄。非必改。
- O-3：`.gitignore` 第 28 行后紧邻第 29 行 `.workbuddy/`，新增注释＋规则插入后编号顺延；设计 §2.1 称「新第 29–30 行」与 §1.1/§六.1 对第 28 行的引用在施工后将错位一行为注释位。验收以模式内容（`*.pre-*`）为准，不以行号为准，无影响。非必改。

## 三、结论

**PASS**。设计事实（基线读数、引入提交、盘点订正、D-5 双落点、`.archive/` 先例）与裁定（仅补一行、通用模式、摘索引磁盘保留、写域闭集、验收清单可检性）经独立现读全部成立；引入提交 `83f08d8` 经 `git show --stat`/`--name-status`/`--diff-filter=A` 三路定谳为首次引入，不构成必改。观察项 O-1～O-3 不阻施工。
