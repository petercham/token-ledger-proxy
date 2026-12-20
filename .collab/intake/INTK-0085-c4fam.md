# EXT-A3-C4FAM-FAULTS-v1 · A→C 四族复测 C 侧故障格知会件（候人递）

- 发面＝A 主理窗 · 2026-12-14 · 对侧＝002 统一 C
- 依据＝A 侧 QA 复测判词（仓内 C4FAM-retest-acceptance.md＝链 e08bf99）＝四族经 A 直发腿端到端复测所得
- 性质＝知会＋请核＝以下三格均在 C 侧实体面（A 零涉＝A 侧残格 A 自修另链）

## 一、故障格三枚（具名读数）

**N1 · 生视频＝weights_not_registered（minimax_h3 权重未注册）**
- A 直发 /v1/videos 受理格已开（前轮 503 no_capacity 已消）＝实际拒点＝502 backend_error 体具名 `weights_not_registered`，指向 minimax_h3 权重未注册。
- 请核＝002 C 上 minimax_h3 视频权重注册态（装载/注册工序是否随 C 整合遗漏）。

**N2 · 生音乐＝C 执行格 error**
- A 受理绿→任务在 C 侧 history（pid ae99f0a7）status=error＝C 执行失败（A 侧结算已可收＝同窗生语音 12s completed 直证结算腿端到端通）。
- 请核＝该 workflow 在 002 ComfyUI 段执行失败原因（权重/节点/显存）。

**Y2 · 生图 size 语义失配（前轮随登复现）**
- A 提交 size=256x256→C 实出图 1024×1024。A 侧透传链已坐实无染（parse_size 现算 (256,256) 在场）。
- 请核＝C 模板/工作流是否固定分辨率覆写 size 入参。

## 二、A 侧配套（不涉 C 动作，知会）

- A 已修结算订阅腿鉴权（rev60 现网生效＝裸打 401/带真 token 101 差分在册）；A 侧残格（订阅断连循环、产物落桶）A 自开修票链处置中＝处置完 A 会再跑四族复测，届时 N1/N2/Y2 若已除＝A 侧复测件可作 C 侧验收参照。
- 计量腿（/ledger-metering）开键仍候 A 侧凭据裁定＝与本案无关各自推进。

## 三、期望回面

- 三格各自处置态（已修/在修/非问题＋理由）＝人递回执即可；A 侧将随回执滚复测排程。
