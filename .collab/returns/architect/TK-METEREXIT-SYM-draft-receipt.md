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

---

## 回执 append 一笔（注α 续笔＝2026-12-12·勘正裁定落账轮）

- 续笔席位＝arch-metersym1｜续笔基线＝HEAD `fbf6e7d`（出件回执笔当轮现拉）｜代码真源零换码（collector_proxy.py blob `3296b7be…`／1993 行）

**做了什么**：用户两笔勘正裁定以设计件 §六 修订注α append 落账（正文零回改）。α1＝复合 `<day>:<offset>` 推荐作废存档、游标重议为**每册纯字节 offset＋册名＝资源标识**（游标只管续读零日期语义；原甲/乙/丙对比表重做入 6.3，旧乙虚拟全局 offset／旧丙 ts 游标两枝维持否决）。α2＝双流＝既有两册（requests :771／rejects :772/:917＋Recorder 挂载 main :1943/:1950）各自出流、`stream` 参数闭集 {requests, rejects}、各册各游标、不合并禁新造统一流，升格为契约要素（原开放项②消解）。

**「粒度做到位」现读证成新增锚点**：requests 行构造＝:1467-1472（ts 秒级/src/model/key/fp/ip/fwd）＋:1545-1552（prompt/cached/gen/engine_tps/engine_gen_ms/model 覆写）＋:1583-1591（body_truncated/gen_ms/queue_wait_ms/new_prompt/decode_tok_s/CANON_INT setdefault；CANON_INT 面值 :101）＋失败族 :1496/:1553/:1555/:1573/:1576；rejects 行＝:1384-1386（POST 面）/:1671-1674（GET 面）＝{ts 秒级,src,model,key,fp,ip,method,error:401,auth_reject,route}；实册样本直读对键吻合（观测域 data/requests-2026-12-13.jsonl）。结论＝行内 ts＋维度字段闭集齐备＝A 侧按字段筛选零需游标带日期＝用户裁定在 C1 行面当场成立。

**重议后游标推荐一句话**：游标＝每册纯字节 offset 单数值（缺省 0 全量／六格语义全沿／越界 reset 从该 stream 最早在册册重放），册名走请求参数＝资源标识与游标正交，envelope 增一枚 `file` 本批册名观察键（九键＝与 C2 字面差一枚登记为按日分册适配差）。

**开放项现数＝6**（①消费方向-建议收口／③' 册名参数载体形制／④体量键名面值／⑤回拨敞口去重键 (machine_id,file,offset)／⑥端点终名／⑦envelope 九键 vs 八键）。

**纪律自证**：写域＝设计件 append＋本回执 append 两枚；`gateway/**`、`tests/**`、`data/**`、账本、租约零触；真机零触；key/token 零明文入件；claim 登记表零引用＝投递前对账槽行不适用（如实申报延续）。

（append 一笔完）
