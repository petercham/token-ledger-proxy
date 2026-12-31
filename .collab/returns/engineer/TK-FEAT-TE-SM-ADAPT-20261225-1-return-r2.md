# 回流件 r2（返工）— TK-FEAT-TE-SM-ADAPT-20261225-1

席位：工程师席（te-sm-adapt-eng）
票：TK-FEAT-TE-SM-ADAPT-20261225-1（v3）
依据：验收签 `.collab/audits/QA-验收签-TK-FEAT-TE-SM-ADAPT-20261225-1-20261225.md`
（14,986 B）条件性退回返工 P1 / P2。
回流四型：**部分完成**（返工两项已闭合并复跑全绿；既有基线红两枚
media_profile A4a/A5b 与 parity `plugin_declaration.json` 漂移系施工前既存、
本票零触，维持基线不掩盖）。

## 一、返工范围与禁动面遵守

- 返工仅两项：P1 补 8d 命中侧适配重跑索引行 `sm` 覆写断言；P2
  `cond_cache_store` `sm=None` 丢键澄清。
- 唯一代码改动：`gateway/plugins/comfy_split/split_gateway.py`
  `cond_cache_store` 加 P2 守卫（a）。`split_rules.py` 零改动。
  其余改动面＝`tests/selftest_te_sm_adapt_v2.py`（8d/8e 夹具）、
  `tests/selftest_comfy_split_parity.py`（split_gateway 钉滚更）、
  `tests/selftest_termdom_rename.py`（`cond_cache_store` 函数体钉滚更）。
- 禁动面（票 §四）全量未触：`run_split` 分叉、`run_generic_ab`、
  `_ab_leg_b`/`_ab_pre_b_reclaim`、`_run_h3_three_leg`、scalar_return
  锚点、`_host_sm`、`_pre_submit_calibrate`、`CONDCACHE_POISON_FP`、
  `cond_fingerprint` 本体、`rewrite_arch_suffix`、`shape_cross_leg`、
  `derive`、`UNSAVABLE_OPTION_PRODUCERS`、split_switch 语义、鉴权两腿、
  `gateway_profile.json`、宿主仓。`plugin_declaration.json` 施工前既存
  工作区改动（非本票面），未触。
- 零 commit / 零 push / 零重启 8080 / 零投宿主。工作区停在返工态。

## 二、P1：8d 命中侧适配重跑索引行 sm 覆写断言（驱动方式原文）

验收定谳复核属实：首版 8c 的 `_install_stubs` 桩
`cond_cache_switch_face=False` → 递归腿 `cfp=None` → 分叉②从未执行，
索引覆写未被断言驱动。8d 按以下真实驱动方式补齐，**桩不替换
`cond_cache_store`、不桩 store 返回值**：

1. `_drive8d`（`tests/selftest_te_sm_adapt_v2.py:288-325`）以
   `_install_stubs(..., cache_on=True, force_hit_none=True)` 开缓存面：
   `cond_cache_switch_face=True`（递归腿真算 `cond_fingerprint` →
   `cfp` 非空）、`cond_cache_lookup` 恒返 `None`（命中侧场景：保温件
   头部声明 `sm120` 异于 D 宿主 `sm89`，触发比对关适配重跑）。
2. 适配重跑递归腿真走：`_aux_pick("T", sm="sm89")` → T 腿 `_submit`
   桩按 `cfp` 重写推定桥文件（`facade_cfp_<cfp>_ts[_neg]_00001_
   .safetensors`，模拟宿主 T 腿落盘；预清理腿已点删预置件）→ 搬运
   `shutil.copyfile` → `_stamp_te_sm` 真盖章（T 宿主 `sm89`）→
   分叉② 真 `cond_cache_store(fp=cfp, keys, sm=_t_host_sm)` 写索引行。
   桩面仅宿主 I/O（`_submit`/`_wait`/`_aux_pick`）与段记号面，
   `cond_cache_disk_free` / 索引文件沿 f8 真实垫点；断言后经
   `_index_doc(gw)` 读回真实索引文件核对。
3. **成功分支断言**（`selftest_te_sm_adapt_v2.py:622-632`）：门无异常
   ＋ 索引行 `sm == "sm89"`（重跑实际宿主 sm）＋ 保温件（索引行
   `keys` 指向的真实文件）`_read_te_sm` 头部声明正/负双枚全等
   `"sm89"` ＋ 递归腿确有 T 腿提交（`http://rerun:8188`）＋ D 腿提交
   恰一次（`http://dit:8188`）。
4. **炸穿分支断言**（`:667-675`）：改一字 caption（`"t-bang"`）生成
   **独立 cfp**（指纹含文本面，避免与成功分支同 cfp 污染），先以
   `sm120` 预置该 cfp 旧索引行；`fail_rerun=True`（重跑无同 `sm`
   候选 → 递归腿 T 段 raise、不进 store）→ 断言门抛异常 ＋ 该 cfp
   索引行 `sm` 保持旧值 `"sm120"`（零覆写）＋ 零 D 腿提交 ＋ 零
   `run_generic_ab`。
5. 8c 原断言保留不删；新册计数 28 → 31（8d 成功、8d 炸穿、8e）。

## 三、P2：采纳 (a) 守卫——`sm=None` 保留既有条目 `sm` 键

