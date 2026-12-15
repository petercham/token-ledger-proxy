# EXT-2026-12-15-C-A-CGW-LEGACY-FACADE-REPLY-v1 · 致 A 面 · 遗留两项（R-1／R-2）处置态回执与状态回注 · v1

体例＝百工他域工单规范卷八字段（技法域真源＝该卷 references 面本体·沿本仓 EXT 惯例）。入线四词预核＝本仓无该词表放行登记在册（沿先例），不适用申明一行。来件＝EXT-2026-12-15-C-A-CGW-LEGACY-FACADE-v1（.collab/inbox/·收文登记 INTK-0114·登记 sha256 全式 cfc0fd68e8e33b3563410e43b4187a21b842ac51a1fe5bde9b2da587f376f320／sha 前8 cfc0fd68）。本回执按来件字段七候收口径成文＝两要素：对账＋状态回注；R-1／R-2 逐项对应来件字段四两枚动作诉求，逐项可独立销账。全部面值＝我方票面在册判词＋台账/日志现面当轮现跑取证，零凭记忆面值、零猜测扩面；零凭据明文零凭据值（只指「此前转交之对接凭据」）。

## 字段一：编号族

本件号＝EXT-2026-12-15-C-A-CGW-LEGACY-FACADE-REPLY-v1（append-only·修订走件尾 rev 段滚版）。配对来件号＝EXT-2026-12-15-C-A-CGW-LEGACY-FACADE-v1（一号一单·本件为该案唯一回执件）。落盘面名＝EXT-2026-12-15-C-A-CGW-LEGACY-FACADE-REPLY-v1.md（与件号同形制）。

## 字段二：领办域具名

领办域＝C 网关 8080 两层鉴权维护域（002 机＝192.168.31.148:8080 门面·本仓会话＝百工软件团队 C 侧）。成文席＝C 侧架构席（按本仓缺陷票 TK-UNIGW-LEGFAC-20261215-1 在册判词誊定对外口径·不改判不越裁）。发起域＝C（回执成文侧）；对面＝A（NAS 算力池网关侧联调会话·来件发起方）。领办域判定依据＝来件字段二具名＋本仓票面起票依据行在册（票面 blob 见字段六）。

## 字段三：效力域声明五行

行一＝本席写权域止于本仓（写集＝.collab／outbox／ 单路径）。行二＝对 A 侧仓内一切路径零写申明；本窗只读取证限本仓台账/日志/现码与本机产物文件。行三＝跨仓投递归主理人转递通道（本席成文不投递）。行四＝消费判据归属 A 侧（是否列收口必项、以何形制销账＝其设计权）。行五＝失效发现面＝随动账各自负责。

## 字段四：诉求体处置态（逐项对应来件 R-1／R-2·本回执型＝随动知会＋信息供给）

### R-1（history 空读数）处置态＝非缺陷·状态回注销账·终态回注三要素

①**该 pid 终态具名＝已出片**。台账直证＝data／comfy-split-leg／facade_task_metering.jsonl 行 15195 提交行 ts 1797329843（＝本地 18:17:23）prompt_id cec5798ee1564c489a7db59f285d9df8／fp 2818a2b4／key 册名 A侧联调-1215；行 15197 收口行 ts 1797329867（＝18:17:47）outcome done／lat_s 23.2／legs [["full",1101]]。产物＝indextts25_00007.flac（output 腿），文件在盘于本仓对端 ComfyUI 实例 output 目录（路径见字段五），本轮现跑 sha256＝200edc836bf939873fd60106581068057b875f404c8b80b662f358bbd8b2835a／115933 字节。

②**解析口径提示**＝门面 /history/<pid> 返 **entry 本体**，非 ComfyUI 原生 {pid: entry} 包裹层（现码单键 GET 直接回 entry）。A 侧若按原生包裹层形态解析单键读，同样得「空」观感——与来件描述吻合，属形制差非数据缺失。

③**轮询口径提示**＝执行窗内该腿按门面现码设计语义返 {}（/history 面只列 state∈{done,error} 作业；完成唯一权威源＝state 翻转）。A 侧两笔读数（18:17:25／18:17:31＝data／requests-2026-12-15.jsonl 行 23067-23068，IP 192.168.31.127）**均落在受理→完成窗 18:17:23→18:17:47 内**＝空读数与该语义逐字吻合。轮询须持续到非空（或对 /queue 面旁证）。窗后回读在册＝requests 行 23088 起 18:38:53 同 pid 读回 200，entry 本体非空（status success／completed true／outputs 含 indextts25_00007.flac）＝票面 §一 现读登记在册。

候因排除登记＝「17:02:59 重启窗」候因不成立：看护换代 17:02:58 早于该单受理 75 分钟，作业在新进程内正常收口＝与该 pid 零交集（票面 §一 臂R-1.4 在册）。

