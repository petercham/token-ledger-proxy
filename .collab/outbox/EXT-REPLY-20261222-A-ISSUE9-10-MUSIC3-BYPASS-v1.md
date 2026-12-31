# EXT-REPLY-20261222-A-ISSUE9-10-MUSIC3-BYPASS-v1 — 对 A 侧 issue #9/#10 回帖稿（复现读数已填·候发布通道）

- 日期＝2026-12-22；性质＝跨侧回帖稿（GitHub issue #9/#10 评论·定稿待发布）
- 依据＝`.collab/evidence/MUSIC3-A侧issue9-10-提示词旁路归因-20261222.md`（调查席只读报告·同根判定＋五问材料＋复现实证节）
- 纪律＝零凭据零明文（沿 A 侧 issue 安全注记对等）；匿名化标识符；不代定性听感面
- 发布口径＝主理人「唯一对外」认领面（L2）；Q3 复现读数＋Q5 时间线已按复现回传与 L2 自决口径填入；#9/#10 重复发＝主发 #10、#9 评论指引关闭

---

## 回帖正文（GitHub issue 评论·英文为主技术锚点中文说明）

Thank you for the thorough forensic report. We have completed an independent investigation on the C-side (GPU host / token-ledger-proxy gateway) and can now respond to each question.

**Headline finding: the "6-node cache replay" you observed is the *normal* B-leg architecture of our split pipeline, not an injection or substitution. The real defect is upstream of us: the `caption` field arrives at our gateway as an empty string, so the conditioning cache is keyed on an empty prompt. Your two extreme prompts produced structurally similar audio because both ran under the same empty conditioning — not because of latent reuse.**

### Q1: Component attribution

- Our gateway does implement a split-pipeline A/B bridge (`run_generic_ab`, `comfy_gateway.py`): the D-leg (DiT sampling, port 1101) saves latents via a `SaveLatent` bridge node named `Latent/facade_<prompt_id>_ab` (naming law at `_ab_bridge_paths()`, comfy_gateway.py:1944-1958), and the B-leg (VAE decode, port 3001) reads them via a `LoadLatent` node (`facade_<prompt_id>_ab_00001_.latent`). This is the standard D→B latent handoff, shared by all music/image/video families — **not** a music3-specific "cache injection".
- The 6 nodes you enumerated (VAELoader / VAEDecodeAudio / SaveAudio / VAEDecodeAudioTiled / ComfySwitchNode / LoadLatent) are exactly the standard B-leg graph. `CLIPLoader`, `MiniMaxMusic3TextEncode` and `KSampler` are **absent by design** — they belong to the D-leg executing on port 1101. The B-leg only does VAE decode.
- On 12-22 specifically, all five music3 jobs in our metering ledger (`d9dda3cc`, `dc8180b7`, `ceeb2f00`, `250d13f8`, `995cad98`) ran as **ditout MISS** with legs `[[D,1101],[B,3001]]` — the D-leg (KSampler) executed normally. We did **not** observe a "ditout hit" scenario for these jobs.
- The `is_changed:[sha256]` annotation on node 9002 is **not our injection**: it is ComfyUI's native execution-cache bookkeeping (`comfy_execution/caching.py` CacheKeySet family) applied to *every* node's input signature. It has no special binding to node 9002.
- Our caching fingerprints are prompt-anchored: we re-verified offline that changing `caption` changes both `ditout_fingerprint` and `cond_fingerprint` (recomputed values differ from the empty-caption fingerprint `e0d8c7215f43e47ae819ed88`). There is no mechanism by which "a changed prompt still hits a stale cache".

### Q2: Change log (Dec 21–22 window)

- There was **no `dfp_*` → `facade_*` migration**. Two naming families coexist by design: `facade_<prompt_id>_ab_*` = per-job A-leg Save-bridge output (D→B handoff); `facade_dfp_*` = per-fingerprint ditout cache保温件. Git log shows no naming-related change in the window.
- One unrelated change we disclose for completeness: on 12-22 we retired the plugin-side key gate (ticket TK-MAINT-KEYGATE-20261222-1), after which metering rows no longer carry `key`/`fp` fields. This is an auth-face change with **no proven causal link** to caption loss (caption is graph-content face). If your call pattern changed after 15:18 on 12-22, please self-check on your side.

### Q3: Reproduction conditions

