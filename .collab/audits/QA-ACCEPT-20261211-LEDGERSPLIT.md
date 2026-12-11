# QA-ACCEPT-20261211-LEDGERSPLIT · INTK-0001 台账分账＋计数分离 · 直修档取证验收判词

- 日期：2026-12-11 · 席位：QA（沈得严）· 载体：租约段＋B5 · 验收档＝直修档（不出票·取证读数＋判词）
- 对象：INTK-0001 直修施工 · 功能件 commit `b39241e8cc6726b44be931887963d65811484324` · 登记件 commit `aebc84956c16a8f87f297139cc77d40416b33d0f` · 开工锚 `083f02e80164df6c08943584125f8aefef5234aa`（现读 `git log --oneline -5` 坐实两笔←锚链序）
- 判据真源＝`.collab/drafts/DF-INTK-20261210-LEDGERSPLIT.md`（sha256 `c9315d332b9dd0c9c5a7ba5c542ee6d6761921ca235066d06edcdc1bc7db3788`·含 §六 rev1 V5′ 裁定节·现读全文）
- 对照件（非判据）＝`.collab/returns/engineer/INTK-0001-LEDGERSPLIT-return.md`（sha256 `3ae6741b936e2d67312be8699137b66e64df6f9751db3510b9b745ed2ab4b3ac`）
- 独立验收申明：本席全部关键断言自行现跑（临时网关实例＋自写复现脚本＋五套 selftest 复跑＋diff 面现算＋截图肉眼核验），未照抄工程席回执读数。

## 一、逐测项三态取值＋实测读数

### T1 V2 审计不少账锁（核心）＝PASS【本席独立现跑】

自写复现脚本（`.scratch/QA-INTK-0001/qa_v2_reject_split.py`·真实网关 `gateway/collector_proxy.py` 起临时实例：listen 127.0.0.1:18413、lock_port 43997、out_dir 落 `.scratch/QA-INTK-0001/instance/`、钥匙册沿 `_load_keybook` 在册 `{"keys":[{"key","label"}]}` 形制）——19 项断言全绿：

- 构造 GET×4（无 key 打 /favicon.ico）＋POST×3（错 key 打 /v1/chat/completions）＝7 次 401 全部 `401` 应答；
- `rejects-2026-12-11.jsonl` 恰 7 行，method 重数集＝{GET×4, POST×3}，逐行含全字段集 {ts,src,model,key,fp,ip,error,auth_reject,route,method}，逐行 error=401∧auth_reject=true（既有字段零删减实证）；
- 同刻及读面流量后 `requests-2026-12-11.jsonl` 行数零增长（3 种子行→3，delta=0，两轮核验）；
- 读取侧：`/ledger-recent`（带 key）rows 内 auth_reject 行数=0（含预植 2 枚无 method 存量旧拒行）、total=1 不含拒行、`auth_rejects`=9＝rejects 文件 7＋存量 2（求和构造对账精确）；计数实时跟涨核验＝新增拒行后 auth_rejects=10 精确命中；
- `GET /ledger-rejects` 免 key→401（placement 即保证，不入两闭集）、带 key→200，total＝rejects 文件行数，行面 method GET/POST 可辨；
- **审计不少账旁证（本席过程发现）**：本席首轮脚本曾报 2 枚 FAIL——根因＝免 key 探 `/ledger-rejects` 自身在闸门前落 1 行 GET 拒行（审计链全量），本席 keyed 读先于该 flush＝本席脚本时序缺陷，非产品缺陷；修正读取时序后 19/19 全绿，且该自记账行被独立断言钉实在场（route=/ledger-rejects method=GET）＝分账后审计义务不减的反证式坐实；
- 分页不可动项顺带核：limit=999→钳到 500、before 大数游标 200 正常。

### T2 五套 selftest 复跑（V5′ 口径）＝PASS

仓根 `python tests/selftest_<suite>.py` 五套顺序复跑（日志落 `.scratch/QA-INTK-0001/qa-<suite>.log`，读数照登后清理）：

