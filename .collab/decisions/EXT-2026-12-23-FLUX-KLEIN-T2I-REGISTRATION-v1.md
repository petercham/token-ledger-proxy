# EXT-2026-12-23-FLUX-KLEIN-T2I-REGISTRATION-v1 · B 侧 RoundAbout 注册表为 flux2-klein-9b 与 flux3-klein 新增纯文生图一等公民注册模板

## 字段一：编号族

件号＝EXT-2026-12-23-FLUX-KLEIN-T2I-REGISTRATION-v1。落盘面名与件号同形制＝.collab／decisions／EXT-2026-12-23-FLUX-KLEIN-T2I-REGISTRATION-v1.md。并单口径：同一领办域、同一响应面、同一时效的两枚诉求并为一单，内列两项逐项编号（R-1／R-2），各可独立销账；编辑模板保留不动，不入诉求面。

## 字段二：领办域具名

领办域＝HJH-AILab／RoundAbout 仓（本地取证载体＝C:/Work/ComfyUI-cu130/ComfyUI/custom_nodes/ComfyUI-Roundabout，工作树 HEAD＝291af8bfb3a9fbc904512d7c13117f0ac33e3e05／2026-11-24 10:50:26 +0800（面单 1 枚：首枚 gateway/skills_manifest.json·末枚 gateway/skills_manifest.json／增删行数界 2→2 行）），消费面＝GitHub issues。判定依据引依据链第一节：C 侧申报段 registry_paths 三实例路径值（comfy-A／comfy-B／comfy-V6）全部直指该仓 models.yaml，C 侧读腿只读该仓 models.yaml ∪ models.local.yaml，注册条目只能由该仓领办域写。

问题分层（分层义务挂本字段）：甲面＝领办域可直接销账的机制条款诉求＝本件字段四 R-1／R-2（新增两枚注册模板与注册条目）；乙面＝平台运行时事实＝C 侧带 references 条目经 /comfy/generate 提交被 403 references_unsupplied 拒放、手工切图代价（C 侧现势事实，以环境事实＋兼容策略素材口径呈递，不要求领办域改 C 侧任何面）。

## 字段三：效力域声明五行

行一＝本席写权域止于本包：本件全部写面居 .collab／decisions／ 一枚，业务代码、RoundAbout 仓、账本零触。
行二＝目标域零写权申明：对领办域仓内一切路径零写，只经只读命令取证（git ls-files -s／rev-parse／wc -l／sed 取行／git hash-object），取证读数落本件正文。
行三＝跨仓投递动作归主理人主根窗：本席义务止于成文＋登记＋呈递主理人，投递时点与方式归主根窗另排。
行四＝消费判据归属被领办域：领办域收口必列项与否＝其设计权，本件不越权裁。
行五＝失效发现面＝随动账：钉值／行号分叉的我方发现面责任在我方，登记面随动账入账。

## 字段四：诉求体

诉求体型＝动作诉求（请领办域改其域某件某处，逐项可销账）。两项并列：

R-1（flux2-klein-9b 纯文生图模板）：请在 B 侧注册表中新增一枚 flux2-klein-9b 的纯文生图（T2I）一等公民工作流模板与注册条目。要求＝无 references 段、bindings 完整（filename_prefix／prompt／seed／steps／cfg／sampler_name 等现编辑条目同款键面）、模板内零参考加载节点（LoadImage 节点零枚、ReferenceLatent 链零枚、VAEEncode 参考链零枚）。派生口径＝应由现编辑模板 gateway／workflows／image_flux2_klein_image_edit_turbo.json 同一基线机械生成派生（删参考链后链内零悬空输入），并纳入漂移／parity 检查；编辑模板原样保留不动。

