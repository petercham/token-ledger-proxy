# INTK-0082-ENVREDS 直修回执 v1（审计直修双轨档·取证验收制）

- 席位＝engineer（engineer-envreds）·回流四型＝**完成**
- 输入件＝.collab/ledger/intk-20261214-envreds-input.md（reg_no=INTK-0082·sha256 67c82d51…）
- 租约＝leases.jsonl 尾笔 ticket INTK-0082-ENVREDS hash e597c9d4c8bafe8c…（seat engineer·path_globs ["tests/**"]）
- 根因回执＝.collab/returns/qa/QA-RET-20261214-ENVREDS-ROOTCAUSE-v1.md（三读齐后动笔）
- 起笔锚＝HEAD bd907b4c5ab867c3fa1ead4637fb8c9bb0b2747c（工作树干净起笔）
- 完工 commit＝**cca62b7d70347dcc00f5da458fcce669b4f3e2c7**（subject 首行 `[INTK-0082-ENVREDS]` 无@·Refs 带 reg_no/sha＋DEC-HOST-20261214-ENVREDS＋lease e597c9d4）
- 未 push（主理冻结在册·候主理落仓）

## 回执口径新增项：两环境解释器＋psutil 在场性读数

| 环境 | `python -V` | psutil 在场性 |
|---|---|---|
| A＝仓根 .venv | Python 3.11.5 | `psutil 7.2.2`（在岗） |
| B＝本机默认 python | Python 3.13.14 | `ModuleNotFoundError: No module named 'psutil'`（缺位） |

## 验收面·两环境对照（涉事两册）

| 册 | 环境 A（psutil 在岗） | 环境 B（psutil 缺位） |
|---|---|---|
| tests/selftest_monitor.py | **81/81 PASS** exit 0 | **81/81 PASS** exit 0 |
| tests/selftest_observability_container.py | **21 passed, 0 failed** exit 0 | **21 passed, 0 failed** exit 0 |

修前基线对照（QA 回执在册）＝A 面 79/81＋19/21 确定性红 ⇒ 本修后 A/B 两向全绿＝两向机械不变达成。

## 补跑不回退（默认 py＝环境 B 跑）

| 册 | 读数 | exit |
|---|---|---|
| selftest_proxy.py | 94/94 PASS | 0 |
| selftest_gateway_status.py | 18/18 PASS | 0 |
| selftest_meter_exit.py | GREEN: G1-G6 全绿 | 0 |
| selftest_registry.py | 6/6 PASS | 0 |
| selftest_plugin_registry.py | 24 passed, 0 failed | 0 |
| selftest_env_profile.py | 17 passed, 0 failed | 0 |
| selftest_keys_pull.py | 11 passed, 0 failed | 0 |
| selftest_seq_leg.py | 8 checks, 8 green, 0 red | 0（见下方现场登记） |
| selftest_bzone_hooks.py | 7 checks, 7 green, 0 red | 0 |
| selftest_watch_guard_contract.py | 22 passed, 0 failed | 0 |
| selftest_daily_report.py | 15/15 PASS | 0 |

【现场如实登记】selftest_seq_leg.py 首跑 exit=1：册内收尾自清 `.scratch/TK-UNIGW-SEQLEG-20261213-1/guard` 触发沙箱 safe-delete 拦截（WinError 5＋SAFE_DELETE_BULK_CONFIRM_REQUIRED），全部断言行 PASS、无 FAILED 行；复跑（scratch 已在位不再自清）exit=0＝8/8 全绿。读数差＝沙箱策略面，与码面/夹具零相关；未重试删除（用户拒绝＝尊重·该 scratch 残目录在册候处置）。另：补跑清单里「watch_guard」实名册＝selftest_watch_guard_contract.py（tests/ 面仅此一枚）。

## 写集自证

