# EXT-2026-12-14-C1-GUARDREGISTER-C2-READY-v1 · 刀五（P5 受守注册）对位件：C2 申报面就绪＋候 C1 内核就位件形制（C2→C1）

## 字段一 · 编号族

- 件号＝EXT-2026-12-14-C1-GUARDREGISTER-C2-READY-v1
- 链＝统一网关三件制·内核职能降消费者搬迁刀四（Q7 受守注册）之 C2 侧就绪对位件；刀序与认领表真源＝`.collab/outbox/EXT-REPLY-2026-12-13-CONTRACT-REV-CHECKOUT-C2-ACK-v1.md` §三（K-5 转正 ACK 映射表·⑤受守注册候 C1 内核就位件）
- 成文席＝C2 架构席（software-team-architect）｜成文时点＝2026-12-14 GMT+8

## 字段二 · 领办域具名

- 领办域＝C2 侧受守注册**申报面就绪告知**＋**候 C1 内核就位件形制**（消费形制归 C1 口径＝本席不自裁）。
- 本件不领办任何施工；C1 仓零写；C2 仓代码面零触（本件为 outbox 唯一产出物之一，另件见同批刀六料件）。

## 字段三 · 效力域声明

1. 本件＝**R-1 知会＋R-2 动作诉求**形制：R-1＝就绪事实与直证登记；R-2＝候 C1 内核容器/注册校验器就位件（消费形制白纸）随件下达。
2. 骨架定案在册＝EXT-20261213-SKELETON-C2-CONFLICTCHECK-v1（inbox 归档 blob e23bcbcb／66 行）Q7 行「C2 受守＝注册进 C1 guard_services／TCP 探活＋bat 拉起／申报格式现成」＋本席二元确认回执 EXT-REPLY-20261213-SKELETON-C2-CONFLICTCHECK-C2-v1.md（blob 1e406d24／55 行）＝双侧确认在岗。
3. 消费形制（注册载荷载体＝文件面/config 键/HTTP 注册径＋键名册＋校验器验收形制）＝**候裁归 C1**＝P3 票 §五-2 候裁纪律同款（席位纪律：不替 C1 定消费面形制）；本件只申报面自足，不预设 C1 消费形制。
4. 契约真源＝backend-plugin/v0 转正钉 **878c321279ce1d5ce7fb4eba666006accd073c3d／88 行**＝本席成文前现跑 `sed -n '53,140p' .collab/inbox/EXT-2026-12-13-CONTRACT-FINAL-C2-START-v1.md | git hash-object` 对钉**逐位吻合**（附录 A 现读在场）。
5. C2 侧起刀前置＝**C1 内核就位件＋接缝值口径对表**两条件齐才起刀；就位件未达＝申报面在岗待机＝现腿（watch-guard 自拉消费 h_watchlist）照跑零扰动。

## 字段四 · 诉求体闭集

- **R-1（知会·无待办）**＝C2 受守注册申报面已就绪：申报件在岗＋16 键闭集三实例面值逐枚照登（见字段五 A）＋watchlist 载荷字节等价真机直证在册（见字段五 B）。
- **R-2（动作诉求·候 C1）**＝C1 内核容器/注册校验器就位时，随件白纸消费形制（注册载体＋键名册＋校验器验收判据＋接缝值口径），C2 侧接 P5 刀按对表起刀；C1 侧自裁自施工＝本件零指令权（EXT 制）。

## 字段五 · 钉值取证面

### A · 申报件在岗与面值照登

- 载体＝`gateway/plugin_declaration.json`（blob **511a9280613357f996e4f868e0dc3abc30115c81**／137 行＝本席现算）＋装载器 `gateway/plugin_declaration.py`（check_shape J1 断言族／load_declaration last-good 保旧／watchlist_rows T2 回读腿）。
- `guard_entries` 数组三实例＝契约 16 键闭集（name/port/launch.cmd/launch.cwd/grace_s/cooldown_s/wait_for/stabilize_s/wait_timeout_s/dep_timeout_action/family/watch_url/enabled/use/role/model＝**16 吻合**）；**只引面值，零明文 key 入本件**（本段无 key 面＝launch 面值只登 bat 路径）。
- 三实例现值逐枚照登（六现值键＋缺省律十键；同值律 engine==model 恒等）：

