# QA 独立验收 — TK-MAINT-LEDGER-OVERFLOW-PROMPT-20261231

LEDGER-OVERFLOW-PROMPT-QA: PASS

## 验收范围与方法

只读验收：未改任何文件、未提交、未重启服务。现读工作树状态、两份 diff
逐行核查、新册全文读查、两册独立实跑取读数（`.venv\Scripts\python.exe`，
仓库根目录运行），不采信工程回执读数。

## 逐项证据

### 1. 工作树状态

- `git log --oneline -3`：HEAD `0106b0f`（struct(g9-split)…），与派单预期一致。
- `git diff --stat`：仅 `gateway/collector_proxy.py`（+45）、`tests/selftest_proxy.py`
  （3 处行改）两枚已跟踪文件在途；新增未跟踪件为本票两枚：
  `tests/selftest_overflow_prompt.py`、`.collab/returns/TK-MAINT-LEDGER-OVERFLOW-PROMPT-20261231.md`。
- `.collab/` 下其余 `??` 件为历史未跟踪件，非本票产物（本票四件已列全）。
- `config.json` 无改动（`git diff --name-only` 仅上列两文件）。

### 2. `gateway/collector_proxy.py` diff（纯增 45 行）

- 新增纯函数 `_overflow_prompt_tokens(data)`（:2232）：None/str/bytes 防御输入；
  `json.loads` 失败或非 dict 或缺 `error`/`message` 一律返回 `None`，不抛；
  命中返回 `int(m.group(1))`，未命中返回 `None`。不触 `_capture_upstream_error` /
  `_overflow_plan` / absorb/synth 逻辑。
- 复用锚点单定义：`grep` `_FIT_RE\s*=` / `_ROOM_RE\s*=` 各恰 1 处定义
  （:2194 `_ROOM_RE`、:2195 `_FIT_RE`）；`_overflow_prompt_tokens` 定义恰 1 处。
- 非 200 直读分支（`else:` @:3226）：在 `_cap_on` 报文捕获门控**之前**独立填
  `rec["prompt"]`，不受 `_cap_on` 门控；仅 `is not None` 时写入。
- HTTPError 分支（@:3289）：取终局字节 `_capture_source` 解析填 `rec["prompt"]`，
  同样不受 `_cap_on` 门控，位于 `_cap_on and _capture_source` 捕获块之后、
  `self._send_fixed` 之前；`_capture_source` 为空时跳过。
- 200 分支未动：`if resp.status == 200:`（@:3192）块内 usage 填 `rec[k]` 逻辑
  逐字节未改；新增填值位于 200 分支之外的 `else` 与 `except HTTPError` 路径。
- 落盘前 `rec.setdefault(k, 0)`（@:3309-3310）保持：未命中时 `prompt` 仍补 0
  （原行为），命中时已填真实值不被覆盖——与修复意图一致。

### 3. `tests/selftest_proxy.py` diff（仅 3 行订正）

- RESP-LEDGER T3：文案 `zero tokens` → `overflow prompt recorded`；
  断言 `prompt == 0` → `prompt == OVF_N`；`gen == 0` 未动。
- INTK-0080 C：断言 `prompt == 0` → `prompt == OVF_N`；`gen == 0` 未动。
- `OVF_N = 200000` 定义于 :186（派单口径一致）。

### 4. 两册独立实跑读数（QA 亲跑）

- `tests/selftest_overflow_prompt.py`：**10 passed, 0 failed**，exit 0。
  逐格：ROOM bytes/str → 489630、FIT → 489694、非 JSON → None、缺 `error` → None、
  无关文案 → None、None 输入 → None、三个单定义静态钉（`_ROOM_RE` / `_FIT_RE` /
  `_overflow_prompt_tokens` 各恰 1 次）全 PASS。
- `tests/selftest_proxy.py`：**136/136 PASS**，exit 0（含订正后的
  RESP-LEDGER T3 与 INTK-0080 C 两格）。

### 5. 新册覆盖抽查

- 新册只测纯函数：直接 `import collector_proxy` 调用 `_overflow_prompt_tokens`，
  无服务、无网络、无文件 IO（除静态钉读源码文本）；与派单覆盖清单逐项对齐。
- 静态钉以 `src.count(... == 1)` 形制钉死锚点单定义，防重复定义回归。

### 6. 红线核查

- 回执件与新册全文 grep 凭据明文模式（`sk-…` / `api_key` 赋值）零命中。
- `config.json` 无改动；无服务重启动作（本席未执行任何重启/提交操作）。

## 结论

施工符合票面意图：非 200 两路径以纯函数复用既有单定义锚点填真实超窗输入量，
不改 200 分支、不受报文捕获门控、不吞异常；两册独立实跑全绿。

LEDGER-OVERFLOW-PROMPT-QA: PASS
