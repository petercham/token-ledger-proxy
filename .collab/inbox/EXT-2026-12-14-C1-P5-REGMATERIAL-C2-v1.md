# EXT-2026-12-14-C1-P5-REGMATERIAL-C2-v1 · C2 登记料出件（P5 刀体乙＝出料腿·零代码刀）：`backend_plugins` 列表条目 JSON 逐字照誊＋誊入点位说明＋禁发明重申＋零明文 key 自证（C2→C1）

- 件号＝EXT-2026-12-14-C1-P5-REGMATERIAL-C2-v1（v1）
- 应件＝P5 票转正面＝`.collab/tickets/TK-UNIGW-20261214-P5-GUARDREG.md`（起笔现跑 blob `e24fa6253ef5fe7bca8297be6dd2c459f5561f37`／117 行＝与派发钉值恒等＝票 §二-2 登记料出件形制＝本件即该节所指件）
- 前置引用（只引用不重搬）＝C1 就位件 EXT-2026-12-14-GATE-P5-READY-C2-v1（本仓 inbox 归档／232 行 blob `533ddba5100e11568de4de8c7ecc2a4b75ea6ac8`）＋双件收讫件 EXT-2026-12-14-C1-DUALRECEIPT-C2-ACK-v1
- 性质＝**登记料出件**（P5 刀体三件之乙）＝我侧只出料、誊入动作归 C1 运维腿＝无自动同步腿白纸沿册（就位件 C-A）；刀体甲（面值逐键对账表）与刀体丙（watch_url 上账不消费照登）已在票面正文在册＝本件零重做零重搬
- 成文席＝C2 架构席 arch-p5material（software-team-architect 装载态＝arch-unigwp45 出票席上下文 resume）｜成文时点＝2026-12-14 GMT+8
- 起笔现读＝HEAD `56179d9d7dff9d0483cf9fbbf7cf80b115b55dc4`（现跑 git log 确认现势）
- 体例＝八字段·诉求逐项编号可销

## 字段一 · 编号族

- 编号＝EXT-2026-12-14-C1-P5-REGMATERIAL-C2-v1；顺位自查现跑＝出件前全仓 grep `EXT-2026-12-14-C1-P5-REGMATERIAL`＝命中面**仅一处**＝票 §二-2 建议编号自引（`git grep`／文件面 grep 双道同读）＝本件＝该编号首次落件＝**顺位成立**。
- 链＝P5 链（C2 GUARDREGISTER-READY→C1 GATE-P5-READY→C2 DUALRECEIPT-ACK→C2 P5 票转正→**本登记料件**→主根窗转递→C1 运维誊入＋消费账另域）。

## 字段二 · 领办域具名

- 领办域＝登记料本体 JSON 一枚（字段四-R-1）＋誊入点位说明（R-2）＋禁发明重申（R-3）＋零明文 key 自证（R-4）＋watch_url 随料照登（R-5）。
- 本件不落 C2 代码域一笔（申报四枚／`gateway/**`／`tests/**` 零触＝§五-J5 现跑自证）；C1 仓（token-ledger-proxy）／`config.json`／`config.json.example`／NAS／`docs/**` **零写**。

## 字段三 · 效力域声明

1. 本席写权域止于本仓 `.collab/tickets/`＋`.collab/outbox/`；代码域／账本／其余票面零触＝本件仅新增 outbox 一枚。
2. 目标域（C1 仓 config 面）**零写权申明**＝本料之誊入＝C1 运维腿动作＋跨面投递归主理人主根窗转递＝本席零触 C1 一笔。
3. 本料＝**面值逐字照誊件**＝零面值改动（票 §二-2 白纸）＝**不构成票 §五 四枚候裁项之任何一裁**；watch_url 三枝 (a) 置 null／(b) 改指 8188/watchlist／(c) 照面值上账＝**本席零预设**＝本料含面值三枚系「照现行申报面照誊」而非择枝。若主理/C1 裁 (a) 或 (b)＝申报面随修必带 shape 册随动（随修注①-3 升级白纸＝`tests/plugin_declaration_shape_selftest.py` `:207-208` 硬断言必红＝`aef16c93…` 必随动）＝改动归申报面随修另笔＋工程腿租约补开＝本件零预占。
4. 生效观察面＝fail-soft drop 制＋last-good 保旧＋24 passed 在册＝单条坏申报 drop＋一行归因＝永不 raise＝**C2 侧无阻塞面**＝C1 侧消费账另域（就位件 C-C 照登）。
5. 失效发现面＝本件行锚＝HEAD `56179d9d` 当轮现跑快照；对账基线＝申报件 blob `511a9280613357f996e4f868e0dc3abc30115c81`／137 行恒等（面值若改＝本料与票 §二-1 对账表同批重跑＝沿现读现钉制）。
6. 投递前对账义务登记＝本席现跑本仓无 claim-commitment-governance claim 登记表所填实例件（`.collab` 面 `*claim*` 零命中）＝本件不引用该表内主张＝**该表尾段「投递前对账」槽行义务不触发**＝如实登记缺位状态＝非静默投递。

