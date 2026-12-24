# 回流件：TK-MAINT-HISTORY-ORIGINAL-GRAPH-20261223-1 history 回显原始图（第二刀）

- 席位：工程师席 `history-orig-eng`（一票一新鲜实例）
- 回流类型：完成
- 票：`.collab/tickets/TK-MAINT-HISTORY-ORIGINAL-GRAPH-20261223-1-history-original-graph.md`
- 设计：`.collab/architect/设计-history回显原始图-第二刀-20261223.md` + `.collab/architect/设计-三刀任务链-20261224.md` §2.2/§五
- 提交状态：**未 commit**（候主理人验 diff 后派 QA，再提交入链）。全程零现网进程操作（无 taskkill／启停／重启宿主／改 data 与 config）。

## 一、ANCHOR 复核读数

- 票面 ANCHOR `025f4ce`；施工时 HEAD `8ae4ab5`（第一刀 A/B/D/F 入链）。
- `git show 8ae4ab5 --stat`：`comfy_gateway.py` 169 行变动，hunk 仅 4 枚，全部落 `run_generic_ab`（2017-2129 区间）与 `run_generic_tsplit`（3385-3430 区间）。
- `git show 8ae4ab5 -- comfy_gateway.py | grep -c 'history_entry\|_door\|h_history\|self\.graph\|class Job\|graph_frozen\|_DOOR_NATIVE\|_door_forward\|door_routing'` = **0**。
- 本票写面锚点现读（施工后行号）：`Job.__init__` :318、`history_entry` :358、`_DOOR_NATIVE` :6021、`_door_path_hit` :6068、`_door_forward` :6077、`door_routing_middleware` :6135、`h_history` :4451、路由注册 :6674-6675。**第一刀 diff 对本票写面零触**，解锁条件满足。
- `git status --porcelain -- gateway tests` 施工前干净。

## 二、施工内容（刀 A / 刀 B，按设计 §三）

刀 A 形制选择：**A-2**（推荐形制）。`_door_path_hit`／`_DOOR_NATIVE`／`_door_forward`／`_door_ws_bridge` 语义零动，豁免写在中间件层。

- `import copy`（:45）。
- 新增纯函数 `_is_history_face(path)`（:6072）：`path == "/history" or path.startswith("/history/")`。
- `door_routing_middleware` 转发守卫加 `and not _is_history_face(path)`（:6158）；命中 history 面时在 `d is not None` 块内直调 `h_history(request)`（:6164-6170）。裸 `/history`（无别名前缀）未注册路由，按剥前缀后 path 注入 `request.match_info["pid"]` 再调；带 `/comfy` 前缀时路由册已匹配 `pid`，零动。
- 刀 B：`Job.__init__` 在 `self.graph = graph`（:322）后增 `self.graph_frozen = copy.deepcopy(graph)`（:327）；`history_entry` 改读 `self.graph_frozen`（:362）。`self.graph` 赋值与全部读点零动。

## 三、验收读数