| 套 | 读数 | 对 V5′ 判定 |
|---|---|---|
| registry | 6/6 PASS·exit 0 | 绿 |
| daily_report | 15/15 PASS·exit 0 | 绿 |
| proxy | **78/78 PASS**·exit 0（三枚 INTK-0001 新锁在列全绿：`INTK-0001 V2` get=401 post=401 requests_growth=0 new_reject_rows=2 methods=['GET','POST']；`INTK-0001 V3/V4` auth_rejects=17=15+2；`INTK-0001 V4` keyed total=18=rejects 文件 18 methods=['GET','POST']；LEDGERALL ③-1 total=250／③-1b count=250＝唯一钉定同步位读数吻合；③-2 pages=100/100/50 disjoint/monotonic=True；gate:3rd stream heartbeats＝本席跑绿） | 失败集＝∅⊆开工快照{flaky:gate heartbeats}＝不劣 |
| monitor | 78/80·FAILED 集合＝{`ext.json optional key gate_at only`, `ext.json without a fresh push carries neither gate nor gate_at`} | 逐枚⊆开工快照同集合＝不劣（既存登记项·§六-2） |
| gateway_status | 15/18·FAILED 集合＝{GS-2, GS-4, GS-5} | 逐枚⊆开工快照同集合＝不劣（既存登记项·§六-1） |

**新失败枚＝0**＝V5′ 判据（失败行集合对开工快照零增长）成立；flaky 集（gate heartbeats）本席复跑绿＝落开工已登记 flaky 集内不判红。

### T3 diff 面复核（V1 闭集＋V7 红线）＝PASS

- `git diff --stat 083f02e..aebc849`＝11 文件＝功能件七文件（gateway/collector_proxy.py、monitor/monitor.js、monitor/monitor.html、tests/selftest_proxy.py、tests/selftest_monitor.py、CHANGELOG.md、MANIFEST.md）＋登记笔四件（回执＋evidence×3）＝§三 path_globs 白名单外集＝**0**；
- `git show --stat` 两笔核对：b39241e＝七文件 433+/31-；aebc849＝四登记件 109+＝两笔切分与回执申明一致；
- deny 面逐件 `git diff 083f02e..aebc849 -- monitor/monitor_ext.py gateway/switch_proxy.py gateway/paths.py gateway/ledger_watchdog.py reporting/ monitor/monitor.css monitor/monitor-sprite.svg monitor/ext.js config.json.example data logs docs README.md INSTALL.md tests/selftest_{gateway_status,registry,daily_report,watchdog}.py`＝**空输出＝逐件 diff 0**；
- `_AUTH_ALLOW`(:724)/`_PROBE_ALLOW_ROUTES`(:735) 定义与锚点逐字节 diff＝**零变化**（verbatim 比对实证）；diff 中两闭集名仅出现在注释行（＋grep 计数在册）。

### T4 台账页渲染真机（V6 取证件核验＋本席肉眼）＝PASS

- 三枚取证件在盘在位（`git show aebc849 --stat` 在册＋现读）：`20261210-ledgersplit-ledger-1400.png`（sha256 `8b3b0cf5…6c4e`）／`-rejects-1400.png`（`711e94a7…49b5`）／`-readings.json`（`7e26a1ee…48e2d`）；
- 本席肉眼核验台账截图：顶部按钮「今日鉴权拒绝 10 条」在场；表内零「none／favicon」拒行零拒徽章行；行列表头＝时间/状态/输入/复用/输出/预填充 T/S/解码 T/S/显存命中率/耗时＝列结构未动；总计行「网关台账 2026-12-11（第 1 页 · 已载 40 / 共 40 条）」；
- 本席肉眼核验拒绝截图：行面 method 可辨（`none /favicon.ico GET`／`c2b62a05 chat/completions POST` 等，GET 七枚＋POST 一枚）；总计行「鉴权拒绝台账 2026-12-11（第 1 页 · 已载 8 / 共 8 条）」；页头自报「反代 rev17s」；返回台账按钮在场；
- 计数对账自洽：显示 N=10＝rejects 文件 8＋存量 2（readings `counter_reconciliation.reconciles=true`）；readings 顶层 `rejects_file_rows=3`（方法 GET,GET,POST）＝seed 期快照，＋浏览器期 GET 拒行 5＝8＝与 `rejects_view_dom.rows=8` 闭合＝审计链全量在册（含查看面自身产生的 GET 拒行）；
- 本席独立实例的 JSON 读数（T1）与截图 DOM 面同向＝机械绿＋渲染取证两型成物齐＝不以机械绿凑签条款满足；
- 取证件与回执申明的对账数字互指一致（N=10=8+2）。

### T5 不可动项抽查＝PASS

