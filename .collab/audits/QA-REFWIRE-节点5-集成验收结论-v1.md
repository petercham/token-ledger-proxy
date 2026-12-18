# QA 节点5 集成验收结论签 · TK-DEFECT-REFWIRE-20261217-1 · 2026-12-18

- 席位＝QA 新鲜实例（qa-refwire-n56）·节点5 签字集两枚之二（本件＝集成验收结论；release-qa 签另件＝`.collab/audits/QA-REFWIRE-节点5-RELEASE-QA签-v1.md`）——节点4 判词（qa-refwire-n4）不在本窗自评面＝不自写自判沿册
- 开窗锚＝HEAD `52c32db`·工作树 tracked 零脏·被验实体＝载荷笔 `69ddbda`（已换码上线＝pid 39540·12:02:30）
- 红线遵守＝活体面零 GPU 触点（GET status 只读＋qwen POST 受理前拒＝不进实例零提交沿节点4 同判）；账本零触零手改；票面零触；RoundAbout 真源只读；git 零写；本三签件记账归主理收口笔
- claim 登记表引用申报＝本签件零引用 claim 登记表实例件＝投递前对账槽行义务不适用＝如实申报沿前票同判在册
- 解释器口径＝基座 anaconda `C:/ProgramData/anaconda3/python.exe`（本席自跑不采信任何回执读数）；活体键＝`.scratch/BREGSYNC-1217/smoke-key.txt` 只读引用（值不落件）

---

## 签面 · 集成验收结论 ＝ **通过（集成面判定成立）**

**结论声明：REFWIRE 最小刀（第十一字段入闸＋受理腿具名拒臂＋渲染后守卫两臂）并入网关现势整体——`/comfy/generate` 语义提交路／`/comfy/prompt` 整图路／`/comfy/upload/image` 上传路＋split-switch／管控面并存互不降级：六守卫册独立复跑全绿恒等、现网门面健康三段在岗、活体 qwen 格具名拒现网终证在位、零回归面账本直证在场——集成面判定成立。**

### 取证一 · 六守卫册独立复跑（本席现跑·仓根现跑）

```
selftest_registry_consume    RESULT: 46 passed, 0 failed     ✓
selftest_comfy_split_parity  RESULT: 55 passed, 0 failed     ✓
selftest_consume_legs        17 checks, 17 green, 0 red      ✓（C8 零触＋C9 h_prompt 段哈希恒等钉绿）
selftest_monitor             92/92 PASS                      ✓
selftest_plugin_registry     RESULT: 53 passed, 0 failed     ✓
selftest_termdom_rename      RESULT: 67 passed, 0 failed     ✓（路由册 17 枚不变·本票零新路由）
```

＝与节点4 判词件在册六值（46/0·55/0·17/17·92/92·53/0·67/0）**逐册恒等**＝守卫面无衰变；＝载荷笔 `69ddbda` 后（补宣⑤落位笔 `52c32db` 只触 `.collab/`）集成守卫面全绿。

### 取证二 · 现网门面健康（GET /comfy/status 只读单发）

- `GET /comfy/status` → **HTTP 200**；`segments` 三段角色聚合行制在岗＝`{role:D, instances:1, up:1, all_open:true}`／`{role:T,…}`／`{role:V,…}`＋`instances_total:3 / instances_up:3 / in_flight_total:0`＋ports 面 comfy-A(1101, D, open, upstream_up)＋registry 数组（qwen-image-2.1／qwen-image-2.1-turbo 等在册渲染＝注册门面可读）；
- 对照臂：无键请求 → 401 `authentication_error`（闸面先于路由＝沿 REGCONSUME 主理首窗闸面语义零变）；
- 进程身份现证＝pid 39540 在场·StartTime 2026-12-18 12:02:30（＝载荷笔 12:01:46 之后）·Path `C:\ProgramData\anaconda3\python.exe`＝换码后进程即被验实体。

### 取证三 · 活体 qwen 格单发复跑（现网生效终证）

