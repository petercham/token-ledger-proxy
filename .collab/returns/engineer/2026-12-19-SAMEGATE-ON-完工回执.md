# SAMEGATE-ON 完工回执 — TK-OPS-SAMEGATE-ON-20261219-1（维护票·微档·施工票通道）

- 票 ID：`TK-OPS-SAMEGATE-ON-20261219-1`
- 票面：`.collab/tickets/TK-OPS-SAMEGATE-ON-20261219-1-gate-open.md`（转正件·v1）
- 租约：ticket=TK-OPS-SAMEGATE-ON-20261219-1／seat=engineer／hash `3258bea4d6ed99f6…`（leases.jsonl 尾行现读吻合✓）
- ANCHOR（施工窗开工现读）：`1c37fc7`（`git rev-parse --short HEAD`）；开工 `git status --porcelain`＝空＝清洁窗✓
- 施工席位：software-team-engineer（工程师席·一票一新鲜实例＝本窗单实例沿席位守则）
- 回流型：完成（回流四型之「完成」）
- 投递前对账槽行＝不适用申明：本回执所引主张全部源自本票票面与施工轮现算读数，未引用 claim 登记表实例件内主张（沿票 §票头 不适用申明＋CACHEON／DITOUTON／SENTCHECK／SETPATH／P5GATE-O1 先例）。

## 一、三件落盘明细（写面闭集＝三文件白纸兑现）

1. **`gateway/plugins/comfy_split/plugin_declaration.json`**（换值＝唯一行为面）：:134 `samecard_gate.value` `false`→`true` 恰一行（`git diff -U0` 面 `@@ -134 +134 @@` 恰一枚 hunk 落 :133-135 邻域＝`grep -c '^@@'`＝**1**✓）；`ditout_cache_cap` :130-132／`launch_flags_mirror` :136-140 及其余全节字节级零动；换行制式＝**CRLF 随原件保持**（现读 raw 面 CRLF 计数 160＝改前改后恒等；len 5936→5935＝单字面 -1 字符）。
   - 如实注：首发字节替换断言算错长度差（误设 -5 实为 -1）触发断言中止＝**该发零写入**（改后 `git hash-object` 仍 `447421e4…` 恒等＝文件未触直证）＝二发断言修正后落盘成功＝无半成品残留面。
2. **`tests/selftest_p5gate_samecard.py`**（P-S6 改判随滚）：
   - **P-S6（原 :182-184）＝本册唯一改判格**：断言 `is False`→`is True`＋格名文案随改（「真件 plugin_declaration.json 出厂 value=false（装载零行为差）」→「真件 plugin_declaration.json 开闸态 value=true（开闸在册直证）」）＋`detail` 面 `sec=%s` 保持（读数面零弱化＝现跑读数 `sec={'value': True}` 绿）；
   - **册头注记随登一行**（docstring 格子段 P-S 描述行后＝rev-SAMEGATEON 注＝开闸日 2026-12-19＋「用户 L2 裁定『同卡互斥必须开』沿 P5GATE 收口 :24 候办兑现」指向注＝不落启停族字面＝P-4 grep 面守住沿 O-2 口径）；
   - 其余格零触：P-S1/S2/S3（夹具臂 `set_switch`→`_write_decl` 写 FIX_DECL＝真件零触）／P-S4/S5（形状闸断形状不断面值＝`d_ok/d_bad1/d_bad2` 均显式覆写 `samecard_gate` 节＝真件值零依赖）／P-1..P-3、P-6、P-8（全夹具驱动 FIX_PROFILE＋FIX_DECL）／P-4 纯度格（本票码面零新行＝读数零变）／P-5a（格内首行 `set_switch(False)` 夹具垫 false 驱动＝真件换 true 后仍走夹具臂＝逐字节现路零扰）＝§事实面②逐格核兑现；
   - 只增不减律＝**25 格计数不变**（改判非删格非加格）。
