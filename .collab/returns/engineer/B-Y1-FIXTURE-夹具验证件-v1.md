# B-Y1-FIXTURE 夹具验证件 v1（工程席 engineer-3·2026-12-15）

票＝终局验收黄格 Y1 闭合（ComfyUI 端到端"成功形态"缺夹具）。本件＝夹具验证件＝零产码/零申报/零 config 改动。全部直证物留册 `.scratch/B-Y1-FIXTURE/`。

## 一、object_info 现读选点依据

- 经 8080 在册门面前缀 `GET /object_info`（带自造测试 key）＝200／3,960,077 字节＝宿主 A（1101）实际节点面＝**1826 个节点类型**（册＝object_info_1101.json）。
- QA 旧夹具的 `Delay` 节点不在场（缺失确认＝前案 outcome=error 根因复述无误）。
- 在场轻量候选点名现读：`EmptyImage`（required＝width/height/batch_size/color 四 INT 参＝零模型零显存）＋`SaveImage`（required＝images+filename_prefix）＝纯 CPU 合成链＝GPU 负担最小形态；对比 EmptyLatentImage→KSampler 系（需 checkpoint 装载＝显存重）不选。
- 选定夹具＝`EmptyImage(8×8,batch1,color=红) → SaveImage(prefix=B-Y1-FIXTURE/by1)`＝fixture-minimg.json 留册。

## 二、key 面（DECISIONS:877 先例·阅后即焚已兑现）

- 自造 raw key（secrets 24byte hex）＝fp8 **54f06e1a**；种双册＝data/auth-keys.json＋data/comfy-split-leg/facade_keys.json（label＝"B-Y1夹具测试(阅后即焚)"）。
- 种前 sha256 留册＝preseed-sha256.txt：auth-keys `723194b78814276f…501b0e`／facade_keys `d48ff5c1d615f49a…0a226`（两份 preseed 副本同册）。
- 用毕还原＝preseed 副本回写→postseed-sha256.txt **逐字节恒等**（diff 空＝SHA256-IDENTICAL-TO-PRESEED）。
- 焚后反证＝同 key 再打 `/history`＝**401**（key 已从两册摘净实锤）；testkey.txt 明文行已焚（只留 fp8 登记）。

## 三、可复跑两笔正格读数

| 笔 | prompt_id | POST /prompt | /history/<pid> | /queue | metering submit/close |
|---|---|---|---|---|---|
| 1 | 4b9310d6027d4184bf135c00b3a7ddc0 | 200 | **status_str="success" completed=true** outputs＝by1_00001_.png（8×8） | 空队不卡 | submit wf_sig=82414c827d31e45e／**outcome="done"** lat_s=1.8 legs=[["full",1101]] |
| 2 | d7d1a0774b5c4106b34c2327047c1ca0 | 200 | **success/completed=true** outputs 同形 | 空队 | submit（同 wf_sig）／**outcome="done"** lat_s=0.5 legs=[["full",1101]] |

- 对比 QA 前案：outcome=error→本夹具两笔均 **outcome=done**＝Y1"成功形态"夹具成立。
- GPU 三腿现势＝1101/2001/3001 system_stats 均 200（夹具落点 legs 面值＝full@1101）。

## 四、账本两行直证＝一格兑现一格落空（如实呈·非缺陷断言）

1. **comfy 计量两腿行 ✓**＝data/comfy-split-leg/facade_task_metering.jsonl 新四行（两笔各 submit+close＝上行表列引原文在册）。
2. **内核账本 requests-2026-12-15.jsonl 新行 ✗（落空）**＝该日册现读＋grep 三册（requests/gate-events/rejects）对两 prompt_id 与 fp 54f06e1a 全部 **0 命中**。
   - 现读归因（只读代码不修）＝collector_proxy.py do_POST :2271-2285＝门面前缀（/prompt 等九枚＝config business_gate.route_prefixes）命中 handler 门后走 `_gate_dispatch`＝进程内分发**零 recorder.write**；`self.recorder.write(rec)`（:2508）只在 `/v1/chat/completions|/v1/messages` 记账腿在场。do_GET 面同形（透传 GET 零记账＝:2576 注释白纸"pass-through GETs never account"）。
   - 即＝**comfy 门面流量的计量真源＝服务腿 facade_task_metering.jsonl（已兑现），内核 requests 账本按现码设计不记 /prompt 笔**。票面"内核账本新行"预期与现码行为不符＝属**预期形制差**非路径缺陷；若验收要内核侧一行，需另拍票（记账腿扩面）＝本席只呈不改。

## 五、Y1 判定建议

- 夹具本体＝正格收口两笔复跑稳定＝Y1 可转绿（成功形态夹具已在册可复跑：fixture-minimg.json＋本件读数）。
- 附带一条＝把"内核账本新行"验收措辞滚成"comfy 计量 submit/close 两腿行"（现码唯一真源），或另立扩面票二择一，归主理/架构裁。

## 六、留册清单（.scratch/B-Y1-FIXTURE/）

fixture-minimg.json／object_info_1101.json／submit1-raw.txt／submit2-raw.txt／history1-1..6.json／history2-1.json／queue-after1.json／testkey.txt（明文已焚）／auth-keys.json.preseed／facade_keys.json.preseed／preseed-sha256.txt／postseed-sha256.txt。
