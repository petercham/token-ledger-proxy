# QA 验收签：TK-MAINT-HISTORY-ORIGINAL-GRAPH-20261223-1（history 回显原始图·第二刀）

- 席位：QA 席 `history-orig-qa`（独立验收，不自写自判——判词由签字席落账，本件为 QA 独立复验结论面）
- 验收对象：工作区未提交 diff（基线 HEAD `8ae4ab5`，未 commit，零现网进程操作）
- 判据权威源：`.collab/architect/设计-history回显原始图-第二刀-20261223.md`（§四 9 条验收钉）＋ `.collab/tickets/TK-MAINT-HISTORY-ORIGINAL-GRAPH-20261223-1-history-original-graph.md`（③ 验收①–⑦）＋ `.collab/returns/engineer/RTN-TK-MAINT-HISTORY-ORIGINAL-GRAPH-20261223-1-v1.md`
- 复跑解释器：`C:/Work/ComfyUI-cu130/python/python.exe`（`COMFY_SPLIT_PY` 默认值，与 parity P3 读数一致；系统 python 缺 aiohttp，termdom/bridgecid/extenum 须用此解释器——回流件申报 anaconda3 解释器亦同源口径，读数以 QA 独立复跑为准）

## 结论

**通过**。逐条判定表见下；无红项。开关反转票解锁。

## 一、逐条判定表

| # | 判据 | 判定 | QA 独立证据 |
|---|---|---|---|
| ① | 门 history 不转发（验收①） | **通过** | diff：`_door_path_hit`／`_DOOR_NATIVE`／`_door_forward`／`_door_ws_bridge` 零改动行；新增 `_is_history_face`（:6072）；中间件 :6158 转发守卫加 `and not _is_history_face(path)`；:6164 history 臂在 `if d is not None:`（:6144）块内直调 `h_history`。行为钉 parity P5 双夹具实跑通过（`P5_DOOR_OK`：`GET /history` 返已 close 条目 `prompt[1]=="gateway"`、`GET /history/unknown-pid-xyz` 返 `{"unknown_prompt_id": …}`、`/comfy/history/<pid>` 同形，upstream 桩 `hits`＝0） |
| ② | 冻结隔离（验收②） | **通过** | `Job.__init__` :327 `self.graph_frozen = copy.deepcopy(graph)`（`import copy` :45）；`history_entry` :362 改读 `self.graph_frozen`；两构造点（:989、:4439）均经唯一 `Job` 类覆盖。行为夹具 `P5_FROZEN_OK`：深突变 `job.graph`（改 seed、增节点 `3`、塞 `facade_` 键）后 `history_entry()["prompt"][2]` 与构造时图逐字节恒等，`graph_frozen is not graph`。冻结点相对 `_size_semantics_apply`（两路 :971/:4418）在 `Job(...)`（:989/:4439）之前 → 构造内冻结在注入之后，与现役回显语义一致（设计 §1.4 定谳四裁定） |
| ③ | 分段任务出包零段结构（验收③） | **通过** | 同一行为夹具出包 `json.dumps(entry)` 中 `"9011"`／`"9012"`／`"9005"`／`"9101"`／`"9102"` 计数＝0、`facade_` 计数＝0；冻结图与提交图逐字节恒等（非 qwen-merged 位形制夹具）。`h_history` 函数体零改动（diff 无 `h_history` 删除行） |
| ④ | history_entry 键面零变（验收④） | **通过** | extenum 独立复跑 **32 passed, 0 failed**（exit 0，F5a/F6/F6c 全绿）；termdom 独立复跑 **233 passed, 0 failed**（exit 0，T9e 字面钉随动 `self.graph`→`self.graph_frozen`，一处改动） |
| ⑤ | 零写回直证（验收⑤） | **通过** | `grep -n '\.graph\s*='` 计数＝1（仅 :322）；`graph_frozen` 赋值计数＝1（仅 :327）；`_is_history_face` 定义恰 1 处（:6072）；`git diff` 对 `split_rules.py`／`cond_split.py`／`split_graphs.py` 各 0 行；`git diff --name-only` 仅三文件（`comfy_gateway.py`、`tests/selftest_comfy_split_parity.py`、`tests/selftest_termdom_rename.py`） |
| ⑥ | WS 桥与 cid 同值律零触（验收⑥） | **通过** | diff 5 个 hunk 全部落：import、 `Job.__init__`、`history_entry` 一行、`_is_history_face` 新增、中间件守卫＋history 臂；`_bridge_cid`／`_submit_cid`／`_BRIDGE_SUPPRESS_TYPES`／`_bridge_event` 区段零行。bridgecid 独立复跑 **11 passed, 0 failed**（exit 0） |
| ⑦ | 自测全绿（验收⑦） | **通过** | parity **73 passed, 0 failed**（exit 0，含 P5 十钉：8 文本级 `rec("P5…")`＋2 行为夹具）；termdom **233 passed, 0 failed**；bridgecid **11 passed, 0 failed**；extenum **32 passed, 0 failed** |
| ANCHOR | 第一刀未触本票写面 | **通过** | `git show 8ae4ab5 --stat`：`comfy_gateway.py` 4 个 hunk 全部落 `run_generic_ab`（2017–2129）与 `run_generic_tsplit`（3385–3430）；写面关键词 grep 计数＝0。工作区 diff 全部 hunk 与回流件 §二逐一对应，零溢出文件 |
| cg 钉 | PINNED 滚更对拍、只滚一枚 | **通过** | 现算：parity 双态口径下 `h_raw`（CRLF 原始字节）＝ `343793390364b0a37a8470038bb1e01ec6d4966f` 与 PINNED 精确一致；`git hash-object` 归一态 `82b255a…` 亦为 parity `h_norm` 接受分支。P1 其余 16 枚钉全部 PASS——只滚 `comfy_gateway.py` 一枚，旧→新链 `2c6bb21d…→63135e77…→34379339…` 与回流件一致 |

