# ADR-EXTENUM · 产出物透传律裁定（job.outputs 坐标面去枚举化）

- 票源＝用户（作者）裁定 2026-12-20 18:17（原话）：「产出什么就是什么，为什么要枚举」＋前帖「对于后端来说，所有产出物无论什么类型都是同一套逻辑」＝**产出物透传律**：网关对宿主产出一律零类型特判、零扩展名闭集，宿主报什么坐标就转什么坐标
- 出品＝架构席 2026-12-20（裁定件供主理誊录 ADR 本体入 docs/adr；本件＝裁定正文＋裁定后形制面值＋兼容与消费面影响清单＋§F 验收格建议＋施工刀拆法建议；零代码、零走账）
- 缺陷实锤在册＝MANIFEST 2.79 同窗观察债行（:1035）＝「注册收集臂 :1927 七枚扩展名闭集缺 .flac＝ACE 实产 flac 永不被枚举入 outputs 坐标＝类型特判违『产物体同套逻辑』律＝立 ADR 候裁（EXTENUM 族）」
- 取证方式＝现读在册（禁凭记忆）：插件查询面 `gateway/plugins/comfy_split/comfy_gateway.py` `_pick_output`（:1760-1784）＋`_newest`（:1749-1758，零消费者注记 :1744-1748）＋调用臂①注册收集臂 `_ab_face`（:1920-1951＝七枚闭集 :1927＋单对象收窄腿 :1931-1949＋整包兜底面 :1949/:1951；调用点 :2086/:2299/:3429/:3503）＋调用臂②V 段收腿（:3666-3673＝.mp4 硬编＋`{"92":{"videos":[…]}}` 重打包＋subfolder 反斜杠改写 :3672）＋passthrough 整包先例（:3696 `job.outputs = h.get("outputs", {})`）＋出包位 `Job.history_entry`（:314-331＝outputs 三键闭集 :317＋close stub 超集律先例 :324-330）＋`h_history` 三态出包（:4505-4522）＋`h_view` rev-VIEWSTAT 腿（:4533-4543）＋内部桥面对照 `_ab_save_face`（:1999-2015）＋T 段 9003 一致性校验腿（:3558-3576）；链内模板面 `split_graphs.py`（CACHE_NODE=9001 :51／DECODE_SIDE 含 92 :53／build_b keep 集含 92/950 :147）；对外文档面 `EXT-2026-12-19-C-A-CGW-API-DOC-v5.md` §2.3（:152 flac 样例 entry 在册）＋§2.4（:161-166 两步消费姿势）；回执面 `EXT-2026-12-15-C-A-CGW-CONTRACT-REPLY-v1.md` :23（entry 行制沿原生白纸）；守卫册 `tests/selftest_comfy_split_parity.py` P1 钉 comfy_gateway=`487334dc`（:454-460＝rev-VIEWSTAT 滚值）＋`tests/selftest_termdom_rename.py` 函数体钉族（`_run_h3_three_leg` `4c76700942f3` :1582-1583/:2374-2375/:3123-3124/:3624、`_ab_bridge_paths` `1099936c` 恒等沿册）＋`tests/selftest_viewstat_passthru.py`（VIEWSTAT 新钉册已在岗）；审计先例 `QA-NODE4-TK-UNIGW-LEGFAC.md` :17/:31/:78（flac 坐标经 passthrough 族整包出面＋`/view` 取字节 200 直证）。

## 一、裁定结论

**产出物透传律定态：job.outputs＝当发终段宿主 history entry `outputs` 面逐字节整包透传——零扩展名筛选、零类型特判、零归一化、零重打包。枚举腿全族退场，不留双形。**

1. **注册收集臂（`_ab_face`）＝枚举退场**：七枚扩展名闭集（:1927）＋`_pick_output` 逐 ext 试腿＋「单对象收窄」腿（:1931-1949＝把 job.outputs 从整包缩成一枚 obj）全部退场。`_ab_face` 重写为一行直取：`job.outputs = (getattr(job, "ab_entry", None) or {}).get("outputs") or {}`。四个调用点零触。
2. **`_pick_output` 整机退场**（不留双形，沿 EXPVIZ/GWFACADE「退场不留双形」先例）：其 **str 归一形**（:1772-1780）与 **`abspath` 合成键**随退场——网关不再合成任何宿主没报的对象；宿主自报的 str 列表成员以 str 原形随整包自然透传（零归一化＝str 成员出面包即宿主原形）。
3. **V 段收腿（:3666-3673）＝两件事切两半**：链内「收哪个」与对外「报什么」分治——
   - **对外报什么**＝`job.outputs` ＝ V 段 entry outputs 整包 verbatim（`"92"`/`"videos"` 合成重打包腿与 subfolder 反斜杠改写腿退场：改写本身即类型特判的下游产物）；
   - **链内收哪个**＝可留最小完成判定，但其**合法形制＝网关构造侧节点号直取**：`(vh.get("outputs") or {}).get("92")` 面缺位＝任务级具名 raise（92＝build_b keep 集/H3 模板现势存视频节点号＝网关自己注入/保留的构造事实，同 CACHE_NODE=9001 同源；零扩展名知识、零 MIME、零类名）。**合法最小选择器判据＝选择输入只许来自网关构造面（节点号/桥面具名键），禁一切宿主类型面值字面。**
