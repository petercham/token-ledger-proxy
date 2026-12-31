# 审计：驻留感知准入设计与施工票（20261225）

- 审计席：residency-admission-audit（只读审计·未写代码、未改设计/票、未发请求、未 commit/push）
- 审计对象：设计 `.collab/architect/设计-驻留感知准入-20261225.md`（31,207 字节·188 行）＋票 `.collab/tickets/TK-MAINT-RESIDENT-ADMISSION-20261225-1-resident-aware-admission.md`（14,908 字节·102 行）
- 现读基线：HEAD `1db63ed`（起草轮声明 `aa9edc7` 已被后续入链推进·行号逐条现读复核·漂移处见 §一）
- 代码面：`gateway/plugins/comfy_split/split_gateway.py`（7871 行）、`gateway/plugins/comfy_split/safety_lines.py`（369 行）；日志面：`C:\Work\ComfyUI-cu130\c1101-console.log`（13,190 行）
- 纠正前提已逐项复核：机主追加纠正「/free 护 RAM 非回收 VRAM」四条定谳（`/free` 仅 set_flag·dynamic VRAM 显存不卸但 RAM 释放；`load_models_gpu` 装载补卸为唯一 `models unloaded.` 源；ComfyUI 不护内存·网关 `/free` 腿全为 RAM 保护腿；VRAM 腿盲看水位 vs RAM 腿读数已感知驻留）——逐项对设计/票复核结论见 §四。
- 落位说明：既有审计惯例目录为 `.collab/audits/`（QA 签件主域）；本票派单指定 `.collab/audit/`，该目录此前缺位——本审计新建 `.collab/audit/` 落件（只读审计的唯一写出·报告一件）。

## 结论：带条件通过

现读结论、日志实证、决策矩阵穷尽性、零触边界四面成立；设计/票未把 `/free` 写成显存回收手段、未否定其 RAM 保护作用，同权重放行只旁路 VRAM 腿、RAM 腿原样保留，异权重分支只做容量预判＋信任宿主自卸。**必补项 4 枚**（§六·施工前订正设计/票面或施工时钉死验收口径），**建议补 3 枚**。必补项闭合前禁施工放行；闭合后可直接施工。

---

## 一、现读结论对错（设计 §一 逐条核实）

