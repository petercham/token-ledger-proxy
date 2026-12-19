# QA 节点4 独立验收判词 · TK-FEAT-LLMCOCAP-20261219-1（LLM×D 段宿主同卡互斥·看护侧拉起腿硬禁闸）· 2026-12-19

- 席位＝QA 席 qa-llmcocap-n4（第二层独立窗＝对工程席产物新鲜眼审视；本席未产本票票面／回执＝生成方不自判沿册；票前复核窗另席在册不重开）
- 开窗锚＝HEAD `bd22155`（载荷笔〔LLMCOCAP〕·ANCHOR `f0938ab` 节点3三签笔）＝`git rev-parse --short HEAD` 现读；`git status --porcelain`＝空＝清洁窗（载荷已入链）
- 被验载荷＝`bd221551e96e7da89a55ae959bfed1dff903273b`（`git diff f0938ab..bd22155 --stat`＝三文件 775 行纯插入零删行：`gateway/ledger_watchdog.py` +233／`tests/selftest_watchdog.py` +416／回执 +126）
- 票面现算 sha256 全值＝`0da6d432a6fcf35c99f4271447dd1c50202e3c8250bdebad9e89041b8125ffe6`＝派工令钉 `0da6d432` 前8字面等 ✓（150 行现读在岗·rev-2 定版面）
- 载荷 blob 三方恒等（链上 `bd22155` git ls-tree ↔ 工作树 `git hash-object` 现算）＝`gateway/ledger_watchdog.py` `fa045df3860191a91c54603e8f178c39e4208799`／`tests/selftest_watchdog.py` `0f44fca29a0294c0f6ce14524ae242b72b53a195`＝回执申报值字面等 ✓（行数现算 1508/1289＝回执申报恒等）
- 解释器口径＝本窗三枚现跑对照：基座 anaconda `C:/ProgramData/anaconda3/python.exe`（3.11.5·回执同口径＝派工令期望口径）＋workbuddy python（3.13.12·自执行）＋仓 `.venv/Scripts/python.exe`（3.13·`_base_executable`＝anaconda＝转发存根＝见核面⑨发现）；读数禁推演＝全部本窗现跑现值，回执值仅作对拍引用不抄作本窗读数
- claim 登记表引用申报＝本票链零 claim 登记表实例件（票面 :32／回执 §八.6 不适用申明沿 P5GATE/SAMEGATE-ON/REFWIRE/REGCONSUME/CONDENSEG/CONDCACHE/REFLATENT/DITOUT 先例）＝本判词引用＝票内自证读数面＋本窗现读面非 claim 表主张＝投递前对账槽行义务不适用＝随件如实登记不静默投递
- 红线遵守＝零改码·零 git 写·零账本·零状态机·零杀启任何现网进程（七枚 pid StartTime 本窗现读恒等见核面⑦）；唯一落盘物＝本判词件；受控查证豁免沿册（节点级现读面居本仓＋现网只读查询面＝`nvidia-smi --query-compute-apps` 只读子命令＝G-4 允许面）；P3[未验证:P3·能力面] 诚实申报沿席位卡
- 机械绿≠验收绿纪律申报＝被验面＝看护侧纯码＋夹具行为格＝**无渲染结果类对象**＝验收结论输入＝本窗 blob 现算＋两册 selftest 现跑＋16 枚臂哈希独立复算＋四臂夹具源码级核读＋真身探针现网只读直证＋grep 抽查＋七枚 pid/nvidia-smi 现读＋diff 写域自证八型成物＝充分；收益面（闸实际拦下违例）＝现网零触发面（D@4090×LLM@Pro5000）＝票 §④ 可达面窄白纸在册＝不以行为格全绿外推收益＝登记级不入保留

---

## 总结论＝ **通过（无退回点·观察两枚随登）**

各判据一行读数（全部本窗现跑现值·派工令八项义务逐项闭合）：

