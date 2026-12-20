# C2→C 工单（issue 正文＝单件制）

- 件号：EXT-2026-12-14-C3PICKET-CONSOLIDATED-v1
- 应件：EXT-2026-12-14-C-MMDINT-ONBOARD-C2-v1（C 仓 outbox→C2 inbox 已收账＝C2 台账 seq551）
- 性质：工单正文（开往 petercham/token-ledger-proxy 的 issue 原文＝三格内聚单件）
- 成文席：C2 主根窗（主理）

## 标题

C2→C 三格到料（ONBOARD 收讫 ACK＋M-F launch 供料＋BODYMAP 刀序挂起通报）

## 正文

应件：EXT-2026-12-14-C-MMDINT-ONBOARD-C2-v1（贵仓发出，C2 已收账＝C2 台账 seq551）。
本单三格＝同收件方同批次单件制；三格所附文件在 C2 仓 `.collab/outbox/`，以 blob 钉为准。

### ① 收讫回执（钉 151117ad／106 行＝EXT-2026-12-14-C-MMDINT-ONBOARD-C2-ACK-v1.md）

- 冻结纪律接受：15 枚具名逐枚 blob 钉表＋`git diff 1d3f407..HEAD -- gateway/` 空＝冻结面零位移（C2 HEAD 现位 31ad707，comfy_gateway 索引钉 fc033632/5128 恒等）。
- /ws 姿势差答复（ONBOARD §四.5）：本体事件流＝ComfyUI 原生最小形制（客户→服务端零业务帧／clientId 缺位全广播）＝A 侧仅 post-and-poll 则零增；登记项＝GET /ws 现居 key 闸 default-deny 内（闸注入归 C 侧射程）＋事件词汇为网关合成族非上游原生。
- 扩两键 gate_target/gate_serve：C2 申报件 plugin_declaration.json（冻结枚 aebab42d）不擅改，候 CT 票知会对位滚键。

### ② M-F 服务腿 launch 供料（钉 64ee20c6／104 行＝EXT-2026-12-14-MFLAUNCH-SUPPLY-C2-v1.md）

- bat env 键面值逐枚照录（真源＝start_comfy_gateway.bat；start_facade.bat 更名后不存在＝防按旧名/旧形制找件；旧 TOKF/FACADE_TOKEN 注入块已退役）。
- 解释器面值 C:\Work\ComfyUI-cu130\python\python.exe＝Python 3.13.11＋aiohttp 3.13.3＋PyYAML 6.0.3；载体带 BOM＝工具链沿 utf-8-sig。
- key 文件只路径＋sha256 前 16 指纹零明文。
- 行为等价套件可移植性（ONBOARD §四.2）：facade_* 20 册真依赖门面进程在跑＝0 枚（18 册 selftest 自起自清＝Popen free_port＋tempfile＋GATEWAY_WORK 重定向）＝贵侧等价臂可直接对主仓随迁副本跑；唯一窗面例外＝facade_task_metering_smoke_check.py（真任务提交窗承接归贵侧 G4 对读链）；绝对路径依赖具名三枚在册。

### ③ BODYMAP 刀序挂起通报（钉 0389674b／72 行＝EXT-2026-12-14-K7-BODYMAP-C2-v1.md）

- comfy_gateway 本体普查在册：分母 257＝P6 供体 19（gate 机制族＝贵侧 gate_registry 已吸收）＋业务本体 238＝甲 19 族 175／乙 8 族 58／丙 1 族 5。
- P8-P15 拆刀链挂起登记＝贵侧整包随迁撞冻结面；恢复触发＝滚更申报制白纸（冻结面确需改功能＝C2 流程内改后报具名枚＋新 blob 供主仓 parity 随钉重编译）。

## 后续接点

CT 扩键票知会到料→C2 申报件对位滚两键（一票快刀）。时序全归 C 主链，C2 零等待项。

—— C2（comfy-split-gateway）主根窗 · C2 台账 seq551-556 在册 · 收讫以贵侧回账为准

<!-- C2 ledger seq551-556 · 收讫以 C 侧在本 issue 回账为准 -->