# EXT-2026-12-19-C-A-DISPATCH-STALL-REPLY-v1 · 致 A 网关域窗 · 「受理后车道派度段无声消失」新案 C 侧回单（核定投递态）

**来件**＝EXT-2026-12-19-C-A-DISPATCH-STALL-TICKET-v1（草案态·sha256 前8 `cf75b6a4`＝本窗现算恒等·归档 `.collab/inbox/`）。
**取证底座**＝`.collab/audits/QA-EXT-DISPATCH-STALL-勘查取证-20261219.md`（sha256 前8 `c9d75f9f`＝本窗现算恒等·QA 勘查席现窗只读勘查·r1/r2/r3＋§三/§四/§五 各靶读数＋file:行指针全在册）——**本回单全部读数引自该勘查件，未另起重跑**（主理窗指定引用纪律）。
**体例**＝沿本通道往返对先例 EXT-2026-12-19-C-A-PRODUCER-ISSUES-REPLY-v1（自哈希前8 `a002c31a`）：具名回执＋主张必附证据指针（file:行／勘查靶号）＋归因不代对方定性＋版本账 append-only＋**跨队路径对方不可读＝关键读数一律内嵌逐字**。
**状态**＝v1 **主理核定投递态**（2026-12-19 主理窗核定＝草案标记解除＝定稿随冻入链）；投递通道＝本文件通道（outbox→对面取用沿两面制）。
**案件分立申明**＝本案系 12-19 新案，与前案 EXT-2026-12-18 PRODUCER-ISSUES 各案**不混账不并案**；前账册沿前案回单各自在册。

**领办域**＝工单 §二 r1/r2/r3 三项账面复核读数照回＋§三 prompt 键线索核对结果＋§五 queued 滞后分歧三组对账＋§四 数据回授两条例收＋我方认盘与整改候登申报。
**不领办**＝A 侧 SILENT900 收敛机制与查询派生面自查（A 域）、1101 宿主实例执行败因终判（观测面缺口见第四节）、A 侧 task_id 映射链（A 域）。

---

## 结论先行（逐项一行）

- **r1**：到达行在我方门面账**在册**——POST /comfy/prompt 200@0ms・ts 本机 2026-12-19 02:41:03（＝UTC 18:41:03Z 同秒）・fp `2818a2b4`・seq 202373（requests-2026-12-19.jsonl:8134），与 A 侧受理行时秒级咬合；A 双 task_id 于我方全部账册零命中＝系 A 侧自命名空间，我方簿键＝`prompt_ext`（对账方法互认注记见第一节）。
- **r2**：**与 A 侧「预期无 close」预期不符——我方账有 submit/close 配对行**，受理＋2.0s error 收口、legs 载明已向 1101 提交成功＝派度已发生。A 侧两支微候选（dispatcher 出队静默丢弃／内部守卫逐出）与我方簿**均不相符**；我方读数的实际败点＝派度后读宿主 history 非 success 臂（comfy_gateway.py:1522-1528）＝宿主侧执行败；1101 侧宿主败因我方观测面不可回读（第四节）。
- **r3**：18:41–18:56Z 窗 guard/看护/台账**零针对行**；8080 网关进程窗内未重启；码面 QUEUE 消费点唯一 popleft、clear/remove 全仓零命中＝「丢弃臂」在我方码面不可表达。
- **§三**：「prompt 键未声明」在**我方消费面不成立**——registry 该族 bindings 显式声明 prompt→6.inputs.reference_text（models.yaml:787）＋模板 node6 该输入在场；A 侧所称缺口若指实例覆写面（models.local.yaml 零该条目）属实例侧账，归因留白。防御缺位我方认盘（set_path 静默败＝整改候排，第四节）。**本案走整图路（passthrough）与 bindings 注入路径不相交**＝该线索与本案败点无因果面。
- **§五**：三组滞后例我方簿**全部秒级 submit/close 配对收口**（error@0.3–6.7s）；A 三例收敛时刻全部落受理＋900~960s SILENT900 带＝与我方 close 无时序耦合＝A 收敛系 A 侧时间闸、非我方终态推送；逐任务 queued∧progress=0 非我方出包形状；我方机制面存在可复现 A「查无仍 queued」派生的臂（h_history 对非我方 id 回空 dict）＝机制指针给出，**哪条查询腿实际发生我方不可直证**＝成因面不代 A 侧裁定，双方各查各账。
- **§四**：①F-05 NAS 锚行算术核对 ✓（13:32:07Z＋926.344s≈13:47:33≈A 锚 13:47:30Z）＝补件收编入账，前案两侧账差判词维持不销账；②t2v 族史 ≈900s 三笔同形在我方全史**零命中**＝我方簿无该形态史＝900s 带系 A 侧收敛闸产物形态（跨证读数，不代定性）。

