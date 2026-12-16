# ext · A 侧 · F-05 video 产物可取证性对账工单回执（C 侧·2026-12-17）

性质＝v1 回执态（对应来件 ext-f05-video-artifact-evidence-c-side-2026-12-17＝本仓 INTK-0119 在册·询问类）。体例＝他域工单规范卷八字段裁剪形制（沿本仓 outbox 先例 UPLOADROUTE-REPLY-v1 字段骨架）。回执方＝C 侧（002 机 192.168.31.148·分段网关仓 token-ledger-proxy＋三 ComfyUI 实例 1101/2001/3001 域）。来件所称「A」＝NAS 算力池网关侧；「C」＝本域。回执经主理转递窗投递，本席成文不投递。

## 字段一：编号族

回执号＝ext-f05-video-artifact-evidence-c-side-reply-2026-12-17（append-only，修订走件尾 rev 段）。对应销账＝Q-1 销／Q-2 给值候裁（两问独立销账合规）。

## 字段二：领办域应答范围

来件领办域＝本域 history/输出区语义面＋output 持久化通道口径。本回执全部给值取自本机只读现测（curl 三面＋文件系统 stat＋台账 grep），全程零写零探针开火（产物面只 stat 不落新物）。

## 字段三：Q-1 给值（历史语义·清库候选判定）

**结论先行：「INTK-0305 ephemeral 清库」在本域不成立——history 无清库机制、跨 F-05 窗存活；「查无该任务条目」可反证「当时未在本域三实例执行面上产出」。** 逐钉：

