# TK-DEF-20261213-G4PRIORRED — 缺陷票（先验红·G4 回归两枚 selftest 滞后码面）：selftest_gateway_status 闭集/available 三格＋selftest_meter_exit g3 锚漂移

- 出票席位＝QA（software-team-qa）· 2026-12-13 · 定级＝**P2（中）**（测试面滞后＝非现网行为缺陷；阻塞 G4 回归闸＝后续每票验收必踩，故即刻开票）
- 类型＝缺陷票（QA 修票权在册·沿 DEF-QA-20261211-CWDEMPTY 先例）·来源＝TK-UNIGW-REG-20261213-1 节点4 验收伴生（判词走消息回主理·本票落盘不 commit·沿册）
- 归因定性＝**先验红·非 REG 票引入**：两枚红在本票 ANCHOR `480a131` worktree 复跑同红（QA 亲手直证：GS＝15/18 FAIL 同三格·exit 1；ME＝g3 FAIL RED:1 exit 1），HEAD `ded8b36` 现跑同读数＝REG 零触两枚 tests 面（写集四枚 exact 直证）

## 一、目标（缺陷是什么）

两枚既有守卫册滞后于码面现势，G4 回归闸长期红灯，掩盖真回归信号：

**D-1 `tests/selftest_gateway_status.py`（blob `f07e4bec046f0935681eefc312f11adceb54ff69`／182 行）＝ 15/18，三格红：**
- GS-2 行键闭集断言（:86）＝`{vport, engine, gpu_bind, vram_gb, available, current_tasks}` 六键；码面行已含 **`engine_live`**（collector_proxy.py :689＝七键）＝GS-5 格内读数直证（`got=['available','current_tasks','engine','engine_live','gpu_bind','vport','vram_gb']`）；
- GS-4 第三臂（:142）「gate off + engine slots 4 -> available 3」读数 **None**：夹具喂 `engine_launch_config: engine.json`（models[0].parallel=4），码面现行 available 腿（:674-677）＝`serving = limit if limit else (live or {}).get("capacity")`，`live` 来自 `_engine_live_snapshot`（引擎 /metrics 实读）＝**不再解析启动配置文件**→夹具路态 live=None→available=None；
- GS-5 闭集断言（:161）＝同 GS-2 滞后（六键集合缺 `engine_live`）。

**D-2 `tests/selftest_meter_exit.py`（blob `5a214c60d059c4e7b6f7fd07dbdd88e6369b1d0f`／598 行）＝ g3 FAIL（RED:1）：**
- g3 夹具静态锚（:316）＝`dsrc.index("not _auth_ok(self.headers, cfg)")` → `ValueError: substring not found`＝**锚漂移**：码面 do_GET 闸拦语现行形制＝`not _auth_ok(authv, cfg)`（:1613/:1918，`authv`＝`_basic_key_view` 取头改写腿产物），旧字面 `self.headers` 直喂形制全码面零存在。

## 二、归因链（源票号＋行锚＋blob 钉·QA 现做直证）

