# 完工回执：TK-MAINT-CONDCACHE-EMPTYTEXT-20261222-1

- 回执 ID：RTN-TK-MAINT-CONDCACHE-EMPTYTEXT-20261222-1-v1
- 票 ID：TK-MAINT-CONDCACHE-EMPTYTEXT-20261222-1
- 施工席位：工程师席 cache-guard-eng（本票唯一新鲜实例·票头 ANORC=c278bc5 复核通过）
- 回执落位：.collab/returns/engineer/RTN-TK-MAINT-CONDCACHE-EMPTYTEXT-20261222-1-v1.md
- 开工窗：2026-12-22；开工前置＝串行闸核对（#35 PLUGCARD 已入链收口＝c278bc5 即其 commit）＋git status 现读（在途件全为 .collab/ 文档族零代码域冲突）
- 完工 commit：**零 commit（入链候主理人裁·票面纪律）**

## 一、改动文件清单（写域内＝票面租约 path_globs 全量对表）

| # | 文件 | 改面 | 对表票面 |
|---|------|------|----------|
| 1 | gateway/plugins/comfy_split/split_rules.py | ①新常量册 CONDCACHE_TEXT_KEYS={"caption","lyrics"}（CONDCACHE_MEDIA_SUFFIXES 邻域＝票面「CONDCACHE_FILE_REF_CLASSES 邻域」落地注记于册注）＋开集注释＋两族分立声明；②cond_fingerprint closure 扫描段第六型检查一行（具名文本键∈册且值为字符串且 strip() 后为空→return None）；③docstring None 出口清单追加第六型行（五型→六型） | §②-1 三面（禁动面零触＝素材名册/摘要腿/载体二全族/配方族恒等） |
| 2 | gateway/plugins/comfy_split/comfy_gateway.py | 仅 :3234-3238 开关段加一行归因 print（cfp is None 且开关开→`[gateway] condcache skip-fingerprint (fp=None): not-cacheable this job`·沿 :2859/:2545 refuse-store 归因先例同制）＋随体注 | §②-3 白纸三条（写入腿 :3335-3350 零触；run_generic_tsplit 体钉随一行滚更＝G-D6 在册钉白纸授权） |
| 3 | gateway/plugins/comfy_split/condcache_purge_tool.py | **新件**＝存量清理工具（CONDCACHE_ROOT 解析沿 comfy_gateway.py:2921 同款＝env.work_dir()/cache/cond_cache/ 单源零第二源；点名清单 POISON_FP_LIST=["e0d8c7215f43e47ae819ed88"]＝禁模式猜删；默认 dry-run／--apply 实删；_PURGE_LOCK 同锁语义；启动提示运维约束） | §②-4（沿 keybook_tool.py 工具先例＝插件目录内独立工具件非网关运行时腿） |
| 4 | tests/selftest_comfy_split_parity.py | PINNED split_rules.py 钉滚值（2235a0ee…→3ac7395a…）＋P0 闭集扩目一枚（condcache_purge_tool.py 入册＝P0 16→17）＋comfy_gateway.py 钉滚值（05e966f2…→6d2b6751…＝归因一行随动）＋册头随登注＋STAGE 注 | §②-2（第六型直证格在 termdom t13 面补＝F-i/F-j 两枚；本册无 F 系格＝如实登记） |
| 5 | tests/selftest_termdom_rename.py | t13 三新钉 F-i（空 caption＋lyrics→None）／F-j（纯空白 caption→None）／F-k（正常 caption→fp 照算非 None＋同图双算恒等＋改前基线字面恒等）＋G-L6(:2452-2456)/G-D6(:3227-3231) ("sr","cond_fingerprint") 两枚滚值（d7be1615…→67c23eb9…＝同笔收敛）＋G-D6 tsplit 钉滚值（9f5d8f46…→a9941ed9…）＋cfork 区段钉滚值（2769a179…→79a5c734…）＋t20 G-K8② 现读定夺（格面值零改判＝第六型代码无三禁字面＝读数仍零＝在册即绿） | §②-3（键名册＝music3 现网图实证 caption/lyrics 面值在场＝裁决件 §〇-8＋证据件 V|13|caption|"" 直证＝无需停手） |
| 6 | tests/selftest_condcache_purge_tool.py | **新件**＝G-CT1..3 三格（dry-run 零删／实删点名删＋正常条目字节恒等／零命中态） | §②-4 自测规格 |