3. **`tests/selftest_comfy_split_parity.py`**（P1 滚钉）：:260 钉 `447421e461b93578e62c7bc5cd175762f70e8edb` → **`d3ef951c5b1f684e087796dd12289233eeb15bc8`**（施工落盘后 `git hash-object` 现值现算＝票面 LF 态构造性预测 `d3ef951c5b1f…` **命中**＝预测-命中沿 DITOUTON 案型）＋rev-SAMEGATEON 随修注一笔（旧→新对注承本票号）；**双态并收随注如实更正**：raw CRLF 态票面预测 `9fc07738` **未命中**＝现算 `6c348b59`（len 5935）以现算为准入注（沿票 §事实面③「现算为准」口径）；P0 目录闭集恰 16 不变（`missing=- extra=-`）；其余钉（comfy_gateway `b8b8f753`／plugin_declaration.py `58c4029a`／split_rules `2235a0ee` 等）零滚零触。

写域核验：`git status --porcelain`＝仅三文件 M（`git diff --stat`＝三文件闭集＝`1+1-`／`8+1-`／`6+3-`）＝租约三 glob 内；`comfy_gateway.py`／`plugin_declaration.py`／`split_rules.py` 零入；`workflows/**`／`data/**`／`docs/**`／`config.json`／`.collab/**`（除本回执目）／`.archive/**`／`CHANGELOG.md`／`MANIFEST.md`／`tests/` 邻四册（termdom／registry_consume／switchctrl／plugin_registry）零触＝§④ 不翻案承诺兑现；账本零手写。

## 二、换值现算 sha1＋三方恒等（G-1 申报件现读三面）

- 工作树 LF 归一现算（`git hash-object`）＝**`d3ef951c5b1f684e087796dd12289233eeb15bc8`**＝票面预测恰中；
- raw CRLF 态现算＝`6c348b59`（len 5935）＝票面预测 `9fc07738` 未命中如实登（现算为准沿册）；
- parity P1 新钉＝同值（P1 blob pin 读数 `d3ef951c` 绿✓＝双态并收＝本册 `git_blob_sha1` 对 raw 与 LF 归一两态均验）；
- `json.load` 现读＝`samecard_gate.value is True`✓（读数 `value= True`）；
- `plugin_declaration.check_shape(现读件)` **直跑返回 `[]`**✓（形状闸过＝现跑 anaconda 3.11.5）；
- diff 面恰一行 :134 字面✓（hunk 计数 1＝落 :133-135 邻域）。

## 三、G-0 两解释器邻面回归恒等（全跑现算）

| 册 | anaconda 3.11.5 | ComfyUI-cu130 3.13.11 | 期望 | 恒等 |
|---|---|---|---|---|
| `selftest_p5gate_samecard.py` | **25 passed / 0 failed**（P-S6 新断言绿＝`sec={'value': True}`） | **25 passed / 0 failed** | 25/0 | ✓ |
| `selftest_comfy_split_parity.py` | **55 passed / 0 failed**（P0 恰 16·`missing=- extra=-`／P1 新钉 `d3ef951c` 绿） | **55 passed / 0 failed** | 55/0 | ✓ |
| `selftest_termdom_rename.py` | **225 passed / 0 failed** | **225 passed / 0 failed** | 225/0 | ✓ |
| `selftest_registry_consume.py` | **52 passed / 0 failed** | **52 passed / 0 failed** | 52/0 | ✓ |
| `selftest_switchctrl.py` | **23 passed / 0 failed** | **23 passed / 0 failed** | 23/0 | ✓ |

（命令＝`<解释器> -B tests/selftest_<册名>.py`；改前基线五册 anaconda 现跑同值在册＝25/55/225/52/23 全零改前预跑＝改前后读数恒等＝邻面零衰变。会话缺省 `python`＝3.13.14 非在册基座不入读数沿回执白纸。）

## 四、G-2 现网生效直证（零重启）四枚并列

