# 设计说明 · 卡级互斥律（LLM × MMD 主生成段禁止同卡共存）

- 起草席位＝架构席 `software-team-architect-2`（开票实例·零施工）
- 日期＝2026-12-21
- ANCHOR＝`9c655ca`（起草轮实跑 `git rev-parse --short HEAD`）
- 状态＝**设计稿·候主理复核**（本件零代码零账本改动；DECISIONS 裁决记录另起草并标「候用户终裁」）
- 票号预留＝`TK-FEAT-CARDMUTEX-20261221-1`（票件另落 `.collab/tickets/`）

---

## §0 缘起与规则权威源（用户裁定原话照誊·本席零创方向）

用户裁定原话（规则真源·照此设计勿改方向）：

> 「划清边界，互斥不可同存的依据就是算力卡本身，而不是显存量，因为 LLM 的 prefill 段和 MMD 的主生成段性质相同，都是算力高消耗段，是不支持并发只能串行的。既然如此，如果共存导致 prefill 和主生成段形成并发竞态，会导致两边的生产都有陷入异常的风险，所以两者之间不看显存只看卡。」

形式化：

| 项 | 面值 |
|---|---|
| 规则名 | LLM 与 MMD 主生成段禁止同卡共存（卡级互斥律） |
| 互斥方 A | LLM 类服务（`family=llm`，现值＝`llm-basalt` :8787） |
| 互斥方 B | MMD **主生成段**服务（ComfyUI DiT 采样宿主＝段位含 `"D"`，现值＝`comfy-A` :1101） |
| 判据 | **卡本身（GPU 身份 uuid）**，显存量零参与 |
| 依据 | prefill 段与 DiT 主生成段同属算力高消耗段，不支持并发只能串行；同卡并发竞态使两边生产均有陷入异常风险 |
| 射程 | 只「主生成段」入射程；T 段（role=T）与 V 段（role=V）**不在**射程内，可与 LLM 同卡 |

---

## §1 关键发现＝本律已在册实装（设计的第一件事是勘定存量，不是另起炉灶）

**如实申报：主理派单所述「加一道卡归属检查」在本仓已有一条实装在先的同源闸。**

- 票＝`TK-FEAT-LLMCOCAP-20261219-1`（LLM×D 段宿主同卡互斥·看护侧拉起腿硬禁闸）＝**已收口入链**，随修笔 `16a5af1` 在册，rev-2 已销唯一黄牌 Y1；
- 码面＝`gateway/ledger_watchdog.py`：`LLM_PROCESS_FAMILIES`(:761) ＋ `split_profile_face`(:769) ＋ `llm_resident_on`(:855) ＋ `card_exclusion_block`(:909) ＋ `guard_cycle` 拉起块前置拍插桩(:1073-1081)；
- 夹具＝`tests/selftest_watchdog.py` :845-1090 段（F-1a..F-1d／F-2 系全臂在册）；
- 授权真源＝DECISIONS `DEC-HOST-2026-12-19-SAMEGATE-ADJ`（:975-980）＝用户 L2 直拍三字段在册。

**语义比对（本席逐字核过）**：该闸的射程界定与本轮用户裁定**方向一致**——只禁 LLM×D 段宿主同卡、T/V 段与 LLM 同卡不禁、处置＝拒拉起＋具名日志、三禁＝不挪卡不扩告警不杀在场者。裁定二白纸写明「段位真源＝档案 services，绝不用 config/申报 role echo 面」。

**故本轮性质＝补强＋收编登记，不是新建。** 若照派单原样另造一条 bat 内联闸＝**双闸双真相源**＝违单一真相源律。本设计的核心结论即「不另造第二闸」。

---

## §2 真实缺口盘点（起草轮现读逐条实证·这才是本票该修的面）