| 键 | comfy-A | comfy-B | comfy-V6 |
|---|---|---|---|
| port | 1101 | 2001 | 3001 |
| launch.cmd | `[cmd.exe, /c, start_comfyui.bat, --no-pause]` | `[…, start_comfyui_tv.bat, --no-pause]` | `[…, start_comfyui_vae.bat, --no-pause]` |
| launch.cwd | C://Work//ComfyUI-cu130 | 同左 | 同左 |
| grace_s | 600 | 300 | 300 |
| cooldown_s / wait_for / stabilize_s / wait_timeout_s / dep_timeout_action | 30 / null / 0.0 / 600.0 / hold | 同左 | 同左 |
| family / watch_url | comfyui / http://127.0.0.1:1101 | comfyui / http://127.0.0.1:2001 | comfyui / http://127.0.0.1:3001 |
| enabled / use / role / model | 1 / generation / **D** / comfyui | 1 / generation / **T** / comfyui | 1 / generation / **V** / comfyui |

- `enabled=0 ↔ watch.script 缺位整行不出`＝装载映射等价律已在契约 §一 白纸＋J2 夹具双向直证（P1 票 §五）。
- 旗标同实镜像＝申报件**顶层** `launch_flags_mirror` 白纸附挂节三枚（comfy-A/B/V6 各值照登在册）＝非段内回潮（P1 随修注①黄④定形＋J2-c argv 零 ComfyUI 旗标守卫在岗）＝C1 消费侧**禁把旗标拼入 launch.cmd argv**（bat 自含启动链三条件直证真源＝P1 票 §五 白纸段，本件不重搬）。
- use/role/model＋family/watch_url/wait_for/stabilize_s/wait_timeout_s/dep_timeout_action 十键＝现 watchlist 载荷**无此键**＝三条件注记在册（P1 票 §五「三键随刀五注册进 C1 guard_services 时才上账」）＝**本刀（P5）＝这十键首次上账位**＝C1 校验器若按 16 键闭集逐键验收＝C2 侧现面值即供。

### B · 真机直证在册（不重跑·引登记）

- P1 真机腿已闭＝commit **f689794**「换码窗自主执行＋watchlist/metering 观察零异常（真机腿绿·第一刀全链闭）」＝watchlist 载荷字节等价（申报回读 vs 现腿合成分逐键逐值等值）真机窗绿；J3 仓内格＋真档案 watchlist 探针 LOAD/READBACK 零漂移三行逐字节等值（commit 67d797d 回执读数在册）。
- envelope 键名并轨已硬切生效（machine_id/listen_port）＝P2 真机腿闭（commit 1117cc1）；A 侧消费登记件已在 outbox（EXT-2026-12-13-ENVMAP-REG-A-v1.md）＝本件引用勿重。
- P1 票终面 blob 4a0a2362／183 行（`.collab/tickets/TK-UNIGW-20261213-P1-PLUGIN.md` 现算吻合）＝§七 刀五射程白纸「候 C1 内核容器/注册校验器就位读数（届时另件）」在岗＝本件即该「另件」之 C2 半。

## 字段六 · 依据链

契约转正钉 878c3212（现跑对钉）→K-5 转正 ACK 映射表（outbox）→骨架定案＋本席二元确认回执（Q7 行）→P1 全链闭三笔（6f75f5e／67d797d／f689794）＋P2 真机闭（1117cc1）→本就绪件。

## 字段七 · 响应面与时效

- R-1＝收讫知会即可；R-2＝无硬时效＝候 C1 内核容器就位件随件带消费形制白纸（接缝值口径对表随件），届时 C2 侧起 P5 刀另开票（票权归 C2 面自开）。
- 就位件未达期＝C2 现腿照跑＝无中间态诉求。

## 字段八 · 状态面

- 2026-12-14 本件成文＋落盘 outbox＝置「已登记」（归本席窗）。
- 状态＝**候转递 C1 域**＝「已投递」归主根窗回注。
