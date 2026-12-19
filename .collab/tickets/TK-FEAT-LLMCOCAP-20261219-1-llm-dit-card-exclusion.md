# TK-FEAT-LLMCOCAP-20261219-1 · 功能票：LLM×D 段宿主同卡互斥（看护侧拉起腿硬禁闸＝安置级共存禁机制实装）

状态：**draft**（开票轮＝只写票面＝不动代码不动租约不动账本；租约候主理排程后经 B2 lease-issuer 实例化）

## 票头（登记区）

- 票 ID：`TK-FEAT-LLMCOCAP-20261219-1`
- 票型：功能（FEAT·单刀·安全向硬禁闸＝随码常驻语义·非效率面）＝定级格＝不适用（功能票零定级格沿册）
- 起草席位／修票权席位：架构席（arch-llmcocap·P5GATE/SAMEGATE-ON 票链上下文开票实例·零施工）
- 开端读数：ANCHOR＝`30670c3`（起草轮实跑 `git rev-parse --short HEAD`·SAMEGATE-ON 收口笔在岗）
- 需求面值真源＝**用户 L2 直拍 2026-12-19 安置级共存禁裁定三字段**＝DECISIONS `DEC-HOST-2026-12-19-SAMEGATE-ADJ`（同链笔·:975-980 现读在册）缘起白纸照誊见 §①，本席不另创方向；
- 前置票（全完结态·起草轮现读）：
  - `TK-FEAT-P5GATE-20261219-1`（released）＝取工顺延闸 samecard_gate 代码面实装（**同链不同层＝本票零触其码面**，见 §④ 两闸分账行）；
  - `TK-OPS-SAMEGATE-ON-20261219-1`（收口在册 30670c3）＝samecard_gate.value **true 开闸现效**（17:04:14 起热读现效）＝本票缘起授权同笔在册；
- 现册面值（起草轮现读在场·行锚随注）：
  - **数据源现成零新档案**＝`data/comfy-split-leg/gateway_profile.json`（hosts＋layouts 现读）：A `services=["D"]`→`GPU-32e1a01e…`（4090）／B `["T"]`→`GPU-885ea2f3…`（Pro5000）／V6 `["V"]`→`GPU-885ea2f3…`；`layouts.surge` 含 C `["D","T","V"]`→`GPU-885ea2f3…`＋`surge_gate`（Pro5000 空闲 ≥50GB 判据）＝**段位标注＋gpu_uuid 现成＝本票零新档案零新键面**；
  - **看护侧现读**＝`gateway/ledger_watchdog.py`（blob 现钉 `f1c67ed4`·1275 行）：`guard_cycle`（:710）＝探测/拉起唯一循环；**拉起腿＝:815-828 块**（`GUARD DOWN…-> relaunch`→`launch_guarded`(:636) 执行点）；`_due` 节流腿 :702（dep/alive/tgt 三处先例＝120s/60s/300s 档）；`apply_type_gate` :981（族级先后闸＝family llm/comfyui＝RAM 竞态面＝**本票零触**）；`_validate_guard_item` :344（守项键闭集＝**本票零扩字段**）；两层契约装载面（config.json 顶层 `guard_services`＋插件申报 `guard_entries` 合并）:463-563＝**本票零触**；
  - **在册守项现值（起草轮现读·射程判定输入）**：`config.json` guard_services 三枚＝`llm-basalt`（port 8787·family llm·enabled **1**·launch＝start-basalt.bat）／`llm-strata`（8787·family llm·enabled 0）／`comfy-1001`（port 1001·family comfyui·role **dit**·enabled 0·model 注「Pro5000；LLM 下岗后上岗」）；`plugin_declaration.json` `guard_entries` 三枚＝`comfy-A`（1101·role D·enabled 1）／`comfy-B`（2001·role T·enabled 1）／`comfy-V6`（3001·role V·enabled 1）；
  - **现网进程/GPU 对拍现读（起草轮 `nvidia-smi --query-compute-apps`＋`netstat`＋进程表）**＝basalt.exe pid **48596**＋basalt-vision.exe pid **61368** 均在 `GPU-885ea2f3`（Pro5000）；comfy python：60096→`GPU-32e1a01e`（4090＝A/1101）／46504→2001、61160→3001 均在 `GPU-885ea2f3`；端口现值＝8080→33700、8787→53688、1101→60096、2001→46504、3001→61160；watchdog 现值＝pid **12956**（.venv）＋**12752**（anaconda）双枚 12-15 17:02:58 起在岗；＝**现网安置＝D 段居 4090、LLM 居 Pro5000＝本闸现窗零触发面**（可达面窄如实登 §④）；
  - samecard_gate 现效面（comfy_gateway.py :3796-3970 区段·取工顺延闸·已开在岗）＝**本票写域外零触**；
