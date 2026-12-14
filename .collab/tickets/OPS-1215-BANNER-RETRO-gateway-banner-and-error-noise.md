# OPS-1215-BANNER-RETRO — 网关横幅自报＋断连噪音压制＋door_roster() 补立票面

- 席位＝架构席（补立·2026-12-15）＝对已入场生产改动追认票面
- 覆盖笔＝b0e2879（网关日志面归位：横幅自报整合网关形态＋客户端断连噪音
  压制＋gate_registry 新增 door_roster()＋gateway_profile.json 运行工件归位）
- 性质＝主理人亲笔已入场改动补立；票面署名＝架构席，供工程席对位复审＋QA 验收。

## ① 病灶

- 横幅旧值 `[proxy] 0.0.0.0:8080 -> 8787` 误导＝8080 已是整合网关（native
  路 + 注册门路），旧文案只显 native→upstream＝门路对用户不可见。
- 客户端中途断连（探活腿/浏览器预连/取消请求 RST）＝stdlib socketserver
  `handle_error` 打整段 traceback＝用户点名"淹掉有效日志"。
- 顺带自纠：gateway_profile.json 运行工件误落插件闭集目录（被 P0 闭集钉咬出）
  →移入 data/comfy-split-leg/，config GATEWAY_PROFILE 随滚。

## ② 修法（b0e2879 现势·现读直证）

- `gate_registry.door_roster()`（:555-562）＝门表现势只读快照
  `{gate_key:{target,prefixes,open}}`，永不 raise（坏形＝空册）。
- `collector_proxy.py:2667` 横幅改 `unified gateway on <listen> native ->
  <upstream> | gate <键> [前缀册≤4…]  records in <out>`；调用序直证＝
  `bootstrap_hooks()`（:2597，内含 bootstrap_gates 注册门）先于横幅（:2667）
  ＝横幅打印时门表已开册＝roster 非空成立。
- `_Server.handle_error`（:2630 起）＝ConnectionReset/BrokenPipe/
  ConnectionAborted 一行归因＋同型 60s 节流（`_rst_noise_at` 类字典）；
  其余异常走 `super().handle_error`（真缺陷不灭声）。
- parity/consume 两册 P1 钉对位滚（serve-socket 文案 13f675d＋plugin_declaration
  2b5b441 当时漏滚补正）。

## ③ 设计判定（架构席认可为主，附一提请）

- 横幅自报＝纯只读消费 door_roster，零行为面；调用序（注册先于横幅）直证
  成立＝认可。
- 断连噪音压制＝只压三类连接断连、保留其余 traceback＝"真缺陷不灭声"边界
  清晰＝认可。
- **提请 B-1（节流字典跨线程白纸）**：`_rst_noise_at` 是 `_Server` 类属性
  dict，ThreadingHTTPServer 多线程并发 `handle_error` 同写该 dict。CPython
  下 dict 单操作 GIL 原子＝本用途（best-effort 节流、丢一帧无副作用）安全，
  但须在码旁白纸"跨线程共享＝仅节流用途＝容忍丢帧"，免后被误改成读-改-写
  复合。低风险，随下一 collector 票补注即可（不立项独立刀）。

## ④ 验收格

- G-Ba1 横幅形态：起内核（有注册门）＝横幅含 `unified gateway on`＋
  `native ->`＋至少一枚 `gate <键>` 段；无门 config＝横幅 native 段仍在、
  无 gate 段（roster 空＝不报错）。
- G-Ba2 噪音压制：制造客户端断连（连后即断夹具）＝命中一行归因、同型 60s
  内不重复；制造非断连异常（如 handler 内 raise ValueError）＝traceback 仍打。
- G-Ba3 door_roster 永不 raise：坏形 _DOORS（注入缺键实体）＝返回空册、
  不抛（selftest_gate_registry 加臂或现读直证）。
- G-Ba4 回归：selftest_comfy_split_parity 51／consume_legs 12／gate_registry
  8／obs_container 22／watchdog 63 全 exit 0（现跑基线）。
