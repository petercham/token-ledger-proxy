# TK-UNIGW-GATEACCT-20261215-1 — 内核记账腿扩面：门命中流量入 requests 册（kind 行制）

- 席位＝架构席（开票）· 2026-12-15 · 状态＝**draft 候票前复核**
- 裁面真源＝`.collab/architect/裁面-Y1Y2BAT-20261215.md` 案二段（扩腿不白纸）
- 病灶＝"整合网关统一记账"对 comfy 门路只兑到服务腿册：
  `collector_proxy.py` do_POST 门分流腿 :2279-2286（`_gate_dispatch`/`_gate_relay`
  两路零 `recorder.write`）；do_GET 门分流腿 :2643-2651 同形零记；
  记账腿 :2508 只覆盖 `/v1/chat/completions|/v1/messages`。
  直证＝`.collab/returns/engineer/B-Y1-FIXTURE-夹具验证件-v1.md` §四
  （两 prompt_id＋fp 54f06e1a 对 `data/requests-2026-12-15.jsonl` 零命中，
  服务腿 `data/comfy-split-leg/facade_task_metering.jsonl` submit/close 两腿行在场）。

## 一、设计判词（架构席定形）

1. **两层账分立＝架构席裁**：
   - **任务级计量真源＝服务腿册不变**（prompt_id/wf_sig/outcome/legs/lat_s
     submit-close 两腿）＝内核 HTTP 层零看不见零猜＝契约依赖单向＋禁第二本账
     纪律在册＝本票零动；
   - **请求层事实行＝内核册补记**＝门命中（含 handler 进程内分发与 url relay）
     每请求一行入 `data/requests-<day>.jsonl`。
2. **行制（kind 判别键＝构造性不破账）**：新行携 `kind:"gate"`＋
   `{ts, src:"proxy", method, route(=path 含 query 截断?不＝path 原值不含 query；
   query 不入账), fp, ip, plugin_id(门键), gate_kind("handler"|"url"),
   status(int 或 error 字符串沿现制), gen_ms}`。
   真源保证＝`reporting/daily_report.py:141-142` 现腿
   `req=[r for r in rows if not r.get("kind")]`＝带 kind 行天然归 events 面＝
   **token 用统计零污染**＝该行制选择的构造性依据（白纸入票）。
   键名纪律沿现册：`ts/src/method/fp/ip/route/error` 面与 401 拒行/现 LLM 行
   同名同实（异名同实禁＝LEVELS3 ①镜像）；新键只 `plugin_id/gate_kind/gen_ms/kind` 四枚。
3. **记账点位**：
   - do_POST 门命中（:2279 分支内）＝t0 前置于 `_gate_query` 命中后、
     分发/relay 前；响应收口后写一行（`_gate_dispatch`/`_gate_relay` 返回处单点
     包装＝两腿共用一处写＝禁两腿各写＝单点记账律沿 :2508 先例）；
   - do_GET 门命中（:2643 分支内）＝同形一行；
   - **`/ws` upgrade 零记＋白纸注释**（长连接无请求收口＝沿 do_GET 透传零记
     先例口径 :2578-2580 具名区分：透传 GET 零记**不变**，本票只记门命中 GET）；
   - 闭态落穿（door_hit None→upstream）＝现 LLM 面记账腿现势零改（该路本来
     走不到门）；401 拒行仍走 rejects 册现律零扩（顶闸先于门分流＝构造零动）。
   - `_AUTH_ALLOW`/`_PROBE_ALLOW_ROUTES` 豁免闭集零扩。
4. **fail-soft**：写行经 `self.recorder.write`＝Recorder 现制（写失败吞一行
   归因＝永不 raise 破请求腿＝沿 seq_leg/记账现律）。
5. **量级白纸**：巡检探针/局域网 probe 走 `_PROBE_ALLOW_ROUTES` 豁免不入门＝
   门流量＝真实业务笔（comfy 提交频率个位数/日）＝无刷屏风险；如日后门前缀
   扩高频路＝随票另裁老化律（YAGNI 不预建）。

## 二、写域与租约

