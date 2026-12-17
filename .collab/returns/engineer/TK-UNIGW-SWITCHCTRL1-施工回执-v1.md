# TK-UNIGW-SWITCHCTRL-20261217-1 施工回执 v1

- 席位＝工程席（一票一新鲜实例）· 租约＝seat_id=engineer hash `db1944a4…`（票面五目 path_globs）＋主理裁扩笔 `lease_amend`（leases.jsonl 03:35Z 在册·引用 HU-SWITCHCTRL-1 求助包＝甲案两枚＝`gateway/plugins/comfy_split/plugin_declaration.py`＋`tests/selftest_comfy_split_parity.py`）
- 回流型＝**完成**（四型之完成）
- ANCHOR＝HEAD `2b463d8`（SWITCHCTRL 票转正＋租约入账笔）起跑 · 载荷 commit＝`2ab608e`（报文前缀〔TK-UNIGW-SWITCHCTRL-20261217-1〕）· 回执随笔＝本件随次笔
- 解释器口径＝`C:/ProgramData/anaconda3/python.exe`（3.11.5＋aiohttp 3.8.5＝start-proxy.bat PY 缺省同谱系；默认 shell python 无 aiohttp 不适跑）
- claim 登记表引用申报＝本回执零引用 claim 登记表实例件（全部主张挂仓内现码现读＋现跑读数）＝投递前对账槽行义务不适用＝如实申报沿 12-15/12-16 回执同判在册
- 状态账本如实登记：states.json 无本票条目（迁移登记债沿册归主理 B2 面＝工程席不自改账本＝席位纪律「状态变更必经脚本」在册）

## 一、票面②改动闭集逐条核销（六枚声明＋两枚裁扩）

### 1. `gateway/plugins/comfy_split/comfy_gateway.py`（控制面段·主载荷）

**(a) 申报段 split-switch 布尔·mtime 守卫热读 ≤5s 零重启**——`_split_switch_face()`：

- (mtime_ns,size) 守卫缓存装载腿形制＝`_WEIGHTS_CACHE`/`_TIER_CACHE` 先例逐字同构；路径单源取 `_plugin_decl.DECLARATION_PATH`（＝写面/读面/装载面同源一枚文件＝AC-14 控制链同源）；
- last-good 保旧（F-4 族）：申报件坏 JSON/不可读→保留上次好值不误翻；无 good→缺省 **False**（呈拍五裁＝直通模须显式开启）＋print-once 归因；
- 热读沿 HOTWIRE 巡检拍＝提交腿每次现读守卫（文件翻→下一拍生效≤5s＝S2 热翻一拍往返钉）零重启。

**(b) POST /comfy/admin/split-switch 写面**——`h_admin_switch`：

- body 闭集校验（非对象/缺 value/非布尔/多余键→400 `bad_switch_body`／`shape_error`＝四式钉）；
- 申报文件重载（不可读 500 `declaration_unreadable`）→ `doc["split_switch"]={"value":new_v}` → tmp＋`os.replace` 原子写；
- 审计行统一形制 `{ts,key_fp,object,old,new}` append 至 `comfy-admin-audit.jsonl` **fail-open**（写炸一行归因不拦控制动作）；
- 回包三键 `{"ok":true,"value":<bool>,"effective_by_s":5}`；
- 写锁 `_ADMIN_WRITE_LOCK` 新锁独立（与既有两锁各族互不干扰）。

**(c) key 闸复用零二次闸**——写面 handler 内零 key 判定腿＝auth_key_middleware method×path 全矩阵 default-deny 闸先于路由（401 先于 404/405）；S3a 钉：无 key POST `/comfy/admin/split-switch` 回包与无 key POST `/comfy/prompt` **逐字节对等**（`r_nokey_admin["body"]==r_nokey_prompt["body"]`）。

**(d) 管控页骨架**——`h_admin_page`：GET `/comfy/admin` 读 `admin/` 两资产、`html.replace("/*__BOOT__*/null", boot)` 注入当前态＋`__ADMIN_JS__` 内联、text/html；`<link rel="stylesheet" href="/monitor.css">` 只读引用（monitor 面零改动）。

**(e) h_prompt 消费腿**：

```python
if _split_switch_face():
    kind = "passthrough"
else:
    kind = split_rules.classify(graph)
```

直通模 True＝编排判定腿零触（classify 计数桩零触钉）→run_passthrough 整图直投 A_URL（D 段宿主）→legs 单腿 `("full", A_URL)` 计量自然成形（kind_task=passthrough 提交行钉）；在册模 False＝现行链路逐字零动。在途按提交时模式＝kind 入栈定判（S5 冻结钉）。

