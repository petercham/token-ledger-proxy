# QA 独立验收结论件：rev17r OPS-1208-LEDGERALL「全部」读台账分页（DEPLOY-QA-GATE 闸）

- 验收席位：qa-5
- 验收对象：**待换窗代码**＝HEAD 链上 commit 47934d7（gateway/collector_proxy.py，GATEWAY_VERSION=rev17r）；在岗 8080 仍是 rev17q，**全程未触**（PID 624 未变）
- 通道：throwaway 实例（127.0.0.1:19080，lock_port 43980，假上游 19081）＋独立 config（.scratch 内）＋**真 data/auth-keys.json 键册原文件**＋当日台账副本（3.3MB，含种真子），起一次验毕即停
- 日期：2026-12-08
- 纪律遵守：未改任何代码/config/键册；未重启在岗 8080；探针与副本全部落 `.scratch/QA-ACCEPT-REV17R-20261208/`
- 探针件：`.scratch/QA-ACCEPT-REV17R-20261208/qa_run.py`（输出不含 key 明文）

## 判词

**可放行（换窗批须 py＋monitor 三件同窗生效）。**

七项验收全部通过：/ledger-recent default-deny 成立（免 key 401 字节对等＝闸后放置的机械证明）、真 key 200、limit 缺省 100／钳 500；250 条种真子＋8500 余垫行全量 18 页翻页零重叠零丢条、倒序严格单调、尾页 next_before=None、byte-offset 游标跨页稳定；3.3MB 文件首页最慢 0.028s（<1s 一个量级）＋代码现读确认无整读；/metrics 转发面 diff 零动、引擎默认视图 slice(0,12) verbatim、rev17q 六项面抽样在新实例全绿；机械套 proxy 72/72、monitor 80/80（47934d7 完整组合态）、gateway_status 15/18 无新增恶化；三枚目检 png 读数自洽。全程未触在岗 8080，自起实例关停归零。

**换窗纪律随判词一并登记（非阻塞但必须执行）**：monitor/** 为在岗进程盘读资产（DECISIONS 已补条），当前工作区＝「后端 rev17r＋前端已回滚 rev17q」的混窗止损态（bebdfd3）。**换窗必须 47934d7 的 gateway py＋monitor 三件随同一次重启生效**——分开生效即复现 19:0x「台账读数 404」故障。本判词仅对完整组合态有效。

## 逐项证据

### 0. 基线与通道 ✅
- `git log`：47934d7 在 HEAD 链上（ec995ce→47934d7→5a7802d→bebdfd3→eb14370）；现码 :90 `GATEWAY_VERSION = "rev17r"`
- 在岗基线：netstat `0.0.0.0:8080 LISTENING 624`；/capabilities rev17q（验收前后各一次，PID/版本均未变）
- throwaway：pid 60140，config 仅含 out_dir（.scratch 副本区）/listen 19080/upstream 19081/lock_port 43980/auth_key_files＝**生产键册原路径**；台账副本 3,300,273 字节／8772 行（头 250 种真子＝50 条 auth_reject＋200 条中文 label 行；尾部垫行过 3MB）

### 1. ③-1 default-deny ✅
- `/ledger-recent` 免 key → **401，body 与常量字节对等**（`==` 判等）——放置于闸后、不入 _AUTH_ALLOW 的设计即保证（代码 :1593-1610）
- 真 key（生产键册 fp=9eb6250d）→ **200**，limit=100 count=100 total=8766
- `limit=9999` → 200 `"limit":500, count=500`（钳 500 ✅）；缺省 → limit=100 ✅
- 参数防御：`limit=abc` → 400 `limit must be an integer`；`before=xyz` → 400 `before must be an integer byte offset`
- 带 key POST /ledger-recent → 200 透传上游（GET-only 本地路由的 POST 落 _pass_post；只记录，见观察项①）

### 2. ③-2 分页正确性 ✅
- 全量翻页扫（limit=500，18 页；超出「翻三页」要求）：每页 count=500（尾页 272），**页内倒序单调 True（全页）**、**跨页衔接 seq 严格 −1 连续 True（全页）**
- 汇总：**8765 个种入 seq 与文件真值 set-equal＝True，missing=0，overlaps=0**（0.81s 扫完）；含网关自写 7 行（无 seq）也全部入页未扰乱游标
- 尾页 next_before=None ✅
- byte-offset 游标语义：连续两次 `limit=100` 首页 next_before 完全相同（3264749）＝跨页/重复请求稳定 ✅
- 种真子 250 条（含 50 auth_reject 行、CJK label 行）全部扫到 ✅；翻页途中文件被探针 401/chat 请求实时追加仍零丢条（并发增长下 byte-offset 游标的强证明）

### 3. ③-3 有界读取 ✅
- 3.30MB 当日文件，首页 ×3：0.018/0.003/**max 0.028s**（要求 <1s，余量一个量级）
- 代码现读：`_ledger_page` 尾读＝`f.seek(start)`＋`f.read(lo - start)`（≤64KiB 反向块）；total＝`f.read(CHUNK)` 64KiB 前向计数循环——**台账路径零 readlines()／零整文件 read()**。文件其余 `.read()` 命中均为 HTTP 响应体消费（转发面既有形态），不在台账读取路径

### 4. ③-4 零回归 ✅
- `git show 47934d7` gateway 文件 diff＝仅版本 bump＋两个新函数＋闸后一个路由插入；**/metrics 转发块（req = urlreq.Request…）零改动**（diff 上下文行 verbatim）
- 47934d7 版 monitor.js：`requests.slice(0, 12)` verbatim（:753）＝默认「只看最近」仍 12 条；`/metrics?requests=all` fetch 计数＝**0**（退役干净）
- rev17q 六项面抽样（throwaway 上）：白名单 /capabilities /health /monitor /ext.json /gateway/status 免 key 全 200；/metrics /unload /V1/MODELS /v1/../../ /v1/models 免 key 全 401 **字节对等**；真 key chat POST → 200（假上游中继）

