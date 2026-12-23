# QA 复审签 · EXT-2026-12-23-FLUX-KLEIN-T2I-REGISTRATION-v1

复审席：QA（复审实例）　复审日：2026-12-23　范围：窄审（修复面＋回归面）　只读未改工单、未投递、未 commit。

## 一、机检闸独立复跑

命令：`python <check-ext-ticket.py> --root /c/Work/Projects/token-ledger-proxy --target .collab/decisions/EXT-2026-12-23-FLUX-KLEIN-T2I-REGISTRATION-v1.md`

原样读数：`check-ext-ticket: BLOCK 0／WATCH 0 exit 0`，EXIT=0。期望 exit 0、BLOCK 0 —— 命中。

## 二、修复数 spot-check（当轮现跑对拍）

| 核面 | 期望 | 现跑读数 | 判定 |
|---|---|---|---|
| RoundAbout `git show --name-only 291af8bfb3a9fbc904512d7c13117f0ac33e3e05` | 1 枚：gateway/skills_manifest.json | 仅 `gateway/skills_manifest.json` 1 枚 | 一致 |
| RoundAbout `git show --numstat` 同 commit | 增删 2→2 行 | `2 2 gateway/skills_manifest.json` | 一致 |
| 本仓 `git rev-parse 27f24a1` | 27f24a141e931efe4994af71064d48efec2520e0 | `27f24a141e931efe4994af71064d48efec2520e0` | 一致 |
| 本仓 `git show --numstat --format= 27f24a1` | 面单 4 枚、合计增 498、删 12（88+140+37+233 / 9+3） | 4 枚：88/0、140/0、37/9、233/3，合计增 498、删 12 | 一致 |

两处 spot-check 全数对拍一致，无 BLOCK。

## 三、回归面

- 首行含完整 stem：`# EXT-2026-12-23-FLUX-KLEIN-T2I-REGISTRATION-v1 · …` —— 命中。
- `^## 字段` 计数：恰 8 —— 命中。
- 状态行：行 86 `状态行：已登记（2026-12-23 成文＋登记＋呈递主理人）。`，未回注「已投递／已消费」；字段八闭集与归属表述完好 —— 未越权。
- R-1/R-2 诉求正文（字段四行 25、27）与效力域五行（字段三）抽读：派生口径、零参考加载节点、bindings 完整、编辑模板原样保留等语义完整，未被整改波及。
- 全文扫「尽快」字面：grep 计数 0（grep-exit=1，无命中）—— 命中。

## 四、总判

**可投递**：机检闸 exit 0、BLOCK 0／WATCH 0；两处修复数 spot-check 全数对拍一致；回归面五项全命中，无 BLOCK。
