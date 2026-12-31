# watch-guard/v0 看护契约（看护打包独立模块·契约白纸化正式文档）

- 票＝`TK-UNIGW-WATCH-20261213-1`（施工·薄刀＝设计 §六 刀一）；版本名＝候裁①主理已裁 `watch-guard/v0`。
- 落位说明＝本稿居 `docs/`＝经主理「docs/转正代写」通道转正落位（2026-12-13·随修注① Y1·QA 观察 O-B 处置）；drafts 工作副本已随转正笔清理。
- 文档性质＝**描述件**。字段机器真源＝`gateway/ledger_watchdog.py::_validate_guard_item`（现读函数体 :271-341＝随修注 O1 勘正口径·票面 :271-378 尾段系含 `read_guard_services` 的引用区间）；本文照录字段闭集并白纸「字段增删必经票改码」，文档本体零新字段零改码。
- 上游定案（引用不回放）＝设计先行件 `.collab/designs/TK-UNIGW-20261213-design.md` §三＋§八 SKELETON 定案（Q2 甲＝看护独立进程终裁·Q7 甲＝C2 注册进 guard_services）；裁决链 DEC-HOST-20261213-WATCH-ZONE／DEC-HOST-20261213-SKELETON／DEC-HOST-20261213-MATRIX-C2-ACK。

## 1. 定位

看护＝**网关旁体外独立常驻进程**（Q2 甲终裁）。插件化对象＝**守护条目申报面**（guard_services 列表项＋watchlist 交棒项），**非看护本体**——看护本体不插件化、不并入网关。

WATCH-ZONE 在册论据三条（随引不回放）＝①看护本体 import 清单纯 stdlib＋paths.py 小件，零 import 网关代码（本契约 §5 直证面）；②两进程间接口全为文件/env 面（§5 四条枚举）＝无函数级共享；③看护与网关各持独立单实例锁（§6 锁律对称）。

## 2. 注册面＝guard_services 条目字段闭集

条目＝config.json `guard_services` 列表元素（或门 `watch_url` 交棒的 watchlist 项，同经同一校验）。校验函数缺件/坏件＝**drop 单条、永不 raise**。以下闭集照录码面（函数体现读 :271-341；缺省与限界值同照录）：

| 字段 | 语义 | 缺省 / 限界（码面现读） |
|---|---|---|
| `name` | 条目名（仅展示与状态键，语义不解析自名字） | 必填·非空字符串 |
| `port` | 探活端口（TCP） | 必填·int·1–65535 |
| `launch.cmd` | 拉起 argv 数组（指向**该服务自己的**启动脚本） | 必填·非空 list·全非空字符串元，否则 drop |
| `launch.cwd` | 拉起工作目录（支持 `@here`/`@pkg`/`~`/相对/绝对，经 paths 展开） | 缺省空→落位语义由码面 `or HERE` 承载 |
| `grace_s` | 拉起后静默窗（加载期端口本就关，防重复拉） | 缺省 `120.0`·限 1.0–3600.0 越界回退 |
| `cooldown_s` | 条目级重拉冷却 | 缺省 `None`→回落全局 `watchdog_relaunch_cooldown_s`·限 1.0–3600.0 |
| `wait_for` | 依赖端口（代际闸同步对象） | 缺省 `None`·int·1–65535 |
| `stabilize_s` | 依赖稳态窗（代际同步后等待） | 缺省 `0.0`·限 0.0–3600.0 |
| `wait_timeout_s` | 依赖等待上限 | 缺省 `600.0`·限 1.0–3600.0 |
| `dep_timeout_action` | 依赖超时处置 | 闭集 `hold`/`launch`·非值回退 `hold` |
| `family` | 后端类型（`llm`/`comfyui`＝类型级安全启动判据；其余不判） | 缺省 `None` |
| `watch_url` | 门交棒地址（loopback `GET /watchlist`） | 缺省 `None` |
| `enabled` | 条目开关（0/false/"0"/"false"/"off"＝关） | **缺省 `1`（开）＝现制在册**；首装语义注记＝`data-defs/guard-services-note.md` |
| `use` | 统一标签（NAS/终端同词表·看护不解析只回显） | 缺省 `None` |
| `role` | 本实例身份（main/standby/dit/T/D/V/…·语义在字段不从名字解析） | 缺省 `None` |
| `model` | 后端实载模型标签 | 缺省 `None` |
| windowless | 无窗服务臂开关（0/1 制同 enabled：0/false/"0"/"false"/"off"＝关） | 缺省 0（现势带标题窗零变）；开＝headless：std 追加 .work/logs/guard-<name>.log＋CREATE_NO_WINDOW 臂（OPS-1215-WINLESS-RETRO 票） |

誊入注＝上表新增照录行誊自 OPS-1215-WINLESS-RETRO §⑤（架构席已具文＝docs/ 红线经主理代写通道誊入＝三处一体之文档照录面；watch-guard/v0 不滚版本）；申报面镜像（`plugin_declaration.py` GUARD_KEYS）零动＝架构席连带判词 YAGNI 不预扩（同票 §⑤ 白纸）。

**三条件白纸**（注册一条目即须满足）：

