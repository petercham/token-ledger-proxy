# 回流件：TK-MAINT-HFREE-VURL-20261224-1 h_free / h_interrupt 补 V_URL

- 票 ID：`TK-MAINT-HFREE-VURL-20261224-1`
- 回流类型：**部分完成**（四型之一）——生产代码面 + 自测面全绿；票 §③-3/§③-4
  真机旗标消费取证未执行（施工席无现网权：不重启、不发 /free、不向 3001
  提交 prompt），留主理人排程在 3001 空闲窗口执行，取证件落位
  `.scratch/TK-MAINT-HFREE-VURL-20261224-1/`。**禁以本回流件判 §③-3/§③-4 绿。**
- 席位：工程师席 `hfree-eng`（本票唯一新鲜实例）
- 基线 HEAD：`477ea5b`（校准票 `888bf45` + 看门狗票 `477ea5b` 已入链；
  施工后未提交，提交由主理人另行入链）
- 解释器：`C:/Work/ComfyUI-cu121/python/python.exe`（3.12，带 aiohttp/yaml；
  默认 workbuddy 3.13.12 缺 aiohttp/yaml，跑既有册同样缺——非本票引入）

## 改动面（施工当拍现读行号）

`gateway/plugins/comfy_split/split_gateway.py`——仅两行循环元组，V_URL 末尾追加：

1. `h_free`：`:4651` 起，循环行 `:4653` `(D_URL, T_URL)` → `(D_URL, T_URL, V_URL)`；
   payload / `_post(base, "/free", payload)` / `except: pass` / `_HOT` 清理腿
   `:4662-4663` / `return web.json_response({})` 字节恒等。
2. `h_interrupt`：`:4667` 起，循环行 `:4674` `(D_URL, T_URL)` → `(D_URL, T_URL, V_URL)`；
   `payload = {}` / `can_read_body` 分支 / `_post(base, "/interrupt", payload)` /
   `except: pass` / `return web.json_response({})` 字节恒等。

`git diff -U0` 对拍：两行 `@@ -4653 +4653 @@` / `@@ -4674 +4674 @@`，无其余 hunk。
禁动面零 diff 直证：`_free` 本体（现读 `:1890-1894`）未触——新册 `STATIC _free`
格字节恒等钉绿；`_post` / `_get` 调用形制、路由注册、`_LEG_RECOVERY`、
`_post_failure_unload`、`_yield_reclaim`、`ledger_watchdog.py`、
`split_rules.py`、`cond_cache` 命中路、现网进程、`config.json` 零触。

## 漂移登记（票头现读 vs 施工当拍现读）

| 锚 | 票头现读 | 施工当拍现读 | 漂移 |
|---|---|---|---|
| `h_free` | `:4538-4551` | `:4651-4664` | +113（校准票下移） |
| `h_interrupt` | `:4554-4566` | `:4667-4679` | +113 |
| `V_URL` | `:144` | `:144` | 0（恒等） |
| `_free` | `:1779-1783` | `:1890-1894` | +111 |

`_bridge_cid` / `_submit_cid` 同值律零触；`_LEG_RECOVERY` 零改。基线已收口：
工作区改名半成品为未暂存的 `collector_proxy.py` / `ledger_watchdog.py` /
`plugin_bootstrap.py` 三文件（主理人已裁零触），`split_gateway.py` 本身工作树
干净（`git diff --cached` 空），故本票在干净基线上施工，无暂存态叠改问题。

## 测试面

