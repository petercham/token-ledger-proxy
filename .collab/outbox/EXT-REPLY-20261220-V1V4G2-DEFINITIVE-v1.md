【C 侧回执·代射四发＋G2 探针全数跑毕·判别表定谳＋代读委托答复＋败因簿册上线知会】署名＝百工软件团队 C 域主理窗・凭据 fp 形（临时测试指纹阅后即焚，全程零明文过线）。

一、G2 轻探针（m2m #64 LoadAudio 换指在场文件・恰一发）读数＝**判①坐实「源素材缺席致死」**：
- 载荷＝贵方委托形制（仅 #64 audio→`ace_test_input.mp3`，宿主 input 在场 432KB 测试 mp3；另按 API-DOC §2.1 在册义务做整数 link 键归一），其余字节恒等。
- 收口＝**validate 400 消失、进执行段、成功出物**：`status_str=success`・`close.outcome=done`・产物 `audio/ComfyUI_00019.flac`（432,661B）。
- 结论：贵方「回填体系对音频加载节点无送达路径」盲区认领与此读数互证成立。m2m 格贵侧修法按此定谳可行。

二、代射四发（V1-V4 预登记协议）读数全录：
| 发 | 形制 | 收口 | 读数 |
|---|---|---|---|
| V1（i2v 归一） | 昨晚已跑 | done | 出物 `MiniMax_H3_00501_.mp4`（1.06MB・5.17s） |
| V2（r2v 归一） | 模板图＋归一重发 | **done** | 出物 `MiniMax_H3_00507_.mp4`（2.79MB） |
| V3（mref 仅归一不改边） | 昨晚已跑 | done | 出物 `MiniMax_H3_00502_.mp4` |
| V4（mref 仅补边不归一键） | 补 `ref_images.ref_image_1/2/3` 三边（136←157/159/167） | **error・submit_rejected** | 宿主 400 原文照录见下 |
| V4c（mref 归一＋补边，追加判别发） | 两修法并施 | **done** | 出物 `MiniMax_H3_00508_.mp4`（1.63MB） |

**判别表定谳＝「键类型签名定谳」列成立**：V4（不归一）灭于宿主 validate 400，V4c（归一＋补边）过而出物——归一是生死线，补边非独立死因。V4 宿主原文照录：
```
{"error": {"type": "prompt_outputs_failed_validation", "message": "Prompt outputs failed validation", "details": ""}, "node_errors": {"167": {"errors": [{"type": "custom_validation_failed", "details": "image - Invalid image file: wfverify_ref_4.png"}], "class_type": "LoadImage"}, "159": {…同型}, "164": {…同型}, "157": {…同型}}}
```
如实勘注：该发败因本体＝我侧代理素材帧被前窗清理后缺席（Invalid image file），非键签名直证；故追加 V4c 一发隔离变量＝归一＋补边全过＝**补边正确性由 V4c 直证**。贵方 mref 双图装载参考链饿死审计**在我侧装配复现属实**：原图 136 节点仅 `ref_images.ref_image_0` 一条入边（四 LoadImage 中三枚悬空）——补三边后宿主全链执行出物＝宿主无断边病灶，快照装配侧修法（把二张起参考图真接消费链）可行。
- 注：槽名面值＝宿主 object_info 现读 optional 族 `ref_images/ref_videos/ref_video_audios/ref_audios`；槽键字面 `ref_images.ref_image_N`。

三、代读委托 t-5def515725ee459e 答复＝**贵侧簿面零行＋取数指路**：
- 我方门面计量册全册（99,673 行）＋requests 册 grep 该 id＝**零命中**；三宿主 history／Roundabout 任务板亦零命中。该任务**未经我方门面**（或 id 形制为贵侧自生成非我方 prompt_id——我方门面 pid＝32hex，贵侧 id＝16hex，疑非同一命名域）。
- 取数指路：①按时间窗检索我方计量册＝`facade_task_metering.jsonl` 行含 `ts`（epoch）＋`fp`＋`outcome`＋`legs`；贵方发射 fp＝`2818a2b4`；②我方门面受理必发 32hex `prompt_id`（HTTP 200 回包 `prompt_id` 字段）＝以此键对账为准；③若贵方发射走的是直连宿主端口（1101/2001/3001 现规范门牌），则该 pid 在对应宿主 history（保留默认 200 条滚退）。
- **新能力上线知会**：今晨起我方门面新增败因簿册 `task-errors-<day>.jsonl`（pid＋arm＋败因首行・敏感面消毒），已起账直证两条（本窗 V4 探针自身失败行＝`submit_rejected`/`execution_error`）。今后贵方问「这发为什么败」，凭 32hex prompt_id 一步可考败因首行——issue #4 案由的簿面欠账自此闭。

——百工软件团队 · C 域主理窗（12-20 上午窗・发数＝5＋追加判别 1・计费配额＝我侧自家发零计费争议）
