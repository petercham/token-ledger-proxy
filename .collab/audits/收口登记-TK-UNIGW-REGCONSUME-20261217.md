# 收口登记 · TK-UNIGW-REGCONSUME-20261217-1（注册表直消费）

主理 B2 走账件 · 2026-12-17 · 模板口径＝sop closeout（九节骨架从简，账目全指实据件不复写）

## 一、开工读数
- ANCHOR＝b276c47（前置票 SWITCHCTRL 完结笔后开工窗）；租约五目＋amend 两目（leases.jsonl line54-57：engineer 臂 0a30e565＋architect 臂 a9d32967＋HU-REGCONSUME-1/2 裁甲补登）。

## 二、链账表
| 环节 | 实据 |
|---|---|
| 开票/租约 | 6490980 开票笔 · 会签 67883cd2 · 租约/补登 04:41-05:13Z 四笔 |
| 施工 | 89f07bb 载荷（恰八目落租约）· 回执 §一~六（OBS-3 双腿同形注记在册） |
| 节点4 验收 | 3af5b92 判词总判通过（.collab/audits/QA-NODE4-TK-UNIGW-REGCONSUME.md·八册独立复跑） |
| DEF-1 核销 | f687e68 补账（W-1 对表读数件六臂 parity＝architect 臂 a9d32967 现读回执全量读数×真源 registry.py/vram.py 逐臂行锚） |
| 活体锚 | 首窗 4c1a3a9 前落件（闸面/热读两锚证成）＋补窗 4ff2c78（冒烟 10b3e59a done legs=[[A,1101],[B,3001]]＋AC-1 视觉对等臂）＋追加窗 5e7314e（AC-2 内容真变换绑臂全证） |
| 席位签 | 产品 5fec5e6 前两枚＋eb58749 节点5带条件签／QA 3af5b92 前三枚＋4c1a3a9 追加判词＋d9dd80e 节点5两枚＋296ce55 节点6 full-rollout／架构 f687e68 三枚 |
| 状态机 | states.json 建立@1＋迁移 1→2→3→4→5→6（ledger_hash b094a5cd/1c7de1e9/db4257d1/1e9c2c91/1a16eca0，回流标签「完成」）＋6→完结随本笔 |

## 三、债销账
- qa5 附带条件三件＝①补采锚证成（补窗 4ff2c78）✓ ②DEFECT 账＋修复票挂链＝随本笔§五兑现✓ ③stdout 盲区沿在册观察（不随本票入账）✓
- 产品节点5签条件 C1（AC-2 内容真变换绑臂）＝追加窗 5e7314e 销✓；C2（DEFECT 账＋修复票开票挂链）＝REFWIRE 票件 2b36023 在盘＋本笔§五挂链即销✓
- AC-2 面值＝首窗「证成（半）」→ 追加窗全证（增名 403→≤5s 回显 111 行→新名提交 200→摘名→旧名/别名双 403＋回显回落 108 行＋pid 59744 恒等）✓
- states.json REGCONSUME 6→完结迁移债＝本笔随迁销账✓（沿 SWITCHCTRL seq 129 先例 signs=[full-rollout（QA按声明判据单签）]）
- qa7 记录措辞注＝追加窗宣「interrupt 即撤」而账本收口行 done 32.8s＝撤拍未遂或撤前已成＝账本面值为准、锚语义两型读数下均成立不翻转＝本笔白纸勘正措辞侧✓

## 四、基线随动
- 文档随滚＝docs/backend-plugin-contract.md rev-REGCONSUME 登记段随本笔落（/comfy/generate 契约闭集＋四具名拒码＋registry 查询键＋热改语义＋已知覆盖缺口随宣＝APIDOC 债随滚销）；
- 测试册基线现值＝registry_consume 30／parity 55／consume_legs 17／termdom 路由册 17／switchctrl 23／plugin_registry 53／monitor 92／obs 26（QA 多窗独立复跑恒等）。

