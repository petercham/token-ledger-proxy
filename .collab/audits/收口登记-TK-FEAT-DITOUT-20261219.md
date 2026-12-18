# 收口登记 — TK-FEAT-DITOUT-20261219-1（载体三 ditout_cache＝D→V 桥面扣押 DiT 段产出跨请求保温·功能票）

收口时点＝2026-12-19（6→完结走账笔 4df35a73）。登记人＝主理（收口登记＝主理运行期面腿）。

## 一、票身份与承接

- 票型＝功能票·标准签链（节点1~6 全签链·非微档）；载体＝施工票通道。
- 发起＝用户亲笔设计四轮收口（分段工作流 hash＋TE 产出 hash＋DiT 段工作流 hash 对应产出物）；口径收口四则＝完全抽象不认权重不认工作流／权重名天然在工作流 canonical 结构内／同名换血零设防（用户裁「谁有病这么干」）／全链含 seed＝语义安全不触犯 12-18「DiT 结果缓存语义拒绝＝剔 seed 面」白纸。
- 票面 draft＝`.collab/tickets/drafts/TK-FEAT-DITOUT-20261219-1-ditout-draft.md`（sha 116ab338）；开票笔 e51a0b2；票前复核判词 cf01232e（绿10黄0红0）。
- 候裁两枚甲案裁死＝J-1＝declaration 出厂 ditout_cache false／ditout_cache_cap 0（开闸另笔沿 CACHEON）；J-2＝闭集 bridge=="img" 闸（av 面不触）。

## 二、链账（states 末针 4df35a73）

| 迁移 | 签 | 走账 hash 前8 |
|---|---|---|
| establish a65a4d8d | — | a65a4d8d |
| 1→2 | 产品交付签＋架构PRD接收签＋QA可验收性签 | 137ffb58 |
| 2→3 | 架构交付签＋QA质量属性审计签 | 6bfafe1c |
| 3→4 | 架构生成签＋产品范围签＋QA充分性签 | fd9d336d |
| 4→5 | 工程师交付签＋QA审计签＋回流四型＝完成 | 0771e1d3 |
| 5→6 | 产品签＋release-qa签＋集成验收结论＋引用继承 | b50844af |
| 6→完结 | full-rollout（QA按声明判据单签） | 4df35a73 |

租约＝f00060e3（六 glob＝代码四件＋tests 两册＋returns/engineer/）＝台账清理六枚规范收口行后首签零冲突零豁免。机械闸两度活体直证＝seq 218（4→5 拒＝QA审计签缺席＝节点4 独立验收先行律）＋seq 220（5→6 拒＝签名面值「产品节点5签」≠表2-3 面值「产品签」＝改面值即过＝案型入册＝走账签名须照 SIGNSETS 面值逐字）。

## 三、载荷

- 施工一笔＝`74d17f1`（7 files／+1566/−6·开工锚 32665b8）＝七件：
  1. split_rules `ditout_fingerprint` 纯函数（段闭包对原图 g 算＝裁定二白纸＋canonical 五族行 S/V/F/FV/T＋三调用复用体零改＋sha256[:24]＋七型 None 出口清单化）；
  2. comfy_gateway 九腿分立实例（专属锁 _DITOUT_LOCK／tmp+os.replace 原子写／四界回收／前置拒存行／缓存根 cache/ditout_cache/／facade_dfp_ 前缀／{"__v__":1} 版本键＋常量册 TTL 259200/64 枚/8GiB/4GiB）；
  3. run_generic_ab 与 run_generic_tsplit 各两分叉（命中＝保温件复制 input 当发件按名替换＋A/D 整段零提交 try/finally 直收口／搬运段 copyfile 后加拍复制缓存根→store＝扣押腿零新桥节点零新注入号）；
  4. declaration 两枚附挂节 false/0（J-1 甲案出厂）＋形状闸两式；
  5. tests 两臂＝termdom 只增 50 格（148→198）＋G-D6 零触 40 枚 _body3 形制哈希恒等＋G-D8 注入号四臂＋G-D9 话术三词＋载体三 48 枚点名臂；
  6. parity P1 四钉滚更；
  7. 回执＋夹具读数件。
- blob 滚值四对＝split_rules ca941e8b→6a297574／comfy_gateway f7b03ea4→adf1c61f／plugin_declaration.py 34716728→686cfd18／plugin_declaration.json 8f2a7347→98a243f6（LF 态）。
- 回执＝`.collab/returns/engineer/2026-12-19-DITOUT-载体三完工回执.md`（ffc0a6b6·回流四型＝完成）。
- 判词链＝节点4 b3a984da（十二格全绿缺陷红0黄0观察4枚）／节点5 两枚 d130eab8（release-qa＋集成验收结论合一窗沿 REGCONSUME #115 案型）／节点6 3da30eb4（full-rollout 无保留·保留项清单空）。
- 产品签链＝交付签 ad49439c＋范围签 0e0aee32＋节点5 产品签 b58feabe（无条件）。

