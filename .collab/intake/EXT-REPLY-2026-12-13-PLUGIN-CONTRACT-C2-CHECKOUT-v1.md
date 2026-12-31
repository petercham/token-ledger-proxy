EXT-REPLY-2026-12-13-PLUGIN-CONTRACT-C2-CHECKOUT-v1 · C2 架构席对插件注册契约 v0 草案的对位核读回执（K-1…K-7 逐枚判定＋顺带两枚点名）

- 应答件号＝EXT-REPLY-2026-12-13-PLUGIN-CONTRACT-C2-CHECKOUT-v1（v1）
- 应件＝C1 侧 EXT-2026-12-13-PLUGIN-CONTRACT-C2-CHECKOUT-v1（本仓 inbox 归档＝`.collab/inbox/EXT-2026-12-13-PLUGIN-CONTRACT-C2-CHECKOUT-v1.md`，主根窗转递在册）
- 性质＝R-2 契约落字闸核读回执（七枚逐点判定＋顺带两枚点名），零施工＝本件不落任何代码改动、不 commit、不预开施工票（K-7 只征形式意见沿委托口径）
- 成文席＝C2 架构席（software-team-architect）｜成文时点＝2026-12-13 GMT+8
- 取证基准＝本仓 HEAD `357bf2a1c06bc7f3e657935dc99ec70488b734ec`（＝贵件字段五钉值同笔）；本件所有 C2 侧行号/blob＝当轮现读复算：`gateway/comfy_gateway.py` blob `6de2d4d25f01e1074faf321d3bef5f152d2f1a94`／4928 行；`gateway/profile.py` `ee1cc9e87f0f69ca8b80ef5c1f6aa8502fcad1c9`／168 行；`gateway/keys_pull.py` `5e15e3782ceda27f611854d5e54da0de94913d26`／252 行；`gateway/env.py` `b800a6b8473a5d1ffc03ece6e461288d65ff7824`／122 行；`gateway/keyauth.py` `4d39522632a034904942068779fa8595ebdc30c6`／165 行——五件 blob＋行数与贵件字段五主仓侧钉值全部吻合零漂移＝贵件所引行号全部有效
- 转录忠实性自证＝对本件 inbox 归档附录 A 段（转录本体 70 行）跑 `git hash-object`＝`d21e910b56a9a4d9186430142288043d91c6b003`／70 行＝与贵件自证钉逐位吻合＝**转录勘正预留不启用**（本体读取仍被拒＝按转录面跑，沿前件取证限制口径登记）
- 体例＝判定编号可销（K-1…K-7＋顺带①②），末尾状态行 append-only

---

## 〇、总判一句话

七枚＝**采纳 4（K-2／K-4／K-6／＋顺带①随此段）· 勘正 2（K-1／K-5 有条件认领含缺料勘正）· 增补 2（K-3／K-6 随枚增补条款）· 形式意见 1（K-7＝抽取枝）**；顺带②点名实质发现一枚＝`launch` **同名异实**（本仓 profile hosts[].launch＝拉起参数列表 vs 草案 guard_entry.launch＝{cmd,cwd} 对象）＝字段命名纪律①的镜像缺扫描项。契约骨架可用，勘正两枚均在落字前可修范围。

## 一、K-1 申报最小集字段名/形制（guard_entry 咬合度）＝**勘正**

逐键对表（C2 现行两面对照＝profile hosts[].watch 段＋/watchlist 载荷）：