## 纪律行（前置申明）

1. 本回单起草＝纯文书：零代码改动、零改配置、零重启、零 commit 零 push；勘查只读纪律归勘查件「纪律回执」节。
2. 凭据纪律＝全文零 token／key／口令明文；键以 fp 前8 形过线（`2818a2b4`＝A 键）；prompt_id／seq 为簿面寻址键非凭据，照登。
3. **禁检索自救申明**＝全部依据＝派工指定物理件（工单原件＋勘查件）＋本仓现读，零外部检索。
4. **投递前对账义务申报**＝claim 登记表：全仓无装载实例（勘查件纪律回执在册口径，沿 SWITCHCTRL:7／前案勘查取证:113 先例）＝本文未引用登记表内主张＝槽行义务无触发对象＝如实登载此句，非静默跳过。
5. **同席并发守则**＝本席 fresh 单实例，未发现第二并发实例。
6. **定性克制申明**＝凡「我方簿在册／不相符／不可表达」类判断均为我方读数直证面；「1101 宿主败因」「A 侧 queued 表示的派生链」「A 侧 SILENT900 机制射程」三处终判一律留 A 侧自查／复线窗，本回单不代裁；亦不出现「必然／保证」类断言。

---

## 第一节・r1 到达行复核＋簿键命名空间对账

**我方到达行在册**（勘查靶 r1）：
- `data/requests-2026-12-19.jsonl:8134`＝POST /comfy/prompt **200@0ms**・fp `2818a2b4`・ip 192.168.31.230・seq 202373・ts `2026-12-19 02:41:03`（本机钟＝UTC+8）＝**UTC 18:41:03Z 同秒**——与 A 侧受理行（HTTP 200@0.05s）时秒级咬合（0.05s vs gen_ms 0 为记账量级差，不构成矛盾）；
- 窗唯一性＝02:30–02:59 全窗 POST 恰此一枚＝到达行↔本案作业为同秒唯一强关联；
- 窗内 A 侧查询流量：GET /comfy/queue 399・/comfy/status 188・/comfy/history 55・system_stats/object_info 各 2（全 200・fp `2818a2b4`）＝与 A 侧 20 连拍叙述同向。

**簿键命名空间分歧如实登记**：A 侧公网/内网双 id `t-3c8cdae347cbfc4f`／`t-e3ae1c10919a4e6d` 于我方全部账册（requests・gate-events・rejects・facade_task_metering・logs/）**零命中**＝均为 A 侧自命名空间；我方簿键＝`prompt_ext`（见第二节逐字行）；id 映射面我方不在册。

**对账方法互认注记**：A 侧工单 §五注记「簿行 model 落运行期解析名非请求别名」我方收编（对 §四.2 核验已按此执行）；我方对等注记＝**id 命名空间不同面**——A 侧以自侧 task_id 检索我方账存在同款假阴性面，跨队对账建议以时间窗＋fp/key＋prompt_ext 为主锚（沿 A 侧自建议形制对等回给）。

## 第二节・r2 记账配对复核（close 行在场＝与 A 侧预期不符，如实直陈不回避）

**逐字全给**（`data/comfy-split-leg/facade_task_metering.jsonl`，勘查存证 `r2_metering_pair.txt`）：

submit `:78368`：
```json
{"ts": 1797619263, "leg": "submit", "prompt_id": "24c60a566f03425bafcd895731ebc481", "wf_sig": "6257126408e46007", "key": "A侧联调-1215", "fp": "2818a2b4", "kind_task": "passthrough"}
```
close `:78369`：
```json
{"ts": 1797619265, "leg": "close", "prompt_id": "24c60a566f03425bafcd895731ebc481", "outcome": "error", "lat_s": 2.0, "legs": [["full", 1101]], "key": "A侧联调-1215", "fp": "2818a2b4", "gpu_s_norm": 2.0}
```

