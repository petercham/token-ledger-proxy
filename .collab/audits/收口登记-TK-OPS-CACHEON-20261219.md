# 收口登记 — TK-OPS-CACHEON-20261219-1（开闸＝缓存开关换值随滚·维护票·微档）

收口时点＝2026-12-19 00:5x（6→完结走账笔 cf7bef03）。登记人＝主理（收口登记＝主理运行期面腿）。

## 一、票身份与承接

- 票型＝维护票·微档减签档（签链三枚＝微档入界自证／工程师交付／full-rollout）；载体＝施工票通道。
- 承接＝两载体收口登记白纸「开闸＝cond_cache.value→true／reflatent_cache.value→true＝另笔人工动作不入本票」两枚在册（CONDCACHE 收口 :58／REFLATENT 收口 :43＋:63）＋手段类归主理自决不呈拍条款。
- 票面 draft＝`.collab/tickets/drafts/TK-OPS-CACHEON-20261219-1-cacheon-gate-open.md`（sha 5e04a7c5·ANCHOR a9a5a15）；开票笔 0fd61dd。
- 落位请改定案型＝架构席戳破主理指令模板 `docs/drafts/` 违例（docs/＝受保护区）＝draft 改落 `.collab/tickets/drafts/` 沿先例＝席位守则行使直证＝入册。

## 二、链账（states 末针 cf7bef03）

| 迁移 | 签 | 走账 hash 前8 |
|---|---|---|
| establish 1→1 dispatch（--micro） | — | fbad09cd |
| 1→2 | 微档入界自证签 | 1b341c9b |
| 2→3 | 微档零签直通 | d8dae929 |
| 3→4 | 开工窗开（租约在册） | f4d777f6 |
| 4→5 | 工程师交付签＋回流四型＝完成 | aa19f8aa |
| 5→6 | 微档零签直通 | b13d1cc9 |
| 6→完结 | full-rollout（QA按声明判据单签） | cf7bef03 |

租约＝1107c23e（三 glob＝declaration＋tests/**＋.collab/returns/engineer/）；显式互斥签注 --allow-overlap 放行（三已完结票租约目冲突照登＝两源判定尾段漂案型沿 b31131a4 先例＝候勘正沿母票收口§六在册）。

## 三、载荷

- 施工一笔＝`159fc24`（amend 随正笔；原 8972bbe 案型见§七）＝三件：
  1. declaration 两枚 value false→true（cap 两节及其余字节级零动＝LF 态 blob 钉 b720d86c→8f2a7347＝票面预测命中·raw CRLF 现值 e609d873≠预测 d2148463＝LF 态钉口径达标零影响）；
  2. termdom 六格改判开闸态读数（K-c0／K-c／K-c1／GL-c0／GL-c1／GL-c）＋新增两枚 flip-back False 回切自证格＝146→148 只增不减＝格名保持＝G-L4 点名册零回改；
  3. parity P1 钉滚现值（随修注旧→新对注沿 REFLATENT 先例）。
- 回执＝`.collab/returns/engineer/2026-12-19-CACHEON-开闸随滚完工回执.md`（回流四型＝完成）。
- QA 判词＝`.collab/audits/QA-CACHEON-节点6-FULLROLLOUT-v1.md`（8301ff9b＝签·无保留·保留项清单空）。

## 四、验收读数（QA 现跑）

termdom 148/0 双解释器恒等＋G-L4 点名臂绿＋parity 55/0×两解释器（P0 闭集恰 16）＋switchctrl 23/0＋守卫族四册恒等（proxy 94/94·registry_consume 46/0·consume_legs 17/17·watch_guard 22/0）零新增红；回退构造性验证＝git show 0fd61dd 态 hash-object 恰 b720d86c＝回退字节级判据成立；话术红线三词代码/docs 域双 exit 1；开闸在场直证＝K-c1／GL-c1 真装载腿读真申报件 True 零 monkeypatch。

## 五、生效面与回退

- 生效面界定＝码面零改动（comfy_gateway blob f7b03ea4 恒等）＋申报面换值经 mtime 热读已入在岗现路（8080 pid45900 起跑 2026-12-18 20:38:19＝消费臂在岗）＝本票非换码票沿 a9a5a15 勘正口径。
- 收益面＝SeedVR2 图片族＋非 H3 族重复素材（两收口兑现面口径逐字不外推）；H3 零命中白纸沿册＝收益闸＝实例侧桥（EXT-2026-12-18-H3LATENTBRIDGE-REQ-v1 a7d7ea3f 候对面表态）。
- 回退＝两枚 value→false 另笔＝字节级回 b720d86c 出厂态（flip-back 两格自证在场）＝不需重启。
- 首周观察臂＝缓存命中／拒存降级读数＝归观察臂另腿（收口登记观察承接面）。

## 六、观察与候登

- 首周命中/拒存读数随 comfy 现场采（应采直证清单沿两载体收口在册＝463c 复投 legs 无 T／cond 二投 T 计数归零／reflatent 二投 encode 零在场＝开闸后首次现场观察即可兼采）。
- `gateway/plugins/.work/` 游离残痕归置候排沿册。
- lease-issuer 两源判定尾段漂勘正候排沿母票§六（本次 --allow-overlap 三度触发＝案型权重再加一枚）。

## 七、纪律案型入账

- 主理指令模板落位违例（docs/drafts/）＝架构席守则戳破改定＝登记；
- 工程席 Git Bash 误用 PowerShell here-string（@'…'@）→commit message 首尾游离 @＝工程席遵纪不擅改已落 commit＋不 push＝主理 amend 随正（8972bbe→159fc24·未 push 前处置＝合规）＝案型入册＝工程席回执如实自报＝纪律正例；
- 开工基线红＝恰预期六枚＋P1＋G-L4 聚合臂＝零预期外红＝票面⑤节现读互证兑现。

（收口登记·七节·完）
