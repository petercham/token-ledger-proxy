# 回流件 TE-SM-NURSERY-THREEWAY-20261226

## 结论：三臂全绿（停步发散复现，臂 3 与臂 1 近同源）

新儿歌文本、seed 271828、参数逐字不变的三臂同源对照三臂各恰好一次提交、零重试、零进程操作全部完成。
TE 跨 sm 停步发散复现（468 帧 vs 1145 帧）；臂 3 与臂 1 相似度与上一轮同量级且更近
（corr 0.99999667、相对 L2 0.002582）。唯一需如实登记的偏离：臂 3 的 T 腿节点 13 命中 2001
执行缓存（臂 1 同图刚跑过），TE 未在本轮重新实跑——探针 scalar 与 D 图 seconds 仍三方吻合，
DiT 隔离结论不受影响；证据件 §五、§七第 4 条已登记。

## 三臂关键读数

| | 臂 1 全量 2001 | 臂 2 全量 1101 | 臂 3 分段 8080 |
|---|---|---|---|
| prompt_id | `b241419c-3b0a-4246-a036-196c4854eb81` | `8be836d1-8f04-4587-8190-f3aecf78de19` | `7a04272531534328b3d3e3efcf1da740` |
| 停步帧（AR 末值 − 2） | 468 帧（末值 470） | 1145 帧（末值 1147） | 468 帧（探针 scalar 18.72 = 468/25） |
| ffprobe 时长 | 18.715283 s | 45.789751 s | 18.715283 s |
| 产物 | `audio_minimax_music3_00014.flac`（1928357 B） | `audio_minimax_music3_00015.flac`（4293856 B） | `audio_minimax_music3_00016.flac`（1927184 B） |

- 臂 3 腿级 pid：T→2001 `a09f979d-883f-41d6-9936-d99a49e6d90b`；
  D→1101 `62f83638-9588-43f5-b19f-637edda4fd14`（节点 15 `seconds` 字面量 18.72）；
  V→3001 `653e9bcf-b874-4b0e-b300-c63e2126e2f6`；探针 9121 scalar `[18.72]`。
- 波形对照（`wave_compare_3way.txt`）：臂1↔臂2 corr -0.00061351、相对 L2 1.269142、采样 0 发散；
  臂1↔臂3 corr 0.99999667、相对 L2 0.002582、首个 >1%·max 发散 717534（16.270612 s）；
  臂2↔臂3 corr -0.00059499、相对 L2 1.625080、采样 0 发散。
- 三臂图 sha256 一致：`3e23898fc6a0d4b2d033e4b3ee9cafff3097d0d7d6b66ffebdc7a8791562b70b`。
- 前置门：8080 `/health` 200、三宿主 `/system_stats` 200 且队列全空；cond_cache 提交前
  entries=4，提交后 entries=5（新增 sm120 `15.seconds=18.72`）。

## 落盘文件

- 证据件：`.collab/evidence/TE-SM-NURSERY-THREEWAY-20261226.md`
- 留存目录：`.scratch/TE-SM-NURSERY-THREEWAY-20261226/`（三臂图、三枚产物字节核对一致、
  三臂 history 快照、`gateway_history_arm3.json`、`wave_compare_3way.txt`、提交受理记录与脚本）
- 本回流件：`.collab/returns/engineer/TE-SM-NURSERY-THREEWAY-20261226-return.md`

零明文 key：8080 key 仅进程内按指纹 `514c6a7e` 解析放请求头，未回显/写入/落盘。