| # | 设计断言 | 现读核实 | 判定 |
|---|---|---|---|
| 1.1a | `_pre_submit_calibrate(seg, host_url, graph)`（:1785–1830）六腿统一入口，显存腿在 `_free` 之前 | :1785 def、:1806 `_calibrate_vram_or_reject(seg)`、:1810 `_free(host_url)`——顺序属实；函数体 :1785–1830 属实 | PASS |
| 1.1b | `_calibrate_vram_or_reject(seg)`（:1765–1782）签名只有 `seg`，取全卡最小 free 对照 `_d_floor_mib()`（:5964–5968，单读点 yaml `16384`）；`{}` fail closed | :1765–1782 逐行属实；:5964–5968 属实；yaml `gateway_safety_lines.yaml:109-110` value 16384 属实；`_gpu_free_mib_by_uuid` :5971–5989 属实（`nvidia-smi --query-gpu=uuid,memory.free`） | PASS |
| 1.1c | `_admission_reject`（:6003–6012）行制含 `unlock_ref:"waterline"`；`_resident_note`（:5992–6000）只读 profile 静态声明、减项记 0 | 两段逐行属实；无宿主→最后提交权重读数进入拒行属实 | PASS |
| 1.1d | RAM 腿 `_calibrate_ram_ok`（:1732–1737）`avail - footprint >= PAD` / `avail >= PAD`；`_pad_gb` :1726；`_gauges_footprint_for`（:1591–1606） | 属实。**订正（次要）**：设计 §1.1 称 PAD「`ram_floor.safe_mb` 2048 MiB·`_pad_gb` :1726」——`_pad_gb` 本体在 :1726–1729，面值经 `safety_lines.safety_lines()["ram_floor"]["safe_mb"]["value"]` 单读点，表述无误 | PASS |
| 1.2a | `_HOT = {}`（:433）＋`_hot_register(lane_name, dg, internal)`（:447–472），键 lane 名、值 `[{"name","kind","loaded_at"}]`，整表替换 | :433、:447–472 逐行属实；头注 :425–433「no consumer face reads it」属实 | PASS |
| 1.2b | 唯一三调用点全在 D 段 `_wait` 成功回收时点：`run_generic_ab` A 段 :2412、`run_generic_tsplit` D 段 :3756、h3 D 段 :3930；T/B/V/full 零登记 | grep 全文 `_hot_register` 调用点恰三处（:2412/:3756/:3930），均在 `try: _wait(...)` 之后；T :3639/B :2252/V :3961/full :4006 只调 `_weight_gauge_register` 属实 | PASS |
| 1.2c | 作废腿：`_hot_clear_by_url`（:475–481，`_FREE_OBS_HOOKS` :5704 挂接）、`h_free`（:4930–4943 全清）、lane 退役/换绑清键（:4436/:4529/:4539） | 全部行号属实；`_hot_clear_by_url` 按 `_LANES` url 反查 lane 名清键属实 | PASS |
| 1.2d | 准入闸对 `_HOT` 消费＝零（`_pre_submit_calibrate`／`_calibrate_vram_or_reject` 全文无 `_HOT` 引用） | grep 实证：`_HOT` 全文 9 处引用（:433/:471/:481/:4436/:4529/:4539/:4941-4942＋注释 :4017），准入两函数内零引用；`gateway/plugins/comfy_split/` 内除 split_gateway.py 外零引用 | PASS |
| 1.2e | 键空间不一致：`_HOT` 键 lane 名（`lane["host"]`），准入入口收 `host_url`；`_port_of` :5162 现成 | 属实。**订正（次要）**：设计 §1.2 称 `_HOT` 键是 `lane["host"]`——三调用点实参为 `(lane or {}).get("host") or "?"`（:2412/:3756/:3930），与 `lane["host"]` 等价，表述无实质偏差 | PASS |
| 1.3 | `facade_weight_gauges.json` 落 `env.work_dir()/facade_weight_gauges.json`（:1524–1525）；形制 `{footprint_gb, samples, ts_first, ts_last}`（`_gauges_shape_ok` :1528–1545）；`max(旧, 新台阶)`（:1657–1658）；样本 `_wait` 成功回收时点两读差值（`_weight_gauge_register` :1623–1682） | 全部属实；本机 `.work/` 缺位实测属实。**订正（次要）**：设计 §1.3 称「八挂点全在」——`_weight_gauge_register` 调用点实测八处（:2252/:2415/:3639/:3758/:3850/:3933/:3961/:4006），属实 | PASS |
| 1.4 | 日志定位与行号 | 见 §二（全部行号原文复核属实；两处措辞订正） | PASS（带订正） |
| 1.5a | `_weights_extract(graph)`（:598–617）宽口径 `_MODEL_SUFFIXES`（:438）＋`_internal_artifact_name`（:593–595）；`_MODEL_KIND`（:441–444）七键 | 属实；:598–617 逐行属实（list 逐元素、去重保序） | PASS |
| 1.5b | `DiffusionLoader` 不在册：七键无此键，`diffusion_name` 值（`.safetensors` 后缀）被宽口径提取、kind 缺位不猜 | `_MODEL_KIND` 七键实测属实；全插件域 grep `DiffusionLoader` 零命中属实（`diffusion_name` 在插件域亦零命中） | PASS |
| 1.5c | 载体键：`ckpt_name`（`split_rules.py:690` 注释点名）/`vae_name`（`split_graphs.py:116,119`）/`unet_name`/`clip_name` 在构图面出现；`diffusion_name` 插件构图面零引用 | `split_rules.py:690` 注释属实；`split_graphs.py:116/119` 属实。**订正（次要）**：`unet_name`/`clip_name` 在 `gateway/plugins/comfy_split/*.py` 中仅出现在 `split_rules.py:194` 注释面（要素③描述），代码面无直接引用——设计「均在构图面出现」措辞过宽；不影响结论（账本走宽口径文件名集、不逐键解析），建议订正措辞为「注释/构图面提及」 | PASS（带订正） |
| 1.5d | 八挂点提交面：A×2（`run_generic_ab` :2393、`run_generic_tsplit` 兜底走 `run_generic_ab`）、B（`_ab_leg_b` :2243）、T×2（:3609、h3 :3840）、D×2（:3733、h3 :3919）、V（:3951）、full（`run_passthrough` :3996）——全在 `_submit` 之前 | `_pre_submit_calibrate` 调用点 grep 实测八处行号全部属实（:2243/:2393/:3609/:3733/:3840/:3919/:3951/:3996）；各点均在对应 `_submit` 之前（抽查 :2243→:2244、:2393→:2399、:3609→后续、:3996→:3997）；`_submit`（:1854–1862）返 `prompt_id`、八挂点 `_weight_gauge_register`/`_hot_register` 并排点位属实 | PASS |
| — | 设计头注「现读 HEAD＝`aa9edc7`」 | 审计时 HEAD 已推进至 `1db63ed`（issues 处置链入链）；抽查锚点行号在现 HEAD 全部未漂移（§一各行号现读一致）。派单行号集（`_HOT` :433、`_hot_register` :447-472、三调用点 :2412/:3756/:3930、`_calibrate_vram_or_reject` :1765-1782、`_weights_extract` :598-617）逐一对上 | PASS |

