# 回流件 · ISSUE12-REPLY-v6 起草（工程师席）

- 起草席：工程师席（issue12-reply-v6-draft，串行单席）
- 日期：2026-12-30
- 性质：只起草 append-only 新件 v6 与本回流件。零改生产代码/配置/申报面/测试件，零进程操作，零 HTTP 提交，零 git 写，零 GitHub 写，零投递。v5 / v5-FOR-POST / v4 / v3 字节一律未动。
- 工作仓：`C:/Work/Projects/token-ledger-proxy`，HEAD `9f562992db280af9b331d96dcdfc6cc6710657e2`（现读一致）。

## 落盘产物

| 件 | 路径 | 行数 | 字节 | sha256 |
|---|---|---|---|---|
| v6 全件 | `.collab/outbox/ISSUE12-REPLY-20261229-v6.md` | 98 | 16,581 | `a40e95f279aceef3f173db5f2dc9afb581479a9de66c322064d86dc5a990c070` |
| v6 拟发段（`^---$` 分界后，含 `# 拟发正文` 标题行） | 同上 L18–L98 | 81 | 13,411 | `5d3695413ebbb1093886532d91643e9006f2028224258f864f9759b7f92fd053` |

## 输入件现读核对（起草前逐一复算 sha）

- v5-FOR-POST：55 行 / 7,841 B，sha256 `74df11a04078c63981a5bb5b51ebd313ccca85560c8b09e8a6266b6bf0016077` ✓ 与派单一致
- v5 源：89 行 / 16,090 B，sha256 `4616ddc69d17aba5243febbbbb12a71613ede6d29eeb7cabf943b6233ccd4242` ✓
- 对策件：193 行 / 25,391 B，sha256 `ea1358e3234ffa01140fa72a6ca4ffe215dbb7963383d1d53d2f3299a276e948` ✓（§⑥ E / §⑦ F 全读）
- 复核件：191 行 / 38,161 B，sha256 `af34e826706718da6afebb6baaff48a4a6a857285902f59b18566aae8a539c56` ✓（必改 M-1/M-2/M-3、§④、§⑤ 全读）
- 取证件：133 行 / 20,167 B，sha256 `a3ac26a3cbd47fb11a8c6997b1f726e9649561420fc3b221607b4963a007443c` ✓
- 查收报告：190 行 / 25,364 B，sha256 `bdf3711c6d38056eab23f1546d21d3c1824dba93f51503af4c7602eb4d05cfb1`（派单未给值，起草席现算）
- 原始 API 缓存 N1：comment `8180359451` 全文逐字现读，body sha256 `1b22b6b97fb1bbd97345cc260ed9f14af7dcbffb5322b319e92a47c8bc73bda9`（与查收报告 §② 一致）；节点 461 `filename_prefix="image/Qwen_image_2.1"` 原文在场（N1 §三 L38）

## diff 自证（方法与结果）

方法：拼装脚本 `.scratch/ISSUE12-REPLY-v6-draft-20261230/build_v6.py` 从 v5-FOR-POST 字节数组按行号程序化抽取保留段（不手工转录），写后独立 Python 脚本逐行比对 + `difflib.unified_diff` 全量 diff 审阅。

- **保留段逐字节相等**：v6 拟发段前 35 行（标题＋订正段＋修复三件＋三问 ①②③ 答复）与 v5-FOR-POST L1–L35 逐行相等（`body[:35] == v5[:35]` 为真；两段 sha 均为 `16c5e0d57a089e2c134fb3307754279cda26243f280281a6e5a7d93d8aceab09`）；未完事项 1（mode 覆盖）行与落款行逐行相等。diff 中保留段零 `−` 行，确认未润色、未改写。
- **改写段**：① 未完事项 2 拆为两条——（a）registry-status HTTP 腿待持凭复打（承 O-5 原文）；（b）提交面 200 受理已由 A 侧活体自报（comment `8180758554` §1.1，归属 A 侧读数），不再表述为待复打，并维持区分声明；（原段 §四同形复验与 §四.1 消除判据转述承 v5）。② 索取节改为残余索取三项（端点口径确认 / 请求头 User-Agent 与来源 IP / 客户端版本·提交工具与重试次数），明示 ①④⑤ 已收。③ 三问 ③ 答复后补一句：200 受理已由 A 侧同形发证实，准入闸取全部申报实例并集的判定不变。
- **新增段**（顺序）：403 消除确认（采信 A 侧自报、时点与 8080 启动 16:05:09 +08:00 序关系相容）；端点口径澄清（事实层四点）；贵方三问答复——三问 ① 给值（异常节点 461 / 全量异常文本首行 / V 段·3001 双面互证，并订正 N2 §五 `status.messages` 前提：门面 `status` 无 `messages` 键）；三问 ② 规则层给值（网关 `uuid4().hex` 生成点、宿主原生 `/prompt` 独立生成、1:N、无派生、直连段宿主取 history 姿势）；三问 ③ 给值（C 侧 `_wait` 单帧 `[:200]`＋`repr` 与 `_named_close_stub` 最终 `[:200]` 主封顶、A 侧再封顶、取全量走段宿主直连/账本 `error_head` ≤512、无须放宽）；终态 failed 断点（我方独立判定：排除准入/形状/权重/提交拒/超时层，断点在段宿主执行窗内）；filename_prefix 责任面（A 侧提交图谱原文、C 侧逐键未改写、C 侧不揽责、请 A 侧修正、「图谱正确」判词射程限准入面）。
- **锚点纪律**：新增段只引函数名/语义描述与复核件勘正后的值；拟发段新增行无裸行号锚（`[:200]` 为封顶切片字面值，非行号；未完事项 1 中 `:801/:901/:990` 为逐字节保留的 v5 原行）。承重断言（时点、prompt_id、node_id、异常文本、图谱 sha `5fe72dda…`）逐字对输入件。
- **凭据红线**：拟发段全文零明文 key/token，无 `Authorization: Bearer <明文>` 形；索取项只写指纹/前后缀占位口径。

## v5 施工前后 sha 不变佐证

起草前与写后两次 `sha256sum`：

- `.collab/outbox/ISSUE12-REPLY-20261229-v5-FOR-POST.md`：`74df11a04078c63981a5bb5b51ebd313ccca85560c8b09e8a6266b6bf0016077`（前后一致）
- `.collab/outbox/ISSUE12-REPLY-20261229-v5.md`：`4616ddc69d17aba5243febbbbb12a71613ede6d29eeb7cabf943b6233ccd4242`（前后一致）

## 元数据段口径

沿 v5 形制：状态头「未发」；`fact_review` / `commitment_review` / `outbound_review_report` 标「待复审（v6 尚未过 QA 双审）」；`claims` 标待双审后回填（注明承 v5 C1–C13 不变与新增承重断言清单）；`authorization` / `send_channel` 标「待回填」。唯一新增为 v6 修订说明行。拟发段不夹元数据（`^---$` 分界唯一，位于 v6 第 17 行）。

## 结论

v6 起草完成，落盘即停。**须重新过 fact + commitment 双审与外发门回填，方可投递**；本席未投递、未发 GitHub 评论。
