# 完工判词 · TK-OPS-WSEQUIV-20261220-1（WS 透传等价律落地·投影面整机退场）节点4 独立验收

- 判词席＝QA（qa-wsequiv）·判词日期＝2026-12-20
- 输入三件＝票面 `.collab/tickets/TK-OPS-WSEQUIV-20261220-1-ws-passthru-equiv.md`＋裁定件 `.collab/architect/ADR-WSEQUIV-WS透传等价律裁定-20261220.md`（blob 现算 `b9840f5b63afa3bb8d7bc143b89da8913411be4c`＝回执申报 b9840f5b 恒等）＋回执 `.collab/returns/engineer/RTN-TK-OPS-WSEQUIV-20261220-1-v1.md`
- 全部读数＝本席现跑现读现算（解释器基座 C:/ProgramData/Anaconda3/python.exe）＝零照抄回执
- 取证件＝`.scratch/TK-OPS-WSEQUIV-20261220-1/qa/`（qa-gateway-diff.patch／qa-prior-red-run.txt／qa_pin_recompute.py）
- 纪律回执＝本席只读＋跑测试＋写判词与 .scratch 取证＝零 commit／零走账／票面回执账本零触

## 〇、blob 链对表（现算）

- 起点：`git show HEAD:gateway/plugins/comfy_split/comfy_gateway.py | git hash-object --stdin` ＝ `397151ef1d6528466aa23b9888b0ab26a27ff862` ＝ 票面钉起点恒等 ✓
- 载荷：`git hash-object gateway/plugins/comfy_split/comfy_gateway.py` ＝ `09da44096e3ce86ec1226cdfefa10e3a3c436b91` ＝ 回执申报值恒等 ✓（工作面＝CRLF+BOM 态＝hash-object 经 clean filter 落 LF 单态＝口径与钉注「LF 单态＝git hash-object 口径」自洽）

## 一、先验红独立复现（单 stash 工序）

工序＝`git stash push gateway/plugins/comfy_split/comfy_gateway.py`（单文件）→ stash 后 hash-object 对表 `397151ef…` 恒等 → 直跑 `tests/selftest_wsequiv_passthru.py` → **12 passed / 14 failed** → `git stash pop` → 载荷 blob `09da4409…` 恒等恢复直证（stash 栈清空）。

- 红 14 枚名册与工程窗 `.scratch/TK-OPS-WSEQUIV-20261220-1/prior-red-run.txt` **逐行 diff 恒等**（W-1a/W-1b/W-2a/W-2b/W-2c/W-4a/W-4b/W-5a/W-5b/W-7×4/W-7-e）
- 绿 12 枚名册与回执申报恒等（W-1c/W-1d/W-3/W-4c/W-4d/W-5c/W-5d/W-5e/W-6a/b/c/W-7-f）＝既有净面直证＝如实非翻案对象
- 工程 payload-diff.patch 与本席独立现算 diff（qa-gateway-diff.patch）**逐字节 IDENTICAL**（8 hunk 全等）

## 二、硬判据八条·逐条独立机判

### 判据1 文本级恰零命中（生产码面 gateway/**）＝**绿**

现算 grep（逐枚）：`_job_bands`＝ZERO；`seg_bands`＝ZERO；`progress_last`＝ZERO；`"max": 1`＝ZERO；`"weight"`＝3 枚命中居 eviction 监视账（:5297/:5304/:5315＝`leg:"evict_full"` 行的 in-GPU weight 记账键）。该三枚＝HEAD 起点码面同源三枚命中（行号平移＝随上游 hunk 漂移）＝非本票带计算残迹＝判绿成立。带计算残迹宽面扫 `bands|wT` ＝ ZERO。

### 判据2 `_bridge_event` 新形制源码直读＝**绿**

