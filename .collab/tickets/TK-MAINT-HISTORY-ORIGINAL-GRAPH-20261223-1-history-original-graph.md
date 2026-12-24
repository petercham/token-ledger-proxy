# 施工票：history 回显原始图（第二刀·补目）

状态：**draft**（开票轮＝只写票面；不动代码不动租约不动账本；租约候主理排程后经 B2 lease-issuer 实例化）

## 票头（登记区）

- 票 ID：`TK-MAINT-HISTORY-ORIGINAL-GRAPH-20261223-1`
- 票型：维护·功能变更（轻量工作分支）
- 起草席位／修票权席位：架构席 `history-original-arch`（开票实例·零施工）
- 开端读数：ANCHOR＝`025f4ce`（起草轮实跑 `git rev-parse --short HEAD`·2026-12-23）
- 前置票：`TK-MAINT-LATENTCACHE-INJECTOR-REMOVAL-20261223-1`（摘除 latent cache 注入器·承继关系：前票摘注入器代码、删缓存本体另票；本票补 history 回显原始图，不改前票任何文件）
- 候裁点：零枚（用户已拍板 C 扮演 ComfyUI、history 回显上游提交图，主理人转达；本票只细化落点不改方向）
- 设计件真源＝`.collab/architect/设计-history回显原始图-第二刀-20261223.md`（162 行；本票四字段与设计逐节对应：①↔§〇/§一/§二、②↔§三逐刀、③↔§四验收钉、④↔§三刀 A／§五、⑤↔§六）
- 裁定来源：用户已拍板（主理人转达·不得重新征询）——C 只消费上游传进来的 ComfyUI 工作流、扮演的就是一个 ComfyUI；分段是内部实现，上游必须完全无感知；分段之后聚合三段的 WS 成为与 ComfyUI 原生 WS 完整串行工作流逐行一致的 WS；history 回显也必须是上游提交的那张图
- 回执收口并笔：回执收口并笔
- 放行登记落位：本票放行登记＝票面尾段 append＝不单落放行登记文件
- 三问可答字段（机制类·三答必填）：
  - ① 执行点问＝**收归门 history 转发＋构造冻结原始图**＝在 `door_routing_middleware`（`comfy_gateway.py:6228-6245`）豁免 `/history` 与 `/history/*` 不进 `_door_forward`（落路由册 `h_history`）；`Job.__init__`（:317-352）增 `graph_frozen = copy.deepcopy(graph)` 冻结字段，`history_entry`（:356）改读冻结字段；零新机制零新开关；
  - ② 状态持有问＝**新增一处内存态**＝`Job.graph_frozen` 冻结副本随 Job 生命周期（内存内、随 Job 释放），零盘上状态面、零 schema 变更、零申报面变更；
  - ③ 失效归属问＝失效方向为「门 history 从宿主真值改为网关簿真值」（未受理／在途任务门 history 返 `{}`，设计 §五 R-2），非「误杀正常请求」——主链 `h_history` 本体零动、段腿执行零动、WS 桥零动；冻结刀只隔离回显读面。
- 三域归属：插件代码域（`gateway/plugins/comfy_split/comfy_gateway.py`）＋测试域（`tests/` 册滚更）；零契约域零 docs 域零宿主域零申报域
- 威胁实例背书＝用户事故实证（前置设计威胁实例背书承继）＝上游从宿主 `/history` 回显看到 `LoadLatent`／`LoadMiniMaxH3AVLatentCache` 直连解码旁路与 `facade_<tag>_ab`／`facade_lfp_<fp>_enc`／`facade_cfp_*`／`facade_dfp_*` 桥文件名，投送持续出问题（主理人转达）；本票现读定谳其出口为虚拟门 `_door_forward` 透传（设计 §1.3）
- 产品闸状态＝用户 L0 直拍（history 回显上游提交图）＝产品闸在场；零对外报文新增＝history 出包键面零变（`prompt`／`outputs`／`status` 三键＋`close` 超集键沿 VISQUERY 律）
- 产品符合性确认＝验收格全机械可判（③ 判据皆 grep 计数＋夹具行为钉＋自测复跑）；关键例子＝见 §③ 验收②③
- 灰度判据＝见 §④（票内声明字段·机械比对·不得现场裁量）
- 投递前对账槽行＝本票零引用 claim 登记表内主张（主张面全指设计件在册裁定＋本仓现码现读＋起草轮实跑读数）＝槽行义务不适用＝如实申报沿先例