**(f) 路由册尾新增两枚**：

```python
app.router.add_post("/comfy/admin/split-switch", h_admin_switch)
app.router.add_get("/comfy/admin", h_admin_page)
```

### 2. `gateway/plugins/comfy_split/plugin_declaration.json`

`status_exposure` 后新增附挂节 `"split_switch": {"value": false}`（缺省 False 落盘）。

### 3. `gateway/plugins/comfy_split/admin/admin.html`（新）

管控页骨架＝单卡 split-switch（当前读数/切换钮）＋key 卡（localStorage `strata.apikey` 沿 CTKEYS 先例）＋直通模常驻警示条＋monitor.css 只读引用＋`/*__BOOT__*/null` 与 `__ADMIN_JS__` 两占位。

### 4. `gateway/plugins/comfy_split/admin/admin.js`（新）

render 态回显→`window.confirm` 二次确认→唯一 fetch：

```js
fetch("/comfy/admin/split-switch", {method:"POST", headers:{Authorization:"Bearer "+k}, body:JSON.stringify({value:target})})
```

回显更新＋警示条滚态；401/非 200 具名回显（S6b 钉＝admin.js 恰一行 fetch 且目标钉死该写面、零 fetch /monitor 或 /ext）。

### 5. `tests/selftest_switchctrl.py`（新·23 钉）

S1 缺省 False／节缺位归因／文件缺位臂；S2 热翻一拍往返＋坏 JSON last-good 不误翻＋非布尔不误翻＋check_shape 白名单两臂（S2e）；S3 写面三态（401 逐字节对等／坏体四式 400／200 回包三键＋夹具申报文件落值＋审计一行四键含 fp＋切回第二行 old/new＋GET /comfy/admin 200 与 BOOT 注入与 css 引用＋无 key 401）；S4 直通模提交三钉（classify 桩零触＋kind=passthrough＋计量提交行 kind_task=passthrough）；S5 在途 kind 冻结；S6a/S6b 两面分治钉。

### 6. `tests/selftest_termdom_rename.py`（随滚）

路由册静态闭集钉扩两枚：`ADMIN_FACES = {"/comfy/admin/split-switch", "/comfy/admin"}` 并入 expect_off＝T0a 计数 **14→16**。计数口径按主理裁（HU-SWITCHCTRL-1 裁定二）＝现读随滚如实登记，验收以「路由册计数＝本票现读＋2」相对式成立为准，绝对值 16 如实入册。

### 7. `gateway/plugins/comfy_split/plugin_declaration.py`（裁扩目一）

```python
DECLARATION_ATTACHMENTS = ("contract", "strategy_refs", "face_values",
                           "launch_flags_mirror", "status_exposure",
                           "split_switch")
```

沿 EXPVIZ `status_exposure` 先例扩名分一枚；check_shape 新增形状闸（节应对象＋`value` 应布尔）＝内核 `plugin_registry.validate` 零顶层野键闸＝只插件侧装载器拦（HU-SWITCHCTRL-1 阻塞根因闭环）。

### 8. `tests/selftest_comfy_split_parity.py`（裁扩目二）

P1 三钉现值现算滚更（LF 单态双态恒等）：

- `plugin_declaration.py` → `f07475a5d050ff1ba831dcd08fa7c9b0e4ce4815`
- `plugin_declaration.json` → `e8f28cb715d8089d56880e345e1b3507f5506ca9`
- `comfy_gateway.py` → `71c39bdcd56a5f59543231e03f6ca9d4974323ac`

## 二、未完范围（归主理验收窗·如实登记不假报）

- **活体锚四枚需 8080 换码窗**＝AC-10 活体翻页 ≤5s、AC-7 活体在册图直通态、AC-9 8080 pid 零变对读、闸三浏览器截图——config.json 属禁动面＋push 冻结沿主理＝换码/重启动作归主理；本席交付＝插件 runtime 面（in-process）全套语义钉已绿＝活体面为同码上 8080 直投。
- 状态机迁移登记（本票 states.json 条目）＝主理 B2 面债沿册。

## 三、票面③机械锚·逐条命令＋实测读数（本回执投递前现跑）

