# QA 验收签：TK-MAINT-HFREE-VURL-20261224-1 h_free / h_interrupt 补 V_URL

- 验收席位：QA 席 `hfree-qa`（新鲜实例，未参与本票实现）
- 验收对象：工程师回流件 `.collab/returns/engineer/RTN-TK-MAINT-HFREE-VURL-20261224-1-v1.md`（101 行，回流类型＝部分完成）
- 基线 HEAD：`477ea5b`（验收当拍 `git rev-parse --short HEAD` 复核一致）
- 解释器：`C:/Work/ComfyUI-cu121/python/python.exe`（3.12，与回流件同口径）
- 验收方式：只读验收＋独立复跑；除本签外禁改任何文件；未 commit；零杀零启零重启现网进程；无现网权（未向 3001 发 /free、未提交 prompt）。
- 验收当拍临时操作：仅为 termdom 基线对照，`split_gateway.py` 临时换 HEAD 版跑完后立即从备份还原，`git diff -U0` 复核还原后仍为两行 diff；对照取证件落 `.scratch/TK-MAINT-HFREE-VURL-20261224-1-qa/`（`termdom-worktree.txt`／`termdom-head.txt`／两份 `*-fails.txt`／`split_gateway.worktree.bak`）。

## 总判

**机械面（§③-1／§③-2／§③-5／§③-6）全绿；§③-3／§③-4 真机取证未执行＝未闭项，不得判绿、亦不得判红**——留主理人排程 3001 空闲窗口执行。回流件「部分完成」定性与本签一致。

## §③-1 循环成员静态直证 —— 绿

- `git diff -U0 -- gateway/plugins/comfy_split/split_gateway.py`：仅两 hunk、两行：
  - `@@ -4653 +4653 @@ async def h_free(request):` `(D_URL, T_URL)` → `(D_URL, T_URL, V_URL)`
  - `@@ -4674 +4674 @@ async def h_interrupt(request):` `(D_URL, T_URL)` → `(D_URL, T_URL, V_URL)`
  - V_URL 末尾追加，D/T 顺序恒等。
- 全文 `grep -n "for base in"` 仅两处，均含 V_URL。
- `_free` 本体（现读 `:1890-1894`）零 diff；新册 STATIC 格字节恒等钉独立复跑绿（见 §③-2）。
- `_post`/`_get` 调用形制、路由注册（现读 `:6813-6814` `add_post("/comfy/free", h_free)`／`add_post("/comfy/interrupt", h_interrupt)`）、`_HOT` 清理腿（`:4662-4663`）、`_LEG_RECOVERY`、`_post_failure_unload`、`_yield_reclaim` 均零 diff（`git diff` 全量 6 文件对拍：仅 split_gateway.py 两行＋两滚钉册＋三改名半成品）。
- 现读两函数体确认其余字节恒等：payload 透传、`_post(base, "/free"/"/interrupt", payload)`、`except: pass`、返回 `{}`。

## §③-2 自测全绿 —— 绿

独立复跑（工作区施工版）：

| 册 | 独立复跑读数 | 回流件读数 |
|---|---|---|
| `tests/selftest_hfree_vurl.py`（新增 17 格） | **17 passed, 0 failed**（exit 0） | 17/0 ✓ 一致 |
| `tests/selftest_comfy_split_parity.py`（滚 P1 钉） | **73 passed, 0 failed**（exit 0） | 73/0 ✓ 一致 |
| `tests/selftest_pre_submit_calibration.py`（回归直证） | **43 passed, 0 failed**（exit 0） | 43/0 ✓ 一致 |
| `tests/selftest_termdom_rename.py`（滚 VA-1 钉） | **194 passed, 39 failed** | 194/39 ✓ 一致，39 红基线对照见下 |

新册逐格复核：G1 h_free D→T→V 顺序＋path `/free`＋payload 透传＋响应 `{}`；G2 h_interrupt 无 body payload `{}`／有 body 透传；G3 T 腿抛异常、V 腿 down 时其余腿照发＋响应 `{}`（异常隔离）；G4 `_HOT` 哨兵清理仍执行；STATIC 双循环含 V_URL、无旧元组残留、`_free` 本体字节恒等；FLAG 判据五格——仅 POST 200 判红、空 prompt 后 `0 models unloaded.` 判红、`N>0` 判绿、WS 回落 ≥1GB 判绿、<1GB 判红。夹具零起真实 HTTP、零触真实宿主（mock `_post` 记录序列），复跑确认。

