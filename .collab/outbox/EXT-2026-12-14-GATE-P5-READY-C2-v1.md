# EXT-2026-12-14-GATE-P5-READY-C2-v1 · C1 内核就位件（P5 受守注册）消费形制白纸四要素＝贵域起刀前置对表面（C1→C2）

## 字段一 · 编号族

- 件号＝EXT-2026-12-14-GATE-P5-READY-C2-v1（v1·受命指定编号＝成文前全 `.collab/` grep「GATE-P5」零命中自查在册）
- 链＝统一网关三件制·内核职能降消费者搬迁刀五（Q7 受守注册 P5）之 **C1 侧就位件（消费形制白纸）**；应件＝C2 侧 EXT-2026-12-14-C1-GUARDREGISTER-C2-READY-v1（本仓 inbox 归档 blob `46b8afbc96b168297d5ef605bc5191aa8e11c6ce`／67 行）之 R-2「候 C1 内核容器/注册校验器就位件（消费形制白纸）随件下达」
- **重叠登记（如实申报·处置归主理＝见字段四候裁甲）**＝同链前件 EXT-2026-12-14-GUARDREGISTER-KERNEL-READY-v1（blob `492c576fb5e32e6e473f86e337004f19655c2adb`／169 行·commit ddfb666·DECISIONS.md :470 入册）已先期出件候转递＝本件为受命编号之重出补全版＝增量面：①接缝值口径按受命令扩至四项（前件 C-D 四则无「身份键 envelope 命名」「watchlist 载荷接缝」「旗标镜像律」独立条目）②键名册改挂 **C1 装载器码面实际消费形制**（前件挂契约文档面表）③钉值全量当轮现读（当轮＝HEAD a57dd5e）。前件五窗附录 hash 与本件同窗复跑**逐位吻合＝零漂移**（见字段五）
- 成文席＝C1 架构席（software-team-architect·token-ledger-proxy 仓）｜成文时点＝2026-12-14 GMT+8
- 体例＝八字段跨面形制（沿 inbox 应件＋outbox 我侧件形制）＋附录逐字转录自证窗

## 字段二 · 领办域具名

- 领办域＝C1 内核**就位事实白纸＋消费形制四要素**（注册载荷载体／键名册／校验器验收判据／接缝值口径＝受命令四枚一一对位）。
- 本件不领办 C2 侧 P5 刀起刀与排程；C2 仓零写；C1 仓代码面/docs 面零触（本件＝outbox 唯一产出物）；起草全程只读现读，未触碰任何在飞工作物（本回合现读 `git status --porcelain`＝空）。

## 字段三 · 效力域声明

1. 本席写权域止于本仓（token-ledger-proxy）`.collab/` 文书面；目标域零写权申明。
2. 跨面投递归主理人主根窗转递；本件与前件（GUARDREGISTER-KERNEL-READY-v1）的转递取舍＝候裁甲归主理，本席不自裁。
3. C2 侧起刀与验收对表归 C2 面（本件只白纸 C1 在岗事实＝EXT 制零指令权）。
4. 失效发现面＝钉值当轮现取（字段五）＋附录窗逐字转录 hash 自证（件尾登记）＝贵域核读若截窗不同先换窗再判（CONTRACT-FINAL 预留条款滚用）。
5. 效力性质＝四要素全部为**已裁在册事实之转录＋现码现读白纸**（REG 票 §六 终裁甲＋契约转正钉正文＋K-6 已裁码面）＝本件零新裁；未实装通道不白纸为在岗（禁发明＝见 C-A 现状段）。

## 字段四 · 诉求体闭集

**R-1＝知会（无待办）**：C1 现装载面现状登记＝config.json `guard_services` 七枚在册（llm-basalt／llm-strata／gate-comfy-split／comfy-1101／comfy-2001／comfy-1001／comfy-3001＝本机 config 现读只读零触）、`backend_plugins` 键**缺位**＝缺省零注册＝现势逐字节对等；watch_url 交棒腿代码在岗、config 面七枚**全部未配 watch_url**＝交棒腿待机（详 C-D②）。

**R-2＝四要素白纸（编号对位受命令四枚）**：

