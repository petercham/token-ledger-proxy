# registry-consume 对表读数（W-1 工序步闭环件·2026-12-17）

- 性质＝TK-UNIGW-REGCONSUME-20261217-1 工序步 **W-1 对表读数件**补落＝DEF-1 核销笔
  （QA 判词 `3af5b92` 点名 architect 臂缺件·登记级）；本件落笔即 W-1 闭环。
- 租约面＝leases.jsonl line 55（seat=architect·hash `a9d32967…`·path_globs 恰本件一枚·
  ts 2026-12-17T04:41:59Z＝b276c47 同轮会签实例化笔沿 EXPVIZ-20261216-3 先例）。
- 对表做法＝施工回执 §五全量读数＋RoundAbout 真源 loader **只读现读**逐臂复核＋
  我方 `registry_face.py` 现码对钉；真源零写（禁动面白纸沿票 §② 禁动清单）。

## 〇、现读输入面（本席现读·sha256 前16 实算）

| 引用锚 | 现读值 |
|---|---|
| host `gateway/registry.py`（929 行） | `c61f01e200c8936b` |
| host `gateway/vram.py`（158 行） | `37775dbc72aa6328` |
| host `models.yaml`（真表基） | `36c388ead9ad853a` |
| host `gateway/config.py` 路径段（:259-263） | 只读引用（不另钉全件哈希） |
| 我方 `gateway/plugins/comfy_split/registry_face.py`（556 行） | parity P1 钉 `7b63c6e2…`（git blob）在册 |
| 回执 `.collab/returns/engineer/TK-UNIGW-REGCONSUME1-施工回执-v1.md` | `1542f9db623111c0` |
| 租约台账 `.collab/ledger/leases.jsonl`（57 行·REGCONSUME 四笔 line54-57） | `8aa6e69f4f23031e` |

## 一、W-1 六臂逐臂复核（回执 §五面值 × host 原文行锚 × 我方现码行锚）

1. **合并语义**（host `_merge_local_models` :604-645 ↔ 我方 `_merge_local` registry_face.py:158-177）
   ＝顶层键 local 浅覆盖（host :623-629 ↔ 我方 :159-163）；`models` 按名合并－新名追加
   （host :641 ↔ 我方 :174）·同名条目浅合并 `{**基, **local}`（host :638 ↔ 我方 :170-172）；
   非映射条目具名拒（host :636-637 ↔ 我方 :168-169）。**判定＝语义级恒等**（host 多 log
   播报＝非语义）。R6a/R6b/R6c 三臂锁在册（30/0 绿·QA 独立复跑）。
2. **device_weights 按 workflow 名替换**（host `_load_device_overrides` :648-684＋应用腿 :424-442
   ↔ 我方 `_device_overrides` :375-406＋`template_for` :434-441）＝overrides 列表/缺 workflow/
   缺 node/`set` 非空映射四道形状闸逐条在场；node 不在模板＝具名拒（host :427-430
   RuntimeError ↔ 我方 :436-438 ValueError＝**异常类别名差·具名拒语义同**）；权重存在性
   host 只 `log.warning` 不拦（:433-440＋`_weight_not_found` :687-699）＝我方零校验＝零语义差；
   覆盖只写副本（我方 :432 深拷贝入缓存面零污染＝host 无缓存故无此面＝我方超集）。**判定＝parity✓**。
3. **workflow 路径解析**（host `resolve_workflow_path` :88-105 ↔ 我方 :365-372）＝绝对原样→
   `workflows.local/` 优先→`workflows/` 回落三段逐字 parity；host BASE_DIR＝节点根（config.py
   `_resolve` 缺省 `models.yaml`/`workflows`/`workflows.local` :259-263）＝我方 base 取注册表
   文件所在目录＝**部署缺省形制下恒等**；host 三目录 env 可重定位（MODELS_FILE/WORKFLOWS_DIR/
   WORKFLOWS_LOCAL_DIR）＝我方未映射（现网未设 env＝零实差）→§二补宣③。