取证目录＝.scratch/TK-MAINT-CONDCACHE-EMPTYTEXT-20261222-1/（探针①-⑦＋HEAD 基线件＋滚值现算探针＋dry-run 日志）。

## 二、测试读数（三册全绿）

- `python tests/selftest_comfy_split_parity.py`：**59 passed, 0 failed**（P0 闭集 17 枚恰＋P1 全枚 blob 恒等＋P2 import 闭集＋P3 行为基线）
- `/c/ProgramData/anaconda3/python.exe tests/selftest_termdom_rename.py`：**233 passed, 0 failed**（t13 十一钉全绿＝F-a..F-h 八枚恒等零回改＋F-i/F-j/F-k 三新钉；G-L6/G-D6/tsplit/cfork 四枚滚值钉全绿；G-K8② 读数格零改判在册）
- `python tests/selftest_condcache_purge_tool.py`：**6 passed, 0 failed**（G-CT1a/b dry-run 零删＋G-CT2a/b/c 实删点名删＋正常条目恒等＋G-CT3 零命中态）

解释器口径＝termdom 册基座 anaconda（aiohttp 在岗·册头白纸）；parity/purge 册系统 python。

## 三、验收①-⑥ 逐条读数

### 验收①（空 caption 图 fp None 直证）＝过
t13 新钉 F-i（caption=""＋lyrics="" 夹具）＋F-j（caption="   " 纯空白）→ `sr.cond_fingerprint(g, c) is None` 直证＝两册复跑全绿直证。

### 验收②（正常 caption fp 照算直证·零误伤）＝过
- t13 新钉 F-k＝caption+lyrics 双键真值夹具 fp 非 None＋24 位字面＋同图双算恒等＋**改前基线字面恒等 f5fe53c98f83ba2a636c83a3**；
- 改前基线锚＝施工轮离线重算直证：HEAD 版 split_rules（git show 导出 .scratch 件）对同夹具实算＝f5fe53c98f83ba2a636c83a3（双算恒等）＝改前/改后同值＝零误伤直证；
- e0d8 模板原值图全键复现直证＝HEAD 版实算 **e0d8c7215f43e47ae819ed88**（在册毒条目同值＝证据件 §44-59 canonical 行实况逐键誊录复现）＝e166f2b459014934557096a7（caption=真值图）双证在册；
- 零新增行族＝正常图（无空文本键）V/F/S 三族行集零变（探针⑦ HEAD/现改面逐行对拍 n=12 同集）＝指纹语义恒等直证。

### 验收③（六型 None 出口格全绿）＝过
parity 册无 F 系格（如实登记＝None 出口六型格在 termdom t13 面补）＝t13 F-e/F-f/F-g 既有五型在册格＋F-i/F-j 第六型新格全绿＝两测试册复跑零红。

### 验收④（守卫册滚更后全绿）＝过
两册独立复跑全绿（59/0＋233/0）＝PINNED 钉/G-L6/G-D6/tsplit 滚值与施工后码面现值现算一致（探针现算值＝在册滚值逐枚对表）；G-K8②/t20 读数格随动定夺＝零改判（见 §五-3）。

