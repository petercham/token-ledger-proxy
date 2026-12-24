# QA验收签-TK-MAINT-CONDCACHE-POISON-20261224-1 · 代码侧（a）独立验收

- 日期＝2026-12-24 · 席位＝QA（独立验收·新鲜实例 `poison-qa`·未参与本票实现）· 载体＝租约段＋B5 · 本件居 `.collab/audits/`（本席写域）
- 验收对象＝`.collab/returns/engineer/RTN-TK-MAINT-CONDCACHE-POISON-20261224-1-v1.md`（回流类型＝**部分完成**：代码侧完成、清盘侧未执行；现读全文 53 行）
- 票面判据权威源＝`.collab/tickets/TK-MAINT-CONDCACHE-POISON-20261224-1-condcache-poison-index-guard-and-purge.md` §②-1（方案甲·C-2 裁定·代码段真源）＋§②-3＋§③（现读全文 127 行）
- 基线 HEAD＝`267c87d`（实跑 `git rev-parse --short HEAD` 吻合派单；回流件申报基线 `573a5c4`＝其上一前驱，差一回滚提交与本票改面无交集，行号以实跑为准）
- 验收方式＝全程只读＋六册独立复跑＋`git diff -U0` 逐 hunk 对拍＋两枚钉独立现算＋清盘段现势只读核；零 commit、零杀零启零重启现网进程、除本签外零文件改动
- 解释器口径＝`C:/ProgramData/anaconda3/python.exe`（默认 python 无 aiohttp，沿回流件声明口径；conda aiohttp 在岗直证）

## 总判定

**代码侧（a）＝通过·签**（§③-1/§③-2/§③-3 夹具证/§③-4/§③-6 逐项绿；两枚钉独立现算全中；六册读数与回流件自报逐条吻合，零照单全收项）。

**清盘侧（b）＝未闭项登记·未执行**（§②-2 / §③-5）：现势只读直证毒条目 `e0d8c7215f43e47ae819ed88` 仍在 `data/comfy-split-leg/cache/cond_cache/index.json`（grep 命中 1 行）＋两件 `facade_cfp_e0d8…_{pos,neg}.safetensors` 各 40,829,162 B 仍在盘（mtime 2026-12-21 02:20）。按派单边界：**单列未闭项，不得判红、不得判绿**——`--apply` 待主理人排停态窗口（网关停态或 `cond_cache` 开关关态），dry-run 清单经主理人确认仍为硬门。§④ 顺序白纸已满足（名单门先行、清盘后行）：名单门入链生效后毒 fp 不再被命中、ts 不再刷新。

`tests/selftest_bridgecid_gateface.py` 不可跑＝**环境债登记·非本票红项**：实跑复现 `ModuleNotFoundError: No module named 'comfy_gateway'`（:78 旧名 import·改名半成品未暂存），与本票改面零交集。

## 判据逐项判定（现算·逐处定位贴行）

### §③-1 名单门静态直证 ＝ 绿

- `git diff -U0 -- gateway/plugins/comfy_split/split_gateway.py` 实跑＝仅两处新增、零删除：
  - 常量块 `@@ -3007,0 +3008,6 @@`（`:3008-3013`）：五行注释白纸＋`CONDCACHE_POISON_FP = frozenset({"e0d8c7215f43e47ae819ed88"})` 一枚（只点名毒 fp 一枚·字面全等 `in` frozenset·无模式/前缀猜判）。注释在册「面值与工具 `condcache_purge_tool.py` `POISON_FP_LIST` 同值——双真源须双笔同改，禁单改其一」。
  - 名单门 `@@ -3214,0 +3221,3 @@`（`:3221-3223`）：`if fp in CONDCACHE_POISON_FP:` → 归因 print `[gateway] condcache lookup refused: poison fp=%s` → `return None`。落位现读 `cond_cache_lookup`（`:3213`）`if not fp: return None`（`:3219-3220`）之后、`with _CONDCACHE_LOCK:`（`:3224`）**之前**＝锁外早退直证；锁内索引读／键集点验／ts 刷新（`:3224-3237`）一字未动＝其余逻辑字节恒等（diff 零删除行坐实）。
- 常量落位与回流件申报一致（`_COND_EMBED_PREFIX` 下方、`cond_cache_switch_face` 定义之前），票面「`cond_cache_lookup` 定义上方邻域」漂移已由回流件 §1.3 如实登记，语义等价零行为差。

### §③-2 名单门夹具全绿 ＝ 绿（独立复跑 10/0）

`tests/selftest_condcache_lookup_poison.py` 实跑（conda python）：**RESULT: 10 passed, 0 failed**，逐格读数与回流件 §1.2 吻合：

| 格 | 独立复跑读数 |
|---|---|
| P-1a 毒 fp 在索引＋两件在盘 → None | `got=None` ✓ |
| P-1b 索引字节恒等（ts 未刷新·零写面） | `ts=1797820247`（夹具旧值恒等）✓ |
| P-1c 归因 print 在册 | `stdout='[gateway] condcache lookup refused: poison fp=e0d8c7215f43e47ae819ed88'` ✓ |
| P-2a 正常 fp → 照常命中返回 keys | `got==normal_keys` ✓ |
| P-2b 正常 fp ts 刷新 | `ts=1797820247→1798087524` ✓ |
| P-2c 正常 fp 无归因 print | `stdout=''` ✓ |
| P-3 毒 fp 不在索引 → None＋零写面 | `got=None` 且 index 字节恒等 ✓ |
| P-4 双真源对齐 | `gw=['e0d8…'] tool=['e0d8…']` 且为 frozenset ✓ |
| P-5a 名单置空 → 毒 fp 照常命中（现状复原） | `got==poison_keys` 且 ts 刷新 ✓ |
| P-5b 恢复名单 → 拒命中 | `got=None` ✓ |