## ① 目标（需求面值全誊·裁定在册）

用户裁定：**C 扮演 ComfyUI**——分段是内部实现，上游必须完全无感知；history 回显必须是上游提交的那张图。现读定谳（设计 §一）：主链 `/comfy/history*` 已回显 `Job.graph`（网关自有簿），但**虚拟门端口的 `/history`／`/history/<pid>` 经 `door_routing_middleware` 整包转发到段宿主原生 `/history`**，上游看到段图（桥节点与 `facade_*` 文件名）；且 `job.graph` 为提交入口原对象引用、无快照隔离。

1. **门 history 收归网关**：虚拟门端口 `GET /history` 与 `GET /history/<pid>` 不再经 `_door_forward` 转发到宿主，落路由册 `h_history`（:4544-4561）出包——门 history 与 `/comfy/history*` 同源同形制（设计 §三刀 A）；
2. **原始图构造冻结**：`Job.__init__`（:317-352）新增 `graph_frozen = copy.deepcopy(graph)` 冻结字段，`history_entry`（:356）改读冻结字段——history 回显物与执行面 `self.graph`、提交入口原对象三者互不共享可变子对象，段腿后续任何突变（现役零在场）不污染回显（设计 §三刀 B）；
3. **主链与段腿零触**：`h_history` 本体、`self.graph` 赋值与六个读点（段腿 :1911／:1946／:2014／:3240／:3521／passthrough :3694-3704）、`h_queue` 零动；`split_rules.py`／`cond_split.py`／`split_graphs.py` 整文件零动（现读证实段函数全部在 deepcopy 产物上施工，设计 §2.2）；
4. **WS 桥与 cid 同值律零触**：`_bridge_event` 抑制闭集（:4306-4312）、`_bridge_cid`／`_submit_cid`（:4284-4305）零 diff；`_door_forward` 本体、门转发其余面（`/prompt`、`/queue`、`/view`、`/object_info`、`/system_stats`、`/free`、`/interrupt`）零动；
5. **测试连带**：`tests/selftest_comfy_split_parity.py` PINNED 钉滚更＋冻结／门收归增格；`tests/selftest_termdom_rename.py` 的 `self.graph` 字面钉随动改写为 `self.graph_frozen`；`tests/selftest_extenum_passthru.py` 复核；`tests/selftest_bridgecid_gateface.py` 零动。

### 缺口盘点（设计在册·本票修哪条）

| # | 缺口 | 本票处置 |
|---|---|---|
| G-1 | 虚拟门 `/history`／`/history/*` 经 `_door_forward` 透传段宿主段图（`comfy_gateway.py:6161-6162`、:6228-6245） | **本票主修面**＝刀 A 门 history 收归 `h_history` |
| G-2 | `job.graph` 为提交入口原对象引用、无快照隔离（:321、:356） | **本票主修面**＝刀 B 构造冻结＋`history_entry` 改读冻结字段 |
| G-3 | 主链 `h_history`／`history_entry` 回显 `self.graph`（网关簿） | **已合规·零触**＝现读定谳（设计 §1.1-1.2）；本票不改键面与形制 |
| G-4 | 宿主 `/history` 回收链 `_wait`（:1755）读宿主 `prompt` 字段 | **已合规·零触**＝回收链只取 `status`／`outputs`，`prompt` 零消费（设计 §1.2） |
| G-5 | `h_queue`（:4565-4567）读 `j.graph` | **票外面**＝queue 非 history 面，裁定射程外（设计 §六 6） |
| G-6 | `_size_semantics_apply` 构造前注入 `switch=true`（:1401）使回显非提交时原图字节恒等（qwen-merged 位形制图） | **已知例外**＝既有语义腿非分段结构，本票不摘；验收钉分格登记（设计 §五 R-1） |
| G-7 | 缓存写入面（`9011` 叠注、`reflatent_cache_store`／`ditout_cache_store` 扣押腿）保留只写不读 | **票外面**＝前置设计射程，本票零触（设计 §六 7） |

## ② 规格（声明闭集＝本票唯一可写面·写域级）

