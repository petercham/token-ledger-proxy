三问判词摘要：①漂移严重——停步帧差 168～848 帧、跨宿主波形 corr≈0、TE conditioning 公共前缀 99.89% 不等（max abs diff 156.0），幅度随 seed/文本变化且方向可反转，不可预测；②引擎侧，非权重——两宿主同一物理文件（inode 与 sha256 `010b7416…52014` 相同，无 sm 变体），漂移来自 bf16＋int8 反量化与 SDPA 后端按架构分化的数值路径；③属于正常——「推理引擎跨架构执行不可复现」机制现象，权重损坏与分段缺陷均排除（分段臂 T=sm120/D=sm89 与全量 2001 波形 corr 0.99998315～0.99999667）。

# 回流件：TE-SM-DRIFT-NATURE-DETERMINATION-20261226（架构席只读定谳）

- 席位：架构席（只读定谳席）· 日期：2026-12-26
- 纪律：全程只读；零改代码、零改配置、零重启/杀进程、零提交生成任务、零发请求。唯一写件＝定谳报告与本回流件。
- 交付件：`.collab/evidence/TE-SM-DRIFT-NATURE-DETERMINATION-20261226.md`

## 完工清单

- §一 三问判词（严重 / 引擎侧非权重 / 正常机制现象，排除权重损坏与分段缺陷）。
- §二 实测量化表：两轮三臂（seed 314159：611 vs 779 帧、臂1↔臂3 corr 0.99998315/rel_l2 0.005813；seed 271828：468 vs 1145 帧、臂1↔臂3 corr 0.99999667/rel_l2 0.002582）、串行复测（seed 777 差 609 帧、seed 424242 差 364 帧方向反转）、TE-only 残差（公共前缀 99.89% 不等、max abs diff 156.0、mean 0.7236）、生图 TE 对照（99.9957% 不等、max 0.854492）；停步口径（日志末值 −2、25 fps）全篇统一。
- §三 权重同源性：`models/text_encoders` 符号链接至 `gateway/models/text_encoders`，inode `26177172834123406` 相同，9,196,611,886 B，sha256 `010b7416d2336a08c711bc22ee65849c9623069ddb7d89bec011a75699e52014` 两路径相同；两宿主日志加载行同路径；find 零第二副本、无 sm 变体；`__metadata__` `{comfy_model: minimax_music3_text_encoder, format: pt}`；648 张量 BF16 167 / U8 161 / F32 160 / I8 160，含 `lm_head_pruned` 与 `weight_scale`（int8 convrot 形制）。
- §四 引擎侧机制：`MiniMaxMusic3TextEncode`（`comfy_extras/nodes_minimax_music.py:10,34-41`）→ `ar.py:234 generate` / `:262` 唯一 `torch.Generator`（`derive_seed` blake2b 纯函数）/ `:42` `torch.multinomial` / `:293` stop_token 判定；SDPA 优先级 `comfy/ops.py:70-75`（FLASH>CUDNN>EFFICIENT>MATH）＋ `:83-85` 小输入直通；量化 `minimax_music.py:70-74` → `ops.py:1454` `mixed_precision_ops` / `:1494-1511` `CastBiasWeightContext`；`attention.py:972-975` small_input → `attention_pytorch`；因果链 logits 漂移 → top-k 边界翻转 → AR 分叉。
- §五 判词与边界：三分判表；「可跑但不可复现」依据；未证项 6 条（反向隔离 T=1101/D=2001 未做；臂1↔臂3 残差未拆分 DiT/V/浮点；反量化 kernel 逐位结果未证；SDPA 后端实际命中未证；命令行参数原文未证；同宿主新鲜重跑可复现性未证）。

## 自证

- 零明文 key：报告与回流件无任何 key 字样（仅指纹口径未引用）。
- 零改代码/配置：仅只读 Read/Grep/Bash（ls/stat/sha256/只读解析 safetensors 头）。
- 两件文件字节数汇报前 Bash 复验（见完工通知）。