- 候裁点：**一枚** J-1（开关形制＝随码常驻无开关 vs 申报附挂节开关）＝见候裁单列·呈裁不自拍；
- 止痛归因声明：不适用（安全向新增硬禁面，非缺陷兜底；samecard_gate 既有顺延臂与 apply_type_gate 先后臂零动）。
- 三问可答字段（机制类·三答必填）：
  ① 执行点问＝判定腿＝watchdog 进程内具名纯函数（档案 join＋在册进程名族比对）＋低频外部只读查询 `nvidia-smi --query-compute-apps`（**仅 D 段宿主拉起前夕一拍＝拉起腿低频动作现算可负担**，正常在岗态每拍零查询）——全在仓内执行面＋系统现成 CLI，无平台外 harness；
  ② 状态持有问＝**零新盘上状态面**＝档案读数＝mtime 守卫缓存（沿 gate mtime 守卫先例形制＝未变零读零解析）；判定结果＝进程内当拍即用即弃＝不落账不落盘；归因日志行落**现成 watchdog 日志**（`LOG_PATH`＝`logs/ledger-watchdog.log` :101）＝**禁第二本账沿 QA-GA-1 口径**（P5GATE 审计签在册句式）；
  ③ 失效归属问＝档案改（ hosts/段位/gpu_uuid 任一变）＝mtime 变自动重解析＝判定面自动跟随；nvidia-smi 查询失败/档案缺位/端口 join 缺＝**fail-open 照常拉起＋节流具名归因一行**（看护语义＝探测失败不得夺走服务生存性＝只紧不松的反向白纸＝§裁定四）；进程名族改（换 LLM 引擎名）＝族名册常量单列＝改册走另票（登记级）。
- 三域归属：仓机制层（看护侧）。
- 威胁实例背书：DEC-HOST-2026-12-19-SAMEGATE-ADJ 语义纠偏注①（用户点破「同卡互斥」非取工顺延语义之全＝LLM 与 DiT/主生成段根本不允许同卡共存＝安置/拉起层互斥非取工排队层）＝裁定本体背书在册。
- 产品闸状态：用户 L2 直拍面值即产品闸在场（DECISIONS 同链笔三字段）；零对外报文新增＝零对外词汇新增（守项零新键＝NAS/roster 可见面零扩＝`use`/`role`/`model` echo 面零动）。
- 产品符合性确认：验收格全机械可判（F-1 判定腿四臂夹具直证；F-3 非触发面现路字节对等；G-4 禁杀禁启现网硬门）；关键例子＝comfy-A（D 段）down＋LLM 在 4090 在场＝该拍拒拉起＋恰一行具名；LLM 不在＝照常拉起一字不差。
- 灰度判据（**具名声明必填**）：本闸无流量开关载体（开关形制＝候裁 J-1·建议甲＝随码常驻无开关）＝灰度载体＝**换码装载时点本身**（四段部署流程＋人类闸沿册＝L2 用户专属）；判据机械面＝F-3（非触发面字节对等＝装载即效面零扰动）＋F-1（触发面行为格）；若 J-1 判乙＝附挂节 value 出厂 true＝缺省即全量现效（**无 false 出厂选项**＝安全向硬禁缺省关＝违裁定性质＝如实呈）。
- 投递前对账槽行＝本票零引用 claim 登记表内主张（主张面全指 DECISIONS 在册裁定笔＋本仓现码现读＋现成档案读数）＝槽行义务不适用＝如实申报沿先例句式（REFWIRE/REGCONSUME/CONDENSEG/CONDCACHE/REFLATENT/DITOUT）。

## ① 目标（需求面值全誊·用户 L2 直拍三字段·DEC-HOST-2026-12-19-SAMEGATE-ADJ 照誊）

「**LLM 类型实例与 DiT/主生成段实例根本不允许同卡共存**」＝安置/拉起层互斥（非取工排队层）：