## 二、观察项（非红项）

1. **中间件 :6165 恒真条件**：`path != _ALIAS_PREFIX + "/history" and not path.startswith(_ALIAS_PREFIX + "/history/")`——`path` 已由 `_door_path_face`→`_strip_alias_prefix` 剥 `/comfy` 前缀（:6149、:6050-6054），故该条件恒真。**判定：无害**。pid 注入值由剥离后路径派生（`path[len("/history/"):]`，裸 `/history` → `""`）；对 `/comfy/history/<pid>` 请求，剥离后为 `/history/<pid>`，注入值与路由册本会匹配的 `match_info["pid"]` 相同，幂等覆盖；对裸 `/history` 注入 `""` → `h_history` 走全量应答，与路由册 `/comfy/history` 无 pid 语义一致。无误注入、无漏注入。属冗余防御写法，建议后续清理时简化（可删条件直注），**不构成红项、不阻断**。
2. **history 臂初版块外自修**：回流件申报初版落 `if d is not None:` 块外致 `path` 未定义 → termdom 194/39，自修收进块内后 233/0。现读确认臂在 :6164、块内（:6144 起）；无死条件、无重复注入（`_door_forward` 守卫与 history 臂互斥：`not _is_history_face` 与 `_is_history_face`）。
3. **declaration 漂移恢复**：`git diff --exit-code HEAD -- gateway/plugins/comfy_split/plugin_declaration.json`＝干净，与 HEAD 一致；heal 动作未留残余。
4. **R-1 例外在册**：冻结点在 `_size_semantics_apply` 之后，qwen-merged 位形制图回显仍含构造前注入的 `switch: true`，与现役回显语义零变（设计 §五 R-1）；本刀不摘注入，另票。
5. **R-2 行为变化在册**：门 history 从宿主真值改为网关簿真值，未受理／在途任务门 history 返 `{}`；裁定兑现的预期内变化（设计 §五 R-2）。

## 三、解锁口径

- 本票验收**通过** → 开关反转票解锁（主理人验签后提交入链）。
- D-7 / G-4：QA 验收全程只读＋独立复跑，零杀零启零重启现网进程，未改 `data/`／`config.json`／宿主；换码装载＝四段部署另闸，本票不现效。

## 四、diff 逐 hunk 审查摘要

- `comfy_gateway.py`：`@@ -44,0 +45 @@` `import copy`；`@@ -321,0 +323,5 @@` `Job.__init__` 冻结行＋注释；`@@ -356 +362 @@` `history_entry` 改读 `self.graph_frozen`；`@@ -6065,0 +6072,7 @@` 新增 `_is_history_face`；`@@ -6145 +6158 @@` 转发守卫加豁免；`@@ -6146,0 +6160,9 @@` history 臂（块内直调 `h_history`＋pid 注入）。
- `tests/selftest_comfy_split_parity.py`：PINNED `comfy_gateway.py` 一枚滚更（旧→新链对注）＋新增 `p5_history_original_pins()`（十钉）＋`main()` 挂接。
- `tests/selftest_termdom_rename.py`：T9e 一处字面随动。
