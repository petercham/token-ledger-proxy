# QA 复审：TK-FIX-GATEWAY-8080-ALIAS-400-20261228-1 设计修订 4（必补 1～3 闭合复核）

- 席位：QA 复审席（沈得严 · alias400-qa-reverify4）
- 日期：2026-12-28
- 复审对象（现读全文）：
  - `.collab/architect/设计-8080别名400重试-20261228.md`（379 行，69,630 字节）
  - `.collab/tickets/TK-FIX-GATEWAY-8080-ALIAS-400-20261228-1.md`（127 行，29,757 字节）
  - `.collab/returns/architect/回流件-TK-FIX-GATEWAY-8080-ALIAS-400-20261228-1-设计修订4.md`（36 行，5,257 字节）
  - 必补原文：`.collab/audits/QA复审-TK-FIX-GATEWAY-8080-ALIAS-400-20261228-1-设计修订3.md`（107 行）
- 现读自证：三件字节数与主理人现读一致（69,630 / 29,757 / 5,257）；施工四件 `gateway/collector_proxy.py`、`config.json`、`config.json.example`、`tests/selftest_proxy.py` 工作区 `git status --short` 零改动。
- 性质：只读复审，零文件改动（除本判词件），零进程操作。复审判词归 QA 席出具；设计/票修订权不在本席，不得代改。

---

## 总体判词：通过可施工

修订 4 选 (a) 落位成立，必补 1～3 逐项闭合：重试腿端到端可达性以「None 不入缓存 + 重试判定段强制重取」钉死、入口读数与重试判定读数分开、「同一缓存读数」表述仅存于废止语境；`_canonical_from_models` 脏 `id` 单一 fail-closed 规则在 §二-3 与 §四-0-4 双处一致且 T11/T12 断言在位；FakeUpstream `models-*` 臂切换机制钉死、五臂载荷 + `models-bad-id` 在位。防重开面（§四-0 主修复形制、TTL 30s、谓词 canonical 入参、记账、兜底重试降格、§六报文捕获、双 400 回样取首、absorb 互斥、写域、L1 清单）逐项核实未动。无必补项，可派施工席。观察项 2 项（O-1、O-2），不阻塞施工。

---

## 必补 1（选 (a)：None 不入缓存 + 重试强制重取）—— 通过

- **签名与缓存纪律**：设计 §二-3 :96 钉死 `_engine_models_snapshot(c, force_refresh=False)`——缓存只存成功 canonical 字符串，取数结果为 `None` 时不写缓存（不更新缓存值与时间戳）；`force_refresh=True` 旁路 TTL 至多一次，仅兜底重试判定段调用。§四-0-4 :160 与之逐句一致（None 不入缓存 + `force_refresh` 旁路 TTL 强制重取一次、结果为 `None` 同样不入缓存）。
- **唯一可达构造钉死**：§四-0-5 :163 钉死唯一构造「首发入口取数失败（None 不入缓存）→ 别名逐字节转发 → 首发 400 → 重试判定段 `force_refresh` 强制重取成功 → 谓词 4/5 全真 → 重试」，并明文「原『同一缓存读数』表述废止：入口改写读数与重试判定读数不是同一缓存读数——重试判定读数取强制重取结果，入口读数取 TTL 缓存读数」。grep 复核：设计与票内「同一缓存读数」仅余 §四-0-5 :163 / 修订 4 记录 :372 与票 §二-2-1 :52 / 修订记录 :123 的废止语境，操作性表述零残留。§四-1 谓词 4 :172 钉死「重试判定段强制重取读数非 `None`、入口改写读数不用于本谓词判定」；状态机 S1 :183 钉死「fit 未命中 → `force_refresh=True` 强制重取一次（旁路 TTL，至多一次）」；§二-3 :105 调用方取数纪律同步。§二-3 :105 亦钉死 `req_obj` 非 dict 时调用方传 `req_model=None`（O-3 顺手闭合）。
- **T1/T2 构造**：设计 §七-2 T1 :274 / T2 :275 改为 `MODELS_SEQUENCE = ["models-fail", "models-single"]`，明文撤回 `stream` / 路径旧构造建议（`stream` 不在谓词集、路径须为 `/v1/chat/completions` 才能进重试腿）。T1 断言含 `MODELS_HITS` delta == 2、第二次请求体 `model` == canonical、其余键逐字一致（含 `stream_options.include_usage`）、`model_retry.result == "ok"`、哨兵值 `"fake-model"` 响应覆盖回归；T2 含回样 400-A、`upstream_error` == 400-B、`model_retry.result == 400`、重试终局读第二个 `e.read()` 禁复用 `first_body`。票 §三-1 :78 / §三-2 :79 与之逐条同步。
- **时延面钉死**：§四-0-4 :160 钉死首取 / 过期重取 / 强制重取各同步等待至多 2s（`_engine_fetch` timeout 2 先例）、强制重取至多一次；§四-0-5 :163 与修订 4 记录 :377 钉死强制重取只在首发 400 之后、不进 200 快路径、fail-soft 不改回样。选 (a) 理由与放弃 (b) 理由写清（§四-0-5 :163、:377：(b) 退化为谓词单测丢失真实时序端到端回归面）。
- **票同步**：§二-1-6 :48（签名 + None 不入缓存 + `force_refresh` 仅重试判定段）、§二-2-1 :52（可达性钉死、废止同一缓存读数）、§三-1 :78、§三-2 :79 均已同步。

