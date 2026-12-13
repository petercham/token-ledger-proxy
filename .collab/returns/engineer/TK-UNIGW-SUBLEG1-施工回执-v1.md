# 完工回传（回流四型＝完成）TK-UNIGW-SUBLEG-20261213-1

- 席位＝engineer（工程席）·回流时戳＝2026-12-13（施工笔当轮）
- 票面真源＝`.collab/tickets/TK-UNIGW-SUBLEG-20261213-1-subscription-leg.md`（零改票面＝如实申报）
- 租约对钉＝leases.jsonl 2026-12-13T13:19:49Z 笔·ticket hash `b4139fb1d1d10bc7…`·countersign `architect:881e936c3ac29eb6`
- 起笔现读＝leases.jsonl 尾＋seat-permissions 现势＋ANCHOR 现读覆写＝起笔读得 `beef0f0`；落笔时链上另进三枚他席治理笔（927c75e/5ae715e/42e2cf1＝HOOK/SEQLEG 转正与微修＝非本席产出）＝本笔直接前笔＝`42e2cf1`（覆写口径沿票面「施工笔起笔另现读覆写」＋ENVFACT 先例同款登记）
- 开工 commit＝`46cbc01dbafbf6d9545af4a85be908bb4d358307`（subject 带 [TK-UNIGW-SUBLEG-20261213-1]＋Refs 三钉照登＝契约 blob 878c3212／DECISIONS KERNEL4-ADJ 节 SUBLEG①② 终裁甲／countersign 881e936c3ac29eb6＋族体 ad18dff97edef665）＝**未 push**（主理冻结在册）
- amend 如实登记＝首笔 `cac3135` subject 头误带 here-string 残留「@」一字符＝当轮 `--amend` 仅修 message（树零变＝三枚写集 blob 恒等）＝同票自笔 message 修字沿「amend 两核合规」先例（G4PRIORRED 收口登记在册）＝最终 hash 以 `46cbc01` 为准
- claim 登记表零引用＝投递前对账槽行不适用＝如实申报（票 §五白纸）

## 一、写集自证（本笔 exact＝票 §② 写集闭集三枚）

`git show --stat 46cbc01`：

```
data-defs/keys-pull-note.md   |  51 +   (S-2 新建)
gateway/keys_pull.py          | 275 +   (S-1 新建)
tests/selftest_keys_pull.py   | 254 +   (S-3 新建)
3 files changed, 580 insertions(+)
```

G2 补充读数如实登记＝`git diff --name-only beef0f0..HEAD` 另含 `.collab/decisions/DECISIONS.md`＋`tickets/TK-UNIGW-HOOK…`＋`tickets/TK-UNIGW-SEQLEG…` 三枚＝**他席治理笔落仓（非本席产出）**＝以本笔直接前笔 `42e2cf1` 覆写后 `git diff --name-only 42e2cf1..HEAD` ＝三枚 exact ⊆ 写集。

## 二、逐 G 读数（票 §③）

| 格 | 判据 | 读数 | 判定 |
|---|---|---|---|
| G1 | `python tests/selftest_keys_pull.py` 退出 0 | exit 0（T1–T6 全绿＝**11/11 PASS**·含两制分立 AST 负锁加腿） | 绿 |
| G2 | 本笔 diff ⊆ 写集三枚 | 三枚 exact（他席三枚另注如上·覆写口径 42e2cf1..HEAD） | 绿 |
| G3 | diff `-- gateway/collector_proxy.py config.json.example config.json data/ start*.bat start.sh docs/` 空 | 空（在岗线程腿＋五键现名载体零动＝候裁①甲零迁移＋②甲零换轨直证） | 绿 |
| G4 | proxy/registry/gateway_status/meter_exit 各 exit 0 | proxy **94/94**＋registry **6/6**＋gateway_status **18/18**＋meter_exit **G1-G6 全绿** 各 exit 0；补跑八册不回退＝watch_guard **22/22**＋plugin_registry **24/24**＋observability_container **21/21**＋env_profile **17/17**＋monitor **81/81** | 绿 |
| G5 | 仓根受版本文件＝10 | 10（不涨） | 绿 |
| G6 | 明文扫描 `git diff \| grep -c -i "key_snapshot_token.*: *\"[^\"]\{8,\}\""` | **0 命中**；兜底对读＝diff 内 `key_snapshot_token` 七行全为键名/占位符引用（TOKEN 常量＝5 字符 <8＝夹具占位天然不入扫描命中面＝白名单豁免口径未启用＝如实登记） | 绿 |
| G7 | collector_proxy import 节点恒等 | **20**（＝起笔读数·blob `b107a2f4433088e6…` 恒等＝主链零改＝A 契约零触碰） | 绿 |