| # | 缺口 | 现读实证 | 定性 |
|---|---|---|---|
| G-1 | **反向腿机械不可判**（LLM 条目拉起前夕不查其目标卡有无 D 段在场） | `config.json` guard_services 无 `gpu_uuid` 键；`gateway_profile.json` 只登记 comfy 宿主（hosts 三枚 A/B/V6 全为 ComfyUI）；`start-basalt.bat` 现读零设备钉（无 `CUDA_VISIBLE_DEVICES`）；LLM 落卡真源＝引擎配置 `C:\Work\LLM\Basalt\launch\iq3_s-6slot-strata-copy.json` 的 `"gpu":"0"`（索引制，非 uuid） | 存量登记级（LLMCOCAP §① 射程界定白纸＝「机械不可判·归 LLM 侧安置纪律」）＝**本轮可闭**（见 §3 选型的丙案） |
| G-2 | **comfy-1001 前置条件零登记零闸** | `config.json` :90-108：`enabled=0`·`role=dit`·model 注「Pro5000；LLM 下岗后上岗」·launch 指 `start_comfyui_pro5000_dit.bat`（该 bat 现读 `CUDA_VISIBLE_DEVICES=!GPU5000!`）；`gateway_profile.json` layouts.surge 内 C 枚 `services=["D","T","V"]`＋`gpu_uuid=GPU-885ea2f3…`（Pro5000）＝**含 D 即判**，故一旦 enabled=1 现闸**会拦**（LLM 在 Pro5000 在场）；但「LLM 下岗后上岗」这句人读备注＝**零机械载体** | **本票主修面**：启用前置条件＝显式声明位＋机械可判 |
| G-3 | **surge 选路判据与裁定直接冲突** | `gateway/plugins/comfy_split/profile.py:145-161` `surge_ok()`＝判「Pro5000 显存空闲 ≥50GB → 可选 surge 布局」；`gateway_profile.json` `surge_gate={gpu_name_hint:"PRO 5000", vram_free_above_gb:50.0}`；surge 布局 C 枚 services 含 D 且落 Pro5000 | **违裁定本体**：正是「看显存不看卡」。裁定原话点名否定此判据。定性＝**语义冲突须裁**，见 §5 J-1 |
| G-4 | 引擎兜底腿（legacy engine block）零卡判定 | `ledger_watchdog.py:1437-1480` engine guard 块现读无任何 card_exclusion 调用；**但**现网 `engine_launch_config` 对应的 8787 已在 guard_services 名册（`llm-basalt`），roster 模式 :1444-1446 已把 legacy 块置 `guard=False` | 射程外＝现状零暴露（roster 已接管）＝登记级，本票零动 |

**现网合规复核（起草轮 `nvidia-smi --query-compute-apps` 实占）**：

```
GPU-885ea2f3 (Pro5000 72GB)：basalt.exe pid 15920 ＋ comfy python 11272 ＋ comfy python 45508
GPU-32e1a01e (4090 24GB)  ：comfy python 54992
```
＝ D 段宿主（1101）独居 4090，LLM＋T＋V 同居 Pro5000 → **主生成段与 LLM 异卡＝合规**；T/V 与 LLM 同卡＝射程外不禁。**结论：现布局合规，本票零现网动作。**

---

## §3 检查机制选型（派单要求的设计裁点·三案对照后择定）

派单提出的候选：①bat 内联探测；②启动前统一探测脚本。本席另核出**丙案＝复用既有闸**。

| 案 | 形制 | 优 | 劣 | 判 |
|---|---|---|---|---|
| 甲＝bat 内联探测 | 四个 bat 各内联 `nvidia-smi --query-compute-apps` 解析＋卡归属比对 | 覆盖手工双击启动 | ①**双真相源**（与 watchdog 闸并行两本账，违 LLMCOCAP §④ 两闸分账＋QA-GA-1 禁第二本账）②四 bat 各写一份解析＝四处漂移面③bat 现读为 **GBK 编码＋CRLF**（实核四枚全 gbk-OK/utf8-FAIL），内联复杂解析极易踩 cmd 延迟展开（bat 内 rev17d 白纸已记「piped echo 在看门狗重定向 stdout 下死锁」先例） | **否** |
| 乙＝启动前统一探测脚本 | 新增独立 py，四 bat ＋ watchdog 都调 | 单点解析、逻辑集中 | 与甲同患双真相源；且 bat 侧调用引入新的失败面（脚本缺位＝bat 整体失效） | **否** |
| 丙＝**复用既有拉起腿闸＋补登记面**（本席择定） | 判定腿恒等复用 `card_exclusion_block`；本票只动**声明位与登记面**，不新造判定码 | ①零双真相源②写域极窄③既有夹具 F-1/F-2 全臂天然覆盖④与用户裁定同源同射程（§1 已证语义一致） | 只覆盖看门狗拉起腿＝手工双击 bat 启动仍在射程外（**如实登残余面**，见 §4） | **择定** |