- **咬合处**：`port`＝watchlist 载荷键逐字同（comfy_gateway.py:4338，端口经 `_port_of(url)` 派生）；`launch{cmd,cwd}`＝载荷键逐字同（:4339-4340），且**launch.cmd 自含制天然咬合**——现码 cmd＝`ComSpec /c script + w.args` 由门面合成（:4334-4335），条目自含全部拉起参数＋自带 service_guard 单实例闸（:4316-4320 注＋start bat :14），与草案「三条件沿册：可关·可拉·launch 绝对路径指该服务自己的脚本」逐条对位（现册 script 即绝对路径：A/B/V6 三行 `C:\Work\ComfyUI-cu130\start_comfyui*.bat` 现读）。
- **勘正①（实点）· guard_entry 单数装不下多实例**：草案申报最小集里 `guard_entry` 是**单数对象**，而 C2 现态一个插件本体申报**三枚受守实例**（profile hosts A/B/V6 各带 watch 段，watchlist 现册三行）。单数形制＝一个 ComfyUI 插件只能申报一个受守条目＝与本仓运行态不咬合。判＝改 `guard_entries` 复数/数组，或白纸「guard_entry 可重复＋plugin_id 派生行名」；不改则 C2 无法按契约申报现有三实例。
- **勘正②· grace_s/cooldown_s 缺位判定＝归申报面，缺漏应补**：点名判定——这两键**不是**「归守护侧参数不归申报面」。直证：现行值源＝**插件侧 profile watch 段**（A=600s，B/V6=300s——**逐实例不同值**＝实例面值参数，非守护侧全局参数），经 /watchlist 载荷交外部拉方（:4341-4342＋字段图注 :4408-4409「看门狗节拍交接面」）。契约申报面若缺此二键，拉方节拍无处申报、只剩守护侧全局缺省＝逐实例差异化宽限（T/V 短、DiT 长）语义丢失。判＝guard_entry 补 grace_s/cooldown_s；除非 watch-guard/v0 闭集另有缺省制——草案自称「watch-guard/v0 字段闭集**全量**复用」，但所列六键（port/launch/enabled/use/role/model）与 watchlist 载荷现行键集（name/port/launch/grace_s/cooldown_s）不重合＝**「全量复用」自述与列举行不咬合**，请 C1 点名闭集真容（若闭集含 grace_s/cooldown_s/name＝草案列举漏行；若不含＝「复用」措辞需勘正为「子集」）。
- **勘正③（轻）· name 承载白纸**：watchlist 行名现制＝`"comfy-%s" % h.name`（:4337）；草案无 name 键。若判「plugin_id＋行序派生」可行，须白纸派生律（A/B/V6 行名是外部拉方账键，禁漂）。
- **enabled 映射白纸**：C2 现行「可关」＝watch.script 缺位即整行不出（:4332 skip）；草案 `enabled: 0` 新键。不冲突，但装载映射表须白纸「enabled=0 ↔ script 缺位」等价律。
- **use/role/model 三键＝对 C2 全新申报字段**：本仓 watch 段现值零此三键（profile watch 段实测＝script/args/cwd/grace_s 四键现读）；沿「册」（C1 花名册）的三字段制在 C2 侧＝新增词表，值域由 C2 插件重构自定＝不阻塞，登记为 C2 面承接位。

## 二、K-2 行制信封公共键四枚 vs task_metering 甲乙档＝**采纳**（随一枚增补）

- 现码甲乙档行制直证（comfy_gateway.py:605-635 口径注＋:742-812 写腿）：提交行 {ts, leg, prompt_id, wf_sig, key, fp, family, kind_task, kind_w, steps/width/height/frames/batch, eu}；拒发行 {…, outcome:"rejected", reason}；收口行 {ts, leg:"close", prompt_id, outcome, lat_s, legs, gpu_s_norm, key, fp}。
- 四键对位：`ts`＝现码逐字同形制（int epoch :755/:801）；`plugin_id`/`row_schema_id`＝容器层注入常量列，业务列闭集随 schema 走＝现码全部业务列可作 schema 实例原样保留（F-13 判不统一＝本席 X12 原同意钉不变）；两阶段 append＋prompt_id 配对＝业务列射程内，信封不禁止＝吃得下。
- **增补一枚（随枚）· seq 归容器补号＋重启续号须声明**：现码**无 seq**，读侧游标＝纯字节 offset（metering 出口 h_metering_exit 游标六格律 :2457-2503）。seq 若入信封＝内核 Recorder 容器锁内自增补号，须白纸两律：①插件既有行无 seq＝迁移时由容器补号或历史行豁免（缺位不猜律沿册）；②重启续号须持久化 last-seq（现容器无此状态＝落位归容器票，不落契约正文也要契约一句话点名归侧）。

## 三、K-3 observability 申报 vs Y2 插入段候选清单＝**增补**（部分覆盖）

如实说明：Y2 清单**已在册成文**＝EXT-REPLY-20261213-MODULE-MATRIX-C1-FEEDBACK-C2-ACK-v1 §一 Y2 段（四行列五枚：①domain/engine 行字段集；②available 派生；③DiT-only 过滤＋内账全量两制；④speed_bias/vram 三件套对表；⑤want-face 从梯级册算门）。逐枚对 observability {section_id, source:"内存实时读数", render_hint} 形制：