自测退出码汇总＝G1 exit 0；G4 点名四册各 exit 0；补跑五册各 exit 0；`--once` 夹具腿 exit 码面＝成功 0／失败 1（T6 在册）。

## 三、S-1 关键形制落点（对票 §②S-1 逐款）

1. 载体律 Q5 甲＝`--config` 读五键为主（`paths.load_config` 复用＝票面点名允许）＋`key_snapshot_file` 随 config 目录展开沿现腿 main :2195-2196 同款；env 族 `KEYS_PULL_URL/TOKEN/DEST/INTERVAL_S`＝config 键缺位兼容回落（超时/退避两 knob 无 config 键＝纯 env 面对位 C2 六枚形制）。
2. 机理＝现腿 :2088-2147 语义对等（只指不搬）：GET＋`X-Subscribe-Token`＋超时 10s＋顶层映射行制过滤＋同目录 tmp＋os.replace 原子写；行制过滤采 C2 同制自有闭集 `filter_face_doc`（脏行跳过永不 raise·`_usage` 载体行原样落盘＝S-4 沿现腿 :2125-2127·label 落盘不 strip＝现腿 :2133 逐字语义·守卫 T1 与 `load_keybook` 读面 ring==clean 机械对读）；失败闭集＝旧落点字节不动＋stdout 恰一行归因（零 token 零 payload 明文）；落点遮蔽负锁沿 :2073 制＋状态变化只报一次 :2071 先例。
3. 节拍缺省 3600 沿 :2157＋连续失败退避 interval×2^n 封顶 600（对位 C2＝实现自由度面不作判据）。
4. `--once` 成功 exit 0／失败 exit 1（C2 真锚 :39＝随修注②改锚口径执行）。
5. 无单实例锁（幂等原子写）；「禁与在岗线程腿同窗双跑」落 S-2 白纸＝换窗纪律非码闸。
6. 禁 import collector_proxy 在册；`keyauth.load_keybook` 未 import（采 C2 同制自有闭集＝防两进程隐式耦合沿其 docstring :14 律＝票面两可之一）；import 面＝stdlib∪{paths}。

## 四、两制分立与零换轨申报

- `X-Subscribe-Token` 订阅校验头与 bearer key 闸两制分立禁混用＝守卫 T3 第二腿机械钉入自测（S-1 码面常量零 Authorization/Bearer＋import 根闭集零 keyauth/collector_proxy）。
- 终裁②甲执行＝本票只立新形制件零换轨：在岗线程腿 collector_proxy.py :2065-2171＋main 挂载 :2200-2201 零触碰（G3 空输出钉＋G7 blob b107a2f4/2265＋import 节点 20 恒等双直证）。
- 零用户可见行为变化＝新腿未接任何启动链（start*.bat/service-examples 零触＝禁动面在册）＝CHANGELOG/MANIFEST 零触零 bump。

## 五、灰度判据与证伪条件读数

- 灰度判据＝G1–G7 免真机全绿＝施工收口达成；换轨灰度＝另窗（候裁②甲＝用户口令窗另立薄票）。
- 证伪条件触发读数＝G3 空（未触发）／G4 全绿（未触发）／G6 零命中（未触发）。

（回执完）
