# OPS-1211 换窗联调 Runbook（主理操作面·候皮总口令）

登记 2026-12-11 14:2x · rev2 增补 2026-12-11 15:58（KEYPULL 接收腿完工后）· 对齐读数与工序闭集。真源＝票 `.collab/tickets/drafts/OPS-1211-KEYSYM.md` ②-迁移工序＋④验收锁＋票 `OPS-1211-KEYPULL.md` ⑤-3（本票换窗与 KEYSYM 同窗/分窗归主理排程＝本 runbook 裁同窗）；本件只装配操作序，不复写票体。

## 对齐现势（当轮实跑）

- dev 树＝`1cc01e2`（origin/main 快进合入，rev17t 在盘）。
- 五套现跑：proxy **81/81**／registry 6/6／daily_report 15/15／monitor 78/80 红集={gate_at×2}／gateway_status 15/18 红集={GS-2,4,5}＝后两枚与 1211 施工快照逐枚同集合＝零新增。
- 生产树＝`D:\Strata-toolkit\token-ledger-proxy`＝非 git 独立拷贝树，盘上品＝rev17r（无分账无 keyauth）。在岗进程＝rev17r，watchdog 在岗，switch --check＝BUSY REFUSE（14:13 台账仍在写）。
- 生产键册＝`data/auth-keys.json`（mtime 12-08）裸 key 册四枚；fp 现算＝`31acd3ee`=陈翯（与今日台账主力 fp 吻合）／`9eb6250d`=华成炀／`b21d2552`=张春生／`cb34e937`=**label None（候裁：命名或退役）**。
- 异常观察登记：今日 13:59 起 `394f6125` 三行（未登记 key 打闸 401 拒行，rev17r 无分账故混入 requests 册；rev17t 后入 rejects 独立账）。

## 换窗工序闭集（同窗成组·禁拆前置——票②在册：新码在岗而旧册未换＝fail-closed 全拒＝只错关不错放）

1. 择窗确认：`D:/Strata/.venv/Scripts/python.exe gateway/switch_proxy.py --check`（生产树根）→ 空闲窗口令到＝开工。
2. 同步生产树代码＝dev 树→生产树文件级拷贝（本仓非生产 git 仓；拷贝面＝gateway/ tests/ monitor/ reporting/ data-defs/ CHANGELOG.md MANIFEST.md config.json.example；**不碰**生产 config.json / data/ / logs/）。
2a. 整树机检对拍硬步（DEC-HOST-20261211-PRODSYNC-NOCLONE·克隆否案改此）＝dev 树 `git ls-files`（剔除 .collab/）逐字节 diff 生产树，diff 非空即补齐复跑至零差，对拍读数随登记（不以人记得为准；12-11 实证＝只同步改动面致 23 枚滞后含 keyauth.py 整缺）。生产 `.venv` 已就地建（3.13.14＋psutil）＝bat 解释器链第一档在位，对拍不含 .venv（gitignore 机器面）。
3. fp 册换算落盘：生产 `data/auth-keys.json` 重写为 fp 册（顶层映射 `{"31acd3ee":"陈翯","9eb6250d":"华成炀","b21d2552":"张春生",…,"_usage":"fp8=sha256(裸key)[:8]；--fp 腿重算；NAS 快照同形"}`）；第四枚按皮总裁值入/退。
3a. 标题规范落键（OPS-1212-CONTITLE rev2 增补·机况面不入 git）：**已实落**（12-11 19:0x，备份 config.json.bak-20261211-proxylaunch）＝生产 config.json 现值 `proxy_launch={"cmd":["cmd.exe","/c","D:\\Strata-toolkit\\token-ledger-proxy\\start-proxy.bat"],"cwd":"D:/Strata-toolkit/token-ledger-proxy"}`（绝对 bat 路径形制；前提＝修后 watchdog（含 CWDEMPTY 守卫 or）已同步生产树＝launch_ledger 消费 cwd＋b9493a0；bat 路由经 throwaway 真机锁＋qa 判词绿后方可落生产＝12-11 盲加键事故纪律）。**12-11 晚新增事故纪律**＝看门狗必须经正常启动链（启动目录 VBS／bat）拉起，禁经代理会话链拉起＝代理链进程带沙箱，其经 bat 补岗的子控制台进程被沙箱掐灭＝8080 补岗死循环（与 cwd 缺陷非同一病·当轮日志实证 19:0x-19:1x）。验收增项：网关窗标题肉眼/回读＝`[8080] Token Ledger 反代网关（关掉=断服务）`。
   - 引擎窗（同批实投·已落键）：`engine_launch` 已改经 `D:/Strata-toolkit/basalt/start-basalt.bat`（GBK 无 BOM＋CRLF＋chcp 936＋`title [8787] Basalt 引擎（关掉=断引擎）`；备份 config.json.bak-20261211-enginetitle）。引擎在跑则热读零效力，**下次引擎重启**（看门狗补岗或换窗）即带规范标题；验收增项＝引擎窗标题读数。
3b. 接收腿五键落生产 config.json（KEYPULL rev2 增补·机况面不入 git）：`key_snapshot_url`＝`http://192.168.31.230:8080/admin/keys/snapshot`／`key_snapshot_token`＝人递载体 `D:\compute-pool-gateway\.scratch\DRILL\subtoken-strata-42.txt`（md5 锚 33ba633e）填入＝**明文只落生产 config（不入 git 不入日志）**／`key_snapshot_file`＝缺省（data/key-snapshot.json）／`key_snapshot_ttl_seconds`＝缺省 3600／`key_snapshot_source_ips`＝`["192.168.31.230"]`（A 侧 UA 打标未就位前 UA 判据不开＝全 direct 现势对等，列入 IP 无副作用）。
4. 换窗重启：`switch_proxy.py`（停旧→看门狗拉新）。
5. 验收（票④-4 在岗面＋INSTALL 重启后件）：
   - 四态探针：无 key＝401 字节对等／`Authorization: Bearer`＝200／`x-api-key`＝200／错 key＝401；
   - `GET /ext.json`＝`ok:true`（缺 psutil 即解释器面回退，INSTALL 验收第 5 条）；
   - 台账页版本＝rev17u；带 key 会话一笔入账 key/fp 正确；
   - 拒行去处＝`rejects-2026-12-11.jsonl`（分账首见）；
   - 接收腿首拉活证＝`data/key-snapshot.json` 落盘含五枚 fp＋`_usage` 行＋stdout 状态行一枚零 token（KEYPULL rev2 增补）。
6. 回滚＝键册换回裸 key 备份（换册前 `cp auth-keys.json auth-keys.json.bak-<date>`）＋switch 重跑旧树（生产树拷贝前另存旧树备份目录）。

## 候裁一项（皮总）

- 第四枚 key（`cb34e937`，现 label None）：命名入册 / 退役出局。fp 册形制检查＝非空 label，None 不入。

## 遗留挂钩（不入本窗）

- ~~NAS 接收腿（R-2）候建~~＝已完工入本窗（OPS-1211-KEYPULL rev17u·QA PASS；A 侧 UA 打标＝PD-3 过渡态全 direct 沿册）。
- monitor gate_at×2／GS-2/4/5 断言旧案＝另票排程（架构席 §六 归属定性在册）。
- 两笔本地 commit（34207c1/0ef9e23）未推远程＝网络出口抽风候窗重试（不入换窗前置＝生产树走文件拷贝面）。
