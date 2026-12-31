# 架构回流件：TE 权重量化供给与跟进时序（只读定谳）

> **三问判词摘要：(a) 配套 TE 权重量化跟进「很晚」不成立——首批量化 TE 权重与 DiT 同日 2026-02-20、int8_convrot TE 与 DiT 同日 2026-09-09（滞后 0 天，批量提交粒度）；minimax_music3 TE（int8_convrot）与 DiT（fp16）同提交 2026-09-09，且 TE 已量化而 DiT 未量化，方向相反于叙事。(b) 很多 TE 无量化变体在 blueprint 引用面成立：19 家族中 10 家族（53%）仅见全精度/无精度标记变体（名单见证据件 §3），但「未引用」≠「未供给」——本机已下载子集有 9 个 blueprint 未引用的量化 TE 文件，pack 全貌未证。(c) 代码入口早于与权重供给晚于可同时成立（quant_ops 2025-10-28 → 量化 TE 权重 2026-02-20 → int8_convrot 代码 2026-06-25 → int8_convrot 权重 2026-09-09），但本轮实测两层均非「晚」；此前判词错误层 = 以入口层日期判供给层时序（入口≠供给）。**

## 交付

- 证据件：`.collab/evidence/TE-WEIGHT-QUANT-SUPPLY-TIMING-20261226.md`（家族盘点表 23 唯一 TE 权重、日期对照表、锚点、6 项未证清单）
- 本回流件：`.collab/returns/architect/TE-WEIGHT-QUANT-SUPPLY-TIMING-20261226-arch-return.md`

## 关键数字

| 指标 | 数值 |
|---|---|
| blueprints TE/CLIP 唯一权重文件名 | 23（量化标记 10、无标记 13） |
| 首批量化 TE 权重 | 2026-02-20（`5fb8f06`），与首批量化 DiT 同批，滞后 0 天 |
| 首批 int8_convrot TE 权重 | 2026-09-09（`54e03f5`），4 个 TE vs 8+ 个 DiT，同批，滞后 0 天；差异在广度 |
| minimax_music3 TE vs DiT | 同提交 2026-09-09；TE `int8_convrot`、DiT `fp16` |
| 无量化变体家族 | 10/19（blueprint 面）；clip_g / SD3 / llama / Hunyuan TE 零引用；MXFP4 全仓零命中 |
| 入口层 | quant_ops 2025-10-28（`8817f8f`）；int8_convrot 代码 2026-06-25（`1a510f0`） |

## 边界遵守

- ComfyUI 仓只读：仅 `git log/-S/--diff-filter=A/show` 与 grep/python 解析，未改文件、未动进程、未提交 prompt。
- 本仓仅新建上述两件落盘文档，未改代码/配置/自测。
- 本机 `gateway/models/text_encoders/` 与 `ComfyUI/models/text_encoders/` 仅列文件名（19 文件），未读任何 key/密钥文件；已声明子集 ≠ 供给全貌。
- 官方 pack 内容不在仓内，pack 内时序/清单一律记「未证」，未以文件名推断 pack 内部事实。

## 诚实保留

- 批量提交粒度：2026-09-09 一次入仓 20+ 模板，仓内历史无法区分同一提交内各权重的 pack 实际发布时间；「同批」是 blueprint 入仓口径，不是 pack 上传口径。
- 无精度标记 TE 文件内部精度未核（未读权重头）。