4. **注入引擎**（host `build_workflow` :901-926 ↔ 我方 `build_graph` :527-540）＝effective＝
   {defaults 命中 bindings 者} ∪ values（host :910-911 ↔ 我方 :532-534）；None 值跳注入
   （host :914-915 ↔ 我方 :535-536）；逐键沿 bindings 路径 `set_path`＝**严格末跳必命中已存在键**
   （host :314-320 `last not in cur` 白纸注释同款 ↔ 我方 :352-358 逐字）；注入失败静默
   （host :917-918 只 warn ↔ 我方 :538-539 无动作＝语义同）。host 第三参 `workflow_overrides`
   显式覆写臂（:920-925 缺路径具名 APIError）我方未暴露（体闭集 `{model,params,client_id}`）
   →§二补宣④。**判定＝语义级恒等**。
5. **档位与 defaults 四层**（host `vram.select_tier` vram.py:113-137＋`_TIER_TOLERANCE_GB=0.6` :34
   ↔ 我方 :467-484＋:75＝0.6 逐字对表值）＝取「min_gb − 0.6 ≤ 显存」最大一档的非 min_gb 键
   逐臂恒等；host `normalize_tiers` 预校验＋升序（vram.py:140-158）我方不预排＝select_tier 取
   max 满足档对乱序不变（:472-481 `floor > picked_min`）→结果恒等。四层叠加 host
   `merged_defaults` :473-478（shared defaults.params < 档位 < params 声明 default < 条目
   defaults）↔ 我方 `effective_defaults` :510-515 **同序逐位恒等**。显存取数 host 探测
   （env `ROUNDABOUT_VRAM_GB`→torch vram.py:46-98）↔ 我方申报面 `vram_gb` 可选键、缺位不猜
   档位臂零参与（＝host 探不到显存旁路 :121-122 返回空档同款）＝回执已宣＋本席复核确认。
6. **别名入模原样词汇**（host `_build` :535-538 `models[alias] = spec` ↔ 我方 `alias_index`
   :543-555）＝注册名∪别名同索引、词汇面值原样零翻译层 ✓；**冲突消解方向差**＝host 循环
   赋值**后来者覆写**（last-wins）↔ 我方 `if key not in index`**首现胜出**（first-wins）→§二补宣①。

**六臂总结论＝回执 §五读数全部属实、逐臂语义级 parity 成立**；差异申报在§二，不推翻结论。

## 二、差异申报（回执已宣三项确认＋本席补宣四项·全为观察级零判红）

回执 §五已宣（本席确认）：
- **a. `KNOWN_PARAMS` 白名单未消费**（host :28-82＋`_normalize_bindings` 集外键忽略＋warn :707-709）
  ＝我方词汇面全收不筛词（`normalize_bindings` :487-500）——行为边＝**集外 bindings 直写**时
  host 不注入、我方路径命中则注入；现真表 bindings/params 段无集外直写（声明参数 host 侧亦
  免白名单 :446-455）＝零实差·观察级→补宣②；
- **b. 编排臂未消费**（`apply_route` 换档 :365-374、`Registry.resolve` mode/default 回落 :340-363、
  style_presets :516、references 校验族 :798-897 等）＝我方只渲染图进既有三段链零语义扩面 ✓；
- **c. capabilities 缺省臂已按语义级 parity 采齐**（host :493-495 `caps.add(CAP_IMG2IMG)`
  ↔ 我方 `capabilities_for` :518-524）✓ 确认采齐且词汇面值原样。

