# SHEETSAGE2-T2 回流件：下载 sheetsage2 并登记权重表

- 席位：工程师席（sheetsage-t2）
- 日期：2027-01-01
- 依据：`.collab/architect/SHEETSAGE2-ALIGN-20270101.md` §3（下载程序）+ §2 写域表；T1 前置已完成（RoundAbout HEAD `0560e001b63e103ede42dd5bbefccad61fcf2152`，上游 `a538aaa` + 保全重放，判读 BUILD——执行首步现读复核一致）。
- 回流类型：**完成**。

## 1. 下载前守卫（现读）

- `df -k` 目标卷 C:：总 `1,999,164,412` KiB，已用 `1,776,489,360` KiB，**可用 `222,675,052` KiB（= 228,059,253,248 字节 ≈ 228 GiB）**。
- 阈值：须 > 1,386,868,122 字节（文件本体）；设计 §3.2 另要求 ≥ 3 GiB（含断点重下余量）。实测可用空间两线均远超，守卫通过。
- 目标目录 `C:/Work/Projects/token-ledger-proxy/models/audio_encoders/` 执行前已存在（含占位 `put_audio_encoders_here`），目录内无 `sheetsage2_bf16.safetensors` / `.part` 残留；两登记表均无既有 sheetsage 条目（grep 零命中），无 ADOPT 跳过情形。
- RoundAbout 执行前 `git status --short`：仅 3 个未跟踪 `.bak-*` 件，无已跟踪改动（`weights.yaml` 干净基线）；本仓 `mmd_weights.yaml` 无未提交改动。

## 2. 下载执行

- 源：hf-mirror 一次成功，**尝试次数 1**，未用 ModelScope 备用源；未走 `gateway/weights.py` 执行下载。
- 命令：`curl -L -C - --retry 5 --retry-delay 10 -o .../sheetsage2_bf16.safetensors.part https://hf-mirror.com/Comfy-Org/YuE2/resolve/main/audio_encoders/sheetsage2_bf16.safetensors`
- 耗时约 37 秒，curl 退出码 `0`，进度 100%（1.29G）。

## 3. `.part` 双验（实测值）

| 项 | 期望 | 实测 | 判定 |
|---|---|---|---|
| 大小 | 1,386,868,122 字节 | `1386868122 bytes` | ✓ 恰等 |
| SHA-256 | `5fd960ce3df281e3f3a889d174584d88f96247711480cf96377b12d7e8b6adc5`（LFS oid） | `5fd960ce3df281e3f3a889d174584d88f96247711480cf96377b12d7e8b6adc5` | ✓ 恰等 |

双验通过后 `mv .part sheetsage2_bf16.safetensors`。

## 4. 最终落盘

- 路径：`C:/Work/Projects/token-ledger-proxy/models/audio_encoders/sheetsage2_bf16.safetensors`
- 大小：`1,386,868,122` 字节；`.part` 无残留（`grep -c part` = 0）。
- 下载后 C: 可用空间现读：`221,317,968` KiB（较下载前减少 `1,357,084` KiB，与文件占用一致）。

## 5. 登记一：RoundAbout `weights.yaml`（仅工作树改动，未提交、未推送）

音乐段（现行 185 行 `# ---------- 音乐档 ...`）末条 `yue2_3b_int8_convrot.safetensors`（原 206–210 行）之后追加 5 行，字段命名/缩进与同类条目一致。`size_gb: 1.39` 为十进制 GB 口径（文件头 11 行口径：1,386,868,122 ÷ 10⁹ = 1.387 → 1.39；非 GiB 口径 1.29）。

改前（文件尾）→ 改后：

```diff
     repo: Comfy-Org/YuE2
     path: checkpoints/yue2_3b_int8_convrot.safetensors
     size_gb: 3.96
+  - file: sheetsage2_bf16.safetensors
+    dir: audio_encoders
+    repo: Comfy-Org/YuE2
+    path: audio_encoders/sheetsage2_bf16.safetensors
+    size_gb: 1.39
```

`git diff -- weights.yaml` 实测：`@@ -208,3 +208,8 @@`，仅 +5 行，索引 `465ebde..42596c8`。

## 6. 登记二：本仓 `plugins/comfy_split/mmd_weights.yaml`（只改不提交）

yue2 两条 checkpoint（原 108–109 行）之后追加一行，无 `kind` 键（`AudioEncoderLoader` 不在 `_MODEL_KIND` 七键内，缺位不猜）：

```diff
   - {file: "yue2_3b_bf16.safetensors", family: yue2, kind: checkpoint}
   - {file: "yue2_3b_int8_convrot.safetensors", family: yue2, kind: checkpoint}
+  - {file: "sheetsage2_bf16.safetensors", family: yue2}
   - {file: "z_image_int8_convrot.safetensors", family: z-image, kind: unet}
```

`git diff -- plugins/comfy_split/mmd_weights.yaml` 实测：`@@ -107,5 +107,6 @@`，仅 +1 行，索引 `9bb863c..5d8edca`。文件行尾保持全 CRLF（112 行 CRLF、0 裸 LF），无混排。

## 7. YAML 解析验证

py-base-cu130 解释器 `yaml.safe_load` 两文件均通过：`weights.yaml` 共 35 个 `files` 条目、末条为新增 sheetsage 条目；`mmd_weights.yaml` 共 82 个 `weights` 条目，yue2 三条依次为 `yue2_3b_bf16` / `yue2_3b_int8_convrot`（均带 `kind: checkpoint`）/ `sheetsage2_bf16`（无 kind）。

## 8. 两仓 git status 现读（执行收尾）

RoundAbout（`C:/Work/ComfyUI-cu130/ComfyUI/custom_nodes/ComfyUI-Roundabout`）：

```
 M weights.yaml
?? models.local.yaml.bak-BREGSYNC-1217
?? models.local.yaml.bak-TK-PORT-1
?? models.yaml.bak-TK-WS-1
```

确认：`weights.yaml` 仅工作树改动（` M`，未暂存、未提交、未推送）；其余 3 个未跟踪 `.bak-*` 为执行前既存件，本票零触。

本仓（`C:/Work/Projects/token-ledger-proxy`）：

```
 M plugins/comfy_split/mmd_weights.yaml
?? .collab/architect/SHEETSAGE2-ALIGN-20270101.md
?? .collab/eng/SHEETSAGE2-INVEST-20270101.md
?? .collab/eng/SHEETSAGE2-T1-return-20270101.md
```

确认：`mmd_weights.yaml` 未提交（` M` 工作树改动）；其余未跟踪件均为 T1/架构席既存件，本票零触；本票新增的仅本回执件（`.collab/eng/`，回执除外域）。

## 9. 写域自证

写域仅三处：`models/audio_encoders/`（下载落盘）、RoundAbout `weights.yaml`（工作树）、本仓 `mmd_weights.yaml`（未提交）+ 本回执件。无提交、无推送，未改其它任何文件。

投递前对账：本件未引用 claim-commitment-governance claim-register 实例件内主张（无对账槽行可查），登记此例外随件。