### 验收⑤（存量 e0d8 毒条目清理）＝**部分过（实删步候主理排程）**
- 工具自测册三格全绿（dry-run 零删/实删点名删/正常条目恒等）＝过；
- **实删步现势＝e0d8 毒条目在场**（缓存根 data/comfy-split-leg/cache/cond_cache/＝GATEWAY_WORK 实际指 data/comfy-split-leg＝证据件 :65 直证；index 29 条目；e0d8 条目 bytes=81658324 ts=1797936509；条目件 2 枚各 40829162 B mtime 12-21 02:20）；
- **dry-run 已对现势缓存根运行**（GATEWAY_WORK 指真实运行根）＝点名待删 fp=e0d8c7215f43e47ae819ed88 列出＋零删（58 facade_cfp_ 件恒在）＝.scratch/purge_dryrun.log 在册；
- **实删候主理裁**＝票面 §②-4 运维约束白纸「实删经 _CONDCACHE_LOCK 同锁语义（工具独立进程·缓存开关关态窗运行）」——现势核对：申报件 `cond_cache.value=True`（**开闸态**）＋网关进程在岗（collector_proxy pid 51952 等）＝**开关关态窗不满足**；本票纪律「禁杀禁启禁重启现网进程」零触＝实删窗须候主理人排程（开关关态窗或网关停态窗）。删前 index 快照/目录 listing 直证已附（§四）。