**§一总判：PASS。** 现读结论无实质错误；3 枚次要措辞订正（PAD 读点表述、键实参形态、载体键代码面）不影响定案，列建议补。

---

## 二、1101 日志实证（`c1101-console.log`·13,190 行）

| 设计断言 | 现读原文 | 判定 |
|---|---|---|
| `start_comfyui.bat:129` tee 目标 `C:\Work\ComfyUI-cu130\c1101-console.log` | :129 `set "CGW_CONSOLE_LOG=C:\Work\ComfyUI-cu130\c1101-console.log"`、:131 tee 调用属实 | PASS |
| 停机前最后启动段 `[start] pid=76712`（:12080）→ `Starting server`（:12380）→ 段内 `prepared for dynamic VRAM loading` 共 32 行 | :12080 原文属实；:12380 `Starting server` 属实；`awk` 计数 NR 12080–12874 段内恰 32 行属实 | PASS |
| 末次装载行 `:12858` MiniMaxMusic3TEModel 8758MB（前行 :12855–12856 storage policy＋:12857 `Requested to load`） | :12858 原文属实；:12855 storage policy（text_encoders…int8_convrot.safetensors）、:12856 load device、:12857 `Requested to load MiniMaxMusic3TEModel` 属实 | PASS |
| `:12871` MiniMaxMusic3 4685MB（前行 `Requested to load MiniMaxMusic3`） | :12871 原文属实；:12870 `Requested to load MiniMaxMusic3` 属实 | PASS |
| `:12873` `Prompt executed in 55.27 seconds`；`:12874` `[exit] ComfyUI: rc=4294967295, marker released` | 两行原文逐字属实 | PASS |
| 前序序列含 MiniMaxMusic3（:12765/:12782）与 Krea2 族（:12617/:12626/:12629）；最后装载者＝MiniMaxMusic3（DiT）＋MiniMaxMusic3TEModel（TE），非 H3、非 Krea2 | 五行原文属实；段内装载序列末两行确为 :12858（TE）与 :12871（DiT）——「最后装载者」结论成立（注：段内先前有 MiniMaxH3 装载 :12404 等，但均非末次） | PASS |
| 段内 `models unloaded.` 行全为 `0 models unloaded.`（无 N>0 补卸行） | 实测：段内 8 行 `models unloaded.`，全部 `0 models unloaded.`（:12449/:12510/:12533/:12554/:12564/:12574/:12584/:12604），N>0 计数 0 属实 | PASS |
| 重拉后：`[start] pid=84552`（:12876）→ `Starting server`（:13183）→ 日志尾 13190 行止于启动横幅后；`:12875` 起 `prepared for dynamic VRAM` 计数＝0、`got prompt` 计数＝0 | :12876 原文属实；:13183 `Starting server` 属实；NR≥12875 计数：prepared 0、got prompt 0、Starting server 1 属实；文件尾 :13190 为 provider 注册行（启动横幅后）属实 | PASS |
| PID 层区分：`[start] pid=` 记 wrapper child pid，与 GPU 占用调查 python 进程 PID 70700 不同层；重拉 PID 68176 与日志 wrapper pid 84552 不同层；干净度以行计数为准、不以 pid 对号 | 日志侧区分处理正确：设计未以 wrapper pid 冒充 python PID；干净度结论以行计数（prepared/got prompt）支撑，独立成立。**审计未复核** 70700/68176 与 GPU 调查件的一致性（派单事实源 `.collab/evidence/GPU1-OCCUPANT-20261225.md` 本轮未列入审件清单·属实证前提外） | PASS（区分处理正确） |

**§二总判：PASS。** 行号、原文、计数、末次装载身份、fresh 零装载结论全部复核成立；PID 层区分处理正确，未见 wrapper pid 与 python PID 混用。

---

## 三、设计自洽与决策矩阵穷尽性

