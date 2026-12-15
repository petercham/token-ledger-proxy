# TK-UNIGW-TERMDOM-20261215-1 刀二施工回执 v1

- 席位＝工程席（eng-termdom-c2·fresh 新鲜实例）· 租约＝笔一 2dbd2073…（gateway/＋tests/**）／笔二 1421820…（.collab/returns/engineer/）· countersign＝architect:a5e5d03b900f39b5
- 回流型＝**完成**（四型之完成）
- ANCHOR＝HEAD `5f3b122`（INTK 要件二交付笔）起跑 · 载荷 commit＝本回执随笔（报文〔工程席·TK-UNIGW-TERMDOM-1·刀二〕）
- 工序中断续接申报＝开工前工作区已含刀二大部改动（未 commit）＝本席现读全览自查＋补全未完成臂（parity 五枚滚钉／facade_route_arm 夹具与 F5 钉随修／T7c 面退场随修）＋全量邻面回归＋收口 commit＝无重复施工、无覆盖他笔
- claim 登记表引用申报＝本回执零引用 claim 登记表实例件（全部主张挂仓内现码现读＋现跑）＝投递前对账槽行义务不适用＝如实申报沿 12-15 回执同判在册

## 一、刀二载荷清单完成度自查（票 §裁定五刀二逐项）

| 载荷项 | 状态 | 落点 |
|---|---|---|
| `plugin_id comfy-split-facade → comfy-split-gateway` | ✓ | plugin_declaration.json :4（＋method_scope 措辞随更白纸）＝T9a 钉 |
| `face_values.facade_kind "comfyui-split-facade" → "comfyui-split"` | ✓ | declaration.json :136＋comfy_gateway.py :97 内码镜像同值（三处一体律键名沿册＝票白纸只滚面值）＝T9b 钉 |
| 门键身份（gate_key 挂 plugin_id）随滚 | ✓（构造面） | plugin_bootstrap 装载腿 `register_gate(pid, entity)` 门键＝plugin_id 直用＝申报滚新名即门键随滚＝T9b' 源面静态钉（gate_registry/plugin_bootstrap 零触＝租约面） |
| monitor 徽标随滚 | ✓（随申报自动随滚＝零触码面） | monitor 族现读零 `comfy-split-facade` 字面＋徽标渲染 `sec.plugin_id`＝T9h 钉；运行期徽标值＝config.json backend_plugins 镜像 plugin_id＝**镜像随滚归主理笔**（租约外） |
| `facade_keys.json` 台账族更名（迁移腿＋example＋sha 反证链换代） | ✓ | keyauth.keys_path() 单点滚＋example 文件更名＋sha 复算直证＝见 §三 |
| history 回显内部提交标签 `"facade"` 随滚 | ✓ | comfy_gateway.py `"prompt": [self.pid, "gateway", self.graph, …]`＝T9e 钉（史面 append-only 不回改） |
| 遮位/对内死注册清算（逐枚现读消费面证零后退场） | ✓ | 七枚 `/facade_status` `/gateway/status` `/health` `/watchlist` `/capabilities` `/v1/capabilities` `/v1/ports` 插件注册退场＝T0a 闭集 13 枚＋T0e 零注册钉＋T9c runtime 404 具名七格直证；配套死腿随退＝h_status/h_unified_status/h_capabilities/h_watchlist/h_facade_report/h_facade_stop/h_facade_switch＋_hot_payload/_lane_diag/_inflight_total＋plugin_declaration.watchlist_rows（唯一消费腿退场＝AST 零消费在册＝T9g 钉）；内核先答面遮位次序零触＝G-2 现值不变归 QA 对拍臂 |
| `[facade]` print 前缀族清算 | ✓ | comfy_gateway.py/keyauth.py/plugin_declaration.py/safety_lines.py 四件 print 前缀滚 `[gateway]`＝T9f 三格＋仓内 `print("[facade]` 零在位直证 |
| 旧 plugin_id 计量行史值不回改 | ✓ | append-only 史面零触＝facade_task_metering.jsonl 史行零动；插件侧计量行形制现读＝行内零 plugin_id 键（GATEACCT kind 行制在内核侧）＝G 格「计量行 plugin_id 面值对」新钉前置＝config 镜像 plugin_id 主理滚后内核门键身份现值随滚（见 §五呈报） |

## 二、改动逐处（行号＝改后现读值）

### 1. keyauth.py（key 台账族更名单点）

```python
def keys_path():
    return os.path.join(env.work_dir(), "gateway_keys.json")
```

＋docstring/头注术语随滚＋print 前缀 `[gateway]`。parity＝P1 随钉滚（§四）。

### 2. plugin_declaration.json（申报面两键面值滚）

- `plugin_id`: `"comfy-split-gateway"`；
- `face_values.facade_kind`: `"comfyui-split"`（键名沿册）；
- `method_scope` 措辞随更（rev-TERMDOM 刀二 plugin_id 随滚＋门键身份/计量行 plugin_id 面值随滚新值白纸）。

### 3. plugin_declaration.py

print 前缀两枚滚 `[gateway]`；`watchlist_rows` 申报回读腿退场（唯一消费腿 h_watchlist 随遮位清算退场＝死码）；活腿 `check_guard_face`/`_compose_watch_row`/`_decl_watch_row`（S-6 申报消费腿）保留在岗。

### 4. comfy_gateway.py（术语族＋死注册清算）

- 路由册：遮位/对内七枚退场＋`/facade/status` 过渡别名腿保留在岗（裁定一过渡制＝A 切改窗另笔退役＝本刀零触）＝在册闭集恰 13 枚（11 更名＋别名腿＋/comfy/status）＋env 闸 metering 增量不变；
- 死 handler 与配套取数腿随退（清单见上表）；h_facade_status→h_gateway_status 更名后继语义腿零重写；
- `LEDGER_CONTAINER_AUTHORITY "facade-local-v0" → "gateway-local-v0"`＝仓内核侧 grep 零消费具名登记（自描述面值＝非账本路径名）；
- history 提交标签 `"gateway"`；print 前缀族全滚；
- **沿册零迁白纸**（代码内头注随退场笔落字）：三账名目 `facade_admission` / `facade_profile_events` / `facade_task_metering` ＋ `facade_weight_gauges.json` / `facade_cache` / `facade_*` 桥产物名 / `facade-<tag>-<lane>` 提交 cid / `facade-bridge-` 订阅命名域＝**运行数据面值与在途会话标识非内码名**＝append-only 史面＋A 侧计量游标跨版连续律＋federation §二.8 cid 分离律＝刀二载荷只点名 keys 台账族更名＝余族零迁。

### 5. safety_lines.py

print 前缀一枚滚 `[gateway]`。

## 三、key 台账迁移形制裁定（关键臂）

**形制＝两册并存过渡（旧名在册＝旧装载腿热读零断＝code-roll 后新名在册单源＝旧名退役归主理退役笔）**：

1. **单点滚**＝`keys_path()` 唯一路径源（keyauth.py）＝插件全族（middleware/keys_load/keys_pull 兼容层）经此单点＝无第二源；
2. **运行册迁移**＝`data/comfy-split-leg/gateway_keys.json` 已落＝**文件级 cp 字节拷贝**＋**sha256 复算反证链**＝两册现读 `sha256[:16]=f032e25d26163c70`／216 字节**恒等直证**（回执零明文＝fp 行制零触碰）；
3. **现网闸零断直证**＝运行中 8080（pid 26428 现读＝netstat LISTENING 在册·刀一码 keys_path 旧名）＝key 现读 `.scratch/A-CGW-KEY-20261215.txt`（gitignore 域）带 key `GET http://127.0.0.1:8080/comfy/status` → **200**＋ports 三行（1101/2001/3001 全 open/upstream_up=True）＋role D/T/V＋in_flight 逐 vport 全 0＝旧装载腿读旧册（mtime-guarded hot-read）零断；
4. **补册即恢复语义腿（G-4 刀二另加）**＝进程内直证＝selftest_termdom_rename T1/T9c 窗＝fixture 写**新名** gateway_keys.json 后 start_runtime 带 key 全路 200／无 key 401 key_unset＝新码新册闸在岗直证；
5. **过渡腿必要性白纸**＝若删旧册单源先行＝在岗刀一码（旧 keys_path）fail-closed keys_unset＝闸全断＝**禁先行**；两册并存窗内两码各读各册且 fp 集恒等＝滚码窗（三段序律）任意时刻闸零断；旧名退役＝code-roll 后另笔归主理；
6. **config 面核实白纸**＝config.json 键面现读扫描＝**无 key 台账文件名键**（facade_keys 零引用；auth_key_files＝内核另一账本 data/auth-keys.json＝零耦合；key_snapshot_*＝订阅腿另一族）＝票 §四-3「（刀二）key 册文件名随滚」在 config 面**落空如实**＝key 册路径只在插件自持 keyauth 单点＝config 零滚needed＝如实登记非缺腿。

## 四、parity PINNED 滚新值（现算 LF 单态双态恒等＋随修注沿先例）

| 文件 | 旧钉 | 新钉 |
|---|---|---|
| comfy_gateway.py | 39d4fc86…/5611 | **5a8a217686c1d17103bc8bd14d155e4d752345b4**（4550 行） |
| plugin_declaration.json | ce710f5f… | **b72d33e4ee41558a34a0c7d485e60fb2d80b05c5** |
| keyauth.py | 4d395226… | **e5e7468c0bb268ab18a1a86b44ab7be776e4b962** |
| plugin_declaration.py | 87ca15de… | **24dd9eef4b552aaac8a70e8df822b5c894e90128** |
| safety_lines.py | b6078682… | **4baacc6aa9547c32849d76f9c2f919039928ed02** |
| facade_keys.example.json a400b2cc… | → **gateway_keys.example.json 5b5447b6dd61b129709a87bbd7413437d44c6899**（P0 闭集与 P1 钉名同步滚新名） |

沿 OBSFIX/CONSUME/LEGFAC 随修口径＝合法改码非弱化＝P1 随钉重编译沿 b0e2879 先例＝P0 恰 15 枚闭集绿直证更名在册。

## 五、tests 随修与新钉（anaconda `C:\ProgramData\anaconda3\python.exe` 基座口径）

### selftest_termdom_rename.py（31 格 → 49 格全绿）

- T0 闭集滚＝20 枚 → **13 枚**＋T0e 遮位七枚零注册钉；
- 新刀二钉 T9a-T9h 八组（申报面值/门键源面/keys_path 尾段/提交标签/print 三件/watchlist_rows 退场/monitor 零字面）＋T9c runtime 七格；
- **T7c 随修注**＝刀一此钉所钉＝插件 unified-status/native 两 `generated_at` int 先例面＝两 handler 随遮位清算退场＝面退场钉换代（插件现面零 generated_at＝epoch 钉唯一落 kernel T7a＝int 先例入史面 append-only）；
- T1 fixture 台账名滚 gateway_keys.json。

### 邻册随修

1. `selftest_facade_route_arm.py`＝fixture 台账名滚新名＋**F5a/F5b print 钉值随滚 `[gateway]` 前缀**（刀二载荷面值＝沿 F3 夹具随修口径）；
2. consume_legs C8＝collector_proxy 钉零触（4a90f178 沿刀一值＝刀二零触内核件）＝绿直证无需滚。

### 邻面回归全跑（零新红）

```
selftest_termdom_rename.py      RESULT: 49 passed, 0 failed   （刀二扩钉后）
selftest_comfy_split_parity.py  RESULT: 51 passed, 0 failed   （六枚滚钉后）
selftest_proxy.py               94/94 PASS
selftest_watchdog.py            68/70（2 时序红：wake flag/ledger fake）
selftest_gate_registry.py       8 checks, 8 green, 0 red
selftest_plugin_registry.py     RESULT: 53 passed, 0 failed
selftest_consume_legs.py        12 checks, 12 green, 0 red
selftest_facade_route_arm.py    RESULT: 12 passed, 0 failed   （随修后）
selftest_gateway_status.py      18/18 PASS
selftest_meter_exit.py          [PASS] g1..g6（.scratch cleanup 删 guard 被本机权限闸拦＝全格 PASS 后不影响判定＝沿刀一同款如实登记）
selftest_observability_container.py RESULT: 26 passed, 0 failed
selftest_monitor.py             92/92 PASS
```

**watchdog 2 时序红＝ANCHOR worktree 对拍直证**＝HEAD `5f3b122` 基线同跑 **3 红**（同款 wake flag/ledger fake/down-port 三枚同款时序敏感族）＝工作区 2 红⊂基线红集＝**零新红**＝用后即清（worktree 已 remove 直证＝`git worktree list` 仅主仓）。

## 六、纪律自查

- 写面闭集＝恰落 `gateway/plugins/comfy_split/`（五叶＋example 更名）＋`tests/**`＋回执本件＝租约两笔射程内；`config.json` 零触／`gate_registry.py`·`plugin_bootstrap.py`·`monitor_ext.py`·docs 零触／插件腿仓零写／`data/` 与 `.scratch/` gitignored 夹具域零入册；
- 8080（pid 26428）与看护进程零触＝本回执为滚码前上游件＝现网新码生效与 G 格活数据对读归 QA 验收窗＋主理滚码窗（三段序律在册）；
- 旧计量行史值零回改；回执与 diff 零凭据明文（台账迁移＝cp＋sha 复算不 cat 明文；key 全 fixture 具名）；
- 票体四字段零回改；append-only 完工笔随 commit。

## 七、呈报主理两笔（租约外·滚码窗前置）

1. **config.json backend_plugins 镜像随滚**＝`plugin_id` 镜像枚须随申报滚 `comfy-split-gateway`（三钉一体律）＋镜像内 `method_scope`/`facade_kind` 面值随滚＝**主理笔**＝未滚前运行态门键身份仍旧名（8080 现网零扰动＝热更不重接线＝生效＝进程重启白纸沿 CONSUME C3 律）；
2. **旧台账退役笔**＝code-roll 窗后 `data/comfy-split-leg/facade_keys.json` 退役归主理（过渡窗内禁删＝§三-5）。
