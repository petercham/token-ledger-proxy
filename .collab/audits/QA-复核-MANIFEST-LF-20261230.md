# QA 独立复核报告 — MANIFEST-LF 闭合提交 8226c6f

- 复核席：software-team-qa（manifest-lf-qa）
- 日期：2026-12-30
- 验收对象：提交 `8226c6f18d67bb90d5ff28e8c607eab2ae71fb47` `fix(manifest): MANIFEST.md LF 转 CRLF 闭合 keydist ③-7 编码守卫 (TK-STRUCT-G1-G7-STEP1)`，基线 `cddc5d0`
- 对照件：工程师回执 `.collab/returns/MANIFEST-LF-ENGINEER-RETURN-20261230.md`（43 行 / 4,399 B，sha256 `7be86914c99eb4a57f447db2054ca8a91b7a5d4415bedaf648efb7154854c7bc`，复核现算一致）；QA 验收报告 `.collab/audits/QA-验收-G1-G7STEP1-20261230.md`（sha256 `34e6804f9dcb54277529f706883f7156f7bb11f0514ff32373888b0b48248c0e`，复核现算一致）
- 复核方式：全部现算，不采信工程师回执自证；只读验收，零代码改动、零提交、零 git 写。

## 总判词

**MANIFEST-LF-QA: PASS**

六项验收逐项现算全部命中，零必改项。

## 逐项证据

### 1. 提交射程与顺序 —— 通过

- `git log --oneline -3`：`8226c6f` 之下直接为 `cddc5d0`，再下 `42371c1`。
- `git show --stat 8226c6f`：仅 `MANIFEST.md` 一文件，`1 file changed, 1109 insertions(+), 1109 deletions(-)`。

### 2. 内容零改动（仅换行符） —— 通过

独立复算（`git show 8226c6f^:MANIFEST.md` vs `git show 8226c6f:MANIFEST.md`）：

| 面 | bytes | CRLF | bareLF | bareCR | BOM |
|---|---|---|---|---|---|
| 转换前（`8226c6f^`） | 268,239 | 0 | 1,109 | 0 | False |
| 转换后（`8226c6f`） | 269,348 | 1,109 | 0 | 0 | False |

- 剥 CRLF/LF（`\r\n` → `\n`）后两 blob 逐字节相等：`True`。
- 剥换行后 sha256 前后同值：`558289aa791bff261835ce42c9e1efced35a111207a607e022384354fe3dea99`。
- 原始 sha256：前 `558289aa791bff261835ce42c9e1efced35a111207a607e022384354fe3dea99`（LF 版剥后同值因本就无 CRLF），后 `90ad74f5829ce5554079879a56a656c0a8432d341d2f05e193112a647915edef`。
- `git ls-files --eol MANIFEST.md`：`i/crlf  w/crlf`，attr 空。

### 3. 守卫口径现读 —— 通过

- `tests/selftest_proxy.py:4247-4255` ③-7 断言本体：六面元组中 `("MANIFEST.md", False)`（期望 no-BOM）；判定式 `(b.startswith(BOM) == _wb) and b"\r\n" in _b and _b.replace(b"\r\n", b"").count(b"\n") == 0`，即要求含 CRLF 且剥 CRLF 后零 bareLF——纯 CRLF 口径无误。
- 仓内无 `.gitattributes`：`git ls-files | grep -i gitattributes` 零命中（exit 1）。

### 4. 实跑 —— 通过

- `python tests/selftest_proxy.py`：**exit 0，`136/136 PASS`**。
- ③-7 行实跑 PASS：`per-file={'gateway/keyauth.py': True, 'gateway/collector_proxy.py': True, 'tests/selftest_proxy.py': True, 'CHANGELOG.md': True, 'MANIFEST.md': True, 'config.json.example': True}`。

### 5. 受影响册 —— 通过

- 全仓 `*.py` grep `MANIFEST\.md`：仅 `tests/selftest_proxy.py:4250` 一处（守卫本体）。
- `gateway/safeload_probe.py:4` 仅注释提及「MANIFEST 2.78 装载注记」，非 hash/字节钉——复核属实，无受影响面。

### 6. 边界 —— 通过

- `git status --porcelain` 已跟踪已修改仍仅 `gateway/models/extra_model_paths.yaml`（一处，与本票无关）。
- `.collab/` 已跟踪文件零改动；两对照原件 sha256 现算与派单值逐字一致（见上文）；回执 43 行 / 4,399 B 现算一致。

## 必改项

无。零必改项，提交 `8226c6f` 可入链状态维持。
