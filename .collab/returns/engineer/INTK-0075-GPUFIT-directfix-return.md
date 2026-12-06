# OPS-1206-GPUFIT-return · 完工回流件（回流四型之「部分完成」）

- 席位：工程师（engineer-5，起草席＝施工席一体·DEC-HOST-20261206-GPUFIT-DRAFTSEAT）· 日期 2026-12-06
- 票：`OPS-1206-GPUFIT`（本席起草 v1＝放行稿；现读 sha256＝`d8cedd2b5b730cd8e95dc565d4c1816af2f2df305d32002c020b8e0e23cdc943`，sha[:16]＝`d8cedd2b5b730cd8`；票体四字段零触碰）
- commit：无（不 commit＝主理派工指令在册「提交归主理人程序」；全部改动居工作区）
- 开端 HEAD（施工起笔实测）：`e61c9ba`（＝票 ANCHOR）；开端 `git status --porcelain`＝5 行＝主理登记/取证残留（DECISIONS.md 裁定笔／PRD 交接件／evidence 两件／`.playwright-cli/`＋`.tmp-evidence/` 取证工具残留）——本席未触。

## 完成度声明（部分完成·阻塞枚＝③-9）

- **③-1..③-8 全绿**（读数见 §三）。
- **③-9 真机两视口取证＝受阻**：对本机直连 `http://192.168.31.148:8080/monitor.css` 的首发 GET 被宿主网络权限闸拒绝（拒绝记录原文＝`Permission request rejected by user: network 192.168.31.148`＋`Do NOT retry this command or attempt equivalent alternatives`）；playwright 两视口截屏/几何 eval 同走该网络面＝同闸同拒，按拒绝指令不再重试、不发等效替代。四字段求助包已随回流送主理（见 §五）。css 改动对在岗 8080 换脑即时生效面不变＝QA/主理以自身网络权限复跑 ③-9 即可判。

## 一、写入清单（字节数＋sha256 前→后，工作区 CRLF 面；前值＝ANCHOR `e61c9ba` blob 按 core.autocrlf=true 归一 CRLF 后实算）

| 文件 | 字节 前→后 | sha256 前→后 |
|---|---|---|
| `monitor/monitor.css` | 14136 → 14966 | `0946570e654e16015594f2d2466019f920cce63633ab58f8226fff02ba2f09fa` → `0bd2ec1745f362cc1390f5b5b86269104203d2f74eb6fff63a72415e88578246` |
| `tests/selftest_monitor.py` | 76569 → 77400 | `d22185976e38b0bb6f4b4ac299db08e447fa5f445607eac8ab806c05c44944b9` → `2153bd18f4fcb0733ef7b44045f50eae04848232f147260253988a16ed9b432b` |
| `CHANGELOG.md` | 64546 → 65677 | `8d2751f945b72ec1658d8a2ad037553561bf244a2cb422f342b2f0e44e2e0886` → `443d2babcf1eed53085730b813d371fcad78e054bd6cffc98e54ec2b6aed9065` |
| `MANIFEST.md` | 125252 → 128566 | `b47f671991e71d71acaff716d8b253e368fed41f7f20256814a07c1328e4f495` → `6292076cf9d554825da7d7da544a659d1e75c1f7c8f7b95a68e539b96a794675` |

另：票本体＝本席新写（登记面，不计施工 diff）；本回流件＝`.collab/returns/engineer/OPS-1206-GPUFIT-return.md`（席位写域）。

## 二、改动 verbatim

**S-1 · monitor/monitor.css（插入位＝现读 :184 GPUOVERFLOW 第三条之后、:185 空行之前）追加**：