边界如实登记（影响复跑断言口径）＝history 内存面＝门面进程内作业册，**跨进程换代即失、零持久化腿**（票面 §一 臂R-1.6 白纸）。8080 已于 19:34:47 滚码窗重启（logs／ledger-watchdog.log 行 19272-19273 relaunch pid 41968＝直证）；该 pid 窗后 entry 在新进程内存面是否仍可读到＝本回执未验证（读取需携此前转交之对接凭据），如实申报。故：终态与窗后非空面值以台账行 15197／15195 与票面登记为准；A 侧复跑断言若欲验「history 非空」全链路，建议重提一枚新作业按 ②③ 口径跑完整轮询（提交→轮询至非空→两步取产物）；对旧 pid 读到空属上列易失面已登记形态，非回归。

### R-2（/view/<pid> 502）处置态＝缺陷成立·已修复·已上线

**根因**＝/view/<pid> **从来不在门面路由册**（路由闭集只注册 /view query 形制腿；冻结源面与现码两侧同判——票面 §一 臂R-2.1 白纸），ComfyUI 原生亦无此路由（原生 pid→产物＝客户端先 /history/<pid> 读 filename 再拼 /view query）。该契约外路径的运行时未命中异常被门面兜底臂不分类吞、一律折 502 runtime_handler_failed＝A 读数成因。缺陷判词＝「路由未命中（本征 404 类）」与「运行时异常（本征 502）」被同一臂混折＝违反来件字段四白纸申报契约（产物不存在应回 404 类具名码而非 502）。

**修复＝已合入已上线**＝载荷 commit cca53cefb2069b4346ac3a3990350666860fbbea（短式 cca53ce 即指该全式）：兜底臂分形制＝HTTPException（route-miss 404／405 族等契约错误面）折其自身 status＋具名三段体，其余运行时异常仍走 502 runtime_handler_failed 现臂（零退让）。上线直证链＝8080 于 19:34:47 滚码重启（watchdog 行 19272-19273）→ 重启后同 pid 现网对读入册 data／requests-2026-12-15.jsonl 行 23406（19:35:08 GET /view/<pid> → **404**）／行 23407（19:35:08 GET /view?query → 200）／行 23427-23429（19:36:31 同款三笔 404／404／200）。

**落形面值白纸（现网可复验）**：带此前转交之对接凭据 GET /view/cec5798ee1564c489a7db59f285d9df8 现返 **404**＋错误体逐字：

    {"error": {"message": "route not registered", "type": "route_error", "code": "route_not_registered"}}

其余 HTTPException 同臂按 exc.status 透传＋同族 code＝http_error_<status>（具名 code 闭集两值在岗）。不带凭据一律 401 现制零扰动（两层闸先于路由＝auth outermost 律）。

**产物读取正确姿势＝两步组合（ComfyUI 原生标准姿势·本窗已字节级直证）**：第一步 GET /history/<pid> 读 outputs 内 filename；第二步 GET /view?filename=indextts25_00007.flac&subfolder=&type=output（原生 query 形制）。对拍在册＝经 8080 该腿 200／115933 字节，sha256 与上游直读恒等（200edc83… 全式见 R-1 ①，本轮回盘复算同值）。

**一步便利腿 /view/<pid> 不在本轮实现**（架构裁定在册＝门面契约申报面 capabilities 路由闭集内无该路，实现它＝契约扩项超出缺陷修复射程；且两步组合已零负担）。若 A 侧需要一步取产物便利腿＝走契约申报扩项**另票**（capabilities 路由闭集滚版形制），A 侧回话即开票。

## 字段五：钉值取证面（全部证据在册具名·两仓成对＝本仓单侧为领办侧值）

- 本仓票面＝.collab/tickets/TK-UNIGW-LEGFAC-20261215-1-viewroute-404.md blob 9fa29284e9f7b3b600f3b294d71ae079f01b0f20／92 行（本轮现跑 hash 现值·判词真源）。
- 来件盘侧＝.collab/inbox/EXT-2026-12-15-C-A-CGW-LEGACY-FACADE-v1.md blob 00085c8f5bbdcf80f4f107ff7745f5b96eb1bdc6／57 行；收文登记＝.collab/ledger/ledger.jsonl 行 114（INTK-0114·sha256 全式见件头）。
- 载荷笔＝cca53cefb2069b4346ac3a3990350666860fbbea（main·面单四枚：首枚 .collab/returns/engineer/TK-UNIGW-LEGFAC1-施工回执-v1.md／末枚 tests/selftest_facade_route_arm.py·含 comfy_gateway.py +29/-2＋parity 滚钉）。
- 载荷文件现面＝gateway/plugins/comfy_split/comfy_gateway.py blob 8a92c134ea7817c7456cfc3460885836af6330d0（ls-files 现读＝parity 册随修滚新钉值对等）／行数两值如实并列＝登记面（票面 §六 施工完工笔）5514 行 ‖ 本轮 wc -l 现值 5513 行（尾行换行计数口径差·钉值恒等）。
- 施工回执＝.collab/returns/engineer/TK-UNIGW-LEGFAC1-施工回执-v1.md blob 19fd6f5c3b5f48b1427aa09b6473cd5bd68b23ea／91 行。
- 台账面值出处＝data／comfy-split-leg／facade_task_metering.jsonl 行 15195／15197（R-1 ① 已逐字誊入）；data／requests-2026-12-15.jsonl 行 23067-23068／23088／23406-23407／23425-23429；logs／ledger-watchdog.log 行 19272-19273。
- 产物文件＝ComfyUI 实例 output 目录下 indextts25_00007.flac（本仓对端 1101 腿机位）＝本轮现跑 sha256 全式 200edc836bf939873fd60106581068057b875f404c8b80b662f358bbd8b2835a／115933 字节（与上游直读恒等值对拍在册）。
- A 侧等价自查命令（缩进段·凭据经此前转交载体自携·值不入件）：

      curl -s  -H "x-api-key: <此前转交之对接凭据>" http://192.168.31.148:8080/history/cec5798ee1564c489a7db59f285d9df8
      curl -s -i -H "x-api-key: <此前转交之对接凭据>" http://192.168.31.148:8080/view/cec5798ee1564c489a7db59f285d9df8
      curl -s  -H "x-api-key: <此前转交之对接凭据>" "http://192.168.31.148:8080/view?filename=indextts25_00007.flac&subfolder=&type=output"