## 四、验收读数（QA 现跑·节点4/5/6 三窗独立）

termdom 198/0 双解释器恒等（基线 148 零回改）＋parity 55/0×2（P0 恰 16）＋switchctrl 23/0×2＋proxy 94/94×2＋registry_consume 46/0×2＋consume_legs 17/17×2＋watch_guard 22/0×2＝七册 exit 全 0。主判点 G-D2＝命中投提交桩归零＋legs==[B]＋9002 入参名＝facade_dfp_…latent 字面等（QA 自写探针真申报文件装载腿＝零 monkeypatch）。G-D6 禁动面 40 枚三方对拍全恒等（ab56ef68／1099936c 白纸在场）＋28 枚重放归因桶 img17/av6/pt5/h3-0 与票前基线恒等。跨票共存＝74d17f1^ 四枚＝CACHEON 收口值恒等链内含＋三载体三根三锁三前缀（lfp_/dfp_/cfp_）各立互零碰。

## 五、生效面与回退

- 生效面界定＝出厂关闸（false/0 三方恒等＝链上/工作树/装载腿）＋ditout_cache 空根零流量＋全盘 facade_dfp_* 零命中＋data/ 零入仓＝冻结码面入主干即全量（full-rollout 语义与 CACHEON 差异具名界定已入判词）。现网生效须换码＝归四段部署独立票闸（8080 现载旧码）。
- 桥面即时可命中面＝17 枚（ab 12＋tsplit 5）；H3 专属 AVLatentCache 桥路径面扣得到但实装触禁动面 `_run_h3_three_leg`＝沿 H3LATENTBRIDGE（a7d7ea3f）前置候办不混账。
- 收益话术红线＝三词（省重编 VAE／必然免／结果缓存）零正面表述＋命中率不承诺＋「上次算的那个」话术契约行在册（GPU 非严格位级确定）。
- 回退＝ditout_cache value→false 另笔字节级回承诺态（单点关可逆·flip-back 沿 CACHEON 案型）。

## 六、观察与候登（O-1~O-4＋随登义务）

- O-1 parity 册头 :333 过渡值 0097bc82 文案＝**本登记笔同窗已滚正**（795897de→a300e05f 带作废注＝滚正后守卫册复跑 198/0＋55/0 绿）。
- O-2 fp None 计数＝COMFY_ROOT 解析面环境差非码面差（工程席 7 枚逐枚 pid8 重现坐实）＝沿口径。
- O-3 模块级空缓存根＝沿两载体已登记口径。
- O-4 仓根未跟踪杂物 `nul` 一枚＝清洁窗候办（QA 两窗均不擅删＝正例）。
- **规格件 §2.4 载体三注记滚动修票义务转登**（产品节点5 签点名＝义务真源票前复核 O-2＋交付签 §三-4）＝归规格件维护窗随滚。
- 开闸读数轮随窗核＝cap 册（64 条目/8GiB）对大 latent 体积（架构交付签 f185e861 latent 体积册数未推演观察在册）＝开闸另笔 OPS 薄票时随票核。
- 首周观察臂三载体合采＝应采直证清单加一枚 ditout 命中 legs 无 A 行（真实投图任务在场时采）。

## 七、纪律案型入账

- **席位并发冲突自查拦下**＝主理误判 qa-ditout-n4 中断（判词未落盘≠席位死）开出 n4b 第二实例＝n4b 按席位守则「同席禁并发」即刻停手零产出上报＋平台双开补证＝主理裁 C 案（n4 保留续办、n4b 退役）＝n4b 收线确认零触碰＝案型入册＝席位守则行使正例＋主理误判自认（「中断判定须有 UI/平台确证，落盘缺失不构成中断证据」教训随登）。
- 走账签名面值案型＝5→6 首呈以「产品节点5签」被拒（表2-3 面值＝「产品签」）＝改面值即过＝机械闸拒笔活体在册 seq 220。
- 工程席如实登记五枚＝重复块事故去重误删以锚原文恢复（中段态未入链）／tsplit 补加时序滚值＋过渡值作废双形制收敛／夹具单点回切隔离注／fp None 素材清场归因不猜／proxy 首跑一次红心跳时序敏感重跑绿沿 REFLATENT 先例＝全部经 QA 登记项核逐枚判定成立。
- QA 席位申报纪律＝节点6 窗零 GPU 零活体零 git 写全程只读＝写域 audits 一枚＋.scratch gitignored。

（收口登记·七节·完）
