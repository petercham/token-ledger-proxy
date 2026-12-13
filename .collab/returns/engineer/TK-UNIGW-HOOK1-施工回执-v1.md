# 完工回传（回流四型＝完成）TK-UNIGW-HOOK-20261213-1

- 席位＝engineer（工程席）·回流时戳＝2026-12-13（施工笔当轮）
- 票面真源＝`.collab/tickets/TK-UNIGW-HOOK-20261213-1-bzone-hooks.md`（零改票面＝如实申报）
- 租约对钉＝leases.jsonl 2026-12-13T16:02:36Z 笔·lease hash `5f36ce916354547159cfc2b824cd273ccd179ca389483c02d52c28fa13726589`·countersign `architect:8d66ac5518adf45c`·path_globs＝["gateway/","tests/**"]
- 起笔现读＝ANCHOR 现读覆写＝`c1d940b`（SEQLEG 收口登记笔＝main 现势）；`collector_proxy.py` blob `62fd3124…`／**2548 行**现钉（SEQLEG 收口后零漂＝票面开端读数 b107a2f4/2265 之后随 SEQLEG 施工笔移位＝以现读为准）；plugin_registry `212`／observability_container `110`／selftest_proxy `3261` 行同轮现钉；起笔 `git status --porcelain`＝跟踪面零脏。
- 开工 commit＝`6d8cbd4675de8925733707daee83ae1ebe8a9974`（subject 带 [TK-UNIGW-HOOK-20261213-1]＋Refs 三钉照登＝契约 blob 878c3212／DECISIONS DEC-HOST-20261213-HOOK4-ADJ 终裁 H-1 甲＋载体①＋随修注①②／countersign 族体 eb2d0c1a310a8fd4＋含后缀 8d66ac5518adf45c）＝**未 push**（主理冻结在册）
- claim 登记表零引用＝投递前对账槽行不适用＝如实申报（票 §五白纸）

## 一、写集自证（本笔 exact＝票 §写集三枚）

`git show --stat 6d8cbd4`：

```
gateway/collector_proxy.py    |  65 ++++++   (S-2 insert-only 挂点位·零删除行)
gateway/hook_registry.py      | 111 ++++++   (S-1 新建)
tests/selftest_bzone_hooks.py | 368 ++++++   (S-3 新建·T1–T7)
3 files changed, 544 insertions(+)
```

S-2 diff 十 hunk 全部为 `-X,0` 形制＝**零删除行＝insert-only 直证**（沿 GWABSORB S-3「insert-only, no rhythm line touched」先例口径）。

S-3 CHANGELOG＝**零差分空触如实登记**＝租约 path_globs 不含 CHANGELOG＝票面授权与租约面冲突取租约严面＝沿 SUBLEG/SEQLEG 先例口径（非漏写）。

## 二、逐 G 读数（票验收网格＋随修注②）

| 格 | 判据 | 读数 | 判定 |
|---|---|---|---|
| G1 | `python tests/selftest_bzone_hooks.py` exit 0 | exit 0（T1–T7＝**7/7 PASS**） | 绿 |
| G2 | `git diff --name-only c1d940b..HEAD` ⊆ S-1..S-3 | 三枚 exact | 绿 |
| G3 | 受限 diff（docs/ config.json data/ monitor/ reporting/ plugin_registry observability_container keyauth）空 | **空** | 绿 |
| G4 | selftest_proxy exit 0＋INTK-0080 组零反转销账 | **94/94 exit 0 ×2 轮**；INTK-0080 组八格（static 六锚针＋A-5 旗关三形状＋A/A-单发/B/C/C2/A-2）全 PASS 零反转＝挂点位插入不破节奏线直证 | 绿 |
| G5 | 回归五册各 exit 0 | gateway_status **18/18**＋meter_exit **G1–G6 GREEN**＋monitor **81/81**＋plugin_registry **24/24**＋observability_container **21/21** 各 exit 0 | 绿 |
| G5补 | 沿册不回退 | watch_guard **22/22**＋env_profile **17/17**＋keys_pull **11/11**＋seq_leg **8/8**＋daily_report **15/15**＋registry **6/6** 各 exit 0 | 绿 |
| G6 | 仓根受版本文件数 | **10**（随修注②效力面值＝非票面正文 11） | 绿 |
| G7 | 红线机检读数＝S-3 T5 空违规集 | 空违规集（动态 import 字样 `__import__`/`importlib` 两文件零出现；hook_registry import 根 ⊆ stdlib；零主链/禁入 import） | 绿 |
| G8 | 挂点闭集恒等＝S-3 T6 绿 | 绿：HOOK_IDS 码面四枚 ↔ collector_proxy 问讯字面 ast 提取＝两面等集＋插位计数钉（absorb_plan×2／absorb_rewrite×1／absorb_synth_message×1／engine_live_provider×1＝五腿四号＝票 §②S-2 exact） | 绿 |

## 三、S-1 关键形制落点（对票 §终裁＋随修注逐款）