**择丙的理由（白纸）**：本律的执行主体已由用户 2026-12-19 裁为「看护侧 watchdog 拉起腿＋安置面」（DECISIONS :979 三字段第三项原文）。本轮裁定是**同一律的判据补充**（「不看显存只看卡」），不是新落点。故本轮该修的是**声明面与前置条件面**，判定码零新造。

**射程外残余如实登**＝人工双击 bat 不经看门狗 → 丙案零覆盖。本席判断：**不为残余面新开写域**（YAGNI ＋ 双真相源代价高于收益），随收口转登观察；若日后要闭，正法＝把 bat 收编进看护名册而非内联探测。

---

## §4 与既有机制的关系（三处对表）

1. **与 `launch_flags_mirror`**：`config.json:279-301` 现值＝comfy-A `["--preview-method","auto","--cuda-malloc","--use-ck-attention"]` 等＝**性能/显存旗标面**，与卡归属**无关**，零触零改。
2. **与看门狗既有闸**：`samecard_gate`（`comfy_gateway.py:3950+`·取工顺延闸·现效 true）＝**取工排队层**；`apply_type_gate`（:981·族级先后闸·RAM 竞态面）＝**依赖代际层**；本律＝**安置/拉起层**。三层分账互不替（LLMCOCAP §④ 白纸沿册）＝收口话术禁「本律替代顺延闸」。
3. **与 RAM 线/显存线**：`gateway_safety_lines.yaml` 全篇为 RAM/VRAM 水位常数面（`ram_floor`/`vram_lines`/`ram_identity_c1`）。本律性质＝**卡身份级禁面**，与水位**零交集**，且裁定原话点名「不看显存量」——故**本律不入 safety_lines**（入则语义混淆：那张单子的每条常数都带数值与 falsify 锚，本律零数值）。

---

## §5 落点登记面选型（派单交本席判断）

**判：登记面＝`.collab/decisions/DECISIONS.md` 立一节裁决记录；`config.json` 只落 `comfy-1001` 的启用前置条件声明位；`gateway_safety_lines.yaml` 不落。**

- 不入 `gateway_safety_lines.yaml`：该单受其头注纪律 2 约束（「单内任何数值变更＝docs 裁决先行」，且守卫 B 族＝docs↔单双向机械闸），而 `docs/architecture/**` **本仓不存在**（起草轮 `ls` 实证＝No such file or directory）＝入单即断锚；且本律零数值。
- `config.json` 属运行时 ignore 域（`.gitignore` 在册）＝**不入库**＝只作本机声明位，不担当规范真源。
- 规范真源＝DECISIONS（治理域·入库）。

### comfy-1001 启用前置条件（G-2 主修面·设计面值）

声明位形制建议＝`config.json` guard_services 的 `comfy-1001` 条目内**一枚具名键**（键名建议 `precondition`，值＝人类可读白纸＋机械可判字段各一），语义：

> **前置条件**＝`comfy-1001` 启用（enabled 0→1）当且仅当 LLM 类服务已不占 Pro5000（`GPU-885ea2f3…`）。LLM 仍占该卡时启用＝违卡级互斥律。

机械面（本票不新造判定码，靠既有闸天然生效）：surge C 枚 `services` 含 `"D"` → `card_exclusion_block` 判 D 段宿主 → 若 Pro5000 上 LLM 在场 → **拒拉起＋具名一行**。故「绝不能启用」这句人话在机械面已由既有闸兜住；本票补的是**启用动作前的显式声明**（人读闸），使违规意图在声明位即被具名拦阻，而非只在运行时被静默顺延。

---

## §6 灰度判据（票内声明字段·机械比对·不得现场裁量）