1. **禁面边界**＝只禁 **LLM 类实例 × DiT/主生成段（D 段）宿主** 同卡；**T/VAE 段宿主与 LLM 同卡不禁**（现状＝Pro5000＝basalt LLM＋2001 T 段＋3001 V 段＝保持不禁）；T×V 同卡并行不禁（B/V6 现状同卡＝零触）；D×T×V 同宿主（surge C 一档）不禁（同类生成段互不犯）；
2. **处置**＝拉起腿发现对类在场＝**拒拉起＋具名日志**（**不自动挪卡、不告警扩面、不杀在场者**）；
3. **落点**＝看护侧 watchdog 拉起腿＋安置面。

### 射程界定结论（LLM 侧管辖判定·起草轮现读 config.json guard_services 全列后如实界定·本票关键裁定点）

现读＝`llm-basalt`（enabled 1）在册 `config.json` guard_services＝**basalt 两进程之「拉起」归本仓看护管辖**（其 launch cmd＝`C:\Work\LLM\Basalt\start-basalt.bat`＝watchdog `launch_guarded` 同腿执行）；现网 pid 48596/61368＝拉起归属当拍不可考（12-15 起 watchdog 在岗在先＝本仓拉起腿可及性成立）。**但**：

- **正向腿（落本票写权域）**＝「D 段宿主拉起前夕查目标卡有无 LLM 在场」＝**机械可判**：目标卡 uuid＝守项 port × gateway_profile.json hosts/layouts 行 join 现成；LLM 在场＝`nvidia-smi --query-compute-apps` 现算 × 进程名族；＝两查皆在仓内数据面＝**正向腿全落我方**；
- **反向腿（登记级·不落码）**＝「LLM 条目拉起前夕查其目标卡有无 D 段在场」＝**机械不可判**：LLM 落卡不在本仓数据面——guard 条目无 gpu_uuid 字段（`_validate_guard_item` 键闭集零扩＝本票守项零新键）、gateway_profile.json 只登记 comfy 宿主、`start-basalt.bat` 现读零设备钉（无 CUDA_VISIBLE_DEVICES 类参数）＝watchdog 无从先知 LLM 将落哪卡＝**反向禁面归 LLM 侧安置纪律**（引擎配置/人工安置＝安置面＝用户裁三字段「落点＝拉起腿＋安置面」之安置面半＝登记级承接）＝本票如实登不硬造判定腿；
- **残余面如实登**＝本闸只拦「拉起腿」＝**已在场者不处置**（用户裁「不杀在场者」白纸）＝若 LLM 先落 4090 而 D 段已在场＝共存已发生＝本闸零动作＝残余敞口登记级随收口转登（禁面执行面＝拉起侧单腿＝白纸）。

## 裁定段（开票席落值·四枚·J-1 除外呈裁）

### 裁定一＝判定腿落 `guard_cycle` 拉起块前置拍＝新具名分立函数（不触既有臂体）

- 新增随件（ledger_watchdog.py 内·stdlib∪{paths} 依赖面沿 `selftest_watch_guard_contract.py` T4 AST 钉＝**零新 import 源**）：
  - `split_profile_face(config_path)`＝mtime 守卫缓存读 `data/comfy-split-leg/gateway_profile.json`（相对仓根定位沿 paths 形制）→ port→`(services, gpu_uuid)` join 表（hosts＋layouts 展开沿 profile.py:137 语义＝surge 字符串项引用 hosts 表、dict 项覆盖新增＝只读参照其语义不 import 该模块＝watchdog 零 gateway import 律）；档案缺/JSON 坏＝空表＋print-once 归因；
  - `llm_resident_on(gpu_uuid, log_fn)`＝`nvidia-smi --query-compute-apps=pid,process_name,gpu_uuid --format=csv` 单次查询（subprocess＋timeout＋异常全兜）→ process_name 基名对 **LLM 族名单常量单列** `LLM_PROCESS_FAMILIES = ("basalt", "llama", "strata")`（基名前缀匹配）× gpu_uuid 字面等＝在场真；查询失败/超时＝None（≠False＝fail-open 分叉输入）；
  - `card_exclusion_block(svc, profile_map, log_fn, st)`＝仅当 join 命中且 `"D" in services` 才动作（返回 `(blocked, why)`）；T/V 宿主、join 缺位＝零动作零查询直返 `(False, None)`＝**禁面边界直证面**；
