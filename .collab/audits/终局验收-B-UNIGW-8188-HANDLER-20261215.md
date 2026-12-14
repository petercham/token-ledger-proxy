# QA 终局独立验收读数件 · B-UNIGW-8188-HANDLER-20261215（C 形态＝整合网关 LLM＋ComfyUI 分段上线前验收）

- 验收席＝QA 席（沈得严·任务 #62）·2026-12-15 当轮现跑（判词窗链顶现读＝`7ab29bb`；三段施工笔＝`56f9584`(S-1)／`67f1950`(S-2)／`7ab29bb`(S-2 E段随修)；伴随笔＝`3af2a20`(WINLESS §⑤)／`9931442`(S-2 呈件三项滚白纸)）
- 票面真源＝`.collab/tickets/B-UNIGW-8188-HANDLER-20261215.md` §三 G-B1..G-B6＋`OPS-1215-WINLESS-RETRO-windowless-guard-arm.md` §⑤ G-W5/G-W6
- 纪律自报＝全程只读＋跑测试＋G-B6 一刀 kill（生产窗·主理派单授权）＝零改码零 add 零 commit 零 push；key 面＝DECISIONS:877 先例自造测试指纹两轮（阅后即焚·见 §四还原直证）；临时工作物居 `.scratch/B-UNIGW-8188-HANDLER-20261215/`；seq_leg 册补跑用隔离 worktree（`../.wt-qa-seqleg`·用毕需拆）＝未触生产树。

## 总结论（判词归签字席＝本件为结论输入件）

**验收束十六格＝绿 14／黄 2／红 0。**

- 绿：G-B1／G-B2（开态臂＋边界臂）／G-B3／G-B4／G-B5（十八册）／G-B6／端到端 LLM／端到端 Comfy 链路收口／两路入账本／G-W5／G-W6＋watchdog 63 格＋契约面两钉。
- 黄：Y1＝Comfy 路「业务成功形态」未取到（夹具受限于宿主节点面·归因直证在 §二-7b）；Y2＝插件申报 observability 七节全部被内核观察容器 drop（现势非本票新增·C 产品观察面未兑现·§三-3）。
- 红线（拦停级）＝**无**。

## 一、逐格读数表（全部本席亲手现跑·不引用施工回执读数）