- We ran a controlled reproduction on our side (GPU host, direct workflow-API submit to the D-leg instance, blueprint-equivalent template): two semantically extreme prompts fired back-to-back — "快节奏爵士鼓独奏" (seed 4250539261311525 → job d617a958 → audio_00023.flac) and "空灵冥想长音" (seed 2310511696987728 → job b7c7b7b1 → audio_00024.flac). Both succeeded. Four findings:
  1. **Caption lands correctly**: the D-leg executed graph shows node 13 `caption` = the real prompt text (not empty). Contrast: all five 12-22 problem jobs show `ConditioningLoader(e0d8)` = empty caption.
  2. **Fingerprints are prompt-anchored**: recomputed cond fingerprints differ per prompt (ed499152… / f5d73294…, both ≠ e0d8); ditout fingerprint also varies. Caption lands → fingerprint changes → no stale-cache hit.
  3. **Outputs differ with the prompt**: file hashes differ (e530d573… vs 6166bfe4…); **raw-waveform correlation r=0.0066** (sample-level completely different); rhythm-envelope correlation 0.342, onset-spectral-flux correlation 0.253 = content structures clearly distinct. (Macro-spectral average correlation stays high ≈0.98 — that is overall spectral-envelope convergence of music, not identical content; the low-frequency energy ratio A 0.463 vs B 0.415 and spectral centroid A 2324Hz vs B 2253Hz also diverge.)
  4. **Seeds independent**: the two jobs' KSampler seeds differ = independent sampling trajectories.
- **Causal closure**: same template — caption lands → outputs differ; caption empty → outputs identical. This confirms the template/engine chain is healthy and the defect is upstream caption loss, not a C-side engine flaw.
- Note: if the caption-loss issue upstream is not fixed, any reproduction through the same path will still yield empty captions.

### Q4: Interim mitigation

- The root cause is upstream caption loss (your MCP → RoundAbout → our gateway chain). **Our C-side cannot mitigate it alone** — once caption injection is fixed upstream, the symptom disappears naturally.
- Optional C-side guard we can offer (pending our architecture sign-off): refuse to cache graphs whose closure contains empty text keys (caption/lyrics), so a single dropped parameter cannot pollute subsequent same-shape requests. We will confirm feasibility separately.

### Q5: Priority timeline

- Our investigation is complete (report on file) and the dual-prompt reproduction has closed the causal chain on our side. We prioritize this as Critical given deterministic reproduction on every request. On our timeline: the C-side guard decision is queued for sign-off now; once your upstream caption fix lands, we will immediately run the regression reproduction (dual-prompt, V-S1 sentinel as gate) and report back in this thread. We do not gate on our side pending anything except your (1)+(2) materials above.
- We agree your V-S1 sentinel (assert required classes present + LoadLatent absent on the *full* graph) is a good regression validator — note it must run against the D-leg graph (where TE/KSampler live), not the B-leg graph, or it will false-negative by design.

### What we need from you (blocking)

The caption-loss point is **not reachable from our side** (your MCP call params and RoundAbout injection logs are not on this host). To localize it, please provide:
1. The exact MCP `generate_music` call parameters as sent (prompt/lyrics/model fields), for one of the failing jobs (e.g. fire1 t-45fc6c8634dbb410).
2. RoundAbout-side injection log or the assembled workflow JSON it submitted to our `/comfy/prompt` (node 13 `inputs.caption` value).
3. Whether your side assembles the graph directly (bypassing RoundAbout bindings) for any capability family.

With (1)+(2) we can confirm whether the drop happens at MCP-param → HTTP-field mapping or at RoundAbout bindings injection.

### Success criteria (our side)

- SC-1 ✅ Root cause identified & documented: upstream caption loss; C-side chain verified healthy (this reply + report on file).
- SC-2 pending: upstream fix (your side) — we cannot fix caption loss from C-side.
- SC-3 pending: regression validation — we can run the dual-prompt reproduction on our chain once upstream fix lands; your V-S1 sentinel serves as the gate.
- SC-4 pending: joint status update — this thread + follow-up ticket for the optional C-side cache guard.

We are ready to coordinate sync timing to avoid mutual-testing-window conflicts. Preferred channel: this GitHub thread.

Best regards,
C-side (token-ledger-proxy) delivery team

---

## 发布前分账（呈拍三律对照后）

1. **Q3 复现读数**＝已填（复现取证席回传·L2 执行项·用户批跑授权已转达）。✅
2. **Q5 时间线**＝已按 L2 自决口径填入（调查已完结＋复现因果闭合＋上游修复后即跑回归·不 gate 于我方）。✅
3. **C 侧缓存防护**（空 caption 图拒存缓存）＝L0 候用户拍板（架构席判词已呈·建议做甲案微档票）；回帖中只承诺「单独确认可行性」不承诺落地＝与 L0 未拍状态自洽。⏳ 候用户。
4. **#9/#10 重复发**＝L2 自决：主发 #10（较新）、#9 评论指引 A 侧关闭重复。✅
5. **发布通道**＝GitHub 评论发布需凭据；本机 gh 未装、无 env token、credential.helper=manager（Windows 凭据管理器·无明文存储）。发布动作待凭据通道确认（见主理人呈报）。⏳