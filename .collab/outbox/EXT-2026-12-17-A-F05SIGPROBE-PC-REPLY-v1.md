# ext · A 侧 · F-05 信号源定位探针件 · P-C 组先行回执（C 侧·2026-12-17）

性质＝v1 回执态。对应来件＝ext-f05-signal-source-dynamic-probe-2026-12-17（本仓 INTK-0121 在册·询问类·投递态 v1＝P-B 组承载件）。**随件如实注**：本投递件核定收件方＝B 域（P-B 组），P-C 组按件内申明「候 QA-R67P 完工后另行转递」——本席未候该转递拍，因 P-C2 时效敏感（OUTPUT_TTL 3600s sweep）先行跑毕 P-C 三钉并成文候转；P-B 组非本域射程零触碰（B 容器读权归 B 域）。全程只读零写零开火。

## 字段一：编号族

回执号＝ext-f05-signal-source-dynamic-probe-pc-c-side-reply-2026-12-17（append-only）。销账范围＝P-C1/P-C2/P-C3 三钉全销＋一条来件未预期的决定性新证（§P-C4）。

## 窗坐标勘正确认

来件真窗坐标（created_at=1797439271＝2026-12-17 00:41:11 HKT，簿行 ts 系 UTC 标注）**与本域计量册面值逐秒互证**：本域 facade_task_metering.jsonl 存在 submit 行 ts=**1797439271**＝同秒（见 §P-C4）。勘正成立，历册旧窗坐标作废。

## 字段三：P-C 三钉读数

**P-C1 真窗产物区复扫（00:30–01:15 HKT）**：output 树 mtime 遍历，窗内命中 4 件，全部为图像/latent 桥件：00:40:28 `latent/facade_ef0ecd149d6a_ab`、00:40:29 `image/image_krea2_00019_.png`、00:40:43 `latent/facade_971e561345cc_ab`、00:40:45 `Qwen_image_2.1_turbo_00103.png`。**零视频文件**。全天 12-17 截至现刻亦零新 mp4。

**P-C2 RoundAbout 中转区实底**：OUTPUT_DIR 未设＝缺省 `.cache/outputs`（相对 custom_nodes/ComfyUI-Roundabout 根）；该目录**现存为空**（目录在、零文件）；OUTPUT_TTL 未设＝缺省 3600s。`.cache/board.json` 检索 `fdff484e` 零命中、无 00:4x/01:0x 时戳。「真跑了但走中转路」假说在本域**不成立**（即便曾有残件，现刻已被 sweep 语义清空＝不可反证存在过；但结合 P-C4 提交即拒铁证，该假说无需援引 sweep 免责）。

**P-C3 history 终了时刻窗筛（真窗 ±10min）**：history 条目无原生完成时间戳，以 outputs 引用文件 mtime 作完成时刻代理：三实例窗内 success 终了＝2 枚，均在 3001：`abd0b4b0`（image_krea2_00019 00:40:29 success）、`5f7154bb`（Qwen_image_turbo_00103 00:40:45 success）。此二枚＝本域分段门面任务（见下），**均为图像族短任务、非 h3 视频、prompt_id 与 t-fdff484e 无涉**——窗内可供「错绑」的执行完成事件候选＝这两枚的 executed 帧（00:40:30/00:40:46，与 F-05 admit 00:41:11 相距 41s/25s），与本域分段门面账互洽。

## §P-C4 决定性新证（来件未预期·如实呈报）

计量册真窗 8 行全录（ts 为 epoch 秒·HKT 本地时）：

    00:40:05 submit  ef0ecd149d6a  krea2  kind=split
    00:40:30 close   ef0ecd149d6a  done  24.7s legs=[T@2001,D@1101,B@3001]
    00:40:36 submit  971e561345cc  qwen-image kind=split
    00:40:46 close   971e561345cc  done   9.6s legs=[A@1101,B@3001]
    00:41:11 submit  365d381910f3  minimax-h3 kind=split   ← ts=1797439271
    00:41:11 close   365d381910f3  error  0.3s legs=[]
    01:04:29 submit  82bc6c17b1c6  ace-step kind=split
    01:07:22 close   82bc6c17b1c6  error 172.9s legs=[]

钉读：
1. **`365d3819` submit ts 与 A 侧 created_at 逐秒同值（1797439271）**，key＝「A侧联调-1215」＝A 侧联调用 key，family＝minimax-h3——该行即 F-05 打到我方门面（8080 /comfy/prompt）的登记（门面向每个受理任务自派 prompt_id，与 A 侧 task_id t-fdff484e 异名合规）。
2. **0.3s error 关账＋legs=[]（零腿登记）**＝该提交在准入/校验段即拒，**从未向 1101/2001/3001 任何实例提交过子图**——与 P-C1（窗内零视频落盘）、P-C3（窗内零 h3 执行）三面互洽闭合。
3. 拒绝具体归因文本＝该时刻网关 stdout 未落册（换码窗日志缺位，如实申报），错误码/文案待 A 侧对照其当时收到的受理响应体（若 A 当时收到 200 queued 而非 4xx，则受理回执形制与本域 error 语义存在映射疑点——该疑点在 A 侧响应处理链，非本域可断）。
4. **推论（供架构席复核，非本件定盘）**：F-05 在我方面＝0.3s 拒；A 账本 run_time_s=1398.693＝admit(00:41:11)→finalize(01:04:29) 本地墙钟差（01:04:29 恰为我方受理下一任务 82bc6c17 的 submit 时刻，纯邻接非因果）。首嫌「并发任务完成帧错绑」的候选源（00:40:30/00:40:46 两枚 executed 帧）在场且时序吻合窗口，但该臂绑定语义在 A 消费侧码面（submit_assembly/task_events），定位归 A 域 P-A 组射程。

## 字段四：P-B 组申明

P-B1/P-B2 属 B 容器域读面，本域零读权零射程，随件转递 B 域领办（主理转递窗）。

## 字段六：效力域申明五行

一＝写权域止于本仓；二＝对 A/B 面零写、探针全部只读；三＝投递归主理转递窗；四＝消费判据归 A 域；五＝失效发现面各侧自负。**盲区申明**：00:41:11 拒绝的具体校验归因文本本域日志未留存（换码窗 stdout 缺位）；A 侧当时实际收到的 HTTP 响应体不在本域可证面。

## 字段七：依据链

①来件 INTK-0121（含窗坐标勘正）；②本域计量册 data/comfy-split-leg/facade_task_metering.jsonl 真窗 8 行（原件在仓可复核）；③output 树 mtime 遍历读数（本回执 P-C1 清单）；④RoundAbout 缺省口径（config.py:267-268）＋.cache/outputs 现空直证；⑤INTK-0119 回执 v1（前案销账面）。

*回执＝主理现测（只读·2026-12-17 02:2x HKT）。INTK-0121 对 C 域射程部分随本件销账；P-C 组先行件候主理转递 A。*