4. **passthrough/full 族零触**（:3696 整包透传＝本律在岗既有先例，§三 a 直修起即如此；LEGFAC 审计 flac 出面直证即走此族）。
5. **换源律零兜底零扫盘沿册**：整包直取后「entry 空面＝空面」不补闸不造第三态（A 侧空 body 失败信号先例 API-DOC v5 §2.4 沿册）；`_newest`（:1749-1758）＝扫盘枚举祖形、现零消费者＝**同刀清算退场腿**（消于本刀或随刀登记，禁留无主码面）。
6. **射程边界（链内数据面≠对外坐标面）**：`_ab_save_face` 的 `type=="output"` 点验（:2013）、T 段 9003 str 对拍（:3569）、cond 推定名 isfile 点验（:3592）＝搬运/校验腿读**宿主原生字段**做链路动作、产物永不入对外坐标面＝**合法在场零触**；其合法前提登记在册＝只消费形制、不改写形制、不外露面。

## 二、现读取证台账（裁定所据事实面）

1. `_pick_output`（:1760-1784）＝按 ext 逐个试的枚举腿；str 归一形携合成键 `abspath`（:1779）＝该归一形专用私有键；dict/str 两形之外判缺＝调用方任务级错（换源律禁兜底注记在册）。
2. `_ab_face`（:1920-1951）＝枚举序 `.mp4/.png/.jpg/.webp/.gif/.wav/.mp3` 七枚闭集缺 `.flac`（ACE 实产 flac＝观察债行坐实）；命中且无 abspath＝收窄成一枚 obj（:1947），未命中/abspath 形＝整包（:1949/:1951）＝**同一函数内整包与枚举两形并存＝现状即双形**；本裁定＝整包形唯一化。
3. V 段收腿（:3666-3673）＝`.mp4` 单枚硬编＋出包重打包成 `{"92":{"videos":[{filename, subfolder(反斜杠→正斜杠), type}]}}`＝宿主 face 键名/节点键名/路径分隔符三面改写；H3 V 图 build_b keep 集含 92（存视频）与 950（音频族）＝**现状只报视频＝类型特判吞音频族坐标**（与作者前帖「所有产出物同一套逻辑」直接冲突）。
4. 出包面（`history_entry` :314-331＋`h_history` :4505-4522）＝entry 三键 prompt/outputs/status＋close 超集律先例；outputs 值原样 JSON 出（str 成员/嵌套 dict/列表均为 JSON 合法形＝整包透传零序列化障碍）。
5. A 侧消费口径（API-DOC v5 §2.4 :161-166＋CONTRACT-REPLY :23）＝「读 `outputs[*][*].filename/subfolder/type` 拼 /comfy/view」通用遍历姿势＝**键面（node_id/face_key/obj 三层）零变即天然兼容超集**；§2.3 :152 样例 entry 携 flac＝对外文档早已按原生行制承诺。
6. 守卫钉现态：parity P1 comfy_gateway `487334dc`（rev-VIEWSTAT 滚值）；termdom 函数体钉 `_run_h3_three_leg` `4c76700942f3`（本刀合法改码滚值）／`_ab_bridge_paths` `1099936c` 零触恒等沿册；VIEWSTAT 新钉册 selftest_viewstat_passthru 11/0 在岗。
7. MANIFEST 2.79 :1035 观察债行＝枚举分叉族三处定性在册（①V 收腿单链设计内 ②注册收集臂闭集缺 flac 立 ADR 候裁 ③本裁定覆盖）。

## 三、逐项裁据

### 1. 枚举＝缺陷类，不是缺陷

