# OPS-1215-GBKSPAWN — 看护 spawn 编码注入票（GBK 崩溃链根治＝载体钉本仓 spawn 腿）

- 席位＝架构席（重写转正·2026-12-15）
- **本稿＝作废另立**：原稿系主理人亲笔（随 OPS 快捷通道随施工随登），经用户
  裁定（2026-12-15 03:03）主理人亲笔部分不作数——本票由架构席重写，吸收
  原稿经现读有效的归因链与选型直证。已入场改动两笔入射程：
  73bb819（注入 gbk:replace）＋ 1150668（自纠改 utf-8）。
- 租约面＝`gateway/ledger_watchdog.py` 单件（改动已入场，本票＝追认＋整改要求）。

## ① 病灶与归因（现读＋原稿有效链）

- 三腿（1101/2001/3001）看护反复重拉反复秒退，崩点＝ComfyUI 导入
  custom_nodes `TTS-Audio-Suite` 时 `print_critical_versions()` →
  `ComfyUI/app/logger.py write()` → `UnicodeEncodeError: 'gbk' codec can't
  encode character '\u2139'`（三 console.log 各 45-48 枚）。
- 归因时序钉死＝该节点 12-01 15:01 装树（CreationTime 直证）；三次成功启动
  均在崩溃史之前＝看护改动无关（用户质疑属实）。
- 触发条件＝引擎启动 bat 自带 `chcp 936`＝Python stdio 落 GBK 码页，遇非
  GBK 字符即抛＝导入链上抛＝rc=1 进程退。
- 载体教训（前案已登 3f56872 回滚）＝改引擎仓 bat＝载体错误；正确载体＝
  本仓看护 spawn 腿 env 注入。

## ② 修法（现势＝ledger_watchdog.py `_child_env()` :127 起）

- `_child_env()`＝`os.environ.copy()`＋`setdefault("PYTHONIOENCODING","utf-8")`；
  三处 spawn 腿（launch_guarded 挂点 :624／launch_ledger 挂点 :872／
  launch_engine 挂点 :901 现读）统一 `popen_kwargs["env"]`；永不 raise
  （浅拷贝失败＝None＝现势默认 env）。
- `setdefault`＝调用侧/系统显式值可覆回；不注入 `PYTHONUTF8`＝只改 stdio
  码页不动文件系统编码面。
- **面值终值＝utf-8**（1150668 自纠后现势）：全字符可编码，不依赖 errors 面。
  副作用白纸＝console.log 非 ASCII 落 UTF-8 字节（chcp 936 窗口 type 中文
  乱码；UTF-8 读正常）＝可接受代价，随 B 案后门面腿窗退场进一步收窄。

## ③ 设计缺陷认定（架构席判词——原选型过程方法论缺陷，要求工程席复审时点名核）

- **缺陷 E-1（假绿对照＝选型直证环境不干净）**：73bb819 的"gbk:replace 对照
  直证 rc=0"系假绿＝主理 shell 自带 `PYTHONIOENCODING=utf-8`，`setdefault`
  未改值，实跑的是 utf-8。真因＝ComfyUI `logger.py` LogInterceptor 用
  `TextIOWrapper(buffer, encoding=stream.encoding)` 重建流、不传 errors →
  `PYTHONIOENCODING` 的 `errors=replace` 被丢，gbk 仍 strict 崩。
  **方法论整改（入开发纪律）**：凡"env 注入面值对照实验"必须在清洗环境跑
  （先 `python -c "import os;print(os.environ.get('PYTHONIOENCODING'))"`
  现读确认未预设），对照臂与注入臂只差被注入键一枚。
- **缺陷 E-2（面值注释滞后风险已消）**：1150668 已同步重写 `_child_env()`
  注释（utf-8 真因链入注）＝现读一致；复审格确认注释与面值不再分离。
- 架构席判定＝utf-8 现修法本身成立，无需再改码；缺陷集中在选型方法论。

## ④ 验收格（QA 独立跑）

- G1 干净环境复崩链闭：经快捷方式（干净 env）起看护→三腿过导入期
  （"To see the GUI" 行出现且端口开）＝原 G2 兑现。
- G2 崩溃计数增量＝0：三 console.log 修后无新增 UnicodeEncodeError。
- G3 注入直证：看护子进程 env 现读 PYTHONIOENCODING=utf-8
  （夹具＝spawn 探针或 `Get-CimInstance Win32_Process` 命令行面＋
  环境面读数）；调用侧预设值覆回臂＝显式注入其它值时 setdefault 不抢改。
- G4 回归：`selftest_watchdog.py` 63/63 绿基线不新增红。
- G5 编码副作用白纸在账：console.log UTF-8 读正常／chcp936 type 中文乱码
  ＝已知代价登记，不判红。

## ⑤ 随票附挂

- `watchdog-console.bat` 文案 8188→8189（73bb819 随票笔）＝非行为面，
  终态口径随 B 案落地再滚（沿 B-UNIGW-8188-HANDLER-20261215 附挂）。
- profile 缺口＝探针本体真源＝C2 仓在岗件（跨仓只调用不落改），fingerprint
  268f753a drifts 空＝已在账。
