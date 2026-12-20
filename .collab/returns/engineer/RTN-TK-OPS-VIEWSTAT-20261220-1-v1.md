# RTN-TK-OPS-VIEWSTAT-20261220-1-v1 — h_view 补 status=r.status 透传（工程师席 eng-viewstat·完成型回流）

- 票面＝`.collab/tickets/TK-OPS-VIEWSTAT-20261220-1-hview-status-passthru.md`＝开工现读全文在岗（21 行＝§一票源/§二载荷闭集/§三 F 系/§四纪律）；票面四字段零触 ✓（本窗零触票面文件＝git status 面票文件仍 `??` 原样）。
- 租约写域＝`gateway/**` `tests/**`（hash 10cb8008）＋`.collab/returns/engineer/`；本窗改动面恰 ⊆ 写域＝见 §五。
- 解释器基座＝`C:/ProgramData/Anaconda3/python.exe`（3.11.5）＝全部读数同基座现跑。
- 承诺面＝落盘（零 commit／零走账＝票 §四白纸）；换码装载窗不归本席＝落盘≠现效（F-2 现效候装载归主理）。

## 一、先验红读数（开工轮对未施工码直跑）

夹具册＝`tests/selftest_viewstat_passthru.py`（新件＝先验红随码钉＝形制沿 selftest_facade_route_arm/selftest_llm_probe 先例＝temp work 面＋COMFY_SPLIT_GUARD＋代理剥除；h_view 直调＋`request.app["sess"]` 具名假上游三态换桩；夹具上游基址零端口字面）。

改码前直跑（`.scratch/TK-OPS-VIEWSTAT-20261220-1/prior-red-run.txt`）＝**9 passed, 2 failed**：

- `FAIL V1b upstream 404+0B -> facade status 404 (prior-red #1) :: got=200 body=b''` ← 病灶现值白纸＝404+0B 出门面成 200+空体＝缺席伪装成功；
- `FAIL V1c upstream 403+rich-body -> facade status 403 (prior-red #2) :: got=200` ← 富体同型伪装；
- V1a（200 格）／V2（content_type 回退＋verbatim）／V3（query 直转）／V4（邻面在场）＝两窗恒绿＝载荷只补 status 一枚、既有腿零改的净面直证。

＝票面预期「404/403 两格必红」兑现 ✓。

## 二、载荷 diff＋blob 前后值

改前基线对等核＝`git hash-object comfy_gateway.py` 开工现算＝`2ee272efca83f752a0adb7c458ce43941df2e00d`＝与 parity 册现钉字面等 ✓。

diff（`.scratch/TK-OPS-VIEWSTAT-20261220-1/payload-diff.txt`）＝`git diff --stat`＝**1 file changed, 6 insertions(+), 1 deletion(-)**＝恰一 hunk 落 h_view（:4534 起）：

```diff
-        return web.Response(body=body,
+        # rev-VIEWSTAT（TK-OPS-VIEWSTAT-20261220-1＝#3 Q5 认领兑现腿）＝…（注五行）
+        return web.Response(body=body, status=r.status,
                             content_type=r.content_type or "image/png")
```

- 行为面＝**一行级**（`status=r.status` 一枚＝上游 status 全谱 verbatim 透传）＋rev 注释五行（对照先例 h_upload :4562 同款注记形制）；
- `content_type` 回退 `"image/png"` 腿零动（上游空 ct 回退沿现码＝如实保留注记入注释行）；其余腿（query 直转/body read）零动；
- 完工 blob＝`git hash-object` 现算＝**`487334dcd6cdac4e95cd0ad7e9fd75709fddc5e0`**（LF 单态＝`git hash-object` 口径＝`.scratch/.../blob-sha1-new.txt`）；改前 `2ee272ef`→改后 `487334dc`。

改码后夹具复跑（`.scratch/.../post-payload-run.txt`）＝**11 passed, 0 failed**（V1b/V1c 翻绿＝status 404/403 恒等直证）。

## 三、随修钉

1. **parity P1 comfy_gateway 钉滚值**＝`tests/selftest_comfy_split_parity.py` :454 钉 `2ee272ef…→487334dc…`＋随修注 rev-VIEWSTAT 节（含「termdom G-V4 九枚函数体钉零触＝全册复跑恒等直证」一句）＝现算口径＝git blob sha1（册内 `git_blob_sha1` raw/norm 双态并收＝norm 命中）。
2. **termdom G-V4 零触直证**＝该钉族九枚＝`_lane_worker`/`_submit`/`_wait`/`_metering_submit_row`/`_metering_close_row`/`_run_h3_three_leg`/`_ab_bridge_paths`/`h_queue`/`h_gateway_status`＋`_named_close_stub` 新钉＋VA-1 async-aware 四枚（`h_prompt`/`_registry_h_generate`/`h_interrupt`/`_deliver`）＝**h_view 非任何一枚成员**＝函数体钉零触＝全册复跑 230/0 恒等绿直证（如实直证口径，零滚值）。
3. **其余哈希钉册 grep 现读对表**＝全 tests/ 面 grep `h_view`＋comfy_gateway 整文件现算哈希钉＝除 parity P1 外**零持 h_view 函数体/整文件哈希钉**（consume_legs `H_PROMPT_PIN` 只钉 h_prompt 段＝零染）＝随滚面恰一枚（parity P1）✓。

