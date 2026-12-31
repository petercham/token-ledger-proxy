# G-9 拆分设计订正复审结论

G9-DESIGN-REVERIFY: PASS

- 复审席：QA 席（沈得严，`g9-split-design-reverify`）
- 复审对象：`.collab/architect/G-9-split-gateway-decl-weights-design-20261231.md`（42,731 字节，原地订正版）
- 对照件：`.collab/audits/QA-G-9-SPLIT-DESIGN-20261231.md`（`G9-DESIGN-QA: FAIL-带必改`，5 必改 + 5 观察 O-1..O-5）
- 基线：HEAD 实测 `5607d82c626e8398970a92a4475401ba5a47ab49`，与设计件声明一致。
- 性质：只读复审，未改设计件/代码/测试，未重启服务，未提交 git。核查范围限上一轮 5 条必改 + 5 条观察的闭合，不重做全量盲审。

## 一、必改逐条复审（正文现读，非只看订正记录）

1. **必改 1（转发 import 形制矛盾）——闭合。** §2.3 :124-141 伪码统一为 `import shape_gate as _shape_gate_mod` / `import weights as _weights_mod`，四转发调 `_shape_gate_mod.shape_gate(...)` / `_weights_mod.*`，并明禁裸 import 与 `shape_gate_module`/`weights_module` 伪名；§7.2 第 3 步（:259）形制与之逐字一致。全文件 grep `shape_gate_module|weights_module` 仅命中 :124 明禁句与订正记录 :302，无残留伪码。

2. **必改 2（termdom 钉表归属错位）——闭合，且锚点抽样现读属实。** §6.4 :224-227 改为 t20（:2505，钉表 :2530，`_body`）与 t26（:3326，钉表 :3354，`_body3`）两处共 10 枚，t16（:1691）钉表 :1721 仅 `_ab_bridge_paths`/`_run_h3_three_leg`、t24/t27 无 cond 钉。现读 `tests/selftest_termdom_rename.py`：`def t20` :2505、`def t26` :3326、`def t16` :1691、`def t24` :3128、`def t27` :3792；t20 钉表区间（:2530 起）cond 族键实测 10 枚、t26 区间（:3354 起）实测 10 枚，t16 钉表实测仅两枚 `_ab_*`。§6.5 :236、§7.1 :251、§7.2 :257、§7.3 :268 引用同步为 t20/t26，无残留 t16/t24/t27 cond 归属。

3. **必改 3（C10 漏裁定）——闭合。** §2.2 :120 补 C10 留原地行（t20/t26 钉体在位 + §7.1 写域未授权）；§2.4 :152 计数订正为留原地 21 枚（C0-C10 共 11 枚）、目标 def 实为 25 枚；§1.2 :66 补调用点 :2606、:3994 并注明 :2540/:2755/:3059 仅注释。现读 `split_gateway.py`：`def _condcache_presweep_presubmit` :3731，调用点实测 :2606 与 :3994（另一次命中为 def 行本身），属实。

4. **必改 4（grep 闭集 vs 逐字搬运矛盾）——闭合。** §2.3 :146、§④-1 :184、§7.3-1 :266 三处统一明定 (a) 代码体零命中、docstring/注释字面豁免，`_weights_extract` docstring :613/:615 两处字面随逐字搬运保留，明禁 (b) 改写 docstring 字面。现读源码 :611-617：:613 实含 `_MODEL_SUFFIXES`、:615 实含 `_MODEL_KIND`，属实；`_MODEL_SUFFIXES` 定义 :447、头注 :444-446、`_MODEL_KIND` :450 亦与订正一致。

5. **必改 5（C2/C4/C5「可选」转发口子）——闭合。** §2.2 :112/:114/:115 三行收口为「留原地（本刀禁止转发，写域外）」；§7.4 :280 补 5b 禁 C2/C4/C5 改薄转发或实现外移，与 §7.1 写域闭集（仅四 def 换转发，:249）一致，无扩大。

## 二、观察项逐条复审

- **O-1 闭合**：§7.1 :249 与 §7.3-1 :266 均明定四枚薄转发保留原 docstring；§7.2 :259 施工顺序同步。
- **O-2 闭合**：§1.3 :80 如实标注已核锚点范围（`CONDCACHE_ROOT` :3392、`_CONDCACHE_INDEX_FILE` :3394、`_CONDCACHE_LOCK` :3395、`_CONDCACHE_SWITCH_*` :3397-3398、`_CONDCACHE_CAP_*` :3399-3400），区间内其余如实声明为同族常量/注释。
- **O-3 闭合（现读属实）**：`grep -n "def _split_switch_face"` 实测 :7260，§2.2 W6 行锚点准确。
- **O-4 闭合**：§7.1 :249 写死删 `_MODEL_SUFFIXES`（:447）时头注 :444-446 随删、`_MODEL_KIND` 头注 :449-453 保留；§7.2 :259、§7.3-1 :266 同步。
- **O-5 闭合**：§3 依据 1（:162）收窄为仅 `_weights_extract` 依赖 `_MODEL_SUFFIXES`、`_internal_artifact_name` 依赖 `CACHE_DIR` 注入、`_weights_shape_ok` 两者皆不依赖。

## 三、订正引入问题与范围扩大检查

- 别名 import 形制在 §2.3 与 §7.2 一致，无残留旧伪名（见必改 1）。
- §7.4 5b 与 §2.2/§7.1 写域闭集一致，未扩大闭集豁免面；grep 闭集豁免仍限定 docstring 字面，代码体零命中未被削弱。
- 计数全文件一致：留原地 21 枚 / 目标 25 枚 / P0 应到集 19→21 枚；全文件 grep `20 枚`（指留原地旧值）零命中。
- 写域闭集、禁止触碰面（§7.1 :253）、出界条件（§7.4 1-9 + 5b）未被订正削弱，`split_rules.py` 零触与 condcache 零滚更预期仍写死。
- 余项（非阻塞）：§6.2 :214 随修行注明语用 `import shape_gate` / `import weights` 简写描述 parity 注释内容，非代码形制规定，与 §2.3 明禁句不冲突，不构成必改。

## 四、结论

5 条必改 + 5 条观察在设计件正文中逐条订正到位，订正记录与正文一致，关键锚点抽样现读属实，订正未扩大范围。**必改 0，G9-DESIGN-REVERIFY: PASS**，设计件可进入施工票起草阶段。