### 5. ③-5 机械套独立复跑 ✅
- `selftest_proxy`：**72/72**（工作区二次跑＋47934d7 worktree 跑均 72/72；**首跑一次 71/72**＝`gate:3rd stream survives full queue with heartbeats` 计时敏感项偶发红，二次复跑绿＋两次独立环境绿，非 rev17r 相关，登记为计时偶发）
- `selftest_monitor`：工作区 79/80（失败项＝LEDGERALL 双源静态钉——**混窗止损态使然**：bebdfd3 把 monitor 三件回滚 rev17q 而 tests 仍钉 rev17r，属已登记的临时态，非 rev17r 代码缺陷）；**47934d7 完整组合态 worktree 复跑＝80/80**（worktree 用毕已 `git worktree remove` 清理，`git worktree list` 仅剩主仓）
- `selftest_gateway_status`：**15/18**，失败三项 GS-2/GS-4/GS-5 与 rev17m engine_live 挂账基线逐项吻合，无新增恶化

### 6. 目检证据复核 ✅
现读 `.collab/evidence/` 三件：
- `20261208-ledgerall-engine12.png`：引擎视图**恰 12 个数据行**（19:03:28→18:52:28），右上按钮「全部（12）」——与 slice(0,12) 读数自洽 ✅
- `20261208-ledgerall-ledger100.png`：台账模式，底部「网关台账 2026-12-08（**第 1 页 · 已载 100 / 共 3,462 条**）」，按钮「台账（第 2 页 · 共 3,462 条）」＋「只看最近」；**5 条「拒」徽章行**（none /slots、none /metrics＝auth_reject 行不隐藏、S-4 ✅），key label＋route 骑时间列（机主…）✅
- `20261208-ledgerall-paged200.png`：「第 2 页 · **已载 200** / 共 3,462 条」，按钮推进「第 3 页」；顶部行与 ledger100 完全一致＝新页向下追加不重排 ✅
- 三件读数链自洽：12（引擎默认）→ 已载 100（第 1 页）→ 已载 200（第 2 页），总数 3,462 恒定
- 如实登记：ledger 两件的截图为视口顶窗（可见 9-10 行）＋底部累计读数，非 100/200 行全 DOM 展开截图；自洽性经「已载 N」读数与页码推进判定，判定成立

### 7. 零断连红线 ✅
- 全程：8080 PID **624 未变**、终检 /capabilities 仍报 **rev17q / 0.0.0.0:8080**（在岗未被换窗）
- throwaway 实例 terminate 关停后终检 netstat：**19080/19081/43980 零 LISTENING**（计数归零 ✅）

## 阻塞项清单

无。

## 观察项（P3·非阻塞·随换窗批转工程席知悉）

① 带 key `POST /ledger-recent` → 过闸后落 _pass_post 透传上游（本地路由 GET-only）。无泄露面（需 key），与 rev17q 观察项③同族（闸不分方法），记录知悉。
② selftest_proxy `gate:3rd stream…` 项存在计时敏感偶发（本次 1/3 红）。建议工程席后续给它与其它计时断言同级的宽容带；不构成换窗障碍。
③ 工作区现态＝混窗止损态（前端回滚＋tests 钉 rev17r）：selftest_monitor 在工作区跑必 79/80。**换窗完成（py＋monitor 同窗重启）后该钉自然归 80/80**——换窗当日建议主理复跑一次机械套收口。

## 过程记录

骨架落盘 → git 链/版本/diff 现读 → 台账副本＋独立 config＋假上游 → throwaway 起一次跑七项探针（qa_run.py）→ 实例关停 → 机械套复跑（工作区 proxy 两跑＋monitor＋status；47934d7 worktree 补跑 monitor/proxy 后清理）→ 三枚 png 目检 → 终检 netstat＋在岗版本。
副本台账、独立 config、探针全部居 .scratch；worktree 已清理；未触碰 gateway/、tests/、monitor/、config.json、data/auth-keys.json 写操作。

## 投递前对账

本件不引用 claim-commitment-governance claim 登记表内主张——槽行义务不适用，如实登记：不适用（非引用面投递）。
