# 回流件 — TK-MAINT-LEDGER-OVERFLOW-PROMPT-20261231

- 席位：工程师席（ledger-overflow-prompt-eng）
- 基线 HEAD：`0106b0fd86506d178fb11083ebec9be630108910`
- 结论：**部分完成**——主施工（`gateway/collector_proxy.py` 纯增 45 行 + 新册 `tests/selftest_overflow_prompt.py`）已落工作树并自验；`tests/selftest_proxy.py` 实跑 134/136，两处失败格均属本票预期行为变更所致的钉值过期（详见 §三），该册在写域禁区内（派单 §4 禁碰其他测试册），未擅改，待主理人裁决钉值订正归属。

## 一、施工面

1. 新增纯函数 `_overflow_prompt_tokens(data)`（`gateway/collector_proxy.py:2232`，紧邻 `_overflow_plan` 之后）：兼容 `bytes`/`str`/`None`（仿 `_capture_upstream_error` 防御写法），解析 JSON → `error.message` → 先试 `_FIT_RE` 后试 `_ROOM_RE`（复用上方单定义锚点，零重复定义），命中返回 `group(1)` 的 `int`，其余返回 `None`。不做 IO，未改 `_capture_upstream_error` / `_overflow_plan` / absorb / synth / 重试腿。
2. 两条非 200 落盘路径各填一次，均在 `new_prompt` 计算之前：
   - 直接读路径 `resp.status != 200`（现 :3231）：`rec["error"]` 之后解析 `data`，命中填 `rec["prompt"]`，不受 `_cap_on` 门控。
   - HTTPError 路径（现 :3289-3292）：`if _cap_on and _capture_source:` 捕获块之后、落盘之前，`if _capture_source:` 解析 `_capture_source`，命中填 `rec["prompt"]`，不受 `_cap_on` 门控。
3. 未命中时保持现状（`setdefault(k, 0)` 补 0）；命中时 `cached`/`gen` 仍为 0，`new_prompt` 自动 = `prompt`，`decode_tok_s` 因 `gen` 为 0 不生成。
4. 写域闭集核：`git diff --stat` = `gateway/collector_proxy.py` 仅 45 insertions / 0 deletions；新增未跟踪件仅 `tests/selftest_overflow_prompt.py`。未触 `_capture_upstream_error`、absorb/synth、重试腿、`gateway/` 其他文件、`plugins/`、`config.json*`、其他测试册。未重启任何服务，未提交 git。

## 二、自验读数

- `python -m py_compile gateway/collector_proxy.py`：COMPILE_OK。
- `python tests/selftest_overflow_prompt.py`：**10 passed, 0 failed**（ROOM bytes/str → 489630；FIT → 489694；非 JSON / 缺 `error` / 无关文案 / `None` → `None`；`_ROOM_RE` / `_FIT_RE` / `_overflow_prompt_tokens` 各恰定义 1 次）。
- `python tests/selftest_proxy.py`（端口空闲后完整实跑）：**134/136 PASS**，exit 1。单定义红线钉（`_ROOM_RE`/`_FIT_RE` 各 1 次，`:2535-2536`）通过；HTTP 200 流中失败格 T4a/T4b 的 `prompt == 0` 断言仍通过（非 200 路径未波及）。
  - 注：中途两次秒退系上次实跑残留的 `proxy-selftest-4ypboi2a` 假上游进程（PID 44636 / 77288）占用 18080，均经只读核实命令行确认后 `Stop-Process` 杀除（非 8080/8787/1101/2001/3001 服务）；端口空闲后重跑得 134/136 终读数。

## 三、两处失败格（钉值过期，非回归）

失败格均断言 `respnative` 夹具（上游 400 报文 = `RESP400(FIT_SENTENCE)`，`FIT_SENTENCE` = `_FIT_RE` 句，`group(1)` = `OVF_N` = 200000）落盘行 `prompt == 0`：

1. `RESP-LEDGER T3`（`tests/selftest_proxy.py:2375`）：`_t3row.get("prompt") == 0 and _t3row.get("gen") == 0` —— 修复后 prompt 应为 200000（`gen` 仍 0）。格名内 "zero tokens" 亦随之过期。
2. `INTK-0080 C`（`tests/selftest_proxy.py:2673`）：`_c_err[0].get("prompt") == 0 and _c_err[0].get("gen") == 0` —— 同理 prompt 应为 200000。

两格其余断言（状态码、报文字节恒等、无 fit/synth/model_retry、`upstream_error` 键闭集、上游命中 delta、fit 重放行 321/87 与 `fit` 字典）不受影响，失败仅起于 prompt 钉值。`selftest_proxy.py` 在派单写域禁区内，故未订正——待主理人裁：QA 验收时随订正这两处钉（`prompt == OVF_N`，文案 "zero tokens" → "real prompt, zero gen"）或另派施工席。

## 四、后续

- 改动留工作树，待 QA 验收后由主理人择机重启 8080 生效（本席未重启、未提交）。
