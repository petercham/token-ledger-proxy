# QA 节点4 独立验收 · TK-DEFECT-REFWIRE-20261217-1（语义提交路参考图字段族消费缺口 DEF-LIVE-2）· 2026-12-18

- 席位＝QA 新鲜窗独立验收席（qa-refwire-n4）——fresh 视窗零复用＝不采信回执自述＝全部判定挂本席独立复跑/复算/现读；同席多实例＝本窗单实例零并发
- 被验施工＝commit `69ddbda`（开工锚 `c48e393`＝区间内唯一载荷笔·链上对位现算✓）；回执＝`.collab/returns/engineer/TK-DEFECT-REFWIRE1-施工回执-v1.md`
- 开窗自证＝HEAD `69ddbda`·工作树 tracked 零脏（`git status --porcelain` 现跑仅 `?? gateway/plugins/.work/`＝回执已如实登记之非本票残痕·零触）
- 红线遵守＝零 GPU 活体复采（W2 锚引用不重采沿册）；RoundAbout 真源只读零写（`models.yaml` 读前后 sha 恒等自证）；代码域/票面/租约/账本零触；夹具＝纯只读命令零落盘（临时目录即用即删·用后清理自证在册）
- claim 登记表引用申报＝本验收件零引用 claim 登记表实例件（全部主张挂仓内现码现读＋六册独立复跑读数＋真表只读现算＋活体单发读数）＝投递前对账槽行义务不适用＝如实申报沿前票同判在册

## 〇、真源件哈希与基线咬合（本席现读实算）

- 票面件 sha256＝`eba44229bfb65663…`（与 qa8 前置签现值恒等＝票面自放行笔后零改直证）
- 回执件 sha256＝`79a033984eaee5cb…`；前置三签件 sha256＝`3e8bd1e30bbdfa27…`；架构三签件 sha256＝`3665abc85abfee19…`
- 补窗锚件 sha256＝`7239bd54ea7028d4…`（与 qa8 登记值恒等＝G-W2 锚真源未漂）＝锚现读在位（件:16＝prompt_id `10b3e59ac60d…`＋close 行 legs=[[A,1101],[B,3001]]）
- 对表读数件 sha256＝`38ee6b025119dc79…`（与 qa8 登记值恒等＝开工至今该件零改＝工程臂对其零写直证＝见 G-W6）
- 开工基线咬合＝`git ls-tree c48e393` 现算＝`registry_face.py` blob `7b63c6e2…`／`comfy_gateway.py` blob `97b01b3b…`＝回执「开工基线自证」面值恒等＝开工锚与票 §②-4「在途 blob」三方咬合
- 载荷后现值＝工作树 `git hash-object` 现算＝`registry_face.py af8931ba…`／`comfy_gateway.py e33b9e07…`＝与 parity P1 滚后新钉逐字恒等＝钉码咬合
- 真表 `models.yaml` 只读现算 sha256＝`36c388ead9ad853a…` 读前后恒等自证（与 qa5/qa8 探针值恒等＝RoundAbout 真源零写律不破）

## 一、六守卫册独立复跑（本席现跑·解释器 `C:/ProgramData/anaconda3/python.exe`·仓根现跑）

| 册 | 应到 | 本席复跑 | 判 |
|---|---|---|---|
| selftest_registry_consume | 46/0 | **46 passed 0 failed** | 绿 |
| selftest_comfy_split_parity | 55/0 | **55 passed 0 failed** | 绿 |
| selftest_consume_legs | 17/17 | **17 checks, 17 green, 0 red** | 绿 |
| selftest_monitor | 92/92 | **92/92 PASS** | 绿 |
| selftest_plugin_registry | 53/0 | **53 passed 0 failed** | 绿 |
| selftest_termdom_rename | 67/0 | **67 passed 0 failed** | 绿 |

＝与回执自述六值全部恒等＝回执读数经独立复跑证实（非采信）。

## 二、G-W1~W6 逐格独立判定

