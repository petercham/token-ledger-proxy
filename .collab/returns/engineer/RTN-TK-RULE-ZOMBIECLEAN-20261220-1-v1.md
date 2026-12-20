# RTN-TK-RULE-ZOMBIECLEAN-20261220-1-v1 · 工程师交付签（节点4 真复验批·台账腿既成事实复验）

- 席位＝工程师（柯会码）· ticket-scoped 实例 · 2026-12-20
- 复验对象＝TK-RULE-ZOMBIECLEAN-20261220-1 节点4 台账腿既成事实（主理运行期面经脚本通道完成：26＋2 收口登记行＋4 更正行＋intake 归位）
- 判据＝票面 `.collab/tickets/TK-RULE-ZOMBIECLEAN-20261220-1-zombie-ledger-cleanup.md` 载荷①②③＋裁面 `.collab/architect/裁面-ZOMBIECLEAN-处置-20261220.md` §四合法形制＋验收标准③按臂拆钉读数
- 开窗锚＝HEAD `50fde0c`；追签先例＝CONDCACHE #118／REFLATENT #131
- 本窗性质＝只读复验窗：零走账、零 commit、零改码。本窗现跑 `reconcile-daily.py --repo-root .` 读数 diff=0 → 触发面不 append（跑后现读 `ledger.jsonl` 行数 485 与跑前恒等＝本窗零账本写入自证）。
- claim 登记表引用＝不适用（本件复验对象不引用 claim-commitment-governance claim 登记表内主张＝投递前对账槽行义务不适用，如实申报，非缺槽行）。

---

## 复验清单与逐项读数

### 1. 收口登记行（载荷②-2·裁面 §四合法形制）——相符

- 现读 `.collab/ledger/ledger.jsonl`：ts=2026-12-20 且 action=收口登记 共 **29 枚**＝**26 枚清理行**（ref＝票号全形）＋**2 枚完结票收口行**（`TK-OPS-SAFELOAD-20261220-1` 走账 b1bdf3b9＋MANIFEST 2.83／`TK-OPS-KEYSEED-20261220-1` 走账 4fea8788＋MANIFEST 2.84）＋**1 枚包腿入场登记行**（ref 空置·note 自宣「非本票收口行＝不入 closed 判定」＝J-3 入场笔非清理笔，形制自洽）。
- **26 枚清理 ref 集与 seq=413 呈报行「无在册票据票ID」26 枚具名集逐枚全等**（python 集合比对＝True；含两枚 intake 型租约笔 INTK-0082-ENVREDS／INTK-0115 照登＋note 归因挂 intake 登记面＝票面载荷②-3 随注对咬）。
- 逐字段对读 2026-12-18 先例（CONDENSEG／CONDCACHE／REFLATENT／CACHEON／REGCONSUME／SWITCHCTRL 批·ts 17:11:42）：键形制 `{ts, type=host_ledger, seat_id=lead, ticket_id, action=收口登记, ref, note}` 七键恒等＝先例同形制 ✓。
- 三分定性核对：清理表与票面载荷②-1 具名清单（WATCH/REG/OBS/SEQLEG/HOOK/DAYPROC/ENVFACT/GATE/LLMPROBE/MMDINT/CONSUME/OBSFIX/TERMDOM/EXPVIZ-2/-3/LEGFAC/WDGRACE/NEEDLE/GS4NAME/G4PRIORRED/GWABSORB/GWKEYAUTH/METEREXIT-SYM/INTK×2）逐枚在场 ✓（26＝22 实作票＋2 intake 型＋2 其余零星… 具名全列对读无缺无多）。

### 2. 更正行（载荷③-1·四枚 corrects 具名全等）——相符

- 现读 `correction_registration`（type=写入·payload.event=correction_registration）＝**4 枚**（ts 13:22:11·actor=host-ledger-cleanup（本票具名）），与票面验收格 `grep -c ≥ 4` 相符。
- corrects 串集 vs seq=413 diff_items 四枚 `registration_no_basis` 条目去前缀具名串：**集合全等＝True**（EVTCLEAN-1／HR-20261217-AUXWIN-ROUTE／TK-FEAT-PROVISION-20261217-1／BREGSYNC-1217 逐字全等含 registered 面值）。
- 消费面在场核验＝`reconcile-daily.py` 投影臂 :174/:198 既有 `correction_set` 核销＝现跑 `projection_drift=0`＝四枚更正已被消费核销 ✓。
- 三枚非标状态值面零重锚自证＝states.json 现读三值仍系史实注记面值（`rev-2 更正落账·①④目作废`／`draft·归因前提失效候废案`／`落位完成·P1直证转绿·rev-3已投递`）＝只消不造、值未覆写＝裁面 §三裁定形制 ✓。

### 3. intake 归位（载荷③-2·J-2 主通道）——相符

- `.collab/intake/` 桶现读＝**13 枚** `INTK-<号>-<slug>.md` 命名（0082/0083/0084/0085/0086/0097/0114/0115/0117/0118/0119/0120/0121）＝seq=413 十三枚 `registration_no_file` 漂移号集逐号在位 ✓。
- 配对核＝现跑 `<SOP>/reconcile-daily.py --repo-root .`（intake_pairing 逻辑经脚本本体直跑）＝`intake_pairing_drift=0`；全 ledger 现扫 **`registration_no_file` 零出现**（终态 diff_items=[]）✓。
- 桶建桶＋搬置＝主理运行期面动作（J-2 定案面值「主理运行期面建桶＋搬置」）＝归位＝文件搬置零登记回改；本工程师席窗零触 `.collab/intake/` ✓。

### 4. J-3 包腿五则（reconcile-daily.py 代码面）——相符

