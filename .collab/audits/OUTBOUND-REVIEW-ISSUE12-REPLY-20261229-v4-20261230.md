# 外发交接件规范审查 · #12 回执 v4（OUTBOUND-REVIEW）

- 审查席：QA 席（issue12-reply-v4-qa），2026-12-30 只读审查
- 审查范围：`ISSUE12-REPLY-20261229-v4.md` 拟发段新增节（:75–86）双审（fact_review + commitment_review）＋ 14 条外发交接件规范审查（常设清单 `.collab/audits/OUTBOUND-HANDOFF-REVIEW-RETRO-20261228.md` 第二节）。v3 旧内容已有复审 PASS@issue12-reply-reqa，仅做回归抽核。
- 审查性质：只读审查。零改被审件、零 git 写、零 HTTP 提交、零发帖；唯一落盘件＝本报告。审查方法以现读为准（码面、证据件、审计件逐项现读），不采信转述。

## 一、被审件字节钉死（现算）

| 件 | 行数 | 字节数 | sha256 |
|---|---|---|---|
| `.collab/outbox/ISSUE12-REPLY-20261229-v4.md`（被审） | 88 | 15,395 | `cec1e2982692001cfc86106fcf258b8b03b83ec330e77bcf068c355c48f8a552` |
| `.collab/outbox/ISSUE12-REPLY-20261229-v3.md`（对照） | 74 | 13,125 | `402f183d2b143a0e819c6cf26b98440f1e9c24d9df00851912c0cc1518abd961` |
| `.collab/outbox/ISSUE12-REPLY-20261229-v3-FOR-POST.md`（对照） | 42 | 6,410 | `c8139e1e962742956432226f85c6f35b88cee6c104f107ede89f6c26f21eae43` |
| `.collab/outbox/ISSUE12-REPLY-20261229-v2.md`（A4 链） | 72 | 12,259 | `8cf877dbf0ebb52a032a6ac84da24f35f12b6e60a6d46ed9faf51a241a17507a` |
| `.collab/outbox/ISSUE12-REPLY-20261229.md`（v1 原件） | 71 | 10,941 | `f6705f51b71c1def51d34228e2c6779bb83f164a1acca106393409ffee5271de` |

- v4 与 v3 字节数/行数/sha256 与任务钉死值逐项一致；v3-FOR-POST 同上；v2/v1 与 v4 头部所载一致。v4 末字节为 LF、零 CR。
- 拟发段提取：以行首 `^---$` 分界（v4/v3 各唯一 1 行）之后为拟发段；v3 拟发段 43 行 / 6,410 B 与 v3-FOR-POST 逐字节相同（`cmp` 等价核对：`tail == fp`）。

## 二、diff 完整性（v4 拟发段 vs v3 拟发段）

- 统一 diff 结果：**仅一处新增 hunk**（`@@ -39,4 +39,17 @@`），新增内容为「## 索取贵方实际请求数据（用于端到端复打验证）」一节，落位在「未完事项」两项之后、落款之前（v4 :75–86：标题行 :75、边界段 :77、六项清单 :79–84、用途段 :86）。
- 其余拟发段逐字节相同：订正、三问 ①②③、未完事项两项、落款零差异。无任何非新增节差异。
- 元数据段差异（非拟发段，不随帖外发）属 append-only 增补：v4 修订说明、状态头、外发门字段回填为「待复审」占位——符合任务书预期，投递前回填义务见第五节。

## 三、fact_review（新增节）

### 3.1 边界断言现读核对

- 「装载层拒发发生在读 `models.yaml` 文件时、先于请求图检查、定性不依赖 A 侧工作流本体」：**属实**。现读 `gateway/plugins/comfy_split/split_gateway.py:736` `_registry_weight_face()` 首行即 `registry_load()`（:747），`state is None` 时直接返回 `(None, why)`（:748–749）；请求图/模板检查（`template_for`、逐条 skip :754–767）均在其后。`registry_face.py:245` `registry_load()` 读 `models.yaml`（:278–279 `yaml.safe_load(open(e["models"]))`）并在拒载时打印 `[gateway] registry face rejected`（:320）；`_MODE_CLOSED` 闭集已删，码面仅余注释段 `registry_face.py:63`。故 403 定性（装载层整份拒载）可由 C 侧码面与注册表文件闭合，不依赖 A 侧工作流本体。
- 「读腿已过闸」未被写成「HTTP 腿已放行」：新增节 :77 明确「『读腿已过闸』只证明装载与准入读腿在进程内实证通过，**不等于**贵方实际请求已在 HTTP 腿放行」；全文「放行」仅出现该否定语境 1 次，无「已放行」「已在线」字面。**通过**。

### 3.2 索取清单六项

