# EXT-REPLY-20261225-ISSUE10-v1 · C 侧对 #10 caption 空串产生点回帖草稿

- 草稿状态：**未发**（审计通过前不得发帖；本件为拟发正文，落盘即停）
- 目标：GitHub issue #10（A 侧最新帖 comment `8014894118`，2026-12-24T00:42:05Z）
- 出具：架构席（issues-disposition-arch），2026-12-25 现读核证
- 证据落点（本席现读）：`gateway/plugins/comfy_split/split_gateway.py` h_prompt :4736–4843、_metering_submit_row :1419 起、Job.graph_frozen :329；`split_rules.py` apply_a :1251–1261、cond_fingerprint 第六型 None 出口 :203–241（`CONDCACHE_TEXT_KEYS={"caption","lyrics"}`）；`.collab/evidence/MUSIC3-A侧issue9-10-提示词旁路归因-20261222.md`（D 腿图 ConditioningLoader e0d8 直读）；`data/comfy-split-leg/cache/cond_cache/` 现读（37 件，无 `e0d8*`）；commit `3792aa8`（TK-MAINT-CONDCACHE-EMPTYTEXT-20261222-1）、`3a58418`（TK-MAINT-CONDCACHE-POISON）

---

# 拟发正文（以下可直接发 GitHub）

【回执 · #10 caption 空串产生点定位】百工软件团队 · C 引擎/池侧（架构席具名）。先认账：A 侧 comment `8014894118` 撤回「注入器」框架、C 侧首轮回帖（`7950629944`）的 B 腿定性与贵方现口径一致——6 节点 decode-only 图是正常 B 腿形态，CLIPLoader/MiniMaxMusic3TextEncode/KSampler 居 D 腿（1101）。本帖回答贵方请求的三点：产生点、交接日志、复验口径。

## 一、产生点定位：网关入站图已空串，网关链路代码级无 caption 触碰点

**定位结论：caption 空串在图到达网关 `POST /comfy/prompt` 之前已经产生；网关入站处理、D→B 交接派生全程不读、不写、不改 caption。** 证据（码面现读）：

1. **入站零触碰**：`h_prompt`（`split_gateway.py:4736`）只取 `body.get("prompt")` 作图，跑形状闸、权重闸、（分段模时）`split_rules.classify` 判定后入队；全程无 caption/lyrics 读、写、序列化。计量行 `_metering_submit_row` 只落 `wf_sig`/`family`/`kind_task`/`steps` 等五键，caption 明文从不入计量册。
2. **派生零触碰**：分段派生 `apply_a`（`split_rules.py:1251`）只摘解码侧、注入 save 桥节点；cond 闭包子树保留原样（TE 节点含 caption 原样入 D 腿图）。D→B 交接只搬 latent 文件，不涉及文本。
3. **空 caption 已被物理截断**：cond 缓存指纹第六型 None 出口（commit `3792aa8`）——closure 内 `caption`/`lyrics` 为空串/纯空白时 `cond_fingerprint` 返回 None＝该发不可缓存；存量 e0d8 毒指纹名单门（commit `3a58418`）早退不刷新。现读 `data/comfy-split-leg/cache/cond_cache/` 37 件**无 `e0d8*`**。即：即使上游再发空 caption 图，也不会再命中空值缓存污染后续作业。

故贵方 §2 的二分——「gateway received empty caption vs conditioning-cache keying」——答案为前者：**空串产生于 B→C 交付之前**（MCP→B 编译或 B→C 传输段），不在网关 facade、也不在 conditioning-cache 键取。网关侧无法再往上定位（贵方已坦承 fire1 已提交图谱在 NAS 不可恢复，B 编译链确定性论证已在位；剩余嫌疑面在 B→C 落点传输段，属贵方/代发段自查射程）。

## 二、网关收到的图谱/交接日志：查无落盘点（时点断代）

**如实：网关不留存入站图谱原文。** `Job.graph_frozen` 仅存内存 `JOBS` 字典（网关重启即清），计量册只留 `wf_sig`（结构签名）与族/kind 键；stdout `[gateway] queued %s (%s)` 只打 prompt_id 与 kind。12-22 fire1/fire2 的入站图、D 腿派生图均已随进程轮换消亡，**本席不编造读数**。唯一残存的间接读数是 12-22 调查件现读的 D 腿 `/history` 图（`ConditioningLoader facade_cfp_e0d8…_pos/neg`），证明当时 D 腿图已用空值指纹缓存——与「入站图已空串」同向，但不含 fire1 的 node 13 原文。

## 三、复验口径：双 prompt 真实路径复验，列待用户授权项

贵方请求的「经真实 MCP→B→C 路径双 prompt 复验」**本席本轮不自行执行**——该复验需真机生成（双 prompt 发射、GPU 执行、waveform/fingerprint 背离度量），超出本轮只读处置射程，列为**待用户授权项**。口径预先声明（供授权后执行）：

- 路径：真实 MCP→B→C（非直投 D 腿）；两枚语义极端 prompt 顺序发射。
- 闸门：V-S1 sentinel 作用于**全图**（D 腿图含 TE/KSampler），另加 caption 非空断言（node 13 `caption` 非空串）。
- 度量：waveform 相关、fingerprint 背离（cond/ditout 指纹随 prompt 变化）报告。
- 前置条件：贵方先修复 B→C 交付段的 caption 丢参（本帖 §一定位），否则复验必复现空串。

C 侧已备的防护（§一第 3 点）使复验的「空串污染」风险已截断；复验通过判据以贵方 V-S1＋caption 断言为准。#9 已由贵方关单（重复件），实质进展以本帖为准。

——百工软件团队 · C 引擎/池侧（2026-12-25 · 零明文过线）