- **拉起块前置拍落位**＝:815 块 `if st["last_launch"] is None or now - st["last_launch"] >= cd:` 之内、`GUARD DOWN…relaunch` 日志行之前插入判定：blocked＝`continue`＝**不置 `st["last_launch"]`、不动 `gens`**（未拉起不消耗冷却不推代际＝下一 guard cycle（watchdog_interval_s＝5s 现值）自然重试＝节律顺延零新节律）；
- 归因日志＝具名一行 `guard[<name>]: card exclusion hold: LLM resident on <gpu_uuid> (<proc>@pid=…) - relaunch deferred`＋`_due(st, "cocap", now, 120)` 节流（持续在场＝每 120s 一行不刷屏沿 dep/alive 先例档）；落 `log_fn`＝现成 watchdog 日志＝**禁第二本账**（QA-GA-1 口径）；
- 理由＝拉起腿＝:815-828 唯一执行点（现读）＝前置拍单点插入＝`launch_guarded`/`child_alive`/`_due`/`_validate_guard_item`/`read_guard_services`/`apply_type_gate` 函数体**恒等零改**（F-3 哈希恒等点名钉）。

### 裁定二＝段位判定＝档案 join 唯一真源（零守项新键·零新档案）

- D 段宿主判定＝join 命中＋`services` 含 `"D"`（comfy-A→A 行 `["D"]`＝D 段；comfy-1001→surge C 行 `["D","T","V"]`＝含 D＝D 段宿主；comfy-B/V6→`["T"]`/`["V"]`＝非 D＝零判定）；
- **不用 `role` 字段判段位**（config/申报面 role 现值 "D"/"dit" 与档案 services 双源＝双真相源违单一真相源律＝档案 services 为真源、role 保持 echo 面零动零读）＝登记级注；
- join 缺位（守项 port 不在档案＝新宿主未入档案）＝零判定照常拉起＋节流一行 `guard[<name>]: no profile host for port <p> (card exclusion skipped)`＝**fail-open＋可观测**＝新宿主安置纪律＝入档案即入闸（安置面承接）。

### 裁定三＝LLM 在场探测＝现算低频（零常驻探测零新节律）

- 查询触发面＝**仅 D 段宿主且已进拉起块**（=port down＋非冷却＋child 不在活）一拍一查＝在岗稳态零查询＝现算可负担白纸；
- 禁面＝不轮询、不建卡态缓存、不新增定时器（YAGNI＋watchdog 单循环体例）；
- 族名单三枚现读依据＝basalt（现网在册）/strata（config 在册 standby）/llama（历史引擎族）＝名单外 LLM（如新引擎名）＝闸不识＝登记级残余＋改册走另票（族名单单列常量＝可改可审计）。

### 裁定四＝失败语义＝fail-open（看护生存性优先）白纸

- `nvidia-smi` 查询失败/超时/输出不可解析＝放行照常拉起＋节流一行 `card exclusion probe unavailable (fail-open)`；档案读失败同型；＝**探测面故障不得夺走被看护服务的生存性**（本闸职责＝拦确定性违例，非新增故障面）；与「只紧不松」不冲突注＝此处松＝无证据不定罪＝与「发现在场必拒」两臂各自闭合；
- 反向不可判面（§射程界定）＝登记级＝不属 fail-open（不是探测失败，是射程外）。

## ② 规格（声明闭集＝本票唯一可写面·写域级）

1. `gateway/ledger_watchdog.py`（blob 现钉 `f1c67ed4`＝ANCHOR 现算）
   - 新增：`LLM_PROCESS_FAMILIES` 常量＋`split_profile_face`／`llm_resident_on`／`card_exclusion_block` 三具名随件＋`guard_cycle` 拉起块前置拍（裁定一）＋日志归因腿（`_due` 复用＝调用复用体恒等）；
   - 既有臂函数体零改白纸＝`launch_guarded`/`launch_ledger`/`launch_engine`/`child_alive`/`_due`/`port_is_up`/`wait_cycle`/`split_cmd`/`_validate_guard_item`/`read_guard_services`/`read_declared_*`（两层契约面）/`apply_type_gate`/`_install_crash_forensics`/`main`（F-3 哈希恒等点名钉）；
