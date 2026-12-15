# QA 判词件 — TK-UNIGW-LEGFAC-20261215-1 节点4 验收（G-1／G-2／G-3／G-4）

- 席位＝QA（fresh 独立窗·全部判据现跑现读·回执自读数与主理健康探针读数一律不采信为判据）· 2026-12-15（验收窗 19:36–19:45 现跑）
- 现 HEAD＝`829bded`（main·ahead 6）· 载荷 commit＝`cca53ce`（现读 `git show --stat`＝四文件＝comfy_gateway.py +29/-2＋parity PINNED＋selftest_facade_route_arm.py 新册＋回执）
- 装载面单源现读＝`git ls-files -s gateway/plugins/comfy_split/comfy_gateway.py` → blob `8a92c134ea7817c7456cfc3460885836af6330d0` ＝ parity 册 :83 PINNED 新值逐字一致（现读该行＝"8a92c134…"/"M-E"＋LEGFAC 随修注在册）
- key 面＝`.scratch/A-CGW-KEY-20261215.txt` 现读注入探针内存＝本判词件与夹具输出零 key 明文／零凭据原值（只引路径与状态读数）
- 夹具＝`.scratch/TK-UNIGW-LEGFAC-NODE4-QA/`（gitignored）＝g1_g2_probe.py／g1_g2_out.json／g2_viewq_facade.bin／g2_viewq_up.bin／g3_route_arm.out／g3_parity.out／g3_proxy.out／g3_watchdog.out
- 零代码／零 config／零票面写／未 commit；对 8080／看护／comfy 腿只读（探针全 GET＋CIM/日志现读）

## G-1（R-1 回读断言）＝**FAIL（判据未达·非码回归·归因白纸＋裁定呈请）**

现网读数（带 key·8080·本窗现跑）：
1. `GET /history/cec5798ee1564c489a7db59f285d9df8` → **200** 但 entry 本体＝`{}`（空）；`status_str`／`completed`／`outputs` 全部缺位。
2. 全量 `GET /history` → 200·零键（history_size=0）。
3. 上游 `GET http://1101/history/<同 pid>` 直读 → 包裹层亦空 `{}`（1101 进程 created 14:06:12 现读在册＝该腿进程未换代）。

＝票面 §三 G-1 判据（entry 非空＋success＋completed=true＋outputs 含 `indextts25_00007.flac`＋全量含该 pid 键）**现网不可达**。

归因链（全部现跑现读）：
- 账本直证复跑＝`data/comfy-split-leg/facade_task_metering.jsonl` 现读 :15195 submit 行（ts=1797329843·该 pid·kind_task passthrough）＋:15197 close 行（ts=1797329867·outcome=done·lat_s=23.2·legs=[["full",1101]]）＝**该单出片事实仍在账**（终态 done 非清理非失败）。
- 码面零回归直证＝载荷 diff hunks 现读仅两枚（`@@ -5379,8 +5379,12 @@`／`@@ -5396,6 +5400,27 @@`＝全在 `handle_request` 异常链区段）＝`h_history`／`JOBS`／路由册零触＝G-1 被检码面未被本票改动。
- 成因＝8080 内核进程 19:34:47 滚码重启（见 G-4 链）→ `JOBS`＝模块级 dict（现读 :318）随进程换代失、全文件零持久化/恢复腿＝**票面 §一-6 白纸登记的结构性边界「换代窗形态下成立」被本次滚码触发**（§六 不做清单白纸＝history 持久面不建另票候裁）。
- 滚码前窗证据链（在册非本窗直证·如实分标）＝票面 §一-3 `requests:23088` 起 18:38:53 后同 pid 读回 200＋entry 面值（主理现读登记）。

