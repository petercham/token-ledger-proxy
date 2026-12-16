# TK-UNIGW-HOTWIRE-20261216-1 · 门级热接线（rev-HOTWIRE）

状态：**已闭账**（2026-12-16 20:47）

## 缘起

主理问「插件不能做成热插拔的吗」。裁定档＝①门级热接线（申报增/删/改免重启
≤巡检拍生效）；②运行时排空重启与模块热替换明确不采（在途任务＋半升级态）。
旧白纸 G-C3 乙（热挂归后续票）随本票兑现滚替。

## 载荷（gateway/plugin_bootstrap.py 单件，机制件零触碰）

1. **派生腿抽腿 `_derive_want`**＝旧 bootstrap_gates 内联段逐字迁移（门键
   plugin_id 直用／target 三级链 gate_serve→gate_target→config upstream 懒读
   单源／handler 装载臂幂等复用 _RUNTIME_HANDLE）＝启动/热拍同源一腿。
2. **巡检环自带对账拍 `_patrol_host`**＝door_patrol 等价环体＋每拍
   `_patrol_want_face`：对账跳变标记 (path,mtime) 同值→None（常驻拍成本≈一次
   stat）；mtime 变→热读申报→派生 want→`ensure_gates` 差分一条路（增＝新门
   注册探活后开；删＝close+摘除门亡账亡；改 target/前缀＝重指定）。
   run_in_executor 离环派生（装载含 import 冷路不阻 event loop）。
3. **bootstrap_gates 常驻起拍**＝旧「≥1 门注册后起拍」滚为「装载腿挂载即起拍」
   ＝零申报窗亦起＝热增载体（G-C3 甲旧钉合法滚更，随修沿 OBSFIX/CTKEYS 形制）；
   线程仍单枚幂等。
4. 生效边界白纸＝射程＝门级；插件代码更新不在射程＝②档排空重启另票＝不采
   reload 混跑；装载库字样不落本件（C7 钉滚后仍绿）。

## 守卫随滚（tests/selftest_consume_legs.py 等）

- C3＝「零申报零线程」滚为「零申报零门零命中＋对账拍常驻（线程恰一枚）」；
- C4＝幂等语义滚为「差分空转零倍增」（重指定归因路移入 H3 射程）；
- C6＝注册面炸归因双路在册（接线外层 ∪ ensure diff failed）；
- termdom T9b'＝门键身份源面滚为 want[pid] keyed by plugin_id；
- 新钉 H1 热增／H2 热删＋门亡账亡／H3 改指定重指定／H4 坏 config last-good
  不误摘健康门。
- 全套绿＝consume 16/0（含 H 系四钉）＋termdom 67/0（anaconda 谱系）＋
  llm_probe 6/0＋gate_registry 8/0＋parity 51/0；C8 零回改钉五件照钉恒等
  ＝gate_registry/plugin_registry/collector_proxy 本体零触直证。

## 生产活体直证（pid 53768 新码实例，stdout 落 .scratch/hotwire-gw.out.log）

- 20:45:10 撤申报 → ≤5s：
  `gate 'comfy-split-gateway' closed (removed or re-specified)` +
  `removed from the live set`
- 还原申报 → ≤5s：
  `registered: kind=handler prefixes=['/comfy','/facade/status']` +
  `opened (the in-process runtime answered the alive probe)`
- config 已逐字节还原（13159B 备份比对）；health=200；三 Comfy 队列零在途窗内换码。

## 边界与沿册

- handler 门热删只闭门不杀运行时线程（_RUNTIME_HANDLE 常驻）＝热增复用零重起；
- want 派生异常/装载炸＝本拍 last-good 保旧不误摘（H4 钉）；config 缺位拍
  OSError 静默零差分；
- 2001 负载与并发排队账实测收益仍候自然流量（沿 TSPLIT 观察项）。
