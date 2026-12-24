# RTN-TK-MAINT-CONDCACHE-POISON-20261224-1 — 完工回流件（回流四型＝**部分完成**：代码侧（a）完成；清盘侧（b）未执行待排程）

- 票 ID：`TK-MAINT-CONDCACHE-POISON-20261224-1`
- 席位：工程师席 `poison-eng`（本票唯一新鲜实例）
- 基线 HEAD：`573a5c4`（施工轮实跑 `git rev-parse --short HEAD`·与派单一致）
- 裁定：C-1 清盘 `--apply` 授权·停态窗口执行；C-2 命中侧甲（名单门）——照裁施工，未重新征询。

## 一、完成面（代码侧（a）·方案甲名单门）

### 1.1 改动文件清单（写域内三件＋回流件本件）

| 文件 | 改面 |
|---|---|
| `gateway/plugins/comfy_split/split_gateway.py` | ① `:3008-3013` 新增模块级常量 `CONDCACHE_POISON_FP = frozenset({"e0d8c7215f43e47ae819ed88"})`（落位 `_COND_EMBED_PREFIX` 下方、`cond_cache_switch_face` 定义之前·沿本文件常量册形制）＋五行注释白纸（命中侧纵深防御＝清盘外第二道门·开集随票追加·与工具 `POISON_FP_LIST` 双真源同值须双笔同改）；② `cond_cache_lookup` `:3213` 入口 `if not fp: return None`（`:3217-3218`）之后增名单门三行 `:3221-3223`：`if fp in CONDCACHE_POISON_FP:` → 归因 print `[gateway] condcache lookup refused: poison fp=%s` → `return None`。锁外早退（`with _CONDCACHE_LOCK:` 之前）、不刷新 ts、不写索引。 |
| `tests/selftest_condcache_lookup_poison.py` | **新册**（§②-3 四格＋派单「名单缺位零行为变化」格，实落十断言 P-1a..P-5b，见 §1.2）。 |
| `tests/selftest_termdom_rename.py` | 随动滚更：`cond_cache_lookup` 函数体 sha256 钉 `7f744f5e…` → `29021db9ec3dbca3f8e4311638633c94047b99c0d57c49628fc54f38110830bc`，两处（G-L6 x15 钉表 + G-D6 x40 零触碰钉表），各附 rev-CONDCACHE-POISON 随修注记。 |
| `tests/selftest_comfy_split_parity.py` | 随动滚更：`split_gateway.py` P1 blob 钉 `5c572590…` → `89a358047c5b617f8be7263b04c38784e9f88069`（CRLF→LF 归一态现算值）＋随修注记。 |

### 1.2 验收格读数（施工轮实跑·解释器 `C:/ProgramData/anaconda3/python.exe`＝本仓默认 `python` 无 aiohttp，沿 termdom 先例解释器口径）

| 册 | 读数 |
|---|---|
| `tests/selftest_condcache_lookup_poison.py`（新） | **10 passed, 0 failed**。P-1 毒 fp 在索引＋两件在盘 → `None`、索引字节恒等（ts 恒 `1797820247`）、归因 print 在册；P-2 正常 fp → 照常命中返回 keys、ts 刷新（`1797820247→1798087323`）；P-3 毒 fp 不在索引 → `None`＋零写面；P-4 `CONDCACHE_POISON_FP` 集合 == 工具 `POISON_FP_LIST`（双真源对齐）；P-5 名单置空 → 毒 fp 照常命中复原现状、恢复名单 → 拒命中（门由常量驱动）。 |
| `tests/selftest_termdom_rename.py` | **233 passed, 0 failed**（滚更前红面 4 红，全部收敛于 `cond_cache_lookup` 单钉：G-L6/G-D6 + 级联 G-D/G-V4-b）。 |
| `tests/selftest_comfy_split_parity.py` | **73 passed, 0 failed**（滚更前红面仅 P1 `split_gateway.py` blob 钉）。 |
| `tests/selftest_condcache_purge_tool.py`（工具零改回归） | **6 passed, 0 failed**。 |
| `tests/selftest_hfree_vurl.py` | **17 passed, 0 failed**。 |
| `tests/selftest_pre_submit_calibration.py` | **43 passed, 0 failed**。 |
| `tests/selftest_bridgecid_gateface.py` | **不可跑（环境债·非本票）**：`ModuleNotFoundError: No module named 'comfy_gateway'`（改名半成品：旧文件名已 `git mv` 暂存、本册仍 import 旧名），与本票改面无交集，零触该册。 |

### 1.3 漂移登记

- 票面锚 `cond_cache_lookup :3095-3116` / 命中分叉 `:3199-3231` → 施工当拍现读 `cond_cache_lookup :3213`、命中分叉调用 `cond_cache_lookup(cfp)` `:3328`（校准票 +113 与 hfree 票后下移，派单已预告）；改动面行号以本回流件 §1.1 现读为准。
- 票面 §②-1 称常量落位「`cond_cache_lookup` 定义上方邻域」——实际落位 `_COND_EMBED_PREFIX`（`:3007`）下方邻域（lookup 定义前 200 行），沿本文件常量册形制（`CONDCACHE_*` 册在 `:2991-3006`），语义等价、零行为差。

### 1.4 禁动面对拍（`git diff` 施工轮实跑）

- `split_rules.py`、`condcache_purge_tool.py`、`plugin_declaration.json`、`cond_split.py`：**零 diff**。
- `split_gateway.py` diff 仅两处（常量 +6 行、lookup 早退 +3 行），`git diff -U3` 对拍在册；`cond_cache_store`、命中分叉调用面、开关值 `true` 零触。
- `gateway/ledger_watchdog.py` 一行 diff（`comfy_gateway` → `split_gateway` 注释）＝**改名半成品既有未暂存改动**（派单「勿回滚」清单内），本轮零触；`collector_proxy.py`、`plugin_bootstrap.py` 同为既有改名半成品，零触。
- 未 commit、未触现网进程、未执行 `--apply`（派单纪律）。

## 二、未闭项（单列·§②-2 清盘面）

**清盘段未执行**：`condcache_purge_tool.py --apply` 实删（`index.json` 摘 `e0d8…` 行＋具名点删 `facade_cfp_e0d8…_{pos,neg}.safetensors` 两件）待主理人排停态窗口（网关停态或 `cond_cache` 开关关态）执行。C-1 授权在册；干跑清单经主理人确认仍为硬门。名单门先行已落地（§④ 顺序白纸＝先封命中门再删件），毒指纹自本代码段入链生效起不可再被命中（ts 不再刷新）。清盘取证落 `.scratch/TK-MAINT-CONDCACHE-POISON-20261224-1/` 由执行轮另笔登记。

## 三、投递前对账登记

本回流件零引用 claim 登记表实例件（主张面全指票面在册裁定＋本轮现跑读数）＝槽行义务不适用＝如实申报。

## 四、状态

**部分完成**——代码侧（a）完成待 QA 独立验收；清盘侧（b）未闭项待主理人排程。零 commit，待主理人提交入链。
