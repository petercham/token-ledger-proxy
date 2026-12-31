# TK-MAINT-ISSUE12-OBS-CLEAN-20261229-1 · #12 观察项 O-3/O-4 清理：load_state 单实现收单 ＋ 403 码表三钉

状态：draft（架构席起草，待主理放行）

## 票头（登记区）

- 票 ID：`TK-MAINT-ISSUE12-OBS-CLEAN-20261229-1`
- 票型：维护（代码债清理）
- 起草席位／修票权席位：架构席（软件团队 architect）
- 日期：2026-12-29
- 需求权威源（观察项清除判词 §二 O-3/O-4 逐项判词）：「O-3 ＋ QA 观察 OBS-Q2：`_registry_load_state`（:777）与 `_registry_status_load_state`（:7698）逻辑同构但并存，建议另票收单；本票行为实测一致，不阻断」；「O-4 ＋ QA 观察 OBS-Q1：`registry_file_absent` 分支判定依赖 `why` 含 `"absent"` 且不含 `"shape/parse"`；`absent` 保旧先行命中归 `registry_load_rejected`，符合裁定 §5.2；新增册未单钉该分支，不阻断」；总判词 `OBS-CLEAR: PARTIAL`。
- 依据件（只读引用，零改）：
  - 判词件：`.collab/architect/观察项清除判词-ISSUE12-20261229.md`（26,794 B / 125 行，sha256 `4303a63ff9c6975b965abca28fe192d5f9eaee4f9c0ae349526c320552515435`）——§二 O-3/O-4 清除路径、§五登记落点。
  - 架构复核件：`.collab/architect/复核-ISSUE12-REPLY方案正确性-20261230.md`（17,451 B，sha256 `45a5464d35f6a2abe5563c417737e763569f68e65e86c8027319624a3499fc85`，`ARCH-REVIEW: PASS`）——§五 O-3/O-4 原文。
  - 源票：`.collab/tickets/TK-FEAT-REGISTRY-HASH-CONTENT-SYNC-20261229-1.md`（161 行 / 26,929 B，sha256 `c3ef02cd62f8c5532f6bfa5835fa19ecef06f7a008ec55c65145e8d758ffe22e`）——A-4 / A-6 验收格与影响面。
  - QA 验收件：`.collab/audits/QA验收-TK-FEAT-REGISTRY-HASH-CONTENT-SYNC-20261229-1-20261229.md`（16,638 B，sha256 `bba2211f3aab0171516f104a57332e2530589c1daa81bea0d893c4eeacc697c7`，PASS）——OBS-Q1/OBS-Q2 原文。
- 候裁点：**无**——收单形制与三钉落点由判词 §二 O-3/O-4 清除路径钉死；`_registry_403_body:815` 第二子句删/留不预设（本票默认零触，见 S-2）。
- 三问可答字段（机制类·三答必填）：
  ① 执行点问＝`split_gateway.py` `_registry_load_state` 薄包装转发（唯一改码点）＋ `tests/selftest_registry_hash_content_sync.py` 增钉（等值格 ＋ A-6f/g/h）＋ parity 钉滚更；零新监听套接字、零后台任务、零进程操作；
  ② 状态持有问＝零新增状态；收单后 `load_state` 四值判定唯一实现源为 `_registry_status_load_state`，守卫缓存（`registry_face._CACHE` / `_REG_FACE`）形制零变，行为零变更；
  ③ 失效归属问＝本票只清代码债与钉面缺位；403 码表 fail-closed 安全线已由源票坐实（四类 why 全 403），收单/补钉不触语义；失效归属 C 侧工程师（收单与钉）＋ QA 独立复跑。
- 三域归属：仓机制层（分段插件读腿面）。
- 产品闸状态：观察项清理（非新功能），源需求已过用户直授需求闸（源票）。
- 前端三闸输入声明＝不适用（本票零前端面）。

## 票体四字段（自包含）

### ① 目标

清除 #12 观察项 O-3（同源 QA OBS-Q2）与 O-4（同源 QA OBS-Q1）两项代码债：

1. **O-3**：`_registry_load_state` 与 `_registry_status_load_state` 双实现收单为单一实现源——`_registry_load_state` 改为薄包装转发到 `_registry_status_load_state`，行为零变更。
2. **O-4**：增 A-6f / A-6g / A-6h 三钉，钉死 `registry_file_absent` 纯 absent 可达、保旧先行归因、`registry_parse_failed` 解析臂——纯钉面缺位闭合，码表语义零改。

不改任何 403 码表语义、不改对外接口面（路由/响应契约/状态码）、不改申报面/内核、不动进程、不发 HTTP、不写 git。

### ② 规格

#### S-1 O-3 收单：`_registry_load_state` 薄包装转发（单一实现源）