- **C-A＝注册载荷载体**＝**唯一在岗载体＝config.json 顶层键 `backend_plugins`**（列表＝backend-plugin/v0 申报集；REG 票 §六 终裁甲在册＝与契约名族对称＝Q5 甲 config 键热读缺省律已裁勿再呈）。装载形状＝`gateway/plugin_registry.py`（blob `324e91c5…`／212 行）四腿：`read_plugin_declarations` mtime 守卫热读（键缺位/None＝空列表＝零注册）→ `validate_plugin_declaration` 闭集形状闸 → `load_declarations` 装载＋last-good 保旧 → 产物 `{plugin_id: decl}` 有效集（docstring 逐字＝附录 A／装载语义＝附录 B）。内核消费方在岗直证＝`gateway/observability_container.py`（blob `a7a86fda…`／110 行）已 import `load_declarations` 消费申报 observability 段。**禁发明白纸**＝文件面 sidecar（独立申报 json 直读入 C1）与 HTTP 注册径＝C1 现码**零实装**＝本白纸不含；C2 申报件 `gateway/plugin_declaration.json`（其仓 blob 511a9280／137 行）内容进内核＝经**登记动作**誊入 C1 config 键（无自动同步腿）。**P5 接缝段具名**＝看看护侧现腿＝`ledger_watchdog.py` 每周期现读 `guard_services` config 键（:966＝附录 D 窗）＋watch_url 交棒腿（:971-984）；**看护侧读申报 `guard_entries` 的消费腿＝未接线**（plugin_registry docstring 白纸「消费腿接线属后续票＝本票主链零触碰」＝接线时点归 C1 后续票排程＝本件零承诺零排程）；在此之前三实例受守现行走 guard_services 现制（comfy-1101/2001/3001 已在册＝端口 1101/2001/3001 与贵域申报端口同值直证）。
- **C-B＝键名册**＝申报顶层闭集八键（plugin_id/domain/engine/business_gate/observability/metering/**guard_entries 复数**/env_profile_deps＝契约 §一 描述面 blob `878c3212…`／88 行 :20-46 区＝只指不搬）；`guard_entries` 元素＝**watch-guard/v0 §2 全 16 键闭集**（契约 §一 :36-37 引用制照登＝name/port/launch.cmd/launch.cwd/grace_s/cooldown_s/wait_for/stabilize_s/wait_timeout_s/dep_timeout_action/family/watch_url/enabled/use/role/model＝**16 吻合**；文档面表沿册＝blob `4f179bc9…`／85 行 §2＝前件附录 C 已转录窗 hash `21714238…` 本回合复跑吻合）。**C1 装载器实际消费面现读对钉**（16 键逐键 C1 侧语义/类型/缺省律＝码面 `_validate_guard_item` :271-341 真源＝assembly 窗附录 C＋下表）：

| 键 | C1 消费形制（码面现读锚） |
|---|---|
| name | str·strip 后非空＝必填（:276/:279）＝账键禁漂沿契约 §一 行名制 |
| port | int·1–65535＝必填（:279） |
| launch.cmd | 非空 list·全非空字符串（:285-287）＝**argv 逐字透传零拼改**（:287 `argv = list(raw_argv)`） |
| launch.cwd | str 非空→`paths.expand_path` 展开（@here/@pkg/~/相对/绝对＝:288-294）；缺省空→落位 `cwd or HERE`（:451） |
| grace_s | 缺省 `120.0`·限 1.0–3600.0 越界回退（:304-305·DEFAULT_SVC_GRACE_S :254） |
| cooldown_s | 缺省 None→回落全局 `watchdog_relaunch_cooldown_s`（config 现值 5）·限 1.0–3600.0（:306-307） |
| wait_for | int·1–65535 否则 None（:308-309） |
| stabilize_s | 缺省 `0.0`·限 0.0–3600.0（:310-312） |
| wait_timeout_s | 缺省 `600.0`·限 1.0–3600.0（:313-315） |
| dep_timeout_action | 闭集 `hold`/`launch`·非值回退 `hold`（:316-318） |
| family | str 否则 None（:319-320）＝类型级安全启动判据（llm 先 comfyui 后）之外不判 |
| watch_url | str 否则 None（:321-322）＝交棒地址·消费判据见 C-D② |
| enabled | **缺省 `1`（开）**；`0/false/"0"/"false"/"off"`＝关（:325）＝计划内停机不拉不守 |
| use / role / model | str 否则 None（:331-340）＝**零解析只回显**（内核不解释语义） |

