# RTN-TK-DEF-PREVIEW-20261221-1-v1 · 工程师席完工回流件（回流四型＝完成）

- 票：`TK-DEF-PREVIEW-20261221-1`（缺陷修复·桥订阅腿二进制 preview 丢弃臂单刀）
- 席位：工程师（software-team-engineer-2＝本票唯一新鲜实例·票间串行零并发）
- 租约：`8a51a840998df162…`（holder=engineer·写域 gateway/** tests/** .collab/evidence/** .collab/returns/engineer/**）＝本件全部写入零越界（.scratch 径零写＝先验红读数与 C10 草案按主理派发令改落 evidence 具名文件）
- 开工起点钉核验：`git ls-files -s` 现读＝`a0869f739a4c3bf25cb1aa654c34cf1099d39995` 相符（ANCHOR 9455ff9 链上）✓
- 本地链提交：`161c714`（commit message 带票 ID＝沿 commit-audit 提交带票 trailer 规范形制）
- 票面四字段零触✓ 零走账✓ 无开关随码✓ 未起停 3001/8080/1101 服务✓ 未跑生成任务✓ 未碰网关运行实例✓

## ⓪ 归因分解读腿（开工轮第一读腿＝裁决件 §一-4 悬点入票）

现读＝直投图（video_minimax_h3_i2v.json·24 节点）vs 拆分产物（recipe
`9aea4fd2ebe17305` 在 data/comfy-split-leg/split_recipes/ 在册）对拍：

- 拆分 A/D 腿图含 `SamplerCustomAdvanced`（节点 10119）在场＝a_strip 摘的
  是解码侧（92/10115/10128/10129/10196）＝采样主干未被剥；
- 直投帧件现读（G5BASE-direct-frames-20261220.jsonl）：14 枚二进制帧（索引
  64/67/70 …）全部紧跟 `progress(node=10119)` 帧后＝preview 发生器＝宿主
  preview 系统绑定采样节点（直投图内无显式 preview 节点＝opcode 2 帧非
  图内 PreviewImage 族＝宿主 preview 后端随采样发）＝D 段图含采样节点＝
  发生器在分段链在场＝**(A) 桥腿丢弃成立＝(B) 拆分剥节点不成立＝证伪①
  不触发＝走本票载荷**。
- 附带现读：progress_state（JSON 帧族）postload 72 枚在册到达＝其缺额已由
  WSEQUIV 默认前转臂闭合＝本票无需另动。

## ① 先验红读数（未施工码 a0869f73 直跑新册）

落件＝`.collab/evidence/PREVIEW-prior-red-20261221.txt`（随 commit 161c714
入链）＝**4 红 5 绿**＝设计内先验红族对位：

| 格 | 读数 | 归类 |
|---|---|---|
| G-P1a 窗内 BINARY×3 verbatim 前转 | 红（got=0＝丢弃臂窗内零到达） | 先验红①在册 |
| G-P1b 收哨后窗间带 BINARY×2 零前转 | 绿 | 恒绿登记（现码零前转＝保守面天然满足） |
| G-P1c 定向面对位 | 红（随 P1a 零到达） | 先验红①在册 |
| G-P2a/b/c 不在册零前转三臂 | 绿×3 | 非先验红族＝防回归格（如实登记） |
| G-P3a 丢弃臂字面恰零命中 | 红（hits=1＝:4322 现读单命中） | 先验红②在册 |
| G-P3b BINARY 分支恰一处 | 红（hits=0） | 先验红②在册 |
| G-P4 零触恒等 x6 | 绿 | 非先验红族（开工轮现算自钉在场） |

## ② 载荷 diff 摘要（刀一单件三写段＝comfy_gateway.py）

1. **`_bridge_conn` 入帧循环改写**（:4315 域）＝TEXT/BINARY 双分支：
   - 连接级局部窗变量 `cur_pid`（协程局部＝零全局表零缓存）：TEXT 腿
     `execution_start`＋data.prompt_id ∈ SEG_JOBS → 置位（与路由门同键）；
     `executing(node=null)` → 清除；JSON 解析臂／`_bridge_event` 随体传入
     （name/url）零扰动；
   - BINARY 腿：`cur_pid`→`SEG_JOBS` 查键（只读新键＝SEG_JOBS 写闭集恰 2
     写点 `_seg_register`/`_seg_release` 零触）→ `await
     _send_ws_bytes(msg.data, _conn_targets(hit[0]))` 原字节 verbatim 前转；
     窗间带／cur_pid 空／查键不在册＝零前转（保守侧宁缺勿串播）；
   - 旧臂 `if msg.type != aiohttp.WSMsgType.TEXT: continue` 整机退场不留
     双形不留开关＝else 族（close/closing）沿 aiohttp async for 语义自然
     收口（M-2 静默吸收腿零动）。
2. **`_send_ws_bytes(payload, conns)` 具名孪生新增**（`_send_ws` :3855 邻
   域）＝同池 `WS_CLIENTS` 同摘除臂（`send_bytes`＋except pop）＝一池两发
   面（JSON/bytes）＝池不 fork；`_send_ws` 本体零触（哈希恒等在册 G-P4）。
3. **律文注释面随刀滚正**＝文件头 :19-25 /ws 帧族面值行补「二进制 preview
   帧 opcode 2 同腿执行窗相关原字节透传」一枚＋`_bridge_conn` 律注（作者裁
   12-20 18:46 等价律＋G5-TWOSAMPLE preview 差异线裁决）＋`_send_ws_bytes`
   docstring 载复用清单滚正注（一池两发面＝发面孪生非第二广播器）。
4. **零触面白名单兑现**＝`_bridge_event`／抑制闭集五枚／TASKERR 臂A臂B／
   `_conn_targets`／`_deliver`／`h_ws`／`_door_ws_bridge`／合成三帧两腿＝
   函数体零动（G-P4 六枚哈希恒等在册）。

夹具＝新册 `tests/selftest_preview_bridge.py`（G-P1..P4＝9 格＝另册落点＝
票面「工程师落点自定·票面钉名」授权内）；SEG_JOBS 写臂夹具面自清（finally
出册）＋WS_CLIENTS 快照回滚。

## ③ 载荷后新 blob＋随修钉滚值

- comfy_gateway.py 新 blob＝**`9af97f369c39d5ff4bd68f1c4b744961ce4a55f2`**
  （git hash-object 现算＝LF 单态口径）。
- parity P1 钉：`a0869f73…` → `9af97f36…` 滚值随登 rev-PREVIEW 注释段
  （P0 目录闭集零变＝判定结构零变＝非加格非弱化）✓
- termdom 系函数体钉族自查（开工轮现读现算申报口径）：`_bridge_conn` 不
  在 termdom G-K6/G-L6/G-D6/G-V4 任何钉名册内；`_run_h3_three_leg`
  f34ba638／`_lane_worker`／`_submit`／`_wait`／`h_interrupt`／
  `_deliver` 等＝不在改动体＝**八册复跑全绿＝钉族哈希恒等直证**（册内
  _body 切片口径哈希随册复跑绿＝本席独立 ast 口径哈希不作对位依据＝以册
  读数为真源）＝零触恒等零滚值。
- bridgecid G-B4 四枚零触钉（_bridge_event/_conn_targets/_deliver/h_ws）
  ＝11/0 复跑绿＝恒等直证。

## ④ 八册复跑读数（解释器 C:/ProgramData/Anaconda3/python.exe·单册串行）

| 册 | 读数 |
|---|---|
| preview_bridge（新册 G-P1..4） | **9/0** |
| bridgecid | 11/0 |
| wsequiv | 26/0 |
| taskerr | 18/0 |
| termdom | 230/0 |
| extenum | 32/0 |
| consume_legs | 17/0 |
| parity | **55/0**（滚钉后） |
| qryledger | 15/0 |

＝新格全绿＋邻册复跑全绿＝计数对 BRIDGECID 完结面值（bridgecid 11/wsequiv
26/taskerr 18/termdom 230/extenum 32/consume 17/parity 55/qryledger 15）
逐册相符。

## ⑤ 零触哈希（G-P4 六枚＝起点码面 a0869f73 现算自钉＝载荷后恒等）

```
_bridge_event     20669d9d3e3eeff8856ca95c7b980c817de44052a51bdb36473a529fc79f60ef
_send_ws          29eaa120fbfcbb70df39006ca6ebb8e3d03e461c3481ba901a9d74c785b80334
_conn_targets     ec8a1df587e1406d6a17f8fb3093b4b766c07925fcd4f32e5b79fd3ab82d5912
_deliver          7a5614c52c38fedf93a3559e5c180583273c03553a0daf887297b78410b87846
h_ws              4e595dcbc7e3876dea61744afee75dee23894d4c3bbe1954ede6458764084256
_door_ws_bridge   990867f6318f0cb92a494d32c59c90bcb745c9355264966d2acf729a95041966
```

## ⑥ 证伪四条件自查（不带病施工直证）

- **①拆分保真前提**：不触发＝归因读腿直证（§⓪）＝采样节点 10119 在 D 段
  图在场＋preview 发生器＝宿主 preview 系统随采样发（非图内节点族）＝
  拆分不剥发生器。
- **②宿主发帧前提**：施工面无从命中（现网复跑归主理装载窗）＝现无反证
  ＝G5REC postload 127 帧执行帧族到达＝桥 cid 同值连接发帧前提已直证＋
  preview 0 枚已由丢弃臂完全解释（先验红 G-P1a 形制与现网缺额同构）＝
  前提动摇迹象零在场；终判归 G-G5 复跑 C10。
- **③窗歧义实测**：不命中＝夹具窗间带臂绿（G-P1b）＋postload 读数
  pid_mismatch=0（跨任务串播迹象零）＋宿主单实例队列串行前提沿 lane
  并发模型在册；现网级观察归 G-G5 复跑随读。
- **④合成回场禁**：零命中＝BINARY 腿零封装零转码＝`msg.data` 原字节直传
  ＝G-P1a 逐枚逐字节恒等判绿＝任何 JSON 封装/转码/补造形制＝该格即红。

## ⑦ G-G5 C10 取证窗件（复跑归主理装载窗＝本席禁面）

- 草案落 `.collab/evidence/PREVIEW-G5REC_WS-C10-draft-20261221.py`（租约
  不含 .scratch 径＝改落 evidence 具名文件＝主理派发令在册）＝对现成件
  `.scratch/G5REC_WS.py` 最小差分四处（统计腿面＝C1-C9 判定腿零扰动）＝
  opcode 2 具名行入帧＋`binary_previews` 计数件＋C10 判据（计数≥1＋逐帧
  JPEG SOI 点验＝前 16 字节寻 FFD8＝诚实限制＝判在场性非逐字节相等）＋
  verdict 两字段。
- 复跑前置＝换码装载（四段部署流程＝人类闸独立票在册）＋KEYSEED 凭据
  工序＝主理装载窗动作＝G-G5 现网复跑读数落 evidence 候主理。

## ⑧ 残留与如实登记（沿票 §④ 全部承接＋本席新登一笔）

- 窗间带落帧零前转＝登记级（G-P1b 钉臂）；宿主热换重连窗 preview 缺失＝
  原生断连丢帧同族；passthrough full 腿＝同一查键腿自动覆盖（full 登记
  :3667 在册）；无 clientId 连接＝广播回落臂同臂承接（G-P1c 对位）。
- **新登（登记级非阻断）**：窗置位竞态窄窗＝`_seg_register` 在 lane 线程
  submit 回包后同步落账 vs 桥腿 `execution_start` 在 loop 线程到达——若
  帧先于登记到达＝窗不置位＝该段 preview 零前转（保守侧形制＝与路由门
  同键同源＝无串播面）＝G5REC postload 127 帧到达＝现网登记先于帧到达
  直证＝敞口理论窄＝登记级不入修面。
- 随装载另笔（不入本票码面）＝API-DOC §3.2 帧族行补二进制一枚＋A 侧 #6
  线程知会＝主理装载窗另笔沿册。

## ⑨ 账目

- 写入清单（全在租约域内）：`gateway/plugins/comfy_split/comfy_gateway.py`
  （刀一）／`tests/selftest_preview_bridge.py`（新册）／
  `tests/selftest_comfy_split_parity.py`（P1 随修滚钉）／
  `.collab/evidence/PREVIEW-prior-red-20261221.txt`（先验红读数）／
  `.collab/evidence/PREVIEW-G5REC_WS-C10-draft-20261221.py`（取证草案）／
  本回流件。
- commit＝`161c714`（链上 9455ff9 之上＝未 push＝换码上线归独立装载票）。
- 他席在途未触：工作区 pre-existing 未提交笔（G5REC-verdict-20261220.json
  ／G5REC-ws-handshake-20261220.txt 两枚 M 态＋architect/product/audits/
  tickets 未追踪件）＝本席零 add 零 commit 零扰动。
