# G5 两样本逐行对拍账（直投串行基线 vs 分段网关样本 · 2026-12-20 深夜）

工序＝用户指定形制：先按原始 ComfyUI 工作流**串行直投**取 WS 全程记录做样本，
再与**分段（经网关）**样本逐行核对聚合 WS 的一致性。

## 一、样本与凭据闭环

- 样本一（基线）＝同一份 H3 i2v 整图（video_minimax_h3_i2v.json·快照归一
  link 形制）**不经网关直投 comfy-V6（127.0.0.1:3001）**，clientId＝
  `g5-base-direct-20261220`，pid 58a75593…＝三段录流拼接（主窗 20 分钟未满收
  口＝任务在跑非丢帧＝DiT 在 24GB 档 V6 上实测 ~210s/步）＋尾窗两段续挂同
  cid 收流＝尾窗2 见 `execution_success` 终帧（end_seen=true）＝任务成功收口。
  - 帧件＝`G5BASE-direct-frames-20261220.jsonl`（72 帧）＋
    `G5BASE-direct-tail-20261220.jsonl`（11 帧）＋
    `G5BASE-direct-tail2-20261220.jsonl`（41 帧）＝合计 124 帧。
  - 勘正在册＝录流器首跑 t+15.4s "EOF"＝夹具 socket timeout 误记（已修
    settimeout(None)＝G5BASE 直跑无此病）。
- 样本二（分段）＝G5REC 跑3＝同图经网关 8080 提交，pid d9ac8537…，67s 收口
  （metering close 行在册）＝件 `G5REC-wsframes-20261220.jsonl`（3 帧＋EOF）。
- 凭据＝label `g5-base-20261220`（fp 5b05ded7）双册种→跑→**双册 burn＋复验
  401＋裸 key 件删＋`ls` 现读 GONE 直证**（ZHICAI10 教训＝焚删必现读复验）。

## 二、逐行对拍账（帧型计数＝直投 vs 分段）

| frame_type | direct | split | delta |
|---|---|---|---|
| status | 5 | 1 | −4 |
| execution_start | 1 | 1 | 0 |
| execution_success | 1 | 1 | 0 |
| execution_cached | 1 | 0 | **−1** |
| executing | 26 | 0 | **−26** |
| executed | 1 | 0 | **−1** |
| progress | 14 | 0 | **−14** |
| progress_state | 60 | 0 | **−60** |
| __binary_preview__（opcode 2 JPEG 预览帧） | 14 | 0 | **−14** |

直投 progress 原生样本＝`{"value":1..20,"max":20,"prompt_id":…,"node":"10119"}`
＝逐段原生 value/max 带 node 形制（等价律承诺的上游应见面）。

## 三、对拍判读

1. **会话边界两帧族对位等价**＝execution_start/execution_success 各恰一枚
   （网关合成＝pid 重映射后与直投原生对位）＝WSEQUIV 合成面直证绿。
2. **段图事件面整段缺失坐实量化**＝直投侧 116 枚任务事件帧
   （cached1+executing26+executed1+progress14+progress_state60＋preview14）
   分段侧**零到达**＝违等价律现网级＝BRIDGECID 票现损面的定量账
   （此前只有"零段帧"定性＝本笔起有逐型缺额账面）。
3. **status 差值判读**＝直投 5 枚＝宿主连接初始＋队列态随发；分段 1 枚＝网关
   会话边界枚（段级 status 属抑制闭集五枚＝设计内）＝差值合法非违例。
4. **新差异线（preview/二进制帧族）**＝aiohttp 桥订阅腿
   `msg.type != TEXT → continue`＝宿主二进制 preview 帧（14 枚）被桥静默丢弃
   ＝等价律下第二缺面＝**并入 BRIDGECID 案呈架构席裁定**（票现面未覆盖此帧族
   ＝G-B 夹具与 G-G5 判据需否扩 preview 面对象归票权席位裁）；
   progress_state 同族读数（preview 中间态 JSON 帧）亦零到达＝同因。

## 四、性能侧事实（非对拍面·顺带在册）

同图串行直投 V6（24GB 档）DiT ~210s/步＝整任务 ~65 分钟 vs 拆分链 67s＝
分段安置（D 腿在 4090 高速档＋T/V 并行分腿）收益直证。

## 五、去向

- 本账入 BRIDGECID 案证据链（票 TK-DEF-BRIDGECID-20261220-1＝候签节点 1→3
  产品/QA 签齐后走账）＝preview 差异线随回执呈架构席。
- G-G5 复跑判据建议扩项（呈票权席）＝`frame_type_counts` 含 executing/
  progress/executed 各 ≥1 **＋ progress_state/preview 面对象裁定**。