### G-W1 具名拒格＝**通过**（夹具路＋活体路双证）
- 夹具路（本席复跑册内 R9 臂全绿）：R9a 三枚带参考槽条目（`fxt-ref` images+slots／`fxt-ref-agg` qwen 型 aggregator+image_keys／`fxt-ref-vac` videos 非空＋audios 空）→ 403＋code=`references_unsupplied`＋type=`admission_error` 双钉逐枚绿；R9b `references:{}` 空段→200 零误拒；R9c 非参考族条目照常入受理链→200（h3c-t2i 案型误拒＝红格→未触）；R9d 拒行不落计量提交行（before/after 只增两放行行＝三拒零行）；
- 活体路（本席独立单发·现网 pid 39540 换码后进程）：`POST /comfy/generate {"model":"qwen-image-2.1","params":{...}}` 不带供给面 → **HTTP 403**＋`{"type":"admission_error","code":"references_unsupplied"}` 字面逐字到位；计量账 `data/comfy-split-leg/facade_task_metering.jsonl` 只读现算 submit 行 before/after＝150/150 **delta=0**＝活体零计量提交行直证；
- 该活体单发＝403 受理前拒＝零实例提交＝零 GPU 触＝W2 红线相容。

### G-W2 活体冒烟锚引用格＝**通过**（引用不重采·红线照守）
- 锚真源＝补窗件 `10b3e59a…`/legs=[[A,1101],[B,3001]] 现读在位（§〇哈希恒等）＝本窗零 GPU 复采＝该锚作「可用面零回归」参照直引；
- 六册复跑＋夹具路 R9c 非参考族受理链 200＋R2 渲染语义钉全绿＝可用面零回归的离线面成立；
- 主理另开窗活体读数（qwen 403／minimax_h3_i2v 200）＝另行登记不入本票必判格＝本席对 qwen 格已独立重采复跑证实、对 i2v 格独立静态复核（见 §四）。

### G-W3 守卫钉两臂绿＋探针改判格＝**通过**
- 册内：R10a/b/c/d 全绿（进程内五形夹具＝直接命中/列表嵌套命中→ValueError；键名含 `__REF`/中串/干净→零命中＝只检字符串**值**；守卫调用点在位＋拒放先于守卫顺序钉；静态臂＝非参考族渲染整图序列化面 grep `__REF` 0 命中）；
- 本席独立复算守卫纯件（桩环境直调 `assert_no_ref_placeholder`）：bad-graph → ValueError 携带命中路径 `$.1.inputs.image`（可回读可修）；clean＋键名含字面＋中串 → 放行＝与票裁定三形制逐字一致；
- 真表只读扫描（本席现算）：`__REF` 字面仅落 qwen 族两枚模板（`image_qwen_image_2_1.json`/`image_qwen_image_2_1_turbo.json`＝皆带 references 媒体族条目）＝非参考族模板零 `__REF`＝守卫对现表有真实作用对象且零误伤面；
- R11 探针同构改判格＝R11b「真申报件 temp 副本＋真表只读→qwen-image-2.1 经**受理腿**→403 拒放读数」绿（＝签注记③「改判必经受理腿」口径兑现：`build_graph` 本体零改＝直渲路仍产占位图非违例＝本格判受理腿读数）＋R11c 真表读前后 sha 恒等自证绿＝**新码下该条目不再产出 wf_sig `2e5028f8233ead2a` 形态占位整图进受理链**（渲染腿被拒臂先拦＝qa5 基线四发 error legs=[] 病灶闭）。

### G-W4 随滚只增不减格＝**通过**
- `selftest_registry_consume.py`＝46/0（≥30 基线＋新臂 R8×4＋R9×5＋R10×4＋R11×3＝只增）；臂标签行现算 32→47 行（`comm` 对拍＝基线臂零删除＝只增不减直证）；
- `selftest_comfy_split_parity.py`＝55/0（P1 两枚载荷钉现值现算滚更 `97b01b3b→e33b9e07`／`7b63c6e2→af8931ba`＝本席 §〇 独立现算恒等＝随修口径沿 HU 裁甲；P0 应到集 16 枚不变＝判定结构零变＝非加格非弱化）；
- `selftest_consume_legs.py`＝17/17（C8 五枚内核钉零触零回改＝册体 diff 零命中；C9 h_prompt 段哈希钉绿）；
- `selftest_termdom_rename.py`＝67/0＝路由册 T0a 应到集现读仍 17 枚（RENAMED_11∪TRANSITION∪STATUS∪UPLOAD∪ADMIN2∪GENERATE）＝本票零新路由（diff grep `router.add` 零命中）＝计数不变格成立；
- 五册点名（registry_consume/parity/consume_legs/termdom＋邻面 monitor/plugin_registry）零新增红。

### G-W5 零回归格＝**通过**（禁动面双哈希直证）
- 本席 AST 段哈希独立现算对开工基线：`h_prompt` 段 sha1 `315d406a3de9f45bdce8ae3aa26c5d22027eeb96`/108 行＝现值与 `c48e393` 基线恒等＝与 consume_legs C9 在册钉恒等（三方咬合）；`_intake_submit` 段 sha1 `f8d6ac6413d5544440f224462cfce89570e1f23d`/61 行＝现值与基线恒等＝共用段零改直证；
- diff hunk 三处（`@@ -736/-747/-792`）全居 `_registry_rows` 尾～`_registry_h_generate` 段＝避开两禁动段（`h_prompt` :2693／`_intake_submit` :855）＝现读对位✓；`registry_face.py` hunk 仅＝`_FIELD_TYPES` 加一字段＋`build_graph` 函数体后纯 append 守卫函数＝`build_graph` 本体字节零改（AC-1✓）；
- AC-3 零镜像／AC-4 零翻译＝R7a/R7b grep 臂随册复绿（`references` 入闸＝类型闸非翻译层＝grep 口径零触）。

### G-W6 勘正件在位格＝**工程面属实·勘正臂候补**（不判红·归架构臂誊写窗）
- 对表读数件现 sha `38ee6b02…`＝与 qa8 前置签登记值恒等＝开工至今该件零改＝回执「engineering 席对该文件零写权、G-W6 归架构臂」**零写申报属实**✓（租约两臂分立：leases.jsonl 现读 engineer 臂六目＋architect 臂一枚两笔均在位 2026-12-17T09:39:53Z）；
- 补宣⑤ append **尚未落位**（该件 grep `补宣⑤`/`references_unsupplied` 零命中）＝架构三签笔 b6d43d0 白纸「补宣⑤下笔时机＝工程完工回流后随票 G-W6，本窗未动」＝该格效力＝候架构臂誊写窗＝**非工程缺项、不判红**＝收口链前置必补项（见总判必补项①）。

## 三、边界审计（写面⊆租约＋deny 零触）

- `git show 69ddbda --name-only`＝恰五文件＝回执件＋`registry_face.py`／`comfy_gateway.py`／`selftest_registry_consume.py`／`selftest_comfy_split_parity.py`＝⊆ engineer 臂租约六目（consume_legs 在租约内但 diff 零命中＝零触如实登记）；
- 区间 `c48e393..69ddbda` 全 diff 文件清单＝同五文件＝区间无夹带笔；
- deny 九目 grep diff 文件清单零命中：`split_rules.py`／`plugin_declaration.json`／`gateway_weights.yaml`／`data/**`／`monitor/**`／`collector_proxy.py`／`keyauth.py`／`config.json`／`docs/**`＝白纸零触✓；
- 禁动面另宣：RoundAbout 上游仓零写（真表 sha 恒等＋本窗全部真表访问只读）／family 段别词汇·计量行制·SWITCHCTRL 语义零动（diff 无触面）。

## 四、换码后活体读数复核（主理已换码重启 pid 39540）

- 进程身份现证＝pid 39540 在场·创建于 2026-12-18 12:02:30（＝施工 commit 12:01:46 之后）·命令行＝`python gateway\collector_proxy.py --config config.json`＝换码重启时序成立；
- **qwen 格＝独立复跑证实**：403 `references_unsupplied` 具名拒＋零计量提交行（§二 G-W1 活体路＝与主理在册读数「403 字面到位」恒等）；
- **minimax_h3_i2v 格＝独立静态复核成立（GPU 不复采沿红线）**：真表 local 现读该条目＝零 `references` 槽声明（`refs=None`）＝拒臂判定纯件现算 `_references_unsupplied(entry)=False`＝拒臂不触属设计内＝其入受理链（主理在册 200）因果链独立复核闭合＝与 h3c-t2i/minimax_h3_t2v 同臂判定复核绿＝如实落账；
- 主理在册两枚＝本席复核结论＝两枚均属实、无出入。

## 五、缺陷本体闭合判定（DEF-LIVE-2 销账）

- 缺陷面①「`references` 不在 `_FIELD_TYPES`」＝基线 `c48e393` 现读十字段闭集确无 references＝病灶属实；现码第十一字段 `"references": dict` 在位＝**闭**；
- 缺陷面②「语义路带参考槽条目既不用也不拒（占位图直递实例被提交口拒 error/legs=[]）」＝现码受理腿注册名命中后渲染前拒放臂在位（:816 邻域 diff 直证）＋活体 403 具名拒＋计量零行＝「取到就能用、取不到就拒放」在册口径实施面兑现＝**闭**；
- 缺陷面③「渲染面 `__REF*` 占位值可裸递」＝守卫两臂在位（读腿件纯函数＋受理腿渲染后调用点 :841）＋静态 grep 零占位钉＋真表扫描非参考族零误伤＝**闭**；
- 因果链四环（装载闸缺字段→渲染注入零映射→占位值直递→实例提交口无痕拒）＝四环逐一被闸＝缺陷销账成立。
- **边界沿宣**：本票只承诺 fail-closed 具名拒＝不承诺参考图族条目可用（正刀剪枝臂＋upload 接参考图＝TK-FEAT-REFPRUNE-* 另票在册）＝收口话术禁写「参考图族已支持」。

## 六、观察登记（不阻验收）

1. 爆炸半径漂移：本席真表现算＝合并面 42 条目（基表∪local）＝带 references(dict) 23 枚、查询键 124 枚中落拒面条目 94 枚＝较 qa8 前置签量化值（36 条目/121 键/77 键）随注册表面两日新增条目再扩＝语义判定不变（23/23 皆带媒体族＝gap=0＝拒臂对现表零漏＝「入闸却漏拒」缝隙现表不存在）＝收口缺陷账量化节建议登记本窗现值 94/124；
2. 真表 `__REF` 字面仅存 qwen 族两枚模板＝与拒面覆盖吻合（皆带 references 媒体族）＝非参考族零字面＝守卫纵深对现表零误伤；
3. 计量账历史 qwen submit 行 4 枚（ts≤换码前）＝换码后新增零＝旧四发即 DEF-LIVE-2 病灶行在册可回读。

## 总判

**G-W1 通过／G-W2 通过／G-W3 通过／G-W4 通过／G-W5 通过／G-W6 工程面属实·勘正臂候补（不判红）。**

**总判＝可进节点5（释放链放行输入）**，必补项一枚随收口链：
- 必补项①＝对表读数件补宣⑤ append 落位（架构臂租约 a9d32967 先例笔·与票尾附录预拟文哈希对等＝G-W6 终闭前提）＝节点5/收口前必落，落位前 G-W6 挂账不销。

## 哈希链（席位侧现读输入面 sha256·本席实算）

- 票面＝`eba44229bfb65663d1ebebbe9680727ec87ec24a3427974266c4bc503f501e5c`
- 回执＝`79a033984eaee5cbc9a0371be2fda2f37734fa00dc24638bdcb3efff3eda7b75`
- 前置三签＝`3e8bd1e30bbdfa27d937009cb0dd0246c01df7ac12165bd8132482ff7c9906df`
- 架构三签＝`3665abc85abfee1911b78c29006f955a167215d16a46b999a51aa93d3e701068`
- 补窗锚件＝`7239bd54ea7028d42f8a40a6420445e9896e6de540d7a554f3ef4ce1682671e0`
- 对表读数件（勘正落位对象·现值＝未动）＝`38ee6b025119dc79af5301e8be9c13a8e839739c43a659b0b770c752df077151`
- 真表 models.yaml（只读）＝`36c388ead9ad853a…` 读前后恒等
- 现场锚＝本席开窗 HEAD＝`69ddbda`（载荷笔＝开工锚 `c48e393` 区间唯一笔）；租约笔 leases.jsonl 2026-12-17T09:39:53Z 两臂在位

## 席位申报

- 写域＝`.collab/audits/`（本件）＋commit 记账（自决前缀〔QA-REFWIRE-N4〕·push 不做沿主理冻结）；代码域/票面/租约/账本/`docs/`/prd-design drafts 零触；
- 活体单发＝仅 qwen 403 拒放复跑（受理前拒＝零 GPU 零实例提交）＝红线相容；夹具工作物＝无落盘（纯只读命令·临时目录即用即删自证）；
- 状态变更零手改账本（本席不触 states.json/leases.jsonl）＝验收/签字状态迁移登记归主理 state-transition 走账；
- 判词效力边界＝节点4 验收结论输入件＝release/集成/收口判词归后续独立窗签字席＝本席不自写自判；机械锁绿未当验收绿＝本件结论输入含活体单发读数＋真表现读＋纯件复算三型工件。

（QA 节点4 独立验收 · TK-DEFECT-REFWIRE-20261217-1 · 完）
