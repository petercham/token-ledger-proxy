# DEF-QA-20261211-CWDEMPTY — launch_ledger 对 proxy_launch 合法 dict 缺 cwd 键态 popen cwd=""＝WinError 123（OPS-1212-CONTITLE 验收伴生缺陷票）

- 出票席位＝QA（沈得严）· 2026-12-11 · 定级＝**P2（中）** · 来源＝OPS-1212-CONTITLE 独立取证验收（判词 `.collab/audits/QA-ACCEPT-20261212-CONTITLE.md` §二-D1）
- 类型＝缺陷票（QA 修票权＋定级权在册）·直修单收口后伴生·不阻塞 OPS-1212 主档（在册 V 系锁面全绿·本缺陷不在其锁面内）

## 一、目标（缺陷是什么）

`launch_ledger`（gateway/ledger_watchdog.py :698）现实现为：

```python
"cwd": via_script["cwd"] if via_script else HERE,
```

直修单 DF-20261211-CONTITLE §三 S-1 规格原文＝`via_script["cwd"] or HERE`（launch_guarded :450 `svc["cwd"] or HERE` 同形制先例）。两写法**不等价**：`read_proxy_launch` 对合法 dict 但 `cwd` 键缺失/空串态返回 `{"cmd": [...], "cwd": ""}`（:427-441），此时三元取 `""` 直入 popen——Windows 上 `Popen(cwd="")` 直接抛 `OSError [WinError 123] 文件名、目录名或卷标语法不正确`（本席最小直探针实证：`Popen(["cmd.exe","/c","echo","hi"], cwd="")` 即抛）。

工程席回执 §三「判定等价（空串落 HERE＝or 语义）」断言**不实**：三元只挡 `via_script is None`，不挡 `cwd == ""`。

## 二、规格（缺陷形制与实测对照）

真机对照（本席夹具 `.scratch/QA-1212/rm/`，throwaway 19231/锁 43991）：

| 臂 | config 形制 | 修前（3f67ee1 副本） | 修后（HEAD） |
|---|---|---|---|
| E | `proxy_launch={"cmd":["cmd.exe","/c","<绝对bat>"]}`（合法 dict·**无 cwd 键**） | **port_up=True**（cwd=HERE·绝对 bat 正常拉起）＝修前可用形制 | **WinError 123**·端口永不起·看门狗循环 `watchdog loop ERROR` 捕获续跑（wdE.log vs wdPRE.log） |

＝**修前可用、修后败北**的回归形制（绝对路径 bat＋不设 cwd 键）。在岗登记：生产 config 现无 proxy_launch 键（主理已回退·本席现读坐实）；事故期键值（相对 bat 无 cwd 键）修前修后均不可用＝在岗零实害。看门狗主循环 :925-926 总 catch 在位＝不崩不挂死，败形＝该腿永不拉起＋日志每周期 ERROR。

## 三、验收（修后怎么判）

1. 改点＝`:698` 三元改 `via_script["cwd"] or HERE`（与 S-1 规格＋launch_guarded/launch_engine 两处同形制收敛）；其余零改。
2. selftest_watchdog 补锁 rec：合法 dict 无 cwd 键＋绝对 bat → 端口起（回归 E 形机锁）；合法 dict cwd="" → popen cwd 落 HERE（`or` 语义直证）。
3. 五套 selftest 对开工快照零增长（watchdog ≥45·邻套沿册）。
4. 编码锁沿 OPS-1212 口径（noBOM＋CRLF-only）。

## 四、边界

- 缺省直起路由（键缺失/五坏值→None→直起）＝零触·回退安全面字节对等沿 OPS-1212 锁在册。
- cmd 选取/std 形制/bat 本体/邻面零触。
- 生产落键与换窗＝主理机况工序沿册。

（QA 出票即闭于本件·路由与排期归主理。）

## 五、修票笔（QA 修票权·2026-12-11·随修后验收判词 `.collab/audits/QA-ACCEPT-20261212-CWDEMPTY.md` §一）

§三-1 字面措辞修订登记：`via_script["cwd"] or HERE` 按字面不可实施＝`via_script is None` 态（键缺失/五坏值→直起路由默认路态＋`--launch-cmd` 分支）抛 `TypeError: 'NoneType' object is not subscriptable`（QA 直探针坐实：read_proxy_launch 无键态→None→字面表达式即崩）＝与 §四「缺省直起路由字节对等」边界＋§三-2 补锁互斥。实施认定形＝`(via_script["cwd"] if via_script else HERE) or HERE`＝None→HERE（字节对等）∧ ""→HERE（本票缺陷修本体）∧ 有效值原样。根因＝本席出票转引 DF S-1 原文时未注明其「via_script 在场时」字段级语境＝出票措辞疏漏·如实登记。工程席守卫形实施＝裁定**可接受**＝代码零改·本笔措辞修订即闭。