| # | 项 | 判据 | 结论 |
|---|---|---|---|
| 1 | 请求体原文 / 替代三件（`graph_sha256` + `graph_bytes` + 节点 `id`/`class_type` 清单 + 关键输入键值） | 可核查、无歧义 | PASS |
| 2 | 提交端点 `/comfy/prompt` 或 `/comfy/generate` | 闭集二选一 | PASS |
| 3 | 请求头：`User-Agent`、来源 IP、鉴权方式（只报方式与 key 指纹或前后缀，严禁贴明文 key） | 明示防泄漏口径 | PASS |
| 4 | 响应状态码与响应体原文 | 可核查 | PASS |
| 5 | 请求时刻（UTC）与任务 ID（`prompt_id` / task id） | 时区与 ID 形制明确 | PASS |
| 6 | 客户端版本 / 提交工具与重试次数 | 可核查 | PASS |

- 用途表述限定为只读复打、不改动贵方数据：:86「用途仅限：在修复后进程上复打同形请求，核对是否受理（含 `prompt_id` 且无 403）；**只读复打，不改动贵方数据**」。PASS。
- 三件先行表述自洽：:86「`graph_sha256` + 节点清单 + 响应体三件亦可先行」与清单第 1 项替代方案（`graph_sha256` + 节点清单）及第 4 项（响应体）对应，无清单外新项。PASS。

### 3.3 新增节承重数字/行号/哈希扫描

- 机械扫描新增节（:75–86）：日期 0、行号 `:\d+` 0、16 位以上十六进制 0、PID 0、枚数 0、字节数 0。新增节**未引入任何 v3 旧内容之外的承重数字/行号/哈希**。PASS。

**fact_review 判词：PASS@issue12-reply-v4-qa**

## 四、commitment_review（新增节）

- **索取请求 vs 承诺复打**：新增节措辞为请求——:77「请贵方……提供以下数据」、:86「我方据此先行核对」；复打表述为 C 侧单方动作（:86「在修复后进程上复打同形请求」），未写成 A 侧已承诺提供数据。全文承诺词扫描：`承诺`/`保证`/`一定`/`必定` 均为 0。PASS。
- **未暗示已在线放行**：:77 否定语境、:86 仅核对受理判据（`prompt_id` 且无 403）而非宣称已受理。PASS。
- **未完事项两项未被弱化或矛盾**：未完事项两项（mode 覆盖、HTTP 腿待复打）在拟发段逐字节保留（diff §二），新增节 :77/:86 与之同向（读腿过闸 ≠ HTTP 腿放行；复打待贵方数据）。PASS。

**commitment_review 判词：PASS@issue12-reply-v4-qa**

## 五、14 条外发交接件规范审查（常设清单第二节）

| # | 清单项 | 判据 | 结论 |
|---|---|---|---|
| A1 | 状态头「未发」在位 | v4:4「**草稿状态：未发，审计通过前不得发帖。**」 | PASS |
| A2 | `---`＋`# 拟发正文` 分界唯一 | `^---$` 行唯一 1 行（:33），`# 拟发正文` 唯一 1 行（:34）；拟发段之外元数据不随帖 | PASS |
| A3 | 收件人单一、目标可达 | v4:5 收件人单一 = A 侧 GitHub issue #12，载 A 侧末帖 comment `8175316840`（2026-12-29T05:20:43Z）与被反驳帖 comment `8155868469` | PASS |
| A4 | append-only、旧版保留 | v3（74 行 / 13,125 B / `402f183d…`）、v3-FOR-POST（42 行 / 6,410 B / `c8139e1e…`）、v2（12,259 B / `8cf877db…`）、v1（10,941 B / `f6705f51…`）现算与头部所载逐项一致；拟发段 diff 仅新增一节 | PASS |
| B1 | 零明文凭据 | 拟发段 `gh*_`/`github_pat_` 0 命中，`key/token/password/secret = <值>` 赋值 0 命中；拟发段唯一 32+ 位 hex 为 `current_registry_sha256`/`effective_semantic_sha256`，经 POST-RESTART §6 与 INPROCESS-VERIFY §2 独立重算佐证（见 §六） | PASS |
| B2 | 零占位词、零未替换 `〔…〕` | 拟发段占位词闭集（`待定`/`暂定`/`待补`/`TBD`/`TODO`/`待确认`/`placeholder`/`〔`）全词字面扫描 0 命中 | PASS |
| B3 | 不可考项未充外部确认 | 拟发段「HTTP 腿待复打确认」「不宣称该接口已在线放行」「活体结果以贵方读数为准」「本轮未取得生产进程控制台日志摘录」均具名未证；新增节 :77/:86 同向 | PASS |
| B4 | 承重断言证据锚点可复核 | 拟发段承重断言回指头部证据落点（码面行号/证据件/审查报告）；本轮新增节边界断言已现读 `registry_face.py:245`、`:278–279`、`:320`、`split_gateway.py:736–749` 命中；回归抽核五项命中（§六） | PASS |
| C1 | QA 内容审计 PASS 先行 | 本报告即 v4 的 QA 双审落盘件；v3 拟发段对应复审 PASS@issue12-reply-reqa（`.collab/audits/OUTBOUND-REVIEW-ISSUE12-REPLY-20261229-v2-20261230.md` 链） | PASS |
| C2 | fact_review 与 commitment_review 双审独立 | 本报告同时载两项判词（§三、§四），出具席 issue12-reply-v4-qa ≠ 起草席 issue12-reply-v4-draft；两项独立判词在同一报告内分节给出 | PASS |
| C3 | 人类 authorization 记录在位 | 常设授权在位（`.collab/audits/OUTBOUND-HANDOFF-REVIEW-RETRO-20261228.md` 勘误注 2026-12-29：`authorization: human:主理用户`，14 条全 PASS 后可直接发帖）；但 v4 外发门 `authorization` 字段当前为「待复审后回填」占位，须投递前回填 | 待回填 |
| C4 | 外发门字段登记 | `outbound_type`/`claims`（C1–C13）已登记；`fact_review`/`commitment_review`/`outbound_review_report`/`authorization`/`send_channel` 当前为「待复审」占位（v4:27–31），须投递前按本报告回填 | 待回填 |
| D1 | 外发交接件规范审查报告落盘 | 本报告落 `.collab/audits/`，钉死被审件字节数与 sha256（§一） | PASS |
| D2 | 外发后回读 EXACT MATCH | v4 未投递 | 不适用 |

