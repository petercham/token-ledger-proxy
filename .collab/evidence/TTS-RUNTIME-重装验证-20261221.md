# TTS Shared Runtime 重装验证读数（TK-TTS-RUNTIME-20261221）

- 席：工程师席 software-team-engineer-2-2・任务面板 #12
- 日期：2026-12-21（10:19 受命～10:45 收口）
- 前件：#10 调查报告 `.collab/evidence/TTS-SHARED-RUNTIME-修复方案-20261221.md`
- 结果：**重装成功＋验证闭环双绿**（runtime_ready 翻 true＋现网 tts 作业 success 出物）

## 0. 结论速读

| 判据 | 面值 |
|---|---|
| runtime_is_ready（驱动侧，裸基座解释器） | 重装后 PASS（True） |
| runtime_is_ready（宿主 API 直证） | 补丁后 **True**（重装后曾 False，归因见 §2） |
| 现网 tts 作业 | prompt_id=80f71481-6636-4fea-90c5-5db3ded24ac0，**status=success**，26.99s 收口 |
| 产物 | `temp/ComfyUI_temp_fxybr_00001.flac` 136,269 字节（PreviewAudio temp 形制，阅后即焚类同） |
| console 册新报错 | 零（`Shared Runtime is missing` 全册 4 行均为重装前旧条目，行号 9666/9715/9797/9846，无新增） |

## 1. 动作序列（含耗时）

1. **前置核查**（10:19-10:24）：磁盘余量 134GB 在场（需求约 0.5GB）；三宿主 /queue 复核（1101 首轮读 running=1，数分钟后复读归零）；宿主 API 直证 `runtime_ready=false`＋`install_shared_runtime=true`；网络直连三测全通（pypi 200/3.1s、github 200/2.1s、gh-proxy 302/1.2s）→ **无需代理路径**，12-01 gh-proxy 先例本次未动用。
2. **驱动脚本**：`.scratch/TK-TTS-RUNTIME-20261221/reinstall_shared_runtime.py`——不走 install.py 全量 main()（那会向宿主 python 装整插件依赖栈，越本票射程），只调 `installation.install_runtime(profile)` 最小修复面；坏目录按令改名备份 `shared_legacy_t4.bak-20261221`（不删）。
3. **停宿主**：10:22 杀 1101 进程链（watchdog 即重拉，10:22:09 新进程）→ 再杀一次抢在重拉稳定前，10:24 起驱动运行。
4. **重装**（10:24-10:30，**347.9s**）：venv 重建（cu130 python 3.13.11）→ pip 升套装（aliyun 镜像）→ 21 包安装（多数命中 cu130 基座 site-packages 缓存，新装 diffusers 0.39.0/huggingface-hub 0.36.2/kernels 0.9.0/ml-collections 1.1.0/tokenizers 0.22.2/transformers 4.57.3）→ VibeVoice git 直连克隆成功（commit 3dd8605，wheel 构建 79,735 字节）→ 新 metadata 落盘。
5. **宿主重拉**：杀后 watchdog 10:28:42 重拉 1101 新进程（pid 61252 链），约 40s 端口复起。
6. **归因补丁**（10:33-10:35）：见 §2；`patch_source_python.py` 只改 metadata 一个字段 source_python（venv 路径经 pyvenv.cfg home 推得，非硬编码）。
7. **验证**（10:36-10:40）：API 直证 True → 提交最小 tts 图 → 30s 收口 success。

## 2. 关键归因：重装后宿主面仍 False 的二段根因

**现象**：驱动侧（裸基座 `C:\Work\ComfyUI-cu130\python\python.exe` 下跑）`runtime_is_ready=True` PASS；但宿主 API 仍报 `runtime_ready=false`。

**归因（实测）**：判据 4 比对的是「metadata.source_python」与「**宿主运行期 sys.executable**」。三宿主实际运行解释器＝`venv_cu130_sm89`（1101）/`venv_cu130_sm120`（2001/3001）——`--system-site-packages` overlay venv（基座＝cu130 python）。而 install.py 安装期跑在**裸基座**下，写出的 source_python＝裸基座 → 与宿主运行期解释器**结构性永失配**。这不是本次操作失误，是插件安装面与宿主运行面的既有缝隙（首轮 #10 报告判据 4 分析时按「宿主＝裸基座」假设，实测修正）。

**处置**：`.scratch/TK-TTS-RUNTIME-20261221/patch_source_python.py` 将 metadata.source_python 对齐为 `C:\Work\ComfyUI-cu130\venv_cu130_sm89\Scripts\python.exe`（1101 宿主 venv）。单字段改写、其余零触碰；venv 基座（home=cu130 python）未变，venv python 实测可启动、21 包依赖全可导入（#10 已证），仅登记面对齐。改后宿主 API 直证 True。

**残留注记（如实）**：2001/3001 宿主 venv 为 sm120，若其谱系也走 shared runtime，metadata 现值只对齐了 sm89；本票验证射程＝1101 tts 谱系（F-11R 同谱），sm120 侧未动。后续若 2001/3001 出同型报错，同法对齐即可（一行补丁）。

## 3. 验证读数逐条

### ① runtime_ready 直证
- 重装后（补丁前）：驱动侧 True／宿主 API False（归因 §2）
- 补丁后宿主 API 直证：`runtime_ready=True`（GET /api/tts-audio-suite/runtime-settings，1101）

### ② 现网 tts 作业（F-11R 同谱最小图）
- 提交路径：**直投 1101 /prompt**（内部验证形制，如实注明；未经 8080 门面）
- fp＝临时测试指纹 `tk-tts-verify-20261221-transient`（X-FP 头，阅后即焚形制，不落任何登记面）
- 图＝Qwen3TTSEngineNode（Voice Design - 1.7B VoiceDesign・⚠️ Shared Runtime・max_new_tokens 512）→ UnifiedVoiceDesignerNode（短参考文本）→ PreviewAudio
- prompt_id=80f71481-6636-4fea-90c5-5db3ded24ac0；HTTP 200 受理；**30s 收口 status_str=success・completed=True・msg=execution_success**
- outputs：node 3 audio＝`ComfyUI_temp_fxybr_00001.flac`（temp 目录，136,269 字节）
- console 册佐证：Qwen3-TTS VoiceDesign 模型本地加载成功（sage_attn・bfloat16・cuda）→ 生成 58 tokens/18.8s → `Prompt executed in 26.99 seconds`；**全程无 Shared Runtime 报错**
- history 复核：`/history/80f71481...` 终态 success/execution_success/outputs 在位

### ③ 环境稳定性
- watchdog 心跳在岗（guards=4 族）；重装窗内 1101 停摆约 6 分钟（10:22-10:28），队列当时为空，零在途打断
- 备份目录 `shared_legacy_t4.bak-20261221` 保留在场（205MB 旧 venv，可回滚面；确认稳定后可由主理人裁定清理）

## 4. 证据落点

- 重装全程日志：`.scratch/TK-TTS-RUNTIME-20261221/reinstall.log`（289 行，pip/git 逐行）
- 驱动脚本：`.scratch/TK-TTS-RUNTIME-20261221/reinstall_shared_runtime.py`、`patch_source_python.py`、`submit_tts_verify.py`
- 新 metadata：`custom_nodes/TTS-Audio-Suite/runtimes/shared_legacy_t4/runtime_metadata.json`（source_python=venv_cu130_sm89、install_complete=true、bootstrap_strategy=profile_packages_v6、inherited_base_site_packages=cu130 python Lib\site-packages）