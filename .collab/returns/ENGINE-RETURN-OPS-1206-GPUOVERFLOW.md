# ENGINE-RETURN-OPS-1206-GPUOVERFLOW · 完工回流件（回流四型之「完成」）

- 席位：工程师（software-team-engineer-4）· 日期 2026-12-06
- 票：`OPS-1206-GPUOVERFLOW`（票现读 sha256 实算 `f50471df33894cf1954f3d9a7a5592b21ee2ba79addcc0101554db4e5d1e805e`＝与派发登记一致；票体零触碰）
- 租约 hash：`38f50e0a444eba4ec6ed107a254ecb9a02beb055a0e64828bcc041de1b2cec21`（path_globs 内写盘，越界零发生、deny 零触发）
- commit：`0e1b9fd`（S-1/S-2 施工笔：monitor/monitor.css＋tests/selftest_monitor.py）＋ `6f35c2c`（S-3 登记笔：CHANGELOG.md＋MANIFEST.md 2.36 节）；信息均挂票号 OPS-1206-GPUOVERFLOW；未 push＝推送归主理
- 开端 HEAD（本席施工起笔实测）：`3b943b1`；票 ANCHOR＝`00afac8`，`00afac8..3b943b1` 仅一笔＝本票票本体登记笔＝主理登记笔归因照登（沿 GPUSPLIT/GPUDEDUP 先例）。开端 `git status --porcelain`＝0 行。

## 一、写入清单（字节数＋sha256 前→后，工作区 CRLF 面）

| 文件 | 字节 前→后 | sha256 前→后 |
|---|---|---|
| `monitor/monitor.css` | 13285 → 14136 | `ffc4223e5dbcba1eabee1a437151694e1bf0f00bcec4783640ac5093035667ac` → `0946570e654e16015594f2d2466019f920cce63633ab58f8226fff02ba2f09fa` |
| `tests/selftest_monitor.py` | 75612 → 76569 | `e919470b4aa48b095c066156cb4f68def45698c6793af18ac2857c53152b638a` → `d22185976e38b0bb6f4b4ac299db08e447fa5f445607eac8ab806c05c44944b9` |
| `CHANGELOG.md` | 62865 → 63554 | `c4321f1f1c8f6a8b5ed809477dd44123aa4ca3c3799f8f29f99c3b3581aca143` → `4c3f7101599b743d0bd4af98ad92661fdf2ae021fb28ed3fc280ea4a3d7c60f7` |
| `MANIFEST.md` | 119923 → 122432 | `cb8bfbe76742ae198631e3fb81cf8ac0b8afc9e34ba0528a5b258219bfc44c28` → `d70b521dbb45de91dac9f2103aedaed61caee6b7ba0b42f55877b4661f704c88` |

（前值＝ANCHOR `00afac8` blob 按 core.autocrlf=true 归一 CRLF 后实算；后值＝工作区现读实算。）

## 二、改动 verbatim

**S-1 · monitor/monitor.css（插入位＝现读 :177 `.speed-values .st-metric__value{…}` 之后，GPUSPLIT 无独立锁块＝插入锚即票 ②-3 所钉 :177 行后）追加**：

```
/* OPS-1206-GPUOVERFLOW：显卡卡右列＝大数字＋「 / N GB」长单位，:177 的 2.2vw 是视口刻度非卡宽刻度，
   1920px 屏恒满档 32px；最窄卡（280px 格，内容宽 240px）装不下数字＋单位＋左列之和，nowrap 下外溢卡框。
   修法＝仅对显卡卡（属性选择器取值 gpu）右列降字号阶梯＋缩单位＋收列间距；速度/CPU 等卡选择器不匹配零影响。
   宽度预算见票 A-3（E-估算级）：右列 ≈93px＋左列 ≈130px＋gap 8px ≈ 231px ≤ 240px。 */
.metric-card[data-mx-section="gpu"] .speed-values{gap:var(--st-s-2)}
.metric-card[data-mx-section="gpu"] .speed-prefill .st-metric__value{font-size:clamp(var(--st-fs-lg),1.9vw,22px)}
.metric-card[data-mx-section="gpu"] .speed-prefill .st-metric__value small{font-size:var(--st-fs-xs);margin-left:2px}
```

三行规则 verbatim 逐字＝票 ②-3 贴行；既有行零改写（:119/:122/:172/:174-176/:177 未动，③-3 辅锁坐实）。

**如实申报（一处注释行文微偏·判据内自裁）**：票 ②-3 注释块第三行含字面 `data-mx-section="gpu"`，与 ③-3 计数锁 `grep -c 'data-mx-section' monitor/monitor.css`＝**3**（＝三条规则独占）存在票内互斥——照贴注释则该计数＝4 判红。两判据取机械闸侧：注释该短语改「属性选择器取值 gpu」，三条规则行与注释其余行逐字照票。规则级 verbatim（③-3 三枚 grep -F）、新断言名、计数、编码、版本锁全部零偏。若主理/QA 判该注释须 verbatim，则票 ③-3 计数值需修票＝走修票权，本席不擅改。

