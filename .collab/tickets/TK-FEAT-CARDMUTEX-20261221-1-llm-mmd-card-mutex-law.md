# TK-FEAT-CARDMUTEX-20261221-1 · 功能票：卡级互斥律立规＋启用前置条件声明位（LLM × MMD 主生成段禁止同卡共存）

状态：**draft**（开票轮＝只写票面＋设计稿＋DECISIONS 草案；不动代码不动租约不动账本；租约候主理排程后经 B2 lease-issuer 实例化）

## 票头（登记区）

- 票 ID：`TK-FEAT-CARDMUTEX-20261221-1`
- 票型：功能（FEAT·单刀·安全向立规＋声明位＝零判定码新造）＝定级格＝不适用（功能票零定级格沿册）
- 起草席位／修票权席位：架构席 `software-team-architect-2`（开票实例·零施工）
- 开端读数：ANCHOR＝`9c655ca`（起草轮实跑 `git rev-parse --short HEAD`·EXT-REPLY-ISSUE8 验收签在岗）
- 设计稿＝`.collab/architect/设计-卡级互斥律-CARDMUTEX-20261221.md`（本票 §① 规格的上游真源·选型三案对照与落点判断全在该件）
- 需求面值真源＝**用户裁定原话**（本轮 L2 直拍）＝「划清边界，互斥不可同存的依据就是算力卡本身，而不是显存量……两者之间不看显存只看卡。」＝设计稿 §0 照誊在册，本席零创方向
- 同源存量闸（**非本票新建对象**·起草轮现读实证）：
  - `TK-FEAT-LLMCOCAP-20261219-1`（released·收口笔 `16a5af1` 在册·rev-2 Y1 已销）＝拉起腿硬禁闸已实装：`gateway/ledger_watchdog.py` `LLM_PROCESS_FAMILIES`(:761)／`split_profile_face`(:769)／`llm_resident_on`(:855)／`card_exclusion_block`(:909)／`guard_cycle` 插桩(:1073-1081)；夹具 `tests/selftest_watchdog.py`:845-1090
  - 授权真源＝DECISIONS `DEC-HOST-2026-12-19-SAMEGATE-ADJ`（:975-980·用户 L2 三字段在册）
  - **语义比对结论**＝存量闸射程与本裁定方向一致（只禁 LLM×D 段宿主；T/V 不禁；处置＝拒拉起＋具名日志）＝**本票性质＝补强＋收编登记，非另造第二闸**
- 现册面值（起草轮现读·行锚随注）：
  - `config.json`:90-108＝`comfy-1001`（port 1001·family comfyui·role **dit**·**enabled 0**·launch 指 `start_comfyui_pro5000_dit.bat`·model 注「Spark-H3 DiT (sm120 build, Pro5000；LLM 下岗后上岗)」）
  - `C:\Work\ComfyUI-cu130\start_comfyui_pro5000_dit.bat`＝现读 `CUDA_VISIBLE_DEVICES=!GPU5000!`（钉 Pro5000）；四枚 comfy bat 实核编码＝**GBK＋CRLF**（`utf8-FAIL`/`gbk-OK`·本席起草轮 python 实跑）
  - `data/comfy-split-leg/gateway_profile.json`＝hosts A(1101)→`["D"]`/`GPU-32e1a01e…`(4090)、B(2001)→`["T"]`/`GPU-885ea2f3…`(Pro5000)、V6(3001)→`["V"]`/`GPU-885ea2f3…`；layouts.surge 含 C 枚 `["D","T","V"]`→`GPU-885ea2f3…`＋`surge_gate{gpu_name_hint:"PRO 5000", vram_free_above_gb:50.0}`；该件属 `data/`＝**gitignore 域·不入库**
  - 现网实占（起草轮 `nvidia-smi --query-compute-apps=pid,process_name,gpu_uuid --format=csv`）＝`GPU-885ea2f3`：basalt.exe pid 15920 ＋ comfy python 11272／45508；`GPU-32e1a01e`：comfy python 54992＝**D 段宿主独居 4090、LLM+T+V 居 Pro5000＝合规**
  - `gateway/plugins/comfy_split/profile.py`:145-161＝`surge_ok()` 以显存空闲为判据（**违裁定判据形式**·J-1 候裁·本票零触）