七枚闭集缺 .flac 不是「补一枚就完」——闭集天然不完备：.webm/.ogg/.mov/.txt 伴生面/宿主新节点类型无穷，补一枚＝下一次缺另一枚。作者裁定直指律：**类型知识不该住在网关**。整包透传后增量类型（flac/webm/任意陌生扩展名）装载即自然入面＝零新增枚举＝机判钉可证（§五）。

### 2. 现状已双形，退场无兼容代价

`_ab_face` 三条出路里两条已是整包（:1949/:1951），passthrough 族自 §三 a 直修起整包在岗且 A 侧按 §2.4 通用姿势消费直证在岗（LEGFAC 审计 flac 端到端 200）＝**收窄形才是少数派异端形**。键面三层零变＝加成员不减成员＝超集律成立，不适用换版（判据见 §四-1）。

### 3. 链内契约位合法，但必须换取值律

透传律辖「对外报什么」，不废「链内从哪段 entry 取、完成与否怎么判」：段选择（ab_entry/vh/h）＝链路结构事实零触；完成判定＝模板锚点节点号在场性（92＝网关构造面面值）＝零宿主类型知识。V 收腿现形违律点＝以 `.mp4` 字面判「有没有」＋以改写形报「有什么」；改后＝以构造号判「有没有」＋以宿主原形报「有什么」。失败语义保全：H3 无视频产出仍任务级错（具名文案随票面定形，禁「no video」类枚举文案复引——文案改判「V 段未报存视频节点面」族）。

### 4. 零开关随码

透传律＝正确性律非可选特性，灰度无意义（沿 TASKERR/GWFACADE 无开关随码先例）；开关＝把违律形保留成常驻分支＝违「不留双形」。

## 四、兼容与消费面影响清单

### 1. 超集律 vs 键形换代滚版：判据与裁定

三条件判据：①键面三层结构（entry→node_id→face_key→obj）不变；②值集合只增不减（收窄形退场＝原本被吞的坐标回面＝纯增量）；③A 侧在册消费姿势＝通用遍历（§2.4 白纸）。三条件全满足＝**超集律，契约零滚版**（契约加键沿超集律零滚版先例：INTK-0115、VISQUERY close 键）。不构成换版的反面核验：无任何既有键退场（`abspath` 从未出现在合法出包面——它只在收窄形合成路径可达，而收窄形本就是被裁缺陷形，登记「该键从未入对外契约口径」＝API-DOC v5 白纸 §2.3/§2.4 从不携 abspath）。

### 2. 消费面增量清单

| 消费面 | 现行为 | 裁定后 | 性质 |
|---|---|---|---|
| A 侧 /comfy/history | A/B 族视频单枚（V 收腿重打包）／audio 族 flac 坐标被吞（_ab_face 缺枚） | 整包超集：audio+video 全族、flac 回面、陌生类型自然入面 | 增量＝A 侧义务面转「按自身偏好过滤」＝知会帖落定，网关零参与 |
| A 侧取字节两步姿势 | outputs[*][*] 拼 /comfy/view | 零变（键面零变） | 兼容 |
| h_history/h_view/close stub | 既有三态＋close 面 | 零触 | 兼容 |
| 内部桥面（_ab_save_face/9003 对拍/cond 推定） | 读原生字段做搬运/校验 | 零触（§一-6 边界） | 兼容 |
| B 面（内核聚合/monitor） | 不消费 outputs | 零触 | 兼容 |

- 已知行为增量登记：H3 视频族 A 侧现收单枚 mp4，改后收整包（音频族坐标在场）＝若 A 侧存在「取第一枚/按类型过滤」假设属 A 侧动作面＝知会帖必列项，我方不代改。
- 改写面消失登记：subfolder 反斜杠→正斜杠改写退场＝改后出门＝宿主原值（A 侧拼 query 用原值＝ComfyUI 原生姿势本来即用原值，LEGFAC 直证同族）。

### 3. 零新增枚举的机判钉设计（夹具面）

- **文本级机判钉**（新钉册 `tests/selftest_extenum_passthru.py`，沿 GWFACADE「端口字面零命中」grep 机判同族）：comfy_gateway.py 生产码面四枚字面恰零命中＝`(".mp4", ".png", ".jpg"` 元组字面、`_pick_output` 名、`"92": {"videos"` 重打包字面、`"abspath"` 键字面。
- **行为夹具钉**：合成 history entry 三枚陌生扩展名（`.flac`／`.webm`／未知 `.qqq`）经 `_ab_face` 等价腿→job.outputs **深恒等**整包；str 成员原形保真钉；空面＝空面不 raise 钉。
- **钉随滚**：parity P1 `487334dc`→载荷后现值现算滚更（VIEWSTAT 现值为起点沿册）；termdom `_run_h3_three_leg` `4c76700942f3`→滚值随登（本票合法改码＝随修口径沿 OBSFIX/CONDCACHE/P5GATE 先例）；`_ab_bridge_paths` 零触恒等沿册。

