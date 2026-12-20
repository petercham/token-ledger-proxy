# 完工判词 — TK-OPS-VIEWSTAT-20261220-1（QA 席独立验收·节点4）

- 验收轮＝2026-12-20（基座解释器 C:/ProgramData/Anaconda3/python.exe 3.11.5·HEAD `58eedd7` 现读·工作区未 commit 态）
- 输入件哈希链现算（git blob sha1）＝票面 `b727f3b4f1dd9a851ab87673e3165b5fe5e317b5`／回执 `a79ed30a5650afe8059d40a576686cb6fc6ddb93`／新钉册 `b1b6f8748eb0d401ff8b86174043853a14f8f721`
- 独立现跑现读 §F 四测项＋载荷面＋写域面全数通过＝**通过·零退回**（观察四条登记不阻断；遗留核证一条归主理＝候装载项非缺陷）

## F-1 夹具三态直证 ✓

- 复跑 `tests/selftest_viewstat_passthru.py`＝**11 passed, 0 failed**（anaconda 基座现跑）。
- 断言源码直读核（非只看 PASS）：404 恒等格真在＝:131-133 `_call_view(404, b"", "")` → `rec(... r.status == 404 ...)`；403 恒等格真在＝:136-139 富体 json fixture → `rec(... r.status == 403 ...)`＋:140-141 富体逐字节恒等；三态＝200+body／404+0B／403+富体齐形制＝假上游 `_FakeSess.get` 换桩＋`request.app["sess"]` 注入＝夹具直调 `cg.h_view` 属实。
- 先验红独立复现＝单 stash `gateway/plugins/comfy_split/comfy_gateway.py`（新钉册＋parity 册留载荷态）对未施工码直跑该册＝**9 passed, 2 failed**＝唯二红恰 `V1b (prior-red #1) :: got=200 body=b''`＋`V1c (prior-red #2) :: got=200`＝回执 §一 读数逐字坐实＝真先验非口头；`git stash pop` 复原确认＝diff --stat 回 `6 insertions(+), 1 deletion(-)` 在场。
- 工程侧先验红日志件现读在岗＝`.scratch/TK-OPS-VIEWSTAT-20261220-1/prior-red-run.txt`（FAIL 两行与回执恒等）＝回执申报与现场相符✓。

## 载荷面 ✓

- `git diff HEAD -- comfy_gateway.py` 直读＝恰一 hunk 落 `h_view`（:4534 起）＝**恰补 `status=r.status` 一枚＋rev 注五行**＝`+6/-1`＝行为面一行级；`content_type=r.content_type or "image/png"` 行在 hunk 上下文零动（回退腿沿现码）；query 直转/body read 两腿零动。
- 对照先例现读＝`h_upload` 现码 `:4567 web.Response(body=out, status=r.status, ...)` 同款姿势在场（票面 :4549／派工 :4562＝HEAD 基线行号，工作区＋5 行位移＝对等自洽非漂移）。
- 独立 blob 现算＝改后 `git hash-object`＝`487334dcd6cdac4e95cd0ad7e9fd75709fddc5e0`／HEAD 基线现算＝`2ee272efca83f752a0adb7c458ce43941df2e00d`＝与回执申报逐字恒等✓。

## F-3 邻面零触 ✓

- parity P1 钉现读 `tests/selftest_comfy_split_parity.py` :460＝`487334dc…` 与本席独立 `git hash-object` 现算**命中**✓；旧值 `2ee272ef` 在 tests/ 面仅存于滚值历史注记注释（:452/:458）＝活跃钉面零残留✓。
- 复跑读数（anaconda 基座）：parity **55/0**（P1 comfy_gateway 行 PASS＝487334dc）／termdom **230/0**（G-V4 全族恒等直证＝h_view 非九枚函数体钉成员沿回执口径＋全册绿独立复现）／facade_route_arm **12/12**／gate_registry **8/8**。
- 随滚面恰一枚直证＝全 tests/ grep `h_view` 仅命中 parity＋本票新册＝除 parity P1 外零持 h_view/整文件哈希钉＝回执 §三-3 申报坐实✓。
- `h_history`（:4505）零触＝diff 恰一 hunk 落 h_view 邻域✓。

## F-2 生产现效＝候装载项（归主理·非缺陷）

- 落盘≠现效沿票 §四白纸。本席 8080 现读探针＝`GET :8080/comfy/view?filename=absent-qa-probe.png&type=output` → **401**（application/json 82B）＝该腿现读被 key 闸挡＝票面「装载前该格现读应为 200 红」在匿名面无法直读＝换码装载后主理需带键现读该格翻绿直证（401→404 链条两节都候装载窗）。

## F-4 码面零端口字面 ✓

- 载荷行＋注五行零端口数字✓；夹具上游基址 `http://fixture-view-upstream` 零端口字面✓；知会债（#3 线程 Q5 回帖）＝主理面在册。

## 写域面 ✓

- `git diff HEAD --name-only`＝`gateway/plugins/comfy_split/comfy_gateway.py`＋`tests/selftest_comfy_split_parity.py`（两改）＋新册 `tests/selftest_viewstat_passthru.py`（未追踪）＝**恰三枚**＝⊆ 租约写域 `gateway/**` `tests/**`＝零越界✓。
- 票面四字段零触＝票文件仍 `??` 原样（哈希链段现算值在册）；回执未触（本窗只读）；账本零手写；docs/.archive 零触✓。

## 观察清单（不阻断）

1. 仓根未追踪件 `制定模块功能划分矩阵.miora`（mtime 2026-12-20 09:22）＝不在本票回执/票面申报面＝非本票三枚码面＝归主理清洁面登记（本席写域外只登记）。
2. F-2 先验红「200 红」被 8080 key 闸 401 遮挡＝装载窗核证需带键＝装载后主理现读补直证（登记入遗留核证腿）。
3. content_type 回退 `"image/png"` 腿＝票面白纸如实保留＝status 真值化后伪装面收窄未绝＝候二次清算另票（回执 §六-2 沿册）。
4. 票面/派工 h_upload 行号＝HEAD 基线口径（:4549/:4562）＝工作区现码 +5 位移（:4554/:4567）＝自洽对等＝登记口径注非瑕疵。

## 判词

**通过（零退回）**＝§F-1 夹具三态＋先验红两格独立复现坐实＋载荷面恰一行级 `status=r.status`＋content_type 回退腿零触＋parity P1 钉独立现算命中＋邻面四册复跑全绿＋写域恰三枚零越界。遗留核证＝生产级 404 现效（含 key 闸后直读）候换码窗装载归主理＝候装载项非缺陷。GATEWAY_VERSION 族针未滚＝票面零列该臂＝非缺陷＝是否入针归主理裁。

——QA 席（沈得严·独立验收·12-20）
