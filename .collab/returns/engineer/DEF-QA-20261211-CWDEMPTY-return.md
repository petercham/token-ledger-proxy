# DEF-QA-20261211-CWDEMPTY — 工程席完工回执（回流四型＝完成·含一枚规格偏差呈报）

- 席位＝工程席（柯会码）· 2026-12-11 · 票＝DEF-QA-20261211-CWDEMPTY（P2）· 租约 path_globs＝gateway/ledger_watchdog.py＋tests/**
- 功能件 commit＝`b9493a0`（开工基线 HEAD＝`c84d826` 实跑记录）

## ① 开端读数（当轮实跑）

- `git rev-parse --short HEAD`＝**c84d826**；`git status --porcelain`＝DECISIONS.md 修改态＋两枚 collab 未跟踪件（主理/QA 面·非本席改动）
- `wc -l gateway/ledger_watchdog.py`＝**1024**；`wc -l tests/selftest_watchdog.py`＝**502**
- 编码现读＝两文件 noBOM＋全 CRLF（1024/502，LF-only 0）

## ② 改动 diff 摘要

**gateway/ledger_watchdog.py（+1 −1，单行）**：

```diff
-        "cwd": via_script["cwd"] if via_script else HERE,
+        "cwd": (via_script["cwd"] if via_script else HERE) or HERE,
```

其余零改（:695-697 注释既已述 "or HERE" 形制＝零触；read_proxy_launch/cmd 选取/std/邻面零触）。

**tests/selftest_watchdog.py（+76，44→48 rec）**：两枚新锁居 OPS-1212 真机锁段之后，形制沿册——

1. 直证锁×2（cap_launch shim）：`proxy_launch` 合法 dict 缺 cwd 键／`cwd=""` 两态 → 断言捕获 popen `cwd` kw＝`wd.HERE`
2. 真机回归锁（nt 分支＋POSIX skip 申明行）：throwaway **19122**／锁 **43982**＋夹具落 `.scratch/DEF-QA-CWDEMPTY/selftest/`＝QA 票 §二 E 臂形制（绝对路径 bat＋**无 cwd 键**）→ 看门狗 `--cycles 2` 实跑 → port_up True；测毕自产 children kill＋端口/锁复扫 free 断言锁（`E-arm throwaway port/lock free after cleanup`）＋shutil.rmtree 自清

## ③ 自跑读数

- `python tests/selftest_watchdog.py`＝**48 passed, 0 failed**（退出码 0）＝基线 44＋新 4 只增
- `python tests/selftest_proxy.py`＝**93/93 PASS**（退出码 0）＝不恶化
- 编码探针（改后两文件）＝noBOM＋CRLF 1024/578，LF-only 0，loneCR 0＝退出码 **0**
- 真机锁端口清理＝19122/43982 测毕复扫 0 监听（锁内断言在场）；全套跑毕 19080/19090/19120/19122/43976/43980/43982 全线 netstat 复扫 free；在岗 8080/8787 全程零触（未 taskkill 未重启任何服务进程）
- CHANGELOG.md／MANIFEST.md／生产树 D:\Strata-toolkit\** ＝零触（登记笔归主理代记沿册）

## ④ commit hash

- 功能件＝**b9493a0**（只 add gateway/ledger_watchdog.py＋tests/selftest_watchdog.py 两文件·票 ID 前缀随 commit-audit 规范）

## ⑤ 规格偏差呈报（本回执唯一黄＝票两验收项按字面互斥·实证在册）

票 §三-1 改点字面＝`via_script["cwd"] or HERE`（DF S-1 原文）。**该字面形制不可实施**：

- 直探针三态对照（本席现跑）：字面 or 形在 `via_script is None` 态抛 **TypeError: 'NoneType' object is not subscriptable**（None 态＝键缺失/五坏值→直起路由＋`--launch-cmd` 态＝看门狗默认路态，生产现势无 proxy_launch 键＝天天在走这条）
- 全套实跑坐实（非推演）：字面 or 形下 selftest_watchdog 主集成段 **6 FAIL**＋崩溃退出（看门狗进程日志实录 `TypeError: 'NoneType' object is not subscriptable`）＝票 §四边界「缺省直起路由…字节对等沿册」＋票 §三-2 两枚验收锁＋在册回退六锁**同时判红**＝按字面改则本票两验收项互斥
- 根因＝S-1 原文语境（DF §二 R-a）＝「via_script 在场时」的字段级 or；`or HERE` 的语义目标＝空串落 HERE，与 None 态守卫不冲突
- 实施形＝`(via_script["cwd"] if via_script else HERE) or HERE`＝None→HERE（字节对等）∧ ""→HERE（本票缺陷修）∧ 有效值原样（OPS-1212 真机锁不回归）＝对 cwd 字段收敛到 launch_guarded :451／launch_engine :726 的 or 语义同族（该两调用点 svc/cwd 恒非 None，故字面 or 在其处成立——本处 None 态真实存在）
- 该偏差随回执呈主理→QA/架构核可；若判须回字面形＝需同时修 `read_proxy_launch` 返回面或 None 分支守卫（越本票射程），请修票

## 遗留事项

1. 规格偏差核可＝主理→QA/架构路由（§五）；锁面 48/48 全绿不受核可结果影响（字面形回退需修票另施工）
2. `.scratch/DEF-QA-CWDEMPTY/` 夹具已自清（rmtree 在场）；本席窗内崩溃残留（字面形首跑遗留 PID 40736/41316）已清＋端口复扫 free
3. CHANGELOG／MANIFEST 登记笔＝主理代记沿册（watchdog 44→48／proxy 93/93／E 臂真机锁 19122/43982 读数在本回执③在册）
4. skills/sop/scripts/ 本仓现读不存在（write-guard/commit-audit 等脚本面）＝本席按租约面与提交规范人工遵守，如实登记（若另有脚本装配面归主理）

—— 工程席（柯会码）· 回流＝完成（含规格偏差呈报一枚）· 2026-12-11