| 要点 | 核实 | 判定 |
|---|---|---|
| 账本键 `host_url` | 读点 `_pre_submit_calibrate` 已收 `host_url`（:1785）；写点三调用点已有 `dit_url` 作用域、补挂点已有 `aux_url`/`D_URL` 作用域；`_port_of`（:5162）归一现成 | PASS |
| 记录点 `_wait` 成功回收 | 与既有 `_hot_register` 三调用点（均在 `try: _wait(...)` 后）及 `_weight_gauge_register` 八挂点同点位；`_wait` 失败 raise（:1998/:2001）时 try 内写点不执行——「失败不写」机械成立；`_submit` 返回只证受理（:1854–1862）故不写在提交点，订正理由成立 | PASS |
| PID 指纹作废 | 写时 `safety_lines._pid_listening_on`（sl.py:200–237·GetExtendedTcpTable 监听 PID·实测存在）；`_gauge_sample`（:1615）已是同一调用先例属实；读时不等/缺位作废＋清键＋回落水位闸；写时 None 不写（缺指纹不建账）——双向闭合 | PASS |
| 进程内不落盘 | 与 `_HOT` 先例（:425–433 头注「Process memory only: a gateway restart zeroes it naturally」）同律；`_HOT` 扩腿不新造第二账本，作废腿继承 | PASS |
| **网关重启后账本空但宿主未重启的「首发回落水位闸」代价是否登记** | 设计 §三.1 代价登记段（:87）写死：「网关进程单独重启（宿主不重启）→ 账本复位 → 首发回落水位闸（fail-closed·安全方向），第二发即重建。写死此代价，不以落盘规避。」——**已登记** | PASS |
| 决策矩阵三格穷尽性 | 格一同权重命中（集合相等＋非空）／格二异权重命中（有账本但集合不等）／格三无账本或已作废——以「有无有效账本条目 × want 与 have 是否集合相等」二分穷尽；`want` 空集排除假命中（§三.5 写死） | PASS |
| 「提交前发 `/free`」残口 | 格一写死零 `/free`；格二写死提交前禁发 `/free`（:136 施工红线＋§六格③自测钉死）；格三无账本走现状判定式——现状 `_calibrate_vram_or_reject` 本体（:1770–1782）零 `/free` 调用（显存拒零 `/free` 动作，:1806 注释） | PASS |
| 异权重容量预判无标定时「以 d_floor 代理放行」风险定性 | **风险成立且设计已如实登记**：§四.2（:135）无标定判式 `total_mib - d_floor_mib >= 0` 恒成立即放行——实质上无标定等价于「只要卡总量 ≥ 地板即放行」，**不区分新权重实际大小**，可能放行塞不下的任务（若新权重 footprint > 卡总量，宿主装载补卸后仍装不下）。设计以「C-1 定值精神沿用（缺标定不拒）＋`capacity:"unmeasured"` 归因＋禁止回落 free 水位判」为定性，但**未量化该放行风险的边界**（如：无标定放行后宿主装载失败的后果归因面、是否应在真机格 2 追加无标定反例）。**判定：带条件通过的必补项（见 §六-2）** | 条件（必补） |
| §四.0 闸体外围改、判定式本体零改 | `_calibrate_vram_or_reject` 前段分支＋签名扩参、判定式 :1770–1782 逐字保留——结构可施工；票 §② 禁动面亦对拍 | PASS |
| §三.2 作废腿随键换位 | `_hot_clear_by_url` 改按 upstream 直清、`h_free` 全清循环零改、lane 退役三处改按 lane `url` 清——三处锚点现读属实（:475–481/:4941–4942/:4436/:4529/:4539）；`_hot_clear_by_url` 现按 `_LANES` url 反查——换键后直清形制可行 | PASS |
| §三.2 补挂清单与 `internal` 形参 | 五补挂点（B :2252、T tsplit :3639、T h3 :3850、V :3961、full :4006 邻域）均与 `_weight_gauge_register` 同 `try` 内并排；D 腿 `(empty_cache, av_cache, emb_name)`（:3930）与 A 腿 `(b_path,)`（:2412/:3756）现成形制属实；T/V/full 传 `()` 依赖 `_internal_artifact_name`（:593–595）机械排除桥件——**注意**：T/V/full 图中桥件名（如 `conditioning/facade_…`、`av_cache` 路径）是否全部命中 `facade_` 前缀或 `CACHE_DIR` 前缀排除律，设计称「桥件名一律 facade_ 前缀或 CACHE_DIR 前缀」——抽查 h3 T 图 `build_t(g, "conditioning/facade_" + tag, empty_cache, anchors)`（:3837）属实；V 图 `build_b(g, av_cache, ...)`（:3944）中 av_cache 为 CACHE_DIR 下绝对路径属实；full 图为原生图无桥件。**判定 PASS（抽查成立）**，施工席须以 `_weights_extract` 宽口径＋`internal` 形参双保险复核 | PASS |
| §三.4 禁 TTL／禁「账本永远可信」 | 写死指纹不等即作废硬律、禁止 ts 新鲜度推定——与 §三.4 一致 | PASS |
| §七 与在飞 music 窗口验证零回归论断 | 论断链：验证已手动腾卡（停 70700·重拉）→ 驻留账本在窗口内恒为空（网关进程未重启则旧条目经 PID 指纹作废）→ 落地前后准入行为均为水位闸。**核实**：PID 指纹作废机制（§三.4）确实使宿主重启后的旧条目失效；网关重启则内存复位同样无账本。**判定 PASS**，但前提是「宿主确已重启换 PID」——该前提由 §二日志段切分（:12874 exit → :12876 新 pid）与机主口径共同支撑；若宿主未重启而仅网关重启，账本复位同样回落水位闸，零回归仍成立。论断在两种情形下均成立 | PASS |