- 候裁点：**两枚** J-1（`surge_ok` 显存判据处置）／J-2（反向腿是否本轮闭）＝见候裁单列·呈裁不自拍
- 止痛归因声明：不适用（安全向立规＋声明位，非缺陷兜底；既有顺延臂与先后臂零动）
- 三问可答字段（机制类·三答必填）：
  - ① 执行点问＝**判定腿零新造**＝恒等复用 `card_exclusion_block`（已实装）；本票执行点＝声明位与登记面（DECISIONS 节＋config 一枚键）＝零外部 harness、零新探测；
  - ② 状态持有问＝**零新盘上状态面**＝判定结果沿用既有闸的进程内当拍即用即弃＋既有 mtime 守卫缓存；归因行落既有 watchdog 日志（`LOG_PATH`）＝**禁第二本账**（QA-GA-1 沿册）；
  - ③ 失效归属问＝声明位（config 键）为人工编辑面＝改则随下拍 config 重读生效；既有闸失效语义恒等沿用裁定四 fail-open（探测失败不夺服务生存性）；本票新增面**零失效路径**（零码即零新故障面）＝如实登。
- 三域归属：治理域（`.collab/decisions/`）＋运行时声明位（`config.json`·gitignore 域）；**零代码域改动**
- 威胁实例背书＝用户本轮裁定原话（设计稿 §0 照誊）＋ DECISIONS :978 注① 历史语义纠偏在册
- 产品闸状态＝用户 L2 直拍面值即产品闸在场；零对外报文新增＝零对外词汇新增
- 产品符合性确认＝验收格全机械可判（D-1..D-3 声明面直证＋F 系夹具沿既有册）；关键例子＝见 §③
- 灰度判据＝见 §④（票内声明字段·机械比对·不得现场裁量）
- 投递前对账槽行＝本票零引用 claim 登记表内主张（主张面全指 DECISIONS 在册裁定笔＋本仓现码现读＋起草轮实跑读数）＝槽行义务不适用＝如实申报沿 LLMCOCAP/REFWIRE/REGCONSUME 先例句式

## ① 目标（需求面值全誊·用户裁定原话照誊）

「**互斥不可同存的依据就是算力卡本身，而不是显存量**……LLM 的 prefill 段和 MMD 的主生成段性质相同，都是算力高消耗段，是不支持并发只能串行的……所以两者之间**不看显存只看卡**。」

1. **立规**＝卡级互斥律写入规范登记面（DECISIONS 节）＝本票主交付；
2. **射程边界**＝MMD 侧只「主生成段」（段位含 `"D"`）入射程；T 段（role=T）与 V 段（role=V）**不在**射程内，可与 LLM 同卡；
3. **启用前置条件**＝`comfy-1001` 的「LLM 下岗后上岗」这句人读备注升格为**显式声明位**（G-2 主修面）＝使违规启用意图在声明面即被具名拦阻；
4. **零判定码新造**＝判定腿恒等复用既有闸（设计稿 §3 选丙案·三案对照在册）。

### 缺口盘点（设计稿 §2 实证表·本票修哪条）

| # | 缺口 | 本票处置 |
|---|---|---|
| G-1 | 反向腿机械不可判（LLM 拉起前不查目标卡） | **不闭**＝J-2 候裁（甲案维持登记级） |
| G-2 | comfy-1001 启用前置条件零声明位 | **本票主修面**＝声明位落字 |
| G-3 | `surge_ok` 显存判据违裁定 | **本票零触**＝J-1 候裁（甲案登记级） |
| G-4 | legacy engine block 零卡判定 | 射程外（roster 已接管 8787）＝登记级零动 |