### ②-1 `gateway/plugins/comfy_split/comfy_gateway.py`（唯一代码写面）

- **刀 A（门 history 收归，:6228-6245）**：在 `door_routing_middleware` 内新增豁免——剥前缀后的 `path` 为 `/history` 或以 `/history/` 开头时不进 `_door_forward`，落 `return await handler(request)`（路由册 `h_history`）。形制二选一（施工席择一、回执登记所选与理由，验收以行为为准）：
  - A-1：`_door_path_hit`（:6161-6162）命中集剔除 `/history`（含 `path.startswith("/history/")` 臂）；
  - A-2（推荐）：中间件 :6244 前置 `_is_history_face(path)` 守卫（新增纯函数判 `path == "/history" or path.startswith("/history/")`），`_door_path_hit` 语义不动。
- **刀 B（构造冻结，:317-352、:356）**：
  - 导入区（:43-58）增 `import copy`；
  - `Job.__init__` 在 `self.graph = graph`（:321）之后增 `self.graph_frozen = copy.deepcopy(graph)`；
  - `history_entry`（:356）`"prompt": [self.pid, "gateway", self.graph_frozen, {}, ""]`——键面与五元组形制零变。
- **禁动面（本文件内）**：`self.graph` 赋值点（:321）与其余读点（:1911、:1946、:2014、:3240、:3521、:3694、:3695、:3704、:4565、:4567）零动；`h_history`（:4544-4561）、`h_prompt`（:4434-4541）、`_intake_submit`（:933-993）、`_wait`（:1745-1767）、`_submit`（:1734-1742）、`_door_forward`（:6165-6188）、`_door_ws_bridge`（:6191-6224）、`_DOOR_NATIVE`（:6120-6122）、`_bridge_cid`（:4288）／`_submit_cid`（:4297）／`_BRIDGE_SUPPRESS_TYPES`（:4312）／`_bridge_event`（:4315 起）、`_size_semantics_apply`（:1371-1407）、段腿 `run_split`／`run_generic_ab`／`run_generic_tsplit`／`_run_h3_three_leg`／`_ab_leg_b`／`run_passthrough`、缓存写入面（`reflatent_cache_store`／`ditout_cache_store` 扣押腿、`9011` 叠注）——**函数体一律字节零触**。

### ②-2 `tests/`（刀 C 滚更）

- `tests/selftest_comfy_split_parity.py`：PINNED 哈希钉随 `comfy_gateway.py` 字节变化现值现算滚更（旧→新对注，沿册形制）；增格：history_entry 冻结隔离钉（构造后突变 `job.graph`，`history_entry()["prompt"][2]` 恒等）与门 history 收归钉（虚拟门夹具 `GET /history` 不转发 upstream 桩）；
- `tests/selftest_termdom_rename.py`：:803-804 的 `'"prompt": [self.pid, "gateway", self.graph' in src` 字面钉随动改写为 `self.graph_frozen`（旧→新对注，钉语义不变：提交标签仍为 `gateway`）；
- `tests/selftest_extenum_passthru.py`：施工时复核 `f5_f6_history_face`（:380-410）对 `Job(..., {})` 空图夹具的通过性（冻结 deepcopy 空 dict 无副作用）；`F5`／`F6` 钉零动；
- `tests/selftest_bridgecid_gateface.py`：`_bridge_cid`／`_submit_cid` 同值律零触，本册零动。

### ②-3 禁动面（全票）

- `gateway/plugins/comfy_split/split_rules.py`、`cond_split.py`、`split_graphs.py` **整文件零动**（现读证实段函数全部在 deepcopy 产物上施工、输入图零突变，无写回需要）；
- `gateway/plugins/comfy_split/plugin_declaration.json` 零动；`docs/`、`.archive/`、`audits/`、宿主 ComfyUI 实例零触；
- 前置设计／票（`设计-摘除latent-cache注入器-20261223.md`、前票）**只读承继，零改动**。

## ③ 验收标准（全部机械可判·QA 独立跑·逐条可独立验证）

