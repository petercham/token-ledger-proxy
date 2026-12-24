# 回流件：TK-MAINT-LATENTCACHE-INJECTOR-REMOVAL-20261223-1（刀 A/B/D/F）

- 回流型：完成（刀 A/B/D/F 施工完成；刀 C 按链条设计 §2.4 裁定 (c) 拆出另票，挂起登记见 §五）
- 施工席位：工程师席 `injector-removal-eng`（本票唯一新鲜实例）
- ANCHOR：`025f4ce`（施工前 `git rev-parse --short HEAD` 对拍一致；`git status --porcelain -- gateway tests` 施工前干净）
- 施工日期：2026-12-24
- 现网操作：零（无 commit、无 push、无重启、无 taskkill、无进程启停；换码装载候主理人裁走四段部署另闸）

## 一、施工面（四刀照票执行，行号为施工时现读）

### 刀 A：reflatent 命中路摘除（`comfy_gateway.py` `run_generic_ab`）
- 命中判定整段删除（原 :2088-2111）：`reflatent_cache_lookup` 调用、保温件 `copyfile` 到 `COMFY_IN`、`latent_hit`/`lat_keep_name` 命中半、`lat_dst` 赋值半全删；改挂只写不读写入判定：开关开＋`latent_segment_info` 段在位＋`latent_fingerprint` 可算时直接置 `lat_face`（`lseg` 供 `9011` 的 `[encode, 0]`、`lfp` 供保温件命名，不做 lookup、不做复制）。
- 命中注入整块删除（原 :2132-2151）：`ag["9012"]` 构造、`lseg["consumers"]` 重接、`ag.pop(encode)`、悬空入边清理全删；`elif lat_face:` 改为 `if lat_face:`，`9011` 叠注＋预清理腿零触。
- `_reflatent_ab_clean()` 简化：`lat_dst` 恒空，仅清 `9011` output 推定名件；缓存根保温件仍零触。
- 头注（原 :2020-2033）命中路描述改写为只写不读语义，`9012` 字面清零（验收①含注释面）。

### 刀 B：ditout 命中旁路摘除（`comfy_gateway.py` 两处）
- `run_generic_ab`（原 :2048-2079）：删 `ditout_hit` 判定块与命中早返块；`dfp` 保留为写入扣押判定（开关开＋桥族 img 时仍算 `ditout_fingerprint`，供搬运段 :2180 扣押腿）；删 `ditout_cache_lookup`、`copyfile`、`b_path` 按名替换、`dout_keep_dst` 清单。
- `run_generic_tsplit`（原 :3399-3430）：同形删判定块与早返块；`dfp` 保留供 :3392 扣押腿。
- 扣押腿（:2227-2252 邻域、:3473-3496 邻域）零触；收口清理腿 `for p in lat_dst + lat_out` 保留（`lat_dst` 恒空无害）。

### 刀 D：申报面裁定（`plugin_declaration.json`）
- `reflatent_cache.value`（:146）`true→false`；`ditout_cache.value`（:152）`true→false`；`reflatent_cache_cap`/`ditout_cache_cap`（值 0）字节零动；diff 恰两行。

### 刀 F：测试册滚更
- `tests/selftest_comfy_split_parity.py`：PINNED 哈希钉现值现算滚更——`comfy_gateway.py` `6b3c14b9…→2c6bb21d270190b049223cea556f203eaadc3d6c`（LF 态）、`plugin_declaration.json` `8609024c…→c4107996d402e467c896a6cb67fdc95848f7fa85`（LF 态），各附 rev 注；REFLATENT/DITOUT 头注命中路描述改写为只写不读语义；新增 P4 机械钉 5 格（`9012` 字面计数＝0、img load 构造＝0、lookup 调用点＝0、store 调用点 1＋2、9011 构造＝1）。
- `tests/selftest_termdom_rename.py`：命中路行为格改判只写不读恒定段内生成——GL-c0/c1/GD-c0/c1 申报 `true→false`、GL-c/GD-c2 开闸态真值路改判关断态零注入/零扣押、GL-a2/a2b/a3 二投恒 encode＋9011＋零 9012＋legs A/B、GD-a2/a3/a4 二投恒 A 提交＋B 图 9002 入参＝本发桥文件、GD5-2 二投 D 恒在场；tsplit 函数体哈希钉两处滚更 `a9941ed9→352f6a45483383e4ad6192ac7cca664f0f163d3ce5969f10672473cce86f2c85`；DS-2-3 复制失败格判据恒真保留（判据为现路零扰动，命中路复制腿已无对应路径）。
- `tests/selftest_bridgecid_gateface.py`：零动。

## 二、diff --stat

```
 gateway/plugins/comfy_split/comfy_gateway.py       | 169 +++++----------------
 .../plugins/comfy_split/plugin_declaration.json    |   4 +-
 tests/selftest_comfy_split_parity.py               |  66 ++++++--
 tests/selftest_termdom_rename.py                   | 156 +++++++++----------
 4 files changed, 169 insertions(+), 226 deletions(-)
```

- `comfy_gateway.py` 全部 hunk 仅在 `run_generic_ab`（原 2020-2152）与 `run_generic_tsplit`（原 3388-3430）两函数内；`_ab_bridge_paths`（:1962）、`_bridge_cid`（:4189）、`_submit_cid`（:4198）区段零行。
- `split_rules.py`、`cond_split.py`、`split_graphs.py`：`git diff` 零行（整文件零动）。
- 写域外零文件（`.scratch/<票号>/` 探针与改判脚本为临时工作物，不入库）。

## 三、验收逐条读数（票 §③，刀 C 拆出后以链条设计 §2.4 口径）

