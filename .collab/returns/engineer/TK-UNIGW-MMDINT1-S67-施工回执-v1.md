# TK-UNIGW-MMDINT-20261214-1 子刀〔S67-GUARDLEGS〕施工回执 v1（回流件·完成型）

- 席位＝engineer（eng-s67·一票一新鲜实例）·成文＝2026-12-15
- 子刀＝看护两级消费腿（主票 §② S-6/S-7＝§六 候裁③并票态兑现＝GUARDDECL 消费腿接线）
- 租约对钉＝leases.jsonl 主理豁免笔 hash `aec02cf568df24b42c5edb347aa79704bf06cc0a85088b91197fdf43e4ad0329`（16:12:14Z·path_globs=gateway/**＋tests/**·countersign `architect:d9dd11e6ab8683f1`·waiver 三钉白纸在册）；回流件面沿同票在飞租约 `20e5f78e`（path_globs 含 .collab/returns/engineer/＝同票续作零新签沿 P4B 先例）＝本刀开工轮曾呈四字段求助包（交集闸 CTKEYS 分母命中）＝主理裁一豁免落地后开闸
- claim 登记表零引用＝投递前对账槽行不适用＝如实申报

## ① 写面（exact 两枚·G2 对咬）

| 路径 | 内容 | blob/行数变化 |
|---|---|---|
| `gateway/ledger_watchdog.py` | S-6 消费腿三件＝`read_declared_guard_groups`／`merge_declared_guard_entries`／`read_guard_roster`＋主循环消费点换轨＋declined 一行归因日志 | 1024→1145 行（diff ＋124/−3） |
| `tests/selftest_watchdog.py` | S-7 两级对读守卫格 15 枚 | 578→731 行（diff ＋153/−0） |

commit＝`1203646`（本地链不 push·subject 前缀〔TK-UNIGW-MMDINT-20261214-1〕〔S67-GUARDLEGS〕＋Refs 三钉照登·msg 走 scratch 文件防字面字符混形制）。

## ② 消费腿契约兑现对表（主票 §①′ 四条逐条）

1. **引擎模式零触**＝顶层 `guard_services` 面解析腿 `read_guard_services` 零改＝先入册逐字节现势＝llm-basalt/strata 零扰（守卫格「engine-mode entries byte-zero-touch」直证＝同序同值同对象面）。
2. **插件模式＝申报组进册**＝从 config `backend_plugins[*].guard_entries` 读申报条目→经 `_validate_guard_item` 深度闸→并入花名册消费面；申报形状面归 plugin_registry 装载腿（零复写零触＝两层各持不互侵＝GUARDDECL 两层各持白纸）。
3. **看护两级＝申报顺序钉**＝`merge_declared_guard_entries` 全程零 sort 零重排＝组内＝申报顺序逐位直证（comfy-V6→A→B 反序申报仍按申报序进册）；组间＝插件申报序追加于顶层之后＝插件级之间归网关（顶层面先入册＝现势面语义扩展覆盖插件级＝§六 候裁③随新序）。
4. **虚拟→真实解析腿禁探活白纸**＝消费腿只读 `guard_entries[].port`＝`business_gate` 两键零读＝码面 `8188`/`8189`/`gate_target`/`gate_serve` 字面零命中（S-7 两臂守卫钉＝grep 直证在册）＝8188 虚拟身份永不成为探活/拉起对象。

**撞名处置白纸（按 §①′＋GUARDDECL 现文判定并登记）**＝主票 §①′ 白纸「GUARDDECL 顺序钉＝①接消费腿→②对拍→③才删手填」＋GUARDDECL「消费腿未接即摘＝裸奔窗口」＝过渡窗手填四枚与申报三枚同源并存＝**采先到先得拒并入臂**（非后到顶替）＝name/port 双维任一撞即拒并一行归因日志（`guard-decl: <name> (<plugin_id>) declined: name|port already guarded`）＝零双守兑现＝手填摘除后（主理窗滚 config）申报条目下一拍自动接管＝对拍→删手填顺序钉天然成立。沿 plugin_registry `load_declarations`「后到重复 drop」先例形制。S-7 三臂直证（同 name 拒／同 port 拒／摘手填后接管）。

**watch_url 中立化**＝申报条目进册时 `watch_url` 置 None＝GUARDDECL「旧 watch_url→GET /watchlist 跨进程交棒腿对自家插件属绕路＝合并后不再依赖」兑现＝申报组即家庭名册本身（S-7 单臂直证）。

## ③ 服务腿插件级条目面值对表（MFLAUNCH 编译件·只对表零写运行态）

派发令白纸「运行态 config 滚条目归主理＝本刀只落消费码＋守卫格＋编译件面值对表」＝对表如下：

- 插件级条目进顶层 launch 面值＝MFLAUNCH 编译件 §五＝`cmd=["C:\\WINDOWS\\system32\\cmd.exe","/c","set COMFY_ROOT=…&& set GATEWAY_WORK=…data/comfy-split-leg&& set GATEWAY_PROFILE=…&& set PYTHONUNBUFFERED=1&& C:\\Work\\ComfyUI-cu130\\python\\python.exe comfy_gateway.py --host 127.0.0.1 --port 8189 --role local-split"]`＋`cwd=gateway/plugins/comfy_split`＝argv-list 形制与 `_validate_guard_item`/`launch_guarded` 消费形制**同款兼容直证**（launch.cmd list＋cwd 字符串＝形状闸过）；
- 8188 虚拟口身份记账＝gate_target 申报身份挂 business_gate 面＝消费腿零读（§② 条 4）＝顶层插件级条目 name/port 由主理滚条目时定名（launch 指服务腿链＝含 8188 身份记账语义＝归运行态面）；
- 看护缺口登记对位＝DECISIONS CTKEYS-WINDOW 节「服务腿 17180 现无看护条目」＝S-6 在岗后主理滚插件级条目即闭合＝MMDINT 收口前该腿崩不自动拉＝挂账随主理窗；
- 手填 comfy 四枚退役＝本刀零改 config＝消费腿就位后其申报面同源（comfy-A/B/V6 三枚申报与手填 1101/2001/3001 同口＝先到先得拒并入驻现窗＝主理摘手填后接管）＋comfy-1001（enabled:0 手填）＝申报面无 1001 条目＝摘除即零守＝与申报面对齐。

## ④ 验收束读数（现跑·全 exit 0）

| 册 | 读数 |
|---|---|
| `tests/selftest_watchdog.py` | **63/63**（原 48＋S-7 新 15）exit 0 |
| `tests/selftest_plugin_registry.py` | 33/33 exit 0 |
| `tests/selftest_consume_legs.py` | 12/12 exit 0 |
| `tests/selftest_watch_guard_contract.py` | 22/22 exit 0 |
| `tests/selftest_comfy_split_parity.py` | 51/51 exit 0 |
| `tests/selftest_proxy.py` | 首跑 93/94（`gate:3rd stream survives full queue with heartbeats` 单红）→**复跑 94/94 exit 0**＝时序敏感 flaky 格坐实＝与 S-6 零因果（该格居 gate_registry 三流面＝本刀零触＝如实登记） |

- G2 写面 exact＝`git status -- gateway/ tests/ docs/`＝恰两枚（ledger_watchdog＋selftest_watchdog）零越界；
- 禁动面 blob 恒等现跑＝plugin_registry `ac287885`／plugin_bootstrap `187e9cb`／collector_proxy `86995707`／gate_registry `bdf90652`／plugin_declaration.json `eac93545`／plugin_declaration.py `deb27886`／contract `96e8f915`＝七枚 hash-object 现算恒等；
- config.json 零写直证＝git status 无 config 面（运行态本就不入 git＝本刀未触盘上 config＝现读对表见 §③）。

## ⑤ 红线自查

- 看门狗编排知识零抄入＝新腿只「读键→校验→追加」＝拉起仍走 `launch_guarded` 沿册（条目自带 launch 脚本＝看门狗不自创命令）；
- 零 LLM 运维决策新增＝无（apply_type_gate 家族闸零触）；
- 零端口字面入码面（S-7 grep 钉）；零明文 key；不 push；
- ledger_watchdog 退禁动入写集＝候裁③并票态白纸在册（票 §② 写集 exact 含 S-6/S-7＝本刀即该笔兑现）。

## ⑥ 未竟与挂账（非本刀射程·如实呈）

1. 运行态 config 滚插件级条目（launch 指服务腿链）＝归主理窗＝§③ 面值已对表可直接落料；
2. 手填 comfy 四枚摘除＝主理窗＝对拍先行（G6 工序④对读＝申报组进册与实况一致）后摘；
3. G6 现网两级对读（看护环日志零 ERROR＝两级花名册与实况一致）＝随换码/滚条目窗在主理侧复跑；本刀守卫格已在册可随现网对读；
4. selftest_proxy 单格 flaky 复跑绿＝若主理节点4 再遇红可指本登记。

（回执完·完成型回流）