- **验收①（门 history 不转发）**＝`grep -n 'def _door_path_hit' -A 3 comfy_gateway.py` 与 `door_routing_middleware`（:6228-6248）现读直证 `/history`／`/history/*` 不进 `_door_forward`（A-2 守卫在场或 A-1 命中集已剔）；行为钉：虚拟门夹具（`_DOORS` 注入一枚 upstream 桩）下 `GET /history` 与 `GET /history/<pid>` 返回网关 `h_history` 形制（已 close 任务条目含 `"prompt": [pid, "gateway", <图>, {}, ""]`；未知 id 返 `{"unknown_prompt_id": …}`），upstream 桩计数＝0；
- **验收②（冻结隔离）**＝夹具构造 `Job(pid, "split", graph)` 后对 `job.graph` 深突变（增删节点、改 `inputs`），`job.history_entry()["prompt"][2]` 与构造时图 `json.dumps(..., sort_keys=True)` 逐字节恒等；且 `job.graph_frozen is not job.graph`；
- **验收③（分段任务 history 出包零段结构）**＝分段任务夹具（split kind）出包 `json.dumps(entry)` 中节点号字面 `"9011"`／`"9012"`／`"9005"`／`"9101"`／`"9102"` 计数＝0、`facade_` 子串计数＝0；`entry["prompt"][2]` 与提交图逐字节恒等（非 qwen-merged 位形制图；命中 `_size_semantics_apply` 位形制时钉以「除 `switch` 字段外恒等」分格登记）；
- **验收④（history_entry 键面零变）**＝`tests/selftest_extenum_passthru.py` 的 `F5a`／`F6`／`F6c` 钉独立复跑全绿；`tests/selftest_termdom_rename.py` 的 `gateway` 提交标签钉随动后全绿；
- **验收⑤（零写回直证）**＝`grep -n '\.graph\s*=' gateway/plugins/comfy_split/comfy_gateway.py` 计数＝1（仅 :321）；`graph_frozen` 赋值点计数＝1（仅 `Job.__init__`）；`git diff gateway/plugins/comfy_split/split_rules.py`、`cond_split.py`、`split_graphs.py` 各零行；
- **验收⑥（WS 桥与 cid 同值律零触）**＝`git diff` 对 `comfy_gateway.py` 的 :4284-4312（`_bridge_cid`／`_submit_cid`／`_BRIDGE_SUPPRESS_TYPES`）与 :4315 起 `_bridge_event` 区段零行；`tests/selftest_bridgecid_gateface.py` 独立复跑全绿；
- **验收⑦（自测全绿）**＝`python tests/selftest_comfy_split_parity.py` 与 `python tests/selftest_extenum_passthru.py` 与 `python tests/selftest_termdom_rename.py` 独立复跑全绿（PINNED 钉滚值与施工后码面现值一致，冻结／门收归增格在场）；
- **D-7 现网零扰动（QA 验收当拍现读）**＝watchdog pid 恒等＋五业务端口 pid 恒等＋`nvidia-smi --query-compute-apps` 只 query 子命令零写参（换码装载＝四段部署另闸＝本票只落声明不现效）；
- **G-4 硬门**＝全程零真网进程操作＝零 taskkill／零杀 pid／零启现网 bat／零重启宿主。

## ④ 灰度判据（票内声明字段·机械比对·不得现场裁量）

- 灰度形式＝**收归即生效、零开关**：刀 A 豁免与刀 B 冻结随换码装载生效，无申报面开关（本票不新增开关、不改 `plugin_declaration.json`）。判据＝施工后验收①（门 history 不转发，upstream 桩计数＝0）与验收②③（冻结恒等＋出包零段结构）机械读数全过。
- 门 history 从宿主真值改为网关簿真值（设计 §五 R-2）为预期内行为变化，**非灰度回滚触发项**；回滚触发项仅验收⑤（写点计数漂移）与验收⑦（自测红）——触发则整票 `git revert` 回滚（无数据迁移、无 schema 变更，门 history 恢复宿主转发、回显恢复读 `self.graph`）。
- 施工席刀 A 形制二选一（A-1／A-2）为票内自由裁量但须回执登记所选与理由；验收以行为钉为准，形制不入判据。

## ⑤ 边界约束

