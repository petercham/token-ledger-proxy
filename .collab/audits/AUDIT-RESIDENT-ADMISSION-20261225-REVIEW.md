# 复核：驻留感知准入审计必补 1–4 闭合质量（20261225）

- 复核席：residency-admission-audit（只读复核·未改设计/票/代码、未发请求、未 commit/push、未放行施工）
- 复核对象：设计 `.collab/architect/设计-驻留感知准入-20261225.md`（38,748 字节·208 行·含修订记录段）＋票 `.collab/tickets/TK-MAINT-RESIDENT-ADMISSION-20261225-1-resident-aware-admission.md`（21,013 字节·117 行·含修订记录段）
- 现读基线：HEAD `1db63ed`；代码面 `gateway/plugins/comfy_split/split_gateway.py`、`gateway/plugins/comfy_split/safety_lines.py`、`tests/selftest_pre_submit_calibration.py` 均未改动（`git status` 验：三件零改动，设计/票仍为未跟踪原状）
- 复核依据：原审计报告 `.collab/audit/AUDIT-RESIDENT-ADMISSION-20261225.md` §六 4 枚必补＋追加纠正前提逐项复核；复核现读全文，不采信架构席回执转述。

## 结论：通过放行施工

4 枚必补全部闭合，残留 grep 实证零旧矛盾措辞；建议补 3 枚全部落实且未改动已 PASS 的现读结论。剩余必补：**零枚**。施工放行由主理人另派工程师席（本复核不放行）。

---

## 必补 1：`/free` 语境区分＋验收口径改网关侧计数——PASS

- **§四.0.1 语境表三格逐格写死**：设计 :126–133 新增 §四.0.1，逐格表述：
  - 格一同权重：旁路 VRAM 腿；RAM 腿原样保留——avail 充足时 RAM 段零 `_free`，RAM 不足时 `_pre_submit_calibrate` RAM 段 `_free(host_url)`＋复检照常（:130）。
  - 格二异权重：旁路 VRAM 腿（容量预判替代 free 水位）；RAM 腿原样保留；禁止的只是「以显存水位为由、提交前由驻留分支发 `_free` 试图回收显存」（:131）。
  - 格三无账本/作废：现状四步序逐字——显存腿拒发零 `_free` 动作（:1806 注释现成）；RAM 不足仍走 RAM 段 `_free`＋复检（:132）。
- **红线限定显存语境、RAM 段 `_free`（:1810）禁删禁旁路写死**：:133 施工红线——「驻留分支（`_calibrate_vram_or_reject` 前段与 `_hot_lookup`）禁调用 `_free`；`_pre_submit_calibrate` RAM 段的 `_free`（:1810）禁因本票改动删除/旁路。」与 §四.0（:120–121）、§四.1（:137）、§四.2（:146）、§五.1（:164「`_free`＋复检腿零触」）一致。
- **验收口径全部改网关侧计数分情形**：设计 §六头（:176）写死「`/free` 断言一律以网关侧 `_free` 调用计数（`_Inject.free_calls`）度量·分情形判定，禁以宿主日志 `models unloaded.` 行数反推 `/free` 调用次数」；桩测格 1（:178）avail ≥ PAD → 计数 0、RAM 吃紧反臂 `free_calls == [host_url]` 且 VRAM 零调用；格 2（:179）同形制；真机格 7（:187）分情形判定（avail ≥ PAD 计数必须为 0；RAM < PAD 时 RAM 语境 `_free` 合法、VRAM 仍旁路）。票 §③-1（:74–77）、§③-3 格 1（:95）逐字同步。
- **宿主日志 `models unloaded.` 仅作格 8 自卸独立证据**：设计 §四.2（:146）「仅作自卸独立证据，不反推网关侧 `/free` 调用次数」、§六格 8（:188）「该行只证宿主自卸、不反推网关侧 `/free` 调用次数」；票 §③-3 格 2（:96）同步。§一.4（:51/:53）日志事实行未被用作 `/free` 调用次数度量。
- **残留 grep 实证（架构席称零残留——属实）**：grep `提交前禁发|任何 \`_free|零 \`/free\`|零 /free|禁发 \`/free\`|提交前发` 两件命中 4 行，全部为限定语境表述（:121 显存语境禁发／:128 §四.0.1 显式区分「显存无效 ≠ RAM 无效」／:143 §四.2 事实依据句「提交前发 `/free` 结构上无效」——该句为宿主源码定谳引用、紧邻 §四.0.1 的语境限定且 §四.2 :146 再次限定为显存语境／:146 显存语境禁发）。**无「提交前禁发 /free」无限定版、无「任何 `_free` 调用＝施工红线」无限定版、无「零 `/free`」无限定版残留**。票面 grep 同类旧措辞零命中。