## 五、§F 验收格建议

- **G-F1 整包透传三枚直证**：flac/webm/陌生 qqq 夹具 entry→outputs 深恒等（含多 node 多 face 混排形）。
- **G-F2 枚举退场文本机判**：四枚字面（§四-3）生产码面零命中＋`_newest` 零消费者清算直证（退场或在册随刀登记）。
- **G-F3 passthrough 族零回归**：:3696 腿哈希/行为逐字零变（既有整包形为基线对拍）。
- **G-F4 V 段完成语义保全**：92 面在场→正常收口；92 面缺位→任务级具名错（新文案在位、旧枚举行文退场）；两臂夹具各一枚。
- **G-F5 超集律对位核验**：H3 族出包含 mp4 坐标三键逐字＝宿主 entry 值（重打包/改写形零出现）＋音频族坐标在场。
- **G-F6 私有键零出现**：出包面 `abspath`/`"type": "cache"` 合成对象零出现。
- **G-F7 现网端到端（G5 现网格，候装载窗）**：音频族 split 族单 `/comfy/history` outputs 含 `.flac` 坐标→`/comfy/view` 携 status 取字节 200（与 VIEWSTAT 腿互证＝flac 坐标回面＋view 真 status 两腿同帧直证）。

## 六、施工刀拆法建议（票号族＝TK-OPS-EXTENUM-20261220-1）

- **单刀不合拆**：枚举族三腿＝同一律三处体现，拆多票＝半个网关过夜携枚举残留（违律态不应分窗存续）。档＝小档（三腿改写＋一清算腿＋新钉册＋随滚钉）。
- 写域（comfy_gateway.py 单件）：①`_ab_face` 重写一行直取；②V 段收腿改锚点直取完成判定＋整包出包；③`_pick_output` 整机删除；④`_newest` 零消费者清算退场；⑤各腿 rev-EXTENUM 注释落律源（作者裁定 18:17 原话指路）。
- tests：新钉册 selftest_extenum_passthru.py（G-F1/F2/F4/F6 夹具）＋parity/termdom 随滚钉。
- 对外文档随刀：API-DOC v5 §2.3 补注（outputs＝宿主整包超集、str 成员可能在场、A 侧按偏好过滤义务）＝另笔随滚或刀二，沿 APIDOC 随滚先例。
- A 侧知会帖（outbox EXT-2026-12-2x-C-A-NOTICE-EXTENUM-v1）：形制超集增量＋H3 族音频坐标回面＋过滤义务转侧＋`abspath` 从未在册澄清。
- 无开关随码＋换码窗装载（§一-4）。

## 七、VIEWSTAT 关系注记与装载窗

- TK-OPS-VIEWSTAT-20261220-1 已完结入链（笔 ed2ec80，comfy_gateway 钉 487334dc，MANIFEST 登记「装载候合窗」）。
- EXTENUM 码变同件（comfy_gateway.py）＝**两腿合窗装载建议成立**：一次换码同时生效「h_view status 透传」与「outputs 整包透传」两条待装载腿＝一个换码窗清两笔候载；EXTENUM parity 钉以 VIEWSTAT 滚值 487334dc 为起点随滚；G-F7 现网格即两腿互证格（flac 坐标＋view 真 status 同帧）。
- 装载前置三查纪律沿册（TK-OPS-SAFELOAD 候裁语境＝MANIFEST 2.79 :1034 事故注记）。

## 八、边界与非射程

- 射程＝job.outputs 对外坐标面三族（passthrough 零触／A-B 族／h3 三段族）＋枚举腿退场＋链内选择器取值律换判。
- 非射程＝A 侧过滤与采回策略（A 侧义务面）；宿主节点类型知识（永远不入住网关）；缓存搬运桥面（§一-6）；`/comfy/view` 语义本体（VIEWSTAT 已裁）；内核域（collector_proxy 零涉）。
- 观察登记：若 A 侧消费面存在单取/硬编 face 键假设，其暴露属知会帖回收项＝本裁定不预判。

——架构席 2026-12-20（裁定件·零代码零走账·本件哈希随 git 链）