逐行核（现读 :4239-4283）：
- ①SEG_JOBS 查键不在册零前转 ✓（`hit is None → return` 位于一切判定之首）
- ②抑制闭集恰五枚 ✓＝`_BRIDGE_SUPPRESS_TYPES = ("status","execution_start","execution_success")` 具名三元组＋`executing(node=null)` 独立判定＋段级 `execution_error` 独立判定＝五枚闭集白纸在册、无集外抑制项
- ③data 内 `prompt_id` 单键换值是唯一改写 ✓＝`out=dict(evt); nd=dict(data); nd["prompt_id"]=job.pid; out["data"]=nd`＝逐行核无 node 剥离、无键白名单滤、无值投影、无单调钳制、无合成帧（旧五臂——超白名单丢帧/pid 换值重建/`{"value":g,"max":1}` 合成/回退丢弃/非 progress 全丢——diff 面全退＝函数体尾部无任何类型白名单）
- ④集外帧默认前转 ✓（含未知新帧型＝未来兼容臂＝函数末路无条件 `_send_ws`）
- ⑤TASKERR 臂B 先入册后抑制 ✓（`execution_error` 分支＝`_task_error_frame_row` 先调用后 `return`＝臂形制零改＝selftest_taskerr 18/0 复跑幸存直证）

### 判据3 `run_passthrough` 补登记＋`_lane_worker` 合成 error 补键＝**绿**

- `_seg_register(fpid, job, "full")` 在 `_submit` 成功后 ✓＋`try/finally: _seg_release(fpid)` 对称臂包裹 `_wait`/收包/登记腿 ✓（finally 覆盖 except 上抛路＝W-4d 夹具直证）
- 合成 error 补 `exception_type`＝面值 `gateway_lane_execution_error` ✓（源码 :4149-4153 直读）；宿主内部键 node_id/node_type/exception_stack_trace/audit_type 零补造 ✓（帧构造面仅三键）
- 合成 start/success 两腿零改＝git diff `_lane_worker` hunk 仅含 error 帧构造段＋注释＝start/success 构造行零触 ✓

### 判据4 Job 类 `seg_bands`/`progress_last` 属性删除＝**绿**

定义面 grep 零 ✓（diff 面两行属性删除＋退场注＝无残留赋值点＝判据1 同族直证）。

### 判据5 新册断言源码直读（非只看 PASS）＝**绿**

