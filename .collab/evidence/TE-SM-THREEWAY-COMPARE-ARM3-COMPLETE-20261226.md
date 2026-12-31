# TE-SM-THREEWAY-COMPARE-ARM3-COMPLETE-20261226：分段臂补全（TE-SM-THREEWAY-COMPARE §六未证项 1 闭合）

- 席位：工程师席（真机验证席）· 日期：2026-12-26
- 纪律：只跑测试、只写证据；零改代码/模板/配置，零重启、零杀进程、零 /free、零 git。
  恰好 1 次提交、零重试。8080 key 仅进程内按指纹 `514c6a7e` 从 `data/direct-keys.json`
  解析放请求头，任何明文 key 未回显/写入/落盘；本报告只提指纹。
- 前置依据：`.collab/evidence/TE-SM-THREEWAY-COMPARE-20261226.md`（臂 1 全量 2001、臂 2 全量 1101
  已产出；臂 3 当时 `submit_rejected`）。本票补齐分段臂第三枚产物并做三路两两波形对照。

## 一、前置门（全部通过）

| 门 | 现读 |
|---|---|
| 提交图 sha256 | 三臂图（`graph_arm1_full_2001.json` / `graph_arm2_full_1101.json` / `graph_arm3_split_8080.json`）现算一致：`7770f036bcf7ab322e95d6ccfbf32f8f72a1655a4bcdc463c82d3566d20c6022`；基底图 `.scratch/MUSIC3-SPLIT-SCALAR-RETURN-VERIFY6-20261225/submit_graph.json` 现算 `1d7d457413d99b07e5174819b22fa81f0956aa346aa01531d1663e0f06e06f0f` |
| seed | 节点 13 与节点 9 均 `314159`；节点 15 `seconds=["13", 1]` 连线态；其余参数与基底逐字相同 |
| 8080 `/health` | HTTP 200 `{"ok":true}` |
| split_switch | `gateway/plugins/comfy_split/plugin_declaration.json` 现值 `{"value": true}` |
| 三宿主队列 | 2001 / 1101 / 3001 `GET /queue` 均 200，`queue_running` 与 `queue_pending` 全空 |
| 2001 探针 | `GET /object_info/SaveScalarProbe` HTTP 200 |
| nvidia-smi（仅记录，VRAM 地板已退役不作门槛） | GPU0 RTX PRO 5000 72GB Blackwell total 73415 / used 43954 / **free 28260 MiB**；GPU1 RTX 4090 total 24564 / used 5220 / **free 18919 MiB** |
| cond_cache 现状 | `.work/comfy-split-leg/cache/cond_cache/index.json` entries=3（`aff769867b128b4d35e8943b`、`7f902746f35511494fb11b9e`、`2a89b75336ee5c5e6e48dbae`（sm120，scalars `15.seconds=31.28`））——本图 seed 314159 经 8080 从未成功跑过，预期未命中；提交后三宿主关键节点 13/9/15/12 均无 `execution_cached` 命中（§三），证实未命中侧、T 腿实跑。提交后 index entries=4，新增 `de11ec83da89e2f034c7e9d5`（sm120，scalars `15.seconds=24.44`）——本笔 cond_cache 写回已落（解耦修复在岗） |

## 二、唯一提交与三源终态复核

- 提交：`python .scratch/TE-SM-THREEWAY-COMPARE-20261226/submit_arm.py arm3_split_8080 8080 --gateway`
  （图 `graph_arm3_split_8080.json`，经 8080 门面 `/comfy/prompt`）。
  HTTP 200，lat 0.018 s，**prompt_id = `5f47ef1565514e99b8f031c2cbefa0c3`**。
  受理记录 `.scratch/TE-SM-THREEWAY-COMPARE-20261226/submit_arm3_split_8080.json`（240 B）；
  原臂 3 拒发受理记录已备份为 `submit_arm3_split_8080_old_rejected.json`，零覆盖。