- **现读同构结论钉死（本票现读核证）**：`_registry_load_state:777–794` 与 `_registry_status_load_state:7698–7711` **真同构，无漂移**——判定序逐行同文：`state is None → unavailable` → `"last-good" in (why or "") → last_good_kept` → 先 `_registry_weight_face()` 刷新逐条 skip 清单 → 降级三析取 `why or fwhy or _registry_face.last_rejections()` 任一非空 → `degraded` → 其余 `ok`。唯一差异为参数来源：前者自读 `registry_load()` 取 `(state, why)`；后者以 `(state, why)` 参数接收（由 `h_admin_registry_status` 传入）。`_registry_weight_face()` 调用位置同为保旧判定之后、降级判定之前；docstring 措辞差异不构成行为分叉。
- **施工形制钉死**：`split_gateway.py:777–794` 的 `_registry_load_state` 降为薄包装——保留 docstring，函数体仅两行：
  ```python
  _guard, state, why = _registry_face.registry_load()
  return _registry_status_load_state(state, why)
  ```
  `_registry_status_load_state:7698–7711` 为唯一实现源，**零改动**。签名与返回值（`ok|degraded|last_good_kept|unavailable` 四值）零变。`_registry_gate:853` 调用面零改。
- **判定序不可重排、降级三析取不可删臂（现读依据钉死）**：现行 `registry_load` 产生面中，`state` 非 None 且 `why` 不含 `last-good` 时 `why` 恒为 None（`registry_face.py:305–307` `if instances` 分支不设 `why`；`except` 臂 `:312–313` 置 `state=None` 先行）——`why` 析取在现行面仅作防御性析取，须原样保留，不得以「现行不可达」为由删臂或重排保旧/降级判定序（将来 `registry_load` 产生面若增 `why` 非 None 且 state 在岗的态，收单后两入口自动同拍）。
- **四态等值钉落点钉死**：`tests/selftest_registry_hash_content_sync.py` 的 `a6_music_and_403()` 邻域增「四态等值格」：对 `ok` / `degraded` / `last_good_kept` / `unavailable` 四态各构造一次，断言 `_registry_load_state() == _registry_status_load_state(*registry_load()[1:])`（两次调用之间零文件改动，`registry_load()` 守卫命中零重算，`state`/`why` 恒定，两次调用可比）。四态构造形制沿现有夹具钉死：`ok`＝`_reset_state()`；`degraded`＝A-6c 形制（`_write_models(local="models:\n  hcs-notmpl:\n    workflow: missing.json\n")` ＋ `cg._REG_FACE = None`）；`last_good_kept`＝先 `_reset_state()` 装合法面（`registry_load()` 一次）再删 `models.yaml`（**不** `rf.invalidate()`，`_CACHE` 在岗保旧）；`unavailable`＝`_write_decl(registry_present=False)` ＋ `rf.invalidate()`。降级三析取覆盖钉死：`fwhy` 臂经模板 skip 场景、`last_rejections()` 臂经 A-6c 同场景、`why` 臂经保旧态覆盖（`last_good_kept` 先行）。

#### S-2 O-4 三钉：403 码表钉面补齐（语义零改）

- `_registry_403_body:797–829` **函数体零改动**；三钉只钉 `error` 主码（及保旧 detail 子串），不钉字面 `why` 产生路径。`registry_file_absent` 分支（`:815`）的 `why` 字面依赖语义不得以「改码表」方式绕过。
- **A-6f 纯 absent**：`_reset_state()` 后 `os.remove(REG/models.yaml)` ＋ `rf.invalidate()`（无在岗缓存）＋ `cg._REG_FACE = None`，POST `/comfy/generate` 断言 403 且 `error.code == "registry_file_absent"`（走 `_registry_entry_or_none` → `_registry_403_body("absent")` → `:815` `w == "absent"` 命中）。
- **A-6g 保旧反向钉**：直调 `cg._registry_403_body("absent (last-good kept)")` 断言 `error == "registry_load_rejected"` 且 detail 含 `absent (last-good kept)`（钉死 `:811` `last-good` 先行覆盖，防 `:815` 误归）。钉法钉死为**直调纯函数**，不得改写为 HTTP generate 钉——现读事实：保旧时 `registry_load` state 在岗（last-good 保旧 state），`/comfy/generate` 经 `resolve_entry` 可命中保旧条目、未必拒发；经 `_registry_gate` 保旧返 `registry_degraded`（非 `registry_load_rejected`）。三路归因分立，保旧先行归因的承重断言只落码表函数层。
- **A-6h 解析臂**：直调 `cg._registry_403_body("shape/parse rejected: models.yaml read/parse failed: ...")` 断言 `error == "registry_parse_failed"`（补齐 `registry_parse_failed` 零命中臂）。
- **三钉缺一不可的钉死理由**：仅补纯 absent 单钉不足以钉死保旧先行归因（g）与解析臂（h）；f 钉纯态可达、g 钉保旧先行覆盖、h 钉解析臂，缺一即承重归因未钉死。
- **`:815` 第二子句处置钉死**：第二子句 `("absent" in w and "shape/parse" not in w)` 现读结论——现行 `registry_load` 的 `why` 产生面为 `absent`／`absent (last-good kept)`／`shape/parse rejected: …`／`shape rejected: no models defined`／`registry_path_unset`，第二子句在现行面永不单独触发（冗余防御臂），不构成误判。本票默认**零触**该子句；若施工席顺手收窄须在回流件以「冗余防御臂删除」具名登记并以 A-6f/g/h 证明行为恒等，本票不预设删/留。
- **钉落点钉死**：A-6f/g/h 追加于 `a6_music_and_403()` 既有钉（A-6a–e）之后，沿 `rec()` / `_start()` / `_reset_state()` / `_write_models()` / `_write_decl()` 夹具形制；新增 rec 数 = 4（等值格逐态）＋ 3（A-6f/g/h）= **7 枚**。