- 写面＝`gateway/collector_proxy.py`（两分流腿＋单点写腿）／`tests/`（随码走 C1）。
- collector_proxy＝在途 blob 钉盯件＝C8 对位滚钉；P1 parity 随钉重编译随笔。
- docs 随修（代写通道）：`docs/unigw-architecture.md` 记账段补一行
  "门命中流量入内核册＝kind 行制；任务级计量真源＝服务腿册"口径白纸。

## 三、验收格（QA 独立跑，全格可执行）

- **G-A1 直证复跑格**：沿 B-Y1-FIXTURE 夹具（`EmptyImage→SaveImage`）经 8080
  跑一笔成功提交 → 现读 `data/requests-<day>.jsonl` 尾段＝该笔 `POST /prompt`
  一行在场（`kind:"gate"`、`plugin_id:"comfy_split"`、`gate_kind:"handler"`、
  `status:200`、fp 与测试 key 对位）＋`GET /history/<pid>` 一行在场；
  grep 该 prompt_id **不要求**入内核册（任务级零落＝白纸）。
- **G-A2 零污染格**：`daily_report.py` 当日重跑＝用度报表 token 统计段与扩面前
  对等（kind 行不入 req 面＝报表 diff 只 events 面）；`/ledger-recent` 页读数
  按现制口径如实（该页若只显 req 面＝kind 行不出＝白纸一行随登）。
- **G-A3 越权面零动格**：不带 key 打 `/prompt`＝401＋rejects 册一行（现律）＝
  requests 册零新增该行；`_AUTH_ALLOW`/`_PROBE_ALLOW_ROUTES` grep 零扩。
- **G-A4 ws 零记格**：`/ws` 握手往返绿＋requests 册对该连接零行＋码面白纸注释在场。
- **G-A5 回归点名**：`selftest_proxy.py`／`selftest_gate_registry.py`／
  `selftest_consume_legs.py`／`selftest_meter_exit.py`／`selftest_comfy_split_parity.py`
  全绿＋tests/ 全册不新增红；P1 parity 核账。
- **G-A6 失败臂格**：摘 runtime（门闭）→ 门前缀落穿 upstream＝现 LLM 面形状
  （G-B2 闭态口径沿册）＝requests 册该行按 upstream 现记账路或零行＝与闭态白纸
  对等＝夹具读数留册即可（不判红＝口径白纸）。

## 四、不做清单

- 不动服务腿册形制；不在内核册写 prompt_id/outcome/wf_sig（任务级零入）；
  不做两册对账脚本（候需另票）；不改 daily_report 报表形状。

## rev-2（append·票前复核转正＋租约签注面值笔·架构席·2026-12-15·正文不回改）

### ① 票前复核读数（架构席＝起草人现码再核，G-O/G-A 格可执行性）
- 行号对位✓：do_POST 门分流腿（`_gate_query` 命中→`_gate_dispatch`/`_gate_relay`
  两路零 `recorder.write`）现读 :2279-2286；do_GET 门分流腿现读 :2643-2651 同形
  零记；记账腿 `self.recorder.write` 现读 :2508✓；`daily_report.py` 归因腿
  `req=[r for r in rows if not r.get("kind")]` 现读 :140-141✓＝kind 行制构造性
  零污染真源成立✓；`_AUTH_ALLOW` :1179／`_PROBE_ALLOW_ROUTES` :1190 在册零扩✓。
- 验收格 G-A1…G-A6 全格可执行✓（G-A6 闭态臂口径白纸不判红＝如实）。
- 转正＝drafts→tickets 搬桶已落＋states.json 经 state-transition.py 建立
  state=1（ticket_type＝开发票·ledger_hash 2d28f82cf5bc708a）。

