# TK-UNIGW-SWITCHCTRL-20261217-1 · 控制面基建票（写面路由＋key 闸复用＋审计行＋管控页骨架＋split-switch 首挂载）

状态：released（主理放行 2026-12-17＝串行闸首位；draft→转正搬桶 tickets/；
租约经架构签注由 B2 lease-issuer 实例化＝两笔入账见 leases.jsonl；票面 v1.1＝签注轮
随转正笔修＝admin 页资产落位改插件自家目录＝表2-1 engineer 写域行原样实例化零扩权）

## 票头（登记区）

- 票 ID：`TK-UNIGW-SWITCHCTRL-20261217-1`
- 票型：开发
- 起草席位／修票权席位：架构席
- 开端读数：ANCHOR＝`f2f0768`（起草轮实跑 `git rev-parse --short HEAD`）
- 前置票：无
- 候裁点：**无**——控制链全部形制已由决策者落定（呈拍四~七·HR-20261217-SPLITSWITCH
  落定段＋HR-20261217-ADMFACE 分治总裁＝载体滚更为独立管控页），起草席不自行拍、
  亦无剩可呈项（四分自检过：已裁→不列）。
- 候处置完成条件：无（本票不产生候处置类登记）。
- 止痛归因声明：不适用（无损耗口径命名）。
- 回执收口并笔：不适用（起草席无放行登记字段；执行票放行时按票面尾段 append）。
- 放行登记落位：本票放行登记＝票面尾段 append＝不单落放行登记文件。
- 三问可答字段（机制类·三答必填）：
  ① 执行点问＝网关主进程（8080 内核宿主＋comfy-split 插件门）运行期执行——写面
  handler、申报面布尔 mtime 守卫读、审计行 append 全居仓内进程，无平台外 harness；
  ② 状态持有问＝仓机制层持有——开关真源＝申报面文件布尔（git-tracked 申报件），
  审计行＝out_dir 下 append 数据件，跨会话状态由仓内文件持有＝专家包零状态宣称不触；
  ③ 失效归属问＝失效（读不到申报布尔/审计写炸）由本仓工程师席位修复＝last-good
  兜底臂＋fail-open 审计归因先例形制在册＝我方能修＝仓机制层。
- 三域归属：仓机制层。
- 威胁实例背书：不适用（非威胁前提立项——写面闸形制＝呈拍七已裁复用现有 key 闸，
  非新增防护假设；直通模不设防＝裁文已明知并选择＝HR-SPLITSWITCH 如实注一行在册）。
- 产品闸状态：已过产品闸＝规格件＝PRDDOC v0.2 增补段 7.5＋九节（产品席起草半程
  `.collab/product/2026-12-17-注册表消费-范围意见-v1.md` 在册＋呈拍四~七全落定＝
  一闸三查随 HR 三件在册＝批次级判定件一票多指合法）。
- 产品符合性确认：票内可测验收③节 Gherkin 式锚（AC-7/9/10/11/12/13/14 具名引用＋
  机械读数）；关键例子＝AC-10「管控页翻开关 ≤5s 提交面行为随模切换零重启」。
- 前端三闸输入声明（本票含管控页骨架＝前端类）：
  闸一＝待核验路由/交互清单：`GET /comfy/admin`（页骨架）＋`POST /comfy/admin/split-switch`
  （开关卡：当前读数回显→二次确认弹窗→POST→回显更新→直通模开启常驻警示条）；
  闸二＝夹具具名＋非空判据：`tests/selftest_switchctrl.py`（新套·S 系钉非空）＋
  `tests/selftest_termdom_rename.py` 路由册静态钉随滚；
  闸三＝对照物具名：monitor 页现势 fetch-frame＋卡片化形制（管控页沿用其组件词汇＝
  零新造渲染框架）＋最低限度自查面＝浏览器真机过开关卡一轮（截图入回执）。

## 票体四字段（自包含）

### ① 目标

网关获得第一条受闸写面＋第一枚申报面热开关：`POST /comfy/admin/split-switch` 经
key 闸落审计行改申报段布尔，巡检/守卫拍 mtime 热读 ≤5s 生效零重启；独立管控页
`GET /comfy/admin` 承载首挂载对象（双模开关控制卡）；直通模（True）下提交整图
直投 D 段（计量 legs 单腿 full、零 T/V 编排），在册模（False·缺省）＝现势行为
逐字零变。

### ② 规格

**声明闭集＝本票唯一可写面（六枚）**：