```
selftest_switchctrl.py           RESULT: 23 passed, 0 failed      （新套·anaconda 口径）
selftest_termdom_rename.py       RESULT: 67 passed, 0 failed      （随滚·路由册 16＝14+2 相对式成立·绝对值 16）
selftest_comfy_split_parity.py   RESULT: 51 passed, 0 failed      （P1 三钉滚更后）
selftest_plugin_registry.py      RESULT: 53 passed, 0 failed      （邻面零回归）
selftest_consume_legs.py         16 checks, 16 green, 0 red       （票面点名 16/16 零回归）
selftest_monitor.py              92/92 PASS                        （邻面只增不减）
selftest_observability_container.py  RESULT: 26 passed, 0 failed   （邻面只增不减）
selftest_facade_route_arm.py     RESULT: 12 passed, 0 failed       （邻面只增不减）
```

**路由册 add_post 计数**：`grep -c 'add_post' gateway/plugins/comfy_split/comfy_gateway.py` ＝ **5**（本票新增 POST 一枚在册＝与路由册 GET 两枚合计新增面三枚·T0a 静态闭集 16 枚直证）。

**AC-13 grep 锁两面分治**：

- 票面字面串 `grep -cE 'fetch.*POST|method.*POST'`＝`monitor/monitor.js` **1**（唯一命中＝:934 prose 注释行·monitor/ 属禁动面零触沿册如实）／`monitor/ext.js` **0**；
- 行为面调用位（S6a 钉正则 `method\s*[:=]\s*["']POST`）＝monitor.js **0**／ext.js **0**＝monitor 两面零 POST 调用位直证；
- `git diff 2b463d8..HEAD -- monitor/` ＝ **零差分**（monitor 页零改动机械直证）。

**AC-11 两谱系说明（如实）**：AC-11「写面 401 与提交面逐字节对等」在插件 runtime 面由 S3a 逐字节钉直证；8080 内核面 `/comfy/admin*` 经 collector_proxy 既有 handler 门 `_gate_dispatch` 进程内分发（kernel 零触），内核顶闸 `_AUTH_401_BODY`（authentication_error 字节形制）对两路 /comfy 路由同闸＝8080 面同闸语义由内核闸兑现——插件内 key_unset 三段体与内核 authentication_error 两谱系并存为现势既有事实，本票两面各自对等成立。

## 四、AC 逐项自测读数对位

| AC | 语义 | 本席自测读数 |
|----|------|-------------|
| AC-7 | 直通模零编排 legs 单腿 full | S4：classify 计数桩零触＋kind=passthrough＋计量提交行 kind_task=passthrough＋legs 单腿 `("full", A_URL)`＝绿（活体在册图臂归主理换码窗） |
| AC-9 | 切换对在途零打断零重启 | S5：在途 kind 入栈定判冻结钉＝绿；S2 热翻零重启语义＝绿（8080 pid 零变活体归主理） |
| AC-10 | 控制卡端到端 ≤5s 生效 | 写面 200 回包 `effective_by_s:5`＋(mtime_ns,size) 守卫下一拍生效 S2 一拍往返＝绿（浏览器活体翻页归主理） |
| AC-11 | 写面与提交面同闸 | S3a：无 key 两路 401 报文逐字节恒等＝绿（8080 面两谱系说明见§三） |
| AC-12 | 审计行统一形制 | S3：切换审计一行四键 `{ts,key_fp,object,old,new}` 含 fp＋切回第二行 old/new 对翻＝绿 |
| AC-13 | 两面分治 grep 可证 | S6a/S6b＋行为面调用位 0/0＋monitor 零差分＝绿（字面 grep 1/0 如实·1 为 prose 注释沿册） |
| AC-14 | 控制链同源 | 装载腿/写面/读面路径单源 `_plugin_decl.DECLARATION_PATH`＝申报面唯一真源＋附挂节白名单 S2e 两臂＝绿 |

## 五、纪律自查与边界申报

- 写面闭集＝改动恰落租约五目（comfy_gateway.py／plugin_declaration.json／admin/**／tests/selftest_switchctrl.py＋termdom 随滚）＋裁扩两枚（lease_amend 在册后直接写）＋回执本件＝**越界零**；monitor/**、collector_proxy.py、keyauth.py、gateway_weights.yaml、config.json、docs/**、data/** 零触（monitor 零差分直证）；
- 票体四字段零回改；票面正文未动；
- push 不做（主理冻结沿册）；commit 两笔自决记账（载荷 `2ab608e`＋回执随笔）；
- 夹具零仓内落盘＝GATEWAY_DECLARATION／GATEWAY_PROFILE／GATEWAY_WORK／COMFY_ROOT 全指系统 temp；key 走 fixture `gateway_keys.json` fp8 平映射＝回执与测试零凭据明文；
- HU-SWITCHCTRL-1 求助包（四字段形制）已发且主理裁甲闭环＝无未决阻塞；
- 同席多并发零＝本票单实例。