- 分页机制：③-2 锁本席现跑绿（100/100/50 disjoint／monotonic／last next_before=None）；limit 钳位＝本席现跑（999→500）；before 游标语义零变化＝现跑 200＋游标语义在册；
- 台账表列结构：monitor.html diff 仅增 `#req-rej` 按钮（req-head-btns 内），表头/表体列零触碰＝diff 现读坐实；
- 401 审计落行义务：每次拒绝恰一行（T1 独立计数 7 拒→7 行含自探行 8 拒→8 行）＋`[gateway] auth reject` print 行保留（现读 :1527/:1814 在册）。

### T6 V8 版本与登记＝PASS

`grep -c 'GATEWAY_VERSION = "rev17s"' gateway/collector_proxy.py`＝1；CHANGELOG.md／MANIFEST.md 各含 INTK-0001 节（grep 计数各 2）。

## 二、诚实登记（不入判红面）

1. **`.scratch/INTK-0001/` 残留＝本席现读不在场**：主理指派件称工程席完工清零被宿主护栏拦停＝遗留待处置；本席现跑时点 `find .scratch -maxdepth 1 -name '*INTK*'` 仅命中本席自建 `QA-INTK-0001`＝该目录现读已不在盘（期间被清或未落）＝如实登记现读事实，不追认过程。
2. **既存红灯遗留项（§六 裁定口径·归主理排程）**：monitor 两枚 gate_at 精确差集锁红（tests/selftest_monitor.py:1493-1509）；gateway_status 三枚红 GS-2/GS-4/GS-5（tests/selftest_gateway_status.py:86 六键锁 vs :657 engine_live 在册键）＝旧案重挂提醒主理；proxy gate heartbeats＝flaky 集（本席跑绿）。
3. **flaky 候选观察项**：proxy `Content-Encoding relayed + usage still accounted`（工程席中间跑观察一次红，其后连跑绿；本席复跑绿）＝登记观察，不判红。
4. **untracked 现状现读**：`.collab/drafts/DF-INTK-20261210-LEDGERSPLIT.md`＋`.collab/drafts/INTK-IN-20261210-LEDGERSPLIT.md`（直修单与 intake 登记面·待主理登记笔）＋`.collab/config/`（开工快照即在场既存 untracked）＝三枚；本会话开局曾另见 `.collab/inbox/`＝复跑时点已不在 untracked 列（空目录或已处置·如实照登，非本席触碰）。
5. **敏感值共享闸**：本席本轮全部读取／跑测零遭遇拒读＝零停手点登记。
6. **投递前对账槽行＝不适用**：本判词不引用 claim 登记表实例件内主张（全部锚点＝本仓代码现读＋本席现跑读数）。
7. **本席自产物落位与清理**：复现脚本＋五套日志＋临时实例全程居 `.scratch/QA-INTK-0001/`；判词落盘后本席自产面清零（判词读数已全部照登本件）。

## 三、红黄计数

- **红（判红面 FAIL）＝0**
- 黄（登记项·不判红）＝6（上表 §二-1～6；其中 2/3 系既存遗留沿 §六 口径，非本单引入）

## 四、签结语

**PASS＝建议收口。** 五枚变更面闭清单逐枚实证落位（写面/读面/计数面/查看面/版本面）；V2 审计不少账锁本席独立复现 19/19 全绿（含分账后审计义务不减的自探行反证式坐实）；V5′ 五套对开工快照零增长（新失败枚 0）；diff 闭集无越界＋两闭集 verbatim 零动；真机取证两截图＋readings 本席肉眼核验对账自洽；不可动项（列结构/分页/审计落行）现跑未恶化。遗留红灯三项归主理另案（§六 在册），不挂本单。

## 五、哈希链

- 直修单 `c9315d332b9dd0c9c5a7ba5c542ee6d6761921ca235066d06edcdc1bc7db3788`
- ← 回执 `3ae6741b936e2d67312be8699137b66e64df6f9751db3510b9b745ed2ab4b3ac`
- ← 取证 readings `7e26a1eebdd5abbf1afe0a34aa22423e3eda0d2031769f513049a3b502d48e2d`／ledger 截图 `8b3b0cf532811a8c9aa188da4e490178ca6ff597b4dd4b416f83699d33406c4e`／rejects 截图 `711e94a7f9d0eb2916ae61d463bd83999ad9157a0ef7014d42edf79896ec49b5`
- ← 本件 sha256：见落盘实算（随投递消息报值）

—— QA 席（沈得严）· 直修档取证验收判词 · 2026-12-11 · 全程 git 只读＋独立现跑；本席仅新落本件（`.collab/audits/` 写域）＋`.scratch/QA-INTK-0001/`（临时面·判词落盘后清零）。
