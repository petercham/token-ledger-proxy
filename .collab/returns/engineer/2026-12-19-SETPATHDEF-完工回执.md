# 2026-12-19 SETPATHDEF 完工回执 — TK-OPS-SETPATH-DEF-20261219-1（工程师席 eng-setpath）

- 票面＝`.collab/tickets/drafts/TK-OPS-SETPATH-DEF-20261219-1-setpath-named-reject.md`＝`f951ef02f076bbd587ee55c43dd8012710db2f4f`（113 行＝开工前现读全文在岗＝与派工令钉值 f951ef02 字面等 ✓）
- 租约写域三 glob＝`gateway/plugins/comfy_split/registry_face.py`／`tests/**`／`.collab/returns/engineer/`（票 §①）
- 开工窗＝ANCHOR 现读＝`51f685c`（SETPATH-DEF 开票笔＝`git rev-parse --short HEAD` 当轮现跑）；开工窗现网 pid 四值 60096/46504/61160/53688 在场
- 改前基线对等核＝`git hash-object registry_face.py` 开工现算＝`af8931ba2fcf43841ddd6537bcd81bc4e1509578`＝与 parity 册现钉字面等 ✓（＝票尾注 P1 钉对等核兑现）
- 承诺面＝落盘＋commit＝不 push（push 归主理）；换码窗不归本席＝落盘≠现效白纸沿票 §③；MANIFEST/CHANGELOG 不归本席（归主理收口另腿）

## 一、改动清单＋blob 前后值（git hash-object 现算）

| 文件 | 前 blob（ANCHOR 现读） | 后 blob（完工现算） | 性质 |
|---|---|---|---|
| `gateway/plugins/comfy_split/registry_face.py` | `af8931ba2fcf43841ddd6537bcd81bc4e1509578` | `9ec632563c79265421fc520269ae5bacf584a5dc` | 载荷本体＝build_graph 消费侧具名归因腿＋`_INJECT_REJECT_STAMP` print-once 一枚（set_path/get_path 本体零触＝见 §二 G-3） |
| `tests/selftest_registry_consume.py` | `250d1e413d02ac4be459872202e5471b9749cc0a` | `d58ce17e35c1b3d29e69eaf88d6d6540e4c8e9b6` | R2h 族新六格（r2h_inject_attribution 臂＝G-1/G-2/G-5 直证）＋import copy 一枚＋main 挂臂一行＝现格 R1–R11 零回改 |
| `tests/selftest_comfy_split_parity.py` | `1b16ebf86fcccb67a484f95c979c3bcc8bb86181` | `2aae3fa25783942b534648be48b35c7ffef1caff` | P1 钉 registry_face 滚值 `af8931ba…→9ec63256…`＋随修注 rev-SETPATH-DEF 节＝P0 计数 16 不变（零新文件） |
| `gateway/plugins/comfy_split/plugin_declaration.json`／`comfy_gateway.py`／`plugin_declaration.py`／`split_rules.py` 等其余 P1 钉族 | 各现钉值 | 恒等 | 零触零滚 ✓ |

载荷两形制（主理落裁按票 §⑤ 建议执行）＝①归因载体＝stdout 具名行 `[gateway] registry face: model binding failed to inject <key> at <path> …`（沿本仓 `[gateway]` print 先例 :220/:278＝host log.warning 语义对位）；②防刷屏＝`(path, key)` stamp print-once（`_REJECT_STAMP` 先例＋M-3 律＝同坏面 ≤1 行）。符号名自定＝`_INJECT_REJECT_STAMP`（守卫册行为级断言不依赖符号名）。

## 二、G 系逐格读数（完工判据 G-0～G-5）

- **G-0 存量册绿＋两解释器恒等**：termdom **225/0**＋parity **55/0**（「P0 closed-set exact (stage=4, expect 16 files)」PASS＋registry_face 新钉 `9ec63256` PASS＝P1 钉滚值兑现）＋switchctrl **23/0**＋registry_consume 新册 **52/0**（计数只增不减＝46→52 恰 +6＝R2h 新格）＝两解释器恒等：anaconda `C:/ProgramData/anaconda3/python.exe` 3.11.5＋ComfyUI-cu130 `C:/Work/ComfyUI-cu130/python/python.exe` 3.13.11（会话缺省 `python`＝3.13.14 缺 aiohttp＝非在册基座不入读数沿回执白纸）；
  - **现格零回改复跑直证**＝ANCHOR 版消费册（`250d1e41` 旧码面夹具）跑新码＝**46/0** 全绿＝R2a-f 现格零回改复跑绿；