## 必补 2：异权重无标定放行风险定性——PASS

- **§四.2 风险定性齐**（:145）：`total_mib - d_floor_mib >= 0` 在 24,564 MiB 卡上恒成立、实质「卡总量 ≥ 地板」唯一代理、不区分新权重实际大小；放行定性「把装载压力交给宿主自卸 / 宿主拒载，不是容量保证」；可能提交后宿主装载阶段失败 / OOM、任务诚实失败、账本下界不写（§三.3 `_wait` 失败写点不执行）；接受理由（宿主 `load_models_gpu` 补卸调度、网关不重复卸；free 水位兜底＝回到盲判、必然误拒）；收紧条件（有标定样本后一律按 `footprint_mib <= total_mib` 判，`capacity:"unmeasured"` 只在 gauges 缺位窗存在）。
- **归因闭集一致**：`capacity:"unmeasured"`＋`unlock_ref:"resident_capacity_uncalibrated"` 在设计 §四.2（:145）、§四.4（:157 闭集新增两枚、并注 `resident_stale` 是字段非 `unlock_ref` 值）、§六格 2（:179）与票 §②-2（:65）、§②-6（:49）、§②-3（:70）、§③-1 格 2（:77）逐处一致；grep `resident_capacity_uncalibrated` 两件共 14 处命中，无与 `resident_capacity`（有标定塞不下）混用的行。
- **无标定反臂只验放行＋未标定标记**：设计 §六格 2（:179）与票 §③-1 格 2（:77）均写死「只验放行＋未标定标记在位，禁以任务成功断言容量可行」。

## 必补 3：无账本保留水位闸理由——PASS

- 设计 §四.3（:152）写死：宿主显存调度到位 ≠ 网关可无条件放行；无账本/已作废时驻留身份未知、放行即赌宿主补卸成功与容量可预判；水位闸是无身份信息时的保守预筛（`free >= 16384` 粗代理）、读数缺位亦 fail closed；只有指纹可信的账本命中（格一/格二）才用身份替代水位；格三不是重复回收腿（不发 `_free`、不代劳卸载），是过渡兜底；禁以「宿主调度已到位」改无条件放行。票 §②-2 格三（:66）同步定性。

## 必补 4：G5 夹具签名随动——PASS（架构席订正正确，原审计 §六-4 初拟错误）

现读实证：

