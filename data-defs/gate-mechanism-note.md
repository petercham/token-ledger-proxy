# 门机制面注记（随册面·data-defs·TK-UNIGW-GATE-20261214-1 S-4）

- 票＝`TK-UNIGW-GATE-20261214-1`（路由门禁＝内核五件②·K-7 抽取枝·门机制族吸收）。
- 本注记只教形制：**描述只指不搬**——机制语义机器真源＝`gateway/gate_registry.py`
  （现读函数体）＋`gateway/collector_proxy.py` 两问讯/转发腿（`_gate_query` /
  `_gate_relay`）；契约面真源＝`docs/backend-plugin-contract.md` §二 :52-55（业务门
  口径＋门机制族五列举）＋§五 :76 K-7；本件不复制任何正文＝防三源漂移。

## 五段骨架对位（只指不搬）

| 段 | 内核容器落点（具名） | 供体段对位（C2 具名·只作料锚） |
|---|---|---|
| 门注册 | `register_gate` / `unregister_gate` / `doors_of_profile` | `_doors_of` / `_ensure_doors` |
| 开闭差分 | `ensure_gates`（差分一条路＝开新/撤亡/换线三路） | `_door_open` / `_door_close` |
| 探活 | `_probe_tcp`（raw TCP 层在场性＝沿 watch-guard §3 L1 同法语义） | `_probe_tcp` |
| TTL | `_GATE_READS` dict＋时效戳＝`put_gate_obs` / `gate_obs` | `_QUEUE_READS` 族 |
| 门亡账亡 | 差分段内联原子（闭即摘伴账＋`_DOOR_DEATH_HOOKS` 派发） | `_QUEUE_READS.pop` 三挂点 |

## 三枚终裁落值（DEC-HOST-20261214-GATE-ADJ 誊录指针）

- **G-1 甲**＝门键＋门实体两参注册：门键具名小写连字符（`GATE_KEY_RE`＝
  `plugin_registry.PLUGIN_ID_RE` 同族形状）；实体＝{target, route_prefixes,
  节拍/超时数值槽}＝数值全注入（缺省值面＝供体段现码值：巡检 1.0s ≤2s 票帽／
  探针超时 0.35s）。注册来源＝载体①内核族显式调用（沿 HOOK 先例）；申报驱动
  载体②随插件重构刀另票（本票零接线）。
- **G-2 甲**＝容器内联状态迁移＋一行归因＋挂点回调；四空册缺省＝机制段自足
  ＝禁预埋值面。挂点四枚对位名沿供体段：`_DOOR_DEATH_HOOKS`（派发 `_hk(gate_key)`）
  ／`_QUEUE_READ_LEGS`（`_leg(sess, gate_key, target)`）／`_PATROL_CYCLE_LEGS`
  （`_leg(sess)`）／`_FREE_OBS_HOOKS`（`_hk(target)`）。
- **G-3 甲**＝容器内读数 dict＋时效戳；门亡账亡＝差分段内联原子触发。

## 宿主形制差（C2→C1 搬运笔具名）

- C2 载体＝aiohttp（TCPSite/AppRunner）＝「the gate IS the listening socket」；
  C1 宿主＝单端口 BaseHTTPRequestHandler＋ThreadingHTTPServer＝无虚拟端口 site 面
  ＝门开态＝注册表内健康标志（TCP 层探活唯一判定）＝问讯腿读标志＝闭态零委托。
  零新监听套接字／零新环／零新线程律随迁（巡检一拍＝`patrol_once`＝消费侧启动权）。
- 跨域直呼三枚处置：`_want_door_lines`＝门语义类不搬（want-face 归属钉）＝
  `ensure_gates(want=…)` 参入口；`_doors_of(_PROF)`＝`doors_of_profile(prof)`
  编译面对位（prof 注入参）；`_profile_refresh`＝消费侧挂点重挂（机制段自足）。
- ws fail-soft 接收形制（格⑥·确认权归 C1＝本票落裁）：内核宿主无 ws 升级面＝
  `/ws` 桥接收形制缺位＝升级请求落穿内核现路径（现势 relay）＝不 raise、不重试、
  不挂巡检（语义逐维对位；桥体不搬＝宿主前置条件具名）。

## 防混三门（纪律①同名异实镜像）

本票「门机制族」≠ `collector_proxy` 既有 `Gate` 族（FIFO 排队闸＝admission 面）
≠ 鉴权 key 闸（keyauth 族）≠ 门语义 want-face（归申报件 `strategy_refs.door_semantics`
＝插件域）——三门语义各归其面；本票零触前两者、零搬第三者。

## 缺省语义与生效窗

- 缺省零注册＝`_DOORS` 空册＝两问讯腿恒缺位＝现势逐字节对等（REG/HOOK 同款律）
  ＝A 侧零换窗配套；门转发腿生效＝C2 插件门注册在岗后（载体②接线另票）＝其时点
  属换码窗工序（权属用户口令）。
- 守卫册＝`tests/selftest_gate_registry.py`（T1–T8·免真机 in-process·exit 0 即绿）。
