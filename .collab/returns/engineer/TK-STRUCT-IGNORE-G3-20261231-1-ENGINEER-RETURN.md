# 回流件：G-3 忽略规则修补（TK-STRUCT-IGNORE-G3-20261231-1）

- 回流类型：**完成**
- 施工席：工程师席（g3-ignore-eng）
- 日期：2026-12-31
- 设计依据：`.collab/architect/G-3-ignore-config-bak-pre-design-20261231.md`；盲审：`.collab/audits/QA-G-3-IGNORE-DESIGN-20261231.md`（PASS，无必改，O-1～O-3 不阻施工）
- 基线 HEAD：`791616e`（施工前现读）；本票不提交 git（提交由主理人另派提交席）
- 施工前快照：`.scratch/G-3/pre-snapshot-20261231.txt`；施工后自检原始输出：`.scratch/G-3/post-selfcheck-20261231.txt`

## 结论

`.gitignore` +2 行（注释＋`*.pre-*`，紧邻第 28 行 `*.bak-*` 之后）；2 件 `.pre-*` 摘索引、磁盘保留；`docs/STRUCTURE.md` 两落点订正 D-5 为已闭合；§四机检回落恰十一行；写域闭集（`.gitignore`＋`docs/STRUCTURE.md`＋2 件索引删除），无第四件。闭集之外零触：未改 `config.json` / `config.json.example` / `.collab/config/seat-permissions.json`（现行件）与任何配置/服务，未删/移动 6 件磁盘件，未碰 `.archive/`、代码与 `tests/`、凭据面 `.keys/`，未重启任何服务。

## 施工前基线（现读，非记忆）

- 6 件三元组（路径 / 字节 / epoch 秒 mtime）：`config.json.bak-C2RENAME` 7658 / 1796985589；`config.json.bak-TK-OPS-8` 7508 / 1796295733；`config.json.bak-maxinflight10-20261221-12slotwin` 11118 / 1797846769；`config.json.bak-maxinflight6-20261221` 11117 / 1797839539；`config.json.pre-expviz-20261216` 13066 / 1797371515；`.collab/config/seat-permissions.json.pre-batpy-inject-20261215` 13094 / 1797293703。
- `.archive/config-bak/` 件数：44（`find -type f` 与 `ls -A` 一致）。
- 禁动面哈希（sha256）：`config.json` `f8e5020f…94d15a`；`config.json.example` `f60a7675…01ee1e`；`.collab/config/seat-permissions.json` `ba7f3162…44d2b6`（回流件仅记前缀，完整值见快照件）。
- §四机检现跑：**12 行**；`git ls-files | grep -E '\.(bak|pre)-'` 恰 2 件（上述 2 件 `.pre-*`）；`check-ignore -v` 1–4 命中 `:28:*.bak-*`，5–6 零命中、深度探针零命中。

## 施工动作

1. `.gitignore`：仅 +2 行，紧邻第 28 行 `*.bak-*` 之后（现第 29–30 行），`*.bak-*` 不动、其余行零触、无重复落行。
2. `git rm --cached`（无 `-r`）仅两件：`config.json.pre-expviz-20261216`、`.collab/config/seat-permissions.json.pre-batpy-inject-20261215`；磁盘件施工后 `ls -l` 在位（13066 B / 13094 B，mtime 不变）。
3. `docs/STRUCTURE.md` 仅两落点：§四 D-5 注记（:49）保留历史登记、改为已闭合记录（G-3 2026-12-31 随本提交摘索引、磁盘保留、机检回十一行、期望值不变；**未引用本提交哈希**）；§七.6 D-5 表行（:112）改为「11 行，D-5 已闭合（G-3）」口径。其余段落零触（`git diff` 通读确认仅两处单行替换）。

## 六项自检（设计 §六）

1. **忽略命中** ✓：`check-ignore -v` 6 件逐件命中——1–4 命中 `.gitignore:28:*.bak-*`，5–6 命中新行 `.gitignore:30:*.pre-*`；深度探针 `gateway/foo.pre-test` 命中 `:30:*.pre-*`。
2. **索引零残留** ✓：`git ls-files | grep -E '\.(bak|pre)-'` 输出为空；`git status --short` 中 `.bak-`/`.pre-` 仅 2 行暂存 `D `（派单 §六.5 规定的 `D ` 暂存态），无 `??` 残留——摘索引件已消失于跟踪集且被忽略。
3. **磁盘零删除** ✓：6 件三元组施工前后逐件对等（字节与 epoch 秒 mtime 全等）；`.archive/config-bak/` 件数 44 = 44。
4. **白名单回落** ✓：§四机检现跑恰十一行（`.gitignore CHANGELOG.md INSTALL.md MANIFEST.md README.md bootstrap.py requirements.txt start-daily-report.bat start-proxy.bat start.bat start.sh`）；§四注记与 §七.6 表行均已订正为已闭合，文本与现跑读数一致。
5. **写域闭集** ✓：工作树 `git diff --stat`＝`.gitignore`（+2 行）＋ `docs/STRUCTURE.md`（2 处单行替换，+2/−2）；暂存 `git diff --cached --stat`＝2 件索引删除（558 deletions，纯索引摘除）。无第四件。
6. **禁动面** ✓：三件 sha256 施工前后对等（完整值见快照件）；无服务重启记录。

## 备注

- QA 盲审观察项 O-1～O-3（`.scratch/` 内另有 3 件 `.pre-*` 口径、核实方法措辞、行号顺延）非阻施工，按派单原口径执行，未改设计表述；验收以模式内容与 `check-ignore` 读数为准。
- 回流件未贴全文、未含凭据。