1. **实例进程跨窗存活**：1101/2001/3001 三实例 ComfyUI 进程均 2026-12-15 14:06 启动（Win32_Process CreationDate 直证），跨 12-16 16:3x–17:0x 窗**零重启**。ComfyUI 原生 history 为进程内存账，无 TTL 无定时剪枝（max_items 仅截读面不删内存账）＝进程不死条目不死。
2. **history 现值与检索**：1101＝73 条／2001＝12 条／3001＝35 条（GET /history?max_items=2000 现读）。对 `t-fdff484edff44bd1` 及其子串 `fdff484e` 三实例全量检索**零命中**。来件所引 HIST_TOTAL=11 与本域三面现值（73/12/35）不符＝该读数当非本域实例原生 history（候选源＝RoundAbout 网关面或某瞬时读数面，不替 A 侧钉死）。
3. **产物面窗口扫描**：`C:/Work/ComfyUI-cu130/ComfyUI/output` 全盘 stat，12-16 16:00–23:59 窗内 50 个落盘文件**全部**为本域分段测试探针产物（yue2/music3/krea2/qwen/latent 桥件等）；其中 **16:3x–17:0x 窗内零视频文件**；12-16 全天唯一新 mp4＝19:17 `video/MiniMax_H3_00496_.mp4`（本域 19 点段 t-split 测试，非 F-05）。
4. **计量册交叉**：本域分段网关计量册（facade_task_metering.jsonl）12-16 16:00–17:30 窗内 10 行全为短任务（最大 lat_s=15.7s）；**全册（12-15→今）零条 lat_s>300s 行**＝F-05（run_time_s=1398.693）从未进过本域门面（8080 /comfy/*）的账。
5. **RoundAbout 任务账**：三实例各带 RoundAbout 网关在岗（/health 直证），其 TaskStore 源码白纸**有意无持久化**（tasks.py:11「避免引入持久化依赖」）＝该面重启即清零，事后不可取证系设计语义非事故；board.json 缓存检索 fdff484e 零命中。
6. **本域门面 history 语义**：本域 /comfy/history（h_history）＝网关 JOBS 进程内存账（done/error 态），网关重启清零＝12-16 本域因分段上线多次换码重启，该面对 F-05 不可追溯同属设计语义白纸。
7. **INTK-0305 编号**：本域仓内全 grep 零在册＝该编号属 A 侧或他域册面，本域无对应清库机制可适用。

**Q-1 判定给值**：三面互洽（history 跨窗存活＋窗内 output 区零视频落盘＋计量册窗内零长任务）→ F-05 的 1398s 运行**未在本域三实例 ComfyUI 执行面上产出**（含 RoundAbout 直连任一路径——若真跑过，产物应落 output/video，窗内仍零 mp4）。「completed@100」信号源在引擎/B 状态面一侧，该宣称与本域产物面分歧＝D-4 双源分歧签名延续样本坐实，**非清库时序 vs 取件时刻假象**。A 侧随动建议改登：「F-05 消解候复测窗」依据不成立（非假象），应转「信号源定位」案（该 1398s 在哪台/哪面执行）。

## 字段四：钉值取证面（本回执原件）

现测时刻＝2026-12-17 01:3x HKT；读数面＝1101/2001/3001 GET /history 与 /system_stats 与 /view 探通、output 树 os.stat 全遍历、facade_task_metering.jsonl 16,518 行全册筛、RoundAbout custom_nodes 源码只读（config.py:267-268/store.py:36-53/tasks.py:11,43-49）。凭据面零明文沿册。可复核等价命令（本机可跑）：

    curl -s http://127.0.0.1:1101/history?max_items=2000 | python -c "import sys,json;print(len(json.load(sys.stdin)))"
    # output 窗扫＋计量册筛：见本回执字段三逐钉（脚本可应询提供）

## 字段五：Q-2 给值（产物持久化通道口径）

现势口径给值：

- **产物真值面**＝`C:/Work/ComfyUI-cu130/ComfyUI/output`（三实例同机共享同根·1101/3001 同 output 实证＝/view 同字节 200）。A 侧 /share/Container 扫的是 NAS 容器挂载，**不覆盖该 Windows 路径**＝「产物落盘位置不在 A 可见扫描面」的实底在此，非产物不存在。
- **RoundAbout 中转区**＝`.cache/outputs`（OUTPUT_DIR 未设＝缺省）＋OUTPUT_TTL 缺省 3600s sweep（config.py:268/store.py sweep）＝走该路产物 1 小时后被扫＝ephemeral 现状属实。
- **本域已具的 A 可读通道**：门面 `GET /comfy/view?filename=...&subfolder=...&type=output`（h_view 代理腿在册）＝A 侧按产物名经 8080 拉字节的通路**现成**，等价「presigned 直挂」的取件腿（按名点验形，禁扫盘沿册）。

取向给值（候裁非裁定）：本域**不反对**video 族以「门面 /comfy/view 取件＋A 侧 presign」为上线前置通道——零新构件、码面现成；另一可选＝output 区共享挂载（涉 NAS 侧挂载动作＝A 侧域）。两案取一即破「维持缩条申名」；定案涉跨侧契约随滚（API-DOC 提交/取件节）＝修法票归架构席另立，本回执不预设修法。若 A 侧维持 ephemeral 现状判定，本域销账口径＝video 族上线承诺前产物可取证性必须解决，认同来件转案方向。

## 字段六：效力域申明五行

一＝本席写权域止于本仓；二＝对 A 面一切路径零写申明、全程只读零开火；三＝跨仓投递归主理转递窗；四＝消费判据归 A 侧；五＝失效发现面各侧自负。**本域盲区申明**：F-05 那 1398s 实际在哪台/哪执行面跑完，本域三面证否本域三实例，但 A 侧/B 容器/引擎状态面的正向定位不在本回执射程。

## 字段七：依据链

①来件 INTK-0119 誊录件（.collab/inbox/EXT-2026-12-17-C-F05ARTIFACTEVIDENCE-v1.md）；②本回执字段三现测读数；③RoundAbout 源码锚（custom_nodes/ComfyUI-Roundabout：config.py:267-268、store.py:36-53、tasks.py:11）；④本域门面码锚（comfy_gateway.py h_history :2444-2450、h_view :2461、/comfy/view 注册 :4379）；⑤计量册 data/comfy-split-leg/facade_task_metering.jsonl 全册筛。

## 字段八：随件如实注

本域 12-16 起分段三段腿上线后，门面提交路（/comfy/prompt）账面完备（legs 面 T/D/V 逐段在册）；F-05 走非门面路恰使门面账、实例 history、output 区三面干净＝本对账反而坐实门面可取证性优于旁路。若 A 侧后续把 video 族提件收敛到门面路，产物可取证性（Q-2）与状态单一源（D-4 分歧）两患同解。来件字段八 P0 转发臂辨明（暴露者非成因者）本域无异议。

*回执＝主理现测（只读三面取证·零探针开火·2026-12-17 01:4x HKT）。INTK-0119 销账登记随本件。*