2. `tests/selftest_watchdog.py`（blob 现钉 `2ee67ed0`）＝只增不减新臂（F 系格夹具＝假端口先例 PORT=19080/EPORT=19090/LOCK=43976 沿册＋monkeypatch `llm_resident_on`/档案临时件）；既有臂零回改；
3. `.collab/returns/engineer/`（施工回执落位）＋夹具读数件 `.scratch/TK-FEAT-LLMCOCAP-20261219-1/`。

**禁动面（零触碰清单）**：`gateway/ledger_watchdog.py` §②-1 白纸点名各臂体；`gateway/plugins/comfy_split/**` 全部（samecard_gate 现效码面 comfy_gateway.py/comfy_gateway 申报两枚＝两闸分账零触）；`tests/selftest_watch_guard_contract.py`（守项键闭集零扩＝T1 天然绿＝零随修）；`tests/selftest_p5gate_samecard.py`（另闸另册）；`config.json`（守项现值零改＝enabled 现值零动）；`config.json.example`；`gateway/plugins/comfy_split/plugin_declaration.json`（guard_entries 现值零改）；`data/**`（含 `data/comfy-split-leg/gateway_profile.json`＝只读真源零回填）；`monitor/**`；`gateway/collector_proxy.py`；`keyauth.py`；`docs/**`；现网进程零触（**禁杀禁启禁重启＝G-4 硬门**）；链上史件零回改、账本零手写。

## ③ 验收标准（全部机械可判·QA 独立跑·F 系＋G-4 硬门）

- **F-1 判定腿四臂夹具（主格）**：假档案＋假 roster＋`llm_resident_on`/`nvidia-smi` 桩面——
  - 臂一＝D 段宿主 port down＋目标卡 LLM 在场＝**`launch_guarded` 桩零调用**（零拉起直证）＋归因行恰一行字面点名＋`st["last_launch"]` 不置＋`gens` 不动；
  - 臂二＝D 段宿主 port down＋LLM 不在场＝照常拉起＝launchcmd 参数与日志序列对既有码夹具对拍恒等；
  - 臂三＝T/V 宿主 port down（任意 LLM 读数）＝**`llm_resident_on` 桩调用计数＝0**（禁面边界直证＝禁查询）＋照常拉起；
  - 臂四＝LLM 条目（family llm）port down＝`card_exclusion_block` 调用计数＝0（反向不落码白纸直证）＋照常拉起沿现路；
- **F-2 join 与失败臂格**：port 不在档案＝skipped 归因行＋照常拉起；档案缺/JSON 坏＝空表＋print-once；`nvidia-smi` 桩抛/超时/坏输出＝fail-open 行＋照常拉起；surge C 形制（`["D","T","V"]` 行）＝判 D 段宿主（含 D 即判直证）；档案 mtime 变→join 表重解析直证（mtime 守卫腿：未变零重读差分）；
- **F-3 现路字节对等＋零触钉**：`launch_guarded`/`child_alive`/`_due`/`_validate_guard_item`/`read_guard_services`/`apply_type_gate`/`launch_ledger`/`launch_engine` 函数体文本哈希恒等（ANCHOR 现算值入册＝termdom T-9f src 读腿形制）＋非触发面（臂二/臂三/臂四）拉起命令与日志行序列与改动前夹具对拍恒等＋`git diff --name-only <ANCHOR>..HEAD` ⊆ §② 写域；
- **F-4 现成账一行制**：归因行全部落 watchdog 现成日志文件面（夹具临时日志）＝夹具 work 目录**零新账名目**（QA-GA-1 沿册）＋持续在场 120s 节流差分（在场 240s＝≤3 行）＋在场→离场后下一 cycle 拉起复现（节律顺延直证＝无冷却消耗）；
- **F-5 watchdog 现网在岗零扰动（QA 验收当拍现读）**：改动合入后至换码前＝watchdog pid **12956/12752** 恒等（起草轮现值入册）＋五业务端口 pid 恒等（8080→33700／8787→53688／1101→60096／2001→46504／3001→61160 按上列现值）＋`nvidia-smi --query-compute-apps` 在场集不增业务进程＝**换码装载＝四段部署另闸＝本票只落盘不现效**（生效边界重申沿册）；
- **G-4 硬门**：全部夹具零真网进程＝假端口族沿 selftest_watchdog 先例（19080/19090/43976 现值）＝夹具零 `taskkill`/零杀任何 pid/零启现网 bat/`nvidia-smi` 只 query 子命令零 `-lgc` 类写参；QA 判词抽查夹具源码 grep 零现网端口硬编（1101/2001/3001/8787/8080 不出现在夹具拉起面）；
- 夹具读数件随回执落 `.scratch/TK-FEAT-LLMCOCAP-20261219-1/`。

