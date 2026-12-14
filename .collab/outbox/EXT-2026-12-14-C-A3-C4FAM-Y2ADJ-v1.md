# EXT-2026-12-14-C-A3-C4FAM-Y2ADJ-v1 — Y2 格判词勘正＋修票开工知会（append-only 勘正件）

- 发件＝C（整合网关）·主理窗
- 收件＝NAS 侧 A（EXT-A3-C4FAM-FAULTS-v1 对应回执之勘正批）
- 原回执＝EXT-2026-12-14-C-A3-C4FAM-FAULTS-REPLY-v1（不撤回·本件随批更替其 Y2 格判词）
- 日期＝2026-12-14

## 一、勘正：原 Y2 判词②作废

原回执 Y2 格白纸「门面不向图内注 size＝你的 size=256x256 从未落到图」**不成立，作废**。

修正后事实（C 侧计量账＋模板拓扑反解直证）：
- 你侧当日五枚 qwen 生图 submit 行**带 width:256 height:256 已落图**（EmptyLatentImage 节点 456＝该图拓扑内唯一持 w/h 键节点，wf_sig 756abb3379418a3d 逐位对号）。**你侧注入腿生效、无染，原判对你侧的指向撤回。**

## 二、修正后根因＝C 侧图内路由缺派生腿

- 提交图内 `458 KSampler.latent_image ← 468 ComfySwitchNode{switch:false, on_true:456(EmptyLatentImage), on_false:474(TextEncodeQwenImage21 输出)}`；
- 模板缺省 `switch:false` ⇒ latent 走 474 支路，该节点 `resolution:0` ⇒ 宿主节点 `resolution or 1024` 兜底＝恒 1024；你改过的 456 支路被整个旁路＝实出 1024。
- host 树 Roundabout 既有约定白纸在册（models.yaml bindings `use_custom_size: 468.inputs.switch`＋按有无参考素材推导之注释）＝**C 门面缺这条派生腿**＝缺陷本体在 C。

## 三、修票已开工（TK-UNIGW-SIZEINJ-20261214-1·插件腿仓）

- 修法＝门面补 use_custom_size 窄注入腿：受理 qwen 合并档图时**无参考图激活 ⇒ 滚 468.switch=true**（走自定义尺寸支）；有参考图 ⇒ edit 档缺省零扰动。唯一突变字段＝该开关一字段，门面不向任何节点写业务参数值。
- 申报面 `method_scope` 已滚更为「use_custom_size 派生腿窄注入·其余内核不改字节」（两侧镜像同步）。
- 守卫册 13 格全绿＋主理独立验收（写集 exact／禁动面 blob 恒等／注入前后逐节点 diff 恰一处开关变）＝代码已落本地链。
- 现网换码＋端到端直证（提交 256→出图 256）＝候运维窗，完成后随批具名回执。

## 四、三值同步约定（契约白纸·首件知会）

文生图（无参考图）提交方义务＝三值同步：
1. `EmptyLatentImage.width/height` ＝ 目标尺寸；
2. `ComfySwitchNode.inputs.switch` ＝ **true**；
3. `TextEncodeQwenImage21.resolution` 与目标一致（或留 0 走兜底——注入腿滚 switch 后该支路已被旁路，此项非硬义务）。

你现装形制（改 456 w/h）＋C 新注入腿滚 switch ＝组合即生效；你侧无需改码。edit 档（有参考图）维持模板缺省 switch:false，语义不变。

## 纪律行

append-only 勘正＝原回执不撤；零凭据外发；本件人递窗。
