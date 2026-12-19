# 节点4 独立验收判词 · TK-OPS-DITOUTON-20261219-1（DITOUT 载体三开闸＝declaration 换值随滚·微档·G-T0~T4）

- 席位＝QA 验收席 qa-ditouton-n4（独立窗·fresh 单实例＝不背书施工席回执读数＝逐格独立复跑／独立现读／独立现算；本席票前无参与＝零自判链）
- 验收对象＝载荷笔 `8f0b1d2`（开票随冻 `99e1312`＝ANCHOR 链上＝票体 v1；完工回执 `.collab/returns/engineer/2026-12-19-DITOUTON-完工回执.md` 只作对照，不采信其自判读数）
- 判据真源＝票面 §完工判据 G-T0~G-T4＋§②-1 cap 随票核代码面现读＋§②-2 只增不减律＋§③ 生效面白纸＋§① 写域三 glob＋分工单十二格
- 测试解释器＝`C:/ProgramData/anaconda3/python.exe`（3.11.5）＋`C:/Work/ComfyUI-cu130/python/python.exe`（3.13.11）双解释器对值复跑（未用 workbuddy binaries python shim＝无 aiohttp 已知陷阱沿册）
- 本判词＝QA 节点4 结论面；节点5 签字集／节点6 full-rollout 另笔归各签字席；本席零 git add／零 commit／零 push／零改施工面（走账归主理）；写域＝`.collab/audits/` 一枚＋`.scratch/QA-DITOUTON-N4/`（gitignored 读数留档）；代码／docs／票面／账本／config／data 零触
- 投递前对账槽行＝本票链上无 claim-commitment-governance claim 登记表实例件（票面 §⑤ 白纸＝本票零引用该表＝槽行义务不适用）＝按席位义务如实登记随件不静默投递（沿 REFWIRE／CONDCACHE／REFLATENT／DITOUT／VISQUERY 先例句式）

## 〇、输入面核对（前置）

- 工作区＝HEAD `8f0b1d2`（＝载荷笔本身）tracked 零脏（`git status --porcelain`＝`?? nul`＋`?? .collab/audits/QA-EXT-HOSTROOTCAUSE-...md`＝两枚未跟踪＝非本票载荷＝零触）；四件工作树 LF 归一态＝链上 blob 恒等（见格2 直证）。
- 载荷笔 `git show --stat 8f0b1d2`＝恰四文件＝`plugin_declaration.json`／`tests/selftest_comfy_split_parity.py`／`tests/selftest_termdom_rename.py`／回执一枚＝与回执申报恒等 ✓。
- 租约 `54dfcf18…`（leases.jsonl seq 尾段现读在册＝seat_id=engineer 臂）glob 面 ⊇ 票 §① 三 glob（含 `gateway/`／`tests/**`／`.collab/returns/engineer/`）＝B2 按 seat-permissions 实例化的席位权限面（宽于票内声明意图三 glob＝沿册＝见观察 O-1）；本载荷实写恰落票内更窄三 glob＝零扩目（格9）。
- 状态机链（ledger.jsonl seq 253/254/255 现读）＝本票经 `微档直通（节点2/3 微档零签集）` 1→2→3→4 迁移在岗＝与微档判定一致；seq 251/252＝先两次 `audit_transition_rejected`（当前态=1 与请求离开态=2/3 不符＝状态机防跳档拒签＝非违例＝见观察 O-2）。
- 开票随冻笔 `99e1312`（自哈希 3ca5a4d0 沿 CACHEON 体例）＝票体 v1 零修订记录在册＝判据真源稳定。

## 一、十二格逐格读数表（全部本席独立复跑／独立现读／独立现算）

