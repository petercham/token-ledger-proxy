# QA验收签-TK-MAINT-CONDCACHE-EMPTYTEXT-20261222-1 · 工程师席回流件独立验收（QA 席·沈得严·cache-guard-qa 新鲜实例）

- 日期＝2026-12-22 · 席位＝QA（独立验收·新鲜实例·未参与本票实现）· 载体＝租约段＋B5 · 本件居 `.collab/audits/`（本席写域）
- 验收对象＝`.collab/returns/engineer/RTN-TK-MAINT-CONDCACHE-EMPTYTEXT-20261222-1-v1.md`（完成型回执·现读全文 107 行）
- 票面判据权威源＝`.collab/tickets/TK-MAINT-CONDCACHE-EMPTYTEXT-20261222-1-condcache-empty-text-keys.md` §③ ①-⑥＋D-7＋G-4（现读全文 146 行）
- 基线 HEAD＝`c278bc5`（本席 `git log` 现读恒等直证·票头 ANCHOR＋回执申报吻合；`git rev-parse --short HEAD`＝c278bc5·ahead 3）
- 载荷＝工作区未提交改动：tracked 4 件（comfy_gateway.py +7／split_rules.py +14-2／parity +37-3／termdom +82-6＝`git diff --stat` 现算吻合回执申报）＋untracked 新件 2 枚（condcache_purge_tool.py／selftest_condcache_purge_tool.py·现读全文）
- 验收方式＝全程只读＋三册测试独立复跑＋七枚钉值独立现算对拍（不依赖被测册·本席自写脚本）＋HEAD 版离线重算双证＋真实运行根 dry-run 独立跑＋现网只读进程/端口/GPU 现读；零 commit、零 add、零 stash、零代码文件改动（除本签＋`.scratch/` 取证件）、零现网进程操作
- 工程师席自报读数逐条独立复跑全数吻合，零照单全收项

## 总判定

**通过·签**（L1 交付级判定；验收⑤实删步按主理人任务书口径＝候排程另窗·不计退回输入；附 2 项登记级观察 O-1/O-2）。

票面 §③ 判据：验收①②③④⑥全绿；验收⑤＝工具自测三格绿＋dry-run 面验证绿（实删步候主理人排程开关关态窗＝任务书白纸口径「dry-run 面＋工具自测三格绿即可判过」）；D-7 绿（本席验收当拍现读全恒等）；G-4 硬门绿（全程零违例）。

## 判据逐项判定（全部独立现算/亲跑·非照单）

### 验收①（空 caption 图 fp None 直证）＝ 绿

- t13 新钉 F-i（caption=""＋lyrics=""）／F-j（caption="   " 纯空白）在册（termdom diff 现读 :1085-1131 面）；termdom 册本席亲跑全绿内含两钉 PASS。
- **本席独立离线直证**（非仅信册）：现码版 `sr.cond_fingerprint(g, sr.cond_split_info(g,"9"))` 对 e0d8 模板原值图（caption=""＋lyrics=""＋seed=0）＝**None**；对纯空白 caption 图＝**None**＝第六型拒缓存直证成立。

### 验收②（正常 caption fp 照算·零误伤·语义恒等双证）＝ 绿

- **本席独立离线重算**（HEAD 版 split_rules 经 `git show` 导出 .scratch 件加载·非被测册）：
  - F-k 双键真值图：HEAD 版（改前）实算＝**f5fe53c98f83ba2a636c83a3**；现码版（改后）实算＝**f5fe53c98f83ba2a636c83a3**；改前==改后恒等 True＋24 位字面直证＋与回执申报在册基线字面逐字同值＝**零误伤恒等直证**；
  - e0d8 模板原值图：HEAD 版离线重算＝**e0d8c7215f43e47ae819ed88**＝在册毒条目面值逐字同值＝威胁实例背书复现直证（票头背书面成立）。
