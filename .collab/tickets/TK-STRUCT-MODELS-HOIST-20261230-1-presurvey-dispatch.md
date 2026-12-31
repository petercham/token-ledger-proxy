# 票 2 前置只读实读派单（停机窗口前 grounding）

- 票号：TK-STRUCT-MODELS-HOIST-20261230-1（拆票 v2.1 L142-197）
- 性质：**只读实读**。不停任何服务、不搬任何文件、不改任何配置、不提交。
- 目的：为窗口内三段工时（搬迁 / 重指 junction 与宿主 yaml / 逐段探活）提供实测依据，主理人据此向用户报预估与窗口时长。

## 实读项（全部现读，禁止凭记忆）

1. **仓内基线**：HEAD、 `git status --porcelain`（确认 `gateway/models/` 与 `models/` 干净）；`gateway/models` 文件数 / 子目录数 / **总字节数**；逐顶层子目录文件数与字节数（70 子目录）；确认 `models/` 目标目录当前不存在；确认 `gateway/models` 与仓根同卷（`Get-PSDrive` 盘符与剩余空间）。
2. **哈希盘点可行性**：若总字节 ≤ 50 GB，做全量逐文件 sha256 清单落 `.scratch/MODELS-HOIST-before.sha256` 并报告耗时；若 > 50 GB，抽 1 个大文件实测 sha256 吞吐（MB/s），报告全量盘点外推耗时，清单落盘可做则做、做不完明说未做完。
3. **宿主侧 junction 清单**：宿主根在 `C:\Work\ComfyUI-cu130` 一带（现读确认宿主实例目录与端口对应：1101 comfy-A、2001 comfy-B、3001、1001 候岗）。逐宿主枚举 `models\<子目录>` 下指向 `gateway/models` 的 reparse point（junction/symlink），列：宿主端口、junction 路径、目标路径、类型；统计每个宿主数量与合计。**只读枚举，禁止删除/重建。**
4. **宿主侧派生 yaml 清单**：逐宿主找到其 `extra_model_paths.yaml`（现读定位，不猜路径），报告：文件路径、`gateway:` 段现值（base_path / is_default / 各键行数）、其中引用 `gateway/models` 的行数；统计宿主 yaml 件数与合计需誊写改动面。
5. **启动时长证据（只读，不重启）**：三宿主当前进程启动时刻（`Get-CimInstance Win32_Process`，含父进程与命令行中的端口/宿主标识）；宿主日志中可用的启动耗时证据（如 ComfyUI 日志 startup time 行、首次就绪时间戳与进程启动时刻差）；8080 网关当前进程启动时刻；各宿主 `/system_stats` 只读探活响应耗时（GET only）。**测不到重启时长就明说未测**，给出日志/进程证据的区间，不要编。
6. **启动脚本**：`config.json` 的 `guard_services` 只读提取 name/port/enabled/launch 键名（**不要整文件回显，不要碰任何凭据文件**）；仓根 `start-*.bat` 与宿主启动脚本定位，确认每个宿主由谁拉起、换码窗口内"停/起"实际走哪条命令。

## 落盘与回执

- 报告落 `.collab/audits/MODELS-HOIST-PRE-SURVEY-20261230.md`，分段写、边测边落（防中断丢件）。
- 回执只报：报告路径、关键计数（junction 合计、yaml 件数、权重总字节、盘点耗时/吞吐、启动时长证据结论）、未测项清单。不要回贴大段清单原文。
- 红线：不停止/重启任何进程；不写 junction/yaml/config；不 `git add` / `git commit`；不读 `data/` 凭据件与 `.keys/`；不碰 `plugins/`、`gateway/` 内核代码。
