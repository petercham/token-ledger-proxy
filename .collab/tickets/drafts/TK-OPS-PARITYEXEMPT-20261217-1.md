# TK-OPS-PARITYEXEMPT-20261217-1 · parity P1 运行时写面附挂节豁免薄票（OPS 维护票型）

状态：draft（架构席开票·候排不阻链——候放行前零施工）

## 票头（登记区）

- 票 ID：`TK-OPS-PARITYEXEMPT-20261217-1`
- 票型：维护票（OPS 薄票）
- 起草席位／修票权席位：架构席
- 开端读数：ANCHOR＝`2631818`（起草轮实跑 `git rev-parse --short HEAD`）
- 前置票：`TK-UNIGW-SWITCHCTRL-20261217-1`（写面在岗＝摩擦源入场笔 `2ab608e` 已在册）
- 候裁点：**无**——二择一裁定归开票席技术判断类，本件 §裁定段落值（见下）。
- 候处置完成条件：无。
- 止痛归因声明：不适用。
- 放行登记落位：票面尾段 append。
- 三问可答字段（机制类·三答必填）：① 执行点问＝tests/selftest_comfy_split_parity.py
  P1 臂判定逻辑（测试进程内执行）；② 状态持有问＝钉值持于测试文件常量表 PINNED＝
  跨会话状态由仓内文件持有；③ 失效归属问＝判错归本仓工程师修（钉语义在测试文件内自足）。
- 三域归属：仓机制层。
- 威胁实例背书：不适用（非威胁前提立项＝治理摩擦清算）。
- 产品闸状态：不适用（零产品语义变更＝守卫册判据形制修正；本票核销产品节点 5
  预签条件②＝「OBS-1 OPS 薄票裁定在册」＝裁定段＋票面在册即满足）。
- 前端三闸输入声明＝不适用（零前端面）。

## 裁定段（二择一·架构席落值）

**裁定＝甲案·P1 对运行时写面可控附挂节豁免；否乙案（活面翻滚口径）。**

- 摩擦事实（QA 仿真＋主理两次实弹坐实·沿判词 OBS-1/补窗段在册）：生产翻真后
  plugin_declaration.json 现算 blob（`b019a6a3…`）≠P1 钉（`e8f28cb7…`）→ parity 判红；
  翻回靠 `git checkout` 非逐字节还原（写面 `json.dumps(indent=2)` 整档重排＝翻回值
  亦非原字节布局）。
- 否乙案判据：P1 钉语义＝转递防漂移参照面（SUPPLYOBJ-MMD-BODY-v1 格一真源），参照面
  跟着被检面运行时数据走＝防漂移语义倒置；且 split_switch 是**生产期随时可翻的活开关**，
  翻滚口径＝每次翻页都需改测试钉文件复绿＝治理摩擦升格为常设维护税＋钉文件被生产
  操作牵动＝写域纪律反噬。
- 甲案判据：转递防漂移要锁的是**转递本体不可变核**（MMD 本体 15 枚供物面），运行时
  附挂节布尔值从来不在转递语义射程内——SWITCHCTRL 票租约/申报附挂节扩名系 HU 裁甲
  已批语义＝豁免＝把既裁语义补进守卫册判据，非新开面。

## ② 规格（声明闭集＝唯一可写面一枚）

1. `tests/selftest_comfy_split_parity.py`
   - P1 臂对 `plugin_declaration.json` 枚改分段判据：`h_raw==pin or h_norm==pin`
     **或** 核心哈希命中＝json 解析现面→剥离运行时可控附挂键（闭集枚举＝
     `plugin_declaration.py` `DECLARATION_ATTACHMENTS` 中运行时可写子集＝现值恰
     `split_switch` 一枚，随扩名自动跟随）→canonical（sort_keys＋紧凑分隔符）重排
     →`git_blob_sha1` 对核心钉值；核心钉值＝开工轮现面剥离附挂节现算入账（随码）；
   - 其余各枚 P1 臂逐字零动；P0/P2/P3 臂零动；CRLF 双态并收口径沿现。

**禁动面**：`gateway/**` 整面（写面/装载腿语义零动）；`monitor/**`；`plugin_declaration.py`
（check_shape 形状闸已在岗＝S2e 在册）；`config.json`；`data/**`；账本面。

## ③ 验收标准（全部机械可判）

- `python tests/selftest_comfy_split_parity.py` 现值全绿（钉数不减＝只增不减）；
- **翻转复绿直证（夹具）**：系统 temp 载现申报件→翻 `split_switch` true→false→
  核心哈希两度恒等命中核心钉（全程零 `git checkout`）＝复绿不再依赖字节还原；
- **护栏不钝化直证（夹具）**：改非附挂键值（如 route 段任一值）→ P1 红；删附挂键
  本体→仍按现臂判（附挂节缺位＝申报面语义面归 check_shape 射程，不新臂）；
- 邻面基线只增不减：switchctrl 23/0·plugin_registry 53/0·consume_legs 16/16·
  termdom 现随滚值·monitor 92/92·obs 26/26；
- `git show --stat` 恰一枚落 `tests/selftest_comfy_split_parity.py`＝写域零越界。

## ④ 边界约束

- 写面 `indent=2` 整档重排致 `git diff` 噪声（单值变更伴布局重排）＝登记级观察沿 OBS-1
  在册不入本票射程（如需原位键位写薄刀另票＝YAGNI 现段无实证需求）；
- parity P1 对 `comfy_gateway.py`／`plugin_declaration.py` 两钉的「随修口径滚更」沿
  HU 裁甲现例不变——本票只治**运行时写面**相撞面，开发期载荷滚钉语义零动；
- 同源引用纪律：摩擦事实真源＝QA 判词 OBS-1＋追加段＋补窗段；附挂节契约真源＝
  HU-SWITCHCTRL-1 lease_amend 03:35Z 笔；本票只指不复写；
- 回执落 `.collab/returns/`；完工 commit 前缀〔PARITYEXEMPT〕；push 冻结沿主理。

## 租约段（票内·经架构签注由 B2 lease-issuer 实例化）

- path_globs：`tests/selftest_comfy_split_parity.py`
- deny_globs：`gateway/**`、`monitor/**`、`docs/**`、`data/**`、`config.json`
- 席位 ID／票 ID／哈希：由状态机签发，非人工填写

## 放行登记（票面尾段 append）

（待放行笔）

（OPS 薄票 draft·完）