本席补宣（对表增量·观察级登记候主理裁）：
- ① **别名冲突消解方向差**：host last-wins（:537-538 后声明覆写前）↔ 我方 first-wins
  （:552-555）。真表现算（models.yaml∪models.local.yaml＝36 条目 121 查询键）＝名/别名碰撞
  **24 枚**，其中自同名别名（alias==自身注册名）与同条目重复别名占多数＝双方解析恒等；
  **跨条目别名重声明臂**（`minimax_h3_edit`/`minimaxh3edit`/`h3-edit` 等·先持者 minimax-h3-edit、
  后持者 lift-edit/vpack/selflift 系）＝host 解析到后条目、我方解析到先条目＝**同名查询两侧
  可能落不同条目**。影响面＝该臂别名经 /comfy/generate 与实例侧提交可能不同图（AC-1 同图
  一致锚在「注册名」不在歧义别名）＝建议入观察项清单（消歧义＝上游清别名或我方对齐
  last-wins·均另票）。
- ② `set_path` 注入对集外 bindings 的行为边（承 a）：真表无实发＝观察级。
- ③ host workflows/models 三目录 env 重定位臂未映射：现网缺省形制恒等＝观察级。
- ④ `workflow_overrides` 显式覆写臂未暴露＝体闭集设计内（票 §②-2 面值）＝非差、白纸确认。
- 附宣：host `resolve` 有 `key.lower()` 大小写回落臂（:349-350）＝我方精确匹配零大小写归一
  ＝不转义律下更严格一侧（大小写不匹配查询＝403 `not_in_registry`）＝非差·口径确认。

## 三、判定结论与 DEF-1 核销

- **W-1 工序步闭环**：合并语义顶层浅覆盖＋models `{**基,**local}`、device_weights 按 workflow
  名替换、workflow 路径 local 优先回落、defaults∩bindings∪values 逐键 set_path 严格末跳、
  select_tier 0.6 容差取最大档、四层 defaults 叠加、别名入模原样词汇——七项对表值全部
  复核属实，与随码钉（registry_face 模块头＋R6/R2 臂锁 30/0＋QA 独立复跑）三面一致；
- 差异申报净增四目均观察级，无需代码改动、不触票面 AC 判定；①建议主理入 REGCONSUME
  观察清单（与判词观察四目并列）；
- 本席写域＝`.collab/architect/`（本件）＋票面尾段勘正注记（改笔权笔·另 append）；
  代码域/账本/RoundAbout 真源零触；commit 前缀〔REGCONSUME-补账〕；push 不做（主理冻结沿册）；
  claim 登记表零引用＝全部主张挂仓内现读＋host 真源行锚＝投递前对账槽行不适用·如实申报。

（registry-consume 对表读数·完＝W-1 闭环＝DEF-1 核销笔）

## 四、补宣⑤滚更（TK-DEFECT-REFWIRE-20261217-1 随票勘正·G-W6 哈希对对象）

> **补宣⑤ references 字段族处置目（TK-DEFECT-REFWIRE-20261217-1 随票勘正）**：
> §二-b 所宣「references 校验族未消费＝我方只渲染图进既有三段链零语义扩面」面
> 现滚更＝DEF-LIVE-2 定性后 `references` 从「集外字段只透传存目」改判为
> **第十一入闸字段**（`_FIELD_TYPES` 顶层 dict 闸）＋受理面带参考槽无供给面
> 具名拒 `references_unsupplied`（403 族）＋渲染后 `__REF` 占位守卫臂。
> 处置真值＝fail-closed；剪枝/接线臂＝正刀另票在册。原「b 臂 ✓」判语对
> references 子面作废，对其余编排臂（apply_route/resolve/style_presets）维持。

（誊写源＝票面附录「勘正预拟文」逐字照录·零文风裁量；落笔前被宣面面值现读对齐＝
`registry_face.py` `_FIELD_TYPES` 现含 `references: dict` 第十一字段（:74·commit 69ddbda
已落）＋`comfy_gateway.py` `_references_unsupplied` 具名拒 403 admission 族（:742、:820-831）
＋`__REF` 占位守卫臂（registry_face.py :551-560＋comfy_gateway.py :838）＝三面值与预拟文对齐）
