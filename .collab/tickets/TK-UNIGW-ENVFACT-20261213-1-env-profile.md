# TK-UNIGW-ENVFACT-20261213-1 开发票（开发·内核票三）：环境事实档案＝OS 读数原语入内核＋档案形制＋键名册白纸（只出事实零策略）

- Status: **正式**（QA 票前复核黄0放行→四候裁主理直裁 DEC-HOST-20261213-KERNEL4-ADJ→黄四枚随修注落票→主理转正 2026-12-13·沿先例）；不落代码＝票面先行。
- 票型＝开发（九类取一·施工票通道）
- 起草席位＝architect（修票权＝架构）
- 开端读数：ANCHOR＝`480a131`（起笔当轮现读；施工笔起笔另现读覆写）
- 前置票＝无硬前置（与 REG/OBS 零写集交集为本票成立条件＝见 §④ 撞面登记）；开工候排刀闸点名
- 编号自查＝tickets 桶＋tickets/drafts＋ledger＋全 `.collab/` grep "TK-UNIGW-ENVFACT" 当轮现读零命中＝票号可用
- countersign 呈报值＝族体 `sha256("TK-UNIGW-ENVFACT-20261213")[:16]`＝**`d8cd41a3dbfcc7fa`**；含顺位后缀现算 `sha256("TK-UNIGW-ENVFACT-20261213-1")[:16]`＝`b229291927bba771`
- 候裁点＝一枚＝**终裁在册**见 §六（裁乙＝原语腿抽入内核＋monitor 改 import·主理裁定随黄线放行落笔）
- 候处置完成条件＝无此类登记
- 止痛归因声明＝不适用
- 回执收口并笔＝候裁落定后随回执尾段
- 放行登记落位＝票面尾段 append
- 三问可答字段＝豁免申报一行＝机制本体真源＝DECISIONS ENVPROF 三节＋架构书 §一 内核五件⑤（已裁面），本票＝实装笔
- 三域归属＝仓机制层
- 威胁实例背书＝推演标＋禁入排程重档＝档案面若混入策略/建议值＝网关执行运维决策＝死循环红线入口（真源＝ENVPROF-SPLIT 收束口径「网关管事实不管优化」在册＋架构书 §七 红线「禁调 LLM 做运维决策」同族）；零实发，如实标注
- 产品闸状态＝判定件指向＝`docs/unigw-architecture.md`（blob `185b1fc3…`／48 行）§一 内核五件⑤＋§六；DECISIONS `DEC-HOST-20261213-ENVPROF-ZONE`／`-GAP`／`-SPLIT`（blob `b30284a5…`／388 行 :260-286）
- 产品符合性确认＝零用户可见行为变化（观察页读数腿搬家前后字节对等＝申报一行）
- 前端三闸输入声明＝不适用（零前端改动·申报一行）

## 〇之一、现码审计前置段（先审计现码再定新件边界·当轮现读＝本票边界真源）

任务单白纸「本机既有监视器 monitor/ 与 reporting/ 现码有读数腿可复用取证＝先审计现码再定新件边界（别重复造）」＝审计读数落票面：

