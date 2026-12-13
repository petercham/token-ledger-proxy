# 完工回传（回流四型＝完成）TK-UNIGW-ENVFACT-20261213-1

- 席位＝engineer（工程席）·回流时戳＝2026-12-13（施工笔当轮）
- 票面真源＝`.collab/tickets/TK-UNIGW-ENVFACT-20261213-1-env-profile.md`（零改票面＝如实申报）
- 租约对钉＝leases.jsonl 2026-12-13T11:46:23Z 笔·ticket hash `8f520a1044f9c693…`·countersign `architect:b229291927bba771`
- 起笔现读＝leases.jsonl 尾＋seat-permissions 现势＋ANCHOR 现读覆写＝`682bbfb`（OBS 施工笔＝前置闸在场沿票 §④ 串行序 OBS→ENVFACT）
- 开工 commit＝`54b70a79ebc600c7dfb4808fd2d5e13a86372e25`（subject 带 [TK-UNIGW-ENVFACT-20261213-1]＋Refs 三钉照登＝契约 blob 878c3212／DECISIONS KERNEL4-ADJ 节 ENVFACT① 终裁乙／countersign b229291927bba771＋族体 d8cd41a3dbfcc7fa）＝**未 push**（主理冻结在册）

## 一、写集自证（本笔 exact＝票 §② 写集闭集五枚）

`git show --stat HEAD`：

```
data-defs/env-profile-keys.md   |  34 +   (S-3 新建)
gateway/env_probe.py            | 334 +   (S-1 新建)
gateway/env_profile.py          | 160 +   (S-2 新建)
monitor/monitor_ext.py          | 247 ±-- (S-5 必写枚·改 import 腿·净删 192)
tests/selftest_env_profile.py   | 235 +   (S-4 新建)
5 files changed, 818 insertions(+), 192 deletions(-)
```

G2 补充读数如实登记＝`git diff --name-only 682bbfb..HEAD` 另含 `.collab/audits/收口登记-TK-UNIGW-OBS…`＋`tickets/drafts/TK-UNIGW-HOOK/SEQLEG` 三枚＝**他席账本笔落仓（非本席产出）**＝本笔面五枚 exact ⊆ 写集。

## 二、逐 G 读数（票 §③）

| 格 | 判据 | 读数 | 判定 |
|---|---|---|---|
| G1 | `python tests/selftest_env_profile.py` 退出 0 | exit 0（T1–T5 全绿＝17/17 PASS·含随册建议腿 T6） | 绿 |
| G2 | 本笔 diff ⊆ 写集 | 五枚 exact（他席三枚另注如上） | 绿 |
| G3 | diff `-- collector_proxy.py docs/ config.json data/ reporting/` | 空 | 绿 |
| G4 | monitor/proxy/gateway_status/meter_exit 各退出 0 | 81/81·94/94·18/18·GREEN G1-G6 各 exit 0；**补跑在册六册余三枚不回退**＝watch_guard 22/22·plugin_registry 24/24·observability_container 21/21 | 绿·不回退 |
| G5 | 仓根白名单计数 | 10 | 绿 |
| G6 | 零策略机检（S-4 T2 违规集） | 空（ast 扫 S-1/S-2 字符串常量∪定义名／调用名族禁点名十字族 suggest/recommend/advise/limit/tier/weight/highvram/headroom/surge/max_inflight＝violations=[]） | 绿 |
| G7 | 两册键根交集 | ∅（FULL_KEYS∩AVAIL_KEYS=[]＝码面零合并产出） | 绿 |
| G8 | collector_proxy import 节点数对 ANCHOR 恒等 | 20＝20；blob `b107a2f4433088e6…` 起笔终读对钉恒等（2265 行） | 绿·A 契约零触碰 |

**灰度判据（乙枝追加条＝S-5 字节对等格）**＝`git show 682bbfb:monitor/monitor_ext.py` 旧 blob vs 现码同夹具对拍（对拍工具落 `.scratch/TK-UNIGW-ENVFACT-20261213-1/`＝完工已清理）：`parse_gpu_csv`×4 夹具（含 N-A/短行/逗号卡名/缺 uuid 退 name）＋`parse_dmon_txrx`＋`cpu_name`＋`/ext.json` 同夹具读数 JSON 对等＝**含 gpu 行键序 verbatim**＝exit 0＝无换窗需求（新件零消费腿在场＝消费另票沿票 §④）。

## 三、终裁乙执行登记（S-5＝monitor 改 import）

- E1-E4 四腿实现抽入 `gateway/env_probe.py`（read_ram/read_gpus/read_disks/read_cpu_name）；`monitor_ext.py` 同名转发＝Sampler 与观察面调用点零改名；`module` 全局名可打桩纪律保持（selftest_monitor :1548-1590 打桩腿现势真跑＝81/81 在场实证）。
- 字段名↔键名族＝`(query, keys, out_order)` 三参交接＝解析腿单一实现；档案六字段查询集缺省在内核，观察面 18 字段查询串与历史行键序留 `monitor_ext`（展示字段族含 nvidia 原生字段名 `power.limit`＝点名禁字样 `limit` 属策略族词汇＝其面留观察面＝内核档案面零该字样＝G6 违规集空）。
- `read_ram` 多带 `available` 一枚＝可用量册所需；`out["ram"]` 行形状仍 `{"used","total"}` 逐字节现势。
- `disk_inventory` 行只增 `bus`/`media` 两枚＝键名册 S-3 所需；`label` 展示键现势零变＝如实登记（对拍读数在册）。
- **对拍归一登记一枚（如实）**＝S-5 的 gateway 路径注入使 standalone 装载下 OBS 容器腿（`plugin_sections`）由"import 失败→键缺席"变"在场→[]"；生产装载（collector_proxy 先注 gateway 路径）改前改后同势＝零可见变；OBS T5 已验空数组零渲染。对拍两臂同态关腿后＝严格对等。
- 仓根 `tests/selftest_monitor.py`（跨发布验收判据真源·本票写集外）＝零改；其 `monitor_ext` 源码字节锁锚（cpu_name 四锚）随注记在场＝81/81 实证不回退。

## 四、纪律回执

- 只出事实零策略＝产物读数 JSON 无判定字段（G6/G7 两读数在册）；全量册/可用量册两册分立禁并册＝S-3 两节分立。
- 探测编译腿未建＝ENVPROF-SPLIT 半采纳枝不越面（本票只出内核事实面）。
- 禁动面零触碰＝collector_proxy/keyauth/ledger_watchdog/switch_proxy/paths/plugin_registry/observability_container（只消费不回改）/monitor 其余件/reporting/config.json/data/logs/契约与 docs/DECISIONS/CHANGELOG/MANIFEST（无 bump 义务沿票面）。
- claim 登记表零引用＝投递前对账槽行不适用＝沿票 §五 登记如实申报。
- 状态变更未手改账本＝本席未写 `.collab/ledger/**`（租约面零触碰）；临时工作物只落仓根 `.scratch/TK-UNIGW-ENVFACT-20261213-1/`＝完工已清理（SCRATCH-CLEANED 读数在册）。
- 一处如实呈报＝施工笔首次提交时 here-doc 首行混入一个 `@` 字符（subject 首行变 `@ [TK-…]`），本席随即 `git commit --amend -F` 修正（消息内容零变·树内容零变·未 push·无票体四字段触）；本仓 `skills/sop/scripts/` 目录缺位＝write-guard/commit-audit 拦截面未在岗（如实申报＝非本席可动面）。
- 不 push＝主理冻结在册。
