# LLM 其余模型迁移引用面盘点（只读）

- 盘点时间：2026-12-30 21:21:57 +08:00
- 盘点范围：`C:/Work/LLM/models/` 全部顶层目录；`C:/Work/LLM/Basalt/launch/*.json`、`C:/Work/LLM/Strata/` 全部 `*.json`/`*.bat`（含 `localappdata/Strata/launch/` 与 `procs/`）、`C:/Work/LLM/Basalt/` 除 launch 外的 `*.bat`/`*.json`/`*.py`、`C:/Work/LLM/` 根 `*.bat`/`*.json`；本仓 `gateway/`、`plugins/`、`tests/`、`docs/` 及根目录 `*.py/*.json/*.bat/*.md`（未扫 `models/`、`.git/`、`.collab/`、`.archive/`、`.work/`）；在用进程（Win32_Process）；C 盘剩余空间。
- 方式：只读现读，未读权重文件内容，未改任何文件、未启停任何进程。
- 结论口径：「在用」= 现役进程命令行指向，或现役启动链（`start-basalt.bat` 默认钉死配置 / `start-strata.bat` 默认配置）指向。「引用」含备份/历史件，逐项标注现役/备份/运行态残留。

## 一、盘空间现读

| 项 | 值 |
|---|---|
| C 盘已用 | 1877.71 GiB |
| C 盘剩余 | 28.84 GiB（30,969,933,824 字节） |
| `C:/Work/LLM/models/` 总计 | 88 个文件，314,773,841,593 字节（≈293.26 GiB） |
| `C:/Work/Projects/token-ledger-proxy/models/llm/` 现有 | 仅 `Basalt-pack/` 两件（glimmer 主包 17,437,003,994 B + DFlash 19,307,681,444 B，共 36,744,685,438 字节） |

**关键约束**：C 盘剩余 28.84 GiB 小于任一未迁顶层目录的体积（最小的 `Muse-Glimmer-1.5-30B-NVFP4-assistant` 1.74 GiB 除外）。任何「先复制、实证后删原位」的迁移都需先确认目标盘空间或改用同盘 rename 式搬迁；本报告不作空间裁定。

## 二、模型总表

| # | 模型（顶层目录） | 文件数 | 总字节 | 当前是否在用 | 依据 |
|---|---|---|---|---|---|
| 1 | `Basalt-pack/`（4 件 .basalt） | 4 | 158,770,737,264 | **部分在用**：DFlash 件已迁新位并在用；其余 3 件在旧位被 7 件 launch 配置引用 | 在用进程 PID 106876 `--model .../models/llm/Basalt-pack/Muse-Glimmer-1.5-30B-NVFP4-DFlash.basalt`；`C:/Work/LLM/models/Basalt-pack/` 中 DFlash 旧件仍保留（回滚件） |
| 2 | `Qwen3.8-Flash-Next/`（GGUF + mmproj + mtp/rt） | 10 | 85,349,095,718 | **不在用（现役进程无）**；备机链在用：`llm-strata`（enabled=0）→ `start-strata.bat` → `localappdata/Strata/launch/iq3_s-128k.json` 指向本目录 | 进程清单无 strata.exe；`config.json` guard `llm-strata` enabled=0 |
| 3 | `Muse-Glimmer-1.5-30B-NVFP4/`（原始 safetensors 仓） | 53 | 34,859,717,784 | **不在用**：无任何配置引用本目录；与 Basalt-pack 同名 .basalt 为不同格式 | 全部引用面扫描零命中本目录路径 |
| 4 | `Qwen3.6-27B-MTP-GGUF/` | 1 | 17,106,773,120 | **不在用** | 全部引用面扫描零命中 |
| 5 | `Qwen3.6-27B-GGUF/` | 1 | 16,817,244,384 | **不在用** | 全部引用面扫描零命中 |
| 6 | `Muse-Glimmer-1.5-30B-NVFP4-assistant/` | 19 | 1,870,273,323 | **不在用** | 全部引用面扫描零命中 |