## 必补 2（`_canonical_from_models` 单一 fail-closed 规则）—— 通过

- §二-3 :97-102 与 §四-0-4 :159 双处规则一致：`body_text` 为 `None` / 非 JSON / 顶层非 dict / `data` 缺位或非 list → `None`；逐行须 dict 且 `status` 为 dict 且 `status.get("value") == "loaded"` 才计 loaded，非 loaded 行（含 `status` 脏值）不计、不影响结果；**任一 loaded 行 `id` 缺位 / 非字符串 / 空串 → 整体 `None`**（禁跳过脏行取其余有效行）；loaded 行 0 或 ≥2 → `None`。此前 §二-3 行过滤 vs §四-0-4 整体 None 的自相矛盾已消除。
- T11 :284 纯函数脏 `id` 断言在位：`body_text` 为 `None` → `None`、`data` 缺位 → `None`、一枚有效 loaded + 一枚 `id` 缺位 loaded → 整体 `None`、一枚 loaded `id` 空串 / 非字符串 → `None`。T12 :285 `models-bad-id` 臂在位（loaded 行 `id` 缺位）。票 §二-1-6 :48、§三-6 :83 同步。

## 必补 3（FakeUpstream `models-*` 臂切换机制）—— 通过

- §七-1 :263-268 钉死：模块级 `MODELS_MODE`（默认 `None`）/ `MODELS_SEQUENCE`（默认 `[]`）/ `MODELS_HITS`（默认 `[]`）；`do_GET` 先判 `urlparse(self.path).path == "/v1/models"`（通用 `case=` 分支之前）；序列非空时每次 `pop(0)`、耗尽回落 `MODELS_MODE`、未设回落现行扁平 `{"models":["fake-model"]}` 零回归；发 POST 前设状态、发后 `_reset_models_state()` 复位三变量；`MODELS_HITS` delta 切片口径（`GET_THRU_HITS` :2432 先例）；TTL 缓存断言专用 proxy 子进程（沿 absorb 臂 :2041-2085 重启先例）；`MODELS_HITS` 独立于 `GET_THRU_HITS`，取数腿断言只读 delta 切片。
- 五臂载荷钉死（:265）：`models-single`（单 loaded）/ `models-zero`（零 loaded，含占位行）/ `models-multi`（两行 loaded）/ `models-fail`（401）/ `models-garbage`（`data` 缺位扁平形制，与必补 2 `data` 缺位臂对位）+ `models-bad-id`（一行 loaded 但 `id` 缺位）。票 §三-6 :83 FakeUpstream 切换机制钉死段与设计一致。

## 防重开核查 —— 全部未动

- §四-0 入口改写主修复形制（:145-154）、TTL 30s（:160、票 :48）、谓词 canonical 入参（:104-105、票 §二-2-6）、记账三面合取（:154）、兜底重试降格（§四-1～4.7）、§六报文捕获（:232-253）、双 400 回样取首（§四-4 :199-207）、absorb 互斥（§五 :223-228）、写域（票 §二 :37）均与修订 3 核实落位一致。
- L1 清单维持修订 3 更新不变：设计 §八 U-5 :306、票 §三-7 :84、回流件 §④ :31-35 三处一致——`alias400_retry` 缺省 true、`upstream_error_capture` 缺省 true / `upstream_error_max_bytes` 512、双 400 回样取首；退役两键填值项取消；TTL 30s 执行层自决不列 L1。
- 观察项 O-1～O-6 顺手闭合核实：§七-3 第 5 条 :294 双声明 grep 钉（O-1）、时延面并入 §四-0-4 :160（O-2）、`req_model=None` 钉入 §二-3 :105（O-3）、delta 切片钉入 §七-1 :266-268（O-6）均在位。

---

## 观察项（不阻塞施工，施工席回流件登记即可）

- **O-1**：票 §一-2 :13 背景句「兜底重试腿…与改写腿共用同一取数腿读数」与修订 4「入口读数（TTL 缓存）与重试判定读数（强制重取）分开」纪律措辞有轻微张力。操作性约束以票 §二-2-1 :52 与设计 §四-0-5 为准，两处已钉死分读数；建议施工席回流件登记以 §二-2-1 为准，或架构席后续小修背景句措辞。本席不代改。
- **O-2**：回流件 §① :12 称设计件「69,637 B」，现读为 69,630 字节（差 7 字节）。不影响正文落位；施工席以现读字节数为准。

---

## 复审结论

总体：**通过可施工**。必补 1～3 全部闭合，无必补项；防重开面与 L1 清单维持修订 3 核实落位。施工席可按修订 4 设计与票施工；验收席后续独立验收时以本判词必补 1～3 落位锚点（设计 §二-3 :96/:105、§四-0-4 :159-160、§四-0-5 :163、§四-1 :172、状态机 :183、§七-1 :263-268、§七-2 T1/T2/T11/T12；票 §二-1-6 :48、§二-2-1 :52、§三-1 :78、§三-2 :79、§三-6 :83）逐条复核实现。

复审席不代改设计或票；判词归 QA 席出具，施工判词与验收结论归后续签字席。