## ② 规格（声明闭集＝本票唯一可写面·写域级）

1. `.collab/decisions/DECISIONS.md`（append-only·**只增一节不改写前文**）
   - 新增一节（节号建议 `DEC-HOST-2026-12-21-CARDMUTEX`）＝卡级互斥律裁决记录：用户裁定原话照誊＋形式化四行（互斥方 A/B／判据＝卡身份 uuid／依据／射程）＋同源存量闸指认（LLMCOCAP 在册·本律判定腿真源）＋三层闸分账白纸（取工顺延层／依赖代际层／安置拉起层）＋残余面两行（手工双击 bat 不经看护射程外；已在场者不处置）＋**标「候用户终裁」**；
2. `config.json`（运行时声明位·gitignore 域·**不入库**）
   - 只动 `guard_services` 的 `comfy-1001` 条目：**增一枚具名键** `precondition`＝启用前置条件白纸（值面＝「LLM 类服务不占 `GPU-885ea2f3-310c-da44-3ac1-a9ee5f4302e7`（Pro5000）为启用前提；LLM 仍占该卡时 enabled=1 违卡级互斥律」）；
   - **`enabled` 现值 0 恒等零动**（本票禁启用）；
   - 其余条目零改；
3. `.collab/architect/`＝设计稿已落件（本票上游·零改）；
4. `.collab/returns/engineer/`＝施工回执落位；`.scratch/TK-FEAT-CARDMUTEX-20261221-1/`＝取证目录。

**禁动面（零触碰清单）**：
- `gateway/ledger_watchdog.py`（**判定码零新造**＝`LLM_PROCESS_FAMILIES`/`split_profile_face`/`llm_resident_on`/`card_exclusion_block`/`guard_cycle` 五件函数体哈希恒等）；
- `gateway/plugins/comfy_split/**` 全部（含 `profile.py` 的 `surge_ok`＝J-1 候裁零触；`comfy_gateway.py` 的 `samecard_gate`＝取工层零触）；
- `gateway/gateway_safety_lines.yaml` ＋ `gateway/plugins/comfy_split/gateway_safety_lines.yaml`（本律零数值，入单即断锚＝设计稿 §5 判）；
- 四枚 comfy bat ＋ `C:\Work\LLM\Basalt\start-basalt.bat`（**仓外件**·且设计稿 §3 已判甲案内联探测不可取＝**零改**）；
- `tests/**`（零新夹具需求＝本票零码零夹具；既有 `selftest_watchdog.py`/`selftest_watch_guard_contract.py` 天然绿零随修）；
- `docs/**`、`data/**`（含 `gateway_profile.json` 只读零回填）、`monitor/**`、`gateway/collector_proxy.py`、`gateway/keyauth.py`、`config.json.example`；
- 现网进程零触（**禁杀禁启禁重启＝G-4 硬门**；现网合规已核见票头）；
- 链上史件零回改、账本零手写、DECISIONS 前文零改写（append-only）。

## ③ 验收标准（全部机械可判·QA 独立跑·D 系声明面直证）