- t13 F-k 三断言（非 None＋24 位＋双算恒等＋改前基线字面恒等）在册全绿（termdom 亲跑内含）。
- 白纸 a 条边界本席独立直证：caption=None 型→fp 照算非 None（f237270c…）＝非字符串值不属本型；caption=list 连线型→fp 照算非 None（a7621b22…）＝S 族零扰。判定语义零扩。

### 验收③（六型 None 出口格全绿）＝ 绿

- 既有五型在册格（F-e 未知类引素材/F-f 素材缺位/F-g cond=None 族）＋第六型新格（F-i/F-j）全绿＝termdom 亲跑 233/0 内含；回执「parity 册无 F 系格·六型格在 termdom t13 面补」如实登记口径核验＝parity diff 现读确无 F 系格新增（如实申报非藏红）。

### 验收④（守卫册滚更后全绿·钉值独立对拍）＝ 绿

三册本席亲跑（双基座照回执口径）：

| 册 | 本席亲跑读数 | 回执申报 | 对账 |
|---|---|---|---|
| selftest_comfy_split_parity.py（系统 python） | **59 passed, 0 failed** | 59/0 | 吻合 |
| selftest_termdom_rename.py（anaconda python） | **233 passed, 0 failed** | 233/0 | 吻合 |
| selftest_condcache_purge_tool.py（系统 python） | **6 passed, 0 failed** | 6/0 | 吻合 |

**七枚滚值钉本席独立现算全数吻合**（`git hash-object`＋自写 sha256 脚本·不依赖被测册）：

| 钉 | 旧值 | 新值 | 独立现算 |
|---|---|---|---|
| parity PINNED split_rules.py | 2235a0ee… | 3ac7395a… | raw 态 hash-object＝3ac7395a3c11…c4170 ✓ |
| parity PINNED comfy_gateway.py | 05e966f2… | 6d2b6751… | raw 态 blob sha1＝6d2b6751c6fe…be00 ✓（norm 态＝babb1eea≠钉值·raw 命中＝册内双态并收口径在册·非违） |
| parity PINNED condcache_purge_tool.py（扩目） | — | 03d38623… | hash-object＝03d386230b53…78ea4 ✓ |
| termdom G-L6 ("sr","cond_fingerprint") | d7be1615… | 67c23eb9… | _body 形制现算＝67c23eb996d4…d91daa9 ✓ |
| termdom G-D6 同钉 | d7be1615… | 67c23eb9… | 同笔收敛同值 ✓ |
| termdom G-D6 tsplit 体钉 | 9f5d8f46… | a9941ed9… | _body3 现算＝a9941ed93b4b…c44a42 ✓ |
| termdom cfork 区段钉 | 2769a179… | 79a5c734… | 现算＝79a5c7344a89…4cf1c83 ✓ |

基线锚对拍：HEAD 版 split_rules blob＝2235a0ee…＝票面原值逐字吻合；HEAD 版 comfy_gateway norm 态 blob＝05e966f2…＝旧钉吻合（旧→新对注链闭合）。
禁动面钉恒等抽验：`_condcache_file_digest` 函数体现算＝c07037f1…770＝在册钉恒等零滚 ✓（G-L6/G-D6 其余钉零滚＝termdom 233/0 全绿内含直证）。
G-K8②/t20 读数格：termdom 亲跑内含 PASS＝回执「格面值零改判（第六型代码无三禁字面·读数仍零）」定夺复核成立。

### 验收⑤（存量 e0d8 毒条目清理·dry-run 面）＝ 绿（实删步候排程·任务书口径判过）

