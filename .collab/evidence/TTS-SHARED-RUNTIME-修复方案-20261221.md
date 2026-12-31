# TTS Shared Runtime 缺位修复方案（只读 investigate）

- 票：任务面板 #10・工程师席 investigate（software-team-engineer-2-2）
- 日期：2026-12-21
- 纪律：全程只读，零改动、零重启、零杀进程。本报告仅方案，执行候主理人/用户裁。

## 0. 一句话结论

**报错真因不是 runtime 损坏，而是宿主换代后 venv 血统失配**：`shared_legacy_t4` 是 12-01 在旧宿主 `ComfyUI-aki-v3.2` 下造的 venv，其 `runtime_metadata.json` 钉死 `source_python=C:\Work\ComfyUI-aki-v3.2\python\python.exe`；现宿主是 `C:\Work\ComfyUI-cu130\python\python.exe`（3.13.11）。插件 `runtime_is_ready()` 判据第 4 条要求「metadata 的 source_python 与当前宿主 python 恒等」，恒不满足 → 每次执行必抛 `Shared Runtime is missing or needs repair`。**改设置（自动安装开关）无效**——修复必须重装 runtime。

## 1. 报错判定逻辑（源码实读）

`custom_nodes/TTS-Audio-Suite/utils/runtimes/bootstrap.py`：

- `BOOTSTRAP_STRATEGY = "profile_packages_v6"`（第 19 行）
- `runtime_is_ready(profile)`（第 52 行起）四判据全真才 ready：
  1. `<runtime>/Scripts/python.exe` 在场
  2. `runtime_metadata.json` 的 `bootstrap_strategy == "profile_packages_v6"`
  3. metadata 的 `profile` 字典与当前代码 `asdict(RuntimeProfile)` **逐字段全等**
  4. metadata 的 `source_python` 与当前宿主 `sys.executable` **realpath 恒等** ← **本例唯一失配项**
- 任一判据假 → `ensure_runtime()` 抛 `RuntimeError("Shared Runtime is missing or needs repair. Enable 'Install shared runtime automatically' ... Runtime folder: ...")`（第 69 行）——即宿主 1101 history 三枚条目（9c8930e7/ef300e4a/5376721f）的同款报错文案。

`ensure_runtime` 文档注明：**「Generation only reuses prepared environments; missing/stale ones need repair.」**——生成期只复用、不安装。安装唯一入口＝`install.py` 的 `prepare_shared_runtime()`（第 1896-1913 行），且仅在 `runtime_settings.json` 的 `install_shared_runtime` 为真时执行。

## 2. 目录现况（只读实测）

`custom_nodes/TTS-Audio-Suite/runtimes/shared_legacy_t4/`：

| 项 | 读数 |
|---|---|
| 体积 | 205 MB |
| 结构 | 标准 venv 骨架：Scripts/（python.exe 等 17 项）、Lib/site-packages（26 项）、Include/、pyvenv.cfg、runtime_metadata.json |
| runtime_metadata.json | `bootstrap_strategy=profile_packages_v6`、`install_complete=true`、profile 21 包清单与代码 `profiles.py` 现值逐字段一致 |
| **失配项** | `source_python = C:\Work\ComfyUI-aki-v3.2\python\python.exe`（旧宿主）；`inherited_base_site_packages = C:\Work\ComfyUI-aki-v3.2\python\Lib\site-packages` |
| pyvenv.cfg | `home = C:\Work\ComfyUI-aki-v3.2\python`，`include-system-site-packages = false`，version 3.13.11 |
| `_tts_audio_suite_base_runtime.pth` | 内容＝`C:\Work\ComfyUI-aki-v3.2\python\Lib\site-packages`（指向旧宿主包目录） |
| venv python 实启动验证 | 可启动（3.13.11），site-packages 解析正确；numpy/transformers/soundfile/librosa/scipy/av/accelerate/diffusers/numba/conformer/x_transformers **全部可导入**（deps ok） |
| `shared_legacy_t4.previous` 备份 | 不存在（重装前置检查可通过） |
| 新宿主 | `C:\Work\ComfyUI-cu130\python\python.exe` 在场，3.13.11（与旧宿主同版本小位） |

