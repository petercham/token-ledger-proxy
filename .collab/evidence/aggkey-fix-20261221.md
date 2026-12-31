# 取证报告：监控页 comfy 两卡恒 unavailable 根因定谳（aggkey-fix-20261221）

- 席位＝aggkey-eng（工程师席）· 2026-12-21 · 票源＝主理人任务书「监控页空卡根因修复」
- 纪律自证：本报告零裸 key 字面（裸 key 三路零落盘律）；config.json／gateway/／monitor/ 代码零触（只读）。

## A. 只读定谳读数

### A.1 供件面现势
- `config.json:312` 现读＝`"plugin_agg_key_file": "C:/Work/Projects/token-ledger-proxy/data/comfy-split-leg/.agg_key"`（与任务书一致）。
- `.agg_key` 现读＝**不存在**（`ls data/comfy-split-leg/.agg_key` → No such file；全仓 `find . -name ".agg_key*"` 零命中；回收站各 SID 目录零命中）。
- 旁证：RTN-TK-OPS-KEYSEED-20261220-1-v1.md §五-3 记录其 mtime＝2026-12-20 17:57:15／50B 零变（读数时刻＝21:0x 窗；口径微调随主理人示登记）；`.gitignore:5` 覆盖 data/＝git 零跟踪零历史可捞。

### A.2 双册指纹差集（现读）
- 插件册 `data/comfy-split-leg/gateway_keys.json`（mtime 2026-12-21 09:18）＝6 枚 fp8：`2818a2b4 / 355d4460 / 3cf17374 / 4e4127cb / f6d9412f / 86bb2283`（label `gw-agg-kernel-provisioned`）＋`_usage`。
- 主册 `data/auth-keys.json` ＝`514c6a7e`（机主）等 9 枚；**514c6a7e ∉ 插件册**。
- 两枚插件册备份（bak-g2-20261220 / bak-wfverify-20261219）均恰 5 枚＝**不含 86bb2283**（该枚系 12-20 17:57 装载窗新种）。

### A.3 聚合面现势（HTTP 直证）
- 带机主 key（C:/Work/LLM/Basalt/api-key.txt，len=42，fp8=514c6a7e，零回显）GET `http://127.0.0.1:8080/gateway/status` → 200，`domains` 内 comfy 域现势字面值＝**`{"domain": "comfy", "error": "payload_invalid"}`**（llm 域在场）。
- 归因判别（collector_proxy.py:1364-1417 三分支对照）：`gate_unregistered`＝申报缺 source_face 节——排除（12-20 18:10 窗曾出数）；`handler_timeout`——不符（插件进程内嵌即答，12-20 直证在案）；**`payload_invalid`＝与 cred 空完全吻合**：`.agg_key` 缺位→`_agg_credentials` readline 零命中→`cred={}`→插件闸 `invalid_key` 401→非 200→payload_invalid。即「cred 缺位」归因成立，非「插件门未注册」。
- 浏览器面复现：机主 key 直连 `/comfy/status`、`/comfy/ports` 均 **HTTP 401**（Bearer 头，插件闸 invalid_key＝fp 514c6a7e 不在插件册）＝监控页两卡 unavailable 直证。

### A.4 前端代码现势（零触确认）
- `monitor/monitor.js:706-755 fillFrameCard`：fetch face 带 `Authorization: Bearer <localStorage strata.apikey>`，失败只坏本卡（catch→unavailable）＝fail-soft 设计内，任务书 D 项「不动」符合现势。
- `renderPlugins`（:756+）声明驱动，零域名字面分支。

### A.5 `.agg_key` 消失原因候选（只登记，不猜定论）
1. 运维窗清 `data/`（data/ 内日志类文件密集滚动，有清理惯例面）——候选。
2. 备份迁移误删（data/ 下 .bak 系列存在迁移史）——候选。
3. 直接误删（.gitignore 覆盖、无 git 保护、编辑器/工具误触）——候选。
（三候选现势均无法进一步区分＝不猜定论，随回流件呈主理人。）