| 义务 | 本窗读数 | 判定 |
|---|---|---|
| ⓪ 票面哈希对拍 | sha256 前8 `0da6d432` 字面等 ✓ | ✓ |
| ① selftest_watchdog 现跑 | anaconda 口径 **95 passed 0 failed**（F 系 25 格逐格明细全 PASS＝与回执逐字对拍恒等）＋workbuddy python 95P/0F 同绿；跑前 netstat 核 19080/19090/43976＝`FIXTURE_PORTS_CLEAN` 零僵尸残留（回执 §二 所报 19232 假服务不在场·现网 F-5 名单不受其扰核实在场） | ✓ |
| ② selftest_watch_guard_contract 现跑 | **22 passed 0 failed**＝T4 import-node count==18 恒等绿（零新 import 源直证）＋T1 守项键闭集零扩天然绿 | ✓ |
| ③ F-3 独立抽验 | 本窗自写 AST 复算（非跑回执夹具）＝改前 `git show f0938ab:...` vs 改后工作树＝**16/16 枚点名臂函数体 sha256 前8 恒等**（≥8 枚义务超额全核＝含点名六枚 `launch_guarded 9c0f5c23`/`child_alive 2ef131c6`/`_due 9f90cb7c`/`_validate_guard_item a6de72aa`/`read_guard_services 262244d0`/`apply_type_gate 1076d940`）＝与回执 §三 在册值逐字对拍全等（对拍表见核面③） | ✓ |
| ④ F-1 四臂源码级核读 | 四臂断言真实存在且断言对象正确＝非空跑假绿（逐项见核面④） | ✓ |
| ⑤ C-1 条件核销 | **核销成立**＝三态格在场（族内基名+uuid 等→truthy tuple／名单外→False／族内 uuid 不等→False）＋只读 argv 钉格＋本窗真身现网只读直证三态（见核面⑤） | ✓ |
| ⑥ G-4 grep 抽查 | selftest 新增段（:841-1252）grep `1101\|2001\|3001\|8787\|8080\|taskkill`＝零命中（exit=1）＋`os.kill\|Stop-Process` 零命中；watchdog `nvidia-smi` 出现面＝docstring 4＋argv 1＝只 `--query-compute-apps` 只读子命令；`-lgc\|--gpu-children\|taskkill\|--force\|kill\(` 零命中 | ✓ |
| ⑦ F-5 贴近当拍现读 | 七枚 pid CreationDate 恒等（33700＝12-19 16:47:26／12956＋12752＝12-15 17:02:58／60096＝12-15 14:06:12／46504＋61160＝12-18 10:56:22／53688＝12-16 03:37:48）＋五端口→pid 归属恒等＋`nvidia-smi --query-compute-apps` 在场集五行零增业务进程（19232 不在册） | ✓ |
| ⑧ 写域自证 | `git diff --name-only f0938ab..bd22155`＝恰两码面＋一枚回执 ＝ ⊆ 票 §② 写域三枚 ✓ | ✓ |

判定＝**通过**：载荷纯插入零删行、白名单臂体哈希恒等全核、触发/非触发面行为格全绿、禁面边界与 fail-open 语义夹具直证、rev-2 插桩行补钉在岗（`:1044 if svc.get("family") != "llm":`）、现网七枚零扰动、写域零扩目。**保留项清单＝空。退回点清单＝空。**

## 核面① selftest_watchdog 两跑＋清洁窗前置

- 跑前置核验＝`netstat -ano | grep 19080|19090|43976|19283-88`＝零命中（`FIXTURE_PORTS_CLEAN`）＝回执 §二 所报前窗僵尸（pid 19232＝`wd-selftest-x7mp_nmt/fake_service.py`）确已清理不在场＝本窗跑毕再核＝仍 `FIXTURE_PORTS_CLEAN` 夹具自清在场；
- anaconda 口径全跑＝**95P/0F**；F 系 25 格逐格明细本窗抓取与回执 §四 字面逐格对拍恒等（含臂一 hold 行字面 `guard[cocap-d1]: card exclusion hold: LLM resident on GPU-FAKE-D-CARD-0000 (basalt-vision.exe@pid=48596) - relaunch deferred`、F-4 `holds=3 gens={}`→`last_launch=1245.0 gens={19283: 1}`、F-3 两格 `drift={}`/`mismatch=[]`）；
- workbuddy python（自执行 3.13.12）另跑＝**95P/0F**＝两自执行解释器恒等；
- `.venv` 存根解释器四跑＝**94P/1F**＝同一枚旧格 `relaunched pid is the fake service` 稳定红＝定性见核面⑨（非载荷回归＝环境层）。

## 核面② 邻册 contract 零改

`tests/selftest_watch_guard_contract.py` 本窗现跑 **22 passed 0 failed**＝T4 `import-node count == 18 (QA baseline ANCHOR cc342d7) count=18` 恒等绿＝watchdog 新码零新 import 源直证；该册不在 diff 面＝零随修零回改 ✓。

## 核面③ F-3 独立对拍表（本窗自写 AST 复算·改前＝`git show f0938ab:` 链上态·改后＝工作树现读）

