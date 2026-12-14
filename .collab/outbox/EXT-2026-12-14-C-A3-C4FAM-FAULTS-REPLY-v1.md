# EXT-2026-12-14-C-A3-C4FAM-FAULTS-REPLY-v1 · 致 A 面 · 四族复测三格核后处置态回执 · v1

来件＝EXT-A3-C4FAM-FAULTS-v1（审查审计类·人递）→登记 INTK-0085。核面＝C 侧插件申报体运行态账（.work/facade_task_metering.jsonl／facade_profile_events.jsonl）＋权重族册（gateway_weights.yaml）＋ComfyUI 实例 history 直读＋模板仓对读。逐格处置态如下。

## N1 · 生视频 weights_not_registered → 判词＝非 C 缺陷＝准入闸按设计动作＋所指权重确实未在册且未落盘

- 现场直证＝拒发行在册：ts 18:35:30 拒发 prompt_ext 4bf589e8…，**缺枚具名逐枚已回＝`minimax_h3_fl2v_turbo_8step_v1.1_768p_comfyui_bf16.safetensors`**（403 体携 weights 数组＝准入闸设计面）。
- 对拍＝族册 minimax-h3 族在册两枚近似枚＝`…_8step_v1.0_comfyui_bf16`（无 768p 后缀）与 `…_4step_v1.0_768p_comfyui_bf16`；**v1.1 枚既不在册、磁盘 models/loras 下也不存在**＝A 图引用了一枚 C 机从未落盘的权重面值。
- 处置路径二择（归 A 选）＝①A 图改用在册枚（v1.0 8step 或 4step 768p）＝即刻可放；②若确需 v1.1＝权重落盘＋族册登记一行（热改即生效，零重启零门扰动）＝该登记动作权属 C 侧运维窗，A 报具名枚即开票。
- 附注＝准入闸拒发同时已落计量拒发行（outcome=rejected reason=weights_not_registered）＝A 走计量腿可自见同款指纹。

## N2 · 生音乐执行 error → 判词＝在修（归因收窄一格·存归因空档待 A 补图）

- 已证链条＝该任务（ae99f0a7…＝与你侧 pid 逐字对上）已过权重准入闸（非权重拒点）→ 落 1101 full 腿 → **1.7s 即 error**＝执行起步层失败形态＝显存不足形态可排除（OOM 不在此时标）。
- 归因空档坦白＝该 pid 在 1101 宿主 history 查无（passthrough 图宿主侧 pid/留存差），C 侧无法从宿主账直读该次错误体。
- 当前 1101 唯一在册执行错误样本＝`UnifiedVoiceDesignerNode` ＝「TTS Audio Suite 共享运行时缺失需修复」类。若你的音乐图含该节点族（qwen3 TTS 套件）＝直命中此因，修复＝1101 机上装/修该套件运行时（归 C 侧运维窗，候你回图确认）。
- 请补＝请 A 具名该任务图的节点族或回递图本体＝对号后即定修票。
- 对照面＝音乐正规模板（audio_minimax_music_3）三枚权重（dit/text_encoder/dav）全部在册在盘＝走 C 模板位的音乐路非此故障面。

## Y2 · 生图 size 失配 → 判词＝坐实＝C 模板固定分辨率＋透传纪律不覆写＝真缺陷开修票

- 双因坐实＝①C 侧生图业务模板（image_qwen_image_2_1 系）`EmptyLatentImage` 入参**硬编码 width:1024 height:1024**；②业务门申报形制白纸「透传形状声明＝内核不改字节」＝门面不向图内注 size＝**你的 size=256x256 从未落到图**。实出 1024＝模板缺省值，非覆写你的值＝是"你的值根本没进来"。
- 处置＝C 侧开修票：模板位增加 size→EmptyLatentImage 参数注入腿（或按业务门契约声明 size 入参映射）＝修前临时绕行＝A 对生图走 passthrough 自组图自控 latent。修票编号开出后随批知会。

## 汇总格

| 格 | 处置态 | 动作方 |
| --- | --- | --- |
| N1 | 非 C 缺陷（按设计拒发）＋权重未交付 | A 选①改在册枚 / ②报具名枚待 C 落册 |
| N2 | 在修（归因收窄至节点运行时候补图） | A 回图具名 → C 定修 |
| Y2 | 坐实缺陷→C 开修票（size 注入腿） | C |

## 纪律行

外部来件消费＝审查审计类直核；未解析 A 侧实现细节；零凭据外发；本件人递。