---

## 四、纠正前提复核（/free 护 RAM 非回收 VRAM·追加必查项）

| 必查项 | 设计/票表述核实 | 判定 |
|---|---|---|
| 设计/票有无把 `/free` 写成显存回收手段 | 设计 §四.2（:134）明写：网关侧 `/free` 仅置旗标、dynamic VRAM 模型旗标消费时被显式跳过卸载（`:914-918`）——「对 dynamic VRAM 模型，提交前发 `/free` 结构上无效」；§一.1 称显存拒发永不到达回收段；§四.2 称宿主装载新模型显存不足时自己卸载旧模型（`model_management.py:1011` 附近·全宿主唯一 `models unloaded.` 打印源）。**未把 `/free` 写成显存回收手段** | PASS |
| 有无写成「无效」而否定其 RAM 保护作用 | **订正项（措辞风险）**：设计 §四.2「对 dynamic VRAM 模型，提交前发 `/free` 结构上无效（19,090 MiB 驻留 Music3 DiT 时 `/free` 救不回 free 水位的原因）」——语境为**显存水位**，未否定 RAM 侧释放（宿主 `/free` 消费点 `main.py:435-447` `unload_all_models()` 释放 RAM 驻留、WS 回落实证属机主定谳事实）；§五.1 RAM 腿分立理由①明写「驻留权重在宿主进程内存里的占用已体现在 `avail` 读数里」。设计未把 `/free` 的 RAM 保护作用写成无效。**但** §四.2 该句若被施工席孤立摘引可能误读为「`/free` 无效」——建议补一句显式区分「显存无效 ≠ RAM 无效」（见 §六-3 建议补） | PASS（带措辞建议） |
| 同权重放行是否只旁路 VRAM 腿、RAM 腿原样保留 | 设计 §四.0（:124）`_pre_submit_calibrate` 四步序零改（RAM 腿先行、显存腿位置不变、复检只重判 RAM）；§四.1（:128）「RAM 腿照常先行（`_pre_submit_calibrate` 序不变——驻留只治显存腿，RAM 不足仍走 `_free`＋复检/拒发现路）」；票 §②-2 格一同述。现读 `_pre_submit_calibrate`（:1785–1830）结构：avail 读数→显存腿→RAM 判定→不足先 `_free` 复检——驻留分支落在显存腿函数前段，**不旁路整入口** | PASS |
| 异权重分支：只做容量预判＋信任宿主装载自卸；RAM 腿吃紧时保留既有 `/free` 回收流程 | §四.2 只写容量预判＋提交前禁发 `/free`；§四.0 四步序零改意味着 RAM 腿不足时 `_pre_submit_calibrate` 仍走 `_free`（:1810）＋复检——**设计 §四.2 的「提交前禁发 `/free`」未显式区分「显存语境禁」与「RAM 语境保留」**：字面读法下，异权重命中放行后若 RAM 腿吃紧，`_free` 仍由 `_pre_submit_calibrate` 的 RAM 段触发（该 `_free` 是 RAM 保护腿、与显存自卸无关）。设计 §四.2 最后一句「提交前禁发 `/free`：异权重格内任何 `_free(host_url)` 调用＝施工红线」若按字面执行，会误禁 RAM 腿的 `_free`——**与 §四.0 四步序零改（RAM 腿仍走 `_free` 复检）自相矛盾**。**判定：FAIL（需订正）**，见 §六-1 必补项 | FAIL |
| 无账本回落水位闸：保留 `free >= 16384` fail-closed 须给理由 | 设计 §四.3（:141）只写「行为逐字现状」；§三.1 代价登记只写 fail-closed「安全方向」。**未给出**「既然宿主显存调度已到位（装载补卸），为何保留水位闸而非同权重式放行」的理由（保守兜底 vs 冗余闸未定性）。按追加必查项「理由缺失判带条件通过，列必补项」——**判定：带条件通过的必补项（见 §六-4）** | 条件（必补） |
| 验收线追加格：异权重 `models unloaded. N>0` 且任务成功 | 设计 §六真机格 8（:177）＋票 §③-3 格 2（:90）：驻留 music3 后提交异权重 → 放行 `hit:"different"`、任务成功、宿主日志装载段出现 `models unloaded. N>0` 行；无 N>0 行且任务成功＝自卸未被证实、验收不通过（禁以任务成功单独判绿）——**可判定**（行计数机械可判） | PASS |
| 同权重二次提交零 `/free` 验收口径须区分 RAM 吃紧分情形 | 设计 §六真机格 7（:176）「宿主日志该任务窗内零 `/free` 消费痕迹（`models unloaded.` 行无新增·或新增行 N=0）」；票 §③-3 格 1（:89）同述「宿主日志该任务窗内无 `/free` 消费痕迹（`models unloaded.` 无新增或新增行 N=0）」。**缺陷**：以 `models unloaded.` 行数度量 `/free` 消费，但 dynamic VRAM 模型旗标消费时显式跳过卸载（:914-918）——`/free` 消费痕迹在日志侧**本就可能无行**（RAM 释放不打印 `models unloaded.`），故「零 `/free` 消费痕迹」以日志行计数判定**不可靠**；且未区分 RAM 腿吃紧时 `_pre_submit_calibrate` 合法触发的 RAM 保护 `_free`（见上 FAIL 项）。验收口径须改为：以网关侧 `_free` 调用计数（桩测）＋台账行（真机）分情形判定（RAM 充足时 `_free` 零调用；RAM 吃紧时允许 RAM 段 `_free` 但显存腿零 `_free`）。**判定：FAIL（需订正）**，见 §六-1 必补项（与异权重禁 `/free` 措辞一并订正） | FAIL |