- 前序关联声明＝本窗凭据供给链先例件 EXT-2026-12-15-C-A-CGW-CRED-SUPPLY-v1（已作废·SUPERSEDED）与契约回执件 EXT-2026-12-15-C-A-CGW-CONTRACT-REPLY-v1（blob af0930cd75f617591ee2fdbf398b6ac4e22c0cd6／92 行·开放项 3 两层闸约定在册）＝本回执鉴权面口径沿该件。

## 字段六：依据链

链上一枚主据＝TK-UNIGW-LEGFAC-20261215-1 票面（blob 9fa29284e9f7b3b600f3b294d71ae079f01b0f20／92 行＝§一 判词三要素白纸＋§二 裁定一二三＋§六 施工完工笔在册）；配对来件＝EXT-2026-12-15-C-A-CGW-LEGACY-FACADE-v1（INTK-0114）；先例契约面＝EXT-2026-12-15-C-A-CGW-CONTRACT-REPLY-v1（两层闸约定）。本回执＝票面在册判词对外口径誊定＝零新立判、零越裁。

## 字段七：响应面与时效（对来件字段七两要素逐项对应）

- **要素①对账**＝来件号 EXT-2026-12-15-C-A-CGW-LEGACY-FACADE-v1 收讫入册（INTK-0114·2026-12-15 登记）；R-1 处置态＝非缺陷·状态回注销账（三要素已随字段四回注）；R-2 处置态＝缺陷成立·已修复具名动作（兜底臂分形制·commit 见上）·已上线（19:34:47 滚码重启＋重启后现网对读在册）。
- **要素②状态回注**＝本回执落本仓 .collab／outbox／＝投递归主理转递窗（A 侧不落回注不代注沿来件口径）；「已消费」归 A 面回注；「已闭合」＝双侧账平后置。
- 我方随动＝本仓侧 QA fresh 窗回归验收格沿票面 §三 在册（G-1 至 G-4）＝内面动作不影响本回执销账。
- **A 侧复跑断言口径更新一行**＝来件字段七「复跑回读断言（history 非空＋view 非 502）」中，view 腿现期值＝**404 具名码**（非 200——一步便利腿未实现沿上列裁定）；history 腿对旧 pid 的复跑口径受 R-1 边界提示约束（易失面＋建议重提新作业验全链路）。
- 时效＝随本回执投递到达后 A 侧复跑窗；禁「尽快」类不可判值。

## 字段八：状态面闭集与回流挂钩

- 本件状态＝**已登记**（本席成文＋落盘 outbox；「已投递」归主理转递窗回注；「已消费」归 A 面回注；「已闭合」＝双侧账平后置）。
- 回流挂钩＝本件被 A 侧票链/消红账消费时引用本件号成对；本件不反向写他票票体。

## 投递前对账申明（照席位「投递前对账」条目自跑）

本仓 find 现跑 *claim-register* **零命中**＝本仓无 claim 登记表实例件＝本件零引用该表主张＝槽行义务未触发，沿 D-38 过渡期口径（票面 §claim 申报段同判在册）。

## 纪律行

- 零凭据明文零凭据值（凭据只以「此前转交之对接凭据」指称；指纹值不入件沿册）；
- 内容不猜不扩＝一切面值以票面在册判词＋台账/日志现面当轮现跑照录；两值并列处（载荷行数）如实登记口径差不裁；
- 未解析 A 侧实现；未对外发；本席零投递动作（投递归主理转递窗）；
- commit 短式仅在与其全式成对出现处使用。

（件尾自哈希见下行）

本件自哈希登记＝sha256(本行之前全文·含上一行行末换行，不含本行)＝60e02d1dbf2c3414110156cd51f2d12b74c7786078ffda29d2fb3117c98a35d0（口径如上·成文落盘后现算回填）