- 本律无流量开关载体（判定码零新造＝零新开关面）。
- **灰度载体＝换码装载时点本身**（四段部署流程＋人类闸沿册＝L2 用户专属）。
- 判据机械面两条：
  - **GR-1 放行向**＝合规布局（D 段宿主目标卡无 LLM 在场）启动/拉起**放行**，且拉起命令与日志行序列与改动前夹具**对拍恒等**（零扰动＝反向不落码）。
  - **GR-2 拒启向**＝违规同卡（D 段宿主目标卡有 LLM 在场）**拒拉起**＋恰一行具名归因＋`last_launch`/`gens` 不动（节律顺延）。
- 若 J-1 裁「补判定码」：则另立开关形制候裁，本席不建议（安全向硬禁缺省关＝违裁定性质，LLMCOCAP J-1 甲案先例在册）。

---

## §7 候裁单列（呈裁不自拍）

### J-1（一枚·本席建议甲）＝ `surge_ok` 显存判据的处置

- **冲突实证**＝`profile.py:145-161` `surge_ok()` 以「Pro5000 显存空闲 ≥50GB」为选路判据，而 surge 布局 C 枚 services 含 `"D"` 且落 Pro5000。裁定原话点名否定「看显存量」这一判据形式。
- **甲案（本席建议）**＝**本票只登记不修码**：`surge_ok` 的消费面在本仓 `gateway/**` 现读**零调用者**（起草轮 grep 实证：仅 `profile.py` 定义处＋两处注释引用），故无现网生效路径＝零暴露。处置＝登记级冲突入册＋候刀另票（若日后 surge 复活，判据须先改为卡身份制）。理由：①零暴露面修它＝YAGNI；②`profile.py` 属插件域，改动牵连 env/profiling 面，超出本轮授权。
- **乙案**＝随本票一并改判为卡身份制。**本席不建议**：无消费面＝无验收判据可写（改完无法机械判其对错），且扩写域。

### J-2（一枚·本席建议甲）＝ 反向腿（G-1）是否本轮闭

- **甲案（本席建议）**＝**不闭**，随 DECISIONS 追注维持「LLM 侧安置纪律·登记级」。理由：LLM 落卡真源在引擎配置（`"gpu":"0"` 索引制），要机械判须 ①给 guard 条目扩 `gpu_uuid` 键（违 `_validate_guard_item` 键闭集）或 ②解析引擎配置 JSON（跨仓读 `C:\Work\LLM\Basalt\launch\*.json`）＝两者均扩写域且引入新真相源。
- **乙案**＝扩键闭反向腿。**代价如实呈**＝写域扩 `_validate_guard_item`＋守项键闭集（`tests/selftest_watch_guard_contract.py` 随修）＋引擎配置跨仓依赖。

---

## §8 边界约束（本设计自带·票体沿用）

1. **判定码零新造**＝`card_exclusion_block`/`llm_resident_on`/`split_profile_face`/`LLM_PROCESS_FAMILIES` 四件**函数体恒等**（哈希钉）。
2. **不禁面白字点名**＝T 段（2001）与 V 段（3001）与 LLM 同卡不禁；T×V 同卡不禁；D×T×V 同宿主（surge C）不禁。
3. **处置三禁沿册**＝不自动挪卡、不扩告警面（零新告警通道零 monitor 面）、不杀在场者。
4. **零现网动作**＝本票不杀不启不重启任何宿主进程（G-4 硬门）；现网合规已核（§2）。
5. **禁第二本账**＝归因行只落现成 watchdog 日志（QA-GA-1）。
6. **零手写账本**＝状态变更必经脚本。
7. **DECISIONS 裁决记录标「候用户终裁」**＝本席起草不终裁。

---

## §9 投递前对账

本件引用面全指：①DECISIONS 在册裁定笔（`DEC-HOST-2026-12-19-SAMEGATE-ADJ` :975-980）；②本仓现码现读（`ledger_watchdog.py`／`profile.py`／`config.json`／`gateway_profile.json`）；③起草轮实跑读数（`git rev-parse`／`nvidia-smi`／`ls`／`grep`／`git ls-files`）。**零引用 claim 登记表内主张**＝槽行义务不适用＝如实申报（沿 LLMCOCAP/REFWIRE/REGCONSUME 先例句式）。

（设计稿·完·候主理复核后开票）