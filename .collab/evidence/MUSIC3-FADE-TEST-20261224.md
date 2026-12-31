# MUSIC3 结尾淡出处置验证报告（2026-12-24）

席位：music47-fade-test（真机测试席）
任务：解决 60s 版 music3 结尾突兀问题——验证 fade-out 处置
分支：**ffmpeg 分支**（Phase 1 定谳宿主无 fade 节点，零生成）

---

## 0. 背景（已定谳，勿重证）

- 60s 版：prompt_id d62e6da1，产物 `C:\Work\ComfyUI-cu130\ComfyUI\output\audio\audio_minimax_music3_00028.flac`，时长 59.988753s。
- AR 跑满 1501/1501（撞 decode_limit 硬切，非 stop_token 自然收尾），零填充 ≈0%，用户听感全程正常、仅结尾突兀。
- 模板：`C:\Work\ComfyUI-cu130\ComfyUI\custom_nodes\ComfyUI-Roundabout\workflows.local\audio_minimax_music_3.json`（11 节点）。

---

## 1. Phase 1：只读核查（节点事实与接线）

### 1.1 模板接线（现读模板 JSON 逐行核对）

| 节点 | class_type | 关键入边 / 值 |
|---|---|---|
| 6 | UNETLoader | unet_name=minimax_music3_dit_fp16.safetensors |
| 7 | CLIPLoader | clip_name=minimax_music3_text_encoder_pruned_int8_convrot.safetensors |
| 8 | VAELoader | vae_name=minimax_music3_dav.safetensors |
| 13 | MiniMaxMusic3TextEncode | clip←[7,0]；模板内 caption="" / lyrics=""（真实文本在上游证据件，本轮不生成，故未引用） |
| 10 | ConditioningZeroOut | conditioning←[13,0] |
| 15 | EmptyMiniMaxMusic3LatentAudio | seconds=120.0（模板值） |
| 9 | KSampler | seed=0 / steps=30 / cfg=1.7 / sampler_name=euler / scheduler=simple / denoise=1.0 |
| 12 | VAEDecodeAudio | samples←[9,0]，vae←[8,0] |
| 42 | VAEDecodeAudioTiled | samples←[9,0]，vae←[8,0]；tile_size=1536 / overlap=64 |
| 43 | ComfySwitchNode | on_false←[12,0]（VAEDecodeAudio），on_true←[42,0]（VAEDecodeAudioTiled），**switch=false** |
| 35 | SaveAudio | **audio←[43,0]**（经 ComfySwitchNode，switch=false 时取 12 VAEDecodeAudio 分支），filename_prefix=audio/audio_minimax_music3 |

结论：SaveAudio 的 audio 入边来自 **43 ComfySwitchNode**，不是 12 或 42 直连；switch=false 时实际走 **12 VAEDecodeAudio** 分支。

### 1.2 宿主 fade 节点有无

- `C:\Work\ComfyUI-cu130\ComfyUI\comfy_extras\nodes_audio.py`（36111 字节，2025-10-16）：grep -i "fade" → **零命中**；无 `class AudioFade`、无 `fade_out` 入参。
- 全仓 grep：`class .*fade` 于 `comfy_extras` → 零命中；`fade_out` 于 `comfy_extras` + `custom_nodes`（.py）→ 仅 TTS-Audio-Suite 引擎内部局部变量 / 配置键（如 `fade_out_ms`、`fade_out = torch.linspace(...)`），**无任何 ComfyUI 节点类**。
- 结论：**宿主无 fade-out 节点**（无类名 / INPUT_TYPES / OUTPUT_TYPES 可写）。按任务二选一规则，禁走生成分支，改走 ffmpeg 分支。

### 1.3 ffmpeg / ffprobe 在 PATH

- `where ffmpeg` → `C:\Work\AI-Service\ffmpeg\bin\ffmpeg.exe`（另有 WinGet Gyan.FFmpeg 6.1.1 副本）。
- `where ffprobe` → `C:\Work\AI-Service\ffmpeg\bin\ffprobe.exe`。
- ffmpeg 可用，ffmpeg 分支可执行，无需安装任何软件。

---

## 2. Phase 2：ffmpeg 分支执行读数（零生成）

### 2.1 源文件核对（生成前）

| 项 | 读数 |
|---|---|
| 源路径 | `C:\Work\ComfyUI-cu130\ComfyUI\output\audio\audio_minimax_music3_00028.flac` |
| 源字节 | 6489146 |
| 源时长 | 59.988753s（ffprobe） |
| 源编码 | flac / 44100 Hz / stereo |
| 源 md5 | `63959a413c988f626d4743fad135c4a2` |

### 2.2 命令原文

```bash
ffmpeg -y -i "C:\Work\ComfyUI-cu130\ComfyUI\output\audio\audio_minimax_music3_00028.flac" -af "afade=t=out:st=58.0:d=2.0" -c:a flac "C:\Work\ComfyUI-cu130\ComfyUI\output\audio\audio_minimax_music3_00028_fade.flac"
```

- 退出码：0；耗时 59.98s 全程转码（speed 805x）。
- 淡出参数：`afade=t=out:st=58.0:d=2.0`——自 58.0s 起 2.0 秒淡出至静音，覆盖结尾硬切段（59.988753s 终点）。

### 2.3 淡出副本核验（生成后）

| 项 | 读数 |
|---|---|
| 副本路径 | `C:\Work\ComfyUI-cu130\ComfyUI\output\audio\audio_minimax_music3_00028_fade.flac` |
| 副本字节 | 6459914（源 6489146，-29232 字节，淡出段能量降低所致） |
| 副本时长 | 59.988753s（与源一致，afade 不改时长） |
| 副本编码 | flac / 44100 Hz / stereo |
| 副本 md5 | `2b8bc96ea560acceac02d525dd9b828b` |
| 源 md5 复核 | `63959a413c988f626d4743fad135c4a2`（未被改动） |

### 2.4 零生成声明

本轮未向 `http://127.0.0.1:1101/prompt` 投递任何 prompt，未走网关，未杀/启/重启任何进程，未改动模板文件或任何代码。写面仅：本报告 + 淡出副本。

---

## 3. 处置可行性结论

1. **宿主无 fade 节点**：若要把淡出收进工作流（插入节点而非事后处理），须另立票新增自定义节点（或改用 ComfyUI 既有音频处理节点——本轮只读核查未见候选类名），本轮不施工。
2. **ffmpeg 处置可行**：`afade=t=out:st=58.0:d=2.0` 一步生成可听副本，时长/采样率/声道不变，源文件零改动；2.0 秒淡出覆盖 58.0–60.0s 硬切段，技术上足以消除硬切突兀感。
3. **参数可调**：淡出时长 / 起点可按听感微调（本轮按任务给定 st=58.0 / d=2.0，未自调）。
4. **听感栏：待用户判**（禁自评）——请用户试听 `audio_minimax_music3_00028_fade.flac` 结尾是否仍突兀，再定是否采纳为处置口径。

---

## 4. 交付物清单

- 本报告：`.collab/evidence/MUSIC3-FADE-TEST-20261224.md`
- 淡出副本：`C:\Work\ComfyUI-cu130\ComfyUI\output\audio\audio_minimax_music3_00028_fade.flac`（md5 `2b8bc96ea560acceac02d525dd9b828b`）
- 未 commit（按纪律）。
