# INTK-IN-20261211-KEYDIST-SUPPLY · 外部知会收件登记

- 来源件＝compute-pool-gateway 仓 `.collab/outbox/EXT-llmproxy-keydist-supply-ready-2026-12-11.md`（v1 现行；旧件 EXT-strata-keydist-supply-ready 已 SUPERSEDED）
- 收件时点＝2026-12-11 14:14（用户转递，并给出路径直达）
- 类型＝产品需求（R-2 接收腿解锁信号）·知会级非工单非指令
- 先序关联＝本仓 INTK-IN-20261211-KEYDIST（R-2 挂候裁序列：「供给侧就绪知会到达即开接收腿维护票」）＝本件即该解锁信号到达。

## 决策者原话（2026-12-11 14:14）

「"D:\compute-pool-gateway\.collab\outbox\EXT-llmproxy-keydist-supply-ready-2026-12-11.md" 这是 NAS 算力池网关开发面提供的交接件，处理完之后就可以开启联调了。」

〔主理人蒸馏〕处置＝按 INTK-IN-20261211-KEYDIST 在册路由开接收腿维护票（架构席开票），票成后联调开闸；蒸馏可回溯上引原话。

## 本面实证核验（主理当轮现跑，只读取证）

- 端点活度＝`GET http://192.168.31.230:8080/admin/keys/snapshot` 免 token → **401**（闸在岗）；带订阅 token → **200**。
- 快照形状＝平铺 fp8→label 恰五枚＋`_usage`＝`"keys-snapshot-v1:n=5"`；fp8 形制全 8hex ✓。
- 五枚 fp 读数（label 明文，fp 可公开）：`22d197b6→drill-20261202-r10`／`31acd3ee→陈翯`／`394f6125→drill-20261128-联调换件`／`9eb6250d→华成炀`／`b21d2552→张春生`。
  - 咬合读数：`31acd3ee/9eb6250d/b21d2552` 三枚与本面生产键册三主力 label 同对人；`394f6125`＝今日 13:59 起打闸未登记 key 的 fp（已在我面 rejects 视野）＝供给侧已归因其为 drill 联调换件 key。
- token 载体核验＝`D:\compute-pool-gateway\.scratch\DRILL\subtoken-strata-42.txt` md5 前 8＝`33ba633e` 与知会锚对拍 ✓（明文零入本仓零入日志；探针落盘件用毕已删）。
- fp 律对齐直证＝本面 fp 律现居 `gateway/keyauth.py:67/193`（sha256 剥头前 8 hex 小写）＝与契约律逐字同款（对方单引 `collector_proxy.py:133`＝1211 键族提取前旧位，律体不变）；「贵面零改码」声明对现势成立。
- 语义缝隙沿登记（INTK-IN-20261211-KEYDIST 已钉）：payload＝fp8→label 映射**只够喂归因标签层（key_labels 兼容覆盖层），喂不动鉴权键环**（键环比对需裸 key，供给侧四契约点＝零明文）。接收腿落点形制与缝隙处置归架构席判定。

## 路由

- R-2 解锁＝按在册口径开**接收腿维护票**（架构席开票＋租约；施工面预判＝gateway 接收腿＋config 落点＋tests 锁；具体闭清单归架构席）。
- 联调开闸序＝接收腿票成＋换窗 Runbook（OPS-1211-SWITCH-WINDOW-RUNBOOK）两件齐后呈窗口令。
- 待拍沿册项不变：生产键册第四枚 `cb34e937` label=None 命名/退役。
