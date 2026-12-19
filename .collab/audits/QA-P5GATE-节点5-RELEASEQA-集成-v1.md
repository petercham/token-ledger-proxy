# QA 节点5 RELEASE-QA 集成签 · TK-FEAT-P5GATE-20261219-1（一签承载 release-qa签＋集成验收结论＋引用继承三签面）· 2026-12-19

- 席位＝QA 新鲜窗（qa-p5gate-n4＝本票节点4 验收席同名续窗·**节点5 签面不复用节点4 结论面＝不自写自判＝节点4 判词 `fbb3f152` 只作引用继承件哈希对拍、其判词本体零复判零背书加码**；本签＝节点5 签字集单实例＝沿 DITOUT 先例 `.collab/audits/QA-DITOUT-节点5-RELEASEQA-集成-v1.md` 一签三面结构；REFCONSUME/REFWIRE/CONDCACHE/REFLATENT/VISQUERY 各先例同效）
- 开窗锚＝HEAD `aa96fcc`（〔P5GATE节点4验收〕判词笔）＝**落件窗零滚动复测**（`git log --oneline -1`＝开窗＝落件仍 `aa96fcc`）；`git status --porcelain`＝tracked 零脏＋两枚未跟踪杂物＝`?? nul`（仓根沿清洁窗候办册）＋`?? .collab/product/2026-12-19-P5GATE-节点5产品签-v1.md`（产品节点5 签面已落盘**未入链**＝见取证三.4）；被验发布实体＝载荷笔 `86b0a04`（ANCHOR＝节点3 签齐笔 `4a1cd86`＝链上恰前置·`git log -1 --format=%p 86b0a04` 现读）
- 红线遵守＝**零 GPU 零活体零 key 零重启零 HTTP 发零进程动作**（现网四 pid 零触＝G-7 硬门本窗再证见取证四）；账本（states.json/leases.jsonl/ledger.jsonl）零触零手改；票面零触；`data/**`/两声明册/三载体缓存根/申报面只读哈希零写入；git 零写操作（只读 log/diff/rev-parse/status/hash-object/show）；**零 commit 零 push**＝本签件记账归主理收口笔统一入链（沿 DITOUT/VISQUERY 先例）
- claim 登记表引用申报（席位投递前对账义务＝随件登记不静默投递）＝本票链上零引用 claim-commitment-governance claim 登记表实例件（票头 :14 白纸＋节点4 判词 :9 同判在册）＝槽行义务不适用＝如实登记于本签件头行
- 白纸申明＝本票票型＝功能（states.json `ticket_type:"功能"` 现读）＝零定级格＝ledger seq 290 `grade_confirm:null`＝本签不入任何定级裁面
- 解释器口径＝anaconda `C:/ProgramData/anaconda3/python.exe`（3.11.5）主跑＋`C:/Work/ComfyUI-cu130/python/python.exe`（3.13.11）双跑＝九册两解释器读数恒等＝**全部读数本窗现跑现算＝不复用节点4 回执读数**（节点4 值仅作恒等对拍目标）；会话缺省 python（3.13.14 缺 aiohttp）不入读数沿 ENV-MEMO 口径
- 行尾制＝本件 LF（audits 面现制沿 DITOUT 同判＝`git ls-files --eol` 现读本票链五枚签件均 `i/lf w/lf`）

---

## 签面 · RELEASE-QA 集成签 ＝ **可签（5→6 判定成立·离线判据面口径）**

**签声明：P5GATE-20261219-1（Pro5000 同卡对门面互斥闸＝`_lane_worker` popleft 前置判定＋同卡 uuid 现算＋aux 归属挂记＋transition 一行制归因＋申报附挂节出厂 false）发布态抽核通过——发布实体（载荷笔 `86b0a04` 代码面）自载荷至现窗零代码语义漂移（载荷后链上笔＝判词笔 `aa96fcc` 恰一枚＝`.collab/` 文书面·代码/测试/配置/数据面零笔直证），四关键码三方恒等（comfy_gateway `c541d2da`／declaration.json `447421e4`／declaration.py `58c4029a`／split_rules `2235a0ee` 零滚＝载荷=HEAD=工作树＋parity P1 四钉现跑绿行同值咬合＋P0 恰 16），九守卫册两解释器本窗独立复跑全绿与节点4 值逐册恒等，票 §③ G 系终态确认（节点4 判词在册＋本窗集成面现跑增量），引用继承四枚哈希链现核对拍恒等，回退预案随册可取可算——集成面判定成立＝**可签 5→6**。**（离线判据面口径＝本票现网生效臂归换码窗＝差异如实注见观察节。）