- `git show --stat cca62b7`＝恰两枚 tests：
  ```
  tests/selftest_monitor.py                 | 10 ++++++++++
  tests/selftest_observability_container.py | 10 +++++++++-
  2 files changed, 19 insertions(+), 1 deletion(-)
  ```
- monitor/ gateway/ 码面零触（git show --stat 直证＝写集闭集 exact＝租约 path_globs ["tests/**"] 面内两枚）。
- G 仓根受版本文件＝**10**（沿先例口径＝非点文件面值·同 HOOK1 回执 G6 读数）。

## CHANGELOG 零差分空触登记（沿先例）

CHANGELOG.md 不在租约 path_globs 面（tests/**）＝本席无权写＝零触如实登记，候主理收口时随收口笔登记（沿 GS4NAME/HOOK 等先例同制）。

## 修向落点（QA E2 已验证修向·只执行）

两处键集差测量前各插入一拍弃样暖机 `_sample()`＋`_prev_at` 后退 1 秒钉（dt>0 确定性），使 disk 两拍产物在键集差两侧对称出现：

1. **tests/selftest_monitor.py :1498-1527 段**（S-7 gate_at 键集差＋no-push 回环）：
   - keysA 测量前插弃样暖机拍＋`_prev_at` 退钉 1 秒；
   - keysB（push_gate 后）拍前再退钉 1 秒；
   - no-push 枚（snapN）拍前同钉（与 keysA 同 dt>0 现势＝`set(snapN)==keysA` 两向对称）。
2. **tests/selftest_observability_container.py sample_json 夹具**（T5 四连拍共用读面）：
   - 被测拍前插弃样暖机拍＋`_prev_at` 退钉 1 秒＝k1−k0／snap2==k1／snap3==k0 三断言在四连拍间 disk 恒现（在岗）或恒不现（缺位）＝机械不变。

弃样拍产物弃用不入任何断言面；暖机面只触 Sampler 私有 prev 字段（_prev_disk/_prev_at 经皮尔拍自然种＋prev_at 退钉），不触 monitor_ext 码面一行。

## 夹具 diff 摘录

```diff
--- a/tests/selftest_monitor.py
+++ b/tests/selftest_monitor.py
@@ -1497,12 +1497,21 @@
     with m._GATE_LOCK:
         m._GATE_STATE = None
+    # INTK-0082：disk 键＝_sample() 两拍状态机第二拍产物（首拍只种 prev 族不出键，
+    # 次拍 dt>0 才出速率键＝契约合法行为·生产态 SAMPLER 常跑 disk 恒在）。…
+    m.SAMPLER._gpu_at = time.time()
+    m.SAMPLER._sample()                                    # 弃样暖机拍（种 prev 族）
+    m.SAMPLER._prev_at = (m.SAMPLER._prev_at or 0.0) - 1.0  # dt>0 确定性钉
     m.SAMPLER._gpu_at = time.time()
     m.SAMPLER._sample()
     keysA = set(m.SAMPLER.snapshot().keys())
     m.push_gate({…})
     m.SAMPLER._gpu_at = time.time()
+    m.SAMPLER._prev_at = (m.SAMPLER._prev_at or 0.0) - 1.0
     m.SAMPLER._sample()
@@ -1517,6 +1526,7 @@
     m.SAMPLER._gpu_at = time.time()
+    m.SAMPLER._prev_at = (m.SAMPLER._prev_at or 0.0) - 1.0  # INTK-0082：同拍 dt>0 钉
     m.SAMPLER._sample()

--- a/tests/selftest_observability_container.py
+++ b/tests/selftest_observability_container.py
@@ def sample_json(m):
     with m._GATE_LOCK:
         m._GATE_STATE = None              # gate never pushed
+    m.SAMPLER._sample()                   # 弃样暖机拍（种 prev 族·产物弃用）
+    m.SAMPLER._prev_at = (m.SAMPLER._prev_at or 0.0) - 1.0  # dt>0 确定性钉
     m.SAMPLER._sample()
     body, _ctype = m.answer("/ext.json")
```
