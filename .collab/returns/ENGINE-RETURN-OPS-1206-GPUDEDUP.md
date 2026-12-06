# ENGINE-RETURN-OPS-1206-GPUDEDUP · 完工回流件（回流四型之「完成」）

- 席位：工程师（software-team-engineer-2）· 日期 2026-12-06
- 票：`OPS-1206-GPUDEDUP`（票 sha256 实算 `3a1e266e5acd46f39481e43db0d2dfb393c6adc6e041b991aa9ecc54abe85997`，前缀 `3a1e266e` 与派发登记一致；票体零触碰）
- 租约 hash：`b45e4d326b8baafa402e0b106fd989c1f6780fdf1614e44ff8b8ebf58623d7a2`（path_globs 内写盘，越界零发生、deny 零触发）
- commit：`d02349bdfc498a6a54ef2604ae48d02d8d28a5c2`（S-1 文案笔）＋ `90c6123b669b0be8e0551fdb5140eb0fd27dcd68`（S-2 登记笔）；信息均含票号；未 push＝推送归主理
- 开端 HEAD（本席施工起笔实测）：`5642d3c`；票 ANCHOR＝`5975445`，`git merge-base --is-ancestor 5975445 5642d3c` 通过；`5975445..5642d3c` 仅一笔＝票本体登记笔（`collab: OPS-1206-GPUDEDUP micro-maintenance ticket`），非本席施工面，如实登记。开端 `git status --porcelain`＝0 行。

## 一、改动 verbatim（前后行）

**S-1 · monitor/monitor.js :489 单行**（改动仅模板串尾删「 显存」＝一空格＋两汉字；模板结构、反引号、分号、缩进零扰动）：

```
改前：        parts.push(`${(g.mem_used_mib / 1024).toFixed(1)} / ${(g.mem_total_mib / 1024).toFixed(0)} GB 显存`);
改后：        parts.push(`${(g.mem_used_mib / 1024).toFixed(1)} / ${(g.mem_total_mib / 1024).toFixed(0)} GB`);
```

:490 `parts.push("显存利用率 " + fmt(g.mem_util) + "%");` 零触碰（diff 面仅 :489 一行邻域，`git diff --stat`＝monitor.js `1 insertion(+), 1 deletion(-)`）。

**S-2 · CHANGELOG.md＋MANIFEST.md 登记**：CHANGELOG 倒序置顶新增 `## monitor-label (2026-12-06) · OPS-1206-GPUDEDUP` 节（一句话摘要，不占 rev 号）；MANIFEST 第二节新增 `### 2.34 OPS-1206-GPUDEDUP：监视页显卡行显存量文案去重（2026-12-06 · 维护票·微档 · 不占 rev 号 · 网关代码零改动）` 同拍登记节。`GATEWAY_VERSION` 不 bump。

**S-3 条件面＝未启用（与票面预期一致）**：施工前活体复核 `grep -c "显存" tests/selftest_monitor.py`＝**0**、`grep -c "GB 显存"`＝0、`grep -c "mem_total_mib"`＝2（仅 :180/:251 fixture 键名）——零文案断言锁，未改测。tests/ diff＝0 坐实（③-5）。

## 二、写入清单（字节数＋sha256 前→后）

| 文件 | 字节 前→后 | sha256 前→后 |
|---|---|---|
| `monitor/monitor.js` | 53020 → 53013 | `56d18940…cee7ba9d` → `85d1f2d6991afca7e0fd8c14c8d220e2b409bf1c9e3dcd3b90187dd661f0ae5e` |
| `CHANGELOG.md` | 61703 → 62247 | `39dcfc23…d9329fa` → `705ed8ba2c01d9f76a9ecd984a27f4d7dae85d540de9c8d50e0e7ff8c143ee7f` |
| `MANIFEST.md` | 116781 → 117801 | `8de3e06c…27accccb` → `d375249d61ba01e7252ecf16a5ed467019538c9e56cb5b5b3dee7c9e4ac98ff5` |

## 三、五套测试原始读数（完工当轮实跑，退出码全 0）

| 命令 | 读数 | 退出码 |
|---|---|---|
| `python tests/selftest_monitor.py` | **67/67 PASS** | 0 |
| `python tests/selftest_proxy.py` | **46/46 PASS** | 0 |
| `python tests/selftest_gateway_status.py` | **18/18 PASS** | 0 |
| `python tests/selftest_registry.py` | **6/6 PASS** | 0 |
| `python tests/selftest_daily_report.py` | **15/15 PASS** | 0 |

（开端基线五套亦实跑＝67/46/18/6/15 同读数，改前后零增减＝S-3 未启用辅证。）

## 四、③ 七条验收读数（回执自测·命令原文＋读数）

1. 闭集核验：`git diff --name-only 5975445 | grep -vE '^(monitor/monitor\.js|CHANGELOG\.md|MANIFEST\.md|tests/selftest_monitor\.py|\.collab/tickets/OPS-1206-GPUDEDUP\.md)$' | wc -l` ＝ **0** ✓（diff 面四文件＝三施工件＋票本体登记笔 `5642d3c`＝主理登记笔归因照登，沿 MONFE 先例）
2. 靶面静态锁：`grep -c "GB 显存" monitor/monitor.js` ＝ **0** ✓；`grep -c "显存利用率" monitor/monitor.js` ＝ **1** ✓；`grep -c ' 显存`' monitor/monitor.js` ＝ **0** ✓（模板尾残留锁）
3. 主套全绿：`python tests/selftest_monitor.py` 末行 `67/67 PASS`，退出码 **0** ✓（总数不变＝S-3 未启用）
4. 四套回归全绿：proxy **46/46** / gateway_status **18/18** / registry **6/6** / daily_report **15/15**，退出码均 0 ✓
5. 后端与邻面零触碰：`git diff 5975445 -- gateway/ monitor/monitor_ext.py monitor/ext.js monitor/monitor.html monitor/monitor.css tests/ | wc -l` ＝ **0** ✓（tests/ 零 diff＝S-3 未启用坐实）
6. 编码守卫：`python -c "raw=open('monitor/monitor.js','rb').read(); assert not raw.startswith(b'\xef\xbb\xbf') and b'\r\n' in raw and b'\n' not in raw.replace(b'\r\n', b'')"` 退出码 **0** ✓（noBOM＋CRLF＋无混行尾；登记两件亦复核 CRLF 无混行尾、编码属性与基线一致——CHANGELOG BOM 保持、MANIFEST noBOM 保持）
7. 版本辅检：`grep -n 'GATEWAY_VERSION = "rev17k"' gateway/collector_proxy.py | wc -l` ＝ **1** ✓

## 五、链与自查

- 链衔接：单 pathspec add 紧邻 commit 两笔（monitor.js 一笔；CHANGELOG.md MANIFEST.md 一笔）；无 add -A、无 amend、无 --no-verify；commit message 挂票号；未 push。
- 完工后 `git status --porcelain`＝0 行。
- `.scratch/` 自查：本票临时工作物目录 `.scratch/OPS-1206-GPUDEDUP/` 已清零不存在；`.scratch/` 其余条目均为他票/主理既有物，零触碰。
- 异常与阻塞：零。全程无越界写、无 deny 触发、无测试红。

—— 工程师席 software-team-engineer-2 · OPS-1206-GPUDEDUP 完工回流 · 2026-12-06