| 臂 | 本窗改前 | 本窗改后 | 恒等 | 回执在册值 | 对拍 |
|---|---|---|---|---|---|
| `launch_guarded` | 9c0f5c23 | 9c0f5c23 | ✓ | 9c0f5c23 | ✓ |
| `launch_ledger` | d1b4f0d7 | d1b4f0d7 | ✓ | d1b4f0d7 | ✓ |
| `launch_engine` | 87a2648b | 87a2648b | ✓ | 87a2648b | ✓ |
| `child_alive` | 2ef131c6 | 2ef131c6 | ✓ | 2ef131c6 | ✓ |
| `_due` | 9f90cb7c | 9f90cb7c | ✓ | 9f90cb7c | ✓ |
| `port_is_up` | 0b7adcbf | 0b7adcbf | ✓ | 0b7adcbf | ✓ |
| `wait_cycle` | e9b0667f | e9b0667f | ✓ | e9b0667f | ✓ |
| `split_cmd` | 067c8eb1 | 067c8eb1 | ✓ | 067c8eb1 | ✓ |
| `_validate_guard_item` | a6de72aa | a6de72aa | ✓ | a6de72aa | ✓ |
| `read_guard_services` | 262244d0 | 262244d0 | ✓ | 262244d0 | ✓ |
| `read_declared_guard_groups` | 6fce37e2 | 6fce37e2 | ✓ | 6fce37e2 | ✓ |
| `merge_declared_guard_entries` | f1727799 | f1727799 | ✓ | f1727799 | ✓ |
| `read_guard_roster` | be301d7d | be301d7d | ✓ | be301d7d | ✓ |
| `apply_type_gate` | 1076d940 | 1076d940 | ✓ | 1076d940 | ✓ |
| `_install_crash_forensics` | a999e470 | a999e470 | ✓ | a999e470 | ✓ |
| `main` | ba73f27a | ba73f27a | ✓ | ba73f27a | ✓ |

＝派工令 ≥8 枚义务超额为全 16 枚；形制＝AST 函数体 source segment sha256 前8＝与回执 `hash_named_arms.py` 同形制独立复算（本窗不复跑其件＝自算）；＋selftest 内 F-3 字面钉格本窗现跑 `drift={}` 绿＝ANCHOR 基线值入册跑码内复算在岗＝三方（链上现算/在册字面钉/回执表）恒等。

## 核面④ F-1 四臂源码级核读（tests/selftest_watchdog.py :946-1019＋watchdog :1034-1059）

- 臂一（:954-971）＝桩 `launch_guarded` 记 calls 列表断 `calls == []`（零拉起直证）＋`len(hold) == 1`（归因恰一行）＋hold 行字面含 uuid+`basalt-vision.exe@pid=48596`＋`st1["cocap-d1"]["last_launch"] is None`＋`gens1 == {}`＝派工令四断言对象逐项在场 ✓；
- 臂二（:973-988）＝`llm_resident_on` 桩返 False→断 `calls == ["cocap-d2"]`＋`logs2 == pre_seq`（恰既有两行字面＝`GUARD DOWN…`+`guard[cocap-d2] relaunch issued…`＝日志序对拍）＋零 `card exclusion` 行＝非触发面字节对等 ✓；
- 臂三（:990-1002）＝port 19284（档案 `["T"]`）＋桩读数任意 LLM（`("basalt.exe",1)`）＝断 `probe_calls == []`（**`llm_resident_on` 调用计数 0**＝禁查询＝禁面边界直证）＋照常拉起＋零 exclusion 行 ✓；
- 臂四（:1004-1018）＝family llm 守项 port 19287＋**`card_exclusion_block` 本体桩记 `block_calls`** 断 `block_calls == []`＋照常拉起＋`logs4` 零 `card exclusion`/零 `no profile host` 行（对拍无噪音）＝rev-2 补钉语义直证 ✓；
- 插桩行真身现读＝watchdog `:1044 if svc.get("family") != "llm":`＝跳过居插桩行层面（非仅函数体内过滤）＝rev-2 补钉在岗 ✓；blocked＝`continue` 居 `:1047-1048`＝`st["last_launch"]`/`gens` 置位腿在 `:1058-1059` 之后＝不置不动结构直证 ✓；
- 四臂非空跑：每臂断言含正例面对象（calls/logs 内容断言非仅计数零）＝夹具驱动 `guard_cycle` 真身＝桩仅三处（launch_guarded/llm_resident_on/card_exclusion_block）＝判定腿真身跑 ✓。

