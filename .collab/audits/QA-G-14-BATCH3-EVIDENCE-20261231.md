G14-BATCH3-EVIDENCE-QA: PASS

# G-14 批次 3 evidence 纯入链 · QA 独立验收

- 验收席：g14-batch3-evidence-qa（质量席·独立验收，不采信工程席自报）
- 被验收提交：`bc990a3062d9528fc92f49a7da2d72da11a3bf5f`（父 `d11ee4229a8f60403218481133536b7f6f120010`）
- 回流件：`.collab/returns/G-14-BATCH3-EVIDENCE-ENGINEER-RETURN-20261231.md`（未跟踪，随批次 4）
- 设计依据：`.collab/architect/G-14-collab-batch-intake-design-20261231.md` §二.3（订正版）、§四、§二.6
- 验收时点 HEAD：`bc990a3`（工作树零修改；本验收件为唯一新增件，未提交/未推送）

## 一、提交构成（独立复跑）

`git show --name-status --format= bc990a3`：102 行，全部 `A`，无 `M`/`D`/`R`；全部路径在 `.collab/evidence/` 下，无其它子目录。

## 二、计数对拍（独立复跑）

- `git ls-files .collab/evidence/ | wc -l` = **170**；批次前基线（`git ls-tree -r --name-only HEAD^ -- .collab/evidence/`）= 68；68 + 102 = 170 ✓
- `git ls-files --others --exclude-standard -- .collab/evidence/` = **0** ✓
- 批次 2（`d11ee42`）未触 evidence（交集 0），基线口径无混淆。

## 三、构成复核（独立复跑）

| 面 | 要求 | 现读 |
|---|---|---|
| 根层 `.md` | 81 | 81 ✓ |
| 根层 `.tsv` | 1 | 1（`UTILITY-NAS-ONLY-DUPLICATE-INVENTORY-20261228.tsv`）✓ |
| 子目录 `serial-two-host-seed424242-20261225/` `.json` | 11 | 11 ✓ |
| 子目录 `.txt` | 3 | 3 ✓ |
| 子目录 `.bin` | 2 | 2 ✓ |
| 子目录 `.flac` | 2 | 2 ✓ |
| 子目录 `.py` | 2 | 2 ✓（`compare_waveforms.py` 3822 B、`tail_stats_2001.py` 1406 B，无第三件）✓ |
| 子目录合计 | 20 | 20（单子目录）✓ |
| **批次 3 总数** | **102** | **102** ✓ |

- 2 枚 `.flac` 字节量级逐件复核：`audio_1101_seed424242.flac` 1,900,101 B、`audio_2001_seed424242.flac` 3,610,813 B，与回流件自报吻合，均为 MB 级非空 ✓
- 全量零字节扫描：102 件零字节件 0 件 ✓

## 四、内容未动（独立复跑，口径说明）

抽 3 件 `.md`/`.py`/`.flac` 逐字节核 `git show bc990a3:<路径> | sha256sum` 与磁盘 `sha256sum`，另加 2 件 `.py` 专项（共 5 件核）：

| 件 | blob vs 磁盘 | 判定 |
|---|---|---|
| `serial-two-host-seed424242-20261225/audio_1101_seed424242.flac` | MATCH | ✓ |
| `serial-two-host-seed424242-20261225/audio_2001_seed424242.flac` | MATCH | ✓ |
| `serial-two-host-seed424242-20261225/compare_waveforms.py` | 归一后 MATCH（blob 73 行 CRLF，磁盘 73 行 CRLF） | ✓ |
| `serial-two-host-seed424242-20261225/tail_stats_2001.py` | 归一后 MATCH（blob 26 行 CRLF，磁盘 26 行 CRLF） | ✓ |
| `BASALT-FIRST-RESIDENT-HEADROOM-SOURCE-20261226.md` | 归一后 MATCH（blob 172 行 CRLF，磁盘 172 行 CRLF） | ✓ |