1. `gateway/plugins/comfy_split/comfy_gateway.py`
   - 申报段布尔装载腿＝`_split_switch_face()`：(mtime_ns,size) 守卫缓存（
     `_WEIGHTS_CACHE`/`_TIER_CACHE` 先例逐字形制）读 plugin_declaration.json 申报段
     `split_switch.value`；缺位/坏值＝缺省 False＋一行归因 print（last-good 优先、
     无 good＝False）；禁静默猜值。
   - 写面路由 `app.router.add_post("/comfy/admin/split-switch", h_admin_switch)`＋
     页路由 `app.router.add_get("/comfy/admin", h_admin_page)`（均落既有 `/comfy`
     门前缀＝申报面 route_prefixes 零扩）。
   - `h_admin_switch`：key 闸复用现腿（与提交面同一闸＝AC-11 同闸语义）→ 请求体
     闭集 `{"value": true|false}`（其余形状 400 具名）→ 写申报面文件（原子写：
     tmp+os.replace）→ 回 `{ok, value, effective_by_s:5}`；
   - 审计行 append＝`out_dir/comfy-admin-audit.jsonl`：`{ts, key_fp, object:"split_switch", old, new}`
     统一形制（ADMFACE 控制链契约字段）；写炸 fail-open 一行 print 不拦控制动作
     （计量 fail-open 先例）；
   - 提交面消费腿：`h_prompt` 入口读 `_split_switch_face()`——True＝整图直投 D 段
     现腿（跳过三段拆分判定＝编排腿零触）、计量行自然 legs 单腿 family=full；
     False＝现行链路逐字零动（**在册模闸源现段仍＝族册，归 REGCONSUME 票刀二归一
     ＝本票不预动准入语义**）；在途任务按提交时模式跑完＝执行器既有语义零新机制；
   - 页骨架 `h_admin_page`：静态返回 admin 页（GET 只读零闸外语义；页内数据读取
     走既有 GET 面＋POST 带 key）。
2. `gateway/plugins/comfy_split/plugin_declaration.json`
   - 申报段新增 `"split_switch": {"value": false}`（开关真源＝条目35 白纸：真源在
     申报面）；其余段零动。
3. `gateway/plugins/comfy_split/admin/admin.html`（新）＋4. `gateway/plugins/comfy_split/admin/admin.js`（新）
   - 管控页最小骨架：单卡＝split-switch 控制卡（当前读数回显→二次确认→POST→
     回显更新）；直通模开启态页面常驻警示条；两面分治白纸＝monitor 页零改动零写
     请求（AC-13 grep 锁）；闭集其余 6 项对象不预建卡（YAGNI·条目39 分级排程在册）。
   - 落位注记（签注轮随转正笔修票·v1.1）＝页资产居插件自家目录（`admin/` 顶层不
     另请扩权＝沿表2-1 engineer 写域行原样实例化）；两面分治＝页面/请求面分治，
     与目录归属无关（monitor 页零改动零写面白纸不受影响）。
5. `tests/selftest_termdom_rename.py`
   - 路由册静态闭集钉随滚（在册 13→14 枚含 POST /comfy/admin/split-switch＋
     GET /comfy/admin）；
6. `tests/selftest_switchctrl.py`（新套）
   - S1 开关缺省 False＋申报缺位归因臂；S2 热翻布尔 ≤ 守卫一拍生效（夹具＝临时
     申报件）；S3 写面三态：无 key 401／错体 400／带 key 200＋申报文件落值＋
     审计行一行形制四键；S4 直通模提交面＝编排腿零触读数（桩计）；S5 在途按
     提交时模式（语义钉）；坏 JSON 申报 last-good 不误翻。

**禁动面（零触碰清单）**：`monitor/` 整面；`gateway/collector_proxy.py` 内核本体；
`gateway/keyauth.py`（复用＝零差分）；`gateway_weights.yaml` 与准入闸语义（归
REGCONSUME 刀二）；`split_rules.py`/`split_recipes`；`config.json` 运行树（换码窗
工序归主理）；A 契约面零触碰；push 冻结沿主理。

### ③ 验收标准（全部机械可判）

- `python tests/selftest_switchctrl.py` 退出 0 全绿；
- `python tests/selftest_termdom_rename.py` 全绿且路由册钉计数＝14（含两枚新路由）；
- `grep -c 'add_post' gateway/plugins/comfy_split/comfy_gateway.py` 随滚读数入回执
  且新两枚在册（grep 具名路由串命中＝1）；
- AC-11：无 key `POST /comfy/admin/split-switch` → 401 报文与提交面 401 形制逐字节
  对等（行为锁钉）；
- AC-12：切换一次后 `out_dir/comfy-admin-audit.jsonl` 尾行含 ts/key_fp/object/old/new
  四键（json 解析判）；
- AC-10（活体）：管控页翻开关→`git diff` 申报文件值变→≤5s 后带 key 提交直通模行为
  生效（直证入回执＝沿 HOTWIRE 撤/增申报 ≤5s 同款读数形制）；
- AC-13：`grep -c 'fetch.*POST\|method.*POST' monitor/monitor.js monitor/ext.js` ＝0
  （monitor 零写面直证）＋monitor/ 目录 git diff 零差分；