## 四、复跑读数（完工窗·anaconda 基座·读数落 `.scratch/TK-OPS-VIEWSTAT-20261220-1/rerun-*.txt`）

| 册 | 读数 | 口径 |
|---|---|---|
| termdom_rename（全册） | **230 / 0** | 票面预期「230/0 或增量」恰中＝G-V4 全族恒等＋T-0 路由册（/comfy/view 在册）零染 |
| comfy_split_parity | **55 / 0** | P1 comfy_gateway 新钉 `487334dc` PASS＝滚钉兑现 |
| viewstat_passthru（新册） | **11 / 0** | 先验红两格翻绿 |
| facade_route_arm | **12 / 12** | 涉 /view 门面路由臂邻面 |
| qryledger | **15 / 15** | 涉 /comfy/view qf 打标面 |
| consume_legs | **17 / 17** | 含 h_prompt 段钉（零染直证） |
| gate_registry | **8 / 8** | route_prefixes /view 门面 |
| p5gate_samecard | **25 / 0** | 邻面 |
| switchctrl | **23 / 0** | 邻面 |
| registry_consume | **52 / 0** | 邻面 |
| taskerr | **18 / 0** | 邻面 |

零新增红 ✓。

## 五、F 系逐格

- **F-1 夹具级三态**＝V1a（200+body→200＋body 逐字节恒等）／V1b（404+0B→404）／V1c（403+富体→403＋富体逐字节恒等）＝先验红在册→完工全绿 ✓；
- **F-2 生产现效候装载窗**＝本窗零进程动作＝8080 门面现腿仍旧码（该格现读应仍 200 红）＝现效候换码窗装载＝归主理（遗留 §六）；
- **F-3 邻面零触＋钉随滚**＝h_upload 对照先例 `status=r.status` 源面在场（V4a 绿）／h_history 零触（diff 面恰一 hunk 落 h_view 邻域）／路由册零动（V4b＋termdom T-0 绿）／comfy_gateway 哈希钉随滚＝parity P1 一枚滚＋termdom G-V4 零触恒等 ✓；
- **F-4 码面零端口字面**＝载荷纯 status 透传零新增字面；夹具面上游基址零端口数字 ✓；知会债（#3 线程回帖）＝主理面。

写域一行：本窗改动面＝`gateway/plugins/comfy_split/comfy_gateway.py`（载荷）＋`tests/selftest_viewstat_passthru.py`（新钉册）＋`tests/selftest_comfy_split_parity.py`（P1 随修）＋`.collab/returns/engineer/RTN-TK-OPS-VIEWSTAT-20261220-1-v1.md`（本件）＋`.scratch/TK-OPS-VIEWSTAT-20261220-1/`（临时工作物＝票 §四在册落位）＝**恰 ⊆ 租约写域**。票面四字段零触／账本零手写／`docs/**` `.archive/**` 仓根 `tests/` 真源跨发布判据文件零触（parity 册在 `tests/` 租约内＝随修钉为票 §三 F-3 白纸点名义务）✓。

## 六、遗留

1. **生产级 404 现效候换码窗装载＝归主理**（F-2＝落盘≠现效＝8080 现腿至换码窗前仍 200+空体形制）；
2. content_type 回退 `"image/png"` 腿＝票面白纸如实保留（上游 ct 空时门面仍报 image/png＝status 已真值化＝伪装面收窄未绝＝如需二次清算另票）；
3. #3 线程 Q5 承诺兑现知会＝主理面回帖（F-4 知会债）；
4. 回退＝git revert 一枚＝comfy_gateway blob 回 `2ee272ef`＋parity P1 钉随滚回＝字节级回承诺态（新钉册可留＝其 V1b/V1c 两格将如实翻红＝先验红态自然复现）。

## 七、投递前对账槽行＝不适用申明

本回执零引用 claim 登记表（claim-commitment-governance templates/claim-register.md）实例件内主张＝如实申报缺槽行不适用（CACHEON／SENTCHECK／P5GATE／SETPATHDEF 先例形制沿宣）。

## 八、sentcheck 预检读数行

｜`C:/ProgramData/Anaconda3/python.exe tests/acceptance/sentcheck.py --target .collab/returns/engineer/RTN-TK-OPS-VIEWSTAT-20261220-1-v1.md`｜**exit=0｜域=不入域**（命名面与内容形制两路皆不命中＝回执件不入闸域沿册）｜BLOCK=0 NOTE=0｜用词面命中=0｜射程面在场=是｜查重面(号段级重复=0·关键词级复现=0)＝落笔窗现跑｜改动面（.md）＝本回执一枚＝MANIFEST/CHANGELOG 不归本席（归主理收口另腿沿派工令）＝码面 .py 不入 sentcheck 扫描集（沿 SENTCHECK 册枚举行口径）。

——回执尾注：回流四型＝**完成型**；一票一新鲜实例＝本窗单实例零并行；禁检索自救＝本窗零外部检索（上下文全取自票面＋仓内现读）；零 commit／零走账 ✓。
