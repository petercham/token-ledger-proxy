# G-14 批次 3 evidence 纯入链 · 工程回流件（完成型）

- 票号：G-14 批次 3（`.collab/evidence/` 未跟踪件纯入链）
- 施工席：g14-batch3-evidence-eng
- 设计依据：`.collab/architect/G-14-collab-batch-intake-design-20261231.md` §二.3（订正版）/§二.5/§二.6/§三/§四
- 提交：`bc990a3062d9528fc92f49a7da2d72da11a3bf5f`（父 `d11ee42`），未推送，待 QA 验收签后主理人放行

## 1. 现读全量与差额登记

- 施工前 HEAD：`d11ee42`（与派单基线一致）。
- `git ls-files --others --exclude-standard -- .collab/evidence/` 现读：**102 件**，与设计基线 102 完全一致，**差额 0**，无漂移件并入。
- 工作树施工前无已修改/已暂存件（`git status --porcelain` 非 `??` 行 = 0）。

## 2. 构成对拍（与设计 §二.3 逐项）

| 面 | 设计 | 现读 | 判定 |
|---|---|---|---|
| 根层 `.md` | 81 | 81 | ✓ |
| 根层 `.tsv` | 1（UTILITY-NAS-ONLY-DUPLICATE-INVENTORY-20261228.tsv） | 1 | ✓ |
| 根层合计 | 82 | 82 | ✓ |
| 子目录 `serial-two-host-seed424242-20261225/` `.json` | 11 | 11 | ✓ |
| 子目录 `.txt` | 3 | 3 | ✓ |
| 子目录 `.bin` | 2 | 2 | ✓ |
| 子目录 `.flac` | 2 | 2 | ✓ |
| 子目录 `.py` | 2 | 2 | ✓ |
| 子目录合计 | 20 | 20（单子目录） | ✓ |
| **批次 3 总数** | **102** | **102** | ✓ |

## 3. 专项核

### 3.1 `.py` 恰 2 件，无第三件

- `.collab/evidence/serial-two-host-seed424242-20261225/compare_waveforms.py`（3822 字节）
- `.collab/evidence/serial-two-host-seed424242-20261225/tail_stats_2001.py`（1406 字节）

按设计裁定入链，两件正文**零改动**（纯 `git add`，无编辑、无"清理"）。

### 3.2 `.flac` 2 枚字节量级

- `audio_1101_seed424242.flac`：1,900,101 字节
- `audio_2001_seed424242.flac`：3,610,813 字节

均为 MB 级，与设计体量量级吻合，非空。

## 4. 前置全量核（§二.6）

1. **非空**：102 件逐件字节扫描，零字节件 0 件（含 2 枚 .flac 见 §3.2）。
2. **暂存全 A**：脚本逐项 `git add`（禁 `git add -A` / `git add .collab/`）；提交前 `git diff --cached --name-status` = 102 × `A`，无 `M`/`D`/`R`；`git status --porcelain` 非 `A ` 行仅余其它批次未跟踪件（51 件未动）。
3. **无路径碰撞**：与已跟踪件 `comm -12` 交集 = 0；已跟踪 evidence 基线 68 件。

## 5. 施工边界自证

- 仅执行逐项 `git add` + 单次提交；未改任何文件正文（含 evidence 内 2 件 .py）、未改 `.gitignore`、未动其它子目录、未重启任何服务。
- 提交消息首行：`G-14 批次3/evidence: 102件未跟踪件入链（纯入链零正文改动，evidence .py 草稿入链（2 件，生成环节））`。

## 6. 提交后自测

- `git show --name-status HEAD`：102 × `A`，件数 = 实际 102。
- `git ls-files .collab/evidence/ | wc -l` = **170**（68 + 102）✓
- `git ls-files --others --exclude-standard -- .collab/evidence/ | wc -l` = **0** ✓
- `git diff --name-status HEAD^ HEAD`：102 × `A`，无其它改动。

## 7. 待办

- QA 验收签后主理人放行推送（本席不推送、禁 force/amend）。
- 本回流件未跟踪，随批次 4 残件入链。