R-2（flux3-klein 纯文生图模板）：请在 B 侧注册表中新增一枚 flux3-klein 的纯文生图（T2I）一等公民工作流模板与注册条目。要求同 R-1（无 references 段、bindings 完整、模板内零参考加载节点）。派生口径＝应由现编辑模板 workflows.local／image_flux3_klein_image_edit.json 同一基线机械生成派生，并纳入漂移／parity 检查；编辑模板原样保留不动。

乙面平台运行时事实（不要求领办域改 C 侧面）：C 侧语义提交路对带 references 段的注册条目无条件拒放，纯文生图消费只能经手工切图绕行；新增两枚 T2I 条目后，C 侧经 /comfy/generate 免编译消费与自测便利即自然成立，无需 C 侧任何改动。

## 字段五：钉值取证面

当轮只读现取（2026-12-23）。B 侧与 C 侧成对讲法＝本链侧值（tracked blob 四十位＋行数）与工作树现势值并列；短式八位仅在与其四十位全式成对出现处使用。B 侧 HEAD＝291af8bfb3a9fbc904512d7c13117f0ac33e3e05（面单 1 枚：首枚 gateway/skills_manifest.json·末枚 gateway/skills_manifest.json／增删行数界 2→2 行）。

B 侧现势面（RoundAbout 仓）：
- gateway／pipeline.py＝tracked blob 02488ba9676166d8151a876c14d1e0e833d7b754／1315 行；工作树现势同 blob（git status 零改动该件）。
- gateway／registry.py＝tracked blob 4b92987a7cae143d4fcab1a9689b3871a1aa27c0／929 行；工作树现势同 blob。
- models.yaml＝tracked blob 0037ed6d6e1fd3d635e93d6983362b447f5077d4／796 行；工作树现势 blob d23b05379b6a35ebaeea308c759a80835760c34d（未提交增量 23 行，与 flux 诉求无关，成对讲法如实登记）。
- models.local.yaml＝gitignore 域（.gitignore 行 23），无 tracked blob；工作树现势 blob aef437cbc4b5d19a5c141dbd2d201f58826be195／1738 行。
- workflows／image_flux2_klein_image_edit_turbo.json＝tracked blob be51e96bc3c498e1a7bb8c37c8c58224d298f748／487 行；工作树现势同 blob（34 节点，LoadImage 4 枚，ReferenceLatent 8 枚）。
- workflows.local／image_flux3_klein_image_edit.json＝gitignore 域（.gitignore 行 26），无 tracked blob；工作树现势 119 行（18 节点，LoadImage 4 枚，聚合节点 RML 一枚）。
- tests／test_mcp_param_coverage.py＝tracked blob 790bf93eee70b2f65c268ca2fbd155009b8eb997／216 行；tests／test_models_local.py＝tracked blob ef48bf4ac2150fe18b2c66a5fc130443cff45f98／166 行。

C 侧现势面（本仓 HEAD＝27f24a141e931efe4994af71064d48efec2520e0（面单 4 枚：首枚 .collab/audits/QA验收签-MONITOR-GATE-LIM-20261221.md·末枚 tests/selftest_monitor.py／增删行数界 498→12 行） 起草轮现读，git ls-files -s 现取）：
- gateway／plugins／comfy_split／comfy_gateway.py＝tracked blob 59c61fedc980fdfc6561fa279e89ebf9d5a6dfed／7240 行；工作树现势同 blob。
- gateway／plugins／comfy_split／registry_face.py＝tracked blob 9ec632563c79265421fc520269ae5bacf584a5dc／615 行；工作树现势同 blob。
- gateway／plugins／comfy_split／plugin_declaration.json＝tracked blob db5e442e7113f7aaad2287f3eac12c1b82344693／184 行；工作树现势同 blob。
- .collab／research／flux2-flux3-20261223／draft.md＝未入库未跟踪件（git ls-files 零命中，成文当轮落盘），工作树现势 blob 91afffcf5c62e7dde30ca48179e59b5551e56730／172 行；评分卡 evaluation.md＝工作树现势 blob 0eb323df376f95db325c8aa9c35c4f86c3702a45／34 行。