## 字段四 · 诉求体闭集

### R-1＝登记料本体＝C1 config `backend_plugins` 列表条目 JSON（申报件现行面值逐字照誊·零改动）

誊入对象＝**整份申报面作为一个列表元素**（就位件 C-A 白纸＝`backend_plugins`＝列表＝backend-plugin/v0 申报集）。逐字节等值直证＝字段五-J4 现跑 diff。

```json
{
  "contract": "backend-plugin/v0",
  "plugin_id": "comfy-split-facade",
  "domain": "mmd",
  "engine": "comfyui",
  "business_gate": {
    "route_prefixes": ["/prompt", "/history", "/queue", "/view", "/object_info", "/system_stats", "/free", "/interrupt", "/ws"],
    "method_scope": "透传形状声明＝内核不改字节"
  },
  "observability": [
    {
      "section_id": "status-ports",
      "source": "内存实时读数",
      "render_hint": "ports_table",
      "shape_policy_ref": "dit-only-filter/v0"
    },
    {
      "section_id": "status-capability",
      "source": "内存实时读数",
      "render_hint": "capability_cards"
    },
    {
      "section_id": "status-unified",
      "source": "内存实时读数",
      "render_hint": "unified_ports_table"
    },
    {
      "section_id": "status-hosts",
      "source": "内存实时读数",
      "render_hint": "hosts_table"
    },
    {
      "section_id": "lanes-diag",
      "source": "内存实时读数",
      "render_hint": "lanes_panel",
      "shape_policy_ref": "lanes-diag/v0"
    },
    {
      "section_id": "report-tenants",
      "source": "内存实时读数",
      "render_hint": "report_rows"
    },
    {
      "section_id": "ws-events",
      "source": "内存实时读数",
      "render_hint": "event_stream"
    }
  ],
  "metering": {
    "row_schema_id": "mmd-comfyui-task-metering/v0",
    "row_semantics": {
      "stages": ["submit", "close"],
      "outcomes": ["done", "error", "rejected"],
      "families": ["T", "D", "V", "A", "B", "full"],
      "laws": "两阶段 append（提交相一行＋收口相一行＝prompt_id 键配对）；词汇全部取现面值＝零另造名目；fail-open 写死＝记账异常该发缺行＋一行 print 归因＝零扰动业务路；不轮转不设上限（comfy_gateway.py :604-635 头注词汇登记面＝描述性登记不落行为＝票 §一-1.5）"
    }
  },
  "guard_entries": [
    {
      "name": "comfy-A",
      "port": 1101,
      "launch": {
        "cmd": ["C:\\WINDOWS\\system32\\cmd.exe", "/c", "C://Work//ComfyUI-cu130//start_comfyui.bat", "--no-pause"],
        "cwd": "C://Work//ComfyUI-cu130"
      },
      "grace_s": 600,
      "cooldown_s": 30,
      "wait_for": null,
      "stabilize_s": 0.0,
      "wait_timeout_s": 600.0,
      "dep_timeout_action": "hold",
      "family": "comfyui",
      "watch_url": "http://127.0.0.1:1101",
      "enabled": 1,
      "use": "generation",
      "role": "D",
      "model": "comfyui"
    },
    {
      "name": "comfy-B",
      "port": 2001,
      "launch": {
        "cmd": ["C:\\WINDOWS\\system32\\cmd.exe", "/c", "C://Work//ComfyUI-cu130//start_comfyui_tv.bat", "--no-pause"],
        "cwd": "C://Work//ComfyUI-cu130"
      },
      "grace_s": 300,
      "cooldown_s": 30,
      "wait_for": null,
      "stabilize_s": 0.0,
      "wait_timeout_s": 600.0,
      "dep_timeout_action": "hold",
      "family": "comfyui",
      "watch_url": "http://127.0.0.1:2001",
      "enabled": 1,
      "use": "generation",
      "role": "T",
      "model": "comfyui"
    },
    {
      "name": "comfy-V6",
      "port": 3001,
      "launch": {
        "cmd": ["C:\\WINDOWS\\system32\\cmd.exe", "/c", "C://Work//ComfyUI-cu130//start_comfyui_vae.bat", "--no-pause"],
        "cwd": "C://Work//ComfyUI-cu130"
      },
      "grace_s": 300,
      "cooldown_s": 30,
      "wait_for": null,
      "stabilize_s": 0.0,
      "wait_timeout_s": 600.0,
      "dep_timeout_action": "hold",
      "family": "comfyui",
      "watch_url": "http://127.0.0.1:3001",
      "enabled": 1,
      "use": "generation",
      "role": "V",
      "model": "comfyui"
    }
  ],
  "env_profile_deps": ["gpus", "hosts", "doors", "ram_total_gb", "comfyui_version", "layouts", "surge_gate"],
  "strategy_refs": {
    "policy_books": ["gateway_tiers.yaml", "gateway_weights.yaml", "gateway_safety_lines.yaml"],
    "door_semantics": "want-face 梯级算门（_want_door_lines 声明半＋gateway_tiers.yaml）＝门语义类＝门机制件射程＝随刀六联动收编（票 §一-1.2 归属钉＝本刀只登记名分零移动）",
    "shape_policies": ["dit-only-filter/v0", "lanes-diag/v0"]
  },
  "face_values": {
    "engine": "comfyui",
    "domain_value": "comfy",
    "facade_kind": "comfyui-split-facade",
    "bench_id": "bench_gateway/v1"
  },
  "launch_flags_mirror": {
    "comfy-A": ["--preview-method", "auto", "--cuda-malloc", "--use-ck-attention"],
    "comfy-B": ["--preview-method", "auto", "--cuda-malloc", "--use-ck-attention", "--vram-headroom", "2"],
    "comfy-V6": ["--preview-method", "auto", "--cuda-malloc", "--use-ck-attention", "--highvram"]
  }
}
```

