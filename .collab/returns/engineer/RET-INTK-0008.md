# RET-INTK-0008 · 完工回流件（回流四型之「完成」）

- 席位：工程师（engineer-6·一票一新鲜实例）· 日期 2026-12-11
- 票：`INTK-0008`（直修单·票体四字段零触碰）· 租约现读＝`.collab/ledger/leases.jsonl` 尾行（ts 2026-12-11T14:07:58Z，hash `95beeb428b56b4df…`，path_globs＝`["monitor/monitor.js","tests/**"]`，会签＝architect:INTK-0008-FG-REJ-IP-1）
- commit：`61c5fe1f3f79ec89d11ed73b1f8d6dc3e8f80bba`（前缀 `INTK-0008:`·只含两文件·不 push＝遵派工指令）
- 开端 HEAD：`dd2aac8`（merge: remote EXT receipt…）

## 一、写入清单（工作区 CRLF 面·字节数 前→后）

| 文件 | 字节 前→后 | sha256[:16]（后值·工作区面实算） |
|---|---|---|
| `monitor/monitor.js` | 64,088 → 64,211（+123） | `466155e7ed07a052` |
| `tests/selftest_monitor.py` | 88,766 → 90,061（+1,295） | `b0806ff578bb422a` |

另：本回流件＝`.collab/returns/engineer/RET-INTK-0008.md`（席位写域）；`.scratch/INTK-0008/` 临时工作物（补丁脚本一枚）完工已 `rm -rf` 清零。

## 二、改动 verbatim

**S-1 · monitor/monitor.js `renderRejects`（现读 :804-:806）**：

```js
        const method = r.method ? ` <span class="muted">${esc(r.method)}</span>` : "";
        const ip = r.ip ? ` <span class="muted">${esc(r.ip)}</span>` : "";   // INTK-0008: source ip rides alongside
        return `<tr><td>${esc(t)} <span class="muted">${who}</span>${route}${method}${ip}</td>` +
```

＝插一行 ip 小字模板（形制沿 :803-:804 route/method muted 小字先例）＋行时间单元格插位 `${method}` 后追加 `${ip}`。硬约束核验：行 `<td>` 列数零变（:807-:809 拒徽章＋七个 `\u2013` 数值格零触）；js 全文 `colspan="9"` 计数改前改后恒＝**5**（空态/错误态面零变）；`const ip = r.ip` 全文计数＝**1**；其余渲染路径（:712/:753/:755 台账面、renderRequests、renderGpus 等）零触（git diff 面＝仅上述 hunk，`+2 -1` 行）。

**S-2 · tests/selftest_monitor.py（插入位＝现读 :416 LEDGERALL rec 之后）追加一枚静态锁**（纯追加，既有锁面零触）：

```python
    # INTK-0008（直修·决策者 2026-12-11 22:03「加上」）：拒绝查看面行上增来源 ip 展示。
    # 静态锁＝renderRejects 内 ip muted 小字模板 verbatim＋行时间单元格内 ${ip} 插位在
    # ${method} 后＋拒行行结构完整（colspan=9 空态面计数零变）；既有锁面零触。
    _rej_ip_tpl = ('const ip = r.ip ? ` <span class="muted">${esc(r.ip)}</span>` : "";').encode("utf-8")
    _rej_row_ip = ('<tr><td>${esc(t)} <span class="muted">${who}</span>${route}${method}${ip}</td>').encode("utf-8")
    rec("reject rows carry the source ip as muted small text (INTK-0008): the ip template is "
        "verbatim in renderRejects and interpolated after ${method} inside the time cell; "
        "row structure stays intact (5 colspan=9 faces, one ip template only)",
        js is not None
        and _rej_ip_tpl in js[0]
        and _rej_row_ip in js[0]
        and js[0].count(b'colspan="9"') == 5
        and js[0].count(b'const ip = r.ip') == 1,
        …)
```

针＝js 全文字节（沿既有 `js = m.answer("/monitor.js")` :348 取全文先例）。四处 IDS 闭集（:118 DOM smoke harness 等）零触碰（复探 :118 行 `const IDS = [...]` 在场未变；:764/:988 harness 行在场未变）。

**S-3 · 写面/读面零触碰坐实**：`gateway/` 不在租约＝零触碰；commit `--name-only`＝仅 `monitor/monitor.js`＋`tests/selftest_monitor.py` 两枚。

## 三、自验读数（改前/改后三态）

| 项 | 改前基线 | 改后 |
|---|---|---|
| `python tests/selftest_monitor.py` | **80/80 PASS**（exit 0·红集空＝无 gate_at 红） | **81/81 PASS**（exit 0·新锁在场 +1，红集不恶化） |
| `python tests/selftest_proxy.py` | —（未跑改前·93 为既有基线在册） | **93/93 PASS**（exit 0·零触证） |

新锁原始行：`PASS  reject rows carry the source ip as muted small text (INTK-0008): … iptpl=True rowip=True colspan9=5 ipcount=1`。

## 四、编码探针（改前/改后）

- 改前：`monitor/monitor.js`＝noBOM＋CRLF；`tests/selftest_monitor.py`＝noBOM＋CRLF。
- 改后复探：两件均 **noBOM＋CRLF＋无孤立 LF**（monitor.js 64,211 / selftest 90,061 字节）。改法＝js 侧编辑器保形制、py 侧 python 字节级 CRLF 插入。

## 五、真机渲染读数（运行时面·直修档必交）

- `GET http://127.0.0.1:8080/monitor.js`（免 key 白名单路径）＝**200 · 64,211 字节**，服务面字节含新渲染串：`iptpl=True`（`const ip = r.ip ? \` <span class="muted">${esc(r.ip)}</span>\` : "";` 在场）＋`rowip=True`（`${route}${method}${ip}</td>` 在场）＝静态 js 按请求现读·在岗 8080 无需重启＝**刷新即生效坐实**。
- `GET /ledger-rejects?limit=2`（带 key）＝**200**：`{"ok": true, "day": "2026-12-11", "count": 2, "total": 4418, "rows": [ … "ip": "192.168.31.197" … ]}`＝读面含 ip 字段在岗坐实（每行 `ip` 键在场）。

## 六、git

- commit＝`61c5fe1f3f79ec89d11ed73b1f8d6dc3e8f80bba`（`61c5fe1`）·message 前缀 `INTK-0008:`·单提交两文件（`2 files changed, 20 insertions(+), 1 deletion(-)`）·不 push。
- 开端到完工 diff 面他笔照登：`CHANGELOG.md`／`.collab/decisions/DECISIONS.md` 工作区在途改动＝非本席物（CHANGELOG/MANIFEST 归主理代记＝裁决③成例），本席未触未提交。

## 七、遗留项

1. CHANGELOG/MANIFEST 代记＝归主理（本租约不含）。
2. 真机浏览器截屏级取证（浏览器渲染截图）不在本席授权面（urllib 回读已坐实下发面字节）；如需页面级截屏证据随 QA 验收票（task #3）补跑。
3. 无其他遗留：判据全绿、红集零恶化、临时工作物清零、越权零触发。

—— 工程师席 engineer-6 · 2026-12-11 · 完工回流（完成型·直修轨）
