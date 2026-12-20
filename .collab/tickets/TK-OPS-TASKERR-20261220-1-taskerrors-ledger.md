# TK-OPS-TASKERR-20261220-1 — 分段任务败因簿册（task-errors 日分片新册·pid 自然键联接断环）（维护票·施工票通道）

## 票头（登记区）

- 票 ID：`TK-OPS-TASKERR-20261220-1`
- 票名：门面分段任务簿补 `task-errors-<day>.jsonl` 新册——lane except 收口臂＋per-host WS `execution_error` 帧两臂顺带入行（同写者闭集），prompt_id 自然键联接 metering close 行，接上「收口↔败因」断环
- 票型：**维护票（施工票通道）**——新增一枚簿册数据面（观测域 data/ 不入 git 真源律沿册）＋写手腿；零新增对外 API、零对外报文变化、非缺陷修复（证据链补全＝已认领欠账兑现）
- 档位判定：**微档（闭集 2 文件）**——详见「档位实裁栏」
- ANCHOR＝`dd627a2`（`git rev-parse --short HEAD` 当轮现算）；`git status --porcelain`＝空＝清洁窗（当轮现跑）
- 起草席位／修票权席位：架构席（维护票→架构席修票权沿册；本票面由主理按架构席意见书＋QA 席评审件直装，修票权仍归架构席）
- 修订记录：**v1**（初稿；放行前零施工；票面 append-only）
- countersign 呈报值＝现算 sha256(`TK-OPS-TASKERR-20261220-1`)[:16]＝**446e2e6a7888c57d**；族体 sha256(`TK-OPS-TASKERR`)[:16]＝**7e7679455c017058**
- 编号五路自查（当轮现跑）＝tickets/drafts 0／`.collab/` 全族 grep 0／`git grep` 0／`git log --all --grep` 0／`states.json` 无键／MANIFEST 0／CHANGELOG 0＝**七路计数全 0＝票号可用**
- 投递前对账槽行＝不适用申明：本票面零引用 claim 登记表实例件内主张（沿 QRYLEDGER／SETPATH 先例形制）

## 需求面值照誊（用户白纸·缘起在册）

1. **用户原话**（2026-12-20 09:22）：「拦截日志、请求日志、记账日志、错误异常日志，是否应该分开记录？」
2. **专家席双件在册**（当轮 SendMessage 投递回执＝唯一归档载体）：架构席《日志分册形制意见书 v1》（五裁：J1 按类型四分否决／J2 qf 不拆册维持／J3 task-errors 补册成立＋独立册＋pid 自然键／J4 保留面值入形制不建轮转码／J5 主理方案四处欠考虑已并入本票载荷）；QA 席《可审计性评审意见书》（对账链四环断两环＝受理↔任务、收口↔败因；补册后乙级可答；测项 T-1..T-10；不签红线＝T-4 配对判据＋T-6 敏感面消毒）。
3. **已认领欠账**＝A 侧 GitHub issue #4（十枚快败败因原文簿内不可考，我方回执 EXT-REPLY-20261219-DITFASTFAIL-ACK-v1 白纸认领此欠账）＝本票兑现面。
4. **QA 关联债不入本票**（防一票两靶）：requests 行缺 `prompt_id`（受理↔任务根断环）＝另立薄票候排；SEATLIVE console 断代＝本票白纸不依赖 console 兜底（见裁定段⑥）。

## 事实面（起草轮现读）

- ① 缺口本体＝`gateway/plugins/comfy_split/comfy_gateway.py` :3995-4013 lane except 收口位：`job.error = str(exc)[:500]` 内存态＋print＋close 行零错误文本＝败因不落簿。
- ② 当日簿面：metering 册 error close 行 102 枚 vs done 96 枚（QA 现读）＝零败因文本；宿主异常随进程 stdout（handler 化后腿 console 并入内核 stdio_tee＝ledger-service.log 可回读但非结构化镜像≠簿册）。
- ③ `leg-console.log` 末笔 12-15＝B 案 handler 化后腿进程并入内核的结果（架构席注记＝非缺陷，但 console 兜底臂＝死腿，本票不依赖）。
- ④ 三册写手形制在册先例＝独立锁三锁各族（:1028-1030）＋append-only 无 upsert（:992）＋fail-open 永不 raise（:1010-1011）。
- ⑤ `_named_close_stub` arm 闭集两枚 {submit_rejected, execution_error}（:339-341）＋legs 空⇔submit_rejected 派生律＋「://」→[host] 剔除律（:354-359）。
- ⑥ 纪元制现状：metering 册 ts=epoch int；requests/gate-events/rejects 册 ts=字符串日时（QA R-2）。

## 裁定段（主理按双席意见书装配·修票权面候架构席）