| 验收钉 | 读数 |
|---|---|
| ① 门 history 不转发 | parity P5 行为钉：`_DOORS` 注入 upstream 桩（`request` 抛 AssertionError），中间件 `GET /history` 返已 close 任务条目（`prompt[1]=="gateway"`）、`GET /history/unknown-pid-xyz` 返 `{"unknown_prompt_id": ...}`、`/comfy/history/<pid>` 同形，桩 `hits` 计数＝0 → PASS。`_DOOR_NATIVE` 字面钉零动 PASS；`_door_forward` 本体无 history 字面 PASS |
| ② 冻结隔离 | parity P5 行为夹具：构造后深突变 `job.graph`（改 seed、增节点 `3`、塞 `facade_` 键），`history_entry()["prompt"][2]` 与构造时图 `json.dumps(sort_keys=True)` 逐字节恒等；`job.graph_frozen is not job.graph` → PASS |
| ③ 分段任务出包零段结构 | 同夹具出包 `json.dumps(entry)` 中 `"9011"`／`"9012"`／`"9005"`／`"9101"`／`"9102"` 计数＝0、`facade_` 计数＝0 → PASS（冻结图与提交图恒等，非 qwen-merged 位形制夹具） |
| ④ history_entry 键面零变 | `selftest_extenum_passthru.py` **32 passed, 0 failed**（F5a/F6/F6c 全绿，零动）；`selftest_termdom_rename.py` **233 passed, 0 failed**（T9e 字面钉随动 `self.graph` → `self.graph_frozen`） |
| ⑤ 零写回直证 | `\.graph\s*=` 计数＝1（仅 :322）；`self.graph_frozen = ` 计数＝1（仅 :327）；`git diff split_rules.py / cond_split.py / split_graphs.py` 各 0 行 |
| ⑥ WS 桥与 cid 同值律零触 | `selftest_bridgecid_gateface.py` **11 passed, 0 failed**；diff 审读：`_bridge_cid`／`_submit_cid`／`_BRIDGE_SUPPRESS_TYPES`／`_bridge_event` 区段零行 |
| ⑦ 自测全绿 | `selftest_comfy_split_parity.py` **73 passed, 0 failed**（含新增 P5 十钉）；`selftest_termdom_rename.py` **233 passed, 0 failed**；`selftest_bridgecid_gateface.py` **11 passed, 0 failed**；`selftest_extenum_passthru.py` **32 passed, 0 failed**。解释器 `C:/ProgramData/anaconda3/python.exe`（`COMFY_SPLIT_PY` 覆写） |
| D-7 / G-4 | 零现网操作：未杀／启／重启任何进程，未改 `data/`、`config.json`、现网缓存。换码装载走四段部署另闸，本票只落声明不现效 |

## 四、parity 钉滚更

- `cg`（`comfy_gateway.py`）一枚：`2c6bb21d270190b049223cea556f203eaadc3d6c` → `63135e777de6655fbfd05f67c1fc4a283dab0f49`（首滚）→ `343793390364b0a37a8470038bb1e01ec6d4966f`（history 臂收进 `d is not None` 块内守卫修正）。现值现算 `git hash-object`（LF 归一口径）对拍一致。
- 其余 PINNED 钉零动。parity 册新增 `p5_history_original_pins()`（文本级计数＋两枚子进程行为夹具），`main()` 挂接。
- `tests/selftest_termdom_rename.py` 仅 T9e 一处字面随动（旧→新对注）。

## 五、施工中发现并修正的缺陷

1. 中间件 history 臂初版落在 `if d is not None:` 块外，`_runtime_fixed_async`（`make_mocked_request`，URL 无 host → `_door_hit` 返 None）时 `path` 未定义 → NameError → termdom 全册 502。基线 stash 对照：HEAD 版 233/0，本版 194/39。已收进块内复跑 233/0。parity P5 夹具 `_door_path_face` 桩最初绕过别名前缀剥离，改走 `_strip_alias_prefix` 后绿（夹具侧问题，非生产码）。

## 六、观察项（不扩面）

- 施工期间 `gateway/plugins/comfy_split/plugin_declaration.json` 出现他席（PLUGCARD）未提交格式化漂移（169 行），非本票写域，已 `git checkout` 恢复 HEAD，未触其内容。
- R-1（设计 §五）：冻结点在构造内（`_size_semantics_apply` 之后），qwen-merged 位形制图回显仍含构造前注入的 `switch: true`，与现役回显语义零变；摘除注入另票。
- R-2：门 history 从宿主真值改为网关簿真值，未受理／在途任务门 history 返 `{}`，为裁定兑现的预期内行为变化。
- `h_queue`（:4471）继续读 `j.graph`，按票 §⑤-6 零触，潜在面另票。

## 七、diff --stat

```
 gateway/plugins/comfy_split/comfy_gateway.py |  26 +++++-
 tests/selftest_comfy_split_parity.py         | 132 ++++++++++++++++++++++++++-
 tests/selftest_termdom_rename.py             |   2 +-
 3 files changed, 156 insertions(+), 4 deletions(-)
```

写域闭集三文件；`split_rules.py`／`cond_split.py`／`split_graphs.py`／`plugin_declaration.json`／`docs/`／申报面零动。
