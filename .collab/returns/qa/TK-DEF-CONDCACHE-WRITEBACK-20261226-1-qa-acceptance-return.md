# QA 验收回流 · TK-DEF-CONDCACHE-WRITEBACK-20261226-1

结论：通过可部署

- 验收签件：`.collab/audits/QA验收-TK-DEF-CONDCACHE-WRITEBACK-20261226-1-20261226.md`
- 验收席：condcache-writeback-qa（节点 4 独立验收·只验不改·零进程操作·零 git 写·零提交请求·零活体提交·明文 key 未碰）
- 判据权威源：票 §③-1～4（§③-5 真机判据本票不含，不判）。

## 逐项结论

| 判据 | 结论 | 独立证据 |
|---|---|---|
| §③-1 归因行可达 | 通过 | 写回四格独立复跑全绿；文案与票 §②-1/②-2 逐字对位 |
| §③-2 行为零漂移 | 通过 | diff 删除面仅 `except OSError:` 与 `pass`；拒存清理臂 / store 条件 / 禁动面锚点逐字零改 |
| §③-3 写域闭集 | 通过 | tracked diff 仅 3 文件 + 新增测试册；`split_rules.py` / config / 申报面零改 |
| §③-4 parity / termdom 全绿 | 通过 | parity 78/0、termdom 233/0、scalar_return 30/0（4 gated）；三钉独立现算互验一致 |
| 夹具卫生 | 通过 | GATEWAY_WORK 指系统 temp、零仓内落盘、零活体提交；copyfile 包装仅 CONDCACHE_ROOT 目标抛错 |

## 独立复跑读数（宿主解释器 `C:/Work/ComfyUI-cu130/python/python.exe`）

| 册 | 读数 | exit |
|---|---|---|
| `tests/selftest_condcache_writeback.py` | 14 checks, 14 green, 0 red | 0 |
| `tests/selftest_comfy_split_parity.py` | 78 passed, 0 failed | 0 |
| `tests/selftest_termdom_rename.py` | 233 passed, 0 failed | 0 |
| `tests/selftest_scalar_return.py` | 30 checks, 30 green, 0 red, 4 gated | 0 |

独立现算钉值：

- `git hash-object gateway/plugins/comfy_split/split_gateway.py` = `e35d4b81af0d027c8fd7dc9bfc2e6ce01d94455b`（parity 钉一致）
- termdom（复用 `.scratch/TK-DEF-CONDCACHE-WRITEBACK-20261226-1/compute_termdom_pins.py`，口径已现读册内 `_body` / `_body3` / cond-fork 提取逐字同形）：tsplit `_body` 与 `_body3` = `a9205bfb65d9fef7607478551083b963a10d48788b092cf7492a58ad02a782de`；cond-fork 区 = `b126d93fd53a86fc77af3075da1d947452ec4f6d3b50b8d63643587d710b2249`（册内钉一致）

验盘：票 6,547 B、调查报告 13,191 B、工程师回流 6,399 B，均与任务载荷一致。

必补：无。挂账：§③-5 真机判据属部署后验证席另票；部署 / 换件归主理人另裁。