---

## 五、票可施工性与边界

### 5.1 落点行号、数据结构、验收格完整性

| 要点 | 核实 | 判定 |
|---|---|---|
| 落点行号 | 票 §② 写域 1–6 落点（:433/:447/:475–481/:1765/:1806/:4941–4942/:4436/:4529/:4539/:5971/:6021/:2004–2008/:1854/:1979）逐一现读对上；补挂五点行号（:2252/:3639/:3850/:3961/:4006 邻域）现读对上 | PASS |
| 数据结构 | 值形制 `{names: [...], ts: int, pid: int\|None}`（票 §②-1、设计 §三.1）写死；命中判定 `set(want) == set(have)` 且 `want` 非空写死；`_hot_lookup(host_url)` 与 `_gpu_total_mib_by_uuid()` 新辅助签名写死 | PASS |
| 验收格完整性 | 桩测六格（票 §③-1）逐格断言面写死（零调用计数、台账行字段、反臂）；禁动面对拍（§③-2）；真机三格（§③-3）读数写死 | PASS（但 §③-1 格 2/格 3 与 §③-3 格 1 的 `/free` 计数口径须按 §四 FAIL 项订正） |
| 滚更自测册 | 票 §② 声明新增 `tests/selftest_resident_admission.py`（§③-1 六格）＋复跑 `selftest_pre_submit_calibration.py`（G1 八挂点计数恒 8、G5 vram reject 入口行为零改）＋`selftest_comfy_split_parity.py`。现读：`tests/selftest_pre_submit_calibration.py` 存在且 G1/G5 钉在位（:199/:274/:280/:285）；`_Inject` 注入面（:92 起）形制可复用（monkeypatch `_gpu_free_mib_by_uuid`/`_free`/`_gauges_footprint_for` 已有先例）。**注意**：G5 直调 `_calibrate_vram_or_reject` 的现行断言（:274–285）注入 free < 地板且无账本——扩签名后 G5 夹具须随动传 `host_url, graph`（票 §③-1 格 6 称「G5 直调注入 free < 地板且无账本 → 仍拒」，但未写明夹具签名随动补参；施工席须现读 G5 夹具补参，属可施工范围内的随动） | PASS（带随动提醒） |
| 桩测夹具缺口 | 票 §③-1 声明 monkeypatch `safety_lines._pid_listening_on`——`_Inject` 现行夹具未注入该函数（grep 零命中），施工席须新增注入点（`cg.safety_lines._pid_listening_on` 模块属性替换可行，形制沿 `avail_phys_gb` 先例）；`_gpu_total_mib_by_uuid` 为新函数，注入面同 `_gpu_free_mib_by_uuid` 先例。属可施工范围，非阻塞 | PASS（带提醒） |
| 验收线含追加格可判定性 | 异权重追加格（`models unloaded. N>0` 且任务成功）行计数可判（§四 PASS）；同权重格 `/free` 口径不可判（§四 FAIL） | 条件（必补） |

