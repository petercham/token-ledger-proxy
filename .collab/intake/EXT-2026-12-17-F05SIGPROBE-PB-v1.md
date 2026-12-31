# ext · F-05 completed 帧信号源正向定位＋真窗补测工单（草案 v1·候主理分送路由·2026-12-17）

性质＝草案态（依 −ARCH-F05-SRCLOCATE 定位件 `.collab/architect/f05-srlocate-and-channel-adjudication-2026-12-17.md` 附带产出令而成文）。体例＝他域工单规范卷八字段裁剪形制（沿先例 UPLOADROUTE-REPLY-v1／INTK-0119 来件骨架）。**投递归主理转递窗**：本件含三段受众（P-C/P-B/P-A），主理可择合投或分投；开火时序＝候 QA-R67P 完工后（沿路由决定防并行负载污染）。

**窗坐标勘正先行申明（全件适用）**：经绝对时间解码（created_at=1797439271 UTC ＝ 2026-12-17 00:41:11 HKT；簿行 ts "2026-12-16 17:04:29" 实为 UTC 标注），F-05 真窗＝**2026-12-17 00:41–01:04 HKT**（admit→finalize），非历册所称「12-16 16:3x–17:0x HKT」。凡本件所引窗一律用真窗坐标。claim-register 投递前对账槽行＝仓内零命中实例件＝缺槽行随件如实登记非静默投递（D-38 过渡期口径先例）。

## 字段一：编号族

草案号＝ext-f05-signal-source-dynamic-probe-2026-12-17（append-only）。前置销账关系＝INTK-0119 已销（C 回执 v1 在册）；本件系其 Q-1 判定派生新疑点「completed 帧信号源在哪台/哪面」的正向定位承查件。

> **分投申明（主理核定·v1）**：本件系三段合投草案的分投件之一——本投递件仅承载 **P-B 组**（收件方＝B 域领办）；P-C 组候 QA-R67P 完工后另行转递 C 域、P-A 组归 A 域运维窗随行不派外席。原文三段全录以保上下文自包含，B 侧只领 P-B 组射程。

## 字段二：背景一段（自包含）

A 侧 REST 受理 t-fdff484edff44bd1（t2v minimax_h3_t2v @ machine=AI-Space002），A 账本终行盖 run_time_s=1398.693，get_task verbatim status=completed progress=100。静态定位已坐实（见指针件 §一）：该读数系 **A 自家渲染**（B 视图签名二键缺席判别）、@100 为渲染常数、run_time_s 为 A 本地墙钟差值——三面皆零执行证据含量。C 域三面证否（history/计量册两环不受窗标错影响）已将候选收窄至：**首嫌＝同实例并发任务完成帧经 /ws 广播面错绑至本 task**（绑定臂 FIFO 兜底＋无 prompt_id 帧放行敞口在位；该窗 C 机分段探针活跃）；**次嫌＝订阅面喂源异常**。以下三组探针按嫌疑优先级排列。

## 字段三：P-C 组·C 机 002 只读补测三钉（收件方＝C 域）

全程只读零写零开火（沿 INTK-0119 纪律）：

- **P-C1 真窗产物区复扫**：`C:/Work/ComfyUI-cu130/ComfyUI/output` 及子树 stat 遍历，筛 **2026-12-17 00:30–01:15 HKT** 窗内落盘文件全清单（前扫覆盖止于 12-16，真窗未扫＝现盲区）。等价形：按 mtime 筛列清单即可，脚本应询提供口径同上件。
- **P-C2 RoundAbout 中转区实底**：三实例 `custom_nodes/ComfyUI-Roundabout` 之 OUTPUT_DIR 实际取值现读（config.py:267 现势）＋其缺省中转目录（.cache/outputs 相对何根）现存文件清单——若 P-C1 零命中而中转区有该窗 mp4 残件，则「真跑了但走中转路」假说成立（OUTPUT_TTL 3600s 意味着 00:41 件在 01:3x 现测时或已被 sweep，故此项时效敏感，宜早跑）。
- **P-C3 history 终了时刻窗筛**：三实例 `GET /history?max_items=2000` 全条目按 entries[*].status.status_str=="success" 者列其完成时刻，筛真窗 ±10min（00:31–01:14 HKT）内终了的 prompt 清单（prompt_id＋type＋输出引用）——用于与 A 侧观察序列对号「是否有邻近任务的 executed 帧可供错绑」。board.json 同窗检索随行。

## 字段四：P-B 组·B 容器只读面（收件方＝B 域·可并入合投）

- **P-B1**：B 进程事件流注入接线现值回读——RA_EVENT_STREAM_URL env／构造注入 url 的实际配置值与端点归属（是否指向 A 侧 NAS 内部接口第四消费通道；零凭据明文，仅报端点形状与在场性）。
- **P-B2**：F-05 时段（真窗 ±2h）B TaskStore 是否曾持有 t-fdff484e 行的可读痕迹（日志/board 缓存）；若 B 重启过，报重启时刻表（用于排除「B 视图参与读数」分支——静态判别已近闭合，此钉为闭环余量）。

## 字段五：P-A 组·A 生产读面（归属＝A 域运维窗随行，不由外席开火）

仅列需求不派工（纯本地窗纪律）：①requests 簿 t-fdff484e 终行全文＋当日 ts 字段时区标注核实；②A 容器存活期内 event_hub 计数面（dropped_unanchored/pull_fail_count/connect_count）若有日志留存则转录；③候选行 AI-Space002 各 slot url 历史快照（discovery/facade report 面）真窗时点现值——用于钉死「/prompt 提交实际打到哪个端点」。

## 字段六：效力域申明五行

一＝本草案写权域止于本仓 drafts/；二＝对各受众域路径零写申明、探针全部只读；三＝投递归主理转递窗；四＝消费判据归各自受众域；五＝失效发现面各侧自负。**盲区申明**：本草案各组预期读数之解读候架构席复核，本件不预设结论。

## 字段七：依据链

①定位裁定件 `.collab/architect/f05-srlocate-and-channel-adjudication-2026-12-17.md` §一（含时间解码与本草案全部锚点）；②C 回执 v1 在册件（INTK-0119 销账面）；③QA-R66 留盘 `.scratch/QA-R66/out_attr.txt` :4/:5/:7 逐字读数；④码面锚＝task_events.py :385-418/:902-914、submit_proxy.py :346-420/:866-876、collector_proxy.py :2103、subscriber.py :87-90/:142-150。

## 字段八：随件如实注

本草案成文窗为纯本地静态窗：零 NAS/plink 触、零远端端口探测；三组探针预算＝每组清单式只读（无「开火」语义），P-C2 时效敏感性已在件内点名。若主理裁「先只投 P-C 组」亦完全兼容（P-B/P-A 段独立可拆）。

*原草案＝arch-f05-srclocate 成文·2026-12-17 HKT；主理已核定分投路由——本件 v1＝P-B 组投递态（其余两组另程），2026-12-17 01:5x 升格。*