1. **射程闭集**＝仅门 history 收归（`/history` 与 `/history/*`）＋ `Job` 构造冻结；段图构造（`apply_a`／`apply_b`／`apply_cond_*`／`build_t`／`build_dv`／`build_b`）零触，宿主 history 本体仍存段图（本刀只闭合上游可见面）；
2. **`self.graph` 执行面保留**：段腿与 `h_queue` 继续读 `self.graph`，不改挂冻结字段（构造时深恒等，改挂收益为零）；
3. **WS 桥与 cid 同值律白纸**：`_bridge_event` 抑制闭集（:4306-4312）与 `_bridge_cid`／`_submit_cid`（:4284-4305）零 diff，`client_id` 保持 `facade-bridge-<host>`，禁改名；
4. **`_size_semantics_apply` 注入零触**：既有语义腿，非分段结构；冻结点在注入之后，回执如实登记 qwen-merged 位形制图回显非提交时原图字节恒等的例外（设计 §五 R-1）；
5. **门转发其余面零触**：`/prompt`、`/queue`、`/view`、`/object_info`、`/system_stats`、`/free`、`/interrupt` 仍经 `_door_forward` 转发；`_DOOR_NATIVE` 闭集字面零动；
6. **缓存与申报面零触**：缓存写入面（`9011` 叠注、`reflatent_cache_store`／`ditout_cache_store` 扣押腿）保留只写不读；`plugin_declaration.json` 零动；
7. **写域闭集**：`gateway/plugins/comfy_split/comfy_gateway.py`、`tests/selftest_comfy_split_parity.py`、`tests/selftest_termdom_rename.py`（`tests/selftest_extenum_passthru.py` 仅复核通过性，零动优先）；写域外零文件；
8. **零现网操作**：G-4 硬门全程在岗，换码装载走四段部署另闸，本票施工不现效；
9. **前置件只读承继**：前置设计／票零改动；施工中现读发现行号锚点漂移须停手上报，禁自行改写锚点。

## 租约段（票内·经架构签注由 B2 lease-issuer 实例化·本 draft 未实例化）

- 票 ID：`TK-MAINT-HISTORY-ORIGINAL-GRAPH-20261223-1`
- 路径集（glob）：`gateway/plugins/comfy_split/comfy_gateway.py`、`tests/selftest_comfy_split_parity.py`、`tests/selftest_termdom_rename.py`
- 席位 ID：工程师席（施工）／QA 席（验收）——租约实例化时由主理人排程
- 哈希：实例化时由 lease-issuer 计算（本 draft 未实例化）

## 状态机与串行闸注

- 维护票轻量工作分支：节点 1–3 合并为轻签点（产品＋架构合签），节点 4–6 全保；串行执行纪律＝一票活跃，本票施工与验收在位期间不并行其他写票。
- ANCHOR `025f4ce` 与施工时 HEAD 不一致时，工程师席须先复核 §② 行号锚点（行号以施工时现读为准，漂移即停手上报）。
- 前置票 `TK-MAINT-LATENTCACHE-INJECTOR-REMOVAL-20261223-1` 的施工时序与本票互不依赖（写面仅 `comfy_gateway.py`／`cond_split.py` 重叠——`cond_split.py` 本票零动；`comfy_gateway.py` 两票改动区段不重叠：前票改命中路／ditout 旁路／H3 空 latent 段，本票改 `Job.__init__`／`history_entry`／门中间件）。若两票并行施工，`comfy_gateway.py` 冲突由主理人串行排程兜底。

## 候裁单列（零枚·呈裁不自拍）

- 无。刀 A 形制二选一（A-1／A-2）为票内自由裁量（验收以行为钉为准）；冻结点在构造内（注入之后）为架构席裁定并给出理由（设计 §1.4 定谳四末尾）。

## 风险登记入票

- R-1 `_size_semantics_apply` 注入使回显非「提交时原图」字节恒等（qwen-merged 位形制图多一个 `switch: true`）＝既有语义腿非分段结构，本票不摘，验收钉③分格登记；
- R-2 门 history 收归后门客户端读网关簿真值（未受理／在途任务返 `{}`），宿主段 history 不再可见＝裁定兑现的直接后果，回执登记；
- R-3 `Job` 构造 deepcopy 成本（每任务一图份内存）＝JSON 结构量级可忽略，零上限保护需求；
- R-4 刀 A 形制误伤门转发其余面＝验收①行为钉覆盖 history 与其余面；`_door_path_hit` 调用点仅 :6244 一处，影响面可穷举；
- R-5 冻结字段未来被段腿误写＝验收⑤写点计数钉机械守卫；本刀段腿零改挂。