| # | 现码读数腿（blob 现钉） | 现读锚 | 事实性判定 | 归位判定 |
|---|---|---|---|---|
| E1 | `monitor/monitor_ext.py` RAM/swap 读数 | `Sampler._sample` :441-450（`psutil.virtual_memory()`→`ram{used,total}`／`swap_memory()`→`swap{used,total}`） | 纯 OS 读数＝事实 | **可用量原语**入内核（F-8 三分割既裁：OS 读数原语＝内核） |
| E2 | 同件 GPU 全量读数 | `GPU_QUERY` 18 字段 :66-73＋`parse_gpu_csv` :236-289（`uuid` 稳定身份白纸＋`mem_total_mib`/`mem_used_mib`）＋`gpu_sample` :289 | 全量＋用量＋uuid 指纹＝事实 | **全量档案＋指纹**入内核（ENVPROF-ZONE :265 字面「GPU uuid 集·RAM 总量·版本」在册·登记级顺改随修注①；uuid 律＝:246-247 白纸「index 非身份」滚用） |
| E3 | 同件盘清单 | `disk_inventory` :368-397（bus/media/model/size/drives 一次映射）＋`MEDIA_BY_CODE` :365（HDD/SSD 分类） | 快慢介质分类＝事实 | **快慢 SSD/HDD 档案**入内核 |
| E4 | 同件 CPU 静态型号 | `cpu_name` :174-198 | 事实（无则空串不猜） | 入内核 |
| E5 | 同件展示装配（历史环/卡片/前端） | `Sampler.snapshot` :421／`answer` :632／`GPU_HIST_LEN` :78 | 观察面装配＝非事实原语 | **留 monitor 原位**（归 OBS 票容器射程，本票不动） |
| E6 | `reporting/daily_report.py`（323 行） | 全文 import 现读 :12-17＝纯 stdlib（glob/json/os/statistics/sys/datetime），**零硬件读数腿** | 消费面非读数面 | **不归位**＝如实登记「reporting 无可复用读数腿」（任务单假说核验为否） |

**边界判词（据上表）**＝复用取证＝新内核件**只装配不重造**：E1-E4 四腿现成在即，本票新增＝①档案形制（键名册＋指纹＋漂移降格律）②装配腿（把 E1-E4 读数按档案键名册落形制）；原语腿搬家＝**候裁①已裁乙＝原语腿自 monitor_ext 抽入内核＋monitor 改 import**（见 §六 终裁在册）。

## 〇、四字段自包含

### ① 目标

一句话终态＝环境事实档案内核两枚（`gateway/env_probe.py` 读数原语小件＋`gateway/env_profile.py` 档案装配＝只出事实）＋`data-defs/env-profile-keys.md` 键名册白纸（供契约 `env_profile_deps` 指针引用）＋`tests/` 守卫一枚——**零策略、零建议值、零推导**（ENVPROF 四件两属：策略册/优化 skill＝插件自持不入仓内核）；全量册与可用量册**同层原语不同消费禁并册**（ENVPROF-ZONE 注记在册）。

### ② 规格

**写集闭集（exact 枚举·禁通配扩面）：**

```
gateway/env_probe.py                    ← S-1 新建：OS 读数原语小件（候裁①定落位）
gateway/env_profile.py                  ← S-2 新建：档案装配＋形制校验（事实面）
data-defs/env-profile-keys.md           ← S-3 新建：档案键名册白纸
tests/selftest_env_profile.py           ← S-4 新建：档案机检守卫册
monitor/monitor_ext.py                  ← S-5 条件枚转正必写枚：候裁①已裁乙＝改 import 腿（三行级）
```

**S-1 读数原语小件**（纯 stdlib＋psutil 可选（缺位＝None 语义沿 monitor_ext :47-50 先例）；禁 import `collector_proxy`/`keyauth`/`ledger_watchdog`/`plugin_registry`）：四原语＝`read_ram()`／`read_gpus()`（uuid 身份律照 E2 白纸）／`read_disks()`（media 分类照 E3）／`read_cpu_name()`；每原语＝一次性或短窗读数＋失败返 `None`（不猜不填默认值，沿 `cpu_name` 失败空串律与状态报文「absent → null (no infer)」律 :660-661（引用旁补：`collector_proxy.py` blob 钉 `b107a2f4…`／2265 行）。

**S-2 档案装配**（事实面·两册分立）：
1. 全量册 `full_profile()`＝CPU 型号／GPU 卡列表（uuid/name/mem_total/驱动模型）／RAM 总量／盘清单（bus/media/size/挂载字母）＝注册期档案语义（ENVPROF-ZONE 在册口径）；
2. 可用量册 `avail_profile()`＝RAM 可用／GPU mem_used 派生可用／盘 IO 速率瞬时值＝运行时门语义（F-8 三分割既裁）；
3. **两册禁并册钉**＝两个独立产出函数＋两独立键根（键名册 S-3 分立两节），码面禁出现合并产出；
4. 指纹＋漂移降格律（沿 F-4 同源＝ENVPROF-ZONE :266 白纸「指纹漂移降格律吸收时随模块带入」）＝档案携机器指纹段（GPU uuid 集＋RAM 总量＋CPU 型号），比对不符＝**降格入 drifts 段、档案照常产出、永不阻塞任何面**；
5. **零策略硬钉**＝码面禁出现策略/建议语义：禁 `suggest`/`recommend`/`advise`/`limit`/`tier`/`weight`/`highvram`/`headroom`/`surge`/`max_inflight` 字样与任何阈值判定（S-4 T3 机检钉）；产物＝读数 JSON，无判定字段。

