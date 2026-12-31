# QA 独立验收 · TK-STRUCT-CONSOLIDATE-G2G4G5G6-20261231-1（G-2/G-4/G-5/G-6 四票合并施工）

CONSOLIDATE-G2G4G5G6-QA: PASS

- 验收席：QA 席（consolidate-g2g4g5g6-qa）
- 日期：2026-12-31
- 验收对象：施工席回流件 `.collab/returns/TK-STRUCT-CONSOLIDATE-G2G4G5G6-20261231-1-ENGINEER-RETURN.md`；施工票 `.collab/tickets/TK-STRUCT-CONSOLIDATE-G2G4G5G6-20261231-1-dispatch-v1.md`；设计件 `.collab/architect/G-2-G-4-G-5-G-6-consolidation-design-20261231.md`（§四 A-1~A-10）
- 基线：HEAD `d3d749a`，未提交 git（施工票 §四「不提交 git」一致）；只验收，未施工、未改任何文件、未重启服务、未提交 git。
- 方法：逐项现读复算（`git ls-files` / `git diff --cached` / `ls` / `grep`），不采信施工自测（`.scratch/CONSOLIDATE-20261231/selfcheck.txt` 未作结论输入）。

## 验收结论：PASS，必改 0 条

| # | 验收项 | 现读复算 | 判定 |
|---|---|---|---|
| 1 | 旧三目录零文件 | `.collab/audit/`、`.collab/design/`、`.collab/inbox/` 三目录磁盘均不存在（`[ -d ]` 皆假，`find -type f` 无对象）；显式 `rmdir` 后果成立 | 通过 |
| 2 | 计数复算 | `git ls-files`：audits **254**、designs **5**、intake **77**、decisions **39**、returns **168**、tickets **123**、eval **57**（56 盘点＋新建 README）；`ls .collab/architect/` **38**、`git ls-files .collab/architect/` **38** | 通过（architect 38/37 差额已查实，见 §一） |
| 3 | INDEX.md | 终版指针 `ISSUE12-REPLY-20261229-v9.md`（grep 3）、`PLATFORM-DEFECT-20261229-CONTEXT-COMPRESSION-v3.md`（grep 2）以文件名在位，v9 标题行误载「v6」注记在位；「已外发版本：无」（行 17）＋逐版 12 行正式版「未发」登记；FOR-POST 4 枚（v3/v5/v7/v9）逐行标注「投稿变体」，第三节首句统称「投稿变体，非正式版」；outbox 暂存 17 件（16＋INDEX）、已跟踪 90（73＋17） | 通过（观察项 1：逐行「非正式版」未重复，见 §二） |
| 4 | 暂存集闭合 | `git diff --cached --name-only` **227**（121 A＋104 R100＋2 M）；`--numstat` 非零行除新增 A 件（内容为整件入链，`n 0` 形态）外仅 `.gitignore`（+1/−0）与 `docs/STRUCTURE.md`（+2/−2）为修改件；rename 104 枚全部 100% 相似度（`--summary` grep 非 100% 计数 0）；代码域 `gateway/ plugins/ tests/ monitor/ reporting/` 暂存零命中 | 通过 |
| 5 | 写域闭集 | audits 暂存恰 22 件（audit 5＋architect audits 17，全部 A）；磁盘未跟踪 audits 存量 80 枚未入链（`git ls-files --others` 现读 80，含 B 席盲审件等）；outbox 余 1 件 `EXT-REPLY-20261222-A-ISSUE9-10-MUSIC3-BYPASS-v1.md` 未跟踪、未入链；迁入 returns/tickets 均为平面层（路径深度 NF==3 全量核，零子目录命中） | 通过 |
| 6 | 白名单机检 | `git ls-files \| grep -v / \| grep -v '^config.json.example$' \| sort` 恰 **11 行**（`.gitignore`/`CHANGELOG.md`/`INSTALL.md`/`MANIFEST.md`/`README.md`/`bootstrap.py`/`requirements.txt`/`start-daily-report.bat`/`start-proxy.bat`/`start.bat`/`start.sh`）；`.gitignore` 例外行 `!eval/flux-bench/runs/*.log` 紧邻 `*.log` 行后在位；两枚 `.log`（`full-20261223.log`、`full-20261223-score.log`）已跟踪；eval pyc 已跟踪 0 | 通过 |
| 7 | `eval/README.md` | 四项在位：测评目的（GenEval/T2I-CompBench/DrawBench 式维度、1101 DiT-only、纯文生图）；flux-bench 结构（run_bench/score/templates/prompts/runs 三运行目录/README/RESULTS）；复现命令（`run_bench.py` 1101、`score.py` 8787 VLM 裁判 `muse-glimmer-1.5-30b`）；结果口径（seed 42、1024×1024、flux2 6 步/flux3 16 步、本地 30B 非人工标注、flux3 不接 upsampler、RapidOCR 降级标注） | 通过 |