- **D-1 立规在位（主格）**：`.collab/decisions/DECISIONS.md` 现读本节在位＋四要素齐（互斥方 A／互斥方 B／判据＝卡身份且显存量零参与／射程含 T/V 排除项）＋**用户裁定原话逐字在册**＋标「候用户终裁」字样在册；
- **D-2 存量闸指认在册**：本节内显式指认 `TK-FEAT-LLMCOCAP-20261219-1` 与 DEC-HOST-2026-12-19-SAMEGATE-ADJ 为判定腿与授权真源＋三层闸分账白纸在册（收口话术含「不替代取工顺延闸」语义）；
- **D-3 前置条件声明位（G-2 直证）**：`config.json` 现读 `guard_services` 中 `name=="comfy-1001"` 条目含 `precondition` 键，值面含①目标卡 uuid 字面 `GPU-885ea2f3-310c-da44-3ac1-a9ee5f4302e7` ②「enabled=1」与「违卡级互斥律」因果表述；
- **D-4 零启用硬门**：`config.json` 现读 `comfy-1001.enabled == 0`（**本票禁启用**＝启用动作另票）；
- **D-5 零触钉（判定码恒等）**：`git diff --name-only <ANCHOR>..HEAD` ⊆ §② 写域；且 `ledger_watchdog.py` 函数体哈希恒等四枚点名（`split_profile_face`/`llm_resident_on`/`card_exclusion_block`/`LLM_PROCESS_FAMILIES` 定义）＝termdom T-9f src 读腿形制；
- **D-6 append-only 纪律**：`git diff .collab/decisions/DECISIONS.md` 呈**纯新增**（零删除行零改写行）＝`git diff --numstat` 的 deleted 列 == 0；
- **D-7 夹具天然绿（零随修直证）**：`tests/selftest_watchdog.py` 与 `tests/selftest_watch_guard_contract.py` 独立复跑全绿＋两夹具文件 `git diff` 空；
- **D-8 现网零扰动（QA 验收当拍现读）**：watchdog pid 恒等＋五业务端口（8080/8787/1101/2001/3001）pid 恒等＋`nvidia-smi --query-compute-apps` 在场集与票头起草轮读数对拍不增业务进程（换码装载＝四段部署另闸＝本票只落声明不现效）；
- **G-4 硬门**：全程零真网进程操作＝零 `taskkill`／零杀 pid／零启现网 bat／零重启宿主／`nvidia-smi` 只 `--query-*` 子命令零写参；`config.json` 改动**零触现网生效面**（运行时重读仅影响 enabled 语义＝D-4 已钉恒 0）。

## ④ 灰度判据（票内声明字段·机械比对·不得现场裁量）

- 载体＝**无流量开关**（判定码零新造＝零新开关面）＝灰度载体＝**换码装载时点本身**（四段部署流程＋人类闸沿册＝L2 用户专属）；
- **GR-1 放行向**＝合规布局（D 段宿主目标卡无 LLM 在场）拉起**放行**，拉起命令与日志行序列与改动前对拍恒等＝零扰动（反向不落码）；
- **GR-2 拒启向**＝违规同卡（D 段宿主目标卡有 LLM 在场）**拒拉起**＋恰一行具名归因＋`last_launch`/`gens` 不动（节律顺延）；
- GR-1/GR-2 的机械判据面＝既有夹具 F-1a/F-1b/F-1c/F-1d（`tests/selftest_watchdog.py`:954+ 现读在册）＝**本票零新夹具**，只验其恒绿；
- 若 J-1 或 J-2 裁「补判定码」＝另立开关形制候裁＋另票（本席不建议：安全向硬禁缺省关违裁定性质·LLMCOCAP J-1 甲案先例在册）。

## ⑤ 边界约束

