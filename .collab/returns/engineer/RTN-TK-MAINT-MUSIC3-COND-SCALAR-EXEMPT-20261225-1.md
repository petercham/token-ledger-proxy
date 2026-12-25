# 施工回流件：TK-MAINT-MUSIC3-COND-SCALAR-EXEMPT-20261225-1

- 施工席：music-cond-exempt-eng（工程师席·一票一新鲜实例）
- 日期：2026-12-25
- 依据：票 .collab/tickets/TK-MAINT-MUSIC3-COND-SCALAR-EXEMPT-20261225-1.md（8,906 B ✓）+ 设计 .collab/architect/设计-music3-cond共享扫描标量边豁免-20261225.md（24,359 B ✓）+ QA 审计件（19,152 B ✓）+ QA 复核放行件（6,044 B ✓，B1/B2 闭合 PASS 放行施工）
- 纪律：零提交（不 git commit，入链另派提交席）、零重启任何进程、零提交生成任务。

## 一、改动文件清单（git diff --stat：4 文件，112 insertions / 2 deletions）

1. `gateway/plugins/comfy_split/split_rules.py`（+30 行，纯新增）：
   - `:981-1005`（cond_unsavable_options 之后、cond_split_info 之前）新增纯函数 `_is_scalar_shape_edge(g, src, dst, key, oi, d_side)`：三要素全命中才豁免——① `media_profile.TE_SCALAR_OUTPUTS.get(源 class_type) == oi`；② `profile_entry(消费 class_type)` 非 None、`medium` 非 None、`not self_contained` 且 `key ∈ shape_params ∪ {batch_size}`；③ `str(dst) in d_side`。零 mutation、零读参数值、零类名后缀判据、零 IO。
   - `:1056-1057` 第一扫描豁免臂（bridge 豁免后、src_set 截断前）：`if _is_scalar_shape_edge(g, nid, d, k, _oi, d_side): continue`。
   - `:1074-1075` 第二扫描豁免臂（return None 前）：以 `_k` 键值直传 key 形参 `if _is_scalar_shape_edge(g, nid, d, _k, _oi, d_side): continue`。两扫描共用 :1046（原 :1020）已算 `d_side` 直传，零重算。
   - 零改：derive 顺序（cond :1139 先于 shape :1147）、shape_cross_leg、cond_stale、resolve_recipe 失效腿、media_profile 登记表；split_gateway.py 全体零改。
2. `tests/selftest_media_profile.py`（+71 行）：新增 `_cond_exempt_graph` + `a3_cond_exempt`（夹具 1–6 六格 A3i–A3n），挂入 main() 模板现读分支。A3e 预期保留不改（审计裁定）。
3. `tests/selftest_comfy_split_parity.py`（钉滚更）：split_rules.py PINNED `ba45ce6ed9c004656432b57b5cc2f1933db87806 → adb5c2dac44d50a82b191b9d2c8c702d32293bd1`（git blob sha1 LF 归一现算，旧钉＝HEAD，现钉＝施工后工作面）。split_gateway.py 钉不变。
4. `tests/selftest_termdom_rename.py`（钉滚更）：G-D6 `cond_split_info` 函数体 sha256 `750a33f0c7f41385f964c90741922e92b345a7ef1e5b81e3f44126dc65cb7ef5 → 75ab6ad0b05d1e8d72090ba74ce3ec21191a2da22e2423db6012589263988914`（_body3 形制现算，红格报值一致）。新纯函数体 sha `88ce8e47084a08dd811db3517de84df62837f7205794910d83e061ffbc4e2055` 独立成体、不入本钉。

## 二、夹具 1–7 逐枚读数（宿主解释器 C:/Work/ComfyUI-cu130/python/python.exe）

- 夹具 1（命门，A3i）：`_synthetic_audio_graph(120.0, link_seconds=["13", 1])` → `del g["14"]` → `9.positive ← [13, 0]` + `15.seconds ← [13, 1]` → cond 非 None、closure `['7', '10', '13']`；derive `disposition=scalar_return`、edges `[{node:15, input:seconds, src:13, src_index:1}]`。PASS。
- 夹具 2（A3l）：字面量 → cond 非 None + `same_leg` + `edges:[]`。PASS。
- 夹具 3（A3m）：`15.seconds ← [13, 0]`（非标量输出）→ cond=None；标量边喂 B 段节点 21（∉ d_side）→ cond=None。PASS。
- 夹具 4（A3j）：夹具 1 形态 cond 非 None 且 carve `['10', '13']` 含 13。PASS。第二扫描截断实证：临时摘除第二扫描豁免臂（仅留第一扫描）复跑 cond=None，两扫描皆豁免时 cond 在位——第二扫描截断属实、臂必落。
- 夹具 5（A3n）：旧配方 dict（`cond: null`、`_diag.sampler="9"`）对夹具 1 图 `cond_stale=True`；`resolve_recipe` 在 main() GATEWAY_WORK setdefault 隔离（.scratch）下复跑 → 新配方 cond 非 None、`scalar_return`。**cond_replayable 门实测读数：放行**（store 返回 True，新配方落盘，无须 cond_replayable 订正）。读数取 resolve_recipe 返回值，未读 data/ 在册件。
- 夹具 6（A3k）：夹具 1 图 `_diag.wiring_defects == ["C4"]` 零漂移。PASS。
- 夹具 7（A3e 既有格，预期保留不改）：`positive ← [13, 1]` 形态 cond=None + `same_leg` + `edges:[]` 复跑确认 PASS，首截断点 `13 → 14.conditioning_1`（输出 0 不豁免）先于 `13 → 15` 命中。

## 三、四册自跑读数（宿主解释器；仓内 python 缺 aiohttp/yaml 时相应格如实红，宿主口径为准）

| 册 | 施工后 | 基线对照 |
|---|---|---|
| tests/selftest_media_profile.py | 30 checks，28 green，2 red，exit 1 | 24 checks，22 green，2 red。新增 6 格全绿；2 红 A4a/A5b 与基线逐字同红（宿主 workflows.local 模板漂移：现读模板 15.seconds 已连线 [13,1]、模板现行签名 276c925f3487d03e 与 A5b 改值后 a000e196c34973b0 不等）——预存漂移，本票零触 A4a/A5b 判据面 |
| tests/selftest_scalar_return.py | 默认态 30 绿 + 4 gated，exit 0；启用态 SCALAR_RETURN_GATE_REMOVED=1：34 绿 0 gated，exit 0 | 默认态 30 绿 + 4 gated。启用态 34 全绿＝验收线达成，未改门控凑数 |
| tests/selftest_comfy_split_parity.py | 78 passed，exit 0 | 78 passed |
| tests/selftest_termdom_rename.py | 233 passed，exit 0（G-D6 钉滚更后复绿） | 233 passed |

## 四、炸穿律边界

- 夹具 3 两负向 cond=None 截断不变；既有 A3d/A3f（shape 源 ∉ 图内 → ShapeHardFail）复跑绿；scalar_return G2/G4（探针读不到 / 注入悬空）启用态 34 绿复跑绿——零 D 腿提交、零 passthrough、零近似字面量。

## 五、待办（非本席）

- 8080 重启装载为独立部署票动作、须用户确认；真机验证另派验证席。
- 独立 QA 验收在施工后另派——本回流件只交施工与自跑证据，不自称验收通过。