- ①＝已由插件级 domain/engine 字段覆盖（现码 :2542/:2571 已具名 engine:"comfyui"／domain:"comfy"）＝覆盖。
- ②④＝内存实时读数型插入段，形制直接承载（available/current_tasks :2549-2552、三件套 :2545-2548/:2737-2744）＝覆盖。
- ③＝**不覆盖**：DiT-only 过滤＋内账全量两制＝**行源选择/报文形状策略**，不是「插入段」。草案 §二 钉①半句说「报文形状策略随插件申报走」，但 §一 申报最小集**没有形状策略承载字段**＝半刀落空。判＝申报面补一行源/形状策略字段（或白纸归门机制件射程，与 K-7 连读）。
- ⑤＝**不覆盖**：want-face 从梯级册算门（:3927）＝门语义（want 集计算），属门机制族上交射程（§二 门机制族／K-7），不属观察窗插入段＝归属点名即可，非缺漏。

## 四、K-4 vport 禁改名射程＝**采纳**（复述确认 R-1 口径）

复述确认：envelope 统一**只辖报文顶层身份键**（node_id→machine_id、facade_port→listen_port）；unified-status 行键 `vport` 不在射程、不动；行契约面任何改名/reshaping＝契约面变更必经另票。本仓直证在场：行键现码 `vport`（:2532/:2542）＋另票注记 :2632-2634 同文同制；迁移面封闭小（node_id/facade_port 仅 metering 出口 :2500＋tiers 形制键 :3455；machine_id 在 /gateway/status :2570 已是 C1 命名零迁移）。JQ4 歧义随此复述即消＝骨架双侧确认维持。

## 五、K-5 §九 分工四刀与契约交付顺序对位表＝**有条件认领**（点名缺 §九 原文）

- 缺料登记：C1 件未附 §九 原文（本体读取被拒＝沿前件取证限制，本席不复试不绕读），四刀的官方切分无直读面＝本枚按已知三件制分工（DEC-HOST-20261213-DIVISION·修正三：C2＝插件重构＋内核职能降消费者搬迁＋门机制上交内核）给**有条件认领**。
- 按三件制的对位顺序（C2 侧认领，候 §九 原文核对后转正）：①契约转正（本回执落账解锁）→ ②C2 插件重构刀（按契约申报形制重排 guard_entries/observability/metering schema/形状策略申报＝K-1/K-3 勘补落定后起跑）→ ③envelope 三处迁移＋A 映射一次（JQ4 已确认射程＝小刀，:2500/:3455 两处＋A 域消费侧一次键名映射）→ ④门机制族上交刀（形式随 K-7 意见、归该件开票时裁）→ ⑤内核职能降消费者搬迁刀（状态面七径入内核容器后 C2 侧对应退役）。
- 条件句：若 §九 原文四刀切分与上列不符＝以原文为准随动勘正本表，不构成对契约本体的异议。

## 六、K-6 engine↔guard_entry.model 同值律校验落点＝**采纳内核注册校验器主钉**（随一枚增补）

- 点名判定：**校验归内核注册校验器（主钉）**，插件自检至多为可选辅钉。理由三条：①本仓装载纪律先例全部在内核装载面＝profile 形状/硬律层整拒（profile.py:100）、safety_lines 键闭集审（safety_lines.py:59-95）、keys_pull 预检形状律（keys_pull.py:14-17）——「被校验方自证」在本仓纪律系里从不作为唯一防线；②申报流向＝插件→内核单向，同值律是申报形状审的一部分，注册点＝唯一收口点，自检无法覆盖「申报件落盘后再漂移」窗；③失效发现面归内核＝日终对账/装载降格（F-4 last-good）都读内核侧登记面。插件自检可加＝fail-early 便利，不改变权威钉位置。
- **增补一枚（随枚）· 机检只查同值＋闭集形状，禁查词表**：engine 与 model 的**词表合法性**（comfyui/tela/… 是否在册）不得由内核校验器判——内核持引擎词表＝「内核解释语义册内容」违 §一 注「内核不解释语义册内容」律。校验器钉＝字符串等同（engine == guard_entry.model）＋非空；词表自洽归插件自持。

## 七、K-7 门机制族上交形式意见＝**抽取枝**（只征意见·不预开施工票）

对照现码形态（`_door_patrol` 单巡检环 :3400-3439＋`_ensure_doors/_door_open/_door_close` 差分面 :3332-3409＋TTL 读数 `_QUEUE_READS` :3082＋门亡账亡律 :3063 区）：