**采纳 (a)（只紧不松），未采 (b)。** 理由：验收定谳指出「失败零覆写」
仅炸穿路径成立；重跑成功但 `_t_host_sm` 档案缺位（`sm=None`）时整条覆写
会静默丢弃旧观测值，观测面无声退化。守卫保留既有 `sm` 键使覆写语义
单调：有新观测则换新值，无新观测则保留旧观测值，索引行 `sm` 永不因
`sm=None` 丢失。`sm` 仅观测面（只写不读于比对关，C-5），守卫不改变
正确性判据，只防止观测数据丢失；与设计「sm 在位 → 写、缺位 → 不写键」
的存量形制零漂移要求兼容（新条目仍不写 `sm` 键）。

落点：`gateway/plugins/comfy_split/split_gateway.py:3640-3649`
（`cond_cache_store` 内，覆写 `entries[fp]` 前）：

```python
_sm_keep = sm if sm is not None else (ent.get("sm")
                                      if isinstance(ent, dict)
                                      and isinstance(ent.get("sm"), str)
                                      else None)
entries[fp] = {"keys": dict(keys), "bytes": int(nbytes or 0),
               "ts": now,
               "sig": ent.get("sig") if isinstance(ent, dict) else None,
               **({"scalars": dict(scalars)}
                  if isinstance(scalars, dict) and scalars else {}),
               **({"sm": _sm_keep} if _sm_keep else {})}
```

断言 8e（`selftest_te_sm_adapt_v2.py:679-681`）：以 `sm120` 预置
`fp8d` 条目后调真 `cond_cache_store("fp8d", ..., sm=None)`，读回断言
索引行 `sm` 仍为 `"sm120"`。

## 四、复跑读数（宿主解释器 `C:/Work/ComfyUI-cu130/python/python.exe`）

| 册 | 结果 | 备注 |
|---|---|---|
| `tests/selftest_te_sm_adapt_v2.py` | **31 checks, 31 green, 0 red，exit 0** | 含 8d 成功、8d 炸穿、8e；尾段 scratch 自清改为尽力而为（`try/except` 包裹），删除确认面拒绝不再掩盖断言结果 |
| `tests/selftest_termdom_rename.py` | **233 passed, 0 failed** | `cond_cache_store` 钉已滚更 |
| `tests/selftest_scalar_return.py` | **30 checks, 30 green, 0 red, 4 gated，exit 0** | 与施工前一致 |
| `tests/selftest_media_profile.py` | **28/30**（exit 1） | 仅 A4a（`why=ok codes=['C4']`）与 A5b（`276c925f3487d03e vs a000e196c34973b0`）红——`git stash` 基线对照同红，系宿主 `workflows.local` music3 模板既存漂移，与本票零交集，维持基线同红未变差 |
| `tests/selftest_comfy_split_parity.py` | **77 passed, 1 failed** | 唯一红＝预存 `plugin_declaration.json` 钉漂移（`got f48038ab/bd74d33d`，非本票面，施工前既存）；本票两枚钉命中：`split_gateway.py` `adf7c8ff`、`split_rules.py` `2faab870` |

## 五、parity / termdom 钉滚更明细（返工增量）

- `tests/selftest_comfy_split_parity.py`：`split_gateway.py`
  `7048b6f5a6d7ce04540c35ebbcf82d2acbdd83b8` → **`adf7c8ff631756c2945e6d44df28a37697a363b2`**
  （P2 守卫改动；CRLF→LF 归一态，现算双态命中）。
- `tests/selftest_termdom_rename.py`：`cond_cache_store` 函数体 SHA-256
  `4a769adf0e2766b75ef33655ace62ce70c8813273153bc366d3788b37e89307d` → **`9b2eaf930285d8b558921bad93db52b8a2189eb4841ce95dd9ab270bb2ac634d`**。
  其余钉（`run_generic_tsplit` / `cond_split_info` / `cond_stale` /
  cond-fork 区段）返工零动，未滚更。
- 首次施工滚更值（对照）：`split_rules.py`
  `adb5c2dac44d50a82b191b9d2c8c702d32293bd1` → `2faab870e467fb7640ce69fb918af23250a43f66`；
  `split_gateway.py` `0a5a9f9d0e4143c0364f1e4bc1cc1e99f5cd10b3` → `7048b6f5a6d7ce04540c35ebbcf82d2acbdd83b8`。

## 六、改动文件清单（返工态）

- `gateway/plugins/comfy_split/split_gateway.py`（453,127 B）：P2 守卫（`:3636-3649`）；首次施工其余改动见 r1 回流件。
- `tests/selftest_te_sm_adapt_v2.py`（38,569 B）：8d/8e 夹具（`:288-325`、`:578-681`）＋尾段自清尽力而为。
- `tests/selftest_comfy_split_parity.py`：split_gateway 钉滚更（`:795-801` 注释链与钉值）。
- `tests/selftest_termdom_rename.py`：`cond_cache_store` 钉滚更（`:2526-2529`、`:3338-3341` 两处镜像）。
- `gateway/plugins/comfy_split/split_rules.py`：返工零改动。

## 七、待办（不由本席执行）

- 验收席复验本 r2 后，主理人入链；入链后方可重启 8080 / 生成提交
  （部署硬门，须用户确认，本票不含）。