### R-2＝誊入点位说明

- 点位＝C1 config **顶层键 `backend_plugins` 追加列表一枚**（键位在 `config.json.example` 现制 :85 在册＝blob `3cf927f24a3aa5e3915d83b9bf99d554ac150308`／86 行＝引就位件字段五登记值勿重跑）。
- 现势对照＝C1 本机 `config.json` 该键**缺位**＝缺位律＝缺省零注册＝现势逐字节对等（就位件 R-1 白纸）＝誊入动作＝建键并置列表一枚（或既有键上 append 一枚＝形制归 C1 运维）。
- 装载形状四腿（引就位件 C-A 勿重搬）＝`read_plugin_declarations` mtime 守卫热读（键缺位/None＝空列表＝零注册）→`validate_plugin_declaration` 闭集形状闸→`load_declarations` 装载＋last-good 保旧→产物 `{plugin_id: decl}` 有效集。
- 生效观察＝C1 侧 last-good／fail-soft drop 面（字段三-4）＝我侧零排窗零承诺。

### R-3＝禁发明重申

- 文件面 **sidecar 直读**（独立申报 json 直读入 C1）与 **HTTP 注册径**＝两条禁发明＝C1 现码零实装白纸沿册＝本料**零触**、不含任何端点接线／自动同步腿／注册径预设（票 §四-J6 证伪条件在册）。
- 看护侧读申报 `guard_entries` 的消费腿＝**未接线**（plugin_registry docstring 白纸＝接线时点归 C1 后续票排程）＝本件零承诺零排程；三实例受守现行走 `guard_services` 现制（comfy-1101/2001/3001 在册＝端口同值直证）。
- 顶层附挂节闭集严格度＝票 §五-④ 候裁项照登（若 C1 校验器实按八键闭集拒多键＝整申报 fail-soft drop＝对账需 C1 侧一次实载直证＝请 C1 侧一句确认＝不构成出料阻塞）。

### R-4＝零明文 key 自证

- KEY-1 禁混用律滚用白纸＝订阅 token 禁入 key 册面＝同理禁入受守申报面＝**料内无 token／无订阅 token／无 Bearer 值／无 `sk-` 密钥面值**。
- 现跑 grep 值＝字段五-J2 格（明文 key 族零命中＋连字符词误命中一枚如实登记＋五旗标词在 `launch.cmd` 段零命中）。

### R-5＝watch_url 随料照登（刀体丙不重做）