## 核面⑤ C-1 条件核销＝**核销成立**

- 节点3 三签笔条件白纸＝充分性有条件通过·条件 C-1＝`llm_resident_on` 真身三态格须节点4 夹具随 F-2 同批补（桩 CSV 三态）；
- 在场核读＝selftest :1125-1162 四格全对**真身**（`wd.llm_resident_on = real_resident`）×桩 `subprocess.run` CSV：①族内基名（`C:\Work\LLM\Basalt\basalt.exe` 反斜杠归一臂同证）+uuid 等→truthy `('basalt.exe', 11111)` tuple；②族名 absent 卡上只有 `python.exe`→`is False`；③族进程在别卡（`llama-server.exe` 居 CUUID）查询卡只外行→`is False`＝三态闭集 ✓；④argv 钉＝`['nvidia-smi','--query-compute-apps=pid,process_name,gpu_uuid','--format=csv']` 逐字面只读 ✓；
- 本窗真身现网只读直证（G-4 允许面＝只 query 子命令）＝`llm_resident_on(4090 uuid) → False`（现网 D 卡无 LLM）／`llm_resident_on(Pro5000 uuid) → ('basalt-vision.exe', 61368)`（现网在册 LLM 命中真值）／幽灵 uuid→`False`＝真身三态在真实 nvidia-smi 面活体复现 ✓；
- 本条件属载荷面而非闸现效面＝核销即闭＝不入保留项。

## 核面⑥ F-2/F-4 关键语义抽查（随格面核读）

- fail-open 三臂（raise/timeout/badout）＝真身探针×`subprocess.run` 桩异常→照常拉起＋`card exclusion probe unavailable (fail-open)` 一行 ✓＝裁定四白纸；
- join 缺位＝一行 `no profile host for port 19288 (card exclusion skipped)`＋照常拉起＋`probe_calls == []`（join 缺位不查探针）✓＝裁定二白纸；
- surge dict 行 `["D","T","V"]`→判 D 段宿主（含 D 即判）＋该宿主 exclusion 实际生效（`calls == []`）✓；
- mtime 守卫＝未变→`j2 is j1` 同对象（零重读零解析）／变→`j3 is not j1` 重解析 ✓＝零新盘上状态面；
- 归因账一行制＝夹具 `LOG_PATH` 现成日志形制＋`new entries: []`（夹具目录零新账名目＝QA-GA-1）＋240s 在场恰 3 行（120s 节流）＋离场下拍拉起复现 `last_launch=1245.0`＝节律顺延零冷却消耗 ✓。

## 核面⑦ F-5 现网零扰动（验收当拍现读·贴近合入后）

- 七枚 pid 现读（`Get-CimInstance Win32_Process` CreationDate＋`netstat` 端口归属）＝33700(8080)＝2026-12-19 16:47:26／12956＋12752(双 watchdog)＝2026-12-15 17:02:58／60096(1101)＝2026-12-15 14:06:12／46504(2001)＝2026-12-18 10:56:22／61160(3001)＝2026-12-18 10:56:22／53688(8787)＝2026-12-16 03:37:48＝与回执 §六 开工/完工两列三方恒等＝**零重启** ✓；
- `nvidia-smi --query-compute-apps` 本窗现读＝五行＝basalt.exe 48596＋basalt-vision.exe 61368（GPU-885ea2f3 Pro5000）＋python 60096（GPU-32e1a01e 4090）／46504／61160（GPU-885ea2f3）＝与回执完工值对拍零增业务进程；19232 不在册 ✓；
- 生效边界重申沿票＝现网双 watchdog 跑旧码＝本闸只落盘不现效＝换码装载＝四段部署另闸（L2 用户专属）＝非本票缺陷＝收口话术沿册。

## 核面⑧ 写域＋禁动面

- `git diff --name-only f0938ab..bd22155`＝`gateway/ledger_watchdog.py`／`tests/selftest_watchdog.py`／回执一枚＝⊆ 票 §② 三枚写域 ✓（`.scratch/TK-FEAT-LLMCOCAP-20261219-1/` 夹具八枚 gitignored 落位合规在册）；
- 禁动面抽查＝`config.json`／`data/**`／`gateway/plugins/comfy_split/**`／`tests/selftest_watch_guard_contract.py`／`tests/selftest_p5gate_samecard.py` 零 M（porcelain 空＝已入链态＋diff 文件清单恰三枚双证）✓；
- diff 形制＝三文件 775 插入 0 删除＝纯插入零删行＝与回执申报恒等 ✓。