**S-2 · tests/selftest_monitor.py（插入位＝现读 :539 GPUSPLIT 锁块 `gpu mem value rides pv slot` rec 之后）追加**：

```
    # ---- OPS-1206-GPUOVERFLOW S-2: gpu right-column overflow fix (css) locks ----
    _gpu_r1 = b'.metric-card[data-mx-section="gpu"] .speed-values{gap:var(--st-s-2)}'
    _gpu_r2 = b'.metric-card[data-mx-section="gpu"] .speed-prefill .st-metric__value{font-size:clamp(var(--st-fs-lg),1.9vw,22px)}'
    _gpu_r3 = b'.metric-card[data-mx-section="gpu"] .speed-prefill .st-metric__value small{font-size:var(--st-fs-xs);margin-left:2px}'
    rec("gpu right column overflow fix: gpu-scoped font ladder + compact unit (css)",
        css is not None
        and _gpu_r1 in css[0] and _gpu_r2 in css[0] and _gpu_r3 in css[0]
        and css[0].count(b'data-mx-section="gpu"]') == 3,
        "r1=%s r2=%s r3=%s mxcount=%s" % (
            css is not None and _gpu_r1 in css[0],
            css is not None and _gpu_r2 in css[0],
            css is not None and _gpu_r3 in css[0],
            css[0].count(b'data-mx-section="gpu"]') if css else "-"))
```

既有断言零改动（GPUSPLIT 三锁、node `_GPUSPLIT_SMOKE`、css served 锁、对齐锚锁全绿自证）。

**S-3 · CHANGELOG.md 置顶节**（样张名照票 `## gpu-overflow-fix (2026-12-06) · OPS-1206-GPUOVERFLOW`）＋ **MANIFEST.md 2.36 节**（倒序置顶于「三、如实登记」前，形制沿 2.34/2.35 先例）。

## 三、③ 八条读数（完工后 HEAD `6f35c2c` 上复跑）

1. 闭集：`git diff --name-only 00afac8 | grep -vE '^(monitor/monitor\.css|tests/selftest_monitor\.py|CHANGELOG\.md|MANIFEST\.md|\.collab/tickets/OPS-1206-GPUOVERFLOW\.md)$' | wc -l` ＝ **0**（diff 面五文件＝四施工文件＋票本体登记笔）。
2. js 零触碰：`git diff 00afac8 -- monitor/monitor.js | wc -l` ＝ **0**。
3. css 规则级锁：三枚 verbatim `grep -cF` ＝ **1/1/1**；`grep -c 'data-mx-section'` ＝ **3**；`grep -c 'clamp(20px,2.2vw'` ＝ **1**；`grep -cF '.st-metric__value small{font-size:var(--st-fs-md)'` ＝ **1**；`grep -cF 'min-height:var(--st-fs-stat);white-space:nowrap}'` ＝ **1**；`grep -c 'white-space:normal'` ＝ **0**。
4. 主套：`python tests/selftest_monitor.py` ＝ **73/73 PASS**，退出码 **0**；新断言原始行＝`PASS  gpu right column overflow fix: gpu-scoped font ladder + compact unit (css)  r1=True r2=True r3=True mxcount=3`。
5. 四回归：proxy **46/46**、gateway_status **18/18**、registry **6/6**、daily_report **15/15**，退出码均 **0**。如实申报：selftest_proxy 首轮一次 `FAILED: gate:3rd stream survives full queue with heartbeats`（心跳节拍类抖动），当轮及后续三轮复跑均 46/46 退出码 0；本票 diff 面不含 gateway/（③-6＝0 行），该用例与本票改动无因果，按抖动照登。
6. 邻面：`git diff 00afac8 -- gateway/ monitor/monitor.js monitor/monitor_ext.py monitor/ext.js monitor/monitor.html monitor/monitor-sprite.svg | wc -l` ＝ **0**。
7. 编码锁：`monitor/monitor.css` 与 `tests/selftest_monitor.py` 逐件 python 断言（noBOM＋全 CRLF）退出码 **0**；CHANGELOG.md（BOM＋CRLF）/MANIFEST.md（noBOM＋CRLF）字节形态沿基线未变。
8. 版本锁：`grep -n 'GATEWAY_VERSION = "rev17k"' gateway/collector_proxy.py | wc -l` ＝ **1**（未 bump）。

## 四、施工面自查

- `.scratch/OPS-1206-GPUOVERFLOW/`：施工用插入脚本三件（insert_css.py／insert_test.py／insert_reg.py）已于 commit 前 `rm -rf` 清零，现 `ls` 不存在；仓根 `.scratch/` 其余内容为票前既有物未触碰。
- 提交程序：单 pathspec `git add <file>` 紧邻 commit 两笔；无 add -A、无 amend、无 --no-verify；message 均挂票号。未 push。
- deny 面零触发：monitor.js／gateway／monitor_ext.py／ext.js／html／config／docs 等全部零触碰。

—— 工程师席 software-team-engineer-4 · 2026-12-06 · 完工回流（完成型）