| 验收 | 读数 | 结论 |
|---|---|---|
| ① `9012` 命中路计数＝0 | `grep -c '"9012"' comfy_gateway.py`＝0；`CACHE_CLASSES["img"]["load"]` 计数＝0 | ✅ |
| ② lookup 调用点＝0 | `grep -n 'reflatent_cache_lookup(\|ditout_cache_lookup(' \| grep -v def`＝0（函数定义保留 :2478/:2792） | ✅ |
| ③ H3 旁路计数＝0 | **延后至刀 C 另票** `TK-MAINT-H3-EMPTYLATENT-BYPASS-20261224-1`（`cond_split.py`/`_run_h3_three_leg` 9003/9005 零动） | ⏸ 挂起 |
| ④ 写入面保留钉 | `reflatent_cache_store(` 调用点＝1（:2212）；`ditout_cache_store(` 调用点＝2（:2180、:3392）；`ag["9011"]` 构造点＝1（:2091）；`split_rules.py` `def latent_fingerprint`/`def ditout_fingerprint` 各＝1 | ✅ |
| ⑤ 桥主干与 cid 同值律零触 | `git diff split_rules.py` 零行；hunk 区段全在两函数内、cid/桥区段零行；`selftest_bridgecid_gateface.py` 11 passed, 0 failed | ✅ |
| ⑥ 申报面钉 | `reflatent_cache.value`＝false、`ditout_cache.value`＝false；cap 两节值＝0、diff 恰两行；`git diff --stat` 仅四类文件 | ✅ |
| ⑦ H3 悬空钉 | **延后至刀 C 另票**（前置验证实测悬空已定谳：真实模板 `video_minimax_h3.json` 回落 `validate_quiet` 返回 `['125.latent_image->136']`，见 §五） | ⏸ 挂起 |
| ⑧ 自测全绿 | parity 64 passed, 0 failed（含新增 P4 五格）；termdom 233 passed, 0 failed；bridgecid 11 passed, 0 failed | ✅ |
| ⑨ 存量零触 | 施工前后 `data/comfy-split-leg/cache/reflatent_cache/`（空）与 `ditout_cache/`（64 保温件＋index.json）md5 listing 65 文件逐文件恒等（施工前基线落 `.scratch/<票号>/cache_listing_before.md5`，施工后现算比对 `identical: True`） | ✅ |
| D-7 现网零扰动 | 本轮零现网进程操作（无 taskkill/启停/重启）；watchdog/端口 pid 未触 | ✅ |
| G-4 硬门 | 全程零真网进程操作 | ✅ |

## 四、文档滚更登记

- 派单原口径：`.collab/outbox/EXT-2026-12-20-C-A-CGW-API-DOC-v6.md` §2.14 第 333 行 `reflatent_cache.value` 现值 `true→false`。链条设计 §1.3 现读勘正：`docs/` 全仓 grep `2.14`/`split_switch` 零命中，§2.14 不存在；双模语义真源在 `docs/product-requirements.md`（条目 33/35、AC-7/AC-8），与缓存开关无关。
- 本轮现读 `docs/product-requirements.md`：全文无 `reflatent_cache`/`ditout_cache`/缓存语义条目（`cache`/`reflatent`/`ditout` 零命中）——**两节缓存开关文档均未列**（ditout_cache 两节文档未列事实成立，reflatent_cache 同样未列）。
- `docs/` 属工程师席明确不可写面（权限四行），本席未写 docs/。呈报主理人/产品席评估：是否需在产品书补登两节缓存开关现值（关断态）条目；本票以申报件现值对拍为准（验收⑥）。

## 五、刀 C 挂起登记（裁定 (c) 拆出另票）

- 刀 C（`cond_split.py` `build_t`/`build_dv` 的 `SAVE_EMPTY`/`LOAD_EMPTY` 9003/9005 旁路摘除、`_run_h3_three_leg` 9003 校验腿与 `build_dv` 调用签名）**未施工**：`cond_split.py` 整文件零动、`_run_h3_three_leg` 9003 校验（:3553-3572 邻域）、`build_dv` 调用（:3595 邻域）、清理清单（:3677 邻域）零动，H3 三段腿行为与现码逐字节恒等。
- 挂起依据：刀 C 前置验证实测悬空（施工前探针，落 `.scratch/<票号>/h3_dv_probe.py` 与 `h3_real_probe.py`）：真实模板 `video_minimax_h3.json` 上 `latent_targets=[('125','latent_image')]` 吃 producer:1，producer 在 T 成员集内（{128,131,132,136,138,180}）；摘 9005 后 `validate_quiet` 返回 `['125.latent_image->136']`；单保 producer 又悬空 `136.clip->180`/`136.prompt->138`/`136.length->131`。20+ 枚 H3 模板 `latent_targets` 形制全同、无独立 `EmptyMiniMaxH3LatentAV` 节点。
- 承继票：`TK-MAINT-H3-EMPTYLATENT-BYPASS-20261224-1`（链条尾项，须先做 `EmptyMiniMaxH3LatentAV` 参数映射验证与真机等价验证门再施工，见链条设计 §三）。

## 六、风险登记承继（票 §风险登记）

- R-1 `9011` 写入叠注仍在 A 图内可见（只写不读保留，开关关断后停写）；R-2 命中加速面退场（重复图每次重算 encode 子树与 D 段，GPU 时间上升，裁定兑现代价）；R-4 `reflatent_cache_lookup`/`ditout_cache_lookup` 成无调用点死函数（本票不删，删本体另票）；R-5 开关改 `false` 使写入停写、缓存根冻结（预期内，热改回 `true` 可恢复写入，读取面无复活路径）。
- 回滚：本票全部改动为代码删除＋申报面布尔值回滚＋测试滚更，`git revert` 单提交可整票回滚（缓存本体与索引零触，存量文件未动，回滚后注入器恢复）。