1. **申报件 mtime_ns 滚新直证**：改前 `1797662508162984600`（12-19 14:41:48）→改后现读现算 **`1797671054349282800`**（LastWriteTime 12-19 17:04:14／size 5935）＝`(mtime_ns,size)` 守卫必然失效重读＝下一守卫拍 ≤5s 读真（`samecard_switch_face` :3806 热读腿沿 ditout_switch_face 形制）；
2. **`/capabilities` 在场**：`curl http://127.0.0.1:8080/capabilities`＝**HTTP 200／len 4243**（复跑与起草轮读数对等）；
3. **pid 33700 StartTime 恒等**＝`2026-12-19 16:47:26`（见 §五 G-3＝改值过程零进程动作）；
4. **现成账零新 defer 事件行＝属预期如实登**：`data/comfy-split-leg/facade_profile_events.jsonl` 改后尾行＝改前同三枚 `plugin_declaration_drift` 旧码期野键归因行（ts≤1797662508＝早于 33700 起动＝新码装载后白名单已含该三键＝不再复现＝登记级非缺陷沿 P5GATE 收口观察臂口径）；`grep -c '"event": "samecard_gate_defer"'`＝**0**（改前改后恒等；票 §事实面⑤「grep 计数＝1」现读复核＝该 1 命中系野键 drift 行内字符串 `samecard_gate` 非 defer 事件行＝如实注沿票口径）＝**现窗同卡对＝1101 D 段居 4090、Pro5000 上无 D 段宿主＝闸在而无对＝可达面窄＝不硬造触发不承诺收益**（开闸≠收益承诺沿票 §③）。

## 五、G-3 禁重启硬门（现网 pid 五值 StartTime 窗首窗尾恒等）

| pid | 归属 | 窗首 StartTime | 窗尾 StartTime |
|---|---|---|---|
| **33700** | 8080 门面（新基线） | 2026-12-19 16:47:26 | 2026-12-19 16:47:26 ✓ |
| 60096 | 1101（4090 D 段） | 2026-12-15 14:06:12 | 2026-12-15 14:06:12 ✓ |
| 46504 | 2001 | 2026-12-18 10:56:22 | 2026-12-18 10:56:22 ✓ |
| 61160 | 3001 | 2026-12-18 10:56:22 | 2026-12-18 10:56:22 ✓ |
| 53688 | 8787 | 2026-12-16 03:37:48 | 2026-12-16 03:37:48 ✓ |

端口归属窗首窗尾恒等：8080→33700／1101→60096／2001→46504／3001→61160／8787→53688（`Get-NetTCPConnection -State Listen`＋`Get-Process StartTime` 现读）＝**回执零重启动作**＝开闸靠 mtime 热读生效＝33700 零触。

## 六、G-4 话术红线＋码面纯度

- 话术红线：本回执及登记面对红线三词零正面表述（grep 现算零命中＝沿 CACHEON/DITOUTON G-T4 承接口径）；命中率零承诺；
- 码面纯度：本票**码面零新行**（申报值一枚＋测试断言随滚＋注释随登＝无新码段可 grep）＝p5gate P-4 启停族 grep 复跑绿（读数 `hits=[]` 零变直证）；
- 开闸语义边界沿票 §③白纸：仅取工顺延闸开闸；T×V 同卡并行不纳闸（P-3 格语义不变）；LLM×D 段安置级共存禁＝**另案另票**＝本票零涉零预支。

## 七、纪律自证行

- 零 git 写（无 add/commit/push＝三文件留工作树 M 态候登记腿走账；commit-audit 面零提交＝如实）；
- 零碰现网进程（五 pid 窗首窗尾恒等＝§五；无 kill/重启/拉起动作）；
- 写面闭集兑现＝三文件＋本回执＋`.scratch/TK-OPS-SAMEGATE-ON/`（用后自清＝本窗字节级编辑经内存构造零落盘＝`.scratch/` 本票零残留）；
- 账本／状态机零触（`.collab/ledger/` 零手写；`states.json`／`leases.jsonl` 只读现读）；
- 一票一新鲜实例＝本窗单实例零并行多票（serial-gate 面零触发）；回流件＝本件（回流四型之「完成」＝state-transition 登记归主理走账腿）；
- 禁检索自救兑现＝本窗零外部检索＝全部现读面居本仓（票面＋申报件＋守卫册＋现网进程只读＝授权面自足）；
- 同席多实例核查＝零发现（沿席位守则）；
- 三文件改后哈希（LF 态 `git hash-object` 现算）：`plugin_declaration.json`＝`d3ef951c5b1f684e087796dd12289233eeb15bc8`／`selftest_p5gate_samecard.py`＝`da72509cc68927d195b058f31ecddf69e3cf902a`／`selftest_comfy_split_parity.py`＝`9ba66a4c570cd1ad4f4125d3935a975d263afcd1`。

（维护票·微档·完工回执 v1·完）