**判词设计冲突登记（呈裁）**＝G-1「现网直证回读」与 G-4「滚码须重启 8080」在工序序上互斥＝滚码后 G-1 对历史 pid 必然读空（持久面零建＝本票射程）。判据体未预设该互斥＝登记为验收判据设计缺陷，处置三案呈主理裁定：①以滚码前窗证据链（requests 在册读回＋账本 done 行）回溯判 G-1 绿＋本登记随票；②A 侧重投同款任务同窗回读＝G-1 判据按字面重跑（新单＝A 侧动作，QA 对生产提交面零写不代跑）；③history 跨换代持久面另票根治后重验。

## G-2（R-2 修复后对读三笔）＝**PASS（三笔全绿）**

① 带 key `GET /view/cec5798e`（8 位形制·票面写法）**与** `GET /view/<full pid>` → 两枚均 **404**＋body 逐字三段体＝`{"error": {"message": "route not registered", "type": "route_error", "code": "route_not_registered"}}`＝裁定二面值逐字对钉；响应体零 `runtime_handler_failed` 字样（body sha16 `809a5b080c10c992` 两枚恒等）。

② 带 key `GET /view?filename=indextts25_00007.flac&subfolder=&type=output` → **200·115933B**；上游 `http://127.0.0.1:1101/view?...` 直读＝200·115933B·**sha256 恒等**＝`200edc836bf93987…`（前8 对在册基线 `200edc83…` 一致）＝字节对等零扰动；两 bin 落夹具（g2_viewq_facade.bin／g2_viewq_up.bin）。

③ **不带 key** 同两腿＋`/history/<pid>` 共三路 → **401 具名** `{"error": {"type": "authentication_error", "message": "missing or wrong API key"}}`＝8080 内核层现制（现读 `collector_proxy.py:1178 _AUTH_401_BODY` 常量逐字＝载荷零触 collector_proxy＝该腿零扰动码面直证）；闸先于路由＝401 不进新 HTTPException 臂＝门面闸层进程内等价臂由 route_arm F-4（无 key→401 `key_unset`）绿承担。

## G-3（回归邻面·基座口径＝anaconda 现跑）＝**PASS**

- `tests/selftest_facade_route_arm.py`（新钉册 F0-F5）＝**12 passed 0 failed**（exit 0）。
- `tests/selftest_comfy_split_parity.py`＝**51 passed 0 failed**（PINNED 新值对钉见头部行；raw 归一双态恒等腿在册含册）。
- `tests/selftest_proxy.py`＝**94/94 PASS**。
- `tests/selftest_watchdog.py`＝**70 passed 0 failed**＝本窗 wake 族**零红**（工程窗 67/3 三红＝对拍同红环境时序判定，获本窗全绿反向佐证）。
- 502 臂零退让现网直证＝G-2① 现网 route-miss→404 具名（旧码同请求＝502 具名＝唯一差异面）＋route_arm F-2（mock 真异常→仍 502 `runtime_handler_failed`＋print 行）＝不依赖 mock 的现网面已闭环。

## G-4（换代窗/滚码窗约束）＝**PASS**

- 日志字符串对现读＝`logs/ledger-watchdog.log:19272` `[2026-12-15 19:34:47] DOWN: 127.0.0.1:8080 refused connection -> relaunch ledger` ＋ `:19273` `relaunch issued: pid=41968 cmd=[cmd.exe /c …start-proxy.bat --no-pause]`＝与背景陈述字符串对上。
- 新 pid 父链 CIM 现读＝8080 listen pid **30428**（python `collector_proxy.py --config config.json`·created 19:34:47）← **41968**（cmd.exe·created 19:34:47）← **12752**（watchdog python·created 17:02:58）＝看护子代成立。
- 看护 12752 全程未动＝CIM created **17:02:58** 与日志 :19250 `watchdog started; pid=12752` 恒等＝三段序律对账成立（本窗形态＝看护未换代的滚码窗：8080 停→看护探针 5s 内自拉；看护自身零停零起＝不触换代窗三段律，换代窗收口沿 e41ae31 在册链）。
- 新码生效以证据为准（非以重启动作）＝三件齐：①现网行为差异面（G-2① 404 具名 vs 旧码 502 具名）；②ls-files blob＝PINNED 新值 `8a92c134…`（工作区现态＝新进程装载源）；③新进程 birth 19:34:47 晚于载荷 commit 19:26:08＝装载窗含载荷。

