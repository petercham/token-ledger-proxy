# QA-NODE4-TK-OPS-SETPATH-DEF — 节点4 独立验收判词（TK-OPS-SETPATH-DEF-20261219-1·registry 注入缺键具名归因·维护微档）

- 验收席位＝qa-setpath-n4（节点4 fresh 眼·独立复跑＝零抄回执）；窗＝2026-12-19；本席单实例（同席多实例核查＝零并行）
- 被验物＝commit **6dd1efb22a6f408b854df7f26439e9dfdd5a4966**（HEAD 现读＝6dd1efb）；改动三枚 blob 链上现算（`git ls-tree 6dd1efb`＋工作区 `git hash-object` 双路对拍恒等）＝`registry_face.py` ANCHOR `af8931ba…`→**`9ec632563c79265421fc520269ae5bacf584a5dc`**／`selftest_registry_consume.py` `250d1e41…`→**`d58ce17e…`**／`selftest_comfy_split_parity.py` `1b16ebf8…`→**`2aae3fa2…`**
- 票面＝`.collab/tickets/drafts/TK-OPS-SETPATH-DEF-20261219-1-setpath-named-reject.md`＝`f951ef02f076bbd587ee55c43dd8012710db2f4f`（现算＝派工令钉值字面等 ✓）；回执＝`.collab/returns/engineer/2026-12-19-SETPATHDEF-完工回执.md`＝`42983f5a9d0e3b830750342a09f2514120eeec0b`（引用不重开 ✓）
- ANCHOR＝`51f685c`（SETPATH-DEF 开票笔＝链上现读）；解释器两基座在册＝anaconda 3.11.5＋ComfyUI-cu130 3.13.11（会话缺省 python 3.13.14 缺 aiohttp＝非在册基座不入读数沿册）

## 逐格判词（G-0～G-5＋邻面＋纯度·全部本窗现跑）

**G-0 两解释器存量恒等＝PASS**
anaconda＋cu130 两跑四册恒等＝termdom **225/0**＋parity **55/0**（「P0 closed-set exact (stage=4, expect 16 files)」PASS＝恰 16 在岗＋P1 钉 `registry_face.py` 现钉面值 `9ec632563c79…`＝链上 blob 现算对等✓）＋switchctrl **23/0**＋registry_consume **52/0**（46→52 只增不减✓）；**旧册跑新码**＝ANCHOR 版夹具册（`250d1e41` 副本）对 HEAD 码现跑 **46/0** 全绿＝现格零回改复跑直证；格名差集现算＝旧格名⊆新格名（差集空）＋新增恰 R2h0-R2h6 族＝只增不减律机械核销✓。

**G-3 本体零触独立直证＝PASS**
本席两路自证：①字面切片＝两版 `git show` 后 `sed -n '315,363p'`（`get_path`/`set_path` 全段）`cmp` 恒等＋sha256 双跑 `ab03d0560ff4…` 等值（另跑函数边界段 `def get_path`→workflow 分隔线＝`883a75362744…` 恒等）＝**字节级零改**；②`git diff -U0` hunk 面＝恰三枚 `@@ -530,0 +531,12 @@`／`@@ -534 +546,2 @@`／`@@ -543 +556,8 @@`＝**全落 build_graph 注入循环邻域**（stamp 常数＋docstring 改登＋循环体）＝本体零 hunk；归因落点居消费侧＝host `build_workflow`（registry.py:917-918 `failed to inject %s at %s`）语义对位＝W-1 照登差半件闭合（docstring :531-542 改登在场）；形制差两枚（logging→`[gateway]` print 先例／逐请求 warn→`(path,key)` stamp print-once）＝票 §事实面②如实注沿宣＝语义级 parity 判据内。

**G-1 缺键夹具具名归因直证＝PASS**
本席自写独立夹具（`.scratch/SETPATHDEF/qa_g125_fixture.py`＝import registry_face 跑夹具＝零真服务零进程动作）＝垫末跳缺键 `2.inputs.text_typo`＋中间段非容器 `3.inputs.width.batch_size` 两型→归因行**恰 2 行可捕获**、逐行携键名＋路径（`'prompt'`+`2.inputs.text_typo`／`'steps'`+`3.inputs.width.batch_size`）＝两解释器恒等 11/11 绿；R2h3 在册格复跑 PASS 同证。

