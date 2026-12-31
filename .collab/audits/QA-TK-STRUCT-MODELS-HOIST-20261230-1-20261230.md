# QA 独立验收：TK-STRUCT-MODELS-HOIST-20261230-1（models/ 提升平级，零停机版）

- 席位：QA 席（models-hoist-qa，沈得严），未参与施工；结论只认本席亲手复读的证据。
- 被验提交：`41c11ec`（父 `89bd4dc`，单提交）；派单 v2 `.collab/tickets/TK-STRUCT-MODELS-HOIST-20261230-1-dispatch-v2.md`；回执 `.collab/returns/TK-STRUCT-MODELS-HOIST-20261230.md`；预查 `.collab/audits/MODELS-HOIST-PRE-SURVEY-20261230.md`。
- 验收性质：只读验收；未改任何文件（除本结论件）、未杀/未重启任何进程、未碰凭据。
- 首行结论标记：`MODELS-HOIST-QA: PASS`（见文末结论节）。

## 1. 提交范围 — 通过

`git show --stat 41c11ec` 仅 4 件：裁定翻新件（A）、回执件（A）、`.gitignore`（M）、`{gateway/models => models}/extra_model_paths.yaml`（R097 rename）。父提交 `89bd4dca…` 与派单基线一致。

- yaml rename diff 仅 `:6` 一行：`# —— 内置键：网关相对目录（= gateway/models/<子目录>）——` → `（= models/<子目录>）`，余行逐字未动。
- `.gitignore` diff 仅 L18-19：`gateway/models/*` → `models/*`；`!gateway/models/extra_model_paths.yaml` → `!models/extra_model_paths.yaml`，余行未动。
- 无任何出界文件；`git show` 不含原票/原设计件路径（见 §8）。

## 3. 宿主侧 junction 与 yaml（仓外，只读）— 通过

- 8 个 junction `Get-Item .Target` 亲手复读，全部 LinkType=Junction，目标均为 `C:\Work\Projects\token-ledger-proxy\models\<名>`：BiRefNet、checkpoints、diffusion_models、embeddings、loras、text_encoders、TTS、vae（逐项与回执一致）。
- 宿主 `C:\Work\ComfyUI-cu130\ComfyUI\extra_model_paths.yaml` 行 2 = `base_path: C:/Work/Projects/token-ledger-proxy/models`；与 `.scratch/extra_model_paths.host.bak` 的 `diff -u` 仅行 2 一行（`gateway/models` → `models`），其余逐行无变化。现行文件 1261 字节 vs 备份 1269 字节（差 8 = `gateway/` 长度差）。

## 4. junction 层探活（文件级命中）— 通过

经宿主 `ComfyUI\models\<名>` 路径各取该目录下最大真实权重文件，`os.path.isfile` 逐项亲手验证 8/8 命中：

| 目录 | 命中文件 | 字节 |
|---|---|---|
| BiRefNet | `General.safetensors` | 444,473,596 |
| checkpoints | `yue2_3b_bf16.safetensors` | 7,799,983,228 |
| diffusion_models | `drama3_int8experts_bf16.safetensors` | 38,696,411,408 |
| embeddings | `snowleopard_768p5s20_3stage.safetensors` | 86,864,832 |
| loras | `dmad_minimax_h3_4step_full_critic_comfyui.safetensors` | 1,956,195,976 |
| text_encoders | `qwen3vl_32b_minimax_h3_int8_convrot.safetensors` | 27,141,342,152 |
| TTS | `qwen3_tts/Qwen3-TTS-12Hz-1.7B-VoiceDesign/model.safetensors` | 3,833,402,552 |
| vae | `minimax_h3_video_vae_fp16.safetensors` | 5,207,808,496 |

（非仅 `/system_stats` 进程存活证据；权重文件经新 junction 实际可达。）

## 5. 服务在场 — 通过

亲手 `curl` 现读：1101 `/system_stats` 200、2001 `/system_stats` 200、3001 `/system_stats` 200、8080 `/health` 200、8787 `/health` 200。本次验收全程未杀/未重启任何进程、未调看门狗、未动 config。

## 6. 仓内验收 — 通过