口径说明：文本类直接比对出现差异源于仓 `core.autocrlf=true` 工作树 CRLF 归一——blob 与磁盘均为 CRLF 行尾且 CRLF 行数一致，`tr -d '\r'` 归一后 sha256 逐字节一致，属行尾归一差异而非正文改动；二进制类（.flac）直接逐字节一致。判定：纯入链零正文改动成立。

## 五、§二.6 抽查深核（取模口径钉死，施工席禁自选）

取模口径：文件路径字节 sha256 前 8 位十六进制转十进制 `mod 10`，取余为 0 入抽查集；不足 10 件则余数取 1 补足。

- mod 0 抽查集共 **13 件**（≥ 10 下限，无需补足；mod 1 候补集 18 件未启用）。

| # | 抽查件 | sha256 前 8 位 | 性质核（证据面，不核被证对象） |
|---|---|---|---|
| 1 | `BASALT-FIRST-RESIDENT-HEADROOM-SOURCE-20261226.md` | `3b9972d6` | 只读调查报告（拉起 flag 来源核查，结论表+纪律自证）✓ |
| 2 | `COMFY-UPGRADE-0500-AND-ROUNDABOUT-REGISTRY-INVEST-20261228.md` | `ab587a04` | 只读调查报告（升级/注册表，首行结论）✓ |
| 3 | `DIT-TE-ENGINE-COMPAT-DETERMINATION-20261226.md` | `a1459ce0` | 只读定谳报告（三问判词）✓ |
| 4 | `ENV-RENAME-BASE-OVERLAY-20261228.md` | `b65f41da` | 执行回流件（改名/overlay/探活读数）✓ |
| 5 | `FAILED-TERMINAL-RUNTIME-FORENSICS-20261230.md` | `f9a86070` | 只读取证件（输入钉死+时点）✓ |
| 6 | `MUSIC3-00016-提示词缓存链核验-20261221.md` | `efd2470a` | 只读调查报告（结论速读）✓ |
| 7 | `PRO5000-MUTUAL-IGNORANCE-AND-DYNAMIC-LOAD-KNOBS-20261226.md` | `4be01014` | 只读调查报告（结论速览表）✓ |
| 8 | `SERIAL-TWO-HOST-COMPARE-SEED424242-20261225.md` | `39806126` | 实测报告（投前未用证明+留存引用）✓ |
| 9 | `UTILITY-NAS-ONLY-DUPLICATE-INVENTORY-20261228.md` | `0cad3ade` | 只读普查报告（口径+清单）✓ |
| 10 | `WINDOW-FLICKER-AND-1101-ATTR-20261224.md` | `22c65f80` | 只读调查证据报告（两问结论）✓ |
| 11 | `serial-two-host-seed424242-20261225/console_baseline_sizes.txt` | `df4f1a3e` | 实测留存（投前控制台基线字节数）✓ |
| 12 | `serial-two-host-seed424242-20261225/prompt_resp_1101_raw.txt` | `ec6ce2e6` | 实测留存（投宿主原始响应+HTTP 200）✓ |
| 13 | `serial-two-host-seed424242-20261225/tail_stats_2001.json` | `6a0be874` | 实测产物（尾段统计 duration/rms/peak）✓ |

- 13 件逐件核为调查/实测/取证产物（带席位、日期、纪律自证、读数或原始响应），无一为在途草稿/待续件；剔除件 **0 件**（§二.6 单件剔除与 >10 件成组停手条款均未触发）。
- 另核：2 件 `.py`（生成环节配套脚本）按设计 §二.3 裁定入链、零改动，已在第四节专项逐字节核实。

## 六、结论

判据 1–5 全部独立复跑通过：构成全 `A`、计数 170 对拍、构成分列对拍、内容未动（行尾归一口径说明在册）、§二.6 抽查 13 件全为调查/实测产物零剔除。

**G14-BATCH3-EVIDENCE-QA: PASS**

- 本验收件落 `.collab/audits/`，未提交、未推送、未改任何已跟踪文件；回流件随批次 4 入链。
