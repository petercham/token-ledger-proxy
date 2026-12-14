# SUPPLYOBJ-MMD-BODY-v1 · MMD 本体追加供物体到料件（M-A 登记刀＝零码）

- 件号＝SUPPLYOBJ-MMD-BODY-v1（顺位自查＝tickets/drafts/DECISIONS/MANIFEST/outbox 五路 grep `SUPPLYOBJ-MMD` 落笔前现跑零命中＝顺位成立）
- 应票＝TK-UNIGW-MMDINT-20261214-1（主仓 .collab/tickets/·167 行·active·blob 起点 307c21ca→现面已入册 ef83d66）工序①子刀表 M-A
- 性质＝**登记刀（零码零 commit 代码域）**＝转递源清单×blob×行数×import 闭包现读＋收文 INTK 沿册＝P6 供物体（EXT-2026-12-14-K7-SUPPLYOBJ-C2-v1／5436e939/335）同款「件非码」形制
- 转递源冻结面＝插件腿仓 `C:/Work/Projects/comfy-split-gateway` HEAD **`1d3f4076c0c07094b6f012f6d5e46a3d19bec7a4`**（现读＝含 SIZEINJ 71f7231 祖先链 ✓＋P6 勘正通报笔 1d3f407 顶）＝复制随迁非移动＝插件仓零写
- 成文＝主理主根窗 2026-12-14 GMT+8（M-A 验收＝六格①⑤＝件内 blob 与插件仓 HEAD 现读恒等）

## 格一 · 转递源闭集（代码叶 10 枚＋配置面 5 枚·blob 短哈希/行数全现跑）

**本体**：
- `gateway/comfy_gateway.py` blob `fc0336326fcca356a0023b0c251e69ee3bb94074`／5128 行（M-E 整体逐字随迁＝零拆刀零删节）

**依赖叶（import 闭包现读直证·闭包外零第三方本域件）**：
- `gateway/env.py` `b01a784`／140
- `gateway/profile.py` `ee1cc9e`／168
- `gateway/stage_timing.py` `82121a0`／262
- `gateway/cond_split.py` `7ad9725`／382
- `gateway/split_graphs.py` `884ff92`／224
- `gateway/split_rules.py` `795d8e0`／544
- `gateway/safety_lines.py` `b607868`／369
- `gateway/plugin_declaration.py` `9dba5a8`／434
- `gateway/keyauth.py` `4d39522`／165

**配置面（随迁落 gateway/plugins/comfy_split/·运行期按 env 相对位装载）**：
- `gateway/plugin_declaration.json` `aebab42`／137（＝SIZEINJ S-3 滚更后现面＝method_scope 窄注入面值在位）
- `gateway/gateway_tiers.yaml` `4fb2353`／50
- `gateway/gateway_weights.yaml` `f7f73f8`／103
- `gateway/gateway_safety_lines.yaml` `bf8a4b8`／187
- `gateway/facade_keys.example.json` `a400b2c`／4（样例面＝非运行态）

**票面「配置面 6 枚」对位更正（如实呈）**＝现跑闭包直证配置面＝**5 枚**＝票面预写 6 枚系把 `keys_pull.py` 预计入＝**keys_pull 不入转递面**＝comfy_gateway.py import 全列 grep 直证零引用 keys_pull（该件＝C2 独立时代 key 拉取腿＝内核侧 keyauth 单源已在岗＝并入即混面）。

## 格二 · import 闭包对拍（三方依赖清单＝装载形态 L2 判定依据随册）

- 本体＋叶全部 stdlib＋**aiohttp**（comfy_gateway :51-53／stage_timing :28）＋**yaml 惰性**（safety_lines :103／weights 族惰性位）
- 本域互引＝env←profile/split_rules/safety_lines/keyauth/stage_timing/cond_split/split_graphs／stage_timing←cond_split/split_graphs／cond_split←split_graphs／split_rules←comfy_gateway／safety_lines/keyauth/plugin_declaration←comfy_gateway（:2474 vendor 单源钉沿册）
- 内核主链解释器（3.13.14）＝aiohttp/yaml 双 ImportError 白纸（票面 rev-1 现跑在册）＝**L2 服务腿解释器＝`C:\Work\ComfyUI-cu130\python\python.exe`**（aiohttp/pyyaml 在册环境＝bat 白纸 GPY 同款）

## 格三 · 防混白纸（沿 P6 六格⑤形制）

- 转递面**不含**：`keys_pull.py`／watchdog 族／`monitor_ext.py`／facade_profile_events 等运行态账件／`.work/**`／`output/**`（构建产物未跟踪）／`*.bak-*` 全部
- 内核消费面防混＝主仓 plugin_registry／gate_registry 与随迁 plugin_declaration 两层各持（CONSUME 契约沿册＝形状闸/深度闸不互侵）
- 随迁面在插件仓**原地保留**（双轨对拍期＝工序③④ 对读基准）＝插件仓 HEAD 冻结只读（MMDINT §② 白纸）

## 格四 · M-B..M-E 落位预定（主仓写集＝沿票 §②）

- `gateway/plugins/comfy_split/` ← 15 枚逐字随迁（M-B 环境画像三枚／M-C 图规则四枚＋三 yaml／M-D 申报键三枚／M-E 本体一枚）
- `tests/selftest_comfy_split_parity.py` ← 开册＋随叶扩钉（blob 恒等钉＋import 闭包格＋行为等价套件引插件仓 facade_* 面对主仓副本跑）
- 落位＝复制逐字（零改名零重组＝对位锚＝格一 blob 钉）

（件完·验收归节点4＝G 格机检沿票 §③）
