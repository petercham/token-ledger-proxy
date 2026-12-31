# QA 复审：TK-FIX-GATEWAY-8080-ALIAS-400-20261228-1 设计修订 5（R-1 闭合复审）

- 席位：QA 复审席（沈得严 · alias400-qa-reverify5）
- 日期：2026-12-28
- 复审对象（现读全文）：
  - `.collab/returns/engineer/回流件-TK-FIX-GATEWAY-8080-ALIAS-400-20261228-1-修订5返工.md`（43 行，3,087 字节）
  - `gateway/collector_proxy.py`（3,638 行）重试判定段 :3042-3084、入口改写腿 :2918、first_body 读入条件 :3013、`_retry_predicates` :2267-2288、`_capture_upstream_error` :2312-2329
  - `tests/selftest_proxy.py` T14 段 :2629-2652
  - 设计真源 `.collab/architect/设计-8080别名400重试-20261228.md`（73,158 字节）§四-0 前置门钉 :161、§七-2 T14 :288、修订 5 记录 :392-394
- 现读自证：回流件字节数 3,087 与施工席自报一致；工作树 `gateway/collector_proxy.py` / `tests/selftest_proxy.py` 为修订 4 施工 + 本轮返工的未提交改动面（HEAD `b8a5a41` 尚无本票施工），基线对照用 `git show HEAD:tests/selftest_proxy.py` 另存临时副本跑测后已删除，未用 stash。
- 性质：只读审计 + 独立跑测，零改代码、零进程操作、零 key 册触碰（除本判词件外零文件改动）。只审本轮返工面与回归面，修订 4 及以前已复审通过的面不重开。

---

## 总体判词：修订 5 闭合通过

R-1 前置门与 T14 臂逐项闭合：重试判定段 `elif` 已含 `kind == "openai" and _retry_config(cfg)` 前置门，`force_refresh` 取数只在门内执行、门外落 `else: raise` 外层终局；谓词签名、状态机、取数腿、config 键零改；T14 断言形态与设计 §七-2 :288 逐条对位；独立全量跑测 123/124 PASS，T1–T14 全部 PASS，唯一 FAIL 为 HEAD 基线已存在的 keydist ③-7（MANIFEST.md 编码守卫，非本票写域）；静态钉三项零命中。必补清单：无。放行独立验收。

---

## 1. 前置门落盘核实 —— 通过

- :3042-3043 `elif` 条件现读：
  ```
  elif not plan and first.code == 400 and not responded and not gate_headers_sent \
          and kind == "openai" and _retry_config(cfg):
  ```
  与回流件①所报的旧→新形制逐字一致（旧形仅 `kind == "openai"`、缺 `_retry_config(cfg)`）。
- `force_refresh` 取数 `_engine_models_snapshot(cfg, force_refresh=True)` 位于 :3057，落在 `elif` 块内、`_retry_predicates` 调用（:3058-3060）之前；门外（elif 不成立）落 :3083-3084 `else: raise` 走外层终局，不存在先取数后判谓词的路径。
- :3044-3049 注释钉死修订 5 R-1 形制（前置门 / 门外 raise / 禁先取数后判谓词 / T14 断言指向），与设计 :161 同文。
- 零改对位：`_retry_predicates` 签名（:2267-2268）与谓词体（:2269-2288）未动；入口改写腿 :2918 门 `if kind == "openai" and _retry_config(cfg)` 未动；first_body 读入条件 :3013-3015 未动；`_engine_models_snapshot` / `_retry_config` 定义未动；config 键 `alias400_retry` 读写面未动。HEAD diff 全面核读确认：本票改动为修订 4 施工 + 本轮返工两段叠加，返工语义面仅前置门一处与 T14 一处（与回流件边界申报一致）。

## 2. T14 断言形态 —— 通过

- :2633-2635 `cfg_off = dict(cfg_al)` 置 `alias400_retry=False` 后 `_restart_alias_proc(cfg_off)` 重启段在位；:2636 `MODELS_MODE = "models-single"` 臂在位（取数门先于谓词的证明臂）。
- 断言五合取（:2644-2651）：`r.status == 400 and b"always-400" in _t14_body`（回样原样 400）且 `len(MODELS_HITS) - _mh0 == 0`（重试判定段零 `/v1/models` GET）且 `upstream_hits("a400any") == _h0 + 1`（upstream 对话腿命中 1 次）且 `row14 is not None and "model_retry" not in row14 and "model_alias" not in row14`（无重试、无改写记账）。
- 与设计 §七-2 T14 :288 判据逐条对位：`MODELS_HITS` delta == 0、upstream 对话命中 1 次、无 `model_retry`、无 `model_alias`、回样原样 400；与 T4 纯函数侧 `_retry_config(False) is False` 互补关系在注释 :2631-2632 声明在位。

## 3. 独立跑测 —— 通过（123/124，唯一 FAIL 为基线既有）

- 独立运行 `python tests/selftest_proxy.py`（exit 1）：**123/124 PASS**；T1–T14 全部 PASS，读数摘录：
  - T14：`status=400 mh_delta=0 hits_delta=1 retry_in=False alias_in=False`
  - T1 `mh_delta=2 hits=2`、T2 双 400 回样首发、T10 `/v1/messages` `models_delta=0`、T11 三面合取 `mh_delta=1`、T12 四臂逐字节透传 `mh_delta=1`、T8 fit 优先，均与修订 4 施工回流读数一致，零回归。
  - 静态钉自测行：`canon=0 canon_key=0 single_key=0 keyauth_model=0`；`_capture_upstream_error` 输入面 `(data, limit)` `cap_len=606`。
- 唯一 FAIL：`keydist ③-7` 编码守卫，`per-file={'gateway/keyauth.py': True, 'gateway/collector_proxy.py': True, 'tests/selftest_proxy.py': True, 'CHANGELOG.md': True, 'MANIFEST.md': False, 'config.json.example': True}`——本票写域两件均 True，污染面仅 `MANIFEST.md`。
- 基线佐证（无 stash，安全对照）：`git show HEAD:tests/selftest_proxy.py` 另存 `.scratch/alias400-head-selftest_proxy.py` 后运行得 **99/100 PASS**，唯一 FAIL 同为 `keydist ③-7`、per-file 向量逐字一致（`MANIFEST.md: False` 其余 True）。结论：该 FAIL 在本票施工前已存在于 HEAD 基线，非返工引入。临时副本已删除；两份运行日志留 `.scratch/alias400-reverify5-selftest.log` 与 `.scratch/alias400-head-baseline.log`。

## 4. 静态钉复核 —— 通过

- `grep -c "muse-glimmer-1.5-30b" gateway/collector_proxy.py` → **0**。
- `grep -c "engine_canonical_model\|engine_single_model" gateway/collector_proxy.py` → **0**。
- `_capture_upstream_error` 函数体（:2312-2329）输入面仅 `data` / `limit`：截断 → `json.loads` → 保留 `error` 子键或原始字节解码；不引用 headers / Authorization / body / 请求体（函数体 grep 核实零命中；自测静态钉行 `cap_len=606` 亦 PASS）。

---

## 结论与必补清单

**修订 5 闭合通过。** R-1 前置门与 T14 臂闭合，回归面零红（唯一 FAIL 经 HEAD 基线对照定谳为既有基线问题），静态钉全绿。本判词作为放行独立验收的前置闸。

- 必补清单：无。
- 观察项（不阻塞验收）：keydist ③-7 `MANIFEST.md` 编码污染为基线既有问题，属 keydist 票域（非本票写域），独立验收席按既有基线处置口径登记即可，无须本票返工。