**S-3 键名册白纸**＝`data-defs/env-profile-keys.md`＝档案键名册（分两节＝全量册节＋可用量册节）＝契约 §一 `env_profile_deps: ["档案键名引用"]` 的**被引用名册真源**（契约侧零改＝契约 §五 字段增删必经票未触发＝本票只落名册不动契约）；名册只列键名/单位/语义/缺省（缺省＝读数失败＝键缺席不猜），零策略列。

**S-4 守卫**（免真机）：
- T1 两册分立在场＝`full_profile()`/`avail_profile()` 均可调＋两册键根零交集＋各自键名与 S-3 名册逐枚对读（漂移即红＝三处一体：S-2 码面＋S-3 名册＋S-4 守卫）；
- T2 零策略钉＝ast 扫 S-1/S-2 字符串常量与函数名集 ⊆ 事实词表（读数键名）闭集，禁含点名策略字样集；
- T3 指纹漂移降格不阻塞＝夹具改 RAM 总量读数 → `drifts` 段非空＋档案其余键照常产出＋零 raise；
- T4 读数失败不猜＝psutil 缺位/探针失败夹具 → 键缺席（禁出现填零/填默认）；
- T5 档案键名册在场钉＝S-3 存在＋契约 `env_profile_deps` 字样 grep 契约≥1＋名册内「全量」「可用量」两节标题 grep 各≥1。
- 运行读数＝`python tests/selftest_env_profile.py` 退出 0。

**S-5 条件枚转正（候裁①已裁乙枝生效）**＝`monitor_ext.py` 的 E1-E4 四条读数腿改为 import `gateway/env_probe.py` 同名原语（行为字节对等＝`tests/selftest_monitor.py` 不回归为闸）；S-5 转正为写集必写枚（甲/丙枝删除条款随枝驳回失效）。

**禁动面（零触碰清单）**：`gateway/collector_proxy.py`／`gateway/keyauth.py`·`ledger_watchdog.py`·`switch_proxy.py`·`paths.py`·`plugin_registry.py`·`observability_container.py`（OBS 产物若已落＝只消费不回改）／`monitor/**` 除 S-5（乙枝已裁＝转正必写枚）外全件／`reporting/**`（审计判词 E6＝零涉）／`config.json`·`data/**`·`logs/**`／`.collab/designs/**`·`DECISIONS.md`／`docs/**`（含契约书＝本票零改契约）／A 契约面零触碰＝回归硬钉（G4）；CHANGELOG/MANIFEST 零触（无用户可见行为变＝无 bump 义务）。

### ③ 验收标准（全机械可判）

- G1 `python tests/selftest_env_profile.py` 退出 0（T1–T5 全绿）；
- G2 `git diff --name-only <ANCHOR>..HEAD` 输出 ⊆ 写集（采枝后 exact 枚举）；
- G3 `git diff --name-only <ANCHOR>..HEAD -- gateway/collector_proxy.py docs/ config.json data/ reporting/` 输出**空**；
- G4 回归沿册：`python tests/selftest_monitor.py`、`tests/selftest_proxy.py`、`tests/selftest_gateway_status.py`、`tests/selftest_meter_exit.py` 各退出 0；
- G5 `git ls-files | grep -v / | grep -v '^config.json.example$' | sort | wc -l` ＝ **10**；
- G6 零策略机检读数＝S-4 T2 违规集为空；
- G7 禁并册读数＝S-4 T1 两册键根交集为空；
- G8 `python -c "import ast;t=ast.parse(open('gateway/collector_proxy.py',encoding='utf-8').read());print(sum(1 for n in ast.walk(t) if isinstance(n,(ast.Import,ast.ImportFrom))))"` 对 ANCHOR 恒等。