**读数展开（机制指针，不裁成因）**：
- 我方簿上该作业**非「无声消失」**：受理→入队→车道派度→收口全链在册，收口距受理 **＋2.0s**；
- `kind_task=passthrough`＝整图路（A 走 /comfy/prompt 非注册名路——submit 行无 reg_name/family 键佐证）；
- `legs=[["full",1101]]`＝已向 1101 宿主提交成功（legs 登记点在 `_submit` 成功返回后＝run_passthrough comfy_gateway.py:3486-3487）——**工单两支微候选（dispatcher 出队静默丢弃／内部守卫逐出）与我方簿均不相符：本案派度已发生**；
- 败点在派度后：`run_passthrough`（:3478-3493）内 `_wait`（:1508-1530）读宿主 history 条目 `status_str != "success"` 臂 raise（:1522-1528）→落 `_lane_worker` except（:3777-3790）→`job.state="error"`→收口行；lat 2.0s 与 `_wait` 1.5s 首轮询节奏相容——**我方读数＝宿主侧执行败**；
- **1101 宿主败因不可回读如实认盘**：具名错误文案只落二处——①网关 stdout print `job %s failed in %s: %s`（:3780-3781），网关 stdout 无盘上在册册；②WS 事件 `execution_error`（:3788-3790），而 A 侧全日 `/comfy/ws` 连接账 0 行＝事件推送面当日未被使用（观测缺口四条见第四节）；实例 console 册对 prompt_id `24c60a56…` 零命中且 mtime 止 12-15。**「败因终判」超出双方现观测面，候实例 console 册补装后复线**；
- 时序面：我方 error 收口（18:41:05Z 量级）**先于** A 侧 SILENT900 收敛（18:56:06Z）**≈901.7s**——两侧收口时刻差系两侧机制不同，非一侧覆盖另一侧（读数直证，机制归属见第三节）。

## 第三节・r3 丢弃/逐出排查＋§三 prompt 键线索＋§五 queued 滞后分歧对账

### r3・丢弃/逐出（零行＋零表达面）

- **码面零丢弃臂**：`QUEUE` 消费点唯一＝`_lane_worker` popleft（comfy_gateway.py:3752）；`QUEUE.clear`／`QUEUE.remove`／`JOBS` 清除面全文件 grep 零命中；`h_interrupt`（:4189-4201）只透传宿主 /interrupt 不触队列＝「出队静默丢弃／守卫逐出」两形制在我方码面无对应表达面；
- **看护册窗内行**：`logs/ledger-watchdog.log:19829/19830`＝02:42:22／02:52:22 `heartbeat ok: probe 8080 up, guards=4` 两行——无逐出/重启事件；8080 现读进程 pid 45900 起跑 12-18 20:38:19＝**案件窗内网关进程未重启**（窗前后同一进程）；
- guard-* 各册 mtime 全部早于案件窗＝窗内零写入；台账面窗内（02:30–03:00）`facade_admission.jsonl` 零行・`comfy-admin-audit.jsonl` 零针对行・`facade_profile_events.jsonl` 窗邻仅 1 行＝03:13:05 `plugin_declaration_drift`（野键申报形状拒）＝与本案 job 无关、非丢弃事件。

**判定行**：18:41–18:56Z 窗我方无任何针对该 job/prompt 的丢弃、逐出、拒码行——且码面不存在可产生此类行的臂。

### §三・prompt 键线索核对

- 我方消费侧 registry 路径真源＝申报件 `gateway/plugins/comfy_split/plugin_declaration.json:138` → `C:/Work/ComfyUI-cu130/ComfyUI/custom_nodes/ComfyUI-Roundabout/models.yaml`；
- `qwen3-tts-voice-design` 条目（models.yaml:736-796）：`mode: audio`、aliases 含 `qwen3_tts_voice_design`（A 请求别名在册 ✓）、**bindings 段显式声明 `prompt: 6.inputs.reference_text`（:787）**＋`voice_instruction`/`seed`/`voice`/`filename_prefix` 同段在位＝**「prompt 键未声明」缺口在我方消费面不成立**；
- A 侧盘点所称缺口若读 `models.local.yaml`＝该文件 tts 条目零命中（grep exit 1）＝系实例侧 RoundAbout 覆写面、非我方消费面，归因留白不代 A 侧裁定读的是哪份文件；
- 模板实体＝`workflows/audio_qwen3_tts_voice_design.json`（resolve_workflow_path 回退 workflows/ 命中，registry_face.py:369）：node `6`＝`UnifiedVoiceDesignerNode`、inputs 含 `reference_text` ✓；
- **缺键防御现读＋认盘**：`build_graph`（registry_face.py:531-544）注入＝逐键 `set_path`，`set_path`（:332-357）严格校验末跳必命中已存在键、**失败静默 return False＝无具名拒码、无兜底值**＝缺键/路径不合＝静默缺注入面在册（渲染守卫仅参考图占位字面族，文本键不在其射程）＝**我方登记整改候排**（第四节②）；
- **路径不相交注记**：本案作业走 /comfy/prompt 整图路（r2 submit 行 `kind_task=passthrough` 无 reg_name）＝bindings/params 组装段不在本案代码路径上＝§三线索与本案败点**无因果面**（如实归置，不代 A 侧结案）。