## 字段六：依据链

所依链上件逐枚具名（blob 四十位＋行数＋关键行号三面成对，引文以 ⟦⟧ 逐字）：

一、B 侧剪枝函数 gateway／pipeline.py（tracked blob 02488ba9676166d8151a876c14d1e0e833d7b754／1315 行）：调用点行 970（剪枝腿在 build_workflow 之后、提交之前）；函数定义行 1052 起。关键引文＝行 1055「仅做删除（用户明确要求）：接口未上传的资源，其对应的 LoadImage / LoadVideo / LoadAudio 节点及 aggregator 上的输入键一并移除」；行 1059「级联：删除某个 loader 节点（如 LoadVideo）时，会连带删除依赖它的下游节点（如 GetVideoComponents），但**绝不删除聚合节点**（aggregator）」；行 1080-1084「binding 的落点节点受保护，不参与剪枝」＋「典型情形：Klein 的向后兼容单图入口 image: 76.inputs.image，而 76 同时是 images 的第 0 槽 loader」＝剪完仍为减槽编辑图，槽 0 loader 保留，语义直证。

二、B 侧注册注入函数 gateway／registry.py（tracked blob 4b92987a7cae143d4fcab1a9689b3871a1aa27c0／929 行）：build_workflow 定义行 901 起。关键引文＝行 902-905「把语义参数注入 workflow 模板副本，返回可直接提交给 /prompt 的 JSON」；行 914-922 为 bindings 逐键 set_path 注入腿，函数内零剪枝调用＝只注入不剪枝，语义直证。能力缺省行 215「capabilities: set[str] = field(default_factory=lambda: {CAP_TXT2IMG})」＋行 493「caps = set(cfg.get("capabilities") or [CAP_TXT2IMG])」＝T2I 能力面现成。

三、B 侧 flux2-klein 注册条目 models.yaml（tracked blob 0037ed6d6e1fd3d635e93d6983362b447f5077d4／796 行）：行 146 起 flux2-klein-image-edit-turbo，工作流引用行 147「workflow: image_flux2_klein_image_edit_turbo.json」，行 160 起 references 段（images 四枚 76／IMG2／IMG3／IMG4），行 190 起 bindings 含行 191「image: 76.inputs.image」＝槽 0 受保护根源。

四、B 侧 flux3-klein 注册条目 models.local.yaml（gitignore 域，工作树现势 blob aef437cbc4b5d19a5c141dbd2d201f58826be195／1738 行）：行 1577 起 flux3-klein，行 1578「workflow: image_flux3_klein_image_edit.json」，行 1585 起 references 段（aggregator: RML，images 四枚），行 1601 起 bindings 含行 1602「image: 76.inputs.image」。

五、C 侧拒放判定 gateway／plugins／comfy_split／comfy_gateway.py（tracked blob 59c61fedc980fdfc6561fa279e89ebf9d5a6dfed／7240 行）：_references_unsupplied 定义行 798 起。关键引文＝行 801-803「条目 references 段（注册面第十一字段＝装载面顶层 dict 形状闸已保形）任一媒体族（images/videos/audios）在场非空＝本路零供给面」＋行 805「fail-closed 无条件拒放读数」；调用点行 879。空段／空族放行语义行 804「空段/空族（references:{} 或 images:[]）＝无参考图载荷＝放行（零误拒＝G-W1 非参考族臂）」＝T2I 条目无 references 段即天然放行，无需 C 侧改动。

六、C 侧渲染注入 gateway／plugins／comfy_split／registry_face.py（tracked blob 9ec632563c79265421fc520269ae5bacf584a5dc／615 行）：build_graph 定义行 543 起。关键引文＝行 544「语义参数注入渲染整图（host build_workflow 形制 parity·AC-1 同图一致）＝deepcopy 模板→effective＝defaults 中命中 bindings 者 ∪ values→逐键沿路径 set_path」；函数内零剪枝腿＝只注入不剪枝，语义直证。