- **C-C＝校验器验收判据**＝K-6 主钉已裁码面（契约 §五 :75 前件附录 A 窗 hash `d89730ab…` 本回合复跑吻合）＝四则机检：①`engine == guard_entries[i].model` **字符串等同**（禁漂移＝漂移该申报 drop·:129）②engine **非空**（:84-86）③**闭集形状**（顶层八键＋条目存在级形状 name/port/launch{cmd,cwd}＋port 限界＋plugin_id 形状 `^[a-z0-9][a-z0-9-]*$`＋domain ∈ {llm,mmd}＝:63-133）④**禁查引擎词表合法性**（任何白名单式判定＝违「内核不解释语义册内容」律＝T2 负臂钉：`totally-unknown-engine`＋model 同值＝PASS＝附录 F）。**拒收行为＝fail-soft 族**：单条坏申报／plugin_id 重复后到＝drop 单条＋一行归因（:194-209）；config 读失败/JSON 坏/顶层非列表＝**last-good 保旧**＋一行归因（状态变更才一行不刷屏）＝永不 raise 永不退出＝漂移降格不阻塞服务（:173-193＝附录 B）；键缺位/空列表＝零注册＝现势逐字节对等（:28-29＝附录 A 末段）。守卫册当轮现跑＝`python tests/selftest_plugin_registry.py` → **24 passed, 0 failed**（五族 T1-T5）。**贵域对账面**＝三实例按 16 键面值即供即可通过＝十键内核不判定不回显改写（缺省律归装载器＝C-B 表）＝无值表门槛；验收单元＝完整申报（顶层八键齐＋guard_entries 数组＝一申报多受守＝K-1① 复数定形）＝engine 面值须＝各条目 model 面值（贵域同值律现态已满足）。
- **C-D＝接缝值口径（四项）**：
  1. **身份键 envelope 命名**＝`machine_id`/`listen_port`＝Q4 甲已裁已硬切（DECISIONS :314 修正一＋:325 JQ4 射程确认＝只辖报文顶层身份键、行键 vport 不在射程；C2 侧 P2 真机腿闭 commit 1117cc1 引其应件登记勿重）。C1 码面单源腿＝`collector_proxy.py::_gateway_identity`（:957-970＝附录 E）＝`machine_id` config 声明优先否则 hostname、`listen_port` listen 尾段 rpartition 解析＝**零新身份配置键**；受守注册面（16 键闭集）不含身份键＝账键＝`name`（插件自持命名空间）。
  2. **watchlist 载荷接缝**＝C1 侧消费判据现读：交棒腿代码在岗＝门条目带 `watch_url` 且 enabled→周期 `fetch_watchlist`（:379＋周期环 :971-984＝附录 D 窗）；**本侧 config 面现读七枚全部未配 watch_url＝交棒腿待机不消费**（X8 勘正口径在册＝DECISIONS :229「/watchlist 交棒面代码面在岗候外部拉方，消费与否归运维」）。P5＝十键首次上账位确认吻合（应件字段五-A 注记）＝**上账≠消费**：watch_url 键面值即便随申报上账，本侧交棒腿启用与否归运维，不构成 C2 起刀前置。旁注＝P5 登记若以申报名（comfy-A/B/V6）落账，与 C1 现账同名端口条目（comfy-1101/2001/3001）的替换/并轨处置归 C1 运维与主理裁定面＝本席只登记不裁。
  3. **enabled 映射等价律**＝契约 §一 :41「契约 enabled=0 ↔ C2 现行 watch.script 缺位整行不出＝装载映射等价」白纸沿册（前件附录 B 窗 hash `04b75494…`）；C1 码面＝缺省 `1` 开、关值族 `0/false/"0"/"false"/"off"`（:325）＝**C1 消费侧不新立第二开关形制**。
  4. **旗标镜像律**＝`launch_flags_mirror`＝贵域申报件**顶层**附挂节＝**不在 16 键闭集内**＝C1 校验器/装载器对其**零消费零回显**（纯记录面）＝C1 消费侧**禁把旗标拼入 launch.cmd argv** 的码面直证＝装载器 argv 逐字透传（:287）＋构造上零旗标拼接腿（plugin_registry 全码 grep 旗标族零命中＝本回合现跑）；J2-c argv 零旗标守卫归贵域面沿册。