### 取证一 · 载荷后代码面滚动清单现算（git 现读·本席实算）

1. `git log --oneline 86b0a04..HEAD`＝**恰 1 笔**＝`aa96fcc`（节点4 判词笔）＝载荷后全部为判词/签类文书笔；落件窗复测＝HEAD 未滚＝结论零动摇；
2. `git diff --name-only 86b0a04..HEAD`＝恰 1 枚＝`.collab/audits/QA-NODE4-TK-FEAT-P5GATE.md`；`git diff --stat 86b0a04..HEAD -- gateway tests monitor reporting data-defs config.json bootstrap.py MANIFEST.md`＝**空输出**＝载荷后代码面零笔直证；
3. **四关键码三方恒等**（`git hash-object` 工作树＋`git rev-parse <rev>:<path>` 链上现算·居 `gateway/plugins/comfy_split/`）：
   - `comfy_gateway.py`＝工作树＝HEAD＝载荷＝`c541d2da` ✓（父笔 `4a1cd86`＝`c8409144`＝滚值对与载荷笔自宣 `c8409144→c541d2da` 恒等）；
   - `plugin_declaration.json`＝三方恒等 `447421e4` ✓（父 `da5f2bab`）；`plugin_declaration.py`＝三方恒等 `58c4029a` ✓（父 `686cfd18`）；
   - `split_rules.py`＝三方恒等 `2235a0ee`＋父笔同值＝**零滚直证**（禁动面白纸沿票 §②-1 复用腿零扩写）；
   - 随滚测试两册＝termdom `45379283`（父 `d72147ec`）／parity `1b16ebf8`（父 `4d06ff26`）＋新册 p5gate `52db71bc`＝六枚与节点4 判词格2 现算值逐枚恒等；
4. **P1 四钉现跑绿行**＝parity 册现跑「PASS P1 blob pin comfy_gateway.py `c541d2da`／plugin_declaration.json `447421e4`／plugin_declaration.py `58c4029a`／split_rules.py `2235a0ee`」逐枚绿＝钉面值＝链上 blob＝工作树三面合拢；P0 闭集＝「stage=4 of 4, pinned set=16」＋「missing=- extra=-」＝恰 16 枚零新文件；
5. **出厂申报面三方恒等入链现读**＝`plugin_declaration.json` :133-135 `"samecard_gate": {"value": false}`＝工作树=HEAD=载荷同值＝**本票不开闸出厂直证**（开闸＝value→true 另笔归主理排程沿 CACHEON/DITOUTON 案型＝本签零开闸裁面）；
6. **push 冻结面如实登记**＝`origin/main`＝`aa96fcc`＝`git rev-list --count origin/main..HEAD`＝**0**＝判词笔已推冻结在岗 ✓＝本签落件窗链上零未推笔（产品节点5 签笔未入＝归主理走账见取证三.4）。

### 取证二 · 集成面现跑（九册两解释器本窗独立复跑·非引用节点4 读数）