- `git check-ignore -v models/checkpoints` → `.gitignore:18:models/*`，命中。
- `git ls-files models` → 仅 `models/extra_model_paths.yaml`。
- `py -3.12` yaml 解析输出 `. True`（`base_path` 与 `is_default`）。
- 补记：`gateway/models/` 现为仅剩空子目录（`TTS/dramabox`、`TTS/higgs_audio_v3`，0 文件），非派单预期的“整根删除”，但零文件残留、零 git 跟踪面，不影响寻址与验收口径；`models/` 实测 563 文件，与盘点行数一致。

## 7. 分段实跑（派单 §五.5 验收命令 5）— 判为可替代，非必补项

工程席报告：分段实跑未执行（无现成投递图件、凭据红线零触碰）。本席独立判定：**可由 junction 层文件级命中 + 服务在场 + split_switch 现值 true 替代，不构成必补项**。依据：① 派单 §五.5 原文为“能完成则做、做不到须写明原因，不得伪造”——实跑在派单口径内即为“能则做”的收尾证据而非硬闸；工程席已写明原因且未伪造；② 本票搬迁的实际风险面——权重寻址是否仍可达——已由 §3/§4 的 junction 文件级命中（8/8 最大权重文件经新 junction 路径实际可读）、宿主 yaml 行 2 内容核对、§5 服务在场与 `split_switch` 现值 true（`plugins/comfy_split/plugin_declaration.json` 亲手读 `{"value": true}`）四项独立复核所覆盖；实跑仅是端到端重演，不新增寻址事实。开放观察项（不阻断收口）：下次自然重启后（宿主 yaml 内存生效时）建议顺带做一次分段实跑补证。

## 8. 裁定翻新件 — 通过

`.collab/architect/裁定翻新-票2-models落点-20261230.md` 存在（提交内 A），标注 `TK-MAINT-GATEWAY-MODELS-UNIFIED-ADDRESSING-20261228-1` 与 `TK-MAINT-MMDMODELS-CENTRAL-20261222-1` 落点由 `gateway/models/` 改 `models/`，声明原票/设计件只标注不回改；`git show 41c11ec` 文件清单不含两原票/原设计件路径，核实未回改。

## 2. 盘点对等 — 通过（全量复算，非抽样）

基线 `.scratch/MODELS-HOIST-before.sha256` 563 行；本席对 `models/` 全量 sha256 复算（8 分 31 秒，产出 `.scratch/MODELS-HOIST-QA-after.sha256` 563 行）。逐行比对（相对路径直接对拍，基线已剥离 `gateway/models/` 前缀）：

- 路径集合完全一致：仅在基线 / 仅在搬后均为空。
- 哈希全等：**562 行**（权重文件全等数）；不等：**1 行** —— `extra_model_paths.yaml`（基线 `73172c60…` → 搬后 `9da3f0dc…`），经 `git show 89bd4dc:gateway/models/extra_model_paths.yaml` 与 `git show 41c11ec:models/extra_model_paths.yaml` 哈希归因：与 §1 已核的 `:6` 注释一行改动精确对应，属派单预期改动，非权重内容变化。
- 不等清单（权重面）：**空**。`models/` 目录数 71，与搬前树盘点一致。

## 结论

**MODELS-HOIST-QA: PASS**

八项逐项复核全部通过：提交范围（仅 4 件、yaml 仅 :6 行、.gitignore 仅 L18-19）、盘点对等（563 行、562 权重文件全等、唯一例外为 yaml 注释行）、宿主 8 junction 全部重指新 `models\<名>`、宿主 yaml diff 仅行 2、junction 层 8/8 文件级命中、五服务 200 在场（验收未杀/未重启任何进程）、仓内验收三命令命中、裁定翻新件在位且原票未回改。

分段实跑未执行的处置：判定为可替代、不构成必补项。依据：① 派单 §五.5 原文为“能完成则做、做不到须写明原因，不得伪造”——实跑在派单口径内即为“能则做”的收尾证据，工程席已写明原因（无现成投递图件、凭据红线零触碰）且未伪造；② 本票搬迁的实际风险面——权重寻址是否仍可达——已由本席独立复核的 junction 文件级命中（§4，8/8 最大权重文件经新 junction 路径实际可读）、宿主 yaml 行 2 内容（§3）、服务在场（§5）与 `split_switch` 现值 true 四项覆盖；实跑仅是端到端重演，不新增寻址事实。登记为开放观察项：下次自然重启后（宿主 yaml 内存生效时）建议顺带做一次分段实跑补证，不阻断本票收口。