## 总判

- **G-1＝FAIL**（判据现网未达·根因＝票面 §一-6 已登记边界被滚码触发＝非本票码回归·判据-G4 时序互斥已登记呈裁）
- **G-2＝PASS／G-3＝PASS／G-4＝PASS**
- 全格不可直判全绿收口＝G-1 处置方案（三案见上）候主理裁定；本件为 QA 验收判词＝票 Status 流转与收口归签字席。

## claim 登记表引用申报

- 本判词件零引用 claim 登记表（全部判据＝本窗现跑现读＋票面/账本在册件现读）＝投递前对账槽行不适用＝如实申报。

（判词完·fixtures 用后由主理裁清）

---

## G-1 补验节（append-only·2026-12-15 19:51 续窗·主理裁定采案②）

原 G-1 FAIL 判语保留不回改（其读数＝换代窗边界面直证随票存续）；本节＝案②「新码下重投同款任务同窗回读」按判据字面重跑。

### 同款源构造白纸（呈裁指令第 1 条如实登记）

- `requests-2026-12-15.jsonl` 现读＝原单受理笔 :23066（18:17:23 `POST /prompt` seq 26537）**为 gate 元数据行不载 body**＝jsonl 无源可提。
- 图源改取＝上游 1101 全量 `/history` 现读，`1bc0a66d` 前缀完整 pid（其 outputs＝`indextts25_00007.flac`＝原单 cec5798e 的上游腿直证）之 `prompt` 字段＝完整图三节点 `1:LoadAudio / 2:IndexTTS2_5Node / 3:SaveAudio`。
- **同图直证（构造差异消解）**＝重投后账本新 submit 行 `wf_sig=3ff3cbd3503ec495` 与原单 :15195 行 `wf_sig` **逐字恒等**＝图指纹面同款＝非近似重放。

### 补验读数（全部本窗现跑·夹具 g1_resubmit_probe.py／g1_resubmit_out.json）

1. 带 key `POST http://127.0.0.1:8080/prompt` → **200**·新 prompt_id `a2b15d179fd241f4bc3413de71808e4f`（写面＝生产提交面一笔＝主理令案②授权·如实登记；账本新增 submit＋close 两行现读在位）。
2. 轮询 `GET /history/<新pid>`（带 key·间隔 3s·上限 180s）＝首笔（+0s）200 空 `{}`（执行窗内 running 语义沿 §一-2）→ **第二笔（+3s）非空**。
3. entry 本体判据逐条：`status_str=success` ✓／`completed=true` ✓／`outputs` 含 `3:audio:indextts25_00007.flac` ✓；全量 `GET /history` 含该新 pid 键 ✓。
4. 收口对账＝账本新 close 行 `outcome=done lat_s=1.0 legs=[["full",1101]]`（原单 23.2s→新单 1.0s＝上游腿进程 14:06:12 在岗模型已加载＝缓存提速·如实登记）；产物走 `/view?filename=…` 200·115933B（与 G-2② 同长）。

### G-1 改判

**G-1（新码下按字面重跑）＝PASS**（四判据全达）。总判更新＝**G-1 PASS（补验改判）／G-2 PASS／G-3 PASS／G-4 PASS**。随票登记存续两枚：①原 G-1 FAIL 读数＝JOBS 换代失面边界直证＝案③挂账（history 跨换代持久面另票候裁·主理已采）沿 §一-6 在册；②G-1 判据现网直证依赖窗鲜度＝判据设计时序互斥登记存续（后票 G 格拟定应预设滚码窗回读口径）。

（补验完·续 append-only·fixtures 用后由主理裁清）