```
selftest_termdom_rename        RESULT: 225 passed, 0 failed    ✓×2（exit 0＝GL-d2 翻正格＋GL-d3/d4 新建格 REFPARSE 滚值在岗＝G-D6 40枚恒等点名臂含 P5GATE 挂记入区随滚绿行「cond-fork region 5013f794＝P5GATE 挂记两点入区随滚」现读）
selftest_comfy_split_parity    RESULT: 55 passed, 0 failed     ✓×2（exit 0＝P0 恰 16 missing=- extra=-＝P1 四钉逐枚 PASS 现读）
selftest_switchctrl            RESULT: 23 passed, 0 failed     ✓×2（exit 0）
selftest_p5gate_samecard       RESULT: 24 passed, 0 failed     ✓×2（exit 0＝新册 P 系 24 枚＝P-7a 调用点闭集＋P-7b 挂卸记先例点位对称形制绿行现读）
selftest_plugin_registry       RESULT: 53 passed, 0 failed     ✓×2（exit 0）
selftest_gateway_status        18/18 PASS                      ✓×2（exit 0）
selftest_facade_route_arm      RESULT: 12 passed, 0 failed     ✓×2（exit 0）
selftest_consume_legs          17 checks, 17 green, 0 red      ✓×2（exit 0）
selftest_seq_leg               8 checks, 8 green, 0 red        ✓×2（exit 0）
```

＝存量三册＋新册（G-0 面）＋邻面五册＝**九册 × anaconda 3.11.5／cu130 3.13.11 两路恒等＝与节点4 判词在册九值（225/0·55/0·23/0·24/0·53/0·18/18·12/0·17/17·8/8）逐册恒等**＝守卫面无衰变＝载荷笔后集成守卫面全绿；现跑 log 留痕＝`.scratch/QA-P5GATE-N5/ana_*.log`＋`cu130_*.log` 十八枚（gitignored 实测沿册）。

### 取证三 · 跨票载荷共存＋状态面/票面现读

1. **同文件多载荷链内含**＝`comfy_gateway.py` 载荷父笔 `4a1cd86` 值 `c8409144`＝VISQUERY/DITOUT 等历票载荷后的现势值（节点4 §〇 链值在册）＝P5GATE 新码段并入现势整体＝共存零互斥＝九册含历票钉族（G-D6 40 枚/G-L6 15 枚函数体哈希）本窗现跑全绿内含直证；`split_rules.py` 本票零滚＝REFPARSE 收口值 `2235a0ee` 恒等沿册；
2. **写域互斥**＝本票写域五 glob（§①）⊆ 租约 engineer 臂 `410953a1`（leases.jsonl :73 现读在岗＝countersign `architect:a98c620d`＝票面值恒等✓）；历票臂各立零混签；
3. **状态面只读现读**＝`states.json` 本票 `{"state": 5, "ticket_type": "功能"}`；`ledger.jsonl` 本票链＝seq **286**（`audit_transition_rejected`·`1→2` 首呈被拒「签字集合缺席」＝机械闸活体直证）→**287**（`1→2`·产品交付签＋架构PRD接收签＋QA可验收性签）→**288**（`2→3`·架构交付签＋QA质量属性审计签）→**289**（`3→4`·架构生成签＋产品范围签＋QA充分性签）→**290**（`4→5`·工程师交付签＋QA审计签·return_type=完成·grade_confirm **null**·actor=state-transition.py）＝`4→5` 在册；**`5→6`/`6→完结` 尚未在册**＝如实登记＝归主理收口笔走账＝非签面障碍；
4. **票面与产品节点5 签现读**＝票面正式桶 `.collab/tickets/TK-FEAT-P5GATE-20261219-1-p5-samecard-gate.md` blob `a98c620d`＝rev-2 定版值＝与租约 countersign/产品节点5 签头行引用三度恒等✓＝票面自排裁后零改直证＝本窗只读零触；**产品节点5 签件已落盘未入链**（工作树现读 sha256 前12 `81eada4fbc65`＝blob 现算 `3aee9aa4`＝席位＝prod-p5gate 同名窗在岗＝其自哈希值随其 SendMessage 报主理沿其件 :108 自宣＝**归主理入链笔**＝本签登记时序前提「产品节点5 签面在场」成立、入链动作归主理＝沿 DITOUT 窗内滚动补注同判）；
5. 回执件 `.collab/returns/engineer/2026-12-19-P5GATE-完工回执.md` blob `b42a35c1`＝载荷笔 message 自宣「回执 b42a35c1」恒等✓（只作对照面＝其自判读数不采信＝独立复跑面见取证二）。

### 取证四 · 引用继承四枚逐枚哈希现核对拍（引用不重开·不重采）