- 网关终态（鉴权 `GET /comfy/history/{prompt_id}`，单次现读定谳）：
  `status.status_str="success"`, `completed=true`；**`close.outcome="done"`**；
  outputs 仅节点 35：`audio_minimax_music3_00013.flac`（subfolder `audio`）。
  快照 `.scratch/TE-SM-THREEWAY-COMPARE-20261226/gateway_history_arm3.json`（3001 B）。
- 三宿主 history（按腿级 prompt_id 定位，门面 pid 在宿主侧无条目属预期）：
  三腿均 success / completed=true；关键节点 13/9/15/12 全部未命中 `execution_cached`
  （仅加载器节点 6/7/8 命中）；腿间时间戳接续：T 腿 start 1798276635259 → D 腿 start
  1798276653544 → V 腿 start 1798276664135，与分段时序一致。

## 三、legs / 探针 / seconds / 产物（判据全数落账）

| 判据 | 读数 |
|---|---|
| legs（预期 `[["T",2001],["D",1101],["B",3001]]`） | 网关 history `close` 面只落 `outcome=done`，不回显 legs 数组；legs 归属以三宿主腿级图现读定谳：T 腿图含节点 13 + SaveScalarProbe 9121（2001，pid `937b7759-f713-41d7-9ba6-74cc7e0afe06`）；D 腿图含节点 9 + 15 + SaveLatent 9001（1101，pid `31e0f80b-bdda-41b9-9ec2-30f6dc299ac2`）；V 腿图含节点 12 + 35（3001，pid `10a64e06-23ec-4e67-b507-43a3ff171626`）。三腿节点集互斥且合集覆盖原图关键节点 ⇒ legs 与预期一致（未命中侧，无命中侧例外） |
| 2001 探针 9121 `scalar` | **`[24.44]`**（history 输出）——与臂 1 全量 2001 的 seconds 24.44 同值 |
| 1101 D 图节点 15 `seconds` 字面量 | **`24.44`**（history 图内联字面量，seed 314159，`execution_cached` 仅 `["6"]`） |
| 产物 ffprobe | flac，44100 Hz，2 声道，**duration 24.439002 s**，size **2564371 B** |
| AR 停步帧 | 2001 `c2001-console.log` 本笔 T 腿 AR 末值 **613** → 实际帧数 **611**（末值 −2）→ 611/25 = **24.44 s**，与 ffprobe 24.439002（差 0.001 s）及 seconds 24.44 吻合 |
| 产物落点 | 源 `C:/Work/ComfyUI-cu130/ComfyUI/output/audio/audio_minimax_music3_00013.flac`（2564371 B）→ 留存 `.scratch/TE-SM-THREEWAY-COMPARE-20261226/arm3_split_8080.flac`（2564371 B，字节一致） |

## 四、三路两两波形对照

度量脚本：`.scratch/TE-SM-THREEWAY-COMPARE-20261226/compare_waves.py`（ffmpeg 解码 mono
float32 44100 Hz，公共重叠段；Pearson 互相关、相对 L2 差、首个 `|a−b|>1e-3` 与 `>1%·max` 发散点）；
原始输出 `wave_compare_3way.txt`。采样量：臂 1 1077760（24.439002 s）/ 臂 2 1373696
（31.149569 s）/ 臂 3 1077760（24.439002 s）。

| 对 | overlap | Pearson 互相关 | 相对 L2 差 | 首个超阈值发散点 |
|---|---|---|---|---|
| 臂 1（全量 2001, sm120） vs 臂 2（全量 1101, sm89） | 1077760 采样（24.439 s） | 0.00231212 | 1.287772 | `>1e-3` 与 `>1%·max` 均采样点 0（0.000000 s） |
| 臂 1（全量 2001, sm120） vs 臂 3（分段 T=2001/D=1101/V=3001） | 1077760 采样（24.439 s） | **0.99998315** | **0.005813** | `>1e-3` 采样点 **426**（0.009660 s）；`>1%·max` 采样点 **166766**（3.781542 s） |
| 臂 2（全量 1101, sm89） vs 臂 3（分段 T=2001/D=1101/V=3001） | 1077760 采样（24.439 s） | 0.00232462 | 1.582177 | `>1e-3` 与 `>1%·max` 均采样点 0（0.000000 s） |