- **G5 全走 `_cal()`→`_pre_submit_calibrate`、不直调 `_calibrate_vram_or_reject`**：`tests/selftest_pre_submit_calibration.py:167–178` `_cal()` 唯一生产调用 `cg._pre_submit_calibrate(seg, URL, GRAPH)`（:174）；`g5()`（:266–286）全部经 `_cal(...)`；grep `_calibrate_vram_or_reject` 在 `tests/*.py` 零命中，生产代码唯一调用点 :1806（grep 实证：def :1765、调用 :1806 恰一处）。**原审计 §六-4 初拟的「G5 直调夹具须随动传 `host_url, graph`」系误判**——架构席订正（票 §③-1 格 6 :82–83「无直调夹具需补参（禁施工时凭审计 §六-4 初拟…口头补——现读无此调用点）」）**正确**，本复核不维护初拟错误。
- **签名变更前后形制与唯一调用点**：票 §③-1 格 6（:83）写死 `_calibrate_vram_or_reject(seg)` → `(seg, host_url, graph)`、唯一生产调用点 :1806 随改；设计 §三.2（:92）、§四.0（:117）同步。
- **`_Inject` 新增注入点保存还原沿 `avail_phys_gb` 先例**：现行 `_Inject`（:92–156）`__init__` 的 `_orig` 字典保存/恢复形制实测在位（`avail` 键 :113、`__enter__` :140 注入、`__exit__` :154 还原）。票 §③-1 格 6（:84）随动三件：①`cg.safety_lines._pid_listening_on`（现行夹具零注入——grep 实证零命中）默认桩返固定 PID；②`cg._gpu_total_mib_by_uuid`（新函数，注入形制沿 `_gpu_free_mib_by_uuid` 先例）；③`_HOT` 空态隔离（`__enter__` 保存并清空、`__exit__` 还原）。
- **`_HOT` 空态隔离必要性**：现行夹具未隔离 `_HOT`（grep 零命中），施工后若本地残留账本条目会污染 G5 无账本臂——票面随动三件覆盖该缺口。
- **G5 期望断言零增零减**：票 §③-1 格 6（:85–86）写死——G5 现有期望（free < 地板 → `unlock_ref="waterline"` 拒、gpu={} → `free reading missing`、臂 (i) `free_calls` 空）「在 `_HOT` 空态下逐字保留，禁改期望」；施工后 G5 臂 (i) `free_calls` 非空或水位拒行消失判红停手上报。现行 G5 断言（:273–286）与该描述逐字对上。
- **无标定臂 total 注入默认值**：票 :84 写「G5 臂 (i)/(ii) 无账本臂不消费 total，注入默认返 `GPU_OK` 对应 total 即可」——G5 臂 (i)/(ii) 走无账本现状判定式（`_gpu_free_mib_by_uuid`＋`_d_floor_mib`），不消费 total 读数，表述成立。

## 建议补 3 枚——PASS（落实且未改动已 PASS 现读结论）

1. **§一.1 PAD 读点**：设计 :20 改写为「`_pad_gb` 本体在 :1726–1729，面值经 `safety_lines.safety_lines()["ram_floor"]["safe_mb"]["value"] / 1024.0` 单读点（面值不落码）」——现读属实（:1726–1729），原 PASS 结论未动。
2. **§一.2 键实参**：设计 :35 改写为三调用点实参形制 `(lane or {}).get("host") or "?"`——现读 :2412/:3756/:3930 属实。
3. **§一.5 载体键代码面/注释面区分**：设计 :60 改写为 `vae_name`（`split_graphs.py:116,119` 代码面现读）／`unet_name`/`clip_name`（仅 `split_rules.py:194` 注释面要素③提及·代码面无直接引用）——与原审计现读一致。
4. **票头 `unlock_ref` 措辞**：票 :24 改为 `unlock_ref` 新增两枚 `resident_capacity`/`resident_capacity_uncalibrated`、字段 `resident_stale`/`resident_names`/`capacity` 另列——与 §②-6/§②-3/§四.4 闭集一致。

## 剩余必补清单

**零枚。**

## 复核方法与完整性声明

- 只读：全程未写代码、未改设计/票/代码文件、未发请求、未 commit/push；唯一写出为本复核报告一件。
- 现读范围：修订后设计与票全文（逐行）、`split_gateway.py` 锚点（:1765–1830、:433、:447–472、:598–617、:1726–1729、:5971）、`tests/selftest_pre_submit_calibration.py`（:92–201、:255–314）、grep 残留措辞与归因闭集两件全量扫描。
- 未复核项（超出复核派单审件清单，如实申报）：原审计 §一/§二 其余现读结论与 1101 日志实证本轮未重算（修订未触及 §一.3/§一.4/§三/§五/§七 现读结论，修订记录与全文 diff 面核对无改动痕迹）；宿主源码定谳面（`model_management.py:1011`/`:914-918` 等）仍为机主定谳直接采信。