| 引用锚（指令面值） | 本窗现算 | 链上自宣对拍 | 判定 |
|---|---|---|---|
| 节点4 判词 `fbb3f152` | `git hash-object .collab/audits/QA-NODE4-TK-FEAT-P5GATE.md`＝`fbb3f152f3…` | 判词笔 `aa96fcc` message 自宣「判词fbb3f152」＝前缀恒等 | ✓ |
| 可验收性签 `6c7248dd` | `…QA-P5GATE-可验收性签-v1.md`＝`6c7248ddcf…` | 开票转正笔 `f5c4b0a` 自宣「QA可验收6c7248dd」恒等 | ✓ |
| 充分性签 `dcea33ad` | `…QA-P5GATE-充分性签-v1.md`＝`dcea33adf7…` | 节点3 签齐笔 `4a1cd86` 自宣「QA充分性签dcea33ad」恒等 | ✓ |
| 票前复核 `f2275858` | `…票前复核-TK-FEAT-P5GATE-20261219-1.md`＝`f227585870…` | 票面 rev-2 段 :128「自哈希前8 `f2275858` 在册＝红0黄2绿放行」＝链上票面（`f5c4b0a` 入链）引用在册 | ✓ |

＝四枚链引用全对拍＝节点1-3 签集与票前复核面＝**引用继承成立不重开**（各签判词本体零复判）；辅链＝质量属性审计签 blob `975c7429`（`2d6065a` 自宣恒等＝回退面随册引用源见取证六）＋架构生成签 `e5f1a591`／产品范围签 `8c502de0`（`4a1cd86` 自宣）＝签集六枚与 ledger 287/288/289 三迁 signs 全列互证。

### 换码窗冻结名册滚更行（G-7 兑现核验＝**未兑现＝本签登载滚更**）

- **G-7 票面白纸核验**＝票 :73「冻结主干**第七笔候补入册**＝随注观察面＝禁现效外推」＋DECISIONS 落裁笔 :966「载荷入场即第七笔随注」＝**兑现义务＝载荷入场即在名册滚更点名**；
- **现读名册面**＝链上最新名册＝REFPARSE 收口登记 :33「冻结主干**第六笔在册**（CACHEON/DITOUT/VISQUERY/SEATLIVE/DITOUTON/REFPARSE）」＝P5GATE 载荷笔 `86b0a04` message 零该点名＋链上无任何文件把名册滚至七笔＝**随注未兑现＝按指令面由本签登载滚更行**；
- **滚更行＝冻结主干七笔在册**＝`CACHEON／DITOUT／VISQUERY／SEATLIVE／DITOUTON／REFPARSE／P5GATE(载荷 86b0a04)`＝一次换码＋自然重拉＝七笔同入场＝观察臂同窗采＝归四段部署独立票闸候排归主理＝**禁现效外推**（本签只点名不排程＝批次编排不上楼沿 §⑤）；P5GATE 收口登记件落笔时应承此名册滚值（归收口窗核对目）。

### 观察臂随登面（不构成签面障碍·归置登记）

1. **O-1（开关热翻在飞窗残留挂记）＝收口注记路由登记**＝节点4 判词在册（保守向＝多顺延不多放行＝至换码重载自清）＝**路由＝收口登记件随册注记＋后票「卸记无条件」薄修候名归主理裁**（节点4 判词 :51 同判沿册＝本签不擅开缺陷票占串行闸）；
2. **O-3（watchdog 遗留进程）＝清洁窗候办·本窗在岗直证**＝pid **13916** 本窗现读**仍在岗**（cmdline 现读＝`ledger_watchdog.py --config …wd-selftest-ewhrkv4d… --lock-port 43976`＝StartTime 2026/12/19 14:53:29＝工程师 selftest 窗遗留持锁＝锁 43976 与其同键）＝非现网在岗 watchdog（在岗腿另名目见进程表现读）＝**归清洁窗候办扩目**（沿仓根 `nul` 同族＝本席零擅杀零进程动作＝G-7 硬门）；
3. **P5GATE 观察面入观察臂清单**＝开闸后（`samecard_gate.value→true` 另笔）＋换码装载后＝`facade_profile_events.jsonl` 内 `samecard_gate_defer` 事件行数＝**换码窗后观察面读数**；本窗现读＝该账现 20 行中 `samecard_gate_defer`＝**0 枚**＝未开闸未装载态预期值＝防后续引用者把 0 当收益面（收益面白纸沿票 §③）；
4. **随登观察一枚（本窗现读新见）**＝观察账末行 `plugin_declaration_drift`（ts 1797662508）drifts 含「顶层野键 […, `samecard_gate`]」＝**装载面旧码宿主在载荷施工窗热读申报面形状被拒（fail-open 现腿照跑＝T1 注释面在册 :117）＝载荷笔入链后该野键对旧码仍属预期形状差**＝登记级＝换码装载新码后随 check_shape 扩节自解＝非载荷缺陷非现网风险＝归观察臂防误读；
5. 仓根 `nul`＝清洁窗候办在册沿册（本窗现读 `?? nul` 仍在＝零触）。