**灰度判据（票内声明字段）**＝G1–G8 免真机全绿＝施工收口；乙枝已裁＝追加条沿册生效＝`/ext.json` 读数腿搬家前后同夹具读数 JSON 对等（S-5 字节对等格）＝无换窗需求（新件无消费腿在场＝注册依据档案待插件申报后才被消费）。

**证伪条件（票级）**＝G3/G8 非空/非恒等＝越界＝回退修票；G6/G7 非空＝两属律/禁并册律击穿＝收口门回退；G4 任一红＝回归＝缺陷票回流。

### ④ 边界约束

- 票间关系＝本票零消费腿＝档案被消费＝插件申报 `env_profile_deps`（契约 §一）＋OBS 容器渲染系统环境读数（架构书 §一 ④「内核提供系统环境基础读数」）——两处消费均不在本票写集＝**消费另票**。
- **撞面登记（机械可判）**＝S-5 条件枚与 `TK-UNIGW-OBS-20261213-1` 写集在 `monitor/monitor_ext.py` 交集＝**串行序＝OBS 先行、ENVFACT 后接**（沿架构书 §六 票链序「注册地基→观察容器→环境事实档案」）；两票租约交集闸＝leases.jsonl 在途对读机械拦（沿 WATCH 票随修注①Y2 口径）。
- 探测编译腿不入本票＝外部工具形（架构书 §一 体外两件②＋ENVPROF-SPLIT 半采纳枝在册）；本票只出内核事实面。
- 同源与引用纪律＝键名册单真源＝S-3；S-2 码面/S-4 守卫随动＝三处一体；契约零改。
- 回执与 commit 纪律＝转正 commit subject 带 `[TK-UNIGW-ENVFACT-20261213-1]`＋Refs 三钉（ENVPROF 三节名 · 架构 blob · countersign 对钉行）。

## 五、租约＋countersign（呈报字段）

- seat=engineer；path_globs＝`gateway/env_probe.py`·`gateway/env_profile.py`·`data-defs/env-profile-keys.md`·`tests/**`·`monitor/monitor_ext.py`（乙枝已裁＝S-5 转正，该枚必列入写集呈报）；
- deny_globs＝`gateway/collector_proxy.py`·`gateway/keyauth.py`·`gateway/ledger_watchdog.py`·`config.json`·`data/**`·`logs/**`·`reporting/**`·`monitor/monitor.js`·`monitor/monitor.html`·`docs/**`·`CHANGELOG.md`·`MANIFEST.md`·`.collab/designs/**`·`.collab/decisions/**`；
- countersign 呈报＝`d8cd41a3dbfcc7fa`（族体）／`b229291927bba771`（含后缀照登）；租约候架构签注后实例化；
- 架构席本票笔写域＝`.collab/tickets/` 票面一枚＝零越界。
- claim 登记表零引用＝投递前对账槽行不适用＝如实申报。

## 六、终裁在册（原候裁一枚·主理已裁·随黄线放行落笔）

1. **读数原语归位方式**（本席取证＝E1-E4 四腿现成在 monitor 包内）＝**终裁＝乙**：原语腿自 `monitor_ext.py` 抽入 `gateway/env_probe.py`＋monitor 改 import（F-8 三分割字面执行）；甲枝＝新件持自有薄原语（**重复实现＝漂移源**）／丙枝＝只出形制另立薄票（**＝YAGNI**）——两枝驳回登记。乙枝生效连带＝S-5 条件枚转正为写集必写枚（见 §② S-5 行）；串行序 OBS→ENVFACT 沿票面 §④ 撞面登记不变。

**不挂候裁面（点名勿呈）**＝环境事实面归内核／优化归插件／编译腿外部化（ENVPROF-SPLIT 用户口径＋本席推荐枝已在册）；全量与可用量禁并册（ENVPROF-ZONE 注记在册）；策略册不入内核（两属律在册）。

（票体完）
