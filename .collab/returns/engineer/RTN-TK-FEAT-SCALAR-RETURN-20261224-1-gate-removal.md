# RTN TK-FEAT-SCALAR-RETURN-20261224-1 删闸收口

- 日期：2026-12-24
- 执行席：scalar-return-gate-removal（工程师）
- 仓：`C:\Work\Projects\token-ledger-proxy`，基线 HEAD `85372fa`，提交后 HEAD 以 `git show --stat` 复核为准
- 回流四型：完成

## 1. 前置验收引用（删闸硬门）

前置证据件 `.collab/evidence/PROBE-SAVESCALARPROBE-REGISTER-20261224.md`（执行席 probe-register-eng）：
- 探针 `SaveScalarProbe` 注册进宿主 `custom_nodes/ComfyUI-Roundabout/nodes.py`（class :293、NODE_CLASS_MAPPINGS :331），2001 由看门狗自拉重启后 `GET /object_info/SaveScalarProbe` 返回注册形制；
- 空 prompt 直投 `{"9121": {"class_type": "SaveScalarProbe", "inputs": {"value": 30.0}}}` → `GET /history/{pid}` 回显 `outputs["9121"]["scalar"] == [30.0]`、status success；
- 探针提交前后宿主 output 目录清单 diff **ZERO DIFF**（3901 文件，零新增）。

本席独立复核：`curl http://127.0.0.1:2001/object_info/SaveScalarProbe` → HTTP 200 含定义；基线复跑默认态 `30 checks, 30 green, 0 red, 4 gated` exit 0、启用态 `34 checks, 30 green, 4 red`（G1–G4 具名红「闸未删」）exit 1，与预期逐字一致后动手。

## 2. 删闸行号与改动

`gateway/plugins/comfy_split/split_gateway.py`，`run_generic_tsplit` 入口原 **:3457–3471**：
- 删除注释段（`# TK-FEAT-MEDIAPROFILE-20261224-1 R3 硬拒发闸…` 至 `# 回传票落地后删除本闸…`）；
- 删除 `_shape = recipe.get("shape") or {}` 定义；
- 删除 `if _shape.get("disposition") == "scalar_return": raise split_rules.ShapeHardFail("shape_scalar_return_unavailable", …)` 块。
- 随动（同函数内）：`_shape` 定义下移至两阶段标记处（删后 :3467），两阶段标记注释由「硬拒发闸在位期间…闸删除后本段接管」滚更「硬拒发闸已删（删闸收口·前置 SaveScalarProbe 注册验收回执在位），scalar_return 配方改走本段两阶段执行腿」——仅注释与定义位置，执行腿字节零动。
- `run_split` 捕获点（`except split_rules.ShapeHardFail: raise`）逐字未动；`apply_cond_t` / `apply_cond_d`、SaveConditioning/ConditioningLoader、CACHE_CLASSES/detect_cut_payload、run_generic_ab / run_passthrough、cond_cache_lookup 的 keys/ts/毒指纹门、宿主文件均未改。

## 3. grep 零残留证据

`shape_scalar_return_unavailable` 于 `gateway/**/*.py` 现读仅余：

```
gateway/plugins/comfy_split/split_rules.py:276:    shape_scalar_return_unavailable / shape_table_outside_cross_leg）与
```

即 ShapeHardFail code 闭集注释（闭集四枚不缩减）；`split_gateway.py` 零命中、raise 点零残留。

## 4. 滚更前后对照

### 4.1 tests/selftest_scalar_return.py（只滚 B5、B6e；G1–G4 执行体未动）

- **B5**：前＝闸在位断言（scalar_return → raise `shape_scalar_return_unavailable`、`_submit` 零调用、legs 零 T/D）；后＝删闸后行为对照（真实 `run_generic_tsplit` + 桩化口径同册头部 L-3）：`_submit` 恰 1 次 T 腿且 T 图含探针 9121/9122 注入、`_wait` 伪造 history 探针 scalar 命中读数、搬运推定桥文件预置通达后 D 图 `15.inputs.seconds == 30.0`、`batch_size == 2`；lane 带 `host` 名（D 腿 `_submit_cid` 缺位不猜 cid 律）。断言边界在格内注释写死。
- **B6e**：前＝源文本钉 `'"shape_scalar_return_unavailable"' in split_gateway.py`；后＝反转为零残留断言 `"shape_scalar_return_unavailable" not in split_gateway.py`。