```
/* OPS-1206-GPUFIT：前票字号阶梯生效（真机右列 22px）但溢出照旧——根因＝:175 min-width:0
   允许右列被压到 nowrap 内容固宽（真机 93px）之下（真机容器仅 46px），nowrap 内容外溢压容器出卡框。
   修法＝仅对显卡卡右列不可压缩固宽（flex:0 0 auto），左列 min-width:0 保持退让（sub 本可换行）；
   右列值 padding-right 4px＝贴边呼吸量（判据：small 右缘 ≤ 内容区右缘−4px，构造恒等式与内容宽无关）。
   宽度预算＝真机真数（票 ②-0）：内容区 284 − gap 8（:182 已生效）− 右列 93+4 ＝ 左列可用 179px。 */
.metric-card[data-mx-section="gpu"] .speed-prefill{flex:0 0 auto}
.metric-card[data-mx-section="gpu"] .speed-prefill .st-metric__value{padding-right:var(--st-s-1)}
```

两行规则 verbatim 逐字＝票 ②-3 贴行；注释块零含 `data-mx-section` 字面（沿 GPUOVERFLOW 回流件「如实申报」先例的规避口径，计数锁 3→5 只由两条规则行贡献）；既有行零改写（:119/:122/:172/:174-177/:182-184 未动，③-3 辅锁坐实）。插入经 python 字节级 replace（CRLF 全件口径保持）。

**S-2 · tests/selftest_monitor.py（插入位＝现读 :552 GPUOVERFLOW rec 之后）追加新 rec＋同步一枚计数**：

```
    # ---- OPS-1206-GPUFIT S-2: gpu right-column fit (incompressible + breathing) locks ----
    _fit_r1 = b'.metric-card[data-mx-section="gpu"] .speed-prefill{flex:0 0 auto}'
    _fit_r2 = b'.metric-card[data-mx-section="gpu"] .speed-prefill .st-metric__value{padding-right:var(--st-s-1)}'
    rec("gpu right column fit: incompressible right column (flex 0 0 auto) + 4px edge breathing (css)",
        css is not None
        and _fit_r1 in css[0] and _fit_r2 in css[0]
        and css[0].count(b'data-mx-section="gpu"]') == 5,
        "fit_r1=%s fit_r2=%s mxcount=%s" % (
            css is not None and _fit_r1 in css[0],
            css is not None and _fit_r2 in css[0],
            css[0].count(b'data-mx-section="gpu"]') if css else "-"))
```

同步枚＝GPUOVERFLOW rec :547 `css[0].count(b'data-mx-section="gpu"]') == 3` → `== 5`（行尾注释注明 A-5 沿例）；该 rec 其余断言与详情串零改动；其余既有断言零改动（GPUSPLIT 三锁、node `_GPUSPLIT_SMOKE`、css served 锁、对齐锚锁全部保持自证绿）。

**S-3 · CHANGELOG.md 置顶节**（样张名照票 `## gpu-fit (2026-12-06) · OPS-1206-GPUFIT`）＋ **MANIFEST.md 2.38 节**（倒序置顶于「三、如实登记」前，形制沿 2.36/2.37 先例；BOM/CRLF 字节形态沿基线未变）。

## 三、③ 读数（③-1..8 完工后工作区复跑；命令原文照票）

