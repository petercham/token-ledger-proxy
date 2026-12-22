# RTN-TK-MON-PLUGCARD-20261222-1-v1 — 完工回流件（维护·功能变更票·施工票通道）

- 票 ID：`TK-MON-PLUGCARD-20261222-1`
- 票名：监控页两枚插件卡内容规格 v2 落地——卡1 `status-llm`＋卡2 `status-mmd`＋`/ext.json` gate 段补 `port` 键
- 回流型：**完成**
- 施工席：plugcard-eng（本票唯一新鲜实例）
- 锚点：`383e77b`
- 回流日期：2026-12-22
- 零 commit 零 push（入链候主理人裁·沿 PLUGSEM 先例）
- **裁后补记＝见 §七**（主理人 L2 裁：开放项②准处置 (a)＝monitor_ext 顶层补 inflight 出包键；开放项③复核认可；开放项④另笔处置）

---

## 一、根因与目标回顾

监控页两枚插件卡内容规格 v2（票面 §②）：卡1 `status-llm`（LLM 类后端三元组：端口 8787／当前任务数 gate.inflight／最大并发 10）＋卡2 `status-mmd`（MMD 后端三元组：端口 8080／当前任务数 in_flight_total／最大并发 1 静态声明如实标）＋`/ext.json` gate 段补 `port` 键（只读增键＝向后兼容超集）。运维三秒可读判据 B1-B10。

## 二、择定形制（施工裁定·票面授权面）

### 2.1 gate 点路径形制裁定（票面 §2.3 开放项·授权施工席定形）

票面开放项＝「/ext.json 的 gate 三键在子对象内而 declaredValue 现腿只读顶层——取值形制（顶层键 vs gate. 点路径）归施工席定形但须在回流件申报」。

**裁定＝副行三元组走 `box` 点路径臂（申报面词汇），主数值位维持顶层键直读零动。**理由：

1. 票面 §2.1 白纸锁定主数值位＝「渲染腿 declaredValue 按名直读顶层标量 `inflight`」＝主数值位顶层直读是票面锁定形制（非施工席可裁面）；
2. 副行三元组 port/inflight/limit 三键在 /ext.json 响应内全部位于 `gate` 子对象＝顶层直读恒缺＝副行必须点路径；
3. 形制＝段内声明 `sub_rows` 行对象携 `box` 键（值＝点路径前缀，如 `"box": "gate"`）＝渲染腿 `dotRead` 逐段下钻取容器、行 `key` 为末段键名＝申报面词汇（内核零解释只查形状＝K-6 律镜像）；
4. `dotRead` 为新增通用取值腿（monitor.js）：键含 "." 逐段下钻，顶层键零 "." 原样直读＝零声明行为逐字不变（向后兼容超集）；
5. 主数值位 `pluginMainValue` 声明臂零动（票面 §2.3 白纸「主数值位 pluginMainValue 声明臂零动」）＝value_key 顶层直读；status-llm 主数值位要现跑可答需 /ext.json 顶层有 `inflight` 键——**现势 monitor_ext 出包顶层无 inflight 键**（gate 段内含 inflight），见 §五开放项申报②。

### 2.2 副行三元组行三臂互斥律（申报面词汇）

每行 `{key, ...}` 三臂三选一（插件侧辅钉形状闸强制）：
- `value`＝静态声明如实标（面值直渲·禁嗅探禁编造·如 status-mmd `max_concurrency 1` 恒标）；
- `box`＝同源面点路径直读（如 status-llm `{"key": "port", "box": "gate"}`）；
- `sub_port_key`＝跨面旁路读数（如 status-mmd `{"key": "port", "sub_port_key": "gateway.listen"}`＋段级 `sub_port_byp` 旁路面）。

行携两臂＝形制歧义＝拒。port 行判定由申报驱动（`sub_port_key` 在场即旁路臂），零码面硬键名分支。

### 2.3 status-mmd 端口旁路取数（票面 §2.3 白纸点名）