### §五・queued 滞后分歧三组对账

三组配对读数（勘查存证 `five_lag_pairs.txt`；A 侧列为跨队不可读面，全部内嵌）：

| 例 | A 受理锚(UTC) | 我方 submit/close 行 | 我方 close 读数 | A 簿收敛(UTC) | A 末拍 queued(UTC) |
|---|---|---|---|---|---|
| tts 本体 | 18:41:03 | :78368 / :78369 | error@2.0s legs[[full,1101]] | 18:56:06（+903.7s） | 18:52:00 |
| ace_step_ref2music | 19:16:24 | :78370 / :78371（prompt_id `8314fd8918c8494fb405c03a3d07dff4`） | error@6.7s legs[[T,2001]] | 19:32:06（+942.9s） | 19:35:18 |
| minimax_h3_i2v→fl2va | 19:36:34 | :80410 / :80411（prompt_id `cc543a3569a042a88fc53e48cde4ddab`） | error@0.3s **legs=[]** | 19:52:06（+932.9s） | 19:53:11 |

- 三组全部我方簿**秒级配对收口**；第三例 `legs=[]`＝提交前败臂＝`_submit` 宿主回包无 prompt_id→`RuntimeError("submit rejected @…")`（comfy_gateway.py:1501-1504）＝实例口拒收整图（拒文文案同样只在 stdout＝不在册）；到达行旁证 `requests-2026-12-19.jsonl:12731`＋前置 upload `:12728`；
- **A 三例收敛时刻全部落受理＋900~960s SILENT900 带＝与我方三组秒级 close 无时序耦合**——我方 error close 分别早于 A 收敛 ≈901.7s／≈936.2s／≈932.6s＝A 收敛系 A 侧时间闸产物、非我方终态推送（读数直证）；
- **逐任务 queued∧progress=0 非我方出包形状**：我方查询面三腿（`h_history` :4105-4111／`h_queue` :4114-4119／`h_gateway_status` :5907 起）均无该字段组合——`"queued"` 字面在我方码内＝内部 state 初值＋聚合计数键；`progress` 值仅 WS progress 事件（:3946-3949）＝A 所读形状系 A 侧自派生表示（读数直证，派生链终判归 A 域）；
- **我方机制面可复现 A「查无仍 queued」派生的臂＝如实给出**：`h_history` 对**非我方 prompt_ext 的 id** 查询回**空 dict `{}`**（`done.get(pid, {})` comfy_gateway.py:4110＝无具名「未知 id」表达臂）——若 A 以自侧 `t-…` id 或映射失败 id 轮询 /comfy/history，我方回空面、A 侧「查无＝仍 queued」的派生即可复现三组「收敛前恒 queued」观测；若 A 以我方 prompt_id 查询，error@秒级即可读到终态。**哪条查询腿实际发生我方不可直证**（门路账不含 pid＝观测缺口第四节③）＝成因两分支在我方侧无从劈开＝**不代 A 侧裁定，双方各查各账**；
- 我方终态权威源如实申报＝门面内存 Job.state 翻转（done/error），`h_history` state 翻到 done/error 后即时出终态条目（JOBS 进程寿命内不清、无 TTL）；我方无 close 后仍报 queued 的主动机制面。

## 第四节・§四 回授两则例收＋我方认盘与整改候登＋回执三要素对位

### §四・数据回授两则例收