**R-3＝候裁清单（不自拍·归主理）**：
- **候裁甲**＝本件与前件 EXT-2026-12-14-GUARDREGISTER-KERNEL-READY-v1（492c576f／169·DECISIONS :470 入册）＝同链同题两件＝转递面处置（本件取代前件／两并存）归主理主根窗；本席受命成文本件＝编号零自拟。

## 字段五 · 钉值取证面（当轮现取）

- 本仓 HEAD＝`a57dd5e`（main＝origin 齐平）；`git status --porcelain`＝空（起笔现读＝本回合无在飞件）。
- `gateway/plugin_registry.py`＝`324e91c515b3ea38e4d98ddb6ced1fef245d83fd`／212 行（完工件恒等再对钉）。
- `gateway/ledger_watchdog.py`＝`d37e1fb2de556969f9e759a343173135d8e52fc9`／1024 行。
- `gateway/collector_proxy.py`＝`817bbc6e09dde2c5f0eba73e283b2da725482c6b`／2613 行。
- `gateway/observability_container.py`＝`a7a86fda51c3fd990df51fb5cb1e9e4d48b56811`／110 行。
- `docs/backend-plugin-contract.md`＝`878c321279ce1d5ce7fb4eba666006accd073c3d`／88 行（转正钉恒等再对）。
- `docs/watch-guard-contract.md`＝`4f179bc974e7448d377f20f6522adbca4808e7a3`／85 行。
- `tests/selftest_plugin_registry.py`＝`814c94a2607cfb5aea325c143fed5d25c8c85aa9`／243 行；当轮现跑＝**24 passed, 0 failed**。
- `config.json.example`＝`3cf927f24a3aa5e3915d83b9bf99d554ac150308`／86 行（`backend_plugins: []` 键位 :85）。
- `data-defs/backend-plugins-note.md`＝`14e6b56ab28b96ce6850431afb5bf6f323ab1eea`／48 行。
- `config.json`（本机运行面·未跟踪件·只读现读）＝guard_services 七枚（名单见 R-1·全部无 watch_url 键）·无 backend_plugins 键。
- 应件归档＝`46b8afbc96b168297d5ef605bc5191aa8e11c6ce`／67 行；前件＝`492c576fb5e32e6e473f86e337004f19655c2adb`／169 行（均本席现算）。
- 前件附录窗复跑吻合＝契约 §五 :71-77 → `d89730ab…`✓／契约 §一 :34-43 → `04b75494…`✓／registry :4-20 → `d5c2dbe1…`✓／selftest :12-16 → `9808963d…`✓（四窗逐位吻合＝两回合零漂移）。

## 字段六 · 依据链

SKELETON Q7 行＋双侧确认回执（应件字段三-2 引）→K-5 ACK 映射表⑤→契约转正钉 878c3212→REG 票转正（§六 终裁甲＝键名 `backend_plugins`）→施工 `ded8b36`（校验器落码）→C2 READY 件 `46b8afbc`→前件 `492c576f`（ddfb666·DECISIONS :470）→主理受命令→本件。

## 字段七 · 响应面与时效

- 应件字段三-5 起刀前置两条件＝①C1 内核就位件＋②接缝值口径对表＝**本件 C-A..C-D 齐**（与前件同判）＝贵域 P5 起刀资格齐备；起刀时点与节奏归贵域排刀闸＋票权自开。C1 侧无回执义务（就位即达）。
- 看护侧申报消费腿接线时点归 C1 后续票排程＝本件不设时限承诺；现腿（guard_services 现制）照跑零扰动。
- 候裁甲（两件转递取舍）时效归主理主根窗。

## 字段八 · 状态面（append-only）