## ④ 边界约束

- **两闸分账白纸（Y 系沿册）**＝`samecard_gate`（comfy_gateway 取工顺延闸·现效 true）＝取工排队层＝**已开现效零触**；本闸＝看护拉起层＝**两闸分账互不替**——开闸话术语义纠偏（DECISIONS :978 注①）即本票存在理由＝收口话术禁「本闸替代顺延闸」；
- 不禁面白字点名＝T/VAE 宿主与 LLM 同卡不禁（Pro5000 现状保持）；T×V 同卡不禁；D×T×V 同宿主不禁；非 D 段新宿主零判定；
- 处置三禁白纸＝不自动挪卡、不告警扩面（零新告警通道零 monitor 面）、不杀在场者（G-4 同源）；
- 可达面窄如实登＝现网 D@4090×LLM@Pro5000＝本闸现窗零触发；触发可达面＝①surge/comfy-1001「LLM 下岗后上岗」场景（enabled 0 现值＝若开且 LLM 未退＝拦）②4090 上人工安置 LLM 后 D 宿主崩溃重启③档案改把 D 挪至 LLM 卡＝**低频安全向＝收益不承诺＝话术禁「杜绝同卡」**（残余面＝反向腿登记级＋已在场不处置＝§① 射程界定两行随收口转登观察）；
- 射程白纸＝反向禁面归 LLM 侧安置纪律＝登记级＝再现机械可判形制（如 LLM 侧落设备钉入本仓数据面）另薄票；族名单外 LLM 不识＝登记级；
- 同源引用纪律＝三字段真源＝DECISIONS 同链笔照誊；段位/gpu_uuid 真源＝gateway_profile.json 只读；进程/GPU 在场真源＝nvidia-smi 现算；
- 回执落 `.collab/returns/engineer/`；完工 commit 前缀〔LLMCOCAP〕；MANIFEST 版本针随滚；换码上线＝四段部署流程沿册＝部署动作独立票闸；**无开闸动作**（J-1 甲案＝无开关）；push 冻结沿主理。

## 租约段（票内·经架构签注由 B2 lease-issuer 实例化·本 draft 未实例化）

- path_globs（engineer 臂）：`gateway/ledger_watchdog.py`、`tests/selftest_watchdog.py`、`.collab/returns/engineer/`、`.scratch/TK-FEAT-LLMCOCAP-20261219-1/**`（watchdog 域沿册＝单件现枚零扩目）
- path_globs（architect 臂）：**无**（零对表读数勘正件＝零 W-1 面）
- deny_globs：`gateway/plugins/comfy_split/**`、`config.json`、`config.json.example`、`data/**`、`monitor/**`、`gateway/collector_proxy.py`、`gateway/keyauth.py`、`docs/**`、`tests/selftest_watch_guard_contract.py`、`tests/selftest_p5gate_samecard.py`、`tests/selftest_termdom_rename.py`、`tests/selftest_comfy_split_parity.py`
- 席位 ID／票 ID／哈希：由状态机签发，非人工填写

## 状态机与串行闸注

- 前置＝P5GATE/SAMEGATE-ON 全完结＝**零互斥**（码面不同件＝comfy_gateway 域零触）；
- 在途对位（任务面板＋账本现读·起草轮）＝`gateway/ledger_watchdog.py` 无在途票＝本票现枚独占写窗；再现同件票＝天然互斥＝放行前核对义务沿册；
- 现网双 watchdog 进程（12956/12752 现读）＝换码装载窗＝L2 用户专属＝本票链只落盘不现效。

## 候裁单列（一枚·呈裁不自拍·归主理前排裁）

- **J-1 开关形制**：**甲案（本席建议）**＝**随码常驻无开关**＝理由三：①用户裁定性质＝「根本不允许同卡共存」＝L2 直拍安全向硬禁＝开关关闭态＝违例放行态＝违裁定本体；②YAGNI＝零附挂节＝零 plugin_declaration 两枚写域扩＝零白名单闭集扩目＝零装载腿＝本票写域收至两件；③回退路已有＝四段部署换码回退＝开关非唯一回退臂；samecard_gate 附挂节先例＝效率向顺延闸（出厂 false＝流量中性）＝与本闸性质不同源＝先例不外推；随裁＝F-1/F-3 装钉无开关臂＋§④「无开闸动作」行；**乙案**＝申报附挂节 `llm_dit_card_gate {"value": true}` 出厂即开＝单点关臂＝代价＝写域扩 plugin_declaration 两枚＋watchdog 读申报件新增装载腿＋「关＝禁面失效」三态入册＝本席不建议（如实呈）。

