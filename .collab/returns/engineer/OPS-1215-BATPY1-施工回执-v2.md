# 完工回传（回流四型＝完成）OPS-1215-BATPY-1（换窗重做笔 v2）

- 席位＝engineer（工程席·一票一新鲜实例＝eng-rework·D-20261215-SEATVOID 换窗重做窗）·回流时戳＝2026-12-15（本施工笔当轮）
- 票面真源＝`.collab/tickets/OPS-1215-BATPY-1-bat-interpreter.md`（rev-2 现读起笔＝票体四字段零改＝如实申报）
- 换窗白纸＝原窗生产笔 `01b4f67` 经用户裁定判窗不可观测无效，由主理 revert＝回滚笔 `91c4210`；本回执＝重做窗完工件（v2）＝开工前置＝GATEACCT 重做回执（TK-UNIGW-GATEACCT1-施工回执-v2.md）已落盘✓（派工文书顺序在岗）
- 租约对钉（两笔 ts＋hash 行随回执白纸）：
  - 笔一＝leases.jsonl `"ts": "2026-12-15T00:47:47Z"`·lease hash `7ec630aef8d1ba0757d7a1a73f925e6cd117de62f368ebd5d9ed6feb810d61a5`·countersign `architect:4390dd1254d6b723`·path_globs＝["start-proxy.bat"]
  - 笔二＝leases.jsonl `"ts": "2026-12-15T00:47:39Z"`·lease hash `56032e5ddfa7c0bb147735db2ee4e0a35c309a908af45683e90495e2fdb960b9`·countersign `architect:30d7ef56fb19b47e`·path_globs＝[".collab/returns/engineer/"]
- 可观测纪律＝G-P 逐格读数各步 SendMessage(main) 回传在途＝全程无长静默段
- claim 登记表零引用＝投递前对账槽行不适用＝如实申报（主张出处＝仓内现读＋命令现跑读数）

## 一、写集自证（`git show --name-only 6cae21f`＝恰一枚·全在笔一租约面内）

```
start-proxy.bat   (解释器缺省四段序＋interpreter 自报行＋宿主面值例外白纸注释)
```

写域外零写入＝零申报；config.json 运行件零触✓（proxy_launch 面值只读取证＝`json.load` 只读不落写）。

## 二、交付笔与字节面

- commit＝`6cae21f`（署名 engineer·标题含票号·Refs 行带租约两笔 hash 短前缀）
- GBK 字节级保真落盘＝候选件 `.scratch/OPS-1215-BATPY-1/start-proxy.candidate.bat` 派工面值 sha256 `ed11a51346ef75214026dfe621505114a09d5f847263827fc3c6971cfbc4fb40` 现读恒等✓＝直落零 UTF-8 重编码＝落盘后文件 sha256 再核恒等✓＝全 CRLF 保持＝numstat 8/2（与 01b4f67 面同形）
- blob 对钉＝`git ls-tree HEAD start-proxy.bat`＝`cee4b1a50d25a37cae6f01d16c571f6e00fc259a`＝与原窗 01b4f67 blob 恒等（换窗载荷复现白纸＝非 cherry-pick＝候选件字节级直落路径在册）

## 三、形制落点（对票 §一 四枚逐款）

1. ①`set "PY=%TOKEN_LEDGER_PYTHON%"`＝环境变量钉可覆面居首✓
2. ②缺位→`C:\ProgramData\anaconda3\python.exe`（`if not defined PY if exist ...`＝宿主真主面值＝3.11.5＋aiohttp 3.8.5＝config `proxy_launch` 现读同面值 `cmd[0]` 同谱系✓）
3. ③再缺位→`%~dp0.venv\Scripts\python.exe`→`python`（回退臂两枚保留＝他机可迁）✓
4. ④每臂选定后 `echo [start-proxy] interpreter=%PY%` 一行自报（单点位＝四臂全汇）✓
5. 宿主面值例外白纸注释一枚在册（先例 watchdog-console.bat 面值文案口径）✓
6. fail-soft 语义零改＝`plugin_bootstrap` 装载腿零触（diff 面零含该件）＝降级归因行直证见 G-P3。

## 四、G-P 逐格读数（QA 独立复跑前＝本席申报载体，不自判合格）