1. **可关**——条目带 `enabled` 开关，关＝计划内停机，看护不拉不守；
2. **可拉**——`launch.cmd` 非空 argv 且具名脚本元素为**绝对路径**形制（盘符或 UNC 头）；缺 launch/空 cmd＝drop（负格＝drop 不 raise）；
3. **launch 指向该服务自己的脚本**——看护不代写、不包装任何服务自己的启动逻辑。

## 3. health 两级语义

- **L1 TCP**：`port` 在场即活（raw `socket.connect_ex`，码面 `port_is_up`）＝**看护唯一强依赖**；缺省级。白纸理由＝HTTP_PROXY 环境变量不可伪造 TCP 判定。
- **L2 HTTP**：health 面携 key 的升级位（可选，非看护本体依赖）＝先例＝`switch_proxy.py::health` 腿（OPS-1213 S-3）。沿设计 §3.3 注＝白名单退役后该面已入闸＝访问必须携 key。

## 4. key 载体＝env 形制

L2 面的 key 载体＝**env 形制：键名在册、值只落 env 不落盘**（先例白纸＝`switch_proxy.py::health` 腿 `TOKEN_LEDGER_GATEWAY_KEY`，OPS-1213 S-3 白纸「raw key 不入 config/同步文件＝最小泄露面」）。

## 5. 负清单首条＋两进程接口闭集

- **看护不 import 网关内部函数**＝本契约负清单首条。现状直证＝`ledger_watchdog.py` import 节点（ast 现读）⊆ stdlib ∪ {`paths`}（`paths.py`＝同目录路径环境小件，非网关业务代码）。白纸化不破＝该律由 `tests/selftest_watch_guard_contract.py` T4 机检钉住。
- 两进程（看护×网关）全部现存接口四条枚举：①**config 只读**（看护读网关 config 键族＝guard_services/watchdog_lock_port 等）②**TCP 探活**（看护对网关端口 raw TCP）③**flag 文件**（switch_proxy 旗标→看护等待环即时重探）④**env 键名**（§4 key 载体）。**无函数级共享。**

## 6. 锁律对称

看护持 `127.0.0.1:43176`（watchdog_lock_port）、网关持 `127.0.0.1:43177`（lock_port）——**各持一枚单实例锁、互不认领**。白纸＝watchdog docstring＋主控台 `watchdog-launcher.py` docstring（锁 43176 bind-only）。

## 7. 时序律（登记为契约不变量·S-3 守卫对照）

1. **类型级安全启动**（用户裁定 2026-11-24）＝看护对受守服务持有的**唯一**时序：`comfyui` family 条目须待首个 **enabled** `llm` family 条目在场且稳（stabilize ≥60s）方起；无 enabled LLM＝计划内 LLM 停机（夜间换卡窗）＝整门放行；同族成员之间零序。
2. **世代错峰**＝`port_gens`（port→看护重拉代数）：依赖代际前移则受守条目须重新同步＋过 stabilize 窗方起＝「双后端同死同复活」仍按序不争抢内存。
3. **child_alive 防重拉**＝自己拉起的子进程仍活但端口未开＝加载期，不补发第二次拉起。
4. **条目内依赖语义**＝`wait_for`/`stabilize_s`/`wait_timeout_s`/`dep_timeout_action`（超时缺省 `hold` 不起，显式 `launch` 才照常起）。

以上四条登记为契约不变量，供 `tests/selftest_watch_guard_contract.py` 机检对照（T3/T4 面）。

## 8. 失效发现面

- **heartbeat 行**＝看护主环每 10 分钟健康一行（日志断档即定位静默死亡时刻）；
- **crash log**＝`_install_crash_forensics`（excepthook＋threading.excepthook＋faulthandler→watchdog-crash.log）；
- **控制台标题窗**＝DEC-HOST-20261208-CONSOLE-TITLE 规范（引用不回放）；
- **重启动作权属＝决策者专属**＝DEC-HOST-20261211-SVC-RESTART-DIVISION（引用不回放）；看护本体纪律沿册＝**永不重启健康的端口**，只起自己拉起过的子进程缺口。

## 9. C2 受守形制（Q7 甲）

- **注册一条目即得同等待遇**＝C2 门面门进 `guard_services` 一条目＝TCP 探活（L1）＋bat 拉起（launch 指 C2 自己的启动脚本），**C2 仓零改码**。形制样例＝`config.json.example` guard_services 段 `gate-comfy-split` 枚（样例面路径以 `<C2仓根>\start_comfy_gateway.bat` 占位书写；受守启用窗笔权属用户口令，样例全条目 `enabled: 0` 只教形制）。
- **watch_url 交棒面**＝门条目可携 `watch_url`（loopback）＝该门面经 `GET /watchlist` 交棒自家家族自包含拉起条目（刷新 60s·`family` 回填语义沿册）＝在册形制，引用设计 §3.3 不回放。
- **两层分立判词**＝C2 lane 自愈环＝网关内**业务车道自愈环**（守「车道通不通」），≠ 进程看护（守「进程在不在」）——两层不同物，不并入看护本体（§3.3 :147 判词随引）。

## 10. 变更纪律

契约字段闭集**增删**＝必经开发票改 `_validate_guard_item` 码面＋同步本文件照录节＋`tests/selftest_watch_guard_contract.py` 键闭集断言随动——**三处一体**。任何一处脱节＝按缺陷票回流。本文件字段正文只指不搬纪律反向适用＝照录节以码面现读为准，改码不随文即红。
