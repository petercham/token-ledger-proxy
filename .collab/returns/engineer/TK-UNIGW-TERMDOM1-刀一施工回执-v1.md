# TK-UNIGW-TERMDOM-20261215-1 刀一施工回执 v1

- 席位＝工程席（eng-termdom-c1·fresh 新鲜实例）· 租约＝笔一 2dbd2073…（gateway/＋tests/**）／笔二 1421820…（.collab/returns/engineer/）· countersign＝architect:a5e5d03b900f39b5
- 回流型＝**完成**（四型之完成）· 刀二（顺位二术语迁移）零触＝票面裁定五另笔在册
- ANCHOR＝HEAD `0157dea`（TERMDOM R2 改票收账笔）起跑 · 载荷 commit＝本回执随笔（hash 见 git log 报文〔工程席·TK-UNIGW-TERMDOM-1·刀一〕）
- claim 登记表引用申报＝本回执零引用 claim 登记表实例件（全部主张挂仓内现码现读＋现跑）＝投递前对账槽行义务不适用＝如实申报沿 12-15 回执同判在册

## 一、改动逐处（行号＝改后现读值）

### 1. 插件路由册更名（裁定一·comfy_gateway.py :5113-5157）

`_build_app` 路由册 11 路挂 `/comfy` 前缀（h_* 语义腿零重写＝只滚注册面值）：

```python
app.router.add_post("/comfy/prompt", h_prompt)
app.router.add_get("/comfy/history", h_history)
app.router.add_get("/comfy/history/{pid}", h_history)
app.router.add_get("/comfy/queue", h_queue)
app.router.add_get("/comfy/view", h_view)
app.router.add_get("/comfy/object_info", h_object_info)
app.router.add_get("/comfy/system_stats", h_system_stats)
app.router.add_post("/comfy/free", h_free)
app.router.add_post("/comfy/interrupt", h_interrupt)
...
app.router.add_get("/comfy/status", h_facade_status)
app.router.add_get("/facade/status", h_facade_status)   # 过渡别名腿＝同 handler
...
app.router.add_get("/comfy/ports", h_ports)
app.router.add_get("/comfy/ws", h_ws)
```

- **控制面三枚退场**＝`/facade/report` `/facade/stop` `/facade/switch` 三行注销不更名在岗（:5142-5144 退役注记白纸）＝退场后落 LEGFAC cca53ce 兜底臂 404 `route_not_registered` 具名（T4 四路钉直证）。
- 遮位/对内死注册（`/facade_status` `/gateway/status` `/health` `/watchlist` `/capabilities` `/v1/ports` `/v1/capabilities`）＝刀二清算＝本刀零触在岗（票面裁定五白纸）。

### 2. metering 面值随滚（:2659-2662）

```python
def _register_meter_exit_route(router):
    if _meter_exit_open():
        router.add_get("/comfy/metering", h_metering_exit)
```

env 闸 `GATEWAY_METER_EXIT` 语义零变＝缺省 route absent＝开闸即按规范在册（T0c/T0d 钉：旧面值 `/facade/metering` 零注册＋env 开态增量恰 `{"/comfy/metering"}`）。

### 3. 门辨腿剥前缀臂（必改臂·票面 :60 白纸·:4407-4423＋:4426-4431＋:4503-4521）

```python
_ALIAS_PREFIX = "/comfy"

def _strip_alias_prefix(path):
    if path == _ALIAS_PREFIX:
        return "/"
    if path.startswith(_ALIAS_PREFIX + "/"):
        return path[len(_ALIAS_PREFIX):]
    return path

def _door_path_face(request):
    path = _strip_alias_prefix(request.path)
    qs = request.query_string
    return path, (path + ("?" + qs if qs else ""))
```

`door_routing_middleware` 单点剥一次（`path, path_qs = _door_path_face(request)`）＝`/ws` `/free` `_door_path_hit` 三判定全按去前缀裸路径命中＝`_door_forward(request, up, path_qs)` 转发面携去前缀 path+query（上游 ComfyUI 只认裸原生路径＝纯透传语义零变＝method/body 照旧零改写）。裸路径直连虚拟门板客户端剥腿自然不触＝现势逐字节对等。

### 4. 查询面补键两枚（裁定二·h_facade_status :5014-5096）

新增两取数件＋h_facade_status 载荷换代：

```python
def _decl_roles_by_port():      # ①role 行键＝申报 guard_entries role 按 port 对表直读
def _running_jobs_by_port():    # ②逐 vport 在岗＝job.legs 提交点登记表运行中段按端口计数
```

```python
row = {"vport": vport, "open": ..., "upstream_up": up}
_rl = roles.get(vport)
if _rl:
    row["role"] = _rl
inflight[str(vport)] = running_by_port.get(vport, 0)
```

**补键②落形两案断言（白纸）**：
- **案一（采）**＝逐实例在岗口径：取数参照现读定案＝`job.legs` 提交点登记表（每枚 `_submit` 成功后 append `(seg, url)`＝恰六处提交点各一枚＝票臂D-3-4 具名 vport 合法取数参照（metering 收口行 `legs=[["full",1101]]` :931）的现码同源读法＝运行中 job 在途段按宿主端口计数＝**三 vport 全覆盖**（D/T/V/A/B/full 各落其宿主）；无在途段＝0＝值域无第三态。对位 G-1 断言＝在岗 0 恒等空窗（T3d 钉）。
- **案二（不采）**＝保持自账总量＋白纸键 `in_flight_total`：不采因＝现码有在途快照可取（job.legs 现成在册面），无需退化到总量行制。旧「自账总量复制填充」态（J-3 甲）随本裁换代＝本面不再复制 `_inflight_total()`（409 守卫臂仍用该现成件＝零触）。
- 备选核读白纸＝`job.lane` 车道归属只覆 D 派工面（覆盖面不足不采）；`_QUEUE_READS` 门表缓存 runtime 形制空册＝死面不采。
- `queued` 逐 vport＝runtime 无喂＝**缺位如实**（补喂腿属 runtime 扩面＝另票候裁＝本票零预＝T3e 钉零 vport 级 queued 键）。

### 5. epoch 臂（裁定四·collector_proxy.py :1167-1172）

```python
"domain": "llm",
# TK-UNIGW-TERMDOM-20261215-1 裁定四＝对外面值换 epoch 秒（插件面先例并轨）
"generated_at": int(time.time()),
```

写面闭集白纸仅此一臂＝其余内核面（`ts` 族 datetime.now() 史面/账本面）零触＝环境层 era 根因 OPS-1216 另案。过渡窗双键案＝候 A 回话择一＝本刀落单键换值案（裁定四①「两案皆合法」取其一＝契约滚版知会随票归主理）。

### 6. ws 升级判定随命名域滚（:5490-5492）

```python
if req.get("method") == "GET" and gpath in ("/ws", "/comfy/ws"):
```

### 7. auth 护格面值随滚（:2551-2554）

`mkey` 入栈面现护格 `("POST", "/comfy/prompt")`＝拒行不带 method 键的既有行键闭集零扰动语义逐字节保持（TK-KEYP0 终裁①制沿册）。

### 8. 申报面随滚（plugin_declaration.json）

- `business_gate.route_prefixes`＝`["/comfy", "/facade/status"]`（单枚别名前缀＋过渡窗显式别名枚＝A 切改后另笔退役随退）；
- `method_scope` 措辞随更（rev-TERMDOM 命名域入列规范＋default-deny 保证面迁注册层白纸）；
- `observability` source_face 五处随滚＝status-ports/status-unified/status-hosts/lanes-diag → `/comfy/status`＋status-capability → `/comfy/ports`（fetch-frame 自渲染腿运行期按面值取路＝刀内必随滚否则渲染断）。

**config.json（运行件）零触**＝route_prefixes 镜像滚 `["/comfy","/facade/status"]` 归主理滚码窗落（租约外白纸）。

## 二、tests 随钉与新钉册

### 新行为钉册 `tests/selftest_termdom_rename.py`（31 格）

T0 路由册静态闭集（更名 11＋别名腿＋status 主面＋刀二前遮位在岗＝恰 20 枚；env 闸两态 metering 增量钉）／T1 更名路可达（/comfy/queue 200 键闭集＋/comfy/ports 200 形制）／T2 别名对等（/facade/status 与 /comfy/status payload 恒等）／T3 补键两枚（三 vport 行齐＋role=D/T/V 对申报面逐行恒等＋in_flight 逐实例键齐＋空窗全 0 恒等＋queued 缺位如实）／T4 控制面退场四路 404 具名（含旧径 /facade/stop）／T5 更名路无 key 401 key_unset（闸先于路由零扰动）／T6 门辨腿剥前缀臂五钉（剥语义／裸路径原样／去前缀面命中／中间件单点剥一次静态钉／转发面携去前缀 path_qs）／T7 epoch 三钉（内核 payload int epoch 窗内恒等＝子进程隔离跑＝内核/插件 keyauth 同名两副本同进程必撞名白纸＋两文件面值钉）／T8 申报面值五钉（route_prefixes／source_face 七位／method_scope／内核主钉装载绿／door_hit 前缀语义机械覆盖钉）。

**RESULT: 31 passed, 0 failed**（anaconda 基座口径）

### parity 随钉滚（selftest_comfy_split_parity.py）

- `comfy_gateway.py`：`8a92c134…` → **`39d4fc867bf6a463d3eea13640a1cf6be02f0917`**（5611 行现值现算＝LF 单态双态恒等）＋rev-TERMDOM 随修注；
- `plugin_declaration.json`：`c6b23e54…` → **`ce710f5fe2be37fd6d85ec0092c8ffd32ea6bc9e`**＋rev-TERMDOM 随修注（沿 OBSFIX/CONSUME/LEGFAC 先例口径＝合法改码非弱化）。

### 邻册随修钉三枚

1. `selftest_consume_legs.py` C8 `collector_proxy.py` 钉滚 `775a9b80/2991` → **`4a90f1781c79674ed81599278cf9a80f7c54eebe`/2994**（epoch 一臂＝票 §四-5 写面闭集白纸枚＝rev-TERMDOM 随修注）；
2. `selftest_facade_route_arm.py` F3 夹具径随命名域滚 `/history` → `/comfy/history`（旧裸径退注册＝404 现值如实＝405 判定面本体零改）；
3. `selftest_gateway_status.py` GS-1 `generated_at` datetime 形制钉随裁定四滚为 int epoch 窗内恒等钉（裁定四随码义务＝契约滚版知会随票）。

## 三、tests 粘贴（邻面回归·anaconda `C:\ProgramData\anaconda3\python.exe` 基座口径）

```
selftest_termdom_rename.py    RESULT: 31 passed, 0 failed        （新钉册）
selftest_comfy_split_parity.py RESULT: 51 passed, 0 failed       （滚钉后）
selftest_proxy.py              94/94 PASS
selftest_watchdog.py           RESULT: 70 passed, 0 failed
selftest_gate_registry.py      8 checks, 8 green, 0 red
selftest_plugin_registry.py    RESULT: 53 passed, 0 failed
selftest_consume_legs.py       12 checks, 12 green, 0 red         （滚钉后）
selftest_facade_route_arm.py   RESULT: 12 passed, 0 failed       （随修后）
selftest_gateway_status.py     18/18 PASS                        （随修后）
selftest_meter_exit.py         [PASS] g1..g6 exit 0              （内核 /ledger-metering 面零触直证）
selftest_observability_container.py RESULT: 26 passed, 0 failed
selftest_monitor.py            92/92 PASS
```

零新红＝全绿直证（本跑 watchdog 族 70/70 零时序红＝无需 ANCHOR 对拍）。meter_exit 册尾 cleanup 删 `.scratch/TK-METEREXIT-SYM-20261212-1/guard` 被本机权限闸拦＝g1-g6 全格已 PASS 后该腿不影响判定＝.scratch 居 gitignored 零入册（如实登记）。

## 四、纪律自查

- 写面闭集＝改动恰落 `gateway/plugins/comfy_split/comfy_gateway.py`＋`plugin_declaration.json`＋`gateway/collector_proxy.py`（仅 epoch 一臂）＋`tests/**`＋回执本件＝租约两笔射程内；config.json 零触／docs 零触／gate_registry・plugin_bootstrap・monitor_ext 零触／插件腿仓零写；
- 票面正文四字段零回改；`.scratch` 夹具 gitignored；回执零凭据明文（key 全 fixture 具名零真值）；
- 8080 进程零触／看护零触＝现网对读（G-1/G-2/G-3 活数据格）归 QA 验收窗＋主理滚码窗（三段序律在册＝本回执为滚码前上游件）；
- 一实例一刀＝刀二（plugin_id/facade_kind/门键身份/keys 台账族等）零触在岗。