| 格 | 判据 | 读数 | 判定 |
|---|---|---|---|
| G-P1 | 清 env 跑 bat→interpreter 行指 anaconda＋8080 主 PID 现读 anaconda | `env -u TOKEN_LEDGER_PYTHON cmd //c start-proxy.bat --no-pause`→`[start-proxy] interpreter=C:\ProgramData\anaconda3\python.exe`✓＋撞锁一行归因 `[proxy] already runs, nothing to do`（在岗互斥＝不强拆在岗沿派工白纸）；8080 主 PID=44352 Win32_Process 现读 cmd＝`C:\ProgramData\anaconda3\python.exe gateway\collector_proxy.py`＝anaconda✓（父＝看护 54780 同载体） | 绿 |
| G-P2 | 设 env 覆写→interpreter 行指该值 | `TOKEN_LEDGER_PYTHON=C:\ProgramData\anaconda3\python.exe` 跑 bat→`interpreter=C:/ProgramData/anaconda3/python.exe`＝行随覆写值如实自报✓（可覆面在岗） | 绿 |
| G-P3 | 看护链同读数＋回退臂等价夹具 | 看护链现读＝watchdog `read_proxy_launch`（:555/:844 在场）经 config `proxy_launch.cmd[0]=C:\ProgramData\anaconda3\python.exe`（只读取证）＝与 bat 缺省臂②同面值＝manual==watchdog 两路同指✓；回退臂等价夹具＝bat 面值臂路径改不存在（`anacondaZZ` 等价形）＋清 env→`interpreter=C:\Work\Projects\token-ledger-proxy\.venv\Scripts\python.exe`✓＋`.venv` python 隔离端口夹具跑（lock 43999/listen 8099＝在岗 8080/看护/三腿/8787 零触）stdout 归因行 `[plugin-bootstrap] plugin runtime load failed (ModuleNotFoundError: No module named 'aiohttp') -> zero handler gate, kernel default path (fail-soft, never raises)` 在场＝降级臂白纸不破✓ | 绿 |
| G-P4 | selftest_watchdog 绿 | anaconda 解释器现跑 `tests/selftest_watchdog.py`＝**63 passed, 0 failed**✓（bat 落码后复跑） | 绿 |

- 归因随登＝夹具期发现本会话 shell 环境预置 `TOKEN_LEDGER_PYTHON=C:\Work\LLM\Strata\terminal\python\python.exe`（WorkBuddy 会话注入面）＝首两发回退臂探针落覆写臂之因在册＝清 env 后复跑读数如上＝非 bat 缺陷＝如实登记。
- 夹具跑期 `.venv` 探针进程起 monitor 腿一次外网拉取（192.168.31.230）被本机网络闸拒＝fail-open 一行归因（`pull failed http 403 -> old snapshot kept` 形制）＝隔离端口夹具自灭（timeout 12s）＝在岗面零触＝如实登记不重试。

## 五、迁移登记如实呈（脚本装载态申报）

本仓现读无 `skills/sop/scripts/` 装配面（GATEACCT 回执 §五 同款 find 零命中）＝state-transition.py 不可现跑＝如实呈报不伪造登记＝该票 states.json 现势 state=1（票面 rev-2① 白纸 ledger_hash 85cbbf3c7cdbccaf）＝本席义务面＝**本回执＝完成型回流件落盘**（四型闭集＝完成）＋迁移登记候主理按签链走账。同形呈一次不连发（R-2 语义）。

## 六、边界申报与运行残留

- 越界零申报＝一枚写笔在笔一租约 path_globs；回执落笔二租约面。
- `.scratch/OPS-1215-BATPY-1/` 夹具面（含候选件/探针/config-probe）＝批毕即删✓＝commit 落定后、本回执落笔前 rm -r 现跑清除（`ls .scratch/ | grep BATPY` 零命中确认目录不存在＝时序如实随登＝候选件 sha 面值已照登 §二 不依赖原件在场）。
- 在岗服务零杀✓＝8080（pid=44352 未动）/看护（54780/52948）/三腿（1101/2001/3001）/8787 全程在场；G-P1 撞锁互斥形制＝bat 夹具笔零副作用入册（锁拒即退）。
- config.json 零触✓；`data/` 运行册零触✓（G-P3 夹具 data 落 .scratch 夹具目录随删）。