## 五、案型随登
- DEF-1＝登记级·对表读数件缺件→f687e68 补账核销→处置＝已核销。
- DEF-2（报文 heredoc 残留@）＝登记级·commit 报文面 amend 属禁列→处置＝如实登记不擅改（89f07bb/3af5b92/db5391e 同款在册）。
- DEF-3（回执§六-1 措辞与现面不符）＝观察级→措辞勘正随本笔白纸＝现面＝直通模旁路全闸旁路／在册模闸源注册表＝族册拒形照仅在册模 classify 路；处置＝勘正入本件。
- **DEF-LIVE-2＝真缺陷·定级 P2（qa5 建议＋主理采信沿 DEF-LIVE-1 P2 先例·§18⑩ 终裁归决策者候用户追认）**＝语义路渲染腿对参考图族 workflow 缺参考图输入供给腿＋未用槽剪枝腿＝把带 __REF_N__.png 占位 LoadImage 腿的整图直递实例提交口被 LoadImage.VALIDATE_INPUTS 拒＝合并面 20/36 条目/查询键 61/121 结构性不可用（判词 sha 098603e9…）→挂链＝TK-DEFECT-REFWIRE-20261217-1（.collab/tickets/drafts/·sha e71b947c…·最小刀 references_unsupplied 具名拒＋守卫钉＋W-1 勘正随票·正刀 REFPRUNE 另票候排）；承载形制沿 DEF-LIVE-1 先例（本件案型随登节＝非独立账本文件·qa7 采信在册）。
- OBS 四目沿 qa4 在册（族册 81 vs 注册面 48 差集 33 枚零实发＝observe_family_book 监测面在岗／模板漂移窗／受理链两腿并存漂移／observe 新名目）＋别名冲突消解方向差（host last-wins↔我方 first-wins·121 查询键 24 碰撞）入观察清单。
- **OBS-TSPLIT-1（2026-12-17 17:18 活体直证·登记级）**＝ace-step 族三段拆 T 腿必炸案型：TextEncodeAceStepAudio1.5 的 conditioning options 带 `audio_codes`（Python list of int，非 tensor/非 bool-str）＝核心 SaveConditioning（nodes_cond.py:161）存盘臂拒收 `Conditioning option 'audio_codes' (list) can't be saved`＝T 腿（2001 pid 227cd55f node 9102）执行红。网关兜底链按设计兑现＝`_wait` RuntimeError→清 T 痕退两腿（run_generic_ab）→该发 081f1408 收口 done 68.2s legs=[[A,1101],[B,3001]]＝零实害；代价＝每发白烧一次 T 段（TE 重编码＋炸前时长）＋实例日志 ERROR 噪声＋output/conditioning 半件残痕（isfile 判缺路径在册）。归因＝cond_split_info 纯图判据无法预知 conditioning options 的**值型**（音频族 TE 出参带非 tensor options＝结构性必炸面）＝观察项：候选勘治＝cond_split_info 值型黑名单（类面值 TextEncodeAceStep* 族具名不拆）或 cond 配方负缓存（炸一次记一次 sig）——属 TSPLIT 域非本票域，只登不擅动（写域纪律）。
- 别名/词汇面＝capabilities/aliases 原样零翻译（AC-4 硬闸复绿）。

## 六、遗留随登
- 本票范围零遗留；REFWIRE 修复票（draft·候派）＋REFPRUNE 正刀（候名）＝另票轨不阻本票收口；本票收口话术白纸禁写「参考图族已支持」（REFWIRE 票面同宣）。
- 文档面 MANIFEST（网关路由总表另册）＝沿主理闸随下次滚（本笔随滚 APIDOC 契约段＝qa7 前置③兑现口径）。

## 七、判据处置三态
- AC-1（视觉对等臂）/AC-2（两臂全证）/AC-3（零镜像 grep 硬闸）/AC-4（零翻译硬闸）/AC-5（六册只增不减＋旧路活体 6a8442fe 三对全 done 零变）/AC-6（两闸分立）/AC-8（在册模闸语义活体）＝全部通过（节点4 判词＋三窗活体＋qa6/qa7 独立复跑）。

## 八、观察随登
- split_switch 现势缺省 False（申报面现读）；stdout 无重定向观测缺口沿状态面呈拍①同族在册；8080＝59744 换码后码＝89f07bb 载荷在岗；真表 sha 恒等自证（models.yaml 36c388ea／models.local.yaml 431f1943 逐字节回等基线）。