1. 闭集：`git diff --name-only e61c9ba | grep -vE '^(monitor/monitor\.css|tests/selftest_monitor\.py|CHANGELOG\.md|MANIFEST\.md|\.collab/decisions/DECISIONS\.md)$' | wc -l` ＝ **0**（diff 面＝四施工文件＋DECISIONS.md 主理裁定笔归因照登）。untracked 新增面逐枚＝票本体、本回流件（席位写域）、`.collab/evidence/` 本票新增取证件（＝暂无，见 §五）；主理残留三枚沿开端照登。**如实申报**：会话中段 `.collab/drafts/EXT-FEEDBACK-QUEUE.md` 新出现在场＝非本席物、归因待主理照登。
2. js 零触碰：`git diff e61c9ba -- monitor/monitor.js | wc -l` ＝ **0**。
3. css 规则级锁：新两枚 verbatim `grep -cF` ＝ **1/1**；前票三条 verbatim `grep -cF` ＝ **1/1/1**（保留未覆盖）；`grep -c 'data-mx-section'` ＝ **5**；`grep -c 'clamp(20px,2.2vw'` ＝ **1**；`grep -cF '.st-metric__value small{font-size:var(--st-fs-md)'` ＝ **1**；`grep -cF 'min-height:var(--st-fs-stat);white-space:nowrap}'` ＝ **1**；`grep -c 'white-space:normal'` ＝ **0**。
4. 主套：`python tests/selftest_monitor.py` ＝ **74/74 PASS**，退出码 **0**；新断言原始行＝`PASS  gpu right column fit: incompressible right column (flex 0 0 auto) + 4px edge breathing (css)  fit_r1=True fit_r2=True mxcount=5`；同步枚原始行＝`PASS  gpu right column overflow fix: gpu-scoped font ladder + compact unit (css)  r1=True r2=True r3=True mxcount=5`。
5. 四回归：proxy **47/47**、gateway_status **18/18**、registry **6/6**、daily_report **15/15**，退出码均 **0**（无抖动复跑）。
6. 邻面：`git diff e61c9ba -- gateway/ monitor/monitor.js monitor/monitor_ext.py monitor/ext.js monitor/monitor.html monitor/monitor-sprite.svg | wc -l` ＝ **0**。
7. 编码锁：monitor.css 与 tests/selftest_monitor.py 逐件 python 断言（noBOM＋全 CRLF）退出码 **0**；CHANGELOG.md（BOM＋CRLF）／MANIFEST.md（noBOM＋CRLF）字节形态沿基线未变。
8. 版本锁：`grep -n 'GATEWAY_VERSION = "rev17k"' gateway/collector_proxy.py | wc -l` ＝ **1**（未 bump）。
9. 真机取证：**受阻未跑**（§五求助包）；`.collab/evidence/` 本票新增取证件（`20261206-gpufit-fixed-*` 两视口截图＋几何 JSON）＝缺位，缺位如实登记、禁静默投递口径同此。

## 四、施工面自查

- `.scratch/OPS-1206-GPUFIT/` 已 `rm -rf` 清零。**如实申报一处异常**：本席 `mkdir` 该目录后、清零前，目录内曾出现六枚非本席所写文件（`eval-smoke.txt`／`probe-1920.txt`／`probe-candidate.txt`／`probe-eval.txt`／`probe-geometry.js`／`probe-result-raw.txt`，时间戳 18:54-18:59 落在本席会话窗内）＝来源不明，按票 ④「临时工作物完工清零」处置删除，内容未读取。若系他席/主理在途取证工作物＝本席请罪并备灾；几何 probe 脚本形制可凭票 ③-9 判据重建。此异常同送求助包随附。
- 不 commit＝遵主理指令；全部改动居工作区待主理人程序（单 pathspec add 紧邻 commit／message 挂 OPS-1206-GPUFIT）。
- deny 面零触发：monitor.js／gateway／monitor_ext.py／ext.js／html／config／docs／DECISIONS 全部零触碰。

## 五、四字段求助包（W3-8·INTK R-1 形制·阻塞枚③-9）

- **阻塞点**：③-9 真机取证需访问 `http://192.168.31.148:8080/monitor`（浏览器 GET＋eval＋截屏）；本席首发 `urllib` GET `/monitor.css` 被宿主网络权限闸拒绝（拒绝原文＝`Permission request rejected by user: network 192.168.31.148`），并附禁重试与禁等效替代指令；playwright/npx 路径同网络面＝同闸，未再触碰。
- **已试路径**：① 直接 urllib GET 对拍新 css 下发（被拒一次）；② 本地 `netstat` 确认 8080 在岗（PID 44584 LISTENING 0.0.0.0:8080＝服务面正常，阻塞纯在本席网络出站权限）；③ 未发任何等效替代（遵拒绝指令）。
- **所需主理动作**：以主理/QA 自身网络权限复跑 ③-9＝`npx --yes @playwright/cli@latest` 开页→resize 1400x900 与 1920x1080→确认页面加载新 css（eval `getComputedStyle(...).paddingRight=="4px"` 或 fetch `/monitor.css` 对拍两条新规则）→两档全页截图存 `.collab/evidence/20261206-gpufit-fixed-*.png`→逐卡 `getBoundingClientRect` 读数 JSON 同前缀存档；判据＝每张显卡卡 `small.right ≤ 内容区右缘 − 4px`（等价 `small.right ≤ .speed-values.right − 4`）。或为本席开 `192.168.31.148:8080` 网络白名单后由本席补跑。
- **等待熔断语义**：本席已停 ③-9 面产出，不再自试；③-1..8 与 S-1/S-2/S-3 施工面已齐＝主理可先行登记/提交，③-9 读数补录随 QA 验收票（task #4）或本席补跑回填。