## 五、结论

1. **分段臂补全完成（原证据 §六未证项 1 闭合）**：正常分段（T=2001 / D=1101 / V=3001）唯一一次
   提交即成功，`close.outcome=done`，产物时长与臂 1 全量逐字相同（24.439002 s），探针 scalar
   与 D 腿 seconds 字面量同为 24.44，AR 停步帧 611 与臂 1 一致。
2. **分段臂波形与臂 1（TE 同源 sm120）近同源**：corr 0.99998315、相对 L2 仅 0.0058，
   首个 `>1%·max` 发散点在 3.78 s——即 T 腿在 sm120 上的 conditioning 轨迹与全量 2001 逐字
   同源，DiT 从 sm120（臂 1）换到 sm89（臂 3 的 D 腿）只产生缓慢渐进的小幅漂移，不改停步帧、
   不改时长。**「TE 与 DiT 跨 sm 分段」在波形层面已完成对照**：跨 sm 的 DiT 漂移被本对照
   **隔离并量化**（相对 L2 0.0058 量级），而停步帧与首采样级发散全部归 TE 段。
3. **DiT 跨 sm 贡献被分离**：三对对照构成闭环——臂 1↔臂 2 与臂 2↔臂 3 自采样 0 起全发散
   （corr≈0.002），与臂 3 的 TE 同源性（T 在 2001）一致；臂 1↔臂 3 高相关直接证明
   「同 TE、仅 DiT 跨 sm」的残差仅为 0.58% 相对 L2。原证据 §五第 2 条「DiT 采样漂移未被单独
   隔离」的未证项现已补上隔离证据：DiT 跨 sm 贡献 ≤ 0.005813 相对 L2 且不触停步。
4. **cond_cache 侧**：本笔提交前未命中（T 腿实跑）；提交后 index 新增本图指纹条目
   （`de11ec83da89e2f034c7e9d5`，sm120，scalars 24.44），写回解耦在岗的第三枚真机证据。

## 六、未证项

1. 本对照只隔离了「同 TE、DiT 跨 sm」的残差；「同 DiT、TE 跨 sm」的反向隔离（T 在 1101、
   D 在 2001 的分段）未做——需另票。当前能证：TE 跨 sm 决定停步与首采样发散；DiT 跨 sm
   仅产生 ≤0.0058 量级渐进漂移。
2. 臂 1↔臂 3 的残差来源未逐项归因（DiT 采样漂移 vs V 腿 3001 解码差异 vs 浮点累积），
   本票只给总残差读数，不拆分。
3. 网关 history `close` 面不回显 legs 数组；legs 归属本票以三宿主腿级图现读定谳
   （§三），非网关自报字段。

## 七、留存清单（`.scratch/TE-SM-THREEWAY-COMPARE-20261226/`）

- `arm3_split_8080.flac`（2564371 B，分段产物留存）+ `wave_compare_3way.txt`（1165 B，三对原始输出）
- `submit_arm3_split_8080.json`（240 B，唯一提交受理）+ `submit_arm3_split_8080_old_rejected.json`（240 B，原拒发受理备份）
- `gateway_history_arm3.json`（3001 B，鉴权网关终态快照）+ `history_2001_T_arm3.json`（2815 B）/
  `history_1101_D_arm3.json`（2681 B）/ `history_3001_V_arm3.json`（2327 B）（三腿宿主快照）
- `verify_arm3.py`（3528 B，三源复核脚本，无 key 明文）；`compare_waves.py` / `submit_arm.py` 沿用原留存
