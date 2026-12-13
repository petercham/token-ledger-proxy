# 订阅腿 keys_pull·形制与五键基准注记（TK-UNIGW-SUBLEG-20261213-1 S-2）

- 票＝`TK-UNIGW-SUBLEG-20261213-1`（刀二·订阅腿形制并轨＝A6 线程腿→独立进程腿照 keys_pull 形制）。
- 本注记只教形制：**真源只指不搬**——机理码面真源＝`gateway/keys_pull.py`（本票 S-1）；
  在岗线程腿码面真源＝`gateway/collector_proxy.py` :2065-2171（本票零触碰＝换轨另票见下）；
  设计判定件真源＝`docs/unigw-architecture.md`（blob `881aa6f8…`／60 行＝OPS-1213-ARCHREFRESH 刷新后现钉·主理微修单笔随动＝旧钉 185b1fc3/48 漂钉勘正）§六 刀二。

## 一、五键基准（字段名五键基准白纸段＝票 §〇之一照登·终裁甲零迁移）

字段名基准＝DEC-HOST-20261213-KERNEL4-ADJ SUBLEG① 终裁甲＝按照登五键定基准（现名即在产名＝零迁移）。
键名值样例与缺省语义的机器载体真源＝`config.json.example` :18-22（本票零改键名＝票 §③ G3 钉直证）；
语义框真源＝票 §〇之一表＋设计 §六 框。本件不复制字段正文＝防三源漂移。

一句话逐键（只指不搬＝逐键语义与限界一律照 example/码面对读）：
`key_snapshot_url`（供给侧端点·空＝整腿停用）／`key_snapshot_file`（落点·运行树不入 git）／
`key_snapshot_token`（订阅 token 直存值·零入 git/日志/报错回显＝md5 锚人递纪律沿册）／
`key_snapshot_pull_interval_s`（节拍秒·缺省 3600）／`key_snapshot_source_ips`
（间接面判定合取 IP 表＝消费面字段·本腿不消费＝现网 A6 码面零动在册；订阅面非免 key 面＝IPWL-RETIRE 射程外注记沿册）。

订阅校验头名＝`X-Subscribe-Token`（票 §〇之一在册律）：**订阅面与 bearer key 闸两制分立禁混用**——
订阅 token 不进 Authorization 取头序、不入 key 册、不入 key 闸护面；守卫册 T7 机械钉在册。

## 二、载体律方向注记（防混·两仓方向相反白纸）

- **C1 本腿（Q5 甲已裁）＝config 键优先**：`--config <path>` 读 config.json 五键为主
  （`paths.load_config` 复用＝票面点名允许）；env 族 `KEYS_PULL_URL`／`KEYS_PULL_TOKEN`／
  `KEYS_PULL_DEST`／`KEYS_PULL_INTERVAL_S` 只在对应 config 键缺位时兼容回落。
- **C2 侧（comfy-split-gateway/gateway/keys_pull.py docstring 现读）＝env 族六枚为主载体**：
  `KEYS_PULL_TOKEN`／`KEYS_PULL_TOKEN_FILE`／`KEYS_PULL_INTERVAL_S`(60)／`KEYS_PULL_TIMEOUT_S`(10)／
  `KEYS_PULL_BACKOFF_MAX_S`(600)／`KEYS_PULL_DEST`——按票 §〇之一对位注记（Q5 甲已裁）降为
  **兼容回落层**语义仅指 C1 侧；C2 仓自身载体律零改动（C2 仓零写＝形制参照只读引用）。
- 缺省值差异一行：C1 节拍缺省 **3600**（五键基准沿现腿 :2157）vs C2 缺省 **60**——不可互相套用。

## 三、换窗纪律（权属用户口令·非码闸）

- 在岗线程腿（collector_proxy main :2200-2201 挂载＝`key_snapshot_url` 非空即启）与本独立进程腿
  **二择一启动**＝禁同窗双跑（双跑最坏＝同内容重写 mtime 抖动＝幂等原子写无数据危害，
  但观察行与 mtime 语义会混＝纪律面封堵）。
- 换轨动作（停在岗线程腿＝`key_snapshot_url` 置空＋改启本腿）＝**不属本票**＝
  DEC-HOST-20261213-KERNEL4-ADJ SUBLEG② 终裁甲＝另立薄票＋用户口令窗；
  新腿启动载体（bat/计划任务/guard_services）归运维窗笔权属沿册，本票零接任何启动链。

## 四、受守可选形制（样例不落 example 防扩面）

本腿可选注册进 `config.json` 的 `guard_services` 一条目即得 TCP 免守／进程在场判定待遇
（沿 watch-guard 契约引用制＝`docs/watch-guard-contract.md` §2 条目字段闭集只指不搬；
无监听端口的进程形态条目语义照该契约对读）。**样例不落 `config.json.example`**＝防扩面
（票 §②S-2 白纸）；注册属运维窗笔，权属用户口令。

（注记完＝五键基准表只指 example :18-22＋设计 §六 框；C2 env 族对位表见 §二；
换窗纪律 §三；受守可选 §四）
