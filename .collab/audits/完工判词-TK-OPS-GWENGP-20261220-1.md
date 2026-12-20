# 完工判词 — TK-OPS-GWENGP-20261220-1（QA 席独立验收·节点4）

- 验收轮＝2026-12-20（基座解释器 C:/ProgramData/Anaconda3/python.exe·HEAD `c4188da` 现读）
- 输入件哈希链现算＝票面 `24a5d5aabf3c45792e3553d7750e1357a4f93c03`（与回执申报恒等✓）／回执 `c06b62b9843164eb43e04a831b28d0d07a339d5b`／载荷三枚 blob 现算 `500930b7d8eff30c255598993b662753c3075cf2`(3050)／`2809045d353fb1695f7e59f8f8188caff022365f`(220)／`907668c9e43f03d2d640e16da1ae7e499bf5c39d`(877)＝与回执申报逐字节恒等✓
- 独立现跑现读 §F 四测项全数通过＋载荷面通过＝**通过·零退回**（瑕疵三条登记不阻断）

## F-1 三态钉 ✓（复跑 22/22 PASS·exit 0）

- 现跑 selftest_gateway_status.py＝22/22 PASS；断言源码直读非只看 PASS：三枚 F 格真实存在且形制对表——`upstream=http://127.0.0.1:9 → engine_port==9`（int＋显式排除 bool）／`upstream 缺位 → "engine_port" not in row`／`坏形 http://x → 键缺位`（rpartition 返整串→int ValueError→旗标假）。
- 先验红独立复现＝单文件 stash `gateway/collector_proxy.py`（钉册留载荷态）对 HEAD 码直跑＝20/22，唯二红恰＝F-1 在场格＋F-2 恰集格（got 七键无 engine_port）＝回执 §一 先验红读数坐实真先验非口头；pop 复原后 blob 复算 `500930b7` 恒等✓。

## F-2 超集律直证 ✓

- `git diff gateway/collector_proxy.py`＝恰 +12 行零删（--stat 现跑 12 insertions/0 deletions）；两个 hunk 只在行构造段（:1152-1161 语义注＋派生腿、:1175-1176 条件写入）＝envelope/`_gateway_identity`/`guard_services` 段零触（diff 全文 grep `guard_services|unified-status|domain|engine_backend` 零命中✓）。
- 缺位夹具＝七键恰集＝GS-2/GS-5 旧格现跑绿（夹具零 upstream＝按裁定①七键＝现值真断言非弱化）；upstream 在场夹具＝八键恰集含 engine_port＝F-2 新格现跑绿✓。

## F-3 envelope 零动 ✓

- GS-1 现跑绿＝`schema=="unified-status/v0"`＋`domain=="llm"`＋五字段恰集；GS-5 `engine` label 透传格绿零触；diff 零触 envelope 段（:1177+ return 字面量在 hunk 外，现码直读确认）✓。

## F-4 邻册复跑 ✓（两枚红＝环境层旧案独立复核坐实）

- selftest_consume_legs＝C8 钉滚值 `500930b7…/3050` 与本席独立 `git hash-object` 现算命中✓；复跑＝首跑 16/17（唯红 C4 幂等臂），随后载荷面五跑全 17/17 绿＋HEAD 基线两跑 17/17 绿（见瑕疵②）。
- selftest_meter_exit＝载荷面复跑＝g1-g6 全 PASS＋exit=1（stderr＝safe-delete 批量闸拒删 `.scratch/TK-METEREXIT-SYM-20261212-1/guard`）；stash 工作区后 HEAD 基线复跑＝同态＝g1-g6 全 PASS＋exit=1 同一闸同一目标＝归因坐实＝既存环境层旧案（该册自带清理腿触闸）非本票产物；stash pop 成功、三枚改动在场复验✓。
- selftest_proxy＝载荷面复跑 93/94，唯红 ③-7＝per-file 读数恰 `MANIFEST.md=False` 单面（我方三写面 True）；HEAD 基线态读数同红同面；直证坐实＝MANIFEST.md 工作区现读 CRLF=0/LF=1018（LF 单态 vs 钉面全 CRLF），本票 `git diff --name-only` 零触 MANIFEST＝环境层旧案归清洁/收口面非本票产物。T-GS live 格绿＝`/gateway/status` 现包 `ports[0]` 出 `engine_port`（夹具 upstream 18787 对表值）✓。

## 载荷面 ✓

- `git diff --name-only` 恰三枚＝collector_proxy.py＋selftest_gateway_status.py＋selftest_consume_legs.py＝零越界✓；租约白纸写域（gateway/**、tests/**）内。
- engine_port 派生腿 `int(str(cfg.get("upstream","")).rpartition(":")[2])` try/except ValueError＝与 :1139 vport 先例同款形制✓；白纸语义注（对表身份非连接入口）在码 :1152-1153✓；在场才写＝缺位不猜沿 rev17l✓；零新函数零新腿✓。

## 瑕疵清单（不阻断）

1. 回执 §五-6 申报 `.scratch/TK-OPS-GWENGP-20261220-1/` 九枚日志件＝本席现读该目录不存在（`.scratch/` 现列 39 项无此盒）＝先验红日志件未落位或已被清＝回执申报与现场不符一处＝笔误级如实登记；本判词先验红读数系本席独立复现所得（F-1 节），不依赖该日志件。
2. C4 幂等臂一次红（载荷面首跑）＝六跑载荷面 1/6＋HEAD 基线两跑全绿＝非稳定复现；C4 射程＝plugin_bootstrap/gate_registry 接线差分面＝与本票载荷 `_gateway_status_payload` 零交集（该函数不在 C4 消费链）＝定性＝时序抖型 flake（rev-HOTWIRE 差分幂等臂在册注先例）非本票产物＝候主理观察项登记。
3. consume_legs/meter_exit 两册清理腿触本机 safe-delete 批量闸（沙箱层拒删 `.scratch/*/guard`）＝环境层观察沿册＝非判据面。

## 判词

**通过（零退回）**＝§F 四测项独立现跑现读全绿＋先验红独立复现坐实＋载荷面恰三枚零越界＋两枚申报环境层红归因独立复核坐实。现效口径沿回执＝内核码面改动候主理换码窗装载即效。GATEWAY_VERSION 族针未滚＝票面零列该臂＝非缺陷＝是否入针归主理裁。

——QA 席（沈得严·独立验收·12-20）