- 2026-12-14 本件成文＋落盘 outbox＝置「已登记」（归本席窗）。
- 状态＝**候转递 C2 域＋候裁甲处置**＝「已投递」归主根窗回注。
- 失效发现补注一枚（成笔后如实登记）＝本席成笔后开发面在飞改动使 `gateway/collector_proxy.py` 工作树 blob 移位（现读 `b405f60e…`≠成文时 HEAD `817bbc6e…`）＝附录 E 窗与 C-D① 行号锚**按 blob `817bbc6e…` 截窗核读**（`git show 817bbc6e…` 或成文时 HEAD 面）勿按工作树现面行号；本席零触碰该在飞改动（只读观察登记）。

## 附录 A · plugin_registry 四腿＋缺省零注册 docstring 逐字转录（源＝gateway/plugin_registry.py :9-29／21 行·钉 324e91c5…）

```
四腿（票 §S-1）：
  read_plugin_declarations    config 键 "backend_plugins" 热读（mtime 守卫缓存，
                              形制先例＝ledger_watchdog.py::read_guard_services
                              :344-373＋keyauth.py::KEYS_CACHE :182）；
  validate_plugin_declaration 申报最小集闭集形状校验（契约 §一 引用制照登＝
                              本件不复写契约正文＝只指不搬）；
  K-6 主钉（契约 §五 :75）    engine 非空＋对 guard_entries 每一元素
                              engine == entry.model 字符串等同；guard_entries
                              空数组＝只查 engine 非空；异值＝该申报 drop。
                              引擎名合法性永不校验：任何 "engine in {...}"
                              白名单式判定＝违「内核不解释语义册内容」律
                              （契约 §一 注）＝词表自洽归插件自持；
  load_declarations           形状预检＋装载＋last-good 保旧（F-4 族·漂移降格
                              不阻塞服务）：config 读失败/JSON 坏/顶层非列表＝
                              保留上一有效申报集＋stdout 一行归因，永不 raise
                              永不退出；单条坏申报＝drop 单条（沿
                              ledger_watchdog.py::_validate_guard_item drop 制
                              :271-341）。产物＝{plugin_id: decl} 有效集。

缺省零注册＝键缺位/键空列表＝有效集空＝现势逐字节对等（Q5 甲载体律＝config
键热读缺省；消费腿接线属后续票＝本票主链零触碰）。
```

> 自证登记＝本节标题后第一个代码围栏块 21 行本方现跑 hash＝`576a4572057f6789b038fa2357b86f84df45500f`。

## 附录 B · load_declarations 装载语义 docstring 逐字转录（源＝gateway/plugin_registry.py :173-179／7 行·钉 324e91c5…）

```
def load_declarations(config_path=None):
    """形状预检＋装载＋last-good 保旧（F-4 族）→ {plugin_id: decl} 有效集.

    每轮热读：config 读失败/JSON 坏/顶层非列表＝保留上一有效申报集＋stdout
    一行归因，永不 raise 永不退出＝漂移降格不阻塞服务；单条坏申报＝drop 单条
    （_validate_guard_item drop 制滚用）；plugin_id＝注册表主键＝后到重复 drop。
    """
```

> 自证登记＝本节标题后第一个代码围栏块 7 行本方现跑 hash＝`00d2cfaa5a62bf807bdc60d059d2ba027b6cd0a7`。

## 附录 C · 看护侧十六键 assembly 段逐字转录（源＝gateway/ledger_watchdog.py :299-341／43 行·钉 d37e1fb2…）