### ③ 验收标准（施工席自验＋QA 独立复跑逐格取证）

| # | 验收格 | 机械判据 |
|---|---|---|
| C-1 | O-3 收单 | `_registry_load_state` 为 2 行薄包装转发，`_registry_status_load_state` 零改，`_registry_gate:853` 零改；四态等值格 4 枚 rec 全绿，降级三析取覆盖如 S-1 |
| C-2 | O-4 三钉 | A-6f/g/h 三钉全绿；`tests/` grep `registry_file_absent` 与 `registry_parse_failed` 命中落位 |
| C-3 | 既有册回归 | `selftest_registry_hash_content_sync.py` 原 47/47 → 增钉后 **54/54** 全绿；`selftest_registry_sync.py` 34/34；`selftest_registry_consume.py` 55/56（唯一红 R7b 为预存判据面过宽，另票收窄，本票零触）；`selftest_comfy_split_parity.py` 78/78（`split_gateway.py` 源钉滚更）；`selftest_termdom_rename.py` 233/233 |
| C-4 | parity 钉滚更 | `tests/selftest_comfy_split_parity.py:866` `PINNED["split_gateway.py"]` 载荷后现算滚更（CRLF→LF 归一态＋raw 双态并收先例），注释块按先例增 rev 行（旧值→新值）；`registry_face.py` 钉零触 |
| C-5 | 写域复核 | `git diff` 仅 `split_gateway.py`（薄包装）＋ `tests/selftest_registry_hash_content_sync.py`（增钉）＋ `tests/selftest_comfy_split_parity.py`（仅钉滚更）＋ 回流件；申报面/内核/上游仓零 diff |

#### 灰度/部署硬门（票内声明，机械比对，无现场裁量）

- **施工不部署**；QA 通过后单杀 8080 一次换件（由部署席另派，施工席禁自行开窗重启）；换件后验 `GET /comfy/admin/registry-status` 进程内读腿仍 `load_state="ok"`、`rejection_count==0`；HTTP 腿属 O-5 持凭实证，不在本票范围。
- 回滚判据：换件后进程内读腿 `load_state != "ok"` 或 `rejection_count != 0` → 恢复换件前源文件并停手回报。

### ④ 边界

#### 写域（施工票声明闭集）

- `gateway/plugins/comfy_split/split_gateway.py`：仅 `_registry_load_state:777–794` 薄包装转发（`_registry_status_load_state`、 `_registry_403_body`、 `_registry_gate` 零改动）。
- `tests/selftest_registry_hash_content_sync.py`：仅在 `a6_music_and_403()` 邻域增四态等值格（4 枚）＋ A-6f/g/h（3 枚）。
- `tests/selftest_comfy_split_parity.py`：仅 `PINNED["split_gateway.py"]` 钉值滚更（＋注释 rev 行）。
- `.collab/returns/engineer/` 回流件。

#### 禁动面

`gateway/plugins/comfy_split/registry_face.py`、`gateway/plugins/comfy_split/plugin_declaration.json` / `plugin_declaration.py`、`gateway/collector_proxy.py` / `keyauth.py` / `gate_registry.py` / `plugin_bootstrap.py` 等内核、`C:/Work/ComfyUI-cu130/ComfyUI/custom_nodes/ComfyUI-Roundabout/` 上游仓；`docs/`、`.archive/`、`audits/`；v1/v2/v3/FOR-POST、判词件、复核件、QA 报告；禁动进程/重启 8080（部署硬门另派）；禁 git 写。

## 租约段签注位（由 B2 实例化，架构席本票不代签）

- 本票写域按上「写域」小节机械约束；租约段由执行期 `lease-issuer.py` 以 `architect:` 前缀签注后实例化，非本起草件内容。

## 投递前对账义务声明

- 本票只引判词件/复核件/源票/QA 验收件原文与现读代码行号，未引用 `claim-commitment-governance` 技能 `claim-register.md` 实例件内主张；claim 登记表不在本票投递链中（本票为内部施工票，非外发件）。如主理人投递时需对账，该表尾段「投递前对账」槽行由投递方另行核实——本票随件登记此例外情形，不静默投递。