| 格 | 判据 | QA 独立读数 | 判定 |
|---|---|---|---|
| **1 G-T0 换值面值三面** | 现读 declaration＝`ditout_cache.value=true`／`ditout_cache_cap.value=0`／`git show 8f0b1d2 -- <该文件>` diff 恰一行 value 字面 | 本席现读工作树 declaration :127-132＝`ditout_cache.value=true`／`ditout_cache_cap.value=0`（两载体 CACHEON 开闸态 `cond_cache:true`／`reflatent_cache:true` 在岗）；`git show 8f0b1d2 -- plugin_declaration.json`＝**恰一行 `-"value": false` / `+"value": true`**（ditout_cache 节内，diff blob `98a243f→da5f2ba`）；`git show --stat`＝该文件 `2 +-`＝1 insertion 1 deletion＝cap 节及其余全节字节级零动直证 ✓ | **PASS** |
| **2 G-T1 三方恒等** | 链上 blob sha1＝工作树 LF 归一现算＝parity P1 新钉＝三方恒等（预期 da5f2bab） | 本席三方独立现算＝①**链上 blob sha1**（`git ls-files -s`）＝`da5f2bab387647de169c06ab9e95a4aed31c09e5`；②**工作树 LF 归一现算**（python zlib/sha1 含 `blob N\0` git 对象头口径）＝LF 态 `da5f2bab…`／raw CRLF 态（`git hash-object --no-filters`）＝`030893a8dee249c3d7c186378c38c1c4e7caf7e6`（＝票面双态预测 `da5f2bab`/`030893a8` 均恰中）；③**parity P1 新钉**（现读 :233）＝`("da5f2bab…", "M-D")`＝三值恒等 ✓。诚实注：本席首次 naive `sha1(内容无头)`＝`268dd20f`＝内容 sha 非 git 对象 id＝加 git blob 框架头后对齐 `da5f2bab`＝口径差非差异＝见观察 O-3 | **PASS** |
| **3 G-T2 cap 语义在册** | 票面 §②-1 附注常量册面值对 comfy_gateway 现读抽查（四常量＋ditout_effective_cap 派生式）＝票面所引行号与码面吻合 | 本席现读 comfy_gateway（载荷零触此码＝对现文件读）＝常量册 :2487-2491＝`DITOUT_TTL_S=259200`（72h）／`DITOUT_MAX_ENTRIES=64`／`DITOUT_MAX_TOTAL_B=8589934592`（8 GiB）／`DITOUT_SAFETY_PAD_B=4294967296`（4 GiB）四枚面值与票面 §②-1 逐字吻合；`ditout_effective_cap()` :2617-2628＝`cap>0` 用配置／`cap=0` 派生 `max(0, min(free−PAD, MAX_TOTAL))`＝票面派生式吻合；`ditout_cap_face()` :2556 非负整数闸（0 合法＝自动派生态）；store 前置检查 :2730-2752＝`free < need+PAD`→sweep→复读→仍不足→拒存一行具名归因 `ditout refuse-store`＝票面所引行号与码面全吻合 ✓ | **PASS** |
| **4 G-T3 守卫册绿·termdom** | termdom 两解释器 ≥200 只增不减（预期 223/0） | 本席现跑 anaconda 3.11.5＋cu130 3.13.11＝**223 passed / 0 failed exit0 ×2 恒等**（＝VISQUERY 收口 221＋本票 flip-back 两枚＝223＝只增不减兑现；点名臂 `49 named present + zero red` 在场绿＝见格7） | **PASS** |
| **5 G-T3 守卫册绿·parity** | parity 55/0（P0 恰 16·P1 da5f2bab 绿）×2 | 本席现跑双解释器＝**55 passed / 0 failed ×2**；`P0 closed-set exact (stage=4, expect 16 files) missing=- extra=-`＝P0 恰 16 枚；P1 blob pin 族 16 枚全绿＝`plugin_declaration.json → da5f2bab` 新钉绿＋其余 15 枚旧钉（comfy_gateway `c8409144`／split_rules `6a297574`／plugin_declaration.py `686cfd18`／registry_face `af8931ba`…）读数不变 ✓ | **PASS** |
| **6 G-T3 守卫册绿·switchctrl** | switchctrl 23/0 复跑（控制面热读面零扰动）×2 | 本席现跑双解释器＝**23 passed / 0 failed ×2**＝开闸换值对控制面热读面零扰动直证 | **PASS** |
| **7 flip-back 两枚形制核验** | termdom 码面现读 GD-c2 flip-back（ab-path）＋GD5 flip-back（tsplit-path）＝夹具垫 False→字节级回现路＋ditout 缓存根/索引零触断言在场；点名臂新格入册且旧格名零回改 | 本席现读 termdom diff＋跑点名：①**GD-c2 flip-back False (ab-path)**＝`cg.ditout_switch_face = lambda: False` 夹具垫→A 图 `json.dumps` 排序恒等回现路＋`not os.listdir(cg.DITOUT_ROOT)`＋`not os.path.isfile(cg._DITOUT_INDEX_FILE)`（缓存根/索引双零触断言在场）；②**GD5 flip-back False (tsplit-path)**＝垫 False→legs 恰 T/D/B＋-T/-D 提交计数在位＋D 图字节恒等现路＋同双零触断言；两枚跑读数 **PASS ×2**（夹具垫 False→字节级回现路＋ditout 根/索引零触＝沿 CACHEON K-c/GL-c 案型）；点名臂 `named` 表旧 48→新 49＝新格 `"GD5 flip-back"` 入册、旧格名零回改（`GD-c0/GD-c1/GD-c2` 三格名前缀保持＝改判只换格文不换格名＝点名臂零回改直证） | **PASS** |
| **8 只增不减律＋零触动清单抽查** | 旧格名/格文抽核（GD-a/GD-b/GD5-1/2/3/GD7/GD8-f/f2/D 系＝对 99e1312 版逐枚 diff 零触或在册改动域内）；G-D6 哈希钉零回改 | 本席取 `git show 99e1312:` 旧册对 diff（8 hunk 全落 t14/t18/t22/t23/t26）：rec 级改动＝仅 GD-c0/c1/c2 三格 factory→open-gate 改判（＝§②-2 在册域）＋GD-c2 flip-back/GD5 flip-back 两枚新增＝**零其他 rec 触动**；GD-a1/GD-b/GD5-1/2/3/GD7-a/GD8-f/f2/DS-2/D 系抽跑全 PASS＝零触动格逐枚绿（t14/t18 加 `dt_prev` 单点回切隔离＝夹具层守卫非断言改动）；**G-D6 哈希钉零回改**＝40-hex sha256 钉集（x40 zero-touch＋x10 ditout legs＋tsplit/cond 子钉）old/new 集差皆空＝`G-D6 zero-touch pins all identical x40`／`G-D6 ditout … x10` 跑读数绿 ✓ | **PASS** |
| **9 代码域零触＋写域闭集** | `git show --stat 8f0b1d2`＝恰四文件；comfy_gateway.py／split_rules.py／plugin_declaration.py 零触；写域 ⊆ 租约 glob | 本席现算＝`git show --stat 8f0b1d2`＝恰四文件（回执＋declaration＋parity＋termdom）；`git show --stat -- comfy_gateway.py split_rules.py plugin_declaration.py`＝**空**＝三码域零触坐实；载荷四件 ⊆ 票 §① 三 glob（declaration＝`gateway/plugins/comfy_split/plugin_declaration.json` 单文件／termdom+parity＝`tests/**`／回执＝`.collab/returns/engineer/`）⊆ 租约 glob＝零扩目 ✓ | **PASS** |
| **10 pid 四值恒等（禁重启硬门）** | 现读 8080 网关 pid＋comfy 三腿 LISTENING pid＝与回执读数对拍恒等 | 本席现读 `netstat -ano`＝8080 LISTENING **pid 45900**／1101 **60096**／2001 **46504**／3001 **61160**；`Get-Process -Id 45900`＝StartTime **2026/12/18 20:38:19** 在场存活＝四值与回执申报恒等＝禁重启硬门过关；开闸对现网零现效链证＝网关装载 12/18 20:38:19 ＜ ditout 机制体入场笔 `74d17f1`（`git log` 现读 2026-12-19 03:34:15）＝旧码无 ditout 消费臂＝无害空转（票 §③ 直证沿册）✓ | **PASS** |
| **11 话术红线 G-T4** | 回执＋票面登记面 grep 三词（省重编 VAE／必然免／结果缓存）零正面表述 | 本席独立 grep 两文件＝回执 **0 命中**（回执 §六 措辞＝「保温」「命中返回上次产出物」口径＝零三词正面表述）；票面 **仅 1 处命中**＝§③ G-T4 判据定义句自指（三词列举＝红线定义本体＝非正面表述＝沿 DITOUT/VISQUERY 先例不构成违例）；命中率零承诺＋GPU 非严格位级确定白纸在册 ✓ | **PASS** |
| **12 输入面/写域复验＋状态机链** | 工作区零脏＋租约 glob 覆盖＋状态机微档直通迁移＋push 面对账 | 工作树 tracked 零脏（仅两枚未跟踪杂物）；租约 `54dfcf18` glob ⊇ 票三 glob（实写落更窄面＝零扩目＝见 O-1）；状态机 1→2→3→4 微档直通迁移在岗（先两次 reject 防跳档＝非违例＝见 O-2）；push 面＝reflog `origin/main` 已「update by push」滚至 `8f0b1d2`（＝载荷入远端）＝归因不可链上定＝见 O-4；回执 §五续建说明（前席中断承半制成件）与 diff 面自洽（parity P1 前席未滚＝本席核 P1 现钉 da5f2bab 已落 ✓） | **PASS** |