五格判据全覆盖（毒命中拒＋零副作用、正常命中零误伤、缺位同出、双真源对齐、门由常量驱动）。

### §③-3 空 caption 图不可命中保温件·夹具证 ＝ 绿（真机/清盘证归未闭项）

- 夹具证：P-1/P-3 实跑直证 `cond_cache_lookup("e0d8c7215f43e47ae819ed88")` 返回 `None`（§③-3 夹具证项达成）。
- 真机/夹具双证之第二证（a）第六型回归直证归 §③-4 册级复跑（termdom F 系格绿）；第二证（b）清盘后 index 无 e0d8 行＋两件缺位＝**清盘侧未闭项**（见总判定），本签不以机械绿凑签。

### §③-4 第六型回归零误伤 ＝ 绿

- `tests/selftest_termdom_rename.py` 实跑：**233 passed, 0 failed**（exit 0）。
- `split_rules.py` `git diff` 零行（`git diff --stat` 全量清单中无该文件·禁动面对拍见 §③-6）＝第六型/`CONDCACHE_TEXT_KEYS`/`cond_fingerprint` 字节零触坐实。

### §③-6 禁动面对拍 ＝ 绿

`git diff --stat` 工作区六件逐枚对拍：

- `gateway/plugins/comfy_split/split_gateway.py` ＋9 行（常量 6＋名单门 3·零删除）＝本票唯一生产代码写面 ✓
- `tests/selftest_condcache_lookup_poison.py`（新增·未跟踪）＋`tests/selftest_termdom_rename.py`（两处钉滚更＋随修注记）＋`tests/selftest_comfy_split_parity.py`（一枚钉滚更＋随修注记）＝写域内 ✓
- `gateway/ledger_watchdog.py` / `gateway/collector_proxy.py` / `gateway/plugin_bootstrap.py` 三件各一行＝改名半成品既有未暂存改动（注释 `comfy_gateway→split_gateway` 两处、`import comfy_gateway→split_gateway` 一处），本票零触（U0 对拍坐实），与派单「勿回滚」清单一致 ✓
- `split_rules.py`、`condcache_purge_tool.py`、`plugin_declaration.json`、`cond_split.py`：**零 diff** ✓（禁动四件逐枚核实）

两枚随动钉独立现算（非照单全收）：

- **parity P1 blob 钉**：现算 `git blob sha1`（`sha1("blob <len>\0"+内容)`）——raw 态 `c6659dbf…`（工作面 CRLF 态，`git hash-object --no-filters` 实跑同值）、**CRLF→LF 归一态 `89a358047c5b617f8be7263b04c38784e9f88069` ＝ 钉值全中**；HEAD 旧 blob 实跑 `5c572590e1ffeef242894ffa3c75046467ee66c2` ＝ 滚更前钉值复原。双态并收口径与册内 P1 判定一致（`h_raw == pin or h_norm == pin`）。`tests/selftest_comfy_split_parity.py` 实跑：**73 passed, 0 failed**。
- **termdom `cond_cache_lookup` 函数体 sha256 钉**：按册内 `_body`（G-L6，跳注释行）与 `_body3`（G-D6）两种口径独立现算——工作面两口径均得 `29021db9ec3dbca3f8e4311638633c94047b99c0d57c49628fc54f38110830bc` ＝ 钉值全中；HEAD 版现算得 `7f744f5e…` ＝ 滚更前钉值复原。两处滚更（G-L6 :2475、G-D6 :3250）同值同注、一次改判一钉零二次滚。

### 回归册独立复跑 ＝ 绿

| 册 | 读数 |
|---|---|
| `tests/selftest_condcache_purge_tool.py`（工具零改回归） | **6 passed, 0 failed** |
| `tests/selftest_hfree_vurl.py` | **17 passed, 0 failed** |
| `tests/selftest_pre_submit_calibration.py` | **43 passed, 0 failed** |
| `tests/selftest_bridgecid_gateface.py` | 不可跑（环境债·`No module named 'comfy_gateway'`·改名半成品·非本票红项） |

回流件自报读数与独立复跑逐条吻合（10/0、233/0、73/0、6/0、17/0、43/0、bridgecid 不可跑）。

## 未闭项登记（单列·§②-2 清盘面·不得判红/绿）

- `--apply` 实删未执行：`index.json` e0d8 行仍在（grep 命中 1）＋两件 `facade_cfp_e0d8c7215f43e47ae819ed88_{pos,neg}.safetensors` 各 40,829,162 B 仍在盘（mtime 2026-12-21 02:20·QA 只读 `ls` 直证）。C-1 授权在册（票尾 append）；执行待主理人排停态窗口（网关停态或 `cond_cache` 开关关态），dry-run 清单经主理人确认是硬门；取证落 `.scratch/TK-MAINT-CONDCACHE-POISON-20261224-1/` 由执行轮另笔登记。
- 清盘段验收（票 §③-5：dry-run 仅列 e0d8 一枚、`--apply` rc=0、条目数减 1、两件缺位、其余条目逐条恒等、`LOCK_ADVISORY` 窗口合规证据）在执行后由 QA 另签。
- 工程师回流件状态「部分完成」与 QA 本签「代码侧通过、清盘侧未闭」一致；零 commit 状态如实登记（待主理人提交入链）。

## 投递前对账登记

本验收签零引用 claim 登记表实例件（判据面全指票面在册裁定＋本轮独立现跑读数）＝槽行义务不适用＝如实申报。