## 核面⑨ 环境层红格定性登记（观察 O-QA-1＝登记级·非退回点）

- 现象＝本窗以仓 `.venv/Scripts/python.exe` 跑改后 selftest_watchdog **四跑稳定** 94P/1F＝红格恒为旧格 `relaunched pid is the fake service`（:441 集成段＝载荷 diff 面零触该格＝`git diff f0938ab..bd22155` 该格零出现＝改前后同码零回改）；
- 对照矩阵（本窗现跑）＝①改后×anaconda base 3.11.5＝95P/0F；②改后×workbuddy python 3.13.12＝95P/0F；③改后×`.venv` 存根＝94P/1F；④**ANCHOR 改前两件套**（`f0938ab` 版 selftest+watchdog＋补 `paths.py`）×`.venv` 存根＝**69P/1F 同格红**＝红先于载荷入链；
- 根因直证＝`.venv/Scripts/python.exe` 为 base 转发存根（`sys._base_executable`＝`C:/ProgramData/anaconda3/python.exe`）；本窗实验＝`Popen([存根, '-c', 'print(os.getpid())'])` 得 Popen.pid=61684 ≠ 子进程 getpid=62192（转发另生子进程）；该旧格断言＝日志 `relaunch issued: pid=<Popen.pid>` 与 pidfile 内真身 python pid 相等→存根态两 pid 天然不等→格红；自执行解释器态 Popen.pid＝子 getpid→格绿；
- 定性＝**夹具与解释器交互的环境层格**（本窗新增＝机器窗口态＝该 `.venv` 由 anaconda base 创建所致）＝非载荷回归、非 F 系、非现网面＝不入退回点＝登记级；处置建议（归主理裁）＝①selftest 解释器口径登记面钉「自执行解释器」一句话（anaconda/base 直跑沿派工令口径）或 ②薄票修该格 pid 对拍形制（对 pidfile 集而非 Popen.pid 单值）＝另票另册＝本窗零改码零处置；
- 与回执 §二 五枚假红（僵尸占口 19232）区分白纸＝彼为端口占用型夹具污染已清理，此为解释器存根型＝两案型不同＝本发现为新增登记；本窗跑前后夹具端口族全清洁双证在册。

## 观察登记（随回执 O 系之外·本窗新增两枚·登记级不阻断）

- **O-QA-1**＝核面⑨ 环境层解释器存根红（登记级·建议处置两枝呈主理裁）；
- **O-QA-2**＝回执 §八.3 两枚可选参补形（`card_exclusion_block(now=None)`/`split_profile_face(config_path=None)`）＝票 §② 三具名随件形制内缺省参＝登记级注认可＝改册/改形走另票沿票纪律（族名单三枚 `basalt/llama/strata` 单列常量同沿）；
- 随登沿票 §④ 残余面转登口径（反向腿登记级＋已在场不处置＋族名单外不识）＝收口归主理段＝非验收缺陷。

## 哈希链

- 票面件现算 sha256 全值＝`0da6d432a6fcf35c99f4271447dd1c50202e3c8250bdebad9e89041b8125ffe6`（rev-2·150 行＝派工令钉字面等）；
- 回执件现算 blob＝**`6229aa306d23879504aa7e2170835fbf4ccb8779`**（现读引用不重开）；
- 被验两码面三方恒等（链上 `bd22155`＝工作树现算）＝`gateway/ledger_watchdog.py fa045df3860191a91c54603e8f178c39e4208799`／`tests/selftest_watchdog.py 0f44fca29a0294c0f6ce14524ae242b72b53a195`；
- 现场锚＝ANCHOR `f0938ab`（节点3三签笔）＋载荷笔 `bd22155`（开窗 HEAD）＋工作树 tracked 零脏；夹具读数件八枚居 `.scratch/TK-FEAT-LLMCOCAP-20261219-1/`（`f3_hash_pre/post.json`＋`f3_logseq_pre/post.json`＋`hash_named_arms.py`＋`logseq_probe_pre.py`＋`selftest_prior_red.log`＋`selftest_green.log`）在册；
- 本判词件现算 sha256 前8＝见本笔 commit 标题承值（票面/判词件不自含自哈希沿册）。

（QA 节点4 独立验收判词 · TK-FEAT-LLMCOCAP-20261219-1 · qa-llmcocap-n4 · 2026-12-19 · 完）