1. **新册**＝`data/comfy-split-leg/task-errors-<day>.jsonl`（日分片沿内核册制；观测域不入 git）。**行键闭集**＝`{ts, prompt_id, arm, error_class, error_head, fp, leg}`：ts=字符串日时制（从 requests 制＝跨账对读零换算，QA T-7）；arm 沿既有闭集两枚不自造名目（架构席 J5-①）；`fp` 随体单源律（校验时点一次读取，禁收口重读 :1271-1272）；`leg` 可选键（[seg,port] 沿 close 行 legs 面值）；缺位不带键。
2. **写点唯一**＝门面模块内单一写手函数（形制沿 `_task_metering_write`＝自带锁＋append＋fail-open＋永不 raise）；两臂调用＝lane except 收口臂＋WS `execution_error` 帧臂＝同模块同写者闭集不破（架构席 J3-a）。
3. **联接形制**＝独立册＋prompt_id 自然键；close 行零改动（不加 error_ref／不加 err 标＝YAGNI＋悬空指针否决，架构席 J3-b）。
4. **事件册语义白纸**＝一 pid 可多行合理（宿主每腿一帧＝归因粒度）；消费面按 pid 取首行对账 close 行（架构席 J5-②）。
5. **卫生硬条款**＝异常首行入册前过「://」→`[host]` 记号剔除＋截断 ≤512 字符（沿 :354-359 机械律）＋禁明文 key（只准 fp）＝QA T-6 红线。
6. **册语义边界白纸**＝本册＝索引面（pid＋arm＋败因首行），异常全文＝console 镜像面；对外口径只承诺「pid＋arm＋败因首行可考」，不承诺全文可考；本册不依赖 console 兜底臂。
7. **消费面闭集**＝日报/账单口径/`/ledger-*`/WebUI 对 task-errors **零引用**（QA T-9）；日终对账判据（QA T-4 红线）＝当日 metering error close 行数 == task-errors 按 pid 对齐行数，孤行只准显式 arm 孤类；此判据入 selftest 不入日报（日报口径零触碰＝架构席 R2 另票面）。
8. **保留策略声明面值**＝「日文件为保留与轮转最小单元，保留窗口属运维决策面不入码」；不建自动轮转码；例外条款＝单日 >100MB 或磁盘水位告警→运维薄票外部归档。既存门面三册无日分片＝形制不对称既存债如实登记，零迁移（史面零迁律），新册起算。

## 档位实裁栏（微档判据现裁）

1. 声明闭集文件数＝**2**（`gateway/plugins/comfy_split/comfy_gateway.py` 写手腿＋臂插桩＋`tests/selftest_taskerr.py` 新钉册一枚）≤5 微档阈值命中（沿 QRYLEDGER／SETPATH 微档案型）；
2. 零契约面／零状态机面／对外报文零变化＝`plugin_declaration.json` 零触（parity P1 钉零滚）；新册＝观测域数据面不入响应体；
3. 可逆回退＝换码回承诺态＝新册停写＝历史行零回改＝消费面零引用故零连锁；
4. 禁第二本账申明＝本册与 metering/admission/profile_events 四账各司其职扩四（三账分职注释 :989-991 先例延伸）＝写臂互斥闭集：`submit_reject_not_in_registry` 类拒因**已在 profile_events 在岗＝不入本册**（QA R-5 双写漂移防条＝T-10 互斥判据）。
   入档结论＝**微档**；错判即红条款未触发申明。

## 通道判定登记

①用户问询形制问题＝非缺陷票；②零新增对外功能面（数据簿册）；③守卫册随修＝新钉 selftest；④属证据链补全（已认领欠账兑现）＝**维护票走施工票通道**。

## §F 测项（QA 席 T-1..T-10 直誊·T-4/T-6 为 QA 不签红线）

- F-1（T-1 写点唯一）全仓 task-errors 文件打开点恰一处；selftest 钉文件名常量＋写手函数名。
- F-2（T-2 append-only）打开模式只 "a"；行数单调不减＋历史行逐字节不变（前后 hash 快照对读）。
- F-3（T-3 字段闭集）行键闭集＝裁定段①面值；野键行判红。
- F-4（T-4 红线·配对判据）fixture 构造 error close 行集↔task-errors 行集按 pid 对齐相等；close error 无 task-errors 行＝红；孤行仅显式 arm 孤类带 reason。
- F-5（T-5 截断）error_head ≤512＋超长显式截断尾标；禁裸换行（一行一 JSON 硬门；多行异常 fixture 验转义）。
- F-6（T-6 红线·消毒）fixture 塞含明文 key/Authorization 头值/宿主 url 的异常文本→入册行必脱敏（[host] 记号＋fp-only）；含明文即红。
- F-7（T-7 纪元）文件名日分片＋行内 ts 字符串日时制与 requests 册同制。
- F-8（T-8 fail-open）写失败＝stdout 归因＋不 raise＋不阻塞主路（先验红后随码，G4 先例形制）。
- F-9（T-9 消费面闭集）grep 日报/账单/`/ledger-*`/WebUI 对 task-errors 零引用＝守卫钉。
- F-10（T-10 覆盖＋互斥）lane except 臂与 WS 帧臂两臂各活体直证行；与 profile_events 既有拒因行互斥（同败因恰落一册，双写＝红）。

## 挂点与防跑偏声明

- 写手落点＝comfy_gateway.py 三写手函数族并列位（LEDGER_CONTAINER_AUTHORITY 缝注释同款沿册＝禁为容器换挂预埋＝架构席 R6）；
- 不触＝requests 册（prompt_id 补键属另票）／日报口径／`/ledger-*` 读面／metering close 行字段面／宿主侧代码（零写权面）；
- 装载＝随门面换码窗（8080 主进程重启窗）；与在途 watchdog 装载窗候拍面合窗另裁（主理择时）。

## 完工回执面（候施工席回填）

（待施工票完工后按回流四型格式回填。）
