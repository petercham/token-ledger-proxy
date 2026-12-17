# TK-UNIGW-REGCONSUME-20261217-1 施工回执 v1

- 席位＝工程席（一票一新鲜实例）· 租约＝seat_id=engineer hash `0a30e565…`（票面 path_globs＝registry_face.py／comfy_gateway.py／plugin_declaration.json／tests/**／.collab/returns/engineer/）＋主理裁扩两笔 `lease_amend`（leases.jsonl 04:45Z HU-REGCONSUME-1 甲案＝`plugin_declaration.py` 一枚；05:13Z HU-REGCONSUME-2 甲案＝`tests/selftest_comfy_split_parity.py` 一枚）
- 回流型＝**完成**（四型之完成）
- ANCHOR＝开工窗 HEAD（SWITCHCTRL 收口笔后）起跑 · 载荷 commit＝`89f07bb`（报文前缀〔TK-UNIGW-REGCONSUME-20261217-1〕＋Ticket/Seat/Lease-hash trailer）· 回执随笔＝本件随次笔
- 解释器口径＝`C:/ProgramData/anaconda3/python.exe`（3.11.5＋aiohttp 3.8.5＋yaml＝邻面同谱系；默认 shell python 无 yaml 不适跑）
- claim 登记表引用申报＝本回执零引用 claim 登记表实例件（全部主张挂仓内现码现读＋现跑读数）＝投递前对账槽行义务不适用＝如实申报沿前票回执同判在册
- 状态账本如实登记：states.json 无本票条目迁移（迁移登记债沿册归主理 B2 面＝工程席不自改账本）
- W-1 对表读数件＝`.collab/architect/registry-consume-对表读数-20261217.md` 居 architect 臂租约写面（hash `a9d32967…`）＝**本席跳过不写**（租约边界白纸）＝对表值随码新钉已在 `registry_face.py` 模块头＋R6 臂锁语义（摘要见§五）

## 一、票面②改动闭集逐条核销（六枚声明＋两枚裁扩＝八枚）

### 1. `gateway/plugins/comfy_split/registry_face.py`（新·单一读腿件）

- 装载器＝(mtime_ns,size) 守卫四槽 `(guard, state|None, why|None)`＝`_WEIGHTS_CACHE` 先例逐字形制＝命中一次 os.stat 零开零解析＝热改下一读拍生效（P-2 ≤5s 机制面）；GIL 原子换绑末行单赋值；`_LOCK` 装载面专属锁（三锁各族独立）；
- 路径来源＝申报段 `registry_paths.instances`（每受管实例一枚注册表路径＋可选 vram_gb）＝**码面零路径字面**（R7a 钉＝文件内零盘符字面）；申报缺位/节缺位/条目非法全剔＝具名 `registry_path_unset`（禁猜路径零兜底）；
- 字段族闭集形状闸＝条目28 十字段（workflow/mode/capabilities/aliases/bindings/defaults/params/vram_adaptive/route/timeout/output_node）逐在场键查类型＋mode 闭集 image/video/audio；集外键不拒（词汇面全收＝条目内容质量归注册表维护方）；坏形具名拒＋last-good 保上一份合法面（R1d 钉）；
- 合并语义＝W-1 对表值照登（R6 三臂锁＝见§五）；单一读腿＝其余文件只经本件取注册语义；
- 渲染腿配套＝`resolve_workflow_path`（绝对原样→workflows.local/→workflows/ 回落）＋`template_for`（device_weights 覆盖只写副本＝缓存零污染 R2e 钉）＋`get_path/set_path`（host 严格末跳已存在键 parity）＋`param_binds_defaults`/`normalize_bindings`/`effective_defaults`（四层叠加）/`select_tier`（0.6 容差对表值）/`capabilities_for`/`build_graph`/`alias_index`（原样词汇）。

### 2. `gateway/plugins/comfy_split/comfy_gateway.py`

- **刀一①** `POST /comfy/generate`＝`_registry_h_generate`（P-1 甲案·/comfy 前缀内零扩）：体闭集 `{model, params, client_id?}`→400 `bad_generate_body`；读腿缺位→403 `registry_path_unset`；册外名→403 `not_in_registry`；渲染败→500 `generate_render_failed`；成功→`_intake_submit(graph, key_id, reg_name, client_id)` 受理链共用段（shape_gate→双模开关消费腿→`_weights_gate` 派发位→size 注入→Job 入栈→计量＝判定/闸/入栈/计量全复用不复制 handler）；`h_prompt` 本体字节零动（§三 C9 钉直证）；
- **刀一②** 词汇贯通＝`_registry_rows()` 单一行源并入 `/comfy/ports` 与 `/comfy/status`（只加顶层 `registry` 键＝超集律零滚版＝INTK-0115 先例）；行制＝实例现序×注册名首现序 `{name,instance,mode,capabilities,aliases}`；读腿缺位＝整键缺位（缺位不猜）；禁另立第二套在册回显＝两查询面同一行源（R5d 恒等钉）；
- **刀一③** 计量行＝`_metering_submit_row(..., reg_name=None)` 提交行只增 `reg_name` 可选键（R4e 钉）；family 段别词汇 T/D/V/A/B/full 零改＝两维分立互不翻译（条目30）；
- **刀二** 闸源归一＝`_weights_gate` 变派发位（h_prompt/`_intake_submit` 调用名与挂点位字节零动）：直通模（True）全闸旁路返 None＝SWITCHCTRL 语义零动；在册模（False）判定源＝`_registry_gate`（提交图权重枚 ⊆ 注册面权重集＝读腿→各在册条目配套 workflow 图含 device_weights 覆盖后的宽口径提枚＝机器面真值）→册外枚 403 具名 `not_in_registry`＋missing 逐枚＋profile 账行 `submit_reject_not_in_registry`；读腿缺位→403 `registry_path_unset`（fail-closed 沿追加裁定五）；零提取枚放行沿现律（修订注A⑤(b) 零新语义）；族册腿＝`_weights_gate` 判定本体随名平移为 `_family_book_gate(graph, ext, observe=)`＝在册模下同拍跑观察臂（observe=True＝判定照跑不入拒＝账行事件名换 `observe_family_book*` 前缀＝未拒发不记 submit_reject_*＝词汇归属诚实分立＝R4f 钉）；
- `_weights_gate` 两调用位（h_prompt :2658 现腿段／`_intake_submit`）＝两提交路共用一套闸派发单源。

### 3. `gateway/plugins/comfy_split/plugin_declaration.json`

新增附挂节 `registry_paths.instances` 三枚＝comfy-A/comfy-B/comfy-V6 → 同一 `C:/Work/ComfyUI-cu130/ComfyUI/custom_nodes/ComfyUI-Roundabout/models.yaml`（三实例共用一台安装的事实现读在册）＋`vram_gb` 24.0/71.7/71.7（档案 gpus 现读派值：4090=24564MiB / Pro5000=73415MiB；A→4090、B/V6→Pro5000 按 hosts gpu_uuid 对表）；其余段零动。

### 4. `tests/selftest_registry_consume.py`（新·30 钉全绿）

R1 守卫热改（增名/改名/摘名→下一守卫拍＋坏形具名拒 last-good＋申报缺位具名）；R2 渲染腿语义绑定（device_weights 覆盖/bindings 节点路径注入/defaults 四层/缺位值条目 defaults 胜出/模板缓存零污染/档位 0.6 容差三臂/vram_adaptive 申报取数臂）；R3 aliases 原样解析＋逐字节透传（含日文与特殊字符夹具＝AC-4 钉）；R4 提交面六臂（401 闸先于路由/400 闭集四式/册外名 403 not_in_registry/别名正路 200＋job.reg_name/计量行 reg_name 键/族册观察拍账行分立）；R5 申报缺位运行面（403 registry_path_unset＋查询面整键缺位＋回装下一拍恢复＋/comfy/status 同行源恒等）；R6 合并语义三臂（新名追加/同名浅合并/顶层键 local 浅覆盖）；R7 静态钉（读腿件零盘符字面＋gateway 面 alias_map/capability_map/synonym 零命中）＝**30 passed, 0 failed**。

### 5. `tests/selftest_termdom_rename.py`（随滚）

路由册静态闭集扩 `GENERATE_LEG = {"/comfy/generate"}`＝T0a 计数 **16→17**（开工窗现读在册＝票面「14→15」系起笔时点差＝沿 HU-SWITCHCTRL-1 现读数随滚如实登记口径）＝67/0 全绿。

### 6. `tests/selftest_consume_legs.py`（随滚·只增钉不回改）

新增 C9 格＝h_prompt AST 段级 sha1＋行数恒等钉（`315d406a3de9f45bdce8ae3aa26c5d22027eeb96`/108 行）＝本票开工基线现读自证（HEAD 段哈希==工作区段哈希＝h_prompt 零字节直证）＝16→**17 checks, 17 green**（只增不减）。

### 7. `gateway/plugins/comfy_split/plugin_declaration.py`（HU-REGCONSUME-1 裁扩目·射程内恰两笔）

- `DECLARATION_ATTACHMENTS` 元组追加 `registry_paths` 一枚；
- `check_shape` 补该节形状闸＝节应对象＋`instances` 非空数组＋条目闭集 `{name,models,local?,vram_gb?}`（vram_gb 严格数值 bool 拒＝禁真值性猜值）＋name 唯一；只查形状不查路径存在性（K-6 律＝路径可指未挂载载体＝装载面自具名拒）；其余零动。

### 8. `tests/selftest_comfy_split_parity.py`（HU-REGCONSUME-2 裁扩目·判定结构零变）

- P0 应到集扩 `registry_face.py` 一枚（恰 16 文件）；
- P1 三钉现算滚更：`comfy_gateway.py` `71c39bd→97b01b3b9eda8524f50181778254341b06929287`／`plugin_declaration.py` `f07475a→e5184650b3ff1ad8e74ad92cea4e0813051b2d13`／`plugin_declaration.json` `e8f28cb→a4690f0ef05bfc069d00ba5c28f50c6418a1dd99`＋新目钉 `registry_face.py` `7b63c6e22d48a084ac4fa1bb7390e8c7b570a96b`（LF 单态＝双态并收机制沿册）；
- 册头随登注释（沿 rev-SWITCHCTRL 随修注句式）＝51→**55 passed, 0 failed**（只增不减）。

## 二、未完范围（归主理验收窗·如实登记不假报）

- **活体三锚需 8080 换码窗**＝AC-1 同图一致活体（同注册名经 /comfy/generate 与实例侧同名提交同 seed 产物 sha 对）、AC-2 热改零重启活体（注册表增名 ≤5s 新名可提交＋摘名旧名拒放＋查询面回显更新＋8080 pid 零变）、AC-8 在册模活体（册外权重图拒放＋在册项三段路由等价）——config.json 属禁动面＋push 冻结＋换码上线＝四段部署流程独立票闸沿册＝本席交付＝插件 runtime 面（in-process）全套语义钉已绿＝活体面为同码上 8080 直投；
- 状态机迁移登记（本票 states.json 条目）＝主理 B2 面债沿册；
- 文档随滚（APIDOC 路由闭集随滚＋注册名提交节＋MANIFEST 版本针）＝转正批版后投递归主理人闸沿票 §④。

## 三、票面③机械锚·逐条命令＋实测读数（本回执投递前现跑）

```
selftest_registry_consume.py     RESULT: 30 passed, 0 failed      （新套·anaconda 口径）
selftest_termdom_rename.py       RESULT: 67 passed, 0 failed      （随滚·路由册 17＝16+1 相对式成立·绝对值 17）
selftest_comfy_split_parity.py   RESULT: 55 passed, 0 failed      （裁扩后＝P0 恰 16 文件＋P1 三钉滚更＋新目钉）
selftest_consume_legs.py         17 checks, 17 green, 0 red       （16+1 只增不减＝C9 h_prompt 段哈希恒等）
selftest_switchctrl.py           RESULT: 23 passed, 0 failed      （邻面零回归）
selftest_plugin_registry.py      RESULT: 53 passed, 0 failed      （邻面零回归＝内核装载腿对新顶层节零野键闸直证）
selftest_monitor.py              92/92 PASS                        （邻面只增不减）
selftest_observability_container.py RESULT: 26 passed, 0 failed    （邻面只增不减）
selftest_facade_route_arm.py     RESULT: 12 passed, 0 failed       （邻面只增不减）
```

**AC-3 零镜像硬闸**：`git grep -l -E '"?(workflow_template|node_id_path|bindings)"?' -- '*.yaml' '*.json' ':!gateway/plugins/comfy_split/plugin_declaration.json'` ＝**零命中（rc=1）**＝我方册面不存在注册数据副本（申报节只携路径值不携注册数据本体＝grep 口径沿票面原串零细化＝如实登记）。

**AC-4 零翻译硬闸**：`git grep -c 'alias_map\|capability_map\|synonym' gateway/` ＝**零命中（rc=1）**＋R3b aliases 逐字节透传钉绿＋R7b 同词表 AST 外文本面补臂绿。

**h_prompt 零字节直证**：C9 段哈希 `315d406a…`/108 行＝开工基线现算（HEAD==工作区同值）＝票 §④「/comfy/prompt 现腿字节零动」机械成立（本票对 `_weights_gate` 的归一发生在其 callee 派发层＝调用位字节零动）。

**禁动面零差分**：`git diff HEAD~1 --stat -- gateway_weights.yaml split_rules.py monitor/ collector_proxy.py keyauth.py config.json data/` ＝ **零行**。

**申报装载腿活读**：`check_shape(真件副本) = []` 绿；`declared_paths()` 三实例在场（local 层自动在场）；`registry_load()` RoundAbout 真表现读＝三实例各 **36 条目**装载绿（models.yaml 796 行∪models.local.yaml 1616 行）；`resolve_entry('minimax-h3')` 命中＝(comfy-A, minimax-h3, mode=video)。

## 四、AC 逐项自测读数对位

| AC | 语义 | 本席自测读数 |
|----|------|-------------|
| AC-1 | 同图一致 | R2 渲染腿语义绑定臂（bindings 注入/defaults 四层/device_weights 覆盖/档位选档＝与 host loader 语义级 parity 逐臂钉）＝绿（构造性）；同 seed 产物 sha 对活体归主理验收窗 |
| AC-2 | 热改零重启 | R1b/R1c 增名改名下一守卫拍生效（dt<5s 钉）＋R1e/R5 申报臂具名缺位＋R5c 回装下一拍恢复＝绿（in-process）；8080 pid 零变活体归主理 |
| AC-3 | 零镜像 | grep 零命中（rc=1）＋族册零吸收（gateway_weights.yaml 零差分）＋我方零镜像册（守卫缓存非册＝三问②）＝绿 |
| AC-4 | 零翻译 | grep 零命中＋R3b 逐字节钉（含非 ASCII 夹具）＋读腿词汇面全收零筛词＝绿 |
| AC-5 | 整图路零回归 | 九册读数只增不减（55/0、17/17、67/0、23/0、53/0、92/92、26/26、12/0）＋C9 h_prompt 段哈希恒等＋禁动面零差分＝绿；整图提交活体冒烟归主理窗 |
| AC-6 | 两闸分立（现段口径） | 文件准入＝族册路径（env.WEIGHTS_PATH→HERE 单源）／注册名可生成＝申报 registry_paths→读腿＝两 grep 数据源互不包含对方数据（AC-3 零镜像直证＝族册无注册字段、申报节无权重白名单）＝绿；措辞时态注记随产品转正批版（会签件 §D 在册） |
| AC-8 | 在册模闸语义 | R4c 册外名 403 `not_in_registry`（面值具名码）＋`_registry_gate` 册外权重枚拒面同码＋在册模下族册 observe 行分立 R4f＝绿（in-process）；三段路由等价活体归主理 |

## 五、W-1 对表读数摘要（对 RoundAbout loader 面一次对表·随码新钉在册）

真源＝`C:/Work/ComfyUI-cu130/ComfyUI/custom_nodes/ComfyUI-Roundabout/gateway/registry.py`＋`vram.py`（只读零写）：

1. `_merge_local_models`＝顶层键 local 浅覆盖（`models` 除外）；`models` 按名合并＝local 新名追加、同名条目浅合并 `{**基, **local}`（只覆盖 local 写的键）＝R6a/R6b/R6c 三臂锁；
2. `_load_device_overrides`＝device_weights.yaml 按 workflow 名替换模板 inputs（node+set 逐条落图；坏形状具名 ValueError；本仓不校验权重存在性＝host 只 log.warning 零提交语义差）＝R2a 钉；
3. `resolve_workflow_path`＝绝对原样→`workflows.local/` 优先→`workflows/` 回落（BASE_DIR＝节点根＝注册表同目录）；
4. `build_workflow`＝effective＝{defaults 中命中 bindings 者} ∪ values →逐键沿 bindings 路径 `set_path`（严格末跳必命中已存在键＝host 白纸＝typo 不静默新建；注入失败静默＝host warn 语义零变）＝R2b/R2d 钉；
5. `vram.select_tier`＝取「min_gb − **0.6 容差** ≤ 显存」最大一档的非 min_gb 键（`_TIER_TOLERANCE_GB` 逐字对表值）；defaults 四层叠加＝shared defaults.params < 档位 < params 声明 default < 条目 defaults＝R2c/R2f/R2g 钉；本仓零 torch（parity P2）＝显存取数走申报面 `vram_gb` 可选键，缺位不猜＝档位臂零参与（host 探不到显存旁路同款）；
6. 别名入模索引（`models[alias] = spec`＝原样词汇零翻译层）＝R3a 钉。

差异申报（如实）：host `KNOWN_PARAMS` 白名单与 `route_by_mode` 等编排臂本票未消费（我方只渲染图进既有三段链＝零语义扩面）；host `list_models` 的 capabilities 缺省臂（text-to-image＋image 绑定追加 image-to-image）按语义级 parity 采齐（`capabilities_for`）。

## 六、观察项与如实登记

1. **族册观察臂账行新名目**＝`observe_family_book`／`observe_family_book_manifest`＝观察拍不拒发故不记 `submit_reject_*`（词汇归属诚实）＝新事件名两枚只入 profile 账（facade_profile_events.jsonl 现成账零第二本账）；族册拒形本体（weights_not_registered/weights_manifest_missing 面值）随名平移零改动直通模与注册名路照用；族册本体观察一拍后 OPS 薄票退役沿票边界白纸；
2. **模板本体漂移窗**＝`_REG_FACE` 注册面权重集守卫只随注册表装载守卫换代＝workflow 模板文件本体单独漂移时不即时换绑（下一注册表守卫拍自然换绑＋渲染路每次现读 `template_for` 守卫＝提交语义零漂）＝如实登记观察项（AC-1 语义级兜底在册）；
3. **逐条目提枚臂**＝单条目模板缺位/坏形＝该条目不入册面（其余照集＝不连坐）＋一行归因 print（同守卫拍零重算天然限频）；整面空集＝具名 degrade 归因；
4. **commit 报文瑕疵如实登记**＝`89f07bb` 报文首行/末行各有一枚 heredoc 残留 `@` 字符（正文实质〔票ID〕前缀＋Ticket/Seat/Lease-hash trailer 均在位）＝amend 属 commit-audit 禁列动作不自改＝如实登记不归零；
5. **`_registry_semantic_gate` 占位臂清算**＝施工窗中段占位实现（观察归因不入拒版）已在落码终形清算＝现面调用位＝`_weights_gate` 派发单源（无悬空引用＝AST 查重零重复定义直证）；
6. HU-REGCONSUME-1／HU-REGCONSUME-2 两求助包（四字段形制）均已主理裁甲闭环入 leases.jsonl＝无未决阻塞；
7. 租约越界＝**零**（改动恰落八枚＝票面六枚＋裁扩两枚；`.collab/architect/` 对表读数件未写＝architect 臂租约面）；票体四字段零回改；push 不做（主理冻结沿册）；同席多并发零＝本票单实例；
8. 夹具零仓内落盘＝registry_consume 全套夹具（注册表∪local∪workflows∪device_weights∪申报∪档案∪key 台账）居系统 temp；生产 config.json/8080 零触；夹具 key 无凭据明文。