## 滚钉现算复核 —— 绿

- **parity P1 blob 钉**：`git show HEAD:...` blob＝`a4d1a598bfd72f93511170993e23216190ab985f`（与旧钉一致）；工作区文件 CRLF→LF 归一后 `git hash-object`＝**`5c572590e1ffeef242894ffa3c75046467ee66c2`**，与新钉 MATCH；工作树 raw 哈希同值（attr i/lf w/crlf）。
- **termdom VA-1 h_interrupt 钉**：按册内 `_vq_abody` 同选段形制现算——工作区 `856b3a10d5c1edb4bebab83596d5e77a91816b492110a27ca5e649e2e4714acb` 与新钉 MATCH；HEAD 版现算 `1968875bfecc5051d49363ebbbe9aad15d18f5973a3afb7d5b98986f1e27cd2f` 与旧钉一致，唯一 diff 行＝循环元组（h_free 同改但 VA-1 四枚不含 h_free，滚钉只滚 h_interrupt 一枚，口径成立）。

## termdom 39 红基线对照 —— 零新增红（红项集合一致）

方法：工作区施工版跑 termdom 记 FAIL 集合；`split_gateway.py` 临时换 HEAD 版（`477ea5b`）重跑记 FAIL 集合；跑完即还原（`git diff -U0` 复核还原后仍为两行 diff）。

- 工作区：194 passed, 39 failed。
- HEAD 基线：193 passed, 40 failed。
- FAIL 集合 `diff`：仅一行为差——HEAD 多一枚 `VA-1 四枚本体零改 async-aware 钉`（`h_interrupt got=1968875b…`，旧钉对新码不符），即本票改动后由滚钉修复的 1 枚；其余 39 红逐行一致（环境既存红：runtime handler 502 族 T/V 系）。
- 结论：**施工对 termdom 零新增红**，回流件「环境既存红」定性成立；非仅比总数，红项集合已逐项对拍。

## §③-5 禁动面对拍 —— 绿

- `git status --short` 施工面：`split_gateway.py`（两行）、`tests/selftest_hfree_vurl.py`（新增）、`tests/selftest_comfy_split_parity.py`、`tests/selftest_termdom_rename.py`（各一钉滚更）＋回流件。
- `gateway/collector_proxy.py`／`ledger_watchdog.py`／`plugin_bootstrap.py` 三文件 diff 仅改名引用（`comfy_gateway`→`split_gateway` 注释与 import），既有半成品、非本票；本票零触。
- `.collab/tickets/`、`docs/`、宿主源码、启动脚本、`config.json` 零触。

## §③-6 副作用登记 —— 绿

回流件 §「副作用登记」行 91 起一行登记在册：3001 拆锚副作用（人工 `/comfy/free` 命中 3001 后 VAE 锚拆驻留，下次解码重载税约 2-3 GB/数秒），并明示「QA 验收时不得以『3001 WS 未回落』判红」。QA 按此口径执行。

## §③-3 / §③-4 未闭项登记 —— 待主理人排程（既不判绿也不判红）

- **§③-3 真机旗标消费取证未执行**：发 `/comfy/free` → 3001 空 prompt → console `N models unloaded.`（N>0）或 WS 回落 ≥1GB（三选一证据面须指明）。施工席无现网权未执行，QA 同样无现网权（本轮未发 /free、未提交 prompt、未重启网关/宿主），**本签不对该项下绿/红结论**。新册 FLAG 五格仅钉死判据形制（仅 POST 200 判红），不构成释放证据——与票防假绿口径一致。
- **§③-4 h_interrupt 真机触达取证未执行**：3001 长 prompt 在飞时 `POST /comfy/interrupt`，现读 3001 console interrupt 生效行或 prompt 被中断；宿主 interrupt 生效时点/行文面未现读确认（回流件已如实申报），取证时现读 `ComfyUI/server.py` interrupt 处理定行文面；若无 console 行，停手上报候裁，禁以「请求发出」判绿。
- **待办**：主理人排程 3001 空闲窗口（无 V 腿作业在飞）执行 §③-3／§③-4，取证件落 `.scratch/TK-MAINT-HFREE-VURL-20261224-1/`（console 摘录＋WS 读数＋/free/interrupt 响应），取证完成后另行收口判据。

## 判词归属

本签为 QA 独立验收结论件（机械面判定＋独立复跑读数）；§③-3／§③-4 真机取证的最终判词待主理人排程取证后另行签署，本签不预判。