**结论**：runtime 本身未坏（venv 可跑、包齐），坏的是「血统登记」——它是旧宿主的产物，插件判据不接受。属「needs repair」分支，非「missing」分支。

## 3. 设置面现况（只读实测）

- `user/__tts_audio_suite/runtime_settings_location.json`＝`{"user_directory": "C:\\Work\\ComfyUI-cu130\\ComfyUI\\user"}`（12-18 10:56，由 settings_api 启动时 `remember_user_directory()` 重写）
- `user/__tts_audio_suite/runtime_settings.json` **不存在** → `read_settings()` 缺省返回 `{"install_shared_runtime": True}`（settings.py 第 78-82 行）
- 即：**「Install shared runtime automatically」缺省为开**，报错文案里让用户去开这个开关属于误导——开关本来就开着，但生成期永不安装，只有 install.py 跑过才装。

## 4. 修复方案（最小动作序列）

### 判定：修复＝重装 runtime（非改设置）

理由链：
1. 判据 4（source_python 恒等）无法通过改设置满足——metadata 由安装时写入，唯一重写路径是 `install_runtime()` 完整重装。
2. `install_shared_runtime` 已缺省为真，改设置无增量。
3. 重装会自动处理全部连带项：新 venv 以 cu130 python 为基、新 metadata 记 `source_python=C:\Work\ComfyUI-cu130\python\python.exe`、新 `.pth` 指向 cu130 的 site-packages（`_inherit_base_site_packages` 以「含 torch 的 site-packages」为选择标准）。

### 动作序列

**方案 A（推荐）＝经 ComfyUI Manager 重装插件**
1. ComfyUI 1101 界面 → Manager → TTS Audio Suite → 重装/repair（Manager 以 ComfyUI 宿主 python 为解释器跑 install.py，`install_runtime` 见旧目录在场即 rename 为 `.previous` 备份后重建）。
2. 重启宿主（Manager 若要求）。
3. 验证：重跑 F-11R tts 工作流；或先只读核对 `GET /api/tts-audio-suite/runtime-settings` 的 `runtime_ready` 翻 true。

**方案 B（备选）＝命令行直接跑安装**
```
C:\Work\ComfyUI-cu130\python\python.exe C:\Work\ComfyUI-cu130\ComfyUI\custom_nodes\TTS-Audio-Suite\install.py
```
（需先关宿主以免文件锁；install.py 的 `prepare_shared_runtime` 会读缺省 True 并调 `install_runtime`。）

### 连带风险与注意

- **网络面**：重装需 pip 装 21 包＋`pip install --no-deps git+https://github.com/FushionHub/VibeVoice.git`。上次（12-01）成功记录显示当时 GitHub 直连 reset，走的是 `gh-proxy.com` 代理本地克隆。若本次 GitHub 直连仍不通，需预备代理/镜像路径（12-01 票 TK-ENV-20261201-2 有先例可查）。
- **磁盘面**：重装期间旧目录 rename 为 `.previous`（205MB）＋新目录（约 200MB＋），需约 0.5GB 余量；成功后旧备份自动删除。
- **权限**：全部动作在 `C:\Work\` 用户目录内，**无需管理员权限**。
- **重启宿主**：方案 A 按 Manager 提示重启；方案 B 必须先关宿主（venv 目录文件锁）再装再开。
- **不建议**手改 `runtime_metadata.json` 的 source_python 字段糊弄判据：venv 基座（home/Include/pth）仍指向旧宿主，判据 4 过了运行期也会因 base 包解析漂移再炸；且改元数据属伪造登记，违反本团登记面纪律。

## 5. 证据索引（全部只读取得）

- bootstrap.py 第 17-74 行（判据四条件与报错文案）
- profiles.py 全文（profile 现值，metadata 逐字段比对基准）
- installation.py 全文（install_runtime 备份/rename/失败回滚语义、`_inherit_base_site_packages` 选择标准）
- settings.py 第 78-82 行（缺省 True）、settings_api.py 全文（HTTP 面只读状态不装包）
- install.py 第 1896-1913 行（prepare_shared_runtime 唯一安装入口）
- runtime_metadata.json / pyvenv.cfg / .pth 实读；venv python 实启动验证；marker/备份目录在场性核查