- 本料含 watch_url 面值三枚（`http://127.0.0.1:{1101,2001,3001}`）＝**照现行申报面照誊**＝三枝处置零预设（字段三-3）。
- C1 交棒腿启用与否归其运维＝上账≠消费白纸在册（就位件 C-D②）＝我侧零起刀前置零联动义务＝消费账归 C1（票 §二-3 已照登＝本件只随料含面值）。

## 字段五 · 钉值取证面（当轮现取·J2/J4/J5）

- 本仓 HEAD＝`56179d9d7dff9d0483cf9fbbf7cf80b115b55dc4`（起笔现跑）。
- 票现面 blob＝`e24fa6253ef5fe7bca8297be6dd2c459f5561f37`／117 行现跑＝与转正登记值恒等。
- 申报件真源＝`gateway/plugin_declaration.json` blob `511a9280613357f996e4f868e0dc3abc30115c81`／137 行现跑（＋`git ls-files -s` 索引值同值＝双道恒等）＝与票 §三 负清单钉恒等＝本件只读零触。
- **J2 现跑值**＝①明文 key 族 grep（`KEYS_PULL_TOKEN`／`sk-[A-Za-z0-9]`／Bearer 值／`token`／`secret`／`api[_-]?key`／`subscri`）于申报面＝真命中**零枚**；宽正则误命中一枚如实登记＝`:50 "row_schema_id": "mmd-comfyui-task-metering/v0"`＝系连字符词 `task-metering` 内段撞 `sk-` 分支＝非任何密钥面值＝登记级。②`launch_flags_mirror` 五旗标词（`--preview-method`/`--cuda-malloc`/`--use-ck-attention`/`--vram-headroom`/`--highvram`）在 `guard_entries` 段（:58-119）＝**零命中**（exit=1）＋三行 `"cmd"`（:63/:83/:103）零命中＝旗标零拼入直证；命中面仅 `:133-135`＝mirror 描述性镜像节＝非 argv（对 C1 C-D④「argv 逐字透传＋构造上零旗标拼接腿」咬合）。`--no-pause`＝bat 参数非 ComfyUI 旗标＝登记级澄清沿票 §二-1。
- **J4 自钉格**＝本件 blob＋行数随本席回执消息现算呈主理核读（自指差沿册＝终面以回执登记值为准）；与申报件逐字段 diff＝**零改动**（现跑＝本件 R-1 JSON 段提取 vs `gateway/plugin_declaration.json`＝逐字节零差＝见回执现跑值）。
- **J5 写面闭集**＝本笔后 `git status`＝只触 `.collab/outbox/` 本料一枚＝代码域零位移＝§三 负清单枚枚 blob 对现面恒等抽验（现跑值随回执）。
- C1 侧现账对照（引就位件登记值勿重跑）＝`guard_services` 七枚全未配 watch_url＋`backend_plugins` 键缺位＝零注册现势。

## 字段六 · 依据链

SKELETON Q7 甲→契约转正钉 `878c3212`／88 行→REG 票 §六 终裁甲（键名 `backend_plugins`）→C1 施工 `ded8b36`（校验器落码）→C2 READY 件 `46b8afbc`／67 行（现 tracked 面 `7327f48e`／68 行＝双值读沿随修注①-4）→C1 GATE-P5-READY `533ddba5`／232 行→C2 双件收讫 ACK（字段四-R-2 收讫笔）→P5 票 `e24fa625`／117 行（转正＋随修注①四枚在册）→**本登记料件**。

## 字段七 · 时点与串行

- 刀体三件到位状态＝甲（对账表·硬漂移零枚＋疑问级三枚登记）／丙（watch_url 照登）＝已在票面正文在册＝本笔不重做；乙＝**本件成文即出**＝转正后投递窗内投 outbox（票 §六-1 工序）。
- 本笔后我侧在网残项＝零（唯 §五 四枚候裁若裁 (a)/(b)＝申报面随修另笔＋shape 册必随动＋工程腿租约补开＝届时另呈）。
- 誊入＋C1 消费账＝C1 运维腿／主根窗转递＝本席零排窗。

## 字段八 · 状态行（append-only）

- 2026-12-14 本件成文＋落盘 outbox＝置「已登记」（归本席窗）＝状态＝**候转递 C1 域**＝「已投递」归主根窗回注。

——arch-p5material（C2 架构席·P5 刀体乙登记料出件·零代码刀·代码域零触·C1 仓零写·零 commit／零 push）
