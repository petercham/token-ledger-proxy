# TK-UNIGW-TSPLIT-20261216-1 — 通用族 T-split 三段拆兑现（TE 段上 T 宿主）

- 状态: closed（用户指令开工＝活体验证自证闭；无 A 侧复跑面＝对外报文零变化）
- 验收凭据（2026-12-16 晚）:
  - 守卫 67/0（T11a-f 七枚新钉）＋parity 51/0（P1 双钉滚值）。
  - 活体三段腿＝music3（T@2001 0.02s＋D@1101 3.06s＋B@3001 0.34s 出 flac）、
    krea2（T 3.12/D 20.52/B 0.52 出 1024png）、flux3-klein（T 2.87/D 22.83/B 1.14 出图）；
    计量收口行 legs 面首现三段形 [T,D,B]。
  - 兜底臂实弹直证两式＝seedvr2 r1：T 腿白跑后 D 提交 400（ConditioningLoader
    推定名未入库＝校验层 value_not_in_list）→Exception 族兜底→A/B 两腿出图；
    seedvr2 r2：cond_stale 自愈（旧 cond 配方覆写 None）→直落 A/B 两腿出图，
    T 宿主零触。
  - 不可表达族判据三式实钉＝ref 源共享（T11c）／D 保留节点被 carve 断供
    （T11e 分叉纠缠＝seedvr2 实弹形态）／无 cond 入边（indextts passthrough）。
- 决策依据: 用户指令（2026-12-16 晚，「分出来了 TE 段不就要在 2001 实例上跑吗」）＝C2 会签件 TK-F-20261126-3 会签①挂起的「T-split = separate ticket」正式开工。
- 判据账（全实测）:
  - 任务账本全册零 T 腿（20×[A@1101,B@3001]＋15×[full@1101]＋…）；2001（T 服务申报在册）整日空转。
  - TE 段耗时面值：h3 视频 11.5s／h3-t2i 5.2s／qwen-image 52.9s／krea2 2.5s 冷 0.75s 热／music3 9.7s／flux3-klein 1.4s。
  - 实弹验证（.scratch/SFFT→.scratch/SPLITPROBE-1216/tsplit_probe.py，music3 族）：T@2001＋D@1101＋B@3001 三段全 success，conditioning 桥（SaveConditioning→models/embeddings→ConditioningLoader 推定名回填）与 latent img 桥均通，出片 music3_00006.flac。

## 范围（只动 gateway/plugins/comfy_split/）
1. split_rules.py：桥家族册新增 cond 行（save=SaveConditioning / load=ConditioningLoader）；derive 增出 cond 切点面：采样器 id、positive/negative 入边源、conditioning 祖先闭包、跨界需断边清单；配方缓存结构版本号随滚（旧配方作废重推不迁移）。
2. comfy_gateway.py：新 run_generic_tsplit（三段腿）：
   - T 腿＝cond 闭包＋SaveConditioning×2（filename_prefix=conditioning/facade_<pid12>[_neg]）落 T 宿主（_aux_pick("T")，缺位不猜）。
   - cond 桥搬运＝沿用 _run_h3_three_leg 在册机制逐字（output/conditioning/facade_<pid12>[_neg]_00001_.safetensors → models/embeddings/facade_<pid12>[_neg].safetensors，推定名点验、禁扫盘）。
   - D 腿＝apply_a＋剔 cond 闭包＋ConditioningLoader 回填（conditioning_name=推定名.safetensors）＋采样器 positive/negative 重接线＋断 T→latent 跨界边。
   - B 腿＝现 img 桥 apply_b 不动。
   - 腿形账 legs 面＝T@<vport>,D@<vport>,B@<vport>；桥件收口清理（同 h3 律）。
3. 分派规则：kind_task=split 的通用配方，若采样器入边含 conditioning 且 T 服务宿主在册且三实例 SaveConditioning/ConditioningLoader 在册 ⇒ 三段；任一不满足 ⇒ 现两腿 generic_ab 兜底（现语义零破坏）。h3 三段腿、passthrough 语义、路由册一律不动。

## 验收（活体）
- 守卫自测全绿＋parity P1/P2 滚钉。
- /comfy/prompt 投 music3 与 qwen-image：计量收口行 legs 面呈三腿；2001 history 见 SaveConditioning 真执行（非全缓存）；B@3001 出音/图。
- 兜底臂：人为摘 T 宿主申报 → 自动退两腿 generic_ab、任务照常出。

## 不动面
路由册、expose 臂、upload 路、h3 三段腿、passthrough 判定闸。