### 取证五 · 现网零扰动面（本窗现读）

- netstat 现跑＝1101→pid 60096／2001→46504／3001→61160／8787→53688 LISTENING 归属恒等＋**1001 无 LISTENING 行**＋8188/8189 无 LISTENING 行；四 pid StartTime 现读（12/15 14:06:12／12/18 10:56:22／12/18 10:56:22／12/16 03:37:48）＝与节点4 判词格10 值＋回执值**三窗恒等**＝现网门面零扰动直证；
- 门面宿主进程现读＝装载网关面的在岗宿主进程 StartTime＝2026/12/18 20:38 **早于载荷笔时刻（12/19 14:57）**＝**新码未入场任何在岗进程＝未换码直证**＝本票发布实体＝冻结码面（工作树=HEAD）而非现网进程＝上线臂归换码窗（四段部署独立票闸沿票 §③ 白纸）；
- 本窗夹具面＝零（本窗零自跑夹具＝复用面＝取证二守卫册＝全离线桩＝零端口零实例零现网碰）＝G-7 禁重启硬门本签窗自证。

### 取证六 · 回退预案随册（沿节点2 质量属性审计签 `975c7429` 可回退面·回退承诺目标链上可取可算）

- **开关回退臂（甲案唯一在岗口径＝落裁段 :113 乙枝已关）**＝开闸后回退＝`samecard_gate.value→true` 换值回 `false`＝mtime 热读 ≤5s 生效＝**不需重启**＝字节级回承诺态＝G-2「OFF 带＝ANCHOR 带全等」＋G-5 缺位臂三式在册（节点4 判词格5/6）＝承诺态＝载荷前现路逐字节沿册；**现窗出厂值已＝false**（取证一.5）＝现网即便换码入场现行为亦字节级不变＝「换码≠开闸」两态分明；
- **回退承诺目标链上可取可算直证（本窗现算）**＝ANCHOR 承诺态三枚代码 blob＝`git rev-parse 4a1cd86:<path>` 现取＝comfy_gateway `c8409144`／declaration.json `da5f2bab`／declaration.py `686cfd18`＝**可取**（链上 blob 直取）＋**可算**（本窗 hash-object 现算恒等＝与载荷笔自宣滚值对三面合拢）＝回退另笔（git revert 或按值回写）归主理排程段＝本签只证可取可算不执行回退；
- 节缺位臂＝申报节删除＝缺省 false 合法态（check_shape 扩节注释面在册 :402「节缺位/value 缺位＝缺省态合法」）＝回退第三式在码面；
- 三案共同＝回退不需重启或随下次自然重拉＝**不承诺现效时点**（票 §④ 白纸沿册）。

### 机械绿不凑签（席位纪律白纸）

本签输入面＝九册两解释器独立复跑＋四关键码三方恒等＋P1 四钉现跑绿行＋出厂面值三方恒等＋引用链四枚哈希自证＋回退目标链上可取可算现算＋现网四 pid 三窗恒等直证；被验面对象含渲染结果类零涉及（本票验收格全离线夹具面＝活体臂归换码窗白纸）＝无需渲染取证工件节＝如实登记；**本签不以机械绿凑现网生效结论**＝现网生效面显式列为未证（归换码窗＋开闸另笔）＝不以九册全绿外推＝G-7 名册滚更行只点名不排程。