| 缺陷 | 源笔（滞后成因） | 直证 |
|---|---|---|
| D-1 | `10f8a9b`（**rev17l**，2026-12-08＝用户裁定「engine readings come from /metrics」·票面对位＝DECISIONS/CHANGELOG rev17l 笔）入 `engine_live` 键＋废 `engine_launch_config` 解析腿 | `git log -S engine_live -- gateway/collector_proxy.py` 唯一命中＝`10f8a9b`（该笔码面 blob `15727a50efbe882a3697aae84b78c2aa3c3bb5d1`）；`git log -S engine_launch_config` 收缩腿同笔命中；同笔 tests 侧零随动（`git log -S engine_live -- tests/selftest_gateway_status.py` 零命中＝守卫册自 `17d5e2c` ROOTLAYOUT 迁位后从未更新）＝**改码未随册，红自源笔当日即成立** |
| D-2 | `9c94d5e`（**OPS-1213-WLRETIRE 拍一**·票面 `.collab/tickets/drafts/OPS-1213-WLRETIRE.md`·2026-12-13 06:43）S-2 取头改写腿＝`_auth_ok(self.headers, cfg)` → `_auth_ok(authv, cfg)` | `git log -S "not _auth_ok(self.headers, cfg)" -- gateway/collector_proxy.py` 命中 `4212069`（入）＋`9c94d5e`（出＝计数 2→0，新形制 0→2）；ME 册立于 `0e4830b`（2026-12-13 02:56＝`9c94d5e` **之前** 3h47m，当轮码面旧锚在场＝立册当轮 GREEN 成立）＝**WLRETIRE 拍一改码未随册** |
| 共证 | 两枚红在 ANCHOR `480a131`（晚于两源笔）worktree 复跑同红＝先验红定性；REG 写集四枚 exact（`git diff --name-only 8dbaec8..ded8b36`）不含两册＝非引入 | QA 亲手复跑（不信转述）·collector_proxy blob `b107a2f4…`／2265 行恒等对钉 |
| 红起笔日直证 | GS 册在 **`10f8a9b` 当轮 worktree** 复跑＝15/18 同三格红 exit 1；ME 册在 **`9c94d5e` 当轮 worktree** 复跑＝RED:1 exit 1 | 红自源笔当日即成立（QA worktree 亲手复跑·两 worktree 用毕已摘除·`git worktree list` 只剩主仓） |

邻注（不入本票）：`selftest_proxy.py` 首跑 93/94（"gate:3rd stream survives full queue with heartbeats"）复跑 94/94＝时序抖动型偶发格，非本票射程，如实登记候观。

## 三、写域闭集（本票唯一可写面·exact 枚举）

```
tests/selftest_gateway_status.py   ← D-1 修锚/闭集随码面
tests/selftest_meter_exit.py       ← D-2 g3 锚随码面
```

**候裁（归主理·不在票内自裁）＝修向分枝：**
- **裁甲＝测试随码（QA 建议）**：GS-2/GS-5 闭集补 `engine_live` 七键；GS-4 第三臂随 rev17l 语义重做（闸关＋live 源不可得＝available None 弃权臂已在＝该臂改喂 `_engine_live_snapshot` 桩夹具复现「闸关＋engine_live capacity 4→available 3」或降格为弃权臂随册注记，形制施工票内裁）；ME g3 锚 :316 改现行字面 `not _auth_ok(authv, cfg)`（闸后径序钉语义不变）。
- **裁乙＝码面回归**（恢复 engine_launch_config 解析腿／摘 engine_live 键）＝**另开票单列呈报，不混本票**＝涉及 A 契约面（unified-status/v0 行制）触碰评估，须独立票＋独立验收。

## 四、验收格（全机械可判）

- V1 `python tests/selftest_gateway_status.py` 退出 **0**（18/18·三格转绿）；
- V2 `python tests/selftest_meter_exit.py` 退出 **0**（g3 转绿·RED:0）；
- V3 零触碰回归＝`git diff --name-only <本票ANCHOR>..HEAD` **只两枚 tests 件**；`git rev-parse HEAD:gateway/collector_proxy.py` 恒等 `b107a2f4433088e6b1894899dfc02e21a8934767`（裁甲下码面零触直证）；
- V4 A 契约面零触碰回归＝`tests/selftest_proxy.py`（94/94）＋`tests/selftest_watch_guard_contract.py`（22/22）各退出 0；
- V5 修后两册读数如实随回执（18/18·RED:0 原样贴）。

## 五、边界

- 两册其余格零触（GS 15 格绿／ME g1/g2/g4/g5/g6 绿＝不动）；
- `gateway/**`·`docs/**`·`config*`·A 契约面零触（裁甲前提）；
- 排期与裁枝归主理（出票即闭于本件）。

（QA 出票·不 commit·路由归主理。）