### 5.2 边界零触

| 断言 | 核实 | 判定 |
|---|---|---|
| RAM 腿分立零改 | 设计 §五.1＋票 §② 禁动面（`_calibrate_ram_ok`/`_calibrate_reject`/`_calibrate_ram_ledger` 零改）；现读 `_pre_submit_calibrate` 四步序零改声明与驻留分支落在显存腿函数前段一致 | PASS |
| 炸穿律/分段判据零触 | 设计 §五.2 点名 `ShapeHardFail`（`split_rules`）、`derive`/`validate_quiet` 零触；票禁动面含 `split_rules.py`/`split_graphs.py`/`cond_split.py`——落点全部在 `split_gateway.py` 一处＋`tests/`，与断言一致 | PASS |
| 桥缓存腿零触 | `_condcache_*`/`ditout_*`/`reflatent_*` 零触声明；落点未涉 | PASS |
| AB 回收腿零触 | 设计 §五.2＋票禁动面点名 `_ab_pre_b_reclaim`（:2199）零触；现读该函数为 A 段收口后 `/free`＋空 prompt 消费腿（RAM 保护语境）——本设计不替代它，声明与落点一致 | PASS |
| `safety_lines.py` 零改 | `_pid_listening_on` 现成复用（sl.py:200–237）；票禁动面含 `safety_lines.py` | PASS |
| 配置面/`docs/` 零改 | `d_floor_mib`/`ram_floor` 面值不动；格二无标定代理用现成 `d_floor_mib`（非新面值）；票三域归属零 docs 域 | PASS |
| `plugin_declaration.json` 工作树未提交改动归属 | `git status --short`：` M gateway/plugins/comfy_split/plugin_declaration.json`（144 insertions / 29 deletions·未提交）；`git log -2` 显示该文件最近入链为 `85b47d3`（REGISTRY-SYNC）与 `c2e1abd`（RENAME），当前工作树改动**不属于本设计/票**（设计/票写域未含该文件；`tests/selftest_pre_submit_calibration.py:60` 读该文件作夹具输入，改动可能影响夹具基线但与本票施工无关）。**审计未动该文件**；施工席须以施工基线现读复核夹具是否受该未提交改动影响（若影响，属夹具随动，不在本票禁动面对拍范围） | PASS（归属已核·非本票所为） |
| 票 §②-1 称 `unlock_ref` 闭集新增 `resident_stale` 归因字段 | **订正（次要）**：票头（:24）称「`unlock_ref` 新增两枚 `resident_capacity`/`resident_stale`」，但 `resident_stale` 在设计 §四.3/§四.4 中是**拒/放行行字段**（`resident_stale: {old_pid, new_pid}`），非 `unlock_ref` 值（作废回落判据仍是水位闸 `unlock_ref="waterline"`）；票 §②-6（:49）与 §2-3（:70）已正确表述为字段。票头措辞与正文不一致，施工以正文为准，建议订正票头一处措辞 | PASS（带订正） |

---

## 六、必补项（闭合前禁施工放行）

