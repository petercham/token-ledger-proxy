# OPS-1215-GBKSPAWN 看护 spawn 编码注入票（GBK 崩溃链根治＝载体钉本仓 spawn 腿）

- 开票＝2026-12-15 01:40（host 网关席·用户口令「赶紧把问题都处理好」＝用户呈拍已至＝走 OPS 快捷通道随施工随登）
- 租约＝`gateway/ledger_watchdog.py` 单件（无在途实例交叠＝S67 后该件现势笔在我方）

## ① 病灶与归因（现跑直证链）

- 三腿（1101/2001/3001）看护反复重拉反复秒退，崩点＝ComfyUI 导入 custom_nodes `TTS-Audio-Suite` 时 `print_critical_versions()` → `ComfyUI/app/logger.py:70 write()` → `UnicodeEncodeError: 'gbk' codec can't encode character '\u2139'`（c1101 45 枚／c2001 48 枚／c3001 45 枚）。
- 归因时序钉死＝该节点 12-01 15:01 装树（CreationTime 直证）；c1101 日志行 295/588/884 三次成功启动**均在崩溃史之前**，行 1107 起进入连崩——「之前看护拉得起」属实，病灶＝引擎树 12-01 变更，非看护改动。
- 触发条件＝引擎启动 bat 自带 `chcp 936`＝Python stdio 落 GBK 码页，遇非 GBK 字符即抛＝导入失败链上抛＝进程退（bat 尾 `[exit] rc=1, marker released` 实锤）。
- 本席前日越界改 bat（已 3f56872 登记回滚）＝载体错误非定性错误；本票换正确载体。

## ② 修形（唯一落码件＝ledger_watchdog.py）

- 新增 `_child_env()`＝`os.environ.copy()`＋`setdefault("PYTHONIOENCODING","gbk:replace")`；三处 spawn 腿（`launch_guarded`/`relaunch`/`launch_engine`）统一挂 `popen_kwargs["env"]`。
- 载体律＝不落引擎仓任何文件（bat/venv/ComfyUI 零触）；`setdefault`＝调用侧显式值可覆回；不注入 `PYTHONUTF8`＝不动文件系统编码面只改 stdio。
- 面值选型直证（同 venv 同 chcp 936 对照跑）：
  - 无注入＝rc=1＋UnicodeEncodeError（＝现状复现）
  - `utf-8`＝rc=0 但与 chcp 936 码页错位＝GBK 工具读日志乱码风险
  - `gbk:replace`＝rc=0＋中文行照常 GBK 可读＋U+2139 落 '?' 不抛＝**当选**

## ③ 验收格

- G1 看护 selftest 复跑＝**63/63 绿**（修后现跑）。
- G2 三腿在场上过导入期（To see the GUI 行出现且端口开）＝候看护拉起窗。
- G3 崩溃计数增量＝0（三 console.log 修后无新增 UnicodeEncodeError）＝候窗。
- G4 8189 门面起＋申报零 degraded（契约 v1 自拒已修 2b5b441）。

## ④ 随票附挂

- `watchdog-console.bat` 文案 8188→8189 一行（过时面值＝非行为面）。
- profile 缺口＝探针本体真源＝C2 仓 `skills/comfy-gpu-allocation/scripts/probe_gateway.py`（在岗件带 `--comfy-root`/`GATEWAY_PROFILE` 参数面）；经其在岗通道编译档案落我方读取位＝跨仓只调用不落改＝合规；产出后登 blob 钉。