| 格 | 读数 | 判 |
|---|---|---|
| G-B1 端口面 | netstat 现跑：`0.0.0.0:8080` 唯一内核监听（kill 前 pid=23760／kill 后 pid=56940）；`:8189`/`:8188` 零监听（grep 零命中 exit 1）；1101(53500)/2001(53564)/3001(55304)/8787(42560) 在场；看护锁 43176＝Get-NetTCPConnection `State=Bound` OwningProcess=54780（anaconda 看护体＝watchdog 只 bind 不 listen 故 LISTENING 面无＝Bound 即占用直证）＋in-process bind 复现 `WinError 10048 busy` | 绿 |
| G-B1 内核解释器 | 内核 cmdline＝`C:\ProgramData\anaconda3\python.exe gateway\collector_proxy.py --config ...\config.json`；anaconda 面 `import aiohttp`＝**3.8.5 / py3.11.5** 可证 | 绿 |
| G-B1 门表面 | 新内核屏缓冲取证：`gate 'comfy-split-facade' registered: kind=handler prefixes=[九枚闭集]`＋`gate 'comfy-split-facade' opened (the in-process runtime answered the alive probe)`＝kind=handler＋open＝注册表标志直证（door_roster 无 HTTP 出口面＝banner＋selftest 双面对位） | 绿 |
| G-B2 行为格·臂1 | 九前缀无 key 经 8080 全路 401＝`_AUTH_401_BODY` 字节对位（顶闸先于门·default-deny） | 绿 |
| G-B2 行为格·臂2 | 九前缀带 key（阅后即焚）：GET /history 200／/queue 200（body 字节等值 `{"queue_running": [], "queue_pending": []}`）／/view 200 octet-stream／/object_info 200（head 对位基线 3960077 等长）／/system_stats 200；POST /free 200 `{}`／/interrupt 200 `{}`／/prompt 包裹形 200 `{prompt_id,node_id}` len 对位 | 绿 |
| G-B2 边界臂 | 闭集外 /facade_status／/ports／/facade/status／/watchlist 带 key 经 8080＝**404 `{"error": {"message": "not found"}}`＝basalt upstream 形状＝落穿不进门**（门表面值 8188 零承载＝虚拟口身份仅申报面） | 绿 |
| G-B3 ws 格 | raw 客户端经 8080 `/ws?clientId=`：`101 Switching Protocols`＋`Sec-WebSocket-Accept` 现算比对 **True**＋status 首帧 `{"type":"status",...queue_remaining:0}`＋close 帧往返 opcode 8 payload `\x03\xe8`（1000 正常闭） | 绿 |
| G-B4 event-stream 格 | 两侧无 SSE 路由＝结案口径成立：内核侧 grep 无 SSE 路由注册（event-stream 命中＝relay ctype 嗅探腿）；插件侧 `event-stream|StreamResponse`＝**0 命中**；行为面 GET /history `Accept: text/event-stream`→200 application/json TE=None（不协商 SSE） | 绿 |
| G-B5 点名八册 | gate_registry **8/8**·plugin_registry **45/45**·observability_container **22/22**·consume_legs **12/12**·comfy_split_parity **51/51**·proxy **94/94**·watchdog **63/63**·watch_guard_contract **22/22**＝全 exit 0（anaconda 3.11.5 现跑） | 绿 |
| G-B5 全册不新增红 | 其余十册：bzone 7/7·daily_report 20/20·env_profile 17/17·gateway_status 18/18·keys_pull 11/11·llm_probe 6/6·meter_exit GREEN·monitor 81/81·registry 6/6·seq_leg **8/8**（隔离 worktree＝生产树首跑被沙箱批量删除策略拦测试自带清理腿＝环境拦截非码红·见 §三-7）＝**18 册零红** | 绿 |
| G-B6 名册面 | config guard_services 现读＝llm-basalt/llm-strata/comfy-1001 三枚＝**无 comfy-leg**（pre-S2 备份对位＝`comfy-leg:8189 windowless=1` 条目已退场）；`logs/guard-comfy-leg.log` 停增（06:08 后零写＝腿退场自洽） | 绿 |
| G-B6 重拉格（生产窗） | 06:54:34 kill 23760 → 06:54:35 看护 `DOWN: refused -> relaunch ledger`＋`relaunch issued: pid=56940 cmd=[anaconda...proxy_launch 面值]` → 06:54:36 `ledger service started; pid=56940` → **+5s 内 8080 重亮点灯**（看护 interval=5s 兑现）；新进程 banner 取证（scratch `GB6-banner-56940.txt`）＝`plugin runtime loaded in-process (kind=handler door face armed, standalone process form retired)`＋`registered: kind=handler`＋`opened (the in-process runtime answered the alive probe)`＋`unified gateway on 0.0.0.0:8080`＝**runtime 随内核重起实证**；`GET /health`→200 | 绿 |
| 端到端 a LLM | POST /v1/chat/completions 经 8080（临时 key）→200 model=qwen3.8-flash-next-iq3_s content=**`QA-BHANDLER-OK`** usage 104t（首跑 max_tokens=16 被 reasoning 吞＝None 非缺陷·二次 200 取到正文） | 绿 |
| 端到端 b Comfy | POST /prompt（ghost＋Delay 两夹具）→200 prompt_id；/history 收口 `status_str:error completed:true`；facade 计量 submit+close 两腿行在场；queue 空＝引擎未卡。**链路全绿**＝8080→handler 门→进程内 aiohttp router→passthrough 提交→宿主 400→history 收口→计量行；**成功形态未取到**（见 Y1·归因宿主 A 未装节点＝1101 直投同夹具同 400 `missing_node_type Delay` 对照直证＝网关忠实透传非路径缺陷） | 链路绿·形态黄 |
| 端到端 c 入账 | LLM＝`requests-2026-12-15.jsonl` 新行 fp=5985a592×2（06:51:12/06:51:16）；Comfy＝`facade_task_metering.jsonl` 新行 fp=5985a592/6ec60942 submit+close；`rejects-2026-12-15.jsonl` 401 新行（route=/prompt../ws 全九前缀） | 绿 |
| G-W5 | `selftest_watch_guard_contract.py` **22/22 全绿 exit 0**（19＋3 转正格兑现） | 绿 |
| G-W6 | 三面对等 grep＝docs/watch-guard-contract.md:36 照录行✓／ledger_watchdog.py:366-372 码面键✓／tests :64-69 GUARD_ITEM_KEYS `windowless`（17 键）✓ | 绿 |

## 二、黄格与观察项（如实登记·不作红）