### 验收⑥（禁动面零触）＝过
`git diff --stat`＝写域内四件（comfy_gateway.py +7／split_rules.py +14-2／parity +37-3／termdom +82-6）＋新件两件 untracked（condcache_purge_tool.py／selftest_condcache_purge_tool.py）＝写域外零文件；逐面核验：
- comfy_gateway.py＝仅 §②-3 白纸授权归因一行 print 区段（写入腿 :3335-3350/cond_cache_store/cond_cache_lookup/索引腿/回收腿/开关腿/容量腿字节恒等＝G-L6/G-D6 在册钉恒等直证）；
- split_rules.py＝仅新常量册/第六型检查/docstring ⑥行三处（CONDCACHE_FILE_REF_CLASSES/CONDCACHE_MEDIA_SUFFIXES/_condcache_file_digest/载体二全族/cond_split_info/apply_cond_t/apply_cond_d/derive/resolve_recipe/structure_signature 函数体字节零触）；
- G-L6/G-D6 其余在册钉恒等零滚（除票面白纸授权滚值三枚外全族恒等＝termdom 全册绿直证）；
- 契约键零新增零改/config 键零改/路由面零改/docs/** 零触/现网进程零触/链上史件零回改/账本零手写/C:\Work\ComfyUI-cu130\** 仓外零改。

### D-7 现网零扰动＝过（施工窗现读基线）
- watchdog pid 恒等（7708＝.venv ledger_watchdog.py／63864＝anaconda ledger_watchdog.py＝在册双进程现势）；
- 五业务端口 pid 恒等（1101→43544／2001→4308／3001→56388／8080→51952／8787→13532）；
- `nvidia-smi --query-compute-apps` 只 query 子命令零写参（读数＝4308/56388/43544 ComfyUI python＋63152 basalt LLM）；
- 全程零 taskkill／零杀 pid／零启现网 bat／零重启宿主。

### G-4 硬门＝过
全程零真网进程操作；清理工具 dry-run 步只读零删面；实删候关态窗（见验收⑤）。

## 四、存量清理实删步读数（删前快照＋listing 直证）

- 删前 index.json 快照：条目数 29；e0d8 在册＝True；e0d8 keys＝{negative: …facade_cfp_e0d8c7215f43e47ae819ed88_neg.safetensors, positive: …_pos.safetensors}；bytes=81658324；ts=1797936509；
- 目录 listing 直证：缓存根文件数 59（含 index.json）；e0d8 件数 2（facade_cfp_e0d8c7215f43e47ae819ed88_neg.safetensors／_pos.safetensors 各 40829162 B）；
- dry-run 归因读数（对真实运行根 GATEWAY_WORK=data/comfy-split-leg）：
  ```
  [condcache-purge] 运维约束：实删窗须在 cond_cache 开关关态或网关停态运行（避免与网关进程索引写竞态＝票面 §②-4 白纸）
  [condcache-purge] 点名清单 fp=['e0d8c7215f43e47ae819ed88']
  [condcache-purge] DRY-RUN 待删 fp=e0d8c7215f43e47ae819ed88
  [condcache-purge] dry-run 零删＝实删须显式旗标 --apply
  ```
- 实删步＝候主理排程（开关关态窗/网关停态窗；工具就绪＝`GATEWAY_WORK=<真实运行根> python gateway/plugins/comfy_split/condcache_purge_tool.py --apply`）；
- 删后快照/删后 listing＝实删步完成后补登（候主理排程后本席补记或 QA 验收窗现读）。

## 五、随动与定夺注记

1. **t20 G-K8② 现读定夺**＝格断言面＝cond_fingerprint/cond_cache_lookup/cond_cache_store 三体内 "LoadImage"/"embeddings"/"conditioning/" 字面读数＝0；第六型新增代码（CONDCACHE_TEXT_KEYS 判据行＋docstring ⑥行）不含三禁字面＝读数仍零＝**格面值零改判（在册即绿）**＝无需随动。
2. **键名册现读风险闭环**＝票面 §⑤ 风险 1＝t13 夹具 caption 面键名与 music3 现网图实证键（caption/lyrics）一致性＝裁决件 §〇-8＋证据件 §44-59（V|13|caption|""/V|13|lyrics|""）直证＝面值在册＝无需停手上报。
3. **F-k 夹具口径定夺**＝票面 F-k 面值「正常 caption（非空）→fp 照算」＝caption 单键语义；实测 lyrics="" 亦命中⑥（在册键空值语义＝票面 F-i 同形「caption=""＋lyrics=""」双键形制）＝F-k 夹具取 caption+lyrics 双键真值＝与改前基线 f5fe53c9 恒等直证＝零误伤语义完备（单键空值拒存＝F-i/F-j 面；双键真值照算＝F-k 面）。
4. **判定语义白纸 a 条直证**＝值非字符串（caption=None）不属本型＝探针③⑤直证（caption=None＋lyrics 真值→fp 照算 20f83416…非 None）＝零扩判。
5. **e0d8 复现口径**＝HEAD 版（改前基线）全键集离线重算＝e0d8c7215f43e47ae819ed88 与在册面值逐字同值＝威胁实例背书直证沿票面 §头（裁决件 §〇-8 同源复现）。
6. **P0 闭集扩目注记**＝新件 condcache_purge_tool.py 入 PINNED（M-E）＝P0 应到集 16→17＝票面租约 path_globs 在案（工具体裁·沿 keybook_tool.py 先例）＝判定结构零变＝非加格非弱化＝沿 REV-REGCONSUME 扩目先例形制。
7. **comfy_gateway.py P1 blob 钉滚更**＝票面 G-D6 在册钉白纸授权写面（归因一行 print）＝载荷后现值现算滚更（05e966f2→6d2b6751）＝随修口径同上＝非违钉。

## 六、候裁单列（零枚新增·两项候主理排程）

- **实删窗排程**（验收⑤实删步）＝现势开关开闸态＋网关在岗＝候主理排程开关关态窗/网关停态窗后执行（工具就绪·dry-run 已直证点名清单）；
- **换码装载窗**＝四段部署流程另票闸（本票零现网动作·重启网关窗归用户排·票面 §④ 白纸）。

## 七、残余面如实登（票面 §⑤ 沿誊）

1. 载体二 reflatent_cache 同族风险悬空（latent 域同族事故再评估·YAGNI 在册·G-4 缺口面）；
2. 上游 A 侧丢参根因另案（本票＝C 侧止损面非根因面·裁决件 §2.3-1）；
3. 键名册首刀两枚开集（后续域扩键随票）。

## 八、投递前对账槽行

本回执零引用 claim 登记表内主张（主张面全指票面在册裁定＋本仓现码现读＋施工轮实跑读数）＝槽行义务不适用＝如实申报沿 KEYGATE 票先例句式（票头登记区同款）。