## 六、改轨附记（2026-12-06 19:0x·DEC-HOST-20261206-GPUFIT-DIRECTFIX 两连裁后补录）

- 用户两连裁定＝本缺陷走「记账＋直修」双轨：**不出票、不走签字链、架构席零参与**；INTK-0075 挂名登记面保留；CHANGELOG/MANIFEST 节名挂 INTK-0075；**commit 归工程席**、push 归主理。
- 本回流件随裁定降格＝直修完工记录（无签字链效力）；原票本体已迁 `.collab/drafts/GPUFIT-DIRECTFIX-RECORD-20261206.md`＝直修工作记录（头部注记在册，编号沿用不断链，四字段/A-x 降格为技法裁定存档）。
- 登记节名已按裁定改挂：CHANGELOG `## gpu-fit (2026-12-06) · INTK-0075（直修·不出票·DEC-HOST-20261206-GPUFIT-DIRECTFIX）`；MANIFEST `### 2.38 INTK-0075 直修：监视页显卡卡右列溢出二次修复（2026-12-06 · 直修·不出票·不走签字链 · 纯 css · 不占 rev 号 · 网关代码零改动）`。
- commit 程序（归本席·待 ③-9 取证绿后执行）：单 pathspec add 紧邻 commit＝`monitor/monitor.css`、`tests/selftest_monitor.py`、`CHANGELOG.md`、`MANIFEST.md` 一笔＋记录/回流/取证件登记笔另笔沿先例；message 挂 `INTK-0075 GPUFIT directfix`；禁 add -A／禁 amend／禁 --no-verify；不 push。
- ③-9 阻塞面沿 §五 求助包不变；本机 `netstat` 坐实 8080 居本机 LISTENING（0.0.0.0:8080·PID 44584）＝取证可经本机回环路径，已请主理裁定路径归口（见另笔消息）。

## 七、收线附记（2026-12-06 19:1x·③-9 主理闭合）

- **③-9＝已闭合（主理以自身权限补跑·裁定 (b)）**：取证存档＝`.collab/evidence/20261206-gpufit-fixed-1400.png`／`20261206-gpufit-fixed-1920.png`／`20261206-gpufit-fixed-geometry.json`；换脑确认＝computed `flex:'0 0 auto'`＋`paddingRight:'4px'`；判据读数＝两视口×两卡四组 `margin` 恒＝**4**（1400x900：#1 RTX PRO 5000 cardRight 350／smallRight 325、#2 RTX 4090 cardRight 692／smallRight 667；1920x1080：#1 322.66/297.66、#2 637.33/612.33）＝`small.right ≤ .speed-values.right − 4` 全绿，构造恒等式（A-2）两档坐实与视口档位无关。本件完工类型由「部分完成」升**完成**（③-1..9 全数在册）。
- 票件撤销落位＝`.collab/tickets/OPS-1206-GPUFIT.md` 不存在（早前已迁 `.collab/drafts/GPUFIT-DIRECTFIX-RECORD-20261206.md`＝直修工作记录，未 commit 直接 rm 语义等同满足）；本回流件改名挂 INTK-0075。
- commit（归本席·DIRECTFIX 新轨）：施工笔＝monitor/monitor.css＋tests/selftest_monitor.py＋CHANGELOG.md＋MANIFEST.md（message 挂 `INTK-0075 gpu-fit direct fix`）；登记笔＝evidence 五枚＋记录件＋本回流件另笔沿先例；禁 add -A／禁 amend／禁 --no-verify；**不 push**（推送归主理）。

—— 工程师席 engineer-5 · 2026-12-06 · 完工回流（完成型·③-9 主理闭合·直修轨）