## 一 architect 38/37 差额查实结论（验收重点）

**结论：38 = §2.2 留位 37 件＋设计件本身 1 件，成立，无误留位、无漏迁。口径登记如下：**

1. 设计件 §四 A-3 本身即写死期望 `ls .collab/architect/ | wc -l` → **38**（37 留位＋设计件本身 `G-2-G-4-G-5-G-6-consolidation-design-20261231.md`）；施工票 §三第 3 项的「== 37（留位）」系未含设计件本身的留位口径表述，38 与设计件 A-3 一致，非差额事故。
2. 现读 `ls .collab/architect/` 38 件逐件核：16 件留位 U（`G-8`/`G-9` 设计、`设计-8080别名400重试`、`设计-CONDCACHE-WRITEBACK-DECPLUE`×2、`设计-TE-SM-ADAPT去拦`×3、`设计-VRAM准入拒发腿退役`、`设计-data语义分家`、`设计-卡级互斥律`、`设计-双接入兼容`、`设计-注册表hash`、`设计-驻留感知准入`、`G-1入链核对`、`结构原则评估-*`）＋21 件留位 T（`G-3/G-10/G-11/G-12/G-13` 设计、`proc-tree-rule`、ADR×4、`契约书JQ4`、`设计-AB两腿准入时序`、`设计-history回显原始图`、`设计-mmd权重资源布局`、`设计-music3-cond豁免`、`设计-三刀任务链`、`设计-两卡对称`、`设计-介质剖面`、`设计-摘除latent-cache注入器`、`设计-注册表同步接口`、`设计-网关唯一权重寻址`）＋设计件本身 1 件＝38，恰合 §2.2 留位表 L1–L37。
3. 前缀判据 `grep -vE '^(设计-|G-.*-design-|ADR-|proc-tree-rule-|契约书JQ4-|G-1入链核对-|结构原则评估-)'` 非匹配计数 **0**；迁出 43 T 件 rename 出 architect/（decisions 10＋audits 5＋returns 26＋tickets 2），新路径筛 architect/ 暂存 17 件（16 留位 U＋设计件本身 A），与 §2.2 T/U 闭合。
4. 判定：按设计件 §四 A-3 口径成立，登记口径为「磁盘 architect/ 38 件＝留位 37＋设计件本身 1」。施工票 §三第 3 项表述的 37 与此不矛盾（37＝留位子集）。**不判 FAIL，无必改。**

## 二 观察项（不阻塞，记录在案）

1. **INDEX.md FOR-POST 标注形制**：设计件 §2.3 要求逐枚标注「投稿变体，非正式版」，现行 INDEX 第三节首句统称「投稿变体，非正式版」，4 行表内逐行标注「（投稿变体）」，未逐行重复「非正式版」；`grep -c '投稿变体'` 实测 6（节首＋表头＋4 行），设计件 §四 A-5 预期 4 系按逐行最小形制估算。实质（4 枚变体分面、非正式版、正式版同名指针）已完整落位，判定通过；如提交席收口时倾向逐行完整形制，可在另票内统一，非本票必改。
2. **audits 未跟踪存量 80 枚**（施工回流报 80、设计基线 77）：并行盲审/复验件陆续落盘所致，全部仍未入链，符合设计件 §五未决 1（存量另票入链），本票未误入链，判定通过。

## 三 必改

无。必改条数：0。

## 四 附：逐项命令出处（可复算）

- 旧目录：`for d in .collab/audit .collab/design .collab/inbox; do test -d "$d" …; done` → 皆不存在。
- 计数：`git ls-files <目录> | wc -l`（audits/designs/intake/decisions/returns/tickets/eval）、`ls .collab/architect/ | wc -l`、`git ls-files .collab/architect/ | wc -l`、前缀判据 `ls .collab/architect/ | grep -vE … | wc -l`。
- 暂存集：`git diff --cached --name-only | wc -l`、`--name-status` 计数（121 A / 104 R100 / 2 M）、`--numstat` 非零行过滤、`-M --summary` 相似度 grep、代码域 grep 零命中。
- INDEX：`grep -c` 终版文件名、`grep -n '已外发'`（行 17「无」）、`grep -c '投稿变体'`（6）、outbox 暂存/已跟踪计数。
- 写域：`git diff --cached --name-only -- .collab/audits/`（22）、`git ls-files --others --exclude-standard -- .collab/audits/ | wc -l`（80）、`git ls-files .collab/outbox/EXT-REPLY-…`（0）、returns/tickets 深度核（NF==3）。
- 白名单/eval：机检命令 11 行、`.gitignore` diff（+1 行例外紧邻 `*.log`）、`git ls-files eval/ | grep -c '\.pyc$'`（0）、`git ls-files 'eval/flux-bench/runs/*.log'`（两枚）、`eval/README.md` 全文四项核读。
