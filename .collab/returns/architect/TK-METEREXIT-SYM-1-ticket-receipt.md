# TK-METEREXIT-SYM-20261212-1 开票腿回执（出票席 arch-metersym1）

- 日期＝2026-12-13｜起笔现读＝HEAD `e145837`（git log 当轮现拉）
- 用户裁定在册逐字＝「按此定型开票走全链！」（主理转述 2026-12-13 01:2x）＝定形设计（sha `bc60b4ac6393cf55`·blob `8c84bf18358cb2540bb23210d49dd9ebfb2b87cd`·245 行）获裁通过

## 做了什么

1. 桶位现读对账＝C1 `.collab/tickets/drafts/` 桶在册＝OPS-1211-KEYPULL/KEYSYM 两枚草稿票＝草稿票落位惯例坐实；票号 grep 全枚举零命中＝编号可用。
2. 开票＝票草稿落 `.collab/tickets/drafts/TK-METEREXIT-SYM-20261212-1-metering-exit.md`＝体例沿 C2 姊妹票（四字段自包含/定形/写集闭集/G 系列免真机判据/生效前置/租约呈报/负清单/沿账分立/纪律申明）。
3. 定形要素全部按已裁落票体零新议；开放项六枚按强倾向全部落定＝**候裁面空**（①甲案收口／③' stream+file+since 三参数／④ 2000/1048576 沿 C2／⑤去重键入 EXT 素材／⑥/ledger-metering／⑦九键 envelope）。
4. 写面闭集定形（现读）＝`gateway/collector_proxy.py`（do_GET 局部径一枚＋正向游标读函数一枚＋config 门/体量＋envelope 装配，估 ≤80 行）＋`tests/selftest_meter_exit.py`（新守卫册一枚，命名沿仓内 selftest_*.py 族）＝两枚 exact。
5. 引用精度勘正一枚登记＝设计 §一-1/回执所引 Recorder 挂载行 :1943/:1947/:1950 → 票面现读实名 **:1936/:1940/:1943**（登记级＝语义零变＝后续守卫/租约以票面值为输入；设计正文零回改＝append 轮无必要，票头勘正行在册即可对账）。

## countersign 对钉

- 效力值＝**`1054e91547be881a`**＝sha256("TK-METEREXIT-SYM-20261212")[:16]（主理白纸「沿此不重签」＋设计 §五-5 出件笔现算两处成对）。
- 登记级照登＝含顺位后缀现算值 sha256("TK-METEREXIT-SYM-20261212-1")[:16]＝`456a01807567686e`（C2 先例正式值含后缀＝若签核席复核对钉按此勘正＝票头白纸在册）；不重签。

## 写面闭集清单（呈报）

```
gateway/collector_proxy.py        （exact·单文件代码面）
tests/selftest_meter_exit.py      （exact·新守卫册）
```
零触点名＝Recorder 写段全族/行字段构造/三闭集（_AUTH_401_BODY·_AUTH_ALLOW·_PROBE_ALLOW_ROUTES）/keyauth.py 全件/两既有读面/Gate/转发段/paths.py/keydist 腿/data/**。

## 完工态

- 票草稿 sha256[:16]＝**`efe23f0a5319dfea`**（`.collab/tickets/drafts/TK-METEREXIT-SYM-20261212-1-metering-exit.md` 落笔现算）。
- 候 QA 票前复核（主理派 QA 席）；租约未请未签注；账本零手写。
- 纪律自证：`gateway/**`＋`tests/**`＋`data/**` 零改；真机零触；key/token 零明文入件；claim 登记表零引用＝投递前对账槽行不适用（如实申报）。

（回执完）