注：`Muse-Glimmer-1.5-30B-NVFP4/` 53 件中，顶层 18 件 17,430,148,363 字节（5 个 safetensors 分片 + 配置/分词器），`.cache/huggingface/` 35 件 17,429,569,421 字节，其中 7 个 `*.incomplete` 未下载完残件 17,429,563,919 字节——`.cache` 是否随迁需另裁（见 §五）。

`Basalt-pack/` 子项：`Muse-Glimmer-1.5-30B-NVFP4.basalt` 17,437,003,994（2026-12-23 02:00:03）；`Muse-Glimmer-1.5-30B-NVFP4-DFlash.basalt` 19,307,681,444（2026-12-23 02:40:02）；`Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S.basalt` 87,641,785,313（2026-12-16 02:18:37）；`Qwen4-35B-A3B-NVFP4.basalt` 34,384,266,513（2026-12-14 22:43:02）。

### 完整目录树（相对路径 / 字节数 / 修改时间；`.cache` 仅列路径，字节见 §二注）

**Basalt-pack/**

| 相对路径 | 字节 | 修改时间 |
|---|---|---|
| Muse-Glimmer-1.5-30B-NVFP4.basalt | 17,437,003,994 | 2026-12-23 02:00:03 |
| Muse-Glimmer-1.5-30B-NVFP4-DFlash.basalt | 19,307,681,444 | 2026-12-23 02:40:02 |
| Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S.basalt | 87,641,785,313 | 2026-12-16 02:18:37 |
| Qwen4-35B-A3B-NVFP4.basalt | 34,384,266,513 | 2026-12-14 22:43:02 |

**Qwen3.8-Flash-Next/**（10 件，85,349,095,718 字节）

| 相对路径 | 字节 | 修改时间 |
|---|---|---|
| IQ3_S/Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-00001-of-00002.gguf | 55,481,752,424 | 2026-11-02 11:49:26 |
| IQ3_S/Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-00001-of-00002.gguf.done | 107 | 2026-11-02 11:50:00 |
| IQ3_S/Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-00001-of-00002.gguf.meta | 17 | 2026-11-02 11:39:22 |
| IQ3_S/Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-00002-of-00002.gguf | 22,880,138,432 | 2026-10-26 21:41:01 |
| IQ3_S/Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-00002-of-00002.gguf.done | 105 | 2026-11-02 11:39:27 |
| mmproj-Qwen3.8-Flash-Next-BF16.gguf | 907,543,008 | 2026-10-26 21:13:41 |
| mmproj-Qwen3.8-Flash-Next-BF16.gguf.done | 73 | 2026-10-26 22:40:31 |
| mtp/rt/dense.bin | 116,099,072 | 2026-11-04 06:38:17 |
| mtp/rt/dense.txt | 1,880 | 2026-11-04 06:38:17 |
| mtp/rt/experts.bin | 707,788,800 | 2026-11-04 06:38:16 |

注：IQ3_S 子目录合计 83,617,662,885 字节（55,481,752,424 + 22,880,138,432 + 107 + 17 + 105 = 83,617,662,885，闭合）。

**Qwen3.6-27B-GGUF/**：`Qwen3.6-27B-Q4_K_M.gguf` 16,817,244,384（2026-11-13 22:30:50）。

**Qwen3.6-27B-MTP-GGUF/**：`Qwen3.6-27B-Q4_K_M-MTP.gguf` 17,106,773,120（2026-11-14 02:22:20）。

**Muse-Glimmer-1.5-30B-NVFP4/**（53 件，34,859,717,784 字节；顶层 18 件 + `.cache/huggingface/` 35 件）

顶层：`.gitattributes` 1,570；`chat_template.jinja` 17,034；`config.json` 93,229；`generation_config.json` 178；`hf_quant_config.json` 88,082；`LICENSE` 11,358；`model.safetensors.index.json` 269,062；`model-00001-of-00005.safetensors` 4,453,729,620（2026-12-23 01:16:01）；`model-00002-of-00005.safetensors` 4,486,716,256（01:16:04）；`model-00003-of-00005.safetensors` 4,486,716,240（01:16:07）；`model-00004-of-00005.safetensors` 2,243,357,852（01:15:16）；`model-00005-of-00005.safetensors` 1,730,909,928（01:14:35）；`processor_config.json` 1,119；`qat_quantization_spec.json` 4,126；`README.md` 17,607；`tokenizer.json` 28,129,897；`tokenizer_config.json` 79,967；`USAGE_POLICY.md` 5,238。全部修改时间 2026-12-23 00:45–01:16。

`.cache/huggingface/`（35 件）：`.gitignore` 1；`CACHEDIR.TAG` 195；`download/` 下 25 件（`.metadata` 27 件小文件 + 7 个 `*.incomplete` 残件 + 7 个 0 字节 `tmp_*`）；`trees/10be8b0abc62ea899ac715f7d9add29517b203604.json` 3,295。7 个 `*.incomplete` 字节：4,486,716,256 / 2,243,357,852 / 1,730,909,928 / 28,129,897 / 4,453,729,620 / 4,486,716,240（合计 17,429,563,919）。

**Muse-Glimmer-1.5-30B-NVFP4-assistant/**（19 件，1,870,273,323 字节）

顶层：`.gitattributes` 1,519；`config.json` 1,473；`hf_quant_config.json` 333；`LICENSE` 11,358；`model.safetensors` 1,870,223,840（2026-12-23 02:39:02）；`model.safetensors.index.json` 9,831；`README.md` 17,584；`USAGE_POLICY.md` 5,238。`.cache/huggingface/` 11 件共 2,147 字节（均为 `.metadata`/`.gitignore`/`CACHEDIR.TAG`/`trees/*.json`）。

## 三、逐模型引用清单

### 3.1 `Basalt-pack/Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S.basalt`（旧位，87,641,785,313 B）

现役/可用档位（`Basalt/launch/`，8 件主档中 6 件指此；均字段 `models[0].model`，行 5）：

| 配置文件 | 行 | 字段 | 状态 |
|---|---|---|---|
| `C:/Work/LLM/Basalt/launch/iq3_s-0.10.0.json` | 5 | `model` | 档位，当前进程未用 |
| `C:/Work/LLM/Basalt/launch/iq3_s-0.7.1.json` | 5 | `model` | 档位 |
| `C:/Work/LLM/Basalt/launch/iq3_s-0.7.2.json` | 5 | `model` | 档位 |
| `C:/Work/LLM/Basalt/launch/iq3_s-0.7.3.json` | 5 | `model` | 档位 |
| `C:/Work/LLM/Basalt/launch/iq3_s-128k.json` | 5 | `model` | 档位 |
| `C:/Work/LLM/Basalt/launch/iq3_s-6slot-strata-copy.json` | 5 | `model` | 档位 |

备份件（同目录 `.bak-*`，字段 `model` 行 5，值指旧位 `C:/Work/LLM/Basalt/models/Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S.basalt`，该旧位文件现仍在盘，87,641,785,313 B，2026-11-21 13:35:44）：`iq3_s-6slot-strata-copy.json.bak-2026-12-08`、`.bak-bom-20261124`、`.bak-mmap`、`.bak-nopool`、`.bak-ram2048`（5 件）。

### 3.2 `Basalt-pack/Qwen4-35B-A3B-NVFP4.basalt`（旧位，34,384,266,513 B）

| 配置文件 | 行 | 字段 | 状态 |
|---|---|---|---|
| `C:/Work/LLM/Basalt/launch/qwen4-35b-a3b-0.10.0.json` | 5 | `model` | 档位 |
| `C:/Work/LLM/Basalt/launch/qwen4-35b-a3b-0.10.0.json.bak-10slot-20261221-12slotwin` | 5 | `model` | 备份 |
| `C:/Work/LLM/Basalt/launch/qwen4-35b-a3b-0.10.0.json.bak-6slot-20261221` | 5 | `model` | 备份 |

### 3.3 `Basalt-pack/Muse-Glimmer-1.5-30B-NVFP4.basalt`（旧位 17,437,003,994 B；新位已迁入且为 `glimmer-1.5-30b-0.10.0-nodrafter.json` 的目标）

| 配置文件 | 行 | 字段 | 状态 |
|---|---|---|---|
| `C:/Work/LLM/Basalt/launch/glimmer-1.5-30b-0.10.0-nodrafter.json` | 5 | `model` | **已指新位** `C:/Work/Projects/token-ledger-proxy/models/llm/Basalt-pack/Muse-Glimmer-1.5-30B-NVFP4.basalt`；旧位文件保留作回滚 |

### 3.4 `Basalt-pack/Muse-Glimmer-1.5-30B-NVFP4-DFlash.basalt`（旧位 19,307,681,444 B；新位已迁入且在用）

| 配置文件 | 行 | 字段 | 状态 |
|---|---|---|---|
| `C:/Work/LLM/Basalt/launch/glimmer-1.5-30b-0.10.0.json` | 5 | `model` | **已指新位** `C:/Work/Projects/token-ledger-proxy/models/llm/Basalt-pack/Muse-Glimmer-1.5-30B-NVFP4-DFlash.basalt`；`start-basalt.bat:32` 默认钉死此配置；进程 PID 106876 `--model` 指新位 |

### 3.5 `Qwen3.8-Flash-Next/`（GGUF 族，85,349,095,718 B）

现役备机链：`config.json` `guard_services` 中 `llm-strata`（enabled=0，standby）→ `C:/Work/LLM/Strata/start-strata.bat:41` 默认 `CFG=.../localappdata/Strata/launch/iq3_s-128k.json`。

`C:/Work/LLM/Strata/localappdata/Strata/launch/iq3_s-128k.json`（现役配置，mtime 2026-11-15 22:07:27）：

| 行 | 字段 | 值（指向本目录） |
|---|---|---|
| 7 | `args[1]`（`--native`） | `Qwen3.8-Flash-Next\IQ3_S\Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-00001-of-00002.gguf` |
| 9 | `args[3]`（`--ple-gguf`） | `Qwen3.8-Flash-Next\IQ3_S\...-00002-of-00002.gguf` |
| 21 | `args[5]`（`--mtp`） | `Qwen3.8-Flash-Next/mtp/rt` |
| 47 | `vision.mmproj` | `Qwen3.8-Flash-Next\mmproj-Qwen3.8-Flash-Next-BF16.gguf` |
| 48 | `vision.model` | `Qwen3.8-Flash-Next\IQ3_S\...-00001-of-00002.gguf` |
| 56 | `args_written[1]` | 同行 7 |
| 58 | `args_written[3]` | 同行 9 |
| 70 | `args_written[5]` | 同行 21 |

同目录 `iq3_s-128k.choices.json:14` 字段 `model_path` = `C:\Work\LLM\models\Qwen3.8-Flash-Next\IQ3_S`（现役伴随件）。备份件 `iq3_s-128k.json.bak-batch4` / `.bak-before-256k` / `.bak-before-ramkeep`（行 7/9/45-48/54-58 指旧布局 `C:\Work\LLM\models\IQ3_S\...` 与 `...\mmproj-...gguf`，该旧布局已不存在）与 `.bak-before-teamkeys`（行 7/9/21/47/48/56/58/70，指与现役相同的新布局）共 4 件；`iq3_s-128k.choices.json.bak-batch4` 字段 `model_path` 指旧布局。

运行态残留（非配置，2026-11-21 22:36）：`localappdata/Strata/procs/29680.json:1`（`cmd` 中 `--native`/`--ple-gguf`/`--mtp` 指本目录）、`procs/29604.json:1`（`--mmproj`/`--model` 指本目录）。

构建痕迹（非配置）：`C:/Work/LLM/Strata/archive/mtp-build/rt.log:1` 记录 `mtp/rt` 产物写入本目录。

### 3.6 无引用模型（扫描零命中）

`Muse-Glimmer-1.5-30B-NVFP4/`、`Muse-Glimmer-1.5-30B-NVFP4-assistant/`、`Qwen3.6-27B-GGUF/`、`Qwen3.6-27B-MTP-GGUF/`：在 `Basalt/launch/` 全部 9 件主档（含 `.totals.json`）、`Strata/` 全部 `*.json`/`*.bat`、`Basalt/` 除 launch 外的 `*.bat`/`*.py`、本仓 `gateway/`/`plugins/`/`tests/`/`docs/` 与根目录 `*.py/*.json/*.bat/*.md` 中均无 `Work/LLM/models` 引用。

### 3.7 启动链与网关仓引用（不指向模型文件，但决定重启语义）

- `C:/Work/Projects/token-ledger-proxy/config.json:27-32` `engine_launch`：`cmd` 含 `C:\Work\LLM\Basalt\start-basalt.bat --no-pause`，`cwd` = `C:\Work\LLM\Basalt`。
- `config.json:51-71` `guard_services[0]` `llm-basalt`：enabled=1、role=main、port 8787、model `muse-glimmer-1.5-30b`；`launch.cmd`（行 63）`start-basalt.bat --no-pause`，`cwd` 行 66。
- `config.json:72-91` `guard_services[1]` `llm-strata`：enabled=0、role=standby、port 8787、model `Qwen3.8-Flash-Next IQ3_S`；`launch.cmd`（行 83）`start-strata.bat --no-pause`，`cwd` 行 86。
- `config.json:119` `engine_metrics_key_file` = `C:/Work/LLM/Basalt/api-key.txt`（非模型文件；备份件 `config.json.bak-*` 同字段同值）。
- `C:/Work/LLM/Basalt/start-basalt.bat:30-32`：无 `--config` 时默认钉死 `launch\glimmer-1.5-30b-0.10.0.json`（DFlash 新位）；`:147`/`:151` 以 `--config "%CFG%"` 拉起引擎。
- `C:/Work/LLM/Basalt/start-basalt.bat:5` `ROOT=%~dp0`（相对定位，无 `Work\LLM` 硬编码）；`sd3_swap_0100.bat:5` `ROOT=C:\Work\LLM\Basalt`（一次性换版脚本，非现役启动链）。
- 本仓 `gateway/`、`plugins/`、`tests/`、`docs/`：`Work\LLM` / `LLM\models` 零命中。根目录 `CHANGELOG.md:69/93`、`MANIFEST.md:666/669` 仅历史叙述含 `C:/Work/LLM/...`，非现役引用；`config.json` 及其 `.bak-*` 含 `C:/Work/LLM/Basalt/api-key.txt` 与上述启动链。

## 四、迁移顺序建议

按体积小→大 + 在用状态排序。**前提（须用户裁定）**：C 盘剩余 28.84 GiB，复制式迁移任何一项（除 assistant 1.74 GiB）都会先耗尽空间——建议改用「先改配置指新位、实证后删旧位」的同盘搬迁，或先腾出空间；下表「是否需要重启 8787」按「改配置后实证」口径填写。

| 序 | 模型 | 建议子目录 | 体积 | 是否需重启 8787 | 删原位前置条件 |
|---|---|---|---|---|---|
| 1 | `Muse-Glimmer-1.5-30B-NVFP4-assistant/` | `models/llm/Muse-Glimmer-1.5-30B-NVFP4-assistant/`（整目录平移） | 1.74 GiB | 否（无配置引用） | 无引用面；复制后哈希核对即删 |
| 2 | `Qwen3.6-27B-GGUF/` | `models/llm/Qwen3.6-27B-GGUF/` | 15.66 GiB | 否（无配置引用） | 无引用面；复制后哈希核对即删 |
| 3 | `Qwen3.6-27B-MTP-GGUF/` | `models/llm/Qwen3.6-27B-MTP-GGUF/` | 15.93 GiB | 否（无配置引用） | 无引用面；复制后哈希核对即删 |
| 4 | `Muse-Glimmer-1.5-30B-NVFP4/`（顶层 18 件；`.cache` 另裁，见 §五） | `models/llm/Muse-Glimmer-1.5-30B-NVFP4/` | 顶层 16.23 GiB（全目录 32.47 GiB） | 否（无配置引用） | 无引用面；须先裁定 `.cache` 35 件去留（17.43 GiB 多为未完成下载残件） |
| 5 | `Basalt-pack/Muse-Glimmer-1.5-30B-NVFP4.basalt`（nodrafter 件） | `models/llm/Basalt-pack/`（已在位） | 17.44 GB（旧位副本） | **是**（切 `glimmer-1.5-30b-0.10.0-nodrafter.json` 时） | 新位件已在；删旧位前置：确认 nodrafter 档位实证通过且不再回退旧位 |
| 6 | `Basalt-pack/Qwen4-35B-A3B-NVFP4.basalt` | `models/llm/Basalt-pack/` | 34.38 GB | **是**（切 `qwen4-35b-a3b-0.10.0.json` 时） | 3 件配置（1 主档 + 2 备份）改指新位；用新位起 8787 实证后删旧位 |
| 7 | `Qwen3.8-Flash-Next/`（GGUF 族） | `models/llm/Qwen3.8-Flash-Next/`（保留 `IQ3_S/`、`mtp/rt/`、`mmproj` 相对结构） | 85.35 GB | **否**（llm-strata enabled=0，非现役）；启用备机时才需重启 | `localappdata/Strata/launch/iq3_s-128k.json` 8 处 + `iq3_s-128k.choices.json:14` 改指新位；备份件 5 件建议同步或归档；Strata 引擎以新位实证后删旧位 |
| 8 | `Basalt-pack/Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S.basalt` | `models/llm/Basalt-pack/` | 87.64 GB | **是**（切任一 iq3_s 档位时） | 6 件 launch 主档 + 5 件 `.bak-*` 改指新位；且须处理 `C:/Work/LLM/Basalt/models/` 旧位同名件（87.64 GB，2026-11-21 版，当前无配置引用但 `Basalt/models/` 目录仍在）；新位起 8787 实证后删旧位两处 |

排序理由：无引用模型先行（零重启、零配置改动、风险最低）；已迁入的两个 glimmer 件只剩删旧位收尾；Qwen4 与 Qwen3.8 基座包各需一次 8787 换档实证；最大的 Qwen3.8-Flash-Next GGUF 族最后（备机链、非现役，且需同步改 Strata 侧配置与备份件）。

## 五、未确认项

1. **llama.cpp 引用面是否现役**：`Qwen3.6-27B-*.gguf` 与 `Qwen3.8-Flash-Next/IQ3_S/*.gguf` 在已扫面内无引用；但未扫 `C:/Work/LLM/` 之外的启动面（快捷方式、计划任务、桌面脚本、Strata `terminal/` 引擎内嵌默认、basalt-fork 仓）。Qwen3.6 两件是否被 llama.cpp 另行拉起，未定谳。
2. **原始权重与 `.basalt` 包的关系**：`Muse-Glimmer-1.5-30B-NVFP4/`（safetensors 原始仓）与 `Basalt-pack/Muse-Glimmer-1.5-30B-NVFP4*.basalt` 是否为同一权重的不同打包、是否仍需保留原始仓作再打包源，未在配置中体现（原始仓零引用）；`Qwen3.8-Flash-Next/IQ3_S/*.gguf` 与 `Basalt-pack/Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S.basalt` 的转换关系仅见 `Basalt/.workbuddy/memory/2026-11-21.md` 历史记录（GGUF 转 .basalt），未做二进制核对。
3. **`.cache/huggingface/` 去留**：`Muse-Glimmer-1.5-30B-NVFP4/.cache` 17,429,569,421 字节中 7 个 `*.incomplete` 残件 17,429,563,919 字节（未下载完的 safetensors 分片副本），是否随迁、是否直接丢弃，未确认。
4. **`C:/Work/LLM/Basalt/models/` 旧位同名包**：`Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S.basalt`（87,641,785,313 B，2026-11-21 13:35:44）与 `mtp-bf16/`（29 个张量 .bin）现无配置引用（仅 5 件 `.bak-*` 档位指向此旧位），是否随本次迁移一并处置未确认。
5. **Strata 备份件与 `procs/` 残留**：`localappdata/Strata/launch/*.bak-*` 5 件与 `procs/*.json` 2 件指向旧位，迁移时改指与否、归档与否未确认；`iq3_s-128k.choices.json` 是否被现役链读取未定谳（`start-strata.bat` 只读 `iq3_s-128k.json`）。
6. **空间**：C 盘剩余 28.84 GiB，复制式迁移不可行；须用户裁定同盘搬迁（改配置→实证→删旧位）或先腾空间。`models/llm/` 是否有 `.gitignore` 覆盖、是否纳入版本库，未核（本盘点不涉）。