- `POST /comfy/generate {"model":"qwen-image-2.1","params":{...}}`（不带供给面）→ **HTTP 403**＋`{"type":"admission_error","code":"references_unsupplied"}`＋具名 message（`registered entry carries reference slots (references images/videos/audios) but this path has no reference supply face`）＝**字面逐字到位**＝与节点4 活体路读数恒等；
- 计量账只读现算：`facade_task_metering.jsonl` submit 行 before/after＝**150/150 delta=0**＝活体拒不落计量提交行（403 族零行形制现网再证）；
- 红线＝受理前拒零实例提交零 GPU 触＝与节点4 活体单发同判相容；本发＝现网生效终证（DEF-LIVE-2 病灶「既不用也不拒」在现网闭）。

### 取证四 · 零回归面（引用在册＋账本侧复算·不重采）

- 非参考族活体路锚在册可引用＝`minimax_h3_t2v` `602bb0d7…` **换码后**（ts 1797566559＝12:02:39≥pid start 12:02:30）submit＋close `outcome=done lat_s=139.0 legs=[[A,1101],[B,3001]]`＋同窗 `minimax_h3_i2v` `faca36d3…` done 185.8s＝非参考族条目照常入链全链闭环＝本票拒臂对零 references 槽条目零误触（与节点4 §四 i2v 格纯件复核互支）；
- 换码前 t2v `91102974…` done 23.4s（11:28:54）＝旧码期锚沿 BREGSYNC 在册；
- 母票补窗锚 `10b3e59a…` done legs=[[A,1101],[B,3001]]＝h3c-t2i 语义路零回归参照（G-W2 引用不重采沿册）。

### 集成面判定 · 观察沿册（不构成集成障碍·如实登记）

1. `states.json` 本票 `state:4`＝`4→5` 迁移笔尚未在册（ledger 尾 REFWIRE 笔＝seq 164/165 lead_action）＝本签时序前提系主理指令面派签＝迁移登记归主理收口笔走账＝构成收口笔应补账项非集成障碍；
2. 真表 `models.local.yaml` 现读 sha 前16 `044243b6…`（mtime 12-17 22:27＝节点4 窗后零再改）＝注册表面在本窗与节点4 窗间零漂移＝六册恒等背景成立；
3. stdout 无重定向观测缺口＝沿在册观察（票边界④另案零触）。

### 机械绿不凑签（席位纪律白纸）

本签输入面＝六册独立复跑＋现网门面直读＋活体单发读数＋账本侧复算四型工件在场；被验面对象含渲染结果类零涉及（本票面零渲染产物＝qwen 格＝受理前拒零渲染）＝无需渲染取证工件节＝如实登记。

## 席位申报与哈希链（本席现读实算 sha256）

- 写域＝`.collab/audits/`（本件＋签一 release 件＝节点5 两件）；代码域/`docs/`/账本/票面/RoundAbout 真源零触；`.scratch/` 零新建零写入（smoke-key 只读）；git 零写操作；
- 同席多并发＝本窗 REFWIRE 节点5/6 签字集单实例；不复判节点4 判词本体。

哈希链：
- 票面件 `eba44229bfb65663d1ebebbe9680727ec87ec24a3427974266c4bc503f501e5c`（＝节点4 链值恒等✓）
- 节点4 判词件现值 `ed4d44c95c4632d2a8e3c2aa8c28e34ad0de8f36b71b74accd9eeb20ef0a7671`
- 对表读数件现值 `f8080eeb917985cbbddea06874eae930eb7139ddd4957992312e75cdca948caf`（＝落位笔自宣值恒等＝签一亲验）
- 被验码 blob＝`registry_face.py af8931ba…`／`comfy_gateway.py e33b9e07…`（payload=HEAD 恒等＝零漂移）
- 真表只读＝`models.yaml` sha 前16 `36c388ea…`（＝节点4/qa5/qa8 探针值恒等✓＝RoundAbout 真源零写律不破）＋`models.local.yaml` `044243b6…`（现读）
- 现场锚＝开窗 HEAD `52c32db`＋工作树零脏＋pid 39540（12:02:30）＋计量 submit 行 150＋states.json state 4

（QA 节点5 集成验收结论签 · TK-DEFECT-REFWIRE · 完）