### 4.2 tests/selftest_media_profile.py（只滚 A3g、A6b、A6c；其余 21 格零改）

- **A3g**：前＝硬拒发闸夹具（期望入口 raise、legs 零 T/D）；后＝删闸后执行腿到达断言（同 B5 口径，双边夹具 seconds + batch_size 连线、桩 `_submit`/`_wait`/`_aux_pick`/校准/计量/段释放/cond_cache 开关、预置两桥文件、lane 带 host）：`_submit` ≥ 2 次、T 图含 9121/9122 注入、D 图字面量改写等于伪造标量 30.0/2、legs 含 `("T", ...)` 行；格内注释写死断言边界。
- **A6b**：前＝`shape_scalar_return_unavailable` 字面在位断言；后＝反转为 split_gateway.py 零残留断言（split_rules.py:276 闭集注释保留）。
- **A6c**：前＝锚点 `    # TK-FEAT-MEDIAPROFILE-20261224-1 R3 硬拒发闸` 至 `    cond = recipe.get`；后＝锚点改到删闸时改写的两阶段标记段 `    # TK-FEAT-SCALAR-RETURN-20261224-1：两阶段执行腿口径——` 至 `    _scalar_return =`，fallback 词零命中判据语义不变，格内注释写死新锚点依据。

## 5. 测试读数（宿主解释器 `C:/Work/ComfyUI-cu130/python/python.exe`）

| 册 | 读数 | exit |
|---|---|---|
| tests/selftest_scalar_return.py 启用态 `SCALAR_RETURN_GATE_REMOVED=1` | 34 checks, 34 green, 0 red, 0 gated | 0 |
| tests/selftest_scalar_return.py 默认态 | 30 checks, 30 green, 0 red, 4 gated（G1–G4 默认门控不执行，预期口径） | 0 |
| tests/selftest_media_profile.py | 24 checks, 24 green, 0 red | 0 |
| tests/selftest_termdom_rename.py | RESULT: 233 passed, 0 failed | 0 |
| tests/selftest_comfy_split_parity.py | RESULT: 77 passed, 1 failed（唯一红 P1 blob pin plugin_declaration.json，在途脏改同源） | 0 |

## 6. 滚钉记录

- **termdom**：`run_generic_tsplit` 函数体 sha256 钉 `fca530e630f46b26f2af55f9dd99869e64f6e1cc14e4d2cf0dd861fbf0e526a7`（`fca530e6`）→ `d146ec62d7ed44dc5b10bd730a304bb9120cfa03b216886aa4c3684907b08619`（`d146ec62`），现算与实测 `got=d146ec62d7ed` 前缀吻合；G-L6 钉表与 G-D6 断言两处随滚，注释链追加「rev-SCALAR-RETURN-GATE-REMOVAL」。
- **parity**：`split_gateway.py` blob 钉 `f3ff2401b9be4cb068e66bcffd31525f9cdf2efa` → `5b851cbc6beb216e5104b8579c01bd6247f8a2ee`（CRLF→LF 归一态现算，raw 态 `d788321ccf58bfdf98a8837c20860190769dc511` 随注）；`plugin_declaration.json` 在途脏改钉不滚（排除入链）。
- 两滚钉均只滚 split_gateway.py 相关钉，其余钉零动。

## 7. 入链清单

逐一 `git add`（禁 `git add -A` / `git add .`，排除 `gateway/plugins/comfy_split/plugin_declaration.json` 在途改动）：

1. `gateway/plugins/comfy_split/split_gateway.py`
2. `tests/selftest_scalar_return.py`
3. `tests/selftest_media_profile.py`
4. `tests/selftest_termdom_rename.py`
5. `tests/selftest_comfy_split_parity.py`
6. `.collab/evidence/PROBE-SAVESCALARPROBE-REGISTER-20261224.md`
7. `.collab/returns/engineer/RTN-TK-FEAT-SCALAR-RETURN-20261224-1-gate-removal.md`

commit 标题：〔TK-FEAT-SCALAR-RETURN-20261224-1〕删闸收口：探针前置验收齐备，scalar_return 两阶段执行接管（B5/B6e 与 A3g/A6b/A6c 随删闸滚更，启用态 34 全绿）