## 二、重点审查面结论（不只看绿）

1. **换值＝字节级最小改动闭环**：declaration diff 恰一行 value 字面＋cap 节及其余全节零动（blob `98a243f→da5f2ba` 单点）；三方恒等 `da5f2bab` 预测恰中（链上＝工作树 LF 归一现算＝parity 新钉三面对齐）＝G-T0/G-T1 双坐实＝开闸＝单点开关换值语义无超发。
2. **cap=0 自动派生态语义成立且不撑盘**：四常量册面值＋`ditout_effective_cap` 派生式＋store 前置拒存降级行＝票面 §②-1 所引行号与码面逐值吻合＝cap 保持 0 走 `max(0, min(盘可用−4GiB, 8GiB))`＋64 枚条目界独立常量＝完工不新增 cap 面值＝常量册零触＝G-T2 兑现。
3. **开闸对现网零现效（装载腿面白纸）**：pid 45900 StartTime 早于 ditout 机制体入场笔 74d17f1＝现载旧码无消费臂＝换值无害空转（预期态非缺陷）；三方恒等＝链上/工作树/守卫册三面对齐＝装载腿真读改判随换码后复验＝本票零触换码窗（换码窗归四段部署独立票闸沿册）。
4. **只增不减律最强直证**：rec 级改动面 diff 隔离＝仅三格改判（GD-c0/c1/c2 factory→open-gate＝§②-2 在册）＋两枚 flip-back 新增＝其余旧格名/格文逐枚零触；点名臂 48→49＝新格入册、旧格名（含改判三格前缀）零回改；G-D6 sha256 钉集（40＋10＋子钉）跨锚零回改＝代码域零触的双形制直证。
5. **flip-back 两枚回切自证闭环**：ab-path＋tsplit-path 各夹具垫 `ditout_switch_face→False`→A/T/D/B 图字节级回现路＋ditout 缓存根与索引双零触断言＝单点回切＝字节级回 G-D4 出厂承诺态自证＝可逆回滚（§④回退判据）的守卫面兑现。