## 席位申报与哈希链（本席现读实算）

- 写域＝`.collab/audits/`（本件一枚＝节点5 一签三面）；代码域/`docs/`/账本/票面/prd-design drafts/两声明册/申报面/`data/**`/三载体缓存根零触（只读哈希零写入）；`.scratch/QA-P5GATE-N5/` 仅现跑守卫册 log 十八枚随跑落位（gitignored 沿册）；git 零写操作；**不 commit 不 push**；
- 同席多并发＝本窗 P5GATE 节点5 签字集单实例（qa-p5gate-prereview／qa-p5gate-n4 各窗已闭＝本席＝节点4 同名续窗＝节点5 不复判节点4 本体＝不自写自判沿册＝节点4 件只哈希对拍引用）；
- 投递前对账槽行＝本件零引用 claim 登记表实例件＝槽行义务不适用（＝头行随件登记＝无自动闸＝人工哨兵口径沿席位卡 D-38 行）；
- 节点6 full-rollout 单签＝**未出**＝须等主理 5→6 走账后续单（形制沿 `.collab/audits/QA-CACHEON-节点6-FULLROLLOUT-v1.md`／`QA-DITOUT-节点6-FULLROLLOUT-v1.md` 先例＝另笔 `.collab/audits/QA-P5GATE-节点6-FULLROLLOUT-v1.md`）。

哈希链（本窗现算 sha256 前12／blob 前8）：
- 票面件 blob `a98c620d`（sha256 `b92863f15c01`＝租约 countersign/票头面值三度恒等✓）
- 节点4 判词件 blob `fbb3f152`（sha256 `51b4ab0a2f95`＝判词笔 `aa96fcc` 自宣恒等✓）
- 票前复核件 blob `f2275858`（sha256 `3287425fa8ed`＝票面 rev-2 :128 引用在册✓）
- 可验收性签 blob `6c7248dd`（sha256 `0bb15076ae61`）／充分性签 blob `dcea33ad`（sha256 `ff7dca2bcd0c`）／质量属性审计签 blob `975c7429`（sha256 `3aa85400964e`＝回退面随册引用源）
- 回执件 blob `b42a35c1`（sha256 `f86a6d658400`＝载荷笔自宣恒等✓）
- REFPARSE 收口登记件 sha256 `fec582237def`（＝产品交付签 :23 引用值恒等✓＝G-7 指向件在岗）
- 产品节点5 签件（未入链如实登）sha256 `81eada4fbc65`／blob `3aee9aa4`（归主理入链）
- 被验码 blob＝四枚三方恒等（`c541d2da`／`447421e4`／`58c4029a`／`2235a0ee` 零滚）＋测试三枚（`52db71bc`／`45379283`／`1b16ebf8`）＋P1 四钉咬合；回退承诺目标＝`4a1cd86` 三枚（`c8409144`／`da5f2bab`／`686cfd18`）可取可算✓
- 租约只读＝engineer 臂 `410953a1`（leases.jsonl :73）在位
- 现场锚＝HEAD `aa96fcc`（开窗＝落件零滚动）＋tracked 零脏（`?? nul`＋产品签未入链两枚）＋`origin/main`＝`aa96fcc` ahead 0＋states.json state 5（功能）＋ledger seq 286 rejected 笔＋seq 290 `4→5` 在册＋`5→6` 未在册＋四 pid 三窗恒等＋1001/8188/8189 无 LISTENING＋观察账 `samecard_gate_defer`＝0 枚（现读）＋pid 13916 在岗（清洁窗候办）＋冻结主干滚至七笔（本签登载）

预检读数行（本件改毕当轮现跑）｜`tests/acceptance/sentcheck.py --target .collab/audits/QA-P5GATE-节点5-RELEASEQA-集成-v1.md`｜读数随 SendMessage 报主理。

（QA 节点5 RELEASE-QA 集成签 · TK-FEAT-P5GATE-20261219-1 · 完·qa-p5gate-n4·2026-12-19·自哈希前8随报）