（功能票 draft·完·候票前复核＋租约候主理排程）

## rev-2（修票轮·Y1 随修落字·append-only＝前文零改写·修票权＝起草席架构席）

- 随修依据＝票前复核判词件 `.collab/audits/票前复核-TK-FEAT-LLMCOCAP-20261219-1.md`（现算 sha256 全值 `21193cda77e6175b59ab4698af567e111d57df09b0c96ff518d8796d758d1c8a`·判词自钉 `21193cda` 字面等 ✓）＝红 0·黄 1·绿放行＋观察 4。
- **Y1 销案句**：复核黄牌 Y1（F-1 臂四判据与裁定一插桩形制接缝＝`:815` 块对全部守项执行含 `family llm`＝按原形制 LLM 条目进拉起块时 `card_exclusion_block` 必被调用一次＋skipped 归因行噪音）＝采复核推荐枝 a＝本节节题补钉落字＝**Y1 销案**＝施工入场票链前已落。

### 裁定一·插桩行补钉（增一句钉死前置过滤＝本句为裁定一「拉起块前置拍落位」要件的组成部分·与 §②-1 描述同件同域）

- 插桩判定在 `:815` 冷却已过块前置拍落位处**对 `family == "llm"` 守项直接跳过判定**＝插桩点本体直证＝「反向不落码」白纸语义在 `guard_cycle` 插桩行层面成立（**非仅 `card_exclusion_block` 函数体内 join/D 段过滤**）＝LLM 守项进拉起块即跳＝`card_exclusion_block` 调用计数＝0、零日志新增行；判定活性面＝仅 `family != "llm"` 守项（comfyui 族）＝D 段位过滤仍在函数体（裁定一原文零改）；
- 期望面零改保障白纸＝**F-1 臂四「`card_exclusion_block` 调用计数＝0」与 F-3 臂四「非触发面拉起命令与日志行序列对拍恒等」原样保住零改**＝补钉形制下 LLM 拉起路径零新增行＝对拍无噪音；裁定二 join 缺位 skipped 归因行射程随之澄清＝仅达插桩判定活性面的守项（LLM 条目不入 join 腿）＝登记级澄清＝原文零改；
- 写域自证＝本补钉落点＝`gateway/ledger_watchdog.py` `guard_cycle` 拉起块前置拍段＝**全在 §②-1 写域声明内**＝写域零扩目、禁动面白名单零动（`launch_guarded`/`_due` 等臂体恒等钉不变）、租约段 path_globs/deny_globs 零改＝F-3 `git diff --name-only` ⊆ §② 判据天然保住。

### 观察 O1-O4 随登（登记级·不阻断·零票面改写）

- **O1 状态行措辞漂移**＝票头 `draft`＋票尾「候票前复核」措辞沿 P5GATE 转正后同形制＝观察级不损判定＝append-only 纪律下不改写前文＝转正事实以 `16a5af1` 转正笔＋states 键 state=1 为证；
- **O2 行锚区间精度**＝「两层契约装载面 :463-563」未含顶层装载腿 `read_guard_services` def :428＝观察级＝该函数已在 §② 禁动白名单点名列表＝零触主张全核不受损＝不改；
- **O3 F-5 pid 恒等格时敏性**＝随回执转登验收席：F-5 现读格宜贴近合入当拍跑（票面「QA 验收当拍现读」自护已在位）＝登记级注记；
- **O4 J-1 落裁登记面精度**＝J-1 采甲（随码常驻无开关＝转正笔 `16a5af1` 字面在册＝主理自决 L1 知情入账沿新裁纪律）＝DECISIONS 独立落裁笔归主理段、已另行入账＝**票面不涉**＝本节只记采甲事实不补裁。

（rev-2 落笔＝唯一黄 Y1 销案·修订后票面 sha256 全值＋行数随修票回执登记入链＝票面不自含自哈希沿册；功能票 rev-2·完·租约候主理排程）