## 三、观察项登记（不构成验收红＝不判缺陷＝归主理裁是否随收口处置）

- **O-1（租约 glob 宽于票内声明三 glob）**：`54dfcf18` 租约以 seat-permissions engineer 臂实例化（含 `gateway/`／`monitor/`／`MANIFEST.md` 等全开发面）宽于票 §① 意图三 glob＝B2 实例化形制沿册＝本载荷实写恰落票内更窄三 glob＝零扩目＝登记防后续误读「租约面＝票写域面」；
- **O-2（状态机两次 reject 后微档直通）**：seq 251/252 `audit_transition_rejected`（请求离开态与当前态=1 不符＝状态机防跳档拒签）后 seq 253/254/255 微档直通 1→2→3→4＝迁移正确＝拒签为状态机自我保护非违例＝登记供主理核对；
- **O-3（git 对象 id 须含 `blob N\0` 框架头）**：naive `sha1(内容无头)`＝`268dd20f` 非对象 id，加 git blob 框架头后三方对齐 `da5f2bab`＝口径差非差异＝登记防后续引用者误判「sha 对不上」；
- **O-4（push 面链上张力）**：reflog `origin/main` 已「update by push」滚至 `8f0b1d2`（载荷入远端）＝当日各笔均有紧随 push 模式＝形态符合主理逐笔走账 push、归因不可链上定＝沿 VISQUERY O-2 口径登记供主理核对（若为施工席自 push 则触「push 归主理冻」白纸＝需主理裁；若为主理 push 则零违例）；
- **O-5（仓根 `nul` 游离件持续在场）**：0 字节未跟踪＝DITOUT 节点4 O-4／VISQUERY O-3 在册候清洁窗＝本票零触＝沿登不擅删；
- **O-6（回执续建承半制成件）**：回执 §五白纸前席 eng-ditouton 中断、eng-ditouton-b 承接补齐 GD5 flip-back＋点名臂入册＋parity P1 滚钉＝本席核 diff 面自洽（GD5 flip-back 一枚确在＝P1 确滚 da5f2bab＝前席写面承接零改动）＝续建如实登载非缺陷＝登记。

## 四、缺陷开出

**0 枚**（红 0／黄 0）。观察六枚均观察级（零验收格红＋零任务面风险＋沿已登记口径），是否并薄票随收口归主理裁；本席不擅开缺陷票占串行闸。

## 五、结论与 QA 审计签判定

**节点4 独立验收＝通过**。十二格全绿＝缺陷 0；逐格读数＝本席独立复跑／独立现读／独立现算（不采信回执自判）。主判点 G-T1 读数一行＝**declaration 换值三方恒等 `da5f2bab`（链上 blob＝工作树 LF 归一现算＝parity P1 新钉三面对齐）＋票面构造性预测恰中＋raw CRLF 双态 `030893a8` 并收**（G-T0 diff 恰一行 value 字面）。只增不减律＝rec 级改动仅三格改判＋两枚 flip-back 新增、G-D6 哈希钉跨锚零回改＝代码域零触双形制直证。守卫册双解释器恒等＝termdom 223/0＋parity 55/0（P0 恰 16）＋switchctrl 23/0。pid 四值恒等＝禁重启硬门过关＋开闸对现网零现效链证在册。

**QA 审计签判定行**＝TK-OPS-DITOUTON-20261219-1 节点4 验收结论＝**可签（通过·无条件）**；后续＝节点5 签字集／节点6 full-rollout 另笔归各签字席＝本席不自写自判之外零越权；换码上线＝四段部署流程沿册＝独立票闸；本判词链入归主理收口笔。

（判词完·qa-ditouton-n4·2026-12-19）