**G-2 现路成功注入字节对等＝PASS**
成功路夹具（三绑定＋defaults 含 bindings 外键）→新 `build_graph` 输出 vs 本席内联改前语义参照（逐键调 `rf.set_path` 返回值零读＝与 ANCHOR 本体逐语句等形）JSON sort_keys **逐字节恒等**＋成功路归因行 **0 行**（零误报）＋注入落值直证（sanity 格）；在册 R2h1/R2h2 复跑 PASS 同证。

**G-4 禁重启硬门＝PASS**
本窗第三值组现跑＝pid 四值 StartTime 与回执开工/完工两窗值**字面恒等**＝`60096`(python 2026-12-15 14:06:12)／`46504`(2026-12-18 10:56:22)／`61160`(2026-12-18 10:56:22)／`53688`(2026-12-16 03:37:48)＋端口归属恒等＝1101→60096／2001→46504／3001→61160／8787→53688（Get-NetTCPConnection 现取）；本席验收全程零重启零进程动作；生效随换码窗沿宣（第八笔随注候补入册归主理段＝禁现效外推＝现窗零收益承诺＝防御面对象为未来改键/typo）。

**G-5 归因防刷屏＝PASS**
本席夹具直证：同坏面 `(path,key)` 连续 3 次渲染→**零增行**；换新坏面 `4.inputs.seed_typo`→**另恰一行**（键控非全局静音）；补格＝同键两枚不同坏路径→恰 2 行（stamp 粒度＝(path,key) 直证）；在册 R2h5/R2h6 复跑 PASS 同证＋臂尾 `_INJECT_REJECT_STAMP.clear()` 邻臂零染在岗。

**邻面快跑（一解释器＝anaconda）＝PASS**
proxy **94/94**＋registry **6/6**＋consume_legs **17/17**＋gateway_status **18/18**＝四册零新增红。

**话术与纯度＝PASS**
`git diff --name-only 51f685c..6dd1efb`＝四件（三 glob 内三枚＋回执一枚）＝**⊆ 写域三 glob** ✓；改动面新增行调试残留族（pdb/breakpoint/TODO/FIXME/HACK）＝零命中 ✓；「结果缓存」类＝零命中 ✓；归因行面值＝`[gateway] registry face: model binding failed to inject <key> at <path> (path miss = silent skip)`＝启停族零命中（夹具 QA-F1 断言直证）；`tests/selftest_registry_consume.py:230` 存一枚 `restart` 字面＝ANCHOR 前旧格 R1b「zero restart」正向用语＝非本票 diff 面＝不计观察（如实注一行）。

## 红黄计数与结论

- **红＝0／黄＝0／缺陷＝0**；观察随登＝无新增（现窗零收益承诺＋第八笔换码窗随注＝票 §③ 沿宣非观察）
- **结论＝PASS 可签**＝节点4 独立验收通过＝**4→5 放行输入**（工程师交付签＋QA 审计签两枚签的判词输入在岗）；后续节点5/6 签不归本窗
- 回退可取可算沿票 §④＝`git revert` 载荷回退另笔＝blob 回 `af8931ba…`＋P1 钉随滚回＝字节级回承诺态（本票无开关随码）

## 席位与投递行

- 投递前对账槽行＝**不适用申明**：本判词零引用 claim 登记表（claim-commitment-governance templates/claim-register.md）实例件内主张＝如实申报（CACHEON／SENTCHECK／P5GATE 先例形制）
- 临时工作物＝`.scratch/SETPATHDEF/`（自写夹具＋旧册副本）＝判词落笔后**用毕自清**（随回执）
- 本席零 git 写、零账本、零状态机、零改施工面；夹具形制＝沿先例 import 模块跑夹具＝未拉真服务未重启任何进程（G-4 现网四进程零扰动＝窗尾复核 pid 恒等）
- 受控查证＝本窗零外部仓检索（host 对位全取自票面行号指针）；P3[未验证] 诚实申报沿席位卡

（判词体例＝逐格现跑值直陈·真源＝本窗 stdin/夹具/git 现算；G 系面值↔票 §完工判据一一对位）