### A.6 裸 key 可恢复性三路穷举（全部零命中）
1. **历史备份**：`C:/Work/LLM/Basalt/backups/` 零 agg 相关件；仓内 `data/*.bak*` 四枚均为 fp 册备份（bak-g2/bak-wfverify）不含裸 key；回收站零命中；git 全历史 `-S "86bb2283"` 零命中（.agg_key 从未入 git）。
2. **明文记录**：全仓 grep `86bb2283`／`gw-agg-kernel-provisioned`／`KEYBOOK_RAW_KEY` 仅命中 fp8 读数与工具文档（MANIFEST :1035/:1073、KEYSEED 回流件、memory 12-20），**裸 key 值零落盘**——与 keybook_tool 设计律一致（种入经 stdin/env，stdout 零回显）。
3. **环境注入面**：`GATEWAY_RAW_KEYS` env 注入面存在但现进程零值可查（启动脚本零命中）；`C:/Work/ComfyUI-cu130` 下零 gateway_keys 副本。

**定谳：裸 key 不可恢复。B 项停止施工，按任务书纪律回报主理人等运维供件，绝不伪造 key 或改闸 bypass。**

## C. key 闸双册分叉治理评估（只评估，候裁）

现状＝浏览器机主 key（fp 514c6a7e，主册在册）到插件面 `/comfy/*`、`/comfy/admin` 全矩阵 default-deny 必 401；插件册现势＝6 枚联调窗/配供 key，无语义注释声明「联调窗专册」闭集语义（gateway_keys.json `_usage` 行＝「facade key ledger＝主理换码窗对读种籽」＝种籽对读册语义，未禁止增枚；keyauth.py 册形制注释亦无排他语义）。管控页 admin.js 设计＝页内 key 卡＋localStorage `strata.apikey`，用户存什么 key 就用什么 key。

- **案一＝插件册补种 514c6a7e**：技术可行（keybook_tool seed 现成，裸 key 在主册体系但主册已迁 fp 形态、raw 已除盘——需用户提供机主裸 key 或从别处重取）。「违背联调窗专册语义」——现读无此明文闭集，语义障碍弱；但机主 key 属 auth 面身份，种入插件册＝跨册身份混用，且一旦补种即与主册双册同 fp（治理面双真源风险）。**不推荐**（需用户提供裸 key＋身份混用）。
- **案二＝管控页 key 卡改存插件册可认的 key（用户自持）**：admin.js 现势即用户自存自用（页内 key 卡），只需运维/主理给用户分发一枚插件册可认的 key（可复种 86bb2283 同款新种），用户在页内 key 卡保存即可。监控页 monitor.js 同款 localStorage 键名——**注意**：两页共用 `strata.apikey` 单键，若用户为管控页存插件 key，监控页（同口 8080 直连插件面）即同 key 同过闸＝**案二实际同时治愈监控页两卡**（浏览器直连面也走插件闸）。改动面＝零代码（用户操作面）。**推荐**：零代码、零双真源、监控页与管控页一并治愈；代价＝插件面 key 生命周期随种籽管理。
- **案三＝auth_key_middleware 查集源双册并查**：改 comfy_gateway.py 查集（GATEWAY_WORK 册＋主册联查）＝代码面大改，且违「插件侧只读自己运行册」边界（collector_proxy._agg_plugin_ledger docstring「零第二本账」同律镜像），default-deny 语义面扩大攻击面候裁。**不推荐**（大改＋边界破坏）。

**建议呈裁：案二。** 与 B 项运维供件合并处置：运维重种一枚插件面 key（新 fp 或复现 86bb2283 均可，复现不可行则新种）＝供 `.agg_key` 供件面恢复＋分发给用户浏览器存插件面 key＝两卡与管控页一并复绿。

## D. 前端 fail-soft
monitor.js fillFrameCard 失败只坏本卡＝设计内＝零触确认完毕。