1. H-1 甲四枚照登＝`HOOK_IDS = frozenset({"absorb_plan","absorb_rewrite","absorb_synth_message","engine_live_provider"})`（码面＝唯一真源＝T6 漂移钉在岗）。
2. 注册原语＝闭集形状查（只查挂点号在场不查语义＝K-6 两立律镜像）；出集 drop＋一行归因 `[hook-registry] register ... outside HOOK_IDS closed set -> dropped` 永不 raise；`get_hook` 缺位返回 None；`clear_hooks()` 测试复位腿在岗。
3. **随修注① 写死落点**＝hook_registry docstring 白纸＋collector_proxy `_hook_query` 腿注释白纸＋S-3 T1 falsy 在场即终值格（False/0/""/{}/[] 五格断言）＋T4 假值快照终值格（provider 返回 {}＝终值写 TTL 缓存）＝问讯形制零 `or` 回退（ast 可核＝五腿判缺一律 `is not None`）。
4. 载体①白纸＝S-1 docstring「注册原语只接受内核族显式调用＝本票无声明式申报载体」；source 字段只作归因不作准入判定（准入＝import 拓扑）。
5. import 面＝stdlib（plugin_registry 面内允许≠必 import＝本票零申报读面）；永不 import 主链件/插件代码＝红线在册。
6. 词表纯度＝S-3 T7＝hook_registry 字符串常量集扫域词表（沿 REG G7 引擎名族扫描先例＝英文词表面）＝零命中。

## 四、S-2 挂点位 diff hunk 摘录（四号五腿）

```
@@ -101,0 +102,28 @@  _auth_ok_decide 后＝import hook_registry as _hook_registry
                 ＋ _hook_query(hook_id, args) 问讯腿（缺位零开销＝异常吞一行归因→内核默认）
@@ -762,0 +791,9 @@   _engine_live_snapshot 缓存判定后、adapters 分派前＝挂点位④
                 live_hook is not None → 写 _engine_live_cache=(now,live_hook) → return
@@ -1845,0 +1883,7 @@  调用点①responses 面＝absorb_plan 问讯在 _overflow_plan( 前
@@ -1847,0 +1892,2 @@   （plan_hook is not None → plan＝plan_hook）
@@ -2015,0 +2062,5 @@  调用点②chat-first-400 面＝absorb_plan 问讯在 _overflow_plan( 前
@@ -2016,0 +2068,2 @@   （plan_hook 覆写）
@@ -2017,0 +2071 @@    absorb_rewrite 问讯在 _fit_rewrite( 前（两枚各自缺位各自回落）
@@ -2018,0 +2073,2 @@   （rewrite_hook is not None → new_obj,from_val＝rewrite_hook）
@@ -2099,0 +2156,7 @@  调用点③anthropic 面＝absorb_synth_message 问讯在 _anthropic_overflow( 前
@@ -2100,0 +2164,2 @@   （synth_hook is not None → obj["error"]["message"]＝synth_hook）
```

- 零触碰自证＝十 hunk 全居：别名绑定段后插件区（:102）／引擎观察快照位（:791）／GWABSORB 三调用点插位（:1883/:2062/:2156）；usage 三型解析区／Gate 族／`_gateway_status_payload`／鉴权族与 401 报文／`/ledger-metering` 接线与 envelope 装配／Recorder 族／`GATEWAY_VERSION` 行 hunk 位零覆盖。
- `GATEWAY_VERSION` **不 bump**（＝rev17w 保持＝甲枝挂点缺位零行为变＝票 §随拍登记在册缺省值成立）。

## 五、S-3 守卫册形制（免真机 in-process）

- 沿 selftest_seq_leg 先例＝`import collector_proxy` 直调夹具＝零端口零代理实例；GWABSORB＝纯函数级三形状（FIT/ROOM/GARBAGE 句＝INTK-0080 钉句数值自跑重写＝不 import selftest_proxy＝票 §②S-3 T1 白纸）；引擎观察＝本机一次性 http.server 假引擎（/metrics JSON lineage＝basalt 默认 adapter）跑毕关停；临时件＝仓根 `.scratch/TK-UNIGW-HOOK-20261213-1/guard/` 跑毕自清。
- T4 热路径钉＝provider 命中臂 TTL 断言：第一问讯 provider 一击＋`_engine_live_cache` 写入 provider 快照；第二问讯 provider 计数不增（夹具计数断言）。
- T5 红线钉＋T6 漂移钉＋T7 词表钉均 ast 形制（真源＝票 §②S-3 逐条）。

## 六、如实登记段（例外与形制偏差）

1. **CHANGELOG 零差分空触**＝租约面不含＝沿 SUBLEG/SEQLEG 先例（第一节已注）。
2. **commit subject 前笔混入字面 at 字符**＝首次提交（c7e70b9）因 bash here-string 形制缺陷致 subject 首尾各带一个 at 符＝违「subject 禁 at 字符」纪律＝本席以 `git commit --amend -F <file>` 修正（当票未 push 自笔修正＝树对象零改＝hash c7e70b9→6d8cbd4）＝amend 缘由已在 subject 尾白纸登记。如实登记于此。
3. **hook_registry.py 注释面含中文「插件」字样**＝红线自述文本（「永不 import 插件代码」类同 plugin_registry docstring 先例）＝T7/G7 扫描面按英文域词表判（沿 REG `ENGINE_FAMILY_RE` 先例口径）＝违规集按 import 根与调用点名判＝空违规集读数不变。
4. **新面行尾 LF**＝hook_registry/selftest_bzone_hooks 两枚新件＝LF 形制（沿 plugin_registry/observability_container/selftest_seq_leg 最新先例＝git i/lf 在册）；collector_proxy 保持全 CRLF 零混行（2613 CRLF／LF-only 0 现钉）。
5. 证伪条件读数＝G3 空／G4 全绿／G5 全绿／G7 空违规集／G8 等集＝证伪条件全部未触发。