段级 `sub_port_byp`＝旁路面面值（`/v1/capabilities`·免鉴权现势键）；port 行携 `sub_port_key`＝键名面值（`gateway.listen`·点路径经 dotRead 下钻）；渲染腿拍内幂等缓存 `sec.__portByp`；旁路失败/键缺位/坏形＝null＝端口位如实标缺（缺位不猜律＝B4/B9）。**端口段推导 JS 腿形制**＝`lastIndexOf(":")` 取尾段（rpartition(":") 同义＝IPv6/多冒号 hosts 稳）＝票面 §2.2 端口段推导律的 JS 形制（Python rpartition 方法 JS 不存在＝施工席定形申报）。

### 2.4 gate.port 值源链（票面 §2.4 定形制四步全落）

1. **值源链**＝config.json `upstream` → collector_proxy `_gate_params` 每请求热读腿 `int(str(c.get("upstream","")).rpartition(":")[2])` 推导（沿 :1398 engine_port 同款律·rev17l config-declared 律）→ 全局 `_last_port`（沿 `_last_limit` 同款先例＝改 upstream 保存即效零重启）；
2. **携带腿**＝`_push_gate` 出包口单点携带（全部 push 调用点 :693/:738/:2742/:2893 共用＝零遗漏）；`_last_port` None＝键不写入＝缺位如实（与 Gate.snapshot 本体解耦＝snapshot 形状零触）；config 不可读臂＝`_last_port = None`；
3. **出包腿**＝monitor_ext.py gate 白名单扩 `port` 键（`if k in g` 跳过律现成＝零新增分支＝老消费方零破坏 B10）；
4. **键语义白纸入码注**＝port＝引擎在岗口（8787）＝config-declared 推导值＝对表身份读数非连接入口（沿 TK-OPS-GWENGP :1392-1396 语义三分纪律）＝码注在册。

### 2.5 source_face=/ext.json 合法性界定（票面 §2.5）

plugin_declaration.py 旁注白纸随落＝「source_face=/ext.json＝内核自有观察面入插件申报（主理人 L2 裁定 2026-12-22·K-6 形状闸合法）」＝契约 K-6 律内核零解释只查形状（source_face 只是路径面值字符串）。

### 2.6 段数现读裁定（票面 §2.2 表述 vs 两枚新卡对齐）

票面 §2.2 白纸「两枚旧段合一枚＝observability 数组由 2 段变 1 段」与 §2.1「现 status-unified → status-llm」「§2.2 现 status-capability → status-mmd」存在表述张力。**施工席现读裁定＝净结果仍为 2 段**：status-unified 段更名 status-llm（源面改 /ext.json·主数值位 gate.inflight 口径）；status-capability 段更名 status-mmd（源面 /comfy/ports→/comfy/status·value_key routable→in_flight_total）＝两旧段身份与源面全部重排＝「两旧段合一枚」语义落实为「旧两段身份归一重排为两枚新卡段」。**申报候主理人复核**（若裁「净 1 段」＝status-llm 并入 status-mmd 或另有形制，须另笔修票）。

## 三、改动清单（十文件·写域闭集内）