### ② §二 写域扩面裁（应执行席两请示·架构席裁面）
- **请示一裁＝采甲案**：`gate_key` 身份载体键入 `gateway/gate_registry.py`
  `register_gate` 在册 dict insert-only 插 `"gate_key": gate_key`。判词＝门身份
  归宿在门表（`_DOORS` 以 gate_key 为键＝在册补携身份键＝零语义新增）；
  `door_roster` 快照腿逐键构造零触＝只读面零破坏✓；`_entity_shape` 校验的是
  入参实体非在册 dict＝形状闸零撞✓。乙案（反扫 `_DOORS` 私有面）驳回＝跨模块
  私有面反扫违封装；丙案（bootstrap 随迁）不采＝bootstrap 只转发不持身份。
  C8 钉盯权衡＝`selftest_consume_legs.py` :82 gate_registry 钉随票载荷对位滚钉
  沿 OBSFIX/NEEDLE C8 先例＝不阻塞甲案。§二 写域增 `gateway/gate_registry.py`。
- **请示二裁＝采可（白纸备案＋两约束）**：类内 insert-only 覆写 `send_response`
  存 `self._resp_status`＝三出口（`_send_fixed`/`_start_chunked`/ws 101 直调）
  全汇该点＝现码核实✓（门路全部响应经 `self.send_response`＝单点位成立）。
  覆写标准库出口本身不违律（insert-only＋`super()` 转发 `(code, message=None)`
  双参完整）＝但加两约束：①门分支进入即 `self._resp_status = None` 复位
  （HTTP/1.1 keep-alive 同实例复用语义＝防上笔残值串账）；②写行时若仍 None
  （dispatch 未发任何响应的早退臂）＝`status` 记 `"no_response"` 字符串
  （沿票 §一② "status int 或 error 字符串沿现制"闭形＝不破行制）。
  写域内动作零扩面✓。

### ③ 租约签注面值（countersign＝架构席唯一生产权履行·台账落笔归主理 lease-issuer）
- 签注族体＝`architect:8902db83cc534746`（sha256 票号[:16]）；含顺位后缀现算
  笔一＝`architect:7a89d5e59167a613`（+"-1"）／笔二＝`architect:c855c08d7c6b7148`
  （+"-2"）＝沿 OPS-1214-NEEDLE §五 呈报对钉形制。
- 笔一 path_globs＝`gateway/collector_proxy.py` ＋ `gateway/gate_registry.py`
  ＋ `tests/**`（tests/** 沿全链先例形制·票面 exact 语义由 G-A 验收臂承束）；
  笔二 path_globs＝`.collab/returns/engineer/`（回执落盘面＝沿 MMDINT 笔二形制）。
- **overlap 豁免白纸面值（`--allow-overlap` 理由串）**：
  笔一＝「交集面全属已闭窗残留笔非在途写者＝OPS-1206 五笔 states.json 现读
  完结无收口座笔＝僵尸笔照列分母沿裁决册 D-65 收口两源口径＋OBSFIX/REG/
  SEQLEG/SUBLEG/WATCH 收口登记命名件居 .collab/audits/ 主理真路径跑即出分母
  ＋CTKEYS 节点4 验收闭窗无收口座（DECISIONS 白纸沿册）＋MMDINT 工序④/P4B
  完工验收闭＝其租约笔属闭窗残留＋同席并存对象 OPS-1206-MONFE 完结僵尸笔＝
  GATEACCT＝engineer-2 为当席唯一活跃实例（席位守则零并发多实例）＝两施工窗
  机械不同时开＝OPS-1214-NEEDLE overlap_waiver 先例形制沿册」；
  笔二＝「`.collab/returns/engineer/` 交集对象＝TK-UNIGW-MMDINT-20261214-1
  笔二＝其工序④/P4B 完工验收闭＝闭窗残留非在途写者＋同席并存对象 OPS-1206-
  MONFE states.json 完结僵尸笔沿 D-65＋OPS-1214-NEEDLE／MMDINT 笔二先例形制」。
- `.scratch/OPS-1215-*` 夹具面不入租约＝`.scratch/**` 越出 engineer 写域行
  （lease-issuer 探针 REJECT 直证在册）＝夹具落位沿 write-guard 验证运行重定向
  纪律（批毕即删）＝如装载态钩子咬阻再走同票续租补签＝不预扩。
- 转正轮 ANCHOR＝21d2c9c；票面 blob 登记轮现读 a1014976ac335020。
