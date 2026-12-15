# TK-UNIGW-LLMSOLO-20261215-1 — 薄票（draft）：LLM 后端单活机械闸（用户裁定②后半·构造保证腿）

- 席位＝架构席（arch-termdom·开票·draft 候主理排程）· 2026-12-15 · Status＝**draft**
- countersign 族体＝`architect:af06cafc9d10a7e0`（sha256("TK-UNIGW-LLMSOLO-20261215-1")[:16] 现算）；顺位后缀笔现算沿公式随 lease-issuer 需要再出
- 起票依据＝用户 D-20261215-ROUTEDOM 裁定②后半「LLM 类后端同时只能有一个存活，禁止多个同时并存」（DECISIONS.md :944-947·commit `250e011`）＝**命名域与约束已白纸＝本票只补机械保证腿**
- 现册核证（TERMDOM R2 轮现读）＝config.json `guard_services`＝`llm-basalt`（enabled=1·role:main·port 8787）＋`llm-strata`（**enabled=0**·role:standby·port 8787）＝enabled llm 族恰一枚＝**现册合规零红**；两枚同口 8787＝物理层亦互斥（双起必撞口）＝约束现靠运维纪律、无装载闸
- 射程＝watchdog 装载闸一臂＋fixture 行为钉；**零触 config.json 面值（现册不动）**；零触 8080 装载态（watchdog 独立进程腿＝滚码窗归主理按 WDGRACE 序律）

## 一、缺陷定性（约束在册·保证缺位）

`ledger_watchdog.py` `read_guard_services` :428-447 逐枚校验（grace/cooldown 数值槽族 :379-392）＝**无 family=="llm" enabled 计数闸**＝未来误置两枚 enabled=1＝watchdog 双起＝同口 8787 一方绑口失败循环重启＋计量/账面双源风险＝用户禁令无机械拦截点。

## 二、裁定（架构席·载荷给死）

1. **闸落点**＝`read_guard_services` 装载腿收口处（返回值前）：`family=="llm"` 且 `enabled` 为真计数 >1 → 拒起＋一行具名归因（print 前缀族沿 `[watchdog]` 先例）＋非零退出＝fail-closed（禁令语义＝宁可不起不可双起）；enabled llm 计数 ==0 或 ==1＝零扰动现路径逐字节现势。
2. **enabled 语义沿现读**＝`s.get("enabled", True)` 缺省真（:998 先例口径）＝闸用同款缺省。
3. **不做清单**＝standby 备位机制零动（role:standby 语义沿 2026-11-24 用户裁在册）；comfyui 族不加计数闸（多实例合法＝分段 D/T/V 本就多枚）；内核 do_GET 零触；config 面值零写；换岗/VRAM 独占域（VRAMDOM 在册设计）不并刀。

## 三、验收格（G 格·归 QA fresh 窗）

- G-1＝fixture 负例＝两枚 enabled llm 同册 → watchdog 装载拒起＋归因行具名＋非零退出（子进程夹具沿 watchdog 册先例形制）；
- G-2＝现册正例＝现 config 直载逐字节零扰动（basalt 单枚过闸）；
- G-3＝comfyui 族多枚 enabled（A/T/V 三枚申报面形制）零扰动直证＝族闸不扩面；
- G-4＝邻册回归＝watchdog 现册钉零波及＋proxy 基座零触直证（写面不含 collector_proxy）。

## 四、写面闭集

`gateway/ledger_watchdog.py`（装载闸一臂）＋`tests/**`（C1 共写·fixture 行为钉）；其余零触。

## 五、排程建议

独立薄刀、与 TERMDOM 刀一/刀二零交集（文件面不相交）＝可任意窗并行；排程归主理。

（开票完·draft·租约候 lease-issuer·候主理排程）