- **G-1 缺键夹具具名归因直证格**（R2h3）：垫坏 bindings 两型＝末跳缺键 `2.inputs.text_typo`＋中间段非容器 `3.inputs.width.batch_size`（width 值 int 非 dict/list）→归因行**恰 2 行可捕获**、面值携键名＋路径（`'prompt'`+`2.inputs.text_typo`／`'steps'`+`3.inputs.width.batch_size` 逐一在场）＝PASS；**R2h4 补格**＝缺注入面图逐字节等未注入模板拷贝＝永不 raise／永不兜底／永不改写图＝PASS；
- **G-2 现路成功注入字节对等格**（R2h1/R2h2）：成功路夹具（现网五枚 bindings 形制的在册夹具＝fxt-img 三绑定＋defaults 四层）→新 `build_graph` 输出 vs 改前语义参照实现（本地内联 pre-change 循环＝逐键调 `rf.set_path` 返回值零读＝与改前本体逐语句等形）JSON sort_keys 逐字节恒等＝PASS＋成功路归因行 **0 行**（无误报归因）＝PASS；
- **G-3 host parity 臂零衰变格**：机械核验两证＝① `git diff -U0` hunk 面＝`@@ -530,0 +531,12 @@`／`@@ -534 +546,2 @@`／`@@ -543 +556,8 @@`＝**恰三 hunk 全落 build_graph 注入循环邻域**（新 stamp 常数＋docstring 一句＋循环体）；② `get_path`/`set_path` 全段（`def get_path` 起至 workflow 段分隔线止）改前后 **sha256 恒等**＝`703176f3607f…`＝字节级零改直证＝本体逐字 host parity 保持零 IO；归因落点居消费侧＝host `build_workflow` registry.py:917-918 对位＝W-1 照登（:23-24）与实码差半件闭合（docstring 同步改登「失败＝消费侧具名归因一行·stamp print-once＝注入结果面字节级零变」）；形制差两枚登判读口径内＝host logging→本仓 print 先例／host 逐请求 warn→本仓 stamp print-once（票 §事实面②如实注记沿宣）；
- **G-4 禁重启硬门沿宣**：本席零重启零进程动作＝**pid 四值 StartTime 完工前后对拍恒等**＝开工窗 `60096(python 2026/12/15 14:06:12)/46504(2026/12/18 10:56:22)/61160(2026/12/18 10:56:22)/53688(2026/12/16 03:37:48)`＝完工后同四值字面等＋端口 1101/2001/3001 LISTENING 归属 pid（60096/46504/61160）恒等（现跑现取）＝生效随换码窗（票 §③＝第八笔随注候补入册归主理段＝禁现效外推）；
- **G-5 归因防刷屏格**（R2h5/R2h6）：同坏面（同 (path,key) 两枚坏绑定）连续 3 次渲染→归因 **0 增行**（print-once ≤1 行直证）＝PASS＋换坏面（新路径 `4.inputs.seed_typo`）另归因恰 1 行＝stamp 按 (path,key) 键控非全局静音＝PASS；臂内坏面夹具随臂清面（`_INJECT_REJECT_STAMP.clear()`＝邻臂零染）。

## 三、邻面回归随登（在册族零新增红）

双解释器口径外另跑（anaconda）：proxy **94/94**＋registry **6/6**＋consume_legs **17/17**＋gateway_status **18/18**＋watch_guard_contract **22/0** 全绿＝本票载荷零染在册邻面。

## 四、写域一行（QA-GA-2 形制）

工程师提交面（`51f685c..本 commit`）：`git diff --name-only` ＝ `gateway/plugins/comfy_split/registry_face.py`／`tests/selftest_registry_consume.py`／`tests/selftest_comfy_split_parity.py`／`.collab/returns/engineer/2026-12-19-SETPATHDEF-完工回执.md`＝**恰 ⊆ §① 写域三 glob**。
链上史件零回改 ✓；账本零手写 ✓；`plugin_declaration.json`／`comfy_gateway.py`／`workflows/**`／`models.yaml`（实例侧）／`data/**`／`docs/**`／`config.json`／`.archive/**`／`CHANGELOG.md`／`MANIFEST.md` 零触 ✓；`.collab/**` 除 `returns/engineer/` 零入 ✓；仓根 `?? nul` 杂物沿清洁窗候办册零触 ✓。

## 五、投递前对账槽行＝不适用申明

本回执零引用 claim 登记表（claim-commitment-governance templates/claim-register.md）实例件内主张＝如实申报缺槽行不适用（票面 :14 投递前对账不适用申明沿宣＝CACHEON／SENTCHECK／P5GATE 先例形制）。

## 六、sentcheck 预检读数行（回执件＋改动面）

｜`C:/ProgramData/anaconda3/python.exe tests/acceptance/sentcheck.py --target .collab/returns/engineer/2026-12-19-SETPATHDEF-完工回执.md`｜**exit=0｜域=不入域**（命名面与内容形制两路皆不命中＝回执件不入闸域沿册）｜BLOCK=0 NOTE=0｜用词面命中=0｜射程面在场=是｜查重面(号段级重复=0·关键词级复现=0)＝落笔窗现跑｜改动面（.md）＝本回执一枚＝MANIFEST/CHANGELOG 不归本席（归主理收口另腿沿派工令）＝码面 .py 不入 sentcheck 扫描集（沿 SENTCHECK 册 `:146` 枚举行口径）。

## 七、随登与排空

- 现窗零收益承诺沿宣（票 §③）＝现路五枚 bindings 逐枚命中＝现无实发缺键＝防御面对象＝未来注册表改键/模板改键/typo；
- stamp 集＝进程生命周期面内存集（零状态新持＝归因行落 stdout＝SEATLIVE console 册回读面在场＝票 §事实面⑤）＝无周期裸 print（M-3 律）；
- 回退＝载荷回退另笔（git revert）＝registry_face blob 回 `af8931ba…`＋P1 钉随滚回＝字节级回承诺态（票 §④）＝不需额外动作＝随下次换码/自然重拉兑现；
- 一票一新鲜实例＝本窗单实例（同席多实例核查＝零并行＝serial-gate 面无并行多票）；回流四型＝本件＝**完成型**；
- 临时工作物＝本窗零产出＝`.scratch/` 零落位（G-3 段哈希核验为一次性 stdin 脚本＝未落盘）；受控查证＝本窗零外部仓检索（host 对位值全取自票面 §事实面②行号指针＝票内自足）。

——回执尾注：本件自哈希＝见 SendMessage 随报（`git hash-object` 现算）；票面 f951ef02 开工现读＝与派工令钉值字面等 ✓。