现读 `<SOP>/reconcile-daily.py`（SOP＝…/baigong-software-experts/skills/sop/scripts）：

- ①**import 单源**＝`closed_ids()` :87-96＝importlib 动态装载同目录 `lease-issuer.py` 调 `closed_ticket_ids()`（沿 D-65 禁复写判定界）；`lease-issuer.py` :123 该函数实体在岗 ✓
- ②**装载失败保守**＝:95-96 `except Exception: return set()`＝空集＝不剔除＝保守照呈零 fail-open ✓
- ③**具名读数**＝`pair_item_line()` :82-84 配对条目具名串锚＋:349-351 `closed_exempt` 具名剔除非隐藏＋:388-389 `leases_closed_exempt`／`pair_corrected` 入消费读数 ✓
- ④**零自动修账零删行**＝全档无非 append_report 写面（:396 起呈报 append 系既有消费面）；本次清账全程账本零删行（见项5）✓
- ⑤**三态夹具**＝执行窗 seq=459 登记行自亲跑在册（照呈 True／剔除 True／exempt=1／cleared 零触）；本窗两态对读复现＝包腿入场前 seq=457（13:27:42·26 枚照呈在场＝入场前保守态）vs 本窗现跑（剔除后 exempt=26）＝三态中两态账本面存续可对读＋cleared 零触经项5 直证 ✓

### 5. 禁动面自证——相符

- `grep -c '"cleared": true' .collab/ledger/leases.jsonl`＝**0**（清账未用 freeze-unfreeze 核弹形制直证）✓
- `leases.jsonl` 行数现读 **89**＝末行 13:15:09（本票 host 租约实例化笔）＝清理窗（13:19–13:51）零租约行增删；26 枚僵尸票租约行全部仍具名在场（WATCH/REG/GWABSORB/INTK-0082 抽 grep＝4 hits＋项1 二十六枚具名对读成立＝行未删）＝行数不减＝append-only 沿册 ✓
- `states.json` 零手改：mtime＝**2026-12-20T13:51:24Z** 与 ledger 末笔 seq=485（ts 13:51:24·actor=state-transition.py）逐秒对咬＝全部状态变更经脚本通道；`ledger.jsonl` 行数增长（413→485）与呈报/签字/登记笔全量可对读＝无账本外写入痕迹 ✓
- 挂起两枚面值现读＝`OPS-1215-LEASEFLOW-1`／`TK-UNIGW-SUBLEGSW-20261213-1`＝`挂起-收口`（held_from=1）＝J-1 定案面值经 emergency_hold 脚本笔落账（seq=458/459·「人类指令留痕」note 在册）✓

### 6. 终跑读数（现跑本窗·exit 0）——相符

```json
{"leases": 64, "tickets": 45, "leases_closed_exempt": 26, "pair_corrected": 0,
 "projection_drift": 0, "intake_pairing_drift": 0, "diff": 0, "diff_items": []}
```

- `diff=0` ✓／`leases_closed_exempt=26`（≥26 验收格 ✓）／`projection_drift=0` ✓／`intake_pairing_drift=0` ✓／退出码 0 ✓
- 注：`pair_corrected=0`＝intake 十三目经**归位主通道**（文件归位）消差而非经更正核销腿消，四枚更正行只消费投影臂四目＝与 J-2「归位为第一通道、核销腿为归位不能者」定案形制一致（非异常）。

---

## 载荷①七枚现状确认行（非本批复验对象·QA 席真复验批已在册）

CTKEYS／BATPY-1／GATEACCT／OBSFACE／FRAMENAN 五枚现读 state=5（节点5·补签走账链 seq466-485 在册＝QA 真复验批判词件 `.collab/audits/真复验批-ZOMBIECLEAN-20261220.md`＋§5-append P2 定级笔在场＝追签链经 state-transition.py 逐迁落笔）；LEASEFLOW／SUBLEGSW＝挂起-收口（J-1 面值）。本席对 5→完结 尾段不代签＝各签归对应签字席。

---

## 工程师交付签

**工程师交付签＝同意**——台账腿既成事实六项复验全部相符：26＋2 收口登记行形制沿 2026-12-18 先例逐字段恒等且 ref 具名集与 seq=413 呈报 26 枚全等；4 枚更正行 corrects 与漂移条目具名全等并经消费面核销（projection_drift=0）；intake 13 枚归位入桶＝registration_no_file 零出现；J-3 包腿五则代码面逐则对上；禁动面三证俱在（cleared=0／行数不减／states.json 走账全经脚本）；终跑 diff=0／exempt=26／projection_drift=0／intake_pairing_drift=0。节点4 台账腿判＝**通过**。

## 违例自查

- 执行面归属＝26＋2 收口行／4 更正行／emergency_hold 两笔／intake 归位＝全部主理运行期面经既有脚本通道（state-transition.py append／host-ledger-cleanup 具名 actor）完成，居当票 host 租约 `a0d7ae1b`（seat=host·path_globs=`.collab/ledger/**`）射程＋J-2 主理运行期面搬置职权面值内。
- 本席窗零写他域：写出面仅本件 `.collab/returns/engineer/`（本席既有写域·回流件形制）；`.collab/ledger/**` 全程只读；`leases.jsonl`／`states.json`／生产码域／tests/／docs/／SOP 包面／git 史＝零触；本票票体四字段零改；未引用账本外状态源；未检索自救（注入面＝票面＋裁面引用＋账本/代码现读自足）。
- 回流形制＝本件＝回流件模板「完成」型（复验清单＋逐项读数＋签字行＋违例自查齐）＝经 `.collab/returns/engineer/` 落件＝零口头回流。

（RTN-TK-RULE-ZOMBIECLEAN-20261220-1-v1 · 完）
