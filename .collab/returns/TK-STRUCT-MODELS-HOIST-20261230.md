# 回流件：TK-STRUCT-MODELS-HOIST-20261230-1（models/ 提升平级，零停机版）

- 席位：工程师席（models-hoist-eng2，接手上一实例中断后的收尾；搬迁本体已完成，本实例未重做搬迁）
- 基线：HEAD `89bd4dc`（提交前）；服务全程在场，未杀/未重启 1101/2001/3001/8080/8787，未动看门狗与 config.json
- 回流类型：完成

## 结论

搬迁收尾完成：`gateway/models/` → `models/`（563 文件）；8 个宿主 junction 已重指 `models\<名>`；宿主 yaml 仅行 2 改动；仓内 `.gitignore` + 权威 yaml 注释 + 裁定翻新件已暂存待单提交。盘点对等：562 个权重文件 sha256 逐行全等（唯一不等项为权威 yaml 注释行，属派单预期改动）。

## 证据摘要

1. **现状复核（2026-12-30 19:05 后本实例复读）**：`models/` 563 文件；`gateway/models/` 不存在；`git ls-files models` 仅 `models/extra_model_paths.yaml`；8 个 junction `.Target` 全部为 `C:\Work\Projects\token-ledger-proxy\models\<名>`（BiRefNet/checkpoints/diffusion_models/embeddings/loras/text_encoders/TTS/vae）；宿主 `extra_model_paths.yaml` 行 2 = `base_path: C:/Work/Projects/token-ledger-proxy/models`，与 `.scratch/extra_model_paths.host.bak` diff 仅行 2 一行；`.gitignore` L18-19 已为 `models/*` / `!models/extra_model_paths.yaml`；权威 yaml 暂存 rename + 未暂存 :6 注释改动「= models/<子目录>」。
2. **搬后盘点对等**：`.scratch/MODELS-HOIST-before.sha256` 563 行（512,108,938,830 B，`.scratch/MODELS-HOIST-before-tree.txt`）；搬后全量 sha256 复核 563 行，路径归一后 562 个权重文件哈希逐行全等；唯一不等项 `extra_model_paths.yaml`，`git show HEAD` 对拍仅 :6 注释一行差异。
3. **探活分层**：
   - junction 层（文件级）：经宿主 `C:\Work\ComfyUI-cu130\ComfyUI\models\<名>` 路径各抽最大权重文件 8/8 命中（BiRefNet/General.safetensors、checkpoints/yue2_3b_bf16.safetensors、diffusion_models/drama3_int8experts_bf16.safetensors、embeddings/snowleopard_768p5s20_3stage.safetensors、loras/dmad_minimax_h3_4step_full_critic_comfyui.safetensors、text_encoders/qwen3vl_32b_minimax_h3_int8_convrot.safetensors、TTS/qwen3_tts/Qwen3-TTS-12Hz-1.7B-VoiceDesign/model.safetensors、vae/minimax_h3_video_vae_fp16.safetensors）。
   - yaml 层：仅回读宿主 yaml 行 2 为新值 + 除行 2 外无变化；**不宣称运行中进程已生效**（`apply_custom_paths` 启动时仅执行一次，yaml 改动待下次自然重启生效）。
   - 服务在场：1101/2001/3001 `/system_stats` 200；8080 `/health` 200；8787 `/health` 200（`split_switch` 现值 true，`plugins/comfy_split/plugin_declaration.json`）。
   - 分段实跑（split_switch=true）：**未执行**。原因：本收尾实例未获现成可投工作流图件与 8080 投递凭据（凭据面红线零触碰，`tests/` 无现成实跑投递脚本）；派单 §五.5 要求「能完成则做、做不到写明原因，不得伪造」，故登记未做，不作完成宣称。
4. **仓内验收**：`git check-ignore -v models/checkpoints` → `.gitignore:18:models/*`；`git ls-files models` → 仅 `models/extra_model_paths.yaml`；`py -3.12 -c yaml.safe_load` 输出 `. True`（系统 `python` 与 `.venv` 无 PyYAML，改用 py -3.12）。
5. **引用面复核**：`docs/`、`MANIFEST.md`、`gateway/*.py`、`tests/*.py` 均无 `gateway/models` 引用（仅 `.workbuddy/memory` 历史叙述命中，保留）；无文档改动面。
6. **裁定翻新件**：新建 `.collab/architect/裁定翻新-票2-models落点-20261230.md`，标注 `TK-MAINT-GATEWAY-MODELS-UNIFIED-ADDRESSING-20261228-1` 与 `TK-MAINT-MMDMODELS-CENTRAL-20261222-1` 落点由 `gateway/models/` 改 `models/`；两原票/设计件未回改。

## 提交

单提交（含票号）：`models/extra_model_paths.yaml`（rename + :6 注释）、`.gitignore`、裁定翻新件。宿主 yaml 与 junction 为仓外物理改动，不进提交。提交 hash 见本回流件提交后补记（本件与提交同一落盘批次，hash 以 git log 现读为准）。