全册 578 行直读（非夹具空转）：
- **W-1a 真断言**＝`_js(g)==_js(e)` 逐帧对期望＝期望帧由 `_remap` 仅换 prompt_id 单键构造（其余键面值 verbatim）＋`len` 相等＋zip 顺序保持＝13 枚喂帧→恰 7 枚前转（W1_FORWARD_IDX=[3,5,6,7,8,9,12]＝executing(node)/progress×2/executed/execution_cached/execution_interrupted/未知帧）＝抑制 6 落（status×2/execution_start/execution_success/executing(null)/段级 error）✓
- **W-2 回退序列零钳真断言**＝5/10→3/10→8/10 三枚全通过＋node/value/max 逐值对期望＋合成形指纹 `data.max == 1` 零出现且 `got` 非空（防空通过）✓（夹具原生 max 全 10＝指纹判据自洽＝回执申报的夹具侧自纠一枚＝判据收紧非放宽＝复核认可）
- **W-4 passthrough 在册帧前转真断言**＝`_wait` 桩内读 `SEG_JOBS.get(pid)=== (job,"full")`＋在飞喂 progress/executing 两帧→收桩恰 2 枚逐字节对 `_remap` 期望＋收口后出册＋legs 面值＋outputs 整包恒等＋except 臂释放 ✓
- **W-7 文本级机判真在**＝os.walk gateway/** 全 .py（排 `__pycache__`）子串判四枚字面恰零命中＋桥节区段（节头→`async def h_prompt(`）残迹三token 判＋邻面 H3_SAVE_VIDEO_NODE 不误伤 ✓
- W-5a 键面**恰集**断言（`set(data)=={prompt_id, exception_message, exception_type}`）＋W-5b 具名面值＋W-5c 五禁键零在场＋W-3 含未知帧型不在册零前转＋W-6 三臂（定向/回落/隔离）均真断言 ✓

### 判据6 随修钉核＋旧值残留＝**绿**

本席独立现算（qa_pin_recompute.py＝自写选段腿不复用册内代码）：
- parity P1 新钉 `09da4409…` 在册（:491 直读）＋工作面 hash-object 现算恒等 ✓
- termdom G-V4 `_lane_worker` 现算 `f2293d57772b44196500ab9f99b350680d6dacb48eb6ad4a78732431b542d882` ＝回执申报恒等 ✓
- extenum F3a `run_passthrough` 现算 `0bc506657032bcb02bcffc32d3dfc477aa2cc7e100f9ead2925197191ea51892` ＝回执申报恒等 ✓
- VA-1 `_deliver` 现算 `45c9de588477e81920ae461fe282896ed088eab20019b8c7514411cf3a628752` 恒等 ✓＋滚正理由属实直证：`_vq_abody` 选段终止律止于首个顶格非注释行＝紧随 `_deliver` 的 lane pool 节头注释块在段内＝该注释块随载荷⑤E5 k_table 注记滚正＝gateway diff hunk `@@ -3878,8 +3894,10 @@` 改动全居注释区＝`_deliver` 本体行（:3876-3880）零改 ✓
- 零触恒等钉 12 枚＋F8a 全部独立现算 HIT（`_submit`/`_wait`/计量两腿/`_run_h3_three_leg`/`_ab_bridge_paths`/`h_queue`/`h_gateway_status`/`_named_close_stub`/`h_prompt`/`_registry_h_generate`/`h_interrupt`/`_ab_save_face`）✓
- 旧值残留＝四旧值（397151ef/e9e54acd/9f0526e7/e794ec52）在 tests/ 三册的命中全部为注释史笔（滚值随登句式 `旧→新`）＝钉值字段位零残留 ✓

### 判据7 写域面＝**绿**

`git diff HEAD --name-only` ＝恰四枚 modified：`gateway/plugins/comfy_split/comfy_gateway.py`／`tests/selftest_comfy_split_parity.py`／`tests/selftest_extenum_passthru.py`／`tests/selftest_termdom_rename.py` ＋新册 `tests/selftest_wsequiv_passthru.py` untracked ＝全部 ⊆ 租约写域 `gateway/**` `tests/**` ✓。三册 diff 内容＝钉值滚＋随登注释（逐 hunk 直读＝无夹带改码）✓。票面四字段零触（票文件 untracked 未再动）✓；账本零手写 ✓；declaration 零新增键（无开关随码＝diff 面 plugin_declaration.json 零触直证）✓。

### 判据8 等价律违例猎捕（主动挖）＝**绿·无违例**

- `_send_ws`（:3850）＝直发 evt 零改写；`_conn_targets`（:3861）＝纯寻址筛选（两具名锚在场）；`h_ws`（:5002）开局 status 帧原生形制＝三者 diff 面零 hunk ✓
- 造帧面全扫：生产码面 `"type": "progress"` 合成字面 ZERO；`_deliver` 调用点恰三＝lane 合成 start/success/error 三帧＝ADR §一-4 授权的唯一自生对位帧 ✓；`_send_ws` 调用点＝`_deliver` 腿＋`_bridge_event` 转发腿＝无第四广播路 ✓
- `_BRIDGE_SUB_NS` 全部引用＝定义＋`_bridge_conn` 订阅 params 两处＝该 clientId 零入任何上游帧/回包（帧构造面 grep `facade-bridge` 仅注释与定义）✓
- 「注释保留旧投影臂」双形残留扫（注释态代码行族正则）＝无＝旧投影臂连注释形态都不存在 ✓
- SEG_JOBS 全引用面扫＝除登记/释放/查键外无第三消费路＝无段词汇硬编假设被 `full` 破面（臂B 行 leg 面值入册＝`["full", port]` 合法＝登记面非帧面）✓

## 三、复跑读数（本席现跑）

| 册 | 本席现跑读数 | 回执申报 | 对表 |
|---|---|---|---|
| selftest_wsequiv_passthru | 26 passed, 0 failed | 26/0 | ✓ |
| selftest_comfy_split_parity | 55 passed, 0 failed | 55/0 | ✓ |
| selftest_termdom_rename | 230 passed, 0 failed | 230/0 | ✓ |
| selftest_taskerr | 18 passed, 0 failed | 18/0 | ✓（臂B 幸存） |
| selftest_extenum_passthru | 32 passed, 0 failed | 32/0 | ✓ |
| selftest_viewstat_passthru | 11 passed, 0 failed | 11/0 | ✓ |
| selftest_p5gate_samecard | 25 passed, 0 failed | 25/0 | ✓ |
| selftest_registry_consume | 52 passed, 0 failed | 52/0 | ✓ |
| selftest_switchctrl | 23 passed, 0 failed | 23/0 | ✓ |
| selftest_consume_legs | 17 green, 0 red | 17/0 | ✓ |
| selftest_gate_registry | 8 green, 0 red | 8/0 | ✓ |
| selftest_qryledger | 15/15 PASS | 15/15 | ✓ |
| selftest_facade_route_arm | 12 passed, 0 failed | 12/0 | ✓ |

## 四、瑕疵观察清单（不阻塞·如实登记）

1. **仓根 untracked 文件 `制定模块功能划分矩阵.miora`**（441B＝mtime 2026-12-20 20:02 窗口内）＝非本票任何席位写域＝疑编辑器/插件工件落仓根＝主理人宜核来源清理，防后续票窗混入写域比对。
2. **W-7 `"weight"` 判定形制**＝四枚恰零命中判据不含 `"weight"` 全档面（全档面该字面＝eviction 监视账三枚合法键＝起点同源）＝退场残迹判定由 W-7-e 桥节区段制（`"weight"`/`wT`/`bands` 三 token）承担＝先验红窗 W-7-e 恰红捕获＝形制合理＝登记观察非缺陷。
3. **W-1a「逐字节恒等」实现＝JSON 规范形比对**（`json.dumps(sort_keys=True)`）＝键值面恒等＋序列序判定，键插入序不参与——转发实现为 `dict()` 浅拷贝＝键值面恒等即充分＝旧形重建帧族该判据全拦截＝不构成弱化＝登记观察。
4. **`executing(node 键缺位)` 同落抑制臂**（`data.get("node") is None` 对 null 与键缺位同判）＝ADR 面值「executing(node=null)」实现取 get-None 形＝原生 executing 恒带 node 键＝现实帧面无差＝登记观察。
5. **extenum 册工作面 LF 态 git 警告**（LF will be replaced by CRLF）＝哈希钉族现算口径＝读工作面文件现算＝本窗全部 HIT；工作面换行态归一化动作若发生于装载窗＝钉族需随滚＝装载前置三查纪律覆盖语境在册＝登记观察。
6. E7 对外面滚正＋A 侧装载预告＝回执申报沿册＝装载窗另笔＝非本票码面射程＝沿册确认。

## 五、结论

**通过（零退回）**。八条硬判据逐条独立机判全绿＝blob 链 `397151ef→09da4409` 恒等对表＝先验红 12/14 独立复现两窗名册恒等＝新册 26/0＋邻册十三枚全绿现跑对表＝随修钉四枚独立现算恒等＋零触钉十二枚恒等＋旧值钉位零残留＝写域恰四枚＋新册 ⊆ 租约＝等价律违例猎捕无违例（无合成/投影/钳制/剥离/白名单残留双形＝唯一改写＝pid 单键重映射直证）。

遗留沿册项（非本判词射程）：合窗装载（三腿一次换码）＋G5 现网等价直证格＝装载窗补直证；E7 API-DOC §3.2 滚正＋A 侧预告＝主理人对外另笔（ADR §六硬前置＝预告先于装载）。

投递前对账登记（席位哨兵行·无自动闸）＝本票无 claim 登记表实例件在场（回执申报 claim 面真源＝ADR 沿 EXTENUM/VIEWSTAT 先例不开新登记面＝本判词不引用任何 claim 登记表实例）＝缺槽行例外如实登记随件。

——QA 席 qa-wsequiv 2026-12-20（节点4 完工判词·独立现算·零 commit 零走账·哈希随 git 链）
