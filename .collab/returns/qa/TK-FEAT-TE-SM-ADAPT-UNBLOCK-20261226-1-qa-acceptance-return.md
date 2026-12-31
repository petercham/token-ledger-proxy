# 回流件：TK-FEAT-TE-SM-ADAPT-UNBLOCK-20261226-1（QA 独立验收）

- 回流类型：验收结论（只验不改；换件与 A-5 真机复跑另票）
- 验收席：QA te-sm-unblock-verify
- 日期：2026-12-26
- 验收结论件：`.collab/audits/QA验收-TE-SM-ADAPT去拦恢复正常分段-施工-20261226.md`
- 总判词：**通过可部署**
- 必补数：**0 枚**

## 独立复跑读数（宿主解释器 `C:/Work/ComfyUI-cu130/python/python.exe`）

| 册 | 结果 |
|---|---|
| `tests/selftest_te_sm_adapt_v2.py` | 35 checks, 35 green, 0 red（exit 0） |
| `tests/selftest_comfy_split_parity.py` | 78 passed, 0 failed（exit 0） |
| `tests/selftest_termdom_rename.py` | 233 passed, 0 failed（exit 0） |
| `tests/selftest_scalar_return.py` | 30 checks, 30 green, 0 red, 4 gated（exit 0） |
| `tests/selftest_pre_submit_calibration.py` | 51 passed, 0 failed（exit 0） |
| `tests/selftest_resident_admission.py` | 30 passed, 0 failed（exit 0） |
| `tests/selftest_media_profile.py` | 30 checks, 28 green, 2 red（exit 1）——A4a/A5b 经 HEAD 版 `split_rules.py` 只读复算逐字同红，证为基线红、本票零引入 |

## 钉面独立复算

- parity `split_gateway.py`（LF 归一 blob sha1）：`9a316627a614dfa6a7d3764dab5ac70d3c3560af` 与册内逐字一致；`split_rules.py` `2faab870e467fb7640ce69fb918af23250a43f66` 零滚。
- termdom G-D6 tsplit body sha256：`bb3347fe…` 逐字一致；cond-fork 区段 sha256：`de5f01db…` 逐字一致。

## 停手声明

未改代码、未提交请求、未重启/杀进程、未执行 `/free`、未做 git 写操作。验收临时工件已清理。单杀 8080 换件与 A-5 真机复跑不在本验收范围，须另票执行。