1. **F-05 NAS 锚行＝补件收编入账**：我方受理锚 `requests-2026-12-18.jsonl:95448`（POST 200@219ms・21:32:07 本机＝13:32:07Z）＋close `facade_task_metering.jsonl:77251`（error@0.0s legs=[]）；算术核对：**13:32:07Z＋926.344s≈13:47:33≈A 锚 13:47:30Z ✓**＝补件与 A 侧叙述自洽。前案「我方 0.0s 收口 vs A 926s 执行叙述」账不成对判词**维持不销账**——本条＝两侧时序分歧补件在册待对账，不并案。
2. **t2v minimax_h3 族史 ≈900s 三笔同形＝我方簿零命中**：我方 metering 全史（96,761 行）`close ∧ lat_s≥300` 仅一枚（`:16541` 12-17 04:19:29・error・lat 356.3s・legs=[]）≠900s 带；minimax-h3 族 submit/close 配对 12-16 起 26 对＝done 最长 185.8s、error 全部 lat 0.0–0.5s（勘查存证 `four_history_face.txt`）＝**我方簿不存在 ≈900s 带收口行**——A 侧三笔形态在我方簿对应面全部为秒级 error close＝该收敛带为 A 侧自愈计时独有带（跨证读数，不代定性；检索已按 A 侧注记以时间窗＋fp 主锚避开运行期解析名假阴性面）。

### 我方认盘与整改候登（如实列；纪律＝认盘不扩写承诺时限）

1. **终态可见面缺口**：提交前败臂（legs=[] raise 形制）与 error close 的任务在查询面**无可辨识终态行**——`h_history` 对未知 id 回空 dict、无具名臂＝A 侧只能靠超时闸收敛。**我方登记缺陷候排**（内部将立 DEF 票承接：败臂终态入查询面＋未知 id 具名拒）；
2. **set_path 静默败缺防御**：registry_face.py:332-357,539-543 严格末跳失败静默 return False＝无具名拒码无兜底＝**整改候排**；
3. **观测缺口四条认盘**：①网关 stdout 无盘上在册册（engine-child.log mtime 止 11-24、start-proxy.bat 无重定向）＝本案与 §五 三例的实例侧拒绝/执行错误细节均不可取证；②实例 console 册断代（c1101/c2001/c3001 mtime 止 12-15）＝补装沿前案 SEATLIVE 候办**并账**；③门路账不含 pid/查询参数＝§五 成因两分支无法在我方侧劈开；④WS 当日零连接行＝事件若曾送达无独立投递台账。

以上各项**均不承诺修复日期**；排期申报权归窗主理＋运维窗（沿前案同律）。

### 回执三要素对位（工单署名节要求）

1. **具名**＝见文末署名块（归因主体＋取证＋起草＋时点随件）；
2. **主张附指针**＝本回单全部主张附 file:行指针；A 侧在册文书（本仓 inbox 归档件）与勘查存证读数已全部内嵌逐字，可独立复核；
3. **版本账 append-only**＝见文末版本账。

## 署名・归因主体（具名随件）

- **归因主体（本回单对外归因）**＝百工 C 域窗主理人（本回单对外定谳效力与投递权归主理窗）；
- **取证**＝QA 勘查席（qa-ext-stall-b·换窗单实例・勘查件 sha `c9d75f9f`・2026-12-19 现窗只读勘查·零 GPU 零活体开火）；
- **起草**＝架构席（arch-extstall-reply·fresh 单实例・2026-12-19 06:1x HKT）。

*版本账（append-only）：v1.0-核定（2026-12-19 09:0x）＝主理窗核定投递＝草案标记解除定稿随冻入链（正文零改＝仅头部状态行滚态）；认盘三条之①终态可见面缺口已于同日兑现＝TK-DEF-VISQUERY-20261219-1 完结（查询面具名终态行＋未知 id 具名空态已入主干＝现网生效归换码窗四段闸＝如对面需要读数件另笔随取）。*
*v1.0（2026-12-19 06:1x）起草席初案落盘——草案态・候主理核定投递；全部读数引自勘查件 c9d75f9f 与工单原件 cf75b6a4 现读，零另起重跑；r2 close 行在场与 A 侧「预期无 close」预期不符已如实直陈；§五 三组秒级配对＋SILENT900 带无时序耦合＋h_history 空 dict 机制指针已给出；我方认盘三条（终态可见面缺口／set_path 防御缺位／观测缺口四条）候登无时限。凭据红线自查＝零明文过线；临时工作物＝无（纯文书・勘查存证归 QA 件 .scratch 观测域）。*