| 文件 | 改动 |
|---|---|
| `gateway/collector_proxy.py` | `_last_port` 全局＋`_gate_params` 推导腿（upstream 端口段·ValueError=None）＋config 不可读臂置 None＋`_push_gate` 单点携带（port 在场才写）＋键语义白纸码注 |
| `monitor/monitor_ext.py` | gate 出包白名单扩 `port` 键（`if k in g` 跳过律）＋白纸码注 |
| `monitor/monitor.js` | 新增 `dotRead` 点路径直读腿＋`fetchPortByp` 旁路预取腿（lastIndexOf 端口段）＋`declaredValue` 空值守卫（点路径缺段入参禁炸）＋`fillFrameCard` 副行三元组键序臂（sub_rows 三臂互斥·拍内幂等旁路缓存）＋零声明 else 臂现势序逐字不变 |
| `gateway/plugins/comfy_split/plugin_declaration.json` | observability 两段改值更名（status-llm/status-mmd）＋sub_rows/sub_port_byp/sub_port_key 声明键（两卡面值票面锁定） |
| `gateway/plugins/comfy_split/plugin_declaration.py` | 段键闭集扩三枚（sub_rows/sub_port_byp/sub_port_key）＋行三臂互斥律形状臂＋sub_port_byp/box/sub_port_key 非空形状臂＋§2.5 合法性旁注白纸 |
| `config.json` | backend_plugins[0].observability 与声明文件逐字同拍（双钉零漂移·W5 钉直证） |
| `tests/selftest_monitor.py` | PLUGCARD 三元组 node 桩夹具五格（G-C1 键序／G-C2 静态声明／G-C3 旁路／G-C4 缺位／G-C5 box 臂）＋PLUGIN_META 静态钉随修注＋gate 键集恰集断言随修注（B10 超集直证面） |
| `tests/selftest_plugin_registry.py` | W1-W5 臂（两卡形制双闸 PASS／负臂五枚／旁路键负臂／两臂互斥／双钉同拍面值一致性） |
| `tests/selftest_proxy.py` | PLUGCARD P1-P3 三态钉（upstream 正常＝port int／缺位＝键不携／坏形＝键不携·in-process throwaway 子进程直调腿沿 _kd_pull_cap 先例） |
| `tests/selftest_comfy_split_parity.py` | 两枚 blob 钉现算滚更（plugin_declaration.py 9d93da34→cf692226／plugin_declaration.json d6a8ea17→5fe636e0）＋随修注 |
| `tests/selftest_termdom_rename.py` | T8b faces 恰集随修（["/comfy/ports","/comfy/status"]→["/ext.json","/comfy/status"]）＋随修注 |

**禁动面零触自证（git diff 直证）**：`gateway/plugins/comfy_split/comfy_gateway.py` 零行／`gateway/plugin_registry.py` 形状闸零动（内核闸对段内野键零查＝新键天然合法＝票面禁动面合规）／`gateway/observability_container.py` 零动（新键不入 SECTION_META_KEYS＝走容器业务字段透传天然携带＝渲染腿 sec 可见＝零 META 扩）／零新契约键（value_key/value_unit/source_face 够用）／零新路由零新免鉴权面（/v1/capabilities 与 /ext.json 皆现势面复用）／value_scope 零提。

## 四、测试读数（修后全量复跑）

| 册 | 读数 | 备注 |
|---|---|---|
| `selftest_monitor.py` | **106/106 PASS** | 含 PLUGCARD G-C1…G-C5 五格全绿 |
| `selftest_plugin_registry.py` | **71/0 PASS** | 含 W1-W5 全绿（双钉同拍面值一致性直证） |
| `selftest_comfy_split_parity.py` | **55/0 PASS** | 两枚 blob 钉现算滚更后全绿 |
| `selftest_observability_container.py` | **28/0 PASS** | 零改动（新键透传臂零触容器） |
| `selftest_termdom_rename.py` | **230/0 PASS** | T8b 随修后全绿（anaconda 基座口径＝册首白纸在册） |
| `selftest_proxy.py` | **100/101 PASS** | PLUGCARD P1-P3 三态全绿；唯一红＝keydist ③-7 编码钉（MANIFEST.md 全 LF vs 钉面值 CRLF）＝**HEAD 既有在途态**（git status 工作区干净＝非本票写入面）＝如实申报候主理人裁（处置面＝另笔随滚或修钉，本票零触 MANIFEST.md） |

**node --check monitor/monitor.js**＝通过（修后复跑在册）。

**B1-B10 验收判据自证**：
- B1/B2＝主数值位 count 单位「个」直渲（G-C2 桩 7 个／G-C5 桩 3 个）；
- B3＝LLM `limit 10` 现势可渲（G-C1）；MMD `max_concurrency 1` 静态恒标（G-C2）＝零 10 冒充；
- B4＝端口缺位不猜（G-C4 旁路失败标缺零编造）；
- B5＝limit 单源（gate.limit）；
- B6＝fail-soft 单卡 unavailable（现势臂零触）；
- B7＝副行零硬件键混入（G-C1 ram/gpu 零命中直证）；
- B8＝gate.port 现跑可答（P1 三态直证 8787 口径＝config upstream 端口段）；
- B9＝卡2 端口旁路 8080（G-C3 直证）；
- B10＝向后兼容超集（白名单 `if k in g` 跳过律＋monitor 册 gate 恰集断言零变直证）。