1. **`/free` 禁发措辞显式区分显存语境与 RAM 语境（FAIL 订正）**：设计 §四.2「异权重格内任何 `_free(host_url)` 调用＝施工红线」与 §四.0「四步序零改（RAM 腿不足仍走 `_free` 复检）」字面矛盾——异权重命中放行后 RAM 腿吃紧时 `_pre_submit_calibrate` 的 RAM 段 `_free`（:1810）是合法的 RAM 保护腿、与显存自卸无关。订正：§四.2 禁发范围限定为「显存腿/驻留分支前段禁发 `_free`（不代劳显存回收）」；RAM 腿 `_free`＋复检流程原样保留。同步订正：票 §②-2 格二「提交前禁发 `/free`」与 §③-1 格 2 断言——桩测断言须分情形（RAM 充足夹具下 `_free` 零调用；RAM 吃紧夹具下允许 RAM 段 `_free` 一发、显存腿零 `_free`）；真机 §六格 7／票 §③-3 格 1 的「零 `/free` 消费痕迹」验收口径须改为网关侧计数（台账/桩测计数）分情形判定，**不得以宿主日志 `models unloaded.` 行数度量 `/free` 消费**（dynamic VRAM 旗标跳过卸载时 RAM 释放不打印该行，行计数会假绿）。
2. **异权重无标定放行风险定性补量化**：§四.2 无标定判式 `total_mib - d_floor_mib >= 0` 恒成立即放行，实质不区分新权重实际大小，可能放行塞不下任务。订正：补风险边界声明（无标定放行＝以「卡总量 ≥ 地板」为唯一代理、宿主装载失败后果归因面）；真机格 2 追加无标定反例或明确挂账（无标定放行后装载失败时任务诚实失败、账本下界不写——已由 §三.3 下界律覆盖，须在验收格中点明）。
3. **水位闸保留理由补写**：§四.3 补一句定性——宿主显存调度到位（装载补卸）下，保留 `free >= 16384` fail-closed 的理由为「无账本时驻留身份未知、放行即赌宿主补卸成功与容量可预判；水位闸是无身份信息时的保守兜底（读数缺位亦 fail closed），非冗余闸」；与格一/格二「有指纹可信账本才旁路」的边界闭合。
4. **G5 夹具签名随动写进票**：§③-1 格 6 补明——`_calibrate_vram_or_reject` 扩签名后，`tests/selftest_pre_submit_calibration.py` G5 直调夹具须随动传 `host_url, graph`（无账本臂）；`_Inject` 新增 `safety_lines._pid_listening_on` 注入点。施工席遇行号漂移/调用点不闭集停手上报（设计 §八已有此律，票面补一处显式提醒即可）。

## 建议补（不阻塞施工）

1. §一.1 PAD 读点表述、§1.2 键实参形态、§1.5 载体键代码面措辞三处次要订正（见 §一表）。
2. §四.2「结构上无效」一句补显式区分「显存无效 ≠ RAM 无效」（`/free` 消费点释放 RAM 驻留），防施工席孤立摘引误读。
3. 票头（:24）`unlock_ref` 新增两枚措辞订正为「`unlock_ref` 新增一枚 `resident_capacity`；拒/放行行新增字段 `resident_stale`」。

## 审计方法与完整性声明

- 只读：全程未写代码、未改设计/票/代码文件、未发请求、未 commit/push；唯一写出为本审计报告一件（新建 `.collab/audit/` 目录）。
- 现读范围：设计与票全文（逐行）、`split_gateway.py` 全部派单锚点段（:420–617、:1524–1830、:1854–1862、:1979–2008、:2199–2255、:2398–2418、:3625–3642、:3740–3760、:3835–3853、:3905–4008、:4425–4449、:4515–4549、:4920–4954、:5155–5168、:5960–6029、:6039–6118、:1685–1719）、`safety_lines.py`（:154–175、:181–237、:300–368）、`tests/selftest_pre_submit_calibration.py`（:1–120）、`gateway_safety_lines.yaml`（:109–113）、1101 日志（:12080/:12380/:12855–12876/:13183/:13190 逐行＋段内计数脚本复核）、`git status`/`git log`/`git diff --numstat`。
- 未复核项（超出派单审件清单，如实申报）：`.collab/evidence/GPU1-OCCUPANT-20261225.md` 与 `MUSIC3-SPLIT-SCALAR-RETURN-REALRUN3-20261225.md` 的事实源内容（以派单给定的定谳口径为准）；宿主源码 `ComfyUI/comfy/model_management.py:1011`/`:914-918` 与 `ComfyUI/main.py:435-447`/`server.py:1294-1313`（机主定谳、设计直接采信，本审计未进宿主仓复读）；`plugin_declaration.json` 未提交改动的 diff 内容（只核归属与行数，未逐行审查）。
