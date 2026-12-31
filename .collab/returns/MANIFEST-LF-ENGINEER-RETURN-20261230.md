# 施工回执：G-1/G-7 步骤 1 QA 验收必改项 1 —— MANIFEST.md ③-7 编码守卫

- 票号：TK-STRUCT-G1-G7-STEP1（必改项 1）
- 施工席：manifest-lf-fix-eng（工程师席）
- 日期：2026-12-30
- 基线 HEAD：`cddc5d0`（`fix(keyauth): G-7 步骤 1 fp_of 补 surrogateescape 与 B 叶对齐 (TK-STRUCT-G7-STEP1)`）
- 提交哈希：`8226c6f`（单提交，`fix(manifest): MANIFEST.md LF 转 CRLF 闭合 keydist ③-7 编码守卫 (TK-STRUCT-G1-G7-STEP1)`），未 push

## 现读证据

1. **守卫本体**：`tests/selftest_proxy.py:4247-4255`（keydist ③-7）。六面逐文件断言：
   - `("gateway/keyauth.py", False), ("gateway/collector_proxy.py", False), ("tests/selftest_proxy.py", False), ("CHANGELOG.md", True), ("MANIFEST.md", False), ("config.json.example", False)`
   - 判定式（行 4252-4253）：`_b.startswith(b"\xef\xbb\xbf") == _wb and b"\r\n" in _b and _b.replace(b"\r\n", b"").count(b"\n") == 0`
   - 读数口径：`_wb=False`＝要求 no-BOM；三条合取＝要求**全 CRLF**（含至少一处 `\r\n`、剥离全部 `\r\n` 后零裸 `\n`）。
   - 故 `MANIFEST.md`（`_wb=False`）要求 **no-BOM + 纯 CRLF**。守卫不引用任何清单文件，期望值硬编码于断言表。
2. **守卫期望来源**：断言表硬编码，非 `.gitattributes` 驱动。仓内**无 `.gitattributes`**（`ls` 报 No such file or directory）；`git config core.autocrlf=true`、`core.eol` 未设。
3. **MANIFEST.md 转换前编码状态**（字节级现读）：268239 字节，BOM=False，CRLF=0，bareLF=1109，bareCR=0；1109 行 LF-only。sha256（转换前）`558289aa791bff261835ce42c9e1efced35a111207a607e022384354fe3dea99`。
4. **基线即红**：`git log` 五提交未触及 `MANIFEST.md`；任务单已载基线 `9f56299` 即 LF-only 1109 行。本项为预存红，非五提交引入。
5. 对照面（转换前已绿）：`CHANGELOG.md` BOM+CRLF（449 CRLF）、`gateway/keyauth.py` no-BOM+CRLF（439）、`config.json.example` no-BOM+CRLF（92）。

## 处置口径（二选一判定）

**判定：守卫口径＝「仓内文本件 CRLF」（per-file 明示），与 `.gitattributes` 无冲突（文件不存在），期望值无误。** 按派单第一分支处置：**将 `MANIFEST.md` 转 CRLF，仅换行符、内容零改动**。

- 转换方式：`b.replace(b"\n", b"\r\n")`（转换前已断言：无 BOM、无任何 `\r`、`\n` 计 1109）。
- 转换后自证：269348 字节（+1109），CRLF=1109，bareLF=0，bareCR=0，BOM=False；`b2.replace(b"\r\n", b"\n") == b` 为 True＝换行符外内容字节级相同。sha256（转换后）`90ad74f5829ce5554079879a56a656c0a8432d341d2f05e193112a647915edef`。
- **提交技术要点**：`core.autocrlf=true` 下 `git add` 会把工作树 CRLF 归一回 LF blob（`git diff --ignore-cr-at-eol --numstat` 为空）。故用 `git -c core.autocrlf=false add MANIFEST.md` 暂存，暂存 diff 呈 `1109 insertions(+), 1109 deletions(-)`。提交后核验：`git show HEAD:MANIFEST.md` blob 269348 字节、CRLF=1109、bareLF=0、sha256 与工作树一致；`git ls-files --eol MANIFEST.md`＝`i/crlf w/crlf`。

## 实跑结果

- `python tests/selftest_proxy.py`：**136/136 PASS**，exit 0。③-7 行转绿：`per-file={'gateway/keyauth.py': True, 'gateway/collector_proxy.py': True, 'tests/selftest_proxy.py': True, 'CHANGELOG.md': True, 'MANIFEST.md': True, 'config.json.example': True}`。
- 基线计数对照：135/136 → 136/136（唯一红项 ③-7 已闭合，无剩余红项）。

## 受影响册滚更清单

**零滚更。** 全仓 `*.py` 引用面核查：`MANIFEST.md` 仅被 `tests/selftest_proxy.py:4250` 一处引用（即本守卫本身）；`gateway/` 仅 `safeload_probe.py:4` 一行注释提及（非读盘、无 hash 钉）。其余提及均为 `CHANGELOG.md`/`MANIFEST.md` 正文文字。无任何 hash 钉或字节计数钉受 CRLF 变化影响，故无原钉/新钉滚更项。

## 边界自证

- 未触碰：`gateway/models/extra_model_paths.yaml`（提交后仍为唯一已跟踪工作树改动 ` M gateway/models/extra_model_paths.yaml`，原样保留）、`gateway/plugins/`、`gateway/models/` 搬迁、`data/`、`data-defs/`、`archive/`、`gateway/keyauth.py`。
- 未改动任何 `.collab/` 原件（本回执为新增落件）。
- 未重启进程、未外发、未 push。
- 变更面：仅 `MANIFEST.md` 一文件换行符（1109 行）。