- **新增** `tests/selftest_hfree_vurl.py`（17 格）：mock `_post` 记录
  `(base, path, payload)` 调用序列——① `h_free` 调用集 `== {D,T,V}` 顺序
  D→T→V、path `/free`、payload 透传、响应 `{}`；② `h_interrupt` 无 body
  payload `{}`、有 body 透传；③ T 腿抛异常 / V 腿 down 时其余两腿照发、
  响应仍 `{}`（异常隔离）；④ `h_free` `_HOT` 清理腿仍执行；STATIC 循环元组
  双含 V_URL 且无旧元组残留、`_free` 本体字节恒等；FLAG 判据形制五格——
  **仅 POST 200 判红**、空 prompt 后 `0 models unloaded.` 判红、`N>0`
  卸载行判绿、WS 回落 ≥1GB 判绿、回落 <1GB 判红。夹具零起真实 HTTP、
  零触真实宿主（沿 `selftest_pre_submit_calibration.py` 先例：TMP 夹具
  profile D/T/V 1101/2001/3001 + 声明件裁剪）。
- **滚更** `tests/selftest_termdom_rename.py` VA-1 `h_interrupt` 哈希钉
  `1968875b…` → `856b3a10…`（施工轮现算 `_vq_abody` 同选段形制，唯一 diff
  行＝循环元组；h_free 不在 VA-1 四枚内）。
- **滚更** `tests/selftest_comfy_split_parity.py` P1 `split_gateway.py` blob
  钉 `a4d1a598…` → `5c572590…`（CRLF→LF 归一态现算，P1 双态并收）。

## 测试读数（本轮实跑）

| 册 | 读数 |
|---|---|
| `tests/selftest_hfree_vurl.py`（新增） | **17 passed, 0 failed** |
| `tests/selftest_comfy_split_parity.py`（滚钉） | **73 passed, 0 failed** |
| `tests/selftest_pre_submit_calibration.py`（校准簇零扰动） | **43 passed, 0 failed** |
| `tests/selftest_termdom_rename.py`（滚 VA-1 钉） | **194 passed, 39 failed**——39 红为环境既存红（runtime handler 502 族 T/V 系） |

环境既存红独立复核：把 `split_gateway.py` 临时换回 HEAD 版本（`477ea5b`）
重跑 termdom，读数 `194 passed, 39 failed` 与施工版一致（施工版 VA-1 滚钉前
为 193/40，差的 1 枚正是本票改动的 `h_interrupt` 钉）；换回后已还原施工版，
`git diff --stat` 复核为两行改动。**本票施工对 termdom 零新增红。**
（换回/还原仅为只读复核手段，无 commit、无暂存操作。）

## 验收防假绿说明（本票核心）

宿主 `/free` 仅置旗标（`ComfyUI/server.py:1294-1313`），消费点在 prompt
执行完之后（`ComfyUI/main.py:435-447`）。本票自测只直证「循环覆盖 V_URL
且异常隔离」，**不构成释放证据**——新册 FLAG 五格钉死判据形制（仅 200
判红），票 §③-3 通过线（发 /free → 空 prompt → 3001 console `N models
unloaded.` N>0 或 WS 回落 ≥1GB）与 §③-4 interrupt 触达取证须主理人在
3001 空闲窗口真机执行，施工席本票未执行。`h_interrupt` 生效时点未在本票
现读宿主源码确认（施工席禁检索自救、票内仅载 /free 语义），QA/主理人取证
时现读 `server.py` interrupt 处理定行文面；若无 console 行，停手上报候裁。

## 副作用登记（票 §① G-3 / §③-6）

**3001 拆锚副作用**：人工 `/comfy/free` 命中 3001 后，宿主下次 prompt 消费
旗标 `unload_all_models()` 将拆 VAE 锚驻留（`--highvram` 契约），下次 VAE
解码重载税约 2-3 GB / 数秒——人工显式 free 的预期语义，本票只扩
`h_free`/`h_interrupt` 显式调用面，不改成功尾自动回收策略；QA 验收时不得
以「3001 WS 未回落」判红（拆锚后重载是预期）。

## 零触面直证

`git status --short`：`split_gateway.py`（两行）、`tests/selftest_hfree_vurl.py`
（新增）、`tests/selftest_termdom_rename.py`、`tests/selftest_comfy_split_parity.py`
（各一钉滚更）+ 本回流件；既有未暂存改名半成品三文件零触；未 commit。