- **工具自测三格本席亲跑**＝6/0 全绿（G-CT1a/b dry-run 零删＋G-CT2a/b/c 实删点名删＋正常条目字节恒等＋G-CT3 零命中态）＝过。
- **本席对真实运行根独立跑 dry-run**（GATEWAY_WORK=data/comfy-split-leg·只读零删）＝exit 0；输出四行归因在册（运维约束提示＋点名清单＋`DRY-RUN 待删 fp=e0d8c7215f43e47ae819ed88`＋零删申明）＝与回执 .scratch/purge_dryrun.log 申报吻合；本席 dry-run 后现读恒等复核＝index 29 条目／e0d8 仍在册／facade_cfp_ 件 58 枚恒在＝**零删直证**。取证件＝`.scratch/TK-MAINT-CONDCACHE-EMPTYTEXT-20261222-1/qa_dryrun_verify.log`。
- 删前现势本席独立现读＝index 29 条目／e0d8 在册（bytes=81658324 ts=1797936509 keys 双件）／缓存根 59 文件／facade_cfp_ 58 枚＝与回执 §四快照逐数吻合。
- **实删步候主理排程**＝现势申报件 cond_cache.value=True（开闸态）＋网关在岗（collector_proxy pid 51952 现读在册）＝开关关态窗不满足＋本票纪律禁杀禁启＝实删窗候主理人裁（工具就绪·`GATEWAY_WORK=<真实运行根> python gateway/plugins/comfy_split/condcache_purge_tool.py --apply`）。本签按主理人任务书白纸口径判过：dry-run 面验证＋工具自测三格绿＝验收⑤判过；实删步另窗（删后快照候实删窗补登）。
- 工具行为规格对表票面 §②-4 白纸逐条核验：点名清单判据（`POISON_FP_LIST=["e0d8c7215f43e47ae819ed88"]`＝面值全等比对零模式猜删）✓／默认 dry-run 显式旗标实删 ✓／_PURGE_LOCK 同锁语义＋启动运维约束提示 ✓／CONDCACHE_ROOT 单源解析（env.work_dir()/cache/cond_cache 沿 comfy_gateway.py:2921 同款·本席 grep 对读吻合）✓／index 形制零改（tmp＋os.replace 原子写沿 _condcache_index_save 先例）✓／comfy_gateway.py 本体零触（独立工具件）✓。

### 验收⑥（禁动面零触）＝ 绿

- `git status --porcelain` tracked 改动恰 4 枚＝票面租约写域闭集内；untracked 新件恰 2 枚（condcache_purge_tool.py／selftest_condcache_purge_tool.py）＝租约 path_globs 在案；写域外零文件（untracked 余件皆他票治理面文档件·与本票零涉·KEYGATE/PLUGCARD/MUSIC3 族在册先例）。
- **comfy_gateway.py**＝diff 现读＝单 hunk :3233-3240 面＝§②-3 白纸授权归因 print 一行＋随体注五行（cfp is None 且开关开触发·`[gateway] condcache skip-fingerprint (fp=None): not-cacheable this job`＝通用族文案沿白纸收口·指纹腿返回形制零扩）；写入腿/lookup/store/索引/回收/开关/容量腿零触＝G-L6/G-D6 在册钉恒等直证（termdom 全绿内含）。
- **split_rules.py**＝diff 现读＝恰三处：新常量册 CONDCACHE_TEXT_KEYS={"caption","lyrics"}＋开集/两族分立载注／第六型检查（`if k in CONDCACHE_TEXT_KEYS and isinstance(v, str) and not v.strip(): return None`·判定顺序＝V 行 append 后＝纯函数早退语义无副作用＝票面 b 条「先于/后于 V 行皆可」射程内）／docstring ⑥行（五型→六型）；CONDCACHE_FILE_REF_CLASSES 现码 vs HEAD 本席文本对拍＝恒等 True（禁动面直证·注：该册现值含 LoadImageMask 三键＝HEAD 既出面非本票改动）；载体二全族/配方族零触＝diff 零 hunk 直证。
- 契约键/config 键/路由/config.json/docs/**/monitor/**/内核域零触＝`git diff --stat` 禁动路径清单跑零输出＋`git status` tracked 四件闭集直证。
- P0 闭集扩目一枚（condcache_purge_tool.py 入册 16→17）＝票面租约工具体裁在案（沿 keybook_tool.py 先例）＝判定结构零变非加格非弱化＝回执 §五-6 申报复核成立。