```
    return {
        "name": name,
        "port": port,
        "cmd": argv,
        "cwd": run_cwd,
        "grace_s": _bounded_range(item.get("grace_s", DEFAULT_SVC_GRACE_S),
                                  DEFAULT_SVC_GRACE_S, 1.0, MAX_SVC_S),
        "cooldown_s": (_bounded_range(cooldown, None, 1.0, MAX_SVC_S)
                       if cooldown is not None else None),
        "wait_for": (wait_for if isinstance(wait_for, int)
                     and 1 <= wait_for <= 65535 else None),
        "stabilize_s": _bounded_range(
            item.get("stabilize_s", DEFAULT_SVC_STABILIZE_S),
            DEFAULT_SVC_STABILIZE_S, MIN_SVC_S, MAX_SVC_S),
        "wait_timeout_s": _bounded_range(
            item.get("wait_timeout_s", DEFAULT_SVC_WAIT_TIMEOUT_S),
            DEFAULT_SVC_WAIT_TIMEOUT_S, 1.0, MAX_SVC_S),
        "dep_timeout_action": (item.get("dep_timeout_action")
                               if item.get("dep_timeout_action")
                               in ("hold", "launch") else "hold"),
        "family": (str(item.get("family"))
                   if isinstance(item.get("family"), str) else None),
        "watch_url": (item.get("watch_url")
                      if isinstance(item.get("watch_url"), str) else None),
        # per-item switch, 0/1 or false/true (user ruling 2026-11-24):
        # off = planned downtime, the watchdog leaves it alone; default ON.
        "enabled": item.get("enabled", 1) not in (0, False, "0", "false", "off"),
        # unified labels (user ruling 2026-11-24): the SAME vocabulary NAS and
        # terminals see. "use" = role: llm family -> agent|writer; comfyui
        # family -> video|image|audio. "model" = the concrete model the backend
        # actually loads/builds. The watchdog never interprets them; it echoes
        # them in logs so every view (console, log, roster line) is consistent.
        "use": (str(item.get("use")) if isinstance(item.get("use"), str)
                else None),
        # "role" = what THIS instance is (user ruling 2026-11-24): main /
        # standby / facade / dit / te-vae-aux ... The nature lives in fields,
        # never parsed out of the entry name; consumers (NAS, gateways) read
        # use/role/model directly. Watchdog only echoes them.
        "role": (str(item.get("role")) if isinstance(item.get("role"), str)
                 else None),
        "model": (str(item.get("model"))
                  if isinstance(item.get("model"), str) else None),
    }
```

> 自证登记＝本节标题后第一个代码围栏块 43 行本方现跑 hash＝`85d1ad6206560a68a357c35cccf3d3d2e9d80c35`。

## 附录 D · 看护周期现读腿＋watch_url 交棒腿逐字转录（源＝gateway/ledger_watchdog.py :963-974／12 行·钉 d37e1fb2…）

```
        # ---- guard_services (rev17c): every entry probed and relaunched
        # through its OWN launch script; config read fresh every cycle ----
        try:
            services = read_guard_services(args.config)
            # ---- watchlist hand-off (OPS-1123-HOSTSUP rev2): doors that
            # publish watch_url hand the watchdog THEIR family list.
            noww = time.monotonic()
            extra = []
            for door in services:
                url = door.get("watch_url")
                if not url or door.get("enabled", True) is False:
                    continue   # door switched off: its family list is off too
```

> 自证登记＝本节标题后第一个代码围栏块 12 行本方现跑 hash＝`2687d26187c49e03d95b8bf125c4cf6e87abe749`。

## 附录 E · 身份键单源腿逐字转录（源＝gateway/collector_proxy.py :959-970／12 行·钉 817bbc6e…）

```
    the single-source identity pair (machine_id, listen port), extracted
    VERBATIM from _gateway_status_payload (:646/:647-651 semantics unchanged,
    behaviour byte-identical) so the metering exit reuses the SAME derivation
    leg = zero new env, zero new identity config key. The GS-3/GS-2 faces of
    selftest_gateway_status keep pinning the observable behaviour."""
    machine_id = (cfg.get("machine_id") or "").strip() or socket.gethostname()
    # listen port: rpartition like main() (:1102) - IPv6 hosts contain colons
    try:
        vport = int(str(cfg.get("listen", "")).rpartition(":")[2])
    except ValueError:
        vport = None
    return machine_id, vport
```

> 自证登记＝本节标题后第一个代码围栏块 12 行本方现跑 hash＝`bf4108ea042f6fab59e8111c0c5c2cfcf1110f0f`。

## 附录 F · selftest K-6 负臂判据逐字转录（源＝tests/selftest_plugin_registry.py :12-16／5 行·钉 814c94a2…）

```
     the good neighbour survives, nothing ever raises;
  T2 K-6 main pin (contract §五 :75): engine != entry.model -> dropped;
     engine empty (model also empty) -> dropped; engine = "totally-unknown-
     engine" with model equal to it -> PASSES (negative arm against any
     engine-name allow-list: legality is never checked kernel-side);
```

> 自证登记＝本节标题后第一个代码围栏块 5 行本方现跑 hash＝`9808963d8774b5686d9d39769a0abed04566ff3c`（＝前件附录 E 同窗同值）。