**总判词：OUTBOUND-REVIEW v4: PASS**（C3/C4 按规范判「待回填」而非 PASS；14 条中 PASS 12、待回填 2、不适用 1、FAIL 0）。

## 六、回归抽核（v3 拟发段既有承重断言 · 抽查 5 项）

| 断言 | 现读锚 | 结论 |
|---|---|---|
| 三实例各 43 条、并集 43 | `.collab/evidence/REGISTRY-STATUS-INPROCESS-VERIFY-20261230.md` §1：`entry_count=43`（三实例）、`union_entry_count= 43` | 命中 |
| face 51 枚、`fwhy=None` | `.collab/audits/OUTBOUND-REVIEW-ISSUE12-REPLY-20261229-20261230.md` §二 C6：QA 独立现跑 `face_len 51 fwhy None`（拟发段 :46 锚为 QA 独立现跑，2026-12-30） | 命中 |
| 8080 进程 PID 81588 | `.collab/evidence/REGISTRY-STATUS-POST-RESTART-20261230.md` §1：`PID \| 81588` | 命中 |
| `models.yaml` sha256 `725ab5b3…` | POST-RESTART §6 独立重算 `725ab5b35269a21c7ce9d20cb833c5d8fc6a2aa992a54f65d5e239f0fa70ca62`；INPROCESS-VERIFY §2 `current_registry_sha256` 同值 | 命中 |
| `registry_version=null` 初始态 | INPROCESS-VERIFY §2 响应 `registry_version: null`，§2 注释：进程内单调守卫重启复位、从未受理同步，属预期初始态 | 命中 |
| mode 覆盖（基表三枚 `music` :801/:901/:990；生效面仅 `ace-step-1.5-turbo-ref` 为 `music`） | INPROCESS-VERIFY §1:38–40：基表三枚 `music`、local 覆盖两枚为 `audio`，生效面仅 `ace-step-1.5-turbo-ref` 仍 `music` | 命中 |

回归抽核无回退。

## 七、必改项

**必改项：无。**

## 八、外发席投递前回填清单（QA 席不代填）

外发席投递前须将 v4 元数据段外发门字段（v4:27–31）按以下值来源回填，不得由 QA 席代填进 v4：

| 字段 | 回填值 | 值来源 |
|---|---|---|
| `fact_review` | `PASS@issue12-reply-v4-qa` | 本报告 §三 |
| `commitment_review` | `PASS@issue12-reply-v4-qa` | 本报告 §四 |
| `outbound_review_report` | `.collab/audits/OUTBOUND-REVIEW-ISSUE12-REPLY-20261229-v4-20261230.md` | 本报告落点 |
| `authorization` | `human:主理用户`（常设授权） | `.collab/audits/OUTBOUND-HANDOFF-REVIEW-RETRO-20261228.md` 勘误注（2026-12-29） |
| `send_channel` | `approved_send`（仅在 C3 在位后置位） | 常设授权 + 本报告总判词 PASS |

回填后状态头「未发」与 `outbound_type`/`claims` 不变；回填动作属外发席 append-only 修订或元数据原地回填，拟发段字节须保持 `74df11a04078c639…`（v4 拟发段 sha256 前 16 位）不变，投递前再核一次拟发段 sha256。
