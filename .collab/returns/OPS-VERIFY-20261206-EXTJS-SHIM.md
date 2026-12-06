# OPS-VERIFY-20261206-EXTJS-SHIM 核实件 · monitor/ext.js shim 是否仍在岗被消费（只读核实）

- 日期：2026-12-06 · 席位：架构（只读核实，零写入业务面）
- 对象：产品件 P-7（`.collab/drafts/PRD-ANALYSIS-20261206-MONITOR-UI.md` :105-110 与 §④「需一次性运维核对」组；未验证券行「在岗官方页注入行是否已移除」）
- 核实手段：代码读面＋在岗 HTTP 只读探询＋logs/·data/ 痕迹 grep＋启动配置只读文件面；全程零写入、零 git 写操作。

## 判定：**不在岗**（无任何已知消费者）

## 证据链（逐条命令/读数）

1. **注入侧供给路径仍在（代码面，仅说明"还能被服务"）**：`monitor/monitor_ext.py::answer()` :612-616 保留 `/ext.js` 路由；`gateway/collector_proxy.py` :1031-1033 把本地路径交 `answer()`。仓内 grep `ext.js`（gateway/）＝仅注释与退役说明行（:50），无注入写入逻辑——2026-11-16 起注入机制（attach/pages/Watcher）已删（monitor_ext.py :13-17，selftest_monitor.py :299-301 锁）。
2. **在岗 8787 官方页无注入行（P-7 判定核心）**：`GET http://127.0.0.1:8787/`（当轮实探，200，3,944 B）——页面全部 `<script>` 标签＝恰一条 `<script defer src="web/app.js"></script>`；**无 `<script src="/ext.js">` 行**。
3. **官方页脚本无 ext.js 引用**：`GET http://127.0.0.1:8787/web/app.js`（200，69,029 B）——`ext.js` 出现次数＝**0**。
4. **8787 自身不服务 /ext.js**：`GET http://127.0.0.1:8787/ext.js`＝**404**（shim 只存在于 8080 反代本地路由；即便官方页有注入行也只命中反代——现注入行不存在）。
5. **在岗引擎启动配置（只读）**：`C:\Work\LLM\Basalt\start-basalt.bat`（config.json `engine_launch.cmd` 指向）——无 web 注入相关设置；`C:\Work\LLM\Basalt\launch\iq3_s-6slot-strata-copy.json` 无 web/root/html 类键；Basalt 运行目录含旧 web 根备份 `runtime\basalt-v0.5.0-windows-x64\serve.bak-20261122\web\`——其中 index.html 亦无 ext.js 行（历史备份，非在岗面，仅作旁证）。本仓 `config.json` `web_root`＝`""`（对 monitor 惰性，monitor_ext.py :573-579 注释口径）。
6. **logs/·data/ 痕迹**：`grep -rl "ext.js" logs/`＝**零文件命中**；`grep "GET /ext.js" logs/collector-proxy.log*`＝**零命中**；`grep -rl "ext.js" data/`＝**零文件命中**。（如实申报局限：反代 console 日志不记逐请求行，logs 无命中属弱证据；强证据＝第 2-4 条注入行与引用面直接为零。）

## 结论与后续

- 在岗官方页（basalt 8787）不加载、不引用 ext.js；仓内无注入机制；无任何已知消费者。shim 的存在条件（monitor_ext.py :613-615「官方页还带旧注入行」）已不成立。
- **可排归档退役票**：ext.js（336 行，sha256 前缀 `b262badf99323037`）与 `/ext.js` 路由、`web_root` 兼容口径一并归档（CHANGELOG＋tag＋README 收口），不做代码级大删——具体票面归后续维护票，本件只作运维判定。
- 本席零写入业务代码；本件落 `.collab/returns/`。

—— 架构席 · 只读核实 · 当轮实探 8787/8080 在场（watchdog 心跳 2026-12-06 08:00:27 在册）· 2026-12-06
