# QA-ACCEPT-20261206-GPUDEDUP · OPS-1206-GPUDEDUP 完工独立验收（节点3→4·QA充分性签）

- 日期：2026-12-06 · 席位：QA（第二层独立验收·新眼复审）· 载体：租约段＋B5
- 对象：票 `OPS-1206-GPUDEDUP`（现读 sha256 `3a1e266e5acd46f39481e43db0d2dfb393c6adc6e041b991aa9ecc54abe85997`，与票面/回流/可验收签登记一致）· commit `d02349bdfc498a6a54ef2604ae48d02d8d28a5c2`（S-1 文案笔）＋ `90c6123b669b0be8e0551fdb5140eb0fd27dcd68`（S-2 登记笔）
- 上游回执：`.collab/returns/ENGINE-RETURN-OPS-1206-GPUDEDUP.md`（本席现读实算 sha256 `55407b9cb24e90cfe8e2e28714afb079287e18044809a1706bceaf4af21346f9`）
- 前件：QA可验收性签（对话回执·现读核对面见该轮：tests 零「显存」文案断言＋三锁可测性证实）
- 写面自证：本席仅新落本件（`.collab/audits/` 写域闭集）；代码域/tests/票面/回流面零触碰；验收全程 git 只读（show/diff/status/rev-parse）＋测试运行＋grep 现读。

## 验收结论（一句）

**通过·签**。五套测试本席亲跑全绿且与回流申报逐一对账一致；点名核读 d02349b diff＝仅 :489 一行删「 显存」、:490 显存利用率段零触；三锁现读 0/1/0 合期望；③-5 禁动面 diff＝0；编码守卫过。零红项。

## 一、五套亲跑读数 vs 回流申报（本席实跑，命令＝回流同款）

| 命令 | 本席读数 | 申报值 | 对账 | 退出码 |
|---|---|---|---|---|
| `python tests/selftest_monitor.py` | **67/67 PASS** | 67/67 | ✓ | 0 |
| `python tests/selftest_proxy.py` | **46/46 PASS** | 46/46 | ✓ | 0 |
| `python tests/selftest_gateway_status.py` | **18/18 PASS** | 18/18 | ✓ | 0 |
| `python tests/selftest_registry.py` | **6/6 PASS** | 6/6 | ✓ | 0 |
| `python tests/selftest_daily_report.py` | **15/15 PASS** | 15/15 | ✓ | 0 |

- 主套末行细节在场：`P-8 published snapshot rows isolated same-list=False row-content-drift=False`＝MONFE 遗产断言未被本票文案改触动（总数 67 不变＝S-3 未启用辅证 ✓）。
- 运行位点自证：`git status --porcelain monitor/ tests/ CHANGELOG.md MANIFEST.md`＝0 行（被测即已提交面）；`git rev-parse --short HEAD`＝`01c3e58`（含 d02349b＋90c6123 两笔施工链）。

## 二、点名核读 `git show d02349b -- monitor/monitor.js`

- diff 恰一增一删＝:489 模板串尾删「 显存」（一空格＋两汉字）：`GB 显存\`)` → `GB\`)`；反引号/分号/缩进/模板结构零扰动——与票 ②-3 改后行 verbatim 逐字相符 ✓
- :490 `parts.push("显存利用率 " + fmt(g.mem_util) + "%");` 居 diff 上下文行、零触 ✓（且为 ③-2 第二锁判点）
- `git show --name-only`：d02349b 仅触 `monitor/monitor.js`；90c6123 仅触 `CHANGELOG.md`＋`MANIFEST.md`——两笔均挂票号，写集＝声明闭集子集 ✓
- 改后文件现读：`monitor/monitor.js` 53,013 bytes、sha256 `85d1f2d6991afca7e0fd8c14c8d220e2b409bf1c9e3dcd3b90187dd661f0ae5e`＝回流§二申报值逐字相符（53020→53013＝删 7 字节＝「 显存」UTF-8 三字节×2＋1 空格 ✓ 字节账自洽）。

## 三、③ 七条复核读数（本席亲跑）

- **③-1 闭集核验**：`git diff --name-only 5975445`＝5 文件＝声明闭集四文件（monitor.js/CHANGELOG/MANIFEST/票本体）＋`.collab/returns/ENGINE-RETURN-OPS-1206-GPUDEDUP.md`。票面 verbatim 命令（白名单不含回流件）现读＝**1**；票面自带口径「若主理登记笔在场，逐枚归因照登沿 MONFE 先例」——该笔＝`01c3e58 collab: engineer return (completion)`（`git show --name-only 01c3e58` 归因坐实＝治理登记笔，非施工面越界）；且回流§四-1 自测读数 0 时点＝回流件未 commit 前，时序自洽。**判定：归因照登，不构成红项** ✓
- **③-2 靶面静态锁**：`grep -c "GB 显存"`＝**0**／`grep -c "显存利用率"`＝**1**／``grep -c ' 显存`'`＝**0**——三锁全合 ✓
- **③-3 主套全绿**：67/67 退出码 **0** ✓
- **③-4 四套回归全绿**：46/46、18/18、6/6、15/15，退出码均 0 ✓
- **③-5 后端与邻面零触碰**：`git diff 5975445 -- gateway/ monitor/monitor_ext.py monitor/ext.js monitor/monitor.html monitor/monitor.css tests/ | wc -l`＝**0** ✓（tests/ 零 diff＝S-3 未启用坐实）
- **③-6 编码守卫**：noBOM＋CRLF＋无混行尾断言退出码 **0** ✓
- **③-7 版本辅检**：`grep -n 'GATEWAY_VERSION = "rev17k"' | wc -l`＝**1**（未 bump）✓

## 四、S-3 条件面判定

回流§一-3 申报施工前活体 `grep -c "显存" tests/selftest_monitor.py`＝0 与本席可验收签轮现读（全 tests/ 目录 0 命中）一致；本票改后 tests/ diff＝0（③-5 内嵌）＝条件面未启用成立 ✓。

## 五、观察项（非红项）

1. ③-1 verbatim 读数 1 的归因如上——回流件 commit（01c3e58）晚于回流自测时点属正常链序；主理收口时如欲 ③-1 白名单含回流件，属登记面口径微调，不构成判据走样（沿 MONFE 先例处理即可）。
2. 回流申报 push 归主理：本席现读 `git status -sb`＝`## main...origin/main`（无 ahead）＝d02349b/90c6123/01c3e58 均已在远程链内。

## 哈希链

- 票 `3a1e266e5acd46f39481e43db0d2dfb393c6adc6e041b991aa9ecc54abe85997`
- ← 回流 `55407b9cb24e90cfe8e2e28714afb079287e18044809a1706bceaf4af21346f9`（本席现读实算）
- ← 本件 sha256：见落盘实算（随投递消息报值）

签字声明：**QA充分性签：OPS-1206-GPUDEDUP（commit d02349b＋90c6123）**——节点3→4 迁移闸本席面通过，零红项。