- **判定码零新造白纸**＝本律执行主体已由用户 2026-12-19 裁为「看护侧 watchdog 拉起腿＋安置面」（DECISIONS :979 第三字段原文）＝本轮系同一律的判据补充非新落点；
- **不禁面白字点名**＝T 段（2001）与 V 段（3001）与 LLM 同卡不禁（Pro5000 现状保持）；T×V 同卡不禁；D×T×V 同宿主（surge C）不禁；
- **处置三禁沿册**＝不自动挪卡、不扩告警面（零新告警通道零 monitor 面）、不杀在场者；
- **残余面如实登**＝①人工双击 bat 启动不经看护名册＝射程外（设计稿 §3 判：不为残余面开新写域，YAGNI＋双真相源代价高于收益；正法＝日后把 bat 收编进看护名册而非内联探测）；②已在场者不处置（用户裁白纸）；③族名单外 LLM 不识＝登记级；
- **登记面判断白纸**＝不入 `gateway_safety_lines.yaml`（该单头注纪律 2 要求 docs 裁决先行，而 `docs/architecture/**` 本仓不存在＝起草轮 `ls` 实证＝入则断锚；且本律零数值）；`config.json` 属 gitignore 域只作本机声明位不担当规范真源；规范真源＝DECISIONS；
- **与既有闸三层分账**＝`samecard_gate`（取工顺延层·现效 true）／`apply_type_gate`（依赖代际层）／本律（安置拉起层）＝互不替＝收口话术禁「本律替代顺延闸」；
- **与 `launch_flags_mirror` 零交集**＝`config.json`:279-301 现值为性能/显存旗标面＝与卡归属无关＝零触；
- 回执落 `.collab/returns/engineer/`；完工 commit 前缀〔CARDMUTEX〕；MANIFEST 版本针随滚；换码上线＝四段部署流程沿册＝部署动作独立票闸；**无开闸动作**；push 冻结沿主理。

## 租约段（票内·经架构签注由 B2 lease-issuer 实例化·本 draft 未实例化）

- path_globs（engineer 臂）：`.collab/decisions/DECISIONS.md`、`config.json`、`.collab/returns/engineer/`、`.scratch/TK-FEAT-CARDMUTEX-20261221-1/**`
- path_globs（architect 臂）：`.collab/architect/设计-卡级互斥律-CARDMUTEX-20261221.md`（已落件·零改）
- deny_globs：`gateway/**`、`tests/**`、`docs/**`、`data/**`、`monitor/**`、`config.json.example`、`C:\Work\ComfyUI-cu130\**`（仓外）、`C:\Work\LLM\Basalt\**`（仓外）
- 席位 ID／票 ID／哈希：由状态机签发，非人工填写

## 状态机与串行闸注

- 前置＝LLMCOCAP 全完结（released）＝**零互斥**（本票零触其码面＝设计稿 §3 选丙案）；
- 在途对位（起草轮现读）＝`.collab/decisions/DECISIONS.md` 无在途写票＝本票独占写窗；再现同件票＝天然互斥＝放行前核对义务沿册；
- 现网双 watchdog 进程在岗（起草轮实测 8787/1101/2001/3001 全绿）＝本票**零现网动作**故不涉及换码窗。

## 候裁单列（两枚·呈裁不自拍·归主理前排裁）

- **J-1 `surge_ok` 显存判据处置**：**甲案（本席建议）**＝本票只登记不修码＝理由三：①消费面本仓 `gateway/**` 现读**零调用者**（起草轮 grep 实证＝仅定义处＋两处注释引用）＝无现网生效路径＝零暴露；②修它无验收判据可写（改完无法机械判对错）＝违票面「验收全机械可判」纪律；③`profile.py` 属插件域，牵连 env/profiling 面，超本轮授权。处置＝登记级冲突入册＋候刀另票（日后 surge 复活其判据须先改卡身份制）。**乙案**＝随本票改判为卡身份制＝代价＝扩写域 `gateway/plugins/comfy_split/profile.py`＋无判据可验（如实呈·本席不建议）。
- **J-2 反向腿（G-1）是否本轮闭**：**甲案（本席建议）**＝不闭＝维持 DECISIONS「LLM 侧安置纪律·登记级」＝理由＝LLM 落卡真源在引擎配置 `"gpu":"0"`（索引制非 uuid），要机械判须 ①给 guard 条目扩 `gpu_uuid` 键（违 `_validate_guard_item` 键闭集＋`selftest_watch_guard_contract.py` 随修）或 ②跨仓解析 `C:\Work\LLM\Basalt\launch\*.json`（引入新真相源）＝两者均扩写域。**乙案**＝扩键闭反向腿＝代价如实呈（写域扩 `_validate_guard_item`＋守项键闭集＋跨仓依赖）。

（功能票 draft·完·候票前复核＋租约候主理排程）