### D-7（现网零扰动·本席验收当拍独立现读）＝ 绿

- watchdog pid 恒等＝7708（.venv ledger_watchdog.py）／63864（anaconda ledger_watchdog.py）＝与回执申报吻合（Get-CimInstance 只读）。
- 五业务端口 pid 恒等（Get-NetTCPConnection 只读）＝1101→43544／2001→4308／3001→56388／8080→51952／8787→13532＝五枚全恒等。
- `nvidia-smi --query-compute-apps` 只 query 零写参＝pid 4308/56388/63152/43544＝与回执申报吻合（basalt LLM 63152＋三 ComfyUI python）。
- 本席全程零 taskkill／零杀 pid／零启 bat／零重启宿主＝G-4 硬门零违例。

### G-4（硬门）＝ 绿

全程零真网进程操作；本席 dry-run 只读零删面；实删候关态窗（§②-4 运维约束在册）。

## 观察登记（登记级 2·均非退回输入）

| # | 级别 | 内容 | 处置建议 |
|---|---|---|---|
| O-1 | 登记 | 回执 §一表格「票 ID」行笔误＝票头登记区写「ANORC=c278bc5」（应为 ANCHOR·纯文档笔误·语义无歧义·票面/签件锚 c278bc5 恒等直证） | 备查；入链 commit 时工程师席顺手订正即可（非退回输入） |
| O-2 | 登记 | 第六型判定落点＝V 行 append 之后同行族判（先 append 后 return None）＝该发早退后行集不入哈希＝对外语义零差（None 早退）；票面 b 条白纸「先于/后于该节点 V 行 append 皆可」射程内＝合规非违 | 备查即可 |

## 候裁/候排程面（沿回执 §六·零枚新增）

- 实删窗排程（验收⑤实删步）＝候主理人裁开关关态窗/网关停态窗后执行；
- 换码装载窗＝四段部署流程另票闸（本票零现网动作·重启网关窗归用户排·票面 §④ 白纸）。

## 纪律自证（QA 席）

- 本席仅新落本件（`.collab/audits/` 写域）＋取证两件（`.scratch/TK-MAINT-CONDCACHE-EMPTYTEXT-20261222-1/split_rules_head.py`／`qa_dryrun_verify.log`）；代码域/docs/票面/回流面/states.json 零触碰。
- 零 commit、零 add、零 stash、零 push；git 全程只读（status/diff/log/show/hash-object）；三册测试亲跑（双基座）；钉值/指纹/边界全数本席自写脚本独立现算（非被测册内消费）。
- 现网零操作：进程/端口/GPU 三面全只读现读（Get-CimInstance/Get-NetTCPConnection/nvidia-smi --query）；真实缓存根 dry-run 一次（工具默认态零删面·跑后恒等复核直证）。
- 判定方不生产方：发现问题只登记不修复（O-1 文档笔误登记级·零修复动作）。
- 不引用账本外状态源；所有判据挂仓内现读锚（命令＋读数在册）。
- 判词归签字席沿册：本件＝QA 独立验收结论件，状态机登记归主理 B2 state-transition.py，本席不碰 states.json。
- 机械锁绿≠验收绿纪律申报：本签判据面全为码面/测试夹具/离线重算读数证据链，无渲染结果类被验面对象＝不适用申明。
- 投递前对账槽行＝不适用申明：本件零引用 claim 登记表实例件内主张（全部主张挂仓内现读锚＋本席亲跑读数），沿 KEYGATE/PLUGCARD 签先例句式。

（QA 验收签·通过·可入链·完·commit 名义候主理人裁（前缀〔CONDCACHE-EMPTYTEXT〕）·状态机登记候主理 B2 面·实删步候排程另窗）