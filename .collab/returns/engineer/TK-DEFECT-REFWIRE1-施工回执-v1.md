# TK-DEFECT-REFWIRE-20261217-1 施工回执 v1（回流四型＝完成）

- 席位＝工程席（eng-serial·当票 fresh 实例·一票一新鲜实例零复用）
- 票＝`TK-DEFECT-REFWIRE-20261217-1`（正式·节点4 施工·DEF-LIVE-2 P2 用户追认转正）
- 开工锚＝HEAD `c48e393`（开工轮实跑 `git rev-parse --short HEAD`）
- 开工基线自证＝被验两码现算 blob `registry_face.py 7b63c6e2…`／`comfy_gateway.py 97b01b3b…`
  ＝parity P1 在册钉值逐字恒等＝零触码在场起笔（QA 三签注记②面值如实指向：票 §②-4
  「C8 实指」＝本席核对＝consume_legs C8 五钉系内核五件零触真源，parity P1 两枚 comfy
  载荷钉才是本票随滚对象＝按签注记照落 parity 面滚更＝consume_legs C8 零触零回改）
- claim 登记表引用申报＝本回执零引用 claim 登记表实例件（全部主张挂仓内现码现读＋
  守卫册现跑读数＋真表只读现算）＝投递前对账槽行义务不适用＝如实申报沿前票同判在册

## 一、现场（开工轮读数）

- 六守卫册开工基线全绿：parity 55/0·consume_legs 17/17·registry_consume 30/0·
  monitor 92/92·plugin_registry 53/0·termdom 67/0（＝与 qa8 节点3 签基线恒等）
- 真表 references 形制现读（models.yaml sha256 `36c388ea…` 恒等 qa5 探针值＝只读）：
  基表带 references 条目 8 枚＝键组合五型粗粒度；合并面（∪local）42 条目＝细粒度七变体
  （images+slots／aggregator+image_keys／aggregator+frame_params／aggregator+images+
  videos+audios／bare images／bare videos／bare audios）＝架构签注记「细粒度七变体夹具
  枚举按现值补齐」现读落夹具
- 租约面＝leases.jsonl 现读 engineer 臂六目在位（笔 2026-12-17T09:39:53Z lease_issue）

## 二、改动清单（票 §② 声明闭集逐项落·四文件）

1. `gateway/plugins/comfy_split/registry_face.py`
   - §②-1a `_FIELD_TYPES` 十字段闭集扩 `references: dict`＝真表第十一字段入闸＝
     只闸顶层类型（集内在场非 dict 坏形具名拒＋last-good 臂照走；内部形状不校验＝
     族内不筛＝内容质量归注册表维护方沿册）；
   - §②-1b 新增守卫纯件 `assert_no_ref_placeholder(graph)`（裁定三·进程内臂＝读腿件
     单一渲染语义面持有）＝递归走访 dict/list 只检字符串**值** `__REF` 前缀＝命中具名
     ValueError（携带命中路径＝可回读可修）；键名含字面不算命中（五形夹具在册 R10）；
   - `build_graph` 本体零改（AC-1 注入语义零动＝diff 直证其字节零触）。
2. `gateway/plugins/comfy_split/comfy_gateway.py`
   - §②-2a 新判定纯件 `_references_unsupplied(entry)`＝条目 references 段任一媒体族
     （images/videos/audios）在场非空＝带参考槽无供给面读数（空段/空族＝零误拒）；
   - §②-2b `_registry_h_generate` 注册名命中后、渲染前新增拒放臂→403
     `{"type":"admission_error","code":"references_unsupplied"}`（裁定一落点＝not_in_registry
     同族同位＝受理前拒零计量提交行＝R9d 钉：三拒零行）＋print 归因行沿具名拒形制；
   - §②-2c 渲染后、进受理链前守卫调用 `_registry_face.assert_no_ref_placeholder(graph)`
     ＝命中 ValueError 落既有 except 臂＝500 `generate_render_failed`＝零新码（R10c 钉：
     拒放臂先于守卫＝顺序钉）；
   - **禁动面直证**：git diff hunk 三处全居 `_registry_rows` 尾～`_registry_h_generate` 段
     （:736/:747/:792 邻域）；`h_prompt` 段哈希现算 `315d406a3de9f45b…`/108 行＝consume_legs
     C9 在册钉恒等零差分；`_intake_submit` 共用段零改（AST 段哈希现算在册＝两提交路
     共用段零触）。
3. `tests/selftest_registry_consume.py`（随码红→绿钉·只增不减 30→46）
   - 注记①落位＝QA 签注记「R7 臂号与现册 R7a/R7b 撞名」＝施工侧顺延命名＝新臂编号
     R8（形状闸）／R9（拒放臂）／R10（守卫两臂）／R11（探针同构）＝现册 R7a/R7b 零触；
   - R8a references dict 七变体装载放行（细粒度现值枚举＝架构签注记照落）＋
     R8b 非 dict 三臂（list/str/int）具名拒＋last-good 保旧（形制沿 R1d＝改面直读
     不 invalidate＝last-good 对象在册）；
   - R9a 三枚带参考槽条目（images+slots／aggregator+image_keys qwen 型／videos 非空
     ＋audios 空＝任一媒体族规则）→403 code/type 双钉；R9b `references:{}` 零误拒；
     R9c 非参考族条目照常入受理链（G-W1 误拒＝红格）；R9d 拒行不落计量提交行；
   - R10a/b 进程内臂五形夹具（直接命中／列表嵌套命中／键名含字面不算／中串不算／
     干净＝三拒两放）；R10c 守卫调用点在位＋拒放先于守卫顺序钉；R10d 静态臂＝非参考
     族条目渲染整图序列化面 grep `__REF` 0 命中；
   - R11 探针同构离线复算格（签注记③＝改判必经受理腿复算）＝真申报件 temp 逐字节
     副本＋真表只读→qwen-image-2.1 经受理腿＝403 references_unsupplied 拒放读数
     （＝G-W3「不再产出 wf_sig 2e5028f8233ead2a 形态占位整图」＝渲染腿被拒臂先拦）＋
     R11c 真表读前后 sha256 恒等自证（只读律直证）。
4. `tests/selftest_comfy_split_parity.py`（§②-4 随滚具名 append 注）
   - P1 两枚载荷钉现值现算滚更（HU 裁甲「随修口径滚更」现例沿册）：
     `comfy_gateway.py 97b01b3b…→e33b9e07a536eee520efb3d625c1f1103026b610`／
     `registry_face.py 7b63c6e2…→af8931ba2fcf43841ddd6537bcd81bc4e1509578`；
   - P0 应到集不变（16 枚＝零新文件）＝判定结构零变＝非加格非弱化；
   - consume_legs 册本体零触（既有零回归钉零回改＝C8 五枚内核钉零触＝签注记②面值
     如实指向 C8 与 P1 两层各持承诺对象）。

### G-W6 勘正件格＝不适用本席（租约分立白纸）

票 §②-5 对表读数件补宣⑤＝**架构臂随票勘正**（architect 臂单独租约笔在位
2026-12-17T09:39:53Z）＝engineering 席对该文件零写权（租约两臂分立沿 REGCONSUME
a9d32967 先例白纸）＝本回执如实登记该格归架构席誊写窗，非缺项。

## 三、守卫读数（完工轮全跑·六册全绿零新红）

| 册 | 开工基线 | 完工轮 | 判读 |
|---|---|---|---|
| selftest_registry_consume | 30/0 | **46/0** | +16 枚新臂（R8×4＋R9×5＋R10×4＋R11×3）只增不减 |
| selftest_comfy_split_parity | 55/0 | **55/0** | P1 两钉随滚后全绿＝格数零变 |
| selftest_consume_legs | 17/17 | **17/17** | C9 h_prompt 段哈希恒等直证零回归 |
| selftest_monitor | 92/92 | **92/92** | 邻面零染 |
| selftest_plugin_registry | 53/0 | **53/0** | 邻面零染 |
| selftest_termdom_rename | 67/0 | **67/0** | 路由册钉计数不变（G-W4 零新路由） |

G-W 自跑格逐格读数：
- G-W1 具名拒格＝R9a（含 qwen 型 aggregator+image_keys 夹具 fxt-ref-agg）＋R9b/c
  零误拒＋R9d 零计量行＝**绿**；
- G-W2 活体锚引用格＝本票零 GPU 零活体（红线沿 qa5 窗宣）＝引用不重采＝补窗件
  `10b3e59a…`/legs=[[A,1101],[B,3001]] 锚直引零触＝**格不适用自采**；
- G-W3 守卫两臂格＝R10a-d 全绿＋R11 受理腿复算改判读数（签注记③口径）＝**绿**；
- G-W4 随滚只增不减格＝registry_consume 46（≥30＋新臂只增）·parity 55/0 随钉·
  consume_legs 17/17·termdom 67/0 计数不变＝**绿**；
- G-W5 零回归格＝diff hunk 三处避两禁动段＋C9 钉恒等＋`references` 入闸＝类型闸非
  翻译层（R7b AC-4 grep 臂照绿）＝**绿**；
- G-W6 勘正件格＝归架构臂（见上节）。

## 四、边界申报

- 写域＝租约六目内四文件＋本回执＝零越界（git diff --stat 恰四文件在册）；
- deny 白纸零触直证：`split_rules.py`/`plugin_declaration.json`/`gateway_weights.yaml`/
  `data/comfy-split-leg/**`/`monitor/**`/`collector_proxy.py`/`keyauth.py`/`config.json`/
  `docs/**`＝diff 零命中；
- 禁动面零触：`h_prompt` 本体字节（C9 哈希恒等）／`_intake_submit` 共用段／
  `build_graph` 本体／RoundAbout 上游仓零写（R11c 真表 sha 恒等＝只读律直证）／
  family 段别词汇／计量行制／SWITCHCTRL 语义零动；
- 收口话术纪律沿票 §④：本票**不承诺**参考图族条目可用＝只承诺 fail-closed 具名拒
  ＝禁写「参考图族已支持」；正刀（剪枝臂＋upload 路接参考图）＝另票在册
  （TK-FEAT-REFPRUNE-* 候名）；
- 同席多实例＝本窗单实例零并发（串行闸零撞）；
- MANIFEST 版本针随滚（票 §④）＝**归主理收口笔**＝MANIFEST.md 不在本票 engineer 臂
  租约六目内＝沿 REGCONSUME1 回执同款处理措辞在册（登记义务随收口笔非本席越租约）；
  GATEWAY_VERSION 本票零 bump（换码归主理窗）；
- 未触面如实登记：`gateway/plugins/.work/`（untracked 残痕＝非本票产物＝零动零add）。

## 五、交付与候窗

- commit＝〔REFWIRE〕前缀沿票 §④（号见链上本回执随笔）；push＝`git -c http.proxy=
  -c https.proxy= push` 单次尝试结果随下行如实登记；
- **候主理换码窗**＝本票涉 comfy_gateway 语义面＝现网生效需网关换码重启＝本席未重启
  （重启与活体直证归主理排＝四段部署流程沿册＝部署动作独立票闸）；
- 观测面＝拒行 stdout print（`[gateway] generate refused … references_unsupplied`）＋
  403 回包＝沿既有拒因回读形制＝灰度语义无载体（票面具名声明不适用兑现）。

（工程席 eng-serial·回流型＝完成·完）