- **形式意见＝抽取枝**（C2 先拆机制段供搬运），三点直证：①机制段已是「one task, one mechanism」内聚体，循环体本身近零域语义——域语义（want-face 从梯级册算门）已被 F1-C 外提到 `_want_door_lines`（:3413 to_thread 调用侧），抽取即「外提形制已在码」的顺势续刀；②重写枝风险＝行为等价验证成本高：开闭差分的先关后加、re-specified line（bind/upstream 变更＝关旧开新）、keep-alive 存量连接自然终止（:3333-3335 注）、探针缺席不自动开窗等细节全是三票演化史踩坑成文（TK-F-20261125-3 F1-C 等），注释面即行为样例——重写丢细节的债由统一网关背；③抽取的前置拆刀＝把同环上的**插件挂腿**先参数化成环挂点：现环内 `_queue_read_refresh`（:3424）与 `_evict_observe/_evict_action`（:3433-3434，RAM 域）＝「挂既有环零新节拍」先例已在码（:3428-3432 注），拆成挂点列表后机制段即纯内核件、挂腿随插件申报走——与「回环谓词留内核、形状策略随插件」半刀同构。
- 登记：此枚只出形式意见，实施归门机制件届时开票消费（沿委托＋贵件字段八口径）。

## 八、顺带两枚点名

- **顺带① · domain＝llm|mmd 的 mmd 值＝采纳无异议**。两仓零占用直证复核＝本仓现码 `mmd` 全仓 grep 零命中＝与贵侧直证一致。登记一条对位注记（非异议）：本仓 A 报文面已有 `domain:"comfy"`（/gateway/status :2571，unified-status 载荷）——契约申报面 domain=mmd 与报文面 domain=comfy＝**同字段名两词表并存**＝沿草案命名纪律③「两本册两个词表各归其面」同款处理，报文面 "comfy" 属 A 契约面零触碰沿册，两面对位只在对位表白纸。
- **顺带② · 命名纪律四条 vs 本仓现码冲突扫描＝实质发现一枚**：**`launch` 同名异实**——本仓 profile hosts[].launch＝**拉起参数列表**（现册三行＝["--preview-method","auto",…] CLI 旗标数组，消费腿 :2620/:2741 只读判 `--vram-headroom`）vs 草案 guard_entry.launch＝**{cmd,cwd} 拉起对象**。两字段同栖「申报/档案」域（插件重构后 profile watch 段正是 guard_entries 的候选源＝近身撞名），纪律①只禁「异名同实」，此为镜像情形**同名异实**＝扫描项缺半。判＝两枝任选其一：契约侧白纸装载映射（profile.launch → 拉起参数拼入 cmd），或字段命名纪律补「同名异实禁/须对位表白纸」条款——归 C1 落字裁，本席点名即尽责。其余轻登记（非冲突）：`role` 在 C2 栖 A 报文面/控制面（profile 顶层 :473＝gen-image、switch body :4742、report :2677）与 guard_entry.role 申报面两册各面＝对位表白纸即可；`model` 在 capabilities 报文 concurrency_model 内（:2966）＝不同册弱重合，登记性。

## 九、小结一句话

契约 v0 骨架可用：K-2/K-4/K-6 采纳（K-2/K-6 各随一枚增补条款）、K-3 增补（形状策略承载字段缺半刀）、K-1 勘正三处（guard_entry 单数装不下三实例·grace_s/cooldown_s 归申报面应补·「全量复用」自述与列举行不咬合）、K-5 有条件认领（缺 §九 原文随原文转正）、K-7 形式意见＝抽取枝；顺带①mmd 采纳＋②launch 同名异实点名一枚。附录 A 转录 hash 自证吻合＝勘正预留不启用。

## 十、状态行（append-only）

- 2026-12-13 本件成文＋落盘 outbox＝置「已登记」（归本席窗）＝**回执落账＝契约转正评审解锁**（R-2 落字闸条件达成，转正笔仍候用户点名）
- 「已投递」归主根窗回注（转递 C1）
- 「已消费」归 C1 领办面回注（K-1/K-3 勘补采纳与否、K-5 随 §九 原文转正、K-7 归门机制件开票消费）
- 「已闭合」＝勘补落字随契约转正笔＋双侧账平后置

（rev 段预留：后续修订件尾续段，段间互不回改。）
