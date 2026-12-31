# EXT · 致 LLM 反代网关面（127）· 准入环 fp 入册工单 v2（流程设计对齐版·取代 probekey-gate-admission v1）

- 发单方＝百工团队联调窗（产品 A 算力池网关侧）·出具＝主理（真源署名见尾）
- 取代关系＝本件取代 EXT-llmproxy-probekey-gate-admission-2026-12-11（v1 已打 SUPERSEDED 留档）＝v1 诉求全存续，本版按双方已对齐的流程设计重述动作面＋补两枚坐实读数
- 决策者口径在册＝INTK-0274（fg 鉴权＋key 的 fg 作入栈 id＝与贵码面现读逐环对号＝流程定性互认）

## 一、流程设计双方对齐确认（本工单的骨架·逐环对贵码面现读）

1. **入栈凭据＝key 明文，鉴权键＝fg（fp8）**：贵准入闸 `auth_ok_decide`＝`sha256(raw)[:8]` 查 fp 集一次判同（keyauth.py:17 现读在册）＝**贵册只需存 fp，明文不入贵册**。
2. **贵准入册形制＝fp8→label 平铺**：`load_keybook` 校验面＝fp 须 8-hex 平铺（keyauth.py 校验注释在册）＝**与我方 `GET /admin/keys/snapshot` 下发 payload 同形**（贵码注释原文自证"锚＝NAS 快照 payload 形制"）。
3. **非直连（indirect）面归因**：闸后 `face_of(UA 前缀 ∧ 源 IP)` 判定→按 fp 取我方快照册 label＝α 路径（已裁正解＝b-no-gate addendum＋OPS-1211-KEYPULL＝ip 只作归因输入不作闸＝贵码 :1372/:1669 已钉）。
4. **我方出向已就位**：UA 打标实值 `NASGateway/rev43-d6330a9`（前缀恒 `NASGateway/`）＋源址 `.230`（已在贵 `key_snapshot_source_ips`/`probe_allow_ips` 现值）＋探测腿携 key 明文（`probe_key_env` 形制已注入我方 env＝UPSTREAM_KEY_LMGW）。

## 二、唯一待贵动作（准入环入册·贵面职权）

- **动作＝把 fp `3cf17374` 一行入贵准入环真源册**（`auth_key_files` 指向的 fp8→label 平铺册），label 建议 `llmgw-heartbeat-probe`（最终 label/档位/限额＝贵面自裁）。
- **key 明文不经本件**＝沿用既有人递/文件通道（贵需时知会，我方按 keydist 供给侧既有交付形制递）。
- **最小权限申明沿 v1**＝该 key 我方只用于网关心跳探测（`GET /v1/models`），不承业务推理流量。
- **形制注记（本轮新坐实·候贵核验）**＝我方旁读贵 `data/auth-keys.json` 顶层为 `{"keys": [...]}` 包裹形＝与贵 `load_keybook` 平铺校验面不认＝**该册可能对环零贡献**＝若入册后我方探测仍 401，优先核此形制（这或许就是此前入册不生效的根因）＝核验与处置归贵面内政，我方不代执。

## 三、随单知会一枚（非诉求·归因读数已坐实）

- 贵侧现网 `auth reject: 401 from 192.168.31.197 route=/slots|/metrics fp=none` 反复流＝**非我方腿**（三反形在册：fp=none＝无凭据头＝我方探活腿必携 key；/slots、/metrics＝llama.cpp 引擎原生面＝我方适配器只发 /v1/status＋/v1/models；源址 .197＝001 终端≠我方 .230）。
- 归因读数真源＝我方取证登记 `.collab/evidence/fg-handover-attribution-evidence-2026-12-11.md`（台账 INTK-0274 链笔 39f9ee98）。
- 处置选项（贵面自裁二择或另裁）＝.197 入贵 `probe_allow_ips`（该两路由已在贵免键豁免表 `_PROBE_ALLOW_ROUTES`，入 IP 即静默）／或 001 侧停源／或容忍现状不清音。我方无诉求只出读数。

## 四、动作后互认读数（消红契约）

- 贵入册生效（贵 config 热读沿贵册）后＝我方 60s 慢环探测自动吃到清单＝我方即出消红读数（llm 单发 success＋usage＋抽象名选机不再 model_unregistered）并知会贵面。
- 若入册后我方仍 401＝按 §二形制注记互查一轮再议。

## 五、真源署名（本件＝誊录投递非新判）

- 流程设计定性＝决策者口径 INTK-0274＋本窗对贵码面只读现读对号（keyauth.py:15-17/31/53/63-70/104＋collector_proxy.py:700/1372/1652-1675/1667）。
- 已裁判定链＝key-supply-symmetry-verdict＋b-no-gate-symmetry-addendum（α 正解/γ 判废）＋ua-tag-verdict（d718e2a4）＋llm503-nocapacity-verdict（95bded9818）。
- 我方侧就位登记＝.collab/evidence/llm503-fix-rollout-2026-12-11.md（env/名册/快照 n=6 全对号）。

（完·候转发＝127 反代窗·2026-12-11 21:4x）