- AC-7（活体）：直通模下一张在册图提交→计量收口行 family=full＋legs 单腿（现册
  grep 该 prompt_id 行判）；
- AC-9：切换窗内三 Comfy 队列零在途读数＋全程 8080 pid 零变（零重启直证）；
- 邻面回归基线全绿（parity/consume_legs/termdom/monitor/obs/plugin_registry 六册
  沿现读数 51/0、16/16、67/0、92/92、26/26、53/53 只增不减）。

### ④ 边界约束

- 后置：TK-UNIGW-REGCONSUME-20261217-1（同文件写域＝串行闸机械序本票→该票；
  其刀二在册模闸源归一消费本票开关在岗）；
- 族册文件本体退役＝观察一拍后 OPS 薄票另立（不入本票射程）；
- 同源引用纪律：AC 编号真源＝PRDDOC v0.2 增补段；控制链契约真源＝HR-20261217-ADMFACE；
  本票不复写裁文正文只指；
- 不消费未落盘件：本票不依赖任何未在册验证件（key 闸/HOTWIRE/mtime 守卫全已在册）；
- 回执落 `.collab/returns/`（日期-票族-施工回执-席名-vN 形制）；完工 commit 前缀
  〔SWITCHCTRL〕；文档随滚（APIDOC 路由闭集 25→27＋MANIFEST 版本针）＝主理随滚件；
- 换码上线＝四段部署流程（装配→预览→人类闸→部署）沿册＝部署动作独立票闸在册。

## 租约段（票内·经架构签注由 B2 lease-issuer 实例化）

- path_globs：`gateway/plugins/comfy_split/comfy_gateway.py`、
  `gateway/plugins/comfy_split/plugin_declaration.json`、
  `gateway/plugins/comfy_split/admin/**`、`tests/**`
  （租约目形制＝写域行同款沿 INTK-0115 先例＝tests/** 射程内本票只写声明闭集两枚
  `tests/selftest_termdom_rename.py`＋`tests/selftest_switchctrl.py`，其余 tests 面
  写入＝越出票面声明闭集＝施工窗自约）
- deny_globs：`monitor/**`、`gateway/collector_proxy.py`、`gateway/keyauth.py`、
  `gateway_weights.yaml`、`config.json`、`docs/**`、`data/**`
- 席位 ID／票 ID／哈希：由状态机签发，非人工填写

## 放行登记（票面尾段 append）

（待放行笔）

## AC-13 措辞勘正段（开票席 append·2026-12-17·不改前文）

- 触发＝QA 节点4 判词 DEF-1（`.collab/audits/QA-NODE4-TK-UNIGW-SWITCHCTRL.md` §缺陷清单·
  定级 P2 登记级·归因开票侧）＋产品签认件 §五口径确认（`.collab/product/2026-12-17-SWITCHCTRL-产品签认-v1.md`·
  「行为面调用位钉为判据真源」成立·改笔权归开票席）＝本笔核销产品节点 5 预签条件①。
- 根因沿判词在册＝字面串 `grep -c 'fetch.*POST\|method.*POST' monitor/monitor.js monitor/ext.js`
  面值＝monitor.js 1／ext.js 0＝≠0 判据恒不可达：命中行＝monitor.js:934 prose 注释＝
  `git show 2b463d8:monitor/monitor.js | grep -cE` 直证系 ANCHOR 前既有；达成字面 0 需修
  monitor/＝触票自设禁动面白纸＝两白纸自斥。实施面不因此判红（QA 定性本席同判）。
- **勘正一（判据真源改锚）**：AC-13 判据真源＝**行为面调用位钉**——
  `grep -cE 'method\s*[:=]\s*["'\'']POST' monitor/monitor.js monitor/ext.js` 双 0
  （monitor 零写请求调用位＝0 为真源）＋`git diff 2b463d8..HEAD -- monitor/` 空输出
  （monitor/ 零差分）＋admin.js 唯一 fetch 目标钉死 `/comfy/admin/split-switch`。
  AC-13 本体命题＝「monitor 页零写请求＋管控动作不落 monitor 面」以行为面读数判定。
- **勘正二（字面臂补 ANCHOR 基线注）**：原字面 grep 臂保留为辅助观察面，补基线注＝
  **基线（ANCHOR＝`f2f0768`／前笔 `2b463d8`）既有命中不判红**——判据改相对式
  「对基线命中数零新增」（现读数＝基线 1＋新增 0）＝修字面即触 monitor/ 禁动白纸之
  两白纸自斥已消。
- 效力＝本段＝票面 append-only 勘正＝前文 AC-13 原文零回改；后续票引用 AC-13 时以本段
  判据真源为准（同源引用纪律沿④节）。DEF-LIVE-1 面值注记（kind=passthrough ⇏ 直通模开启）
  措辞落点归产品需求书增补段＝产品席笔已在册（qa2 建议原文点名），本席不代改。