七、C 侧读腿载体同源：registry_face.py 行 7「载体＝文件直读（架构席会签件 §B 判定）：models.yaml ∪ models.local.yaml 现读」＋行 30「禁动面白纸＝本件对 RoundAbout 上游仓零写（只读零写＝我方只读不写白纸）」；plugin_declaration.json（tracked blob db5e442e7113f7aaad2287f3eac12c1b82344693／184 行）行 165-181 registry_paths 三实例路径值全部直指 C:/Work/ComfyUI-cu130/ComfyUI/custom_nodes/ComfyUI-Roundabout/models.yaml。

八、调研报告定稿：.collab／research／flux2-flux3-20261223／draft.md（工作树现势 blob 91afffcf5c62e7dde30ca48179e59b5551e56730／172 行，未入库未跟踪件，成文当轮落盘）；评分卡 evaluation.md（工作树现势 blob 0eb323df376f95db325c8aa9c35c4f86c3702a45／34 行）总分 89 达交付线。报告读者行定 flux2 klein 9B 与 flux3 klein 为在册两代实装口径，选型面具名两枚模型即本单诉求对象。依据链旁证＝产品基线 product-v2.9 行 20「调研归席」：调研报告产出归产品席，报告归属产品席在册。

排程生成项登记：本单为用户裁定方向直派，无对应计划面单行，申报为排程生成项；依据链以主理人呈请任务书＋当轮只读取证为据。

## 字段七：响应面与时效

领办域销账动作：R-1＝models.yaml（或 models.local.yaml 覆盖层，领办域自择）新增 flux2-klein-9b T2I 条目＋workflows／ 新模板文件（无 references 段、bindings 完整、零参考加载节点）；R-2＝同法新增 flux3-klein T2I 条目＋模板文件（workflows／ 或 workflows.local／，领办域自择）；两项均须纳入漂移／parity 检查（建议挂靠 tests／test_mcp_param_coverage.py 能力面或新增同构守卫册，守卫判据＝T2I 条目 references 段缺位且模板 LoadImage 零枚）；编辑模板原样保留不动。消费判据归 B 侧，条目落点自择。

我方侧销待口径：成文即销「待发」态（已成文待发投递）。投递态归主理人窗登记。终点表述统一＝成文＋登记＋呈递主理人。

时效：B 侧下一收口拍／汇链窗（RoundAbout 仓下一 release 收口拍，参照 HEAD 291af8bfb3a9fbc904512d7c13117f0ac33e3e05（面单 1 枚：首枚 gateway/skills_manifest.json·末枚 gateway/skills_manifest.json／增删行数界 2→2 行） 2026-11-24 收口形态具名窗口；无固定日期承诺，时效值不取不可判表述）。

## 字段八：状态面闭集与回流挂钩

状态面闭集＝已登记／已投递／已消费／已闭合 四态。本件成文＋登记＝置「已登记」。「已投递」归主理人窗回注，「已消费」归领办面回注，「已闭合」＝双侧账平后由领办收口或我方随动账销账后置态；本席禁回注「已投递／已消费」。状态变更＝在件尾状态行追加（append-only，状态行历史不回改）。

回流挂钩：工单件被我域票链消费时＝票链侧回流件引用工单件号 EXT-2026-12-23-FLUX-KLEIN-T2I-REGISTRATION-v1＋盘 blob 成对（工作树现势 blob 随盘时现取）；工单件侧不反向写票体。

状态行：已登记（2026-12-23 成文＋登记＋呈递主理人）。
状态行：已投递（2026-12-23 主理人主根窗投递，HJH-AILab/RoundAbout issue #14 https://github.com/HJH-AILab/RoundAbout/issues/14，created_at 2026-12-23T02:19:49Z）。