1. **Y1 Comfy 路成功形态缺**：三腿宿主（1101/2001/3001）为视频主力实例·无轻量节点装面；ghost/Delay 两夹具宿主侧均拒（1101 直投 400 对照＝归因宿主节点未装非网关）。成功形态闭环需一次真工作流夹具＝**候主理供夹具面**，非本票代码缺陷。
2. **Y2 观察面七节 drop**：新内核启动即七行 `[obs-container] render_hint 'ports_table|capability_cards|unified_ports_table|hosts_table|lanes_panel|report_rows|event_stream' outside kernel component set -> section dropped`＝申报 observability 七节全部不装配（旧内核同态＝非本票新增·B 票射程外）＝C 产品「MMD 观察面」现势未兑现＝呈主理另案。
3. **obs 归因行措辞留白核**：S-2 E 段修后新内核开态归因已滚为 `the in-process runtime answered the alive probe`（banner 直证）；关态翻转行本窗未自然发生＝「close 行仍 tcp 措辞」留白维持挂账口径不作红。
4. **前缀语义观察**：`/queue/../facade_status` 形态路径命中门前缀 /queue＝进门（door_hit 前缀腿＝现码既有语义非新增）＝落穿臂只对真闭集外前缀成立。
5. **看护双进程链**：52948(.venv watchdog)→54780(anaconda watchdog·锁主 Bound 43176) 两体同链在场＝锁面单点在岗（54780 bind 成功即证 52948 未持锁）；链形制未读全＝呈主理核因（D-1 挂账邻面）。
6. **bat 人肉面**：`logs/collector-proxy.log` 尾段存旧树 BOM 崩溃链＋GBK 噪音史＝与 IN-1 挂账（start-proxy.bat 缺省 .venv fail-soft）同族＝已知留白不作红。
7. **seq_leg 生产树首跑红＝环境层**：测试自带清理腿批量删 `.scratch/TK-UNIGW-SEQLEG-20261213-1/guard`（62>50 阈）被沙箱策略拦＋本席无批量删授权＝exit 1；隔离 worktree（7ab29bb 净树）复跑 **8/8 exit 0**＝非码红＝环境拦截登记。
8. **G-B2 闭态臂申报**：本席无 runtime 摘除权限（不改码）＝生产面「runtime 死＋内核活＝命中落穿 LLM 4xx」臂未独立复刻；以回归面代验＝gate_registry T6 缺省零注册钉＋consume_legs C5（撤 listen 闭＋账亡）两格在岗＋G-B6 kill 窗 5s 内 8080 整体拒连窗口直证。如实登记＝不构成红（票面闭态口径＝与 G-B6 同式已滚账）。

## 三、key 面与还原直证（阅后即焚闭环）

- 两轮测试指纹：`5985a592`（种内核 auth-keys＋插件 facade_keys 两册）＋`6ec60942`（第二轮）；用毕双册从 `.scratch` 备份**字节还原**＝`auth-keys.json` sha256 `723194b7…01b0e`＝开跑前基线恒等✓；`facade_keys.json` sha256 `d48ff5c1…a226`＝pre-QA 备份恒等✓；还原后 6s 现跑＝两测试 key 经 8080 均 401（热读 mtime 腿兑现·摘后即拒）；明文 key 文件（scratch qa-testkey.txt／/tmp/qa2fp.txt）已删。
- 副作用登记：facade history 存本席夹具行 `bce77166…`（error completed）＋计量行 4＋rejects 行若干＝只增不改·生产队列无滞留。

## 四、现场恢复确认（终态）

- 8080 服务＝pid 56940（anaconda 内核·带 comfy runtime）在岗；1101/2001/3001/8787 在场；8188/8189 零监听；锁 43176 Bound 在场；`GET /health` 200；`GET /queue` 带真在册 key 面形状对位（401/200 均经实测）。
- 隔离 worktree `C:/Work/Projects/.wt-qa-seqleg` 留拆责（本席无批量删授权＝移交主理收口笔 `git worktree remove`）。

## 五、效力申明

- 判词归签字席＝本件为终局验收结论输入件；收口（DECISIONS/MANIFEST/登记）归主理笔。
- claim 登记表零引用＝投递前对账槽行不适用＝如实申报。
- 证据工件留证＝`.scratch/B-UNIGW-8188-HANDLER-20261215/`（GB2-behavior*.txt／GB3-ws.txt／GB4-eventstream.txt／GB6-banner-56940.txt／GB7-llm.txt／GB7-comfy-history.txt／GB7-delay-probe.txt／console-buffer-23760.txt／prekill*.txt／key 册 pre-QA 备份×2）。
- 本席零 commit＝本件落 `.collab/audits/` 不 commit＝host 收口笔带（沿 OBSFIX 先例）。

（终局独立验收读数件·完）