## 五、开放项申报（候主理人裁）

1. **gate 点路径形制**（票面授权施工席定形）＝副行 box 点路径臂＋主数值位顶层直读零动（§2.1 裁定）；`dotRead` 通用腿入码；`box`/`sub_port_key`/`sub_port_byp` 三申报键入插件侧辅钉闭集（票面「plugin_declaration.py 仅注释面零逻辑改动；若形状闸零触则零改动亦可·施工席现读定」＝**现读裁定＝必须扩闭集**：J-1 甲插件侧辅钉野键律会把新声明键判野键拒收＝属票面「现读定」授权内＝申报）；内核 plugin_registry.py 形状闸零触（不查野键＝合规）。
2. **status-llm 主数值位现跑可答前提**＝票面 §2.1 锁定主数值位＝顶层键 `inflight` 直读，但现势 monitor_ext /ext.json 顶层无 `inflight` 键（仅 gate 子对象内）＝**主数值位现跑态＝en-dash 缺位**（B1 判据「面值形如 0 个」现跑不达）。~~处置候裁~~ **主理人 L2 已裁＝准处置 (a)（monitor_ext 顶层补 inflight 出包键）＝已落地，见 §七裁后补记**。
3. **段数表述张力**＝票面 §2.2「2 段变 1 段」vs 两枚新卡＝施工席现读裁净 2 段（§2.6）＝**主理人复核认可（§7.5）**。
4. **MANIFEST.md 编码钉红**＝HEAD 既有在途态（非本票面）＝**主理人裁另笔处置（§7.5）**。
5. **selftest_proxy 解释器口径**＝本票 P 族三态钉在基座 python 3.13 下全绿（零 aiohttp 依赖）；termdom 册须 anaconda 基座（册首白纸在册）＝解释器口径随册白纸。

## 六、收口自检表

