# TK-METEREXIT-SYM 出件回执（架构席 arch-metersym1）

- 日期＝2026-12-12｜现读基线＝HEAD `d1dc655a387f8af559007e4ac1a46371491a98fe`
- 产出＝`.collab/designs/TK-METEREXIT-SYM-20261212-design.md`（设计先行件草稿＝不开发票／不改代码／不请租约／零真机）

## 做了什么

1. 现读 C1 三件真源（collector_proxy.py 1993 行／keyauth.py 311 行／paths.py 114 行）坐实账本写面、既有只读 HTTP 面、鉴权闸、身份派生腿、开关载体先例，全部带行号锚点入设计件 §一。
2. 对 C2 先例（TK-METERPUSH-20261212 含修订注α）做功能语义级对称核对：消费方向、游标、envelope 八键、env/config 门、身份两键、负清单六条逐位映射，差异处白纸登记（载体差异＝env 门 vs config 键族；凭证形态差异＝FACADE_TOKEN vs API key 族）。
3. 裁关键设计问题五项：①游标＝**复合游标 `<day>:<offset>`**（适配 C1 按日分册写面＝写面零改动直证；否决全局虚拟 offset＝旧册清理漂移风险与 C1 data/ 面 37 日历史册既成现实相抵）；②鉴权＝接线位置复用 do_GET 默认拒闸（沿 /ledger-recent「this placement IS the guarantee」先例）＝零新鉴权代码零新凭证；③身份＝既有 machine_id（:646）＋listen 端口（:647-651）两键派生复用＝零新 env；④开关＝config 键 `meter_exit_enabled` 缺省 false（沿 key_snapshot_url 空＝整腿停用先例），404/401 分立沿 C2；⑤负清单七条对称落位。
4. 票型建议＋免真机守卫格骨架 11 格＋countersign 现算白纸＝`sha256("TK-METEREXIT-SYM-20261212")[:16]`＝`1054e91547be881a`。

## 现读锚点清单（设计件§一全量，此处枚举关键枚）

- Recorder 按日滚动开册＝:130-149（:147 buffering=1；:141-148 跨日换册）；三族册挂载＝main :1943/:1947/:1950
- 既有读面＝/ledger-recent :1682-1686、/ledger-rejects :1690-1695；分页游标/400 三段体＝:754-888（:776-785）
- 接线位置纪律白纸＝:1678-1681、:1687-1689；默认拒闸＝:1665-1677（401 审计行 :1671-1674）
- 鉴权判定件＝keyauth.py auth_ok :258-268／auth_ok_decide :271-288／key_ring :221-255；别名绑定 :98-99
- 身份派生＝:646（machine_id 永不空）／:647-651（vport rpartition）／报文键 :677/:663；单实例律＝lock bind :1910-1913
- 开关先例＝key_snapshot_url 空＝整腿停用 main :1927-1928；env 面仅 upstream_key_env :344/:1405/:1701
- blob 成对＝collector_proxy `3296b7be…`／keyauth `148bc0d3…`／paths `b5047fc3…`；data/ 面实测 82 文件跨 37 日

## 推荐结论一句话

**C1 出口面＝`GET /ledger-metering?since=<day>:<offset>`（A 定时拉取·config 键缺省关·既有 key 闸按位置零新鉴权·身份复用 machine_id＋listen_port 两键·envelope 八键与 C2 逐位对称），游标采复合 `<day>:<offset>` 适配按日分册写面＝写面零改动。**

## 开放呈参项（6 枚，设计件 §附表）

①消费方向（建议票面收口不重开）②rejects 流入否（倾向首发不开）③游标字面（复合单参数 vs 双参数）④体量封顶键名/面值（倾向沿 C2 2000/1MiB）⑤时钟回拨晚写敞口 A 侧承接（入 EXT 素材）⑥端点终名（倾向 /ledger-metering）。

## 纪律自证

写域＝.collab/designs/＋.collab/returns/architect/ 两枚（designs/、returns/architect/ 目录不存在时按任务单授权建目录）；gateway/**、tests/**、data/**、账本、租约零触；真机零触；key/token 零明文入件；claim 登记表零引用＝投递前对账槽行不适用（如实申报）。

（回执完）