- [x] 先诊断后修复（三处渲染腿炸点逐一定位后修：rpartition JS 形制／declaredValue 空值守卫／主数值位顶层直读回退）
- [x] `node --check monitor/monitor.js` 过
- [x] 禁动面零触自证（git diff 核 comfy_gateway.py/plugin_registry.py/observability_container.py/docs 零行）
- [x] 零 commit 零 push（工作区在态·入链候主理人裁）
- [x] 临时工作物零落仓外（全部走 .scratch 纪律零启用＝无临时文件残留）
- [x] 写域闭集内（十文件全在票面闭集＋tests/**）
- [x] 零 claim 登记表引用＝投递前对账槽行不适用＝如实申报（全部主张挂仓内现读真源＋先例票在册）
- [x] 回流四型＝完成型在册

---

## 七、开放项②裁后补记（2026-12-22·主理人 L2 裁落地）

主理人 L2 自决裁定已落地（非候裁），本件 §五 相应行随之更新。

### 7.1 裁定原文（主理人 L2·2026-12-22）

> 【接续施工·PLUGCARD 开放项②裁定＝主理人 L2 自决（非候裁）】你回流件申报的开放项②（status-llm 主数值位现跑态 en-dash）主理人已裁：**准处置 (a)＝monitor_ext 顶层补 inflight 出包键**（增键超集·零契约键·零渲染腿改动）。理由＝票面 §2.1 锁定主数值位顶层直读 inflight，现势顶层无该键＝B1 判据不达标＝施工缺陷必修；补出包键属票面写域内（monitor/monitor_ext.py 在闭集）＝改落点 L2 全权。

### 7.2 施工面（两文件·写域闭集内）

**① `monitor/monitor_ext.py` 出包面增顶层 `inflight` 键**（gate 新鲜腿内单点）：

```python
g = get_gate()
if g is not None and now - g.get("_at", 0) <= 30:
    out["gate"] = {k: g[k] for k in ("inflight", "queued", "limit",
                                     "waited_total", "beat_total",
                                     "port") if k in g}
    out["gate_at"] = g.get("_at")
    # TK-MON-PLUGCARD-20261222-1 开放项②裁后补记（主理人 L2 裁 2026-12-22）
    # ＝顶层 inflight＝gate.inflight 同源出包键（PLUGCARD 票面 §2.1 主数值位
    # 顶层直读前提）：增键超集＝零契约键零渲染腿改动＝既有 /ext.json 消费方
    # 零破坏（增键不删键）；值源与 gate 段同源同腿＝push 新鲜腿 30s 内才出
    # ＝gate 缺席则顶层 inflight 同缺＝与主数值位 en-dash 缺位律自洽
    # （缺位不猜律沿册）。
    if "inflight" in g:
        out["inflight"] = g["inflight"]
```

**② `tests/selftest_monitor.py` 守卫册随滚两枚**（沿 B8 gate.port 三态同款形制）：

- **push 新鲜臂**＝`ext.json optional keys gate_at/inflight` 钉：B-A 恰集滚三枚 `{gate, gate_at, inflight}`＋`snapG["inflight"] == 1` 面值钉（＝B1 主数值位顶层直读前提现跑可答判据）。
- **无推送拍臂**＝`ext.json without a fresh push carries neither gate nor gate_at nor top-level inflight` 钉：顶层 `inflight` 同缺（与 gate 段同生同灭＝缺位不猜律自洽）。

**向后兼容超集自证**＝增键不删键：push 缺席臂出包恰集仍 == keysA（零新键）；push 新鲜臂仅增 `inflight` 一枚＝既有消费方读 gate 段/其余顶层键零影响（B10 同款超集律）。

### 7.3 测试读数（修后全量复跑·与 §四同口径）

| 册 | 读数 | 备注 |
|---|---|---|
| `selftest_monitor.py` | **106/106 PASS** | 含 B1 顶层 inflight 两臂随修钉全绿 |
| `selftest_plugin_registry.py` | **71/0 PASS** | 零触 |
| `selftest_comfy_split_parity.py` | **55/0 PASS** | 零触（monitor_ext 不在 P1 钉集） |
| `selftest_observability_container.py` | **28/0 PASS** | 零触 |
| `selftest_termdom_rename.py` | **230/0 PASS** | 零触（anaconda 基座口径） |
| `selftest_proxy.py` | **100/101 PASS** | 零触；唯一红＝keydist ③-7 MANIFEST.md 编码钉＝开放项④既有态（主理人裁另笔处置） |

**node --check monitor/monitor.js**＝通过。

### 7.4 B1 现跑复验（顶层 inflight 在场＝主数值位非 en-dash）

- **守卫册直证**＝push 新鲜拍 `/ext.json` 顶层 `inflight == 1`（夹具 push 面值）＝顶层键在场直证。
- **渲染腿链路**＝卡1 status-llm 声明 value_key=`inflight`（顶层键·票面 §2.1 锁定）→ `pluginMainValue` 声明臂 `declaredValue(box, "inflight")` 顶层直读 → 顶层键在场（gate 新鲜拍）＝主数值位渲 `n 个`（count 单位）＝**非 en-dash**。G-C5 夹具臂（/face-p 顶层 inflight 3）直证主值 `3 个`。
- **缺位自洽**＝gate 缺席拍（push 超 30s／从未推送）＝顶层 inflight 同缺＝主数值位 en-dash＝缺位不猜律（B4 同款）＝两态皆诚实。

### 7.5 开放项③④裁定登记（一并处置）

- **开放项③（段数表述张力）**＝主理人复核认可：status-llm＋status-mmd 两段身份重排＝符合用户「两卡」明示，票面 §2.2「2 段变 1 段」表述系笔误，施工席现读裁定正确，勿改（§二 2.6 维持）。
- **开放项④（MANIFEST.md 编码钉红）**＝主理人裁另笔处置：本票零触 MANIFEST.md 照旧（§四备注维持如实登记）。

### 7.6 禁动面照旧自证

comfy_gateway.py 零触／plugin_registry.py 零动／observability_container.py 零动／docs 零动／零 commit 零 push／写域闭集内（本笔仅触 monitor_ext.py＋selftest_monitor.py 两枚闭集内文件）。

---

*施工席（plugcard-eng）· 2026-12-22 · 完工回流件 v1＋开放项②裁后补记*