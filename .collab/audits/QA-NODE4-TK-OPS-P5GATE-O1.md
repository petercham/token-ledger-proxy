# QA-NODE4-TK-OPS-P5GATE-O1 — 节点4 独立验收判词（TK-OPS-P5GATE-O1-20261219-1·aux 卸记无条件化·维护微档）

- 验收席位＝software-team-qa（节点4 fresh 眼·未参与本票实现＝独立验收合法·本席单实例＝同席多实例核查零并行）；窗＝2026-12-19；独立复跑＝零抄回执
- 被验物＝commit **ec49dd272b1aca5f72b198c924f414a63542bdab**（HEAD 现读＝ec49dd2）；改动三枚 blob 链上现算（`git ls-tree ec49dd2`＋工作区 `git hash-object` 双路对拍恒等）＝`comfy_gateway.py` 改前 `c541d2dac62e…`→**`b8b8f7538fd7d7f14292fe11d167305063e781ee`**／`selftest_p5gate_samecard.py` `52db71bc…`→**`6bab9e63…`**／`selftest_comfy_split_parity.py` `2aae3fa2…`→**`19c2d13e…`**＝三枚链上值与工作区现算值字面恒等✓
- 票面＝`.collab/tickets/TK-OPS-P5GATE-O1-20261219-1-aux-release-unconditional.md`（现读全文在岗）；回执＝`.collab/returns/engineer/2026-12-19-P5GATE-O1-完工回执.md`（引用不重开）
- 开窗锚＝HEAD `ec49dd2`（载荷提交即 HEAD＝链上现读）；`.collab/ledger/states.json` 现读＝`TK-OPS-P5GATE-O1-20261219-1 → state 4` ✓；`git show ec49dd2 --stat`＝四件＝三码文件＋回执一枚＝**闭集** ✓；`git status --porcelain` 开窗＝空＝清洁窗（仓根 `nul` 杂物沿册不入写域）
- 解释器两基座在册＝anaconda 3.11.5（`C:/ProgramData/anaconda3/python.exe`）＋ComfyUI-cu130 3.13.11（`C:/Work/ComfyUI-cu130/python/python.exe` 版本行现读印证）；会话缺省 python 不入读数沿册

## 逐格判词（G-0～G-5＋话术纯度·全部本窗现跑现算）

**G-0 两解释器存量恒等＝PASS**
anaconda＋cu130 两跑四册恒等＝p5gate **25/0**＋parity **55/0**（「P0 closed-set exact (stage=4, expect 16 files)」PASS＝**missing=- extra=-** 恰 16 在岗）＋termdom **225/0**＋switchctrl（邻面）**23/0**；四册末行 `RESULT: N passed, 0 failed` 两解释器字面恒等 ✓。

**G-1 P-8a 直证格（验收格①）＝PASS**
p5gate 全绿＝**24→25 格**（`RESULT: 25 passed, 0 failed`×两解释器）＋P-8a 格名 grep 在场（册内 :518 现读命中）＝改后读数行 `marked=True threw= marks=[]` 现跑明取（挂记清空＝O-1 滞留面销案直证）。
**先验红逻辑独立复现＝PASS（本席不复用回执读数，自搭复现窗）**：本窗取 `ec49dd2^` 版 `comfy_gateway.py`（`git hash-object` 现算＝`c541d2da…` 与票 §事实面②面值字面等✓）＋改前包目录副本落 `.scratch/TK-OPS-P5GATE-O1/pkg_pre/`，改后新册（6bab9e63）sed 改指 PKG 后对改前码两解释器现跑＝**24 passed, 1 failed**，红格恰 P-8a、读数行 `marked=True threw= marks=['aux-hotflip-pid-8a']`＝挂记滞留直证＝与回执 §二先验红登值**字面吻合**✓＝「改前码此格必红」逻辑成立性独立复核兑现。
**夹具语义独立审＝PASS**：现读 `p8_hotflip_release()`（6bab9e63 册 :499-522）＝夹具真触 `cg._aux_gate_mark`/`cg._aux_gate_release` 本体（零 mock 零替身）＝`set_switch(True)`→挂记→`marked` 在册断言→`set_switch(False)`（热翻＝`_SCG_SWITCH_CACHE` 置 None 腿沿 :124-131 先例）→`release`×2→断言 `not cg._AUX_GATE`（清空＝销案直证）＋同 job 再释放 pop 幂等零抛臂；臂尾 `set_switch(True)`＋`reset_state()` 状态收束零染邻格；`main()` 挂载一行＝p1-p7 函数体 diff 面零触＝**只增不减律**直证（现 24 格零回改复跑绿）。

**G-2 parity 滚钉恒等（验收格②）＝PASS**
P1 钉现值＝`b8b8f753`（册内跑读数行 `PASS P1 blob pin comfy_gateway.py b8b8f753` 明取）＝与 `git hash-object` 落盘现算＋链上 ls-tree 三路字面等✓；P0 恰 16 不变（零新文件）✓；diff 面＝恰 P1 一行滚值＋rev-P5GATE-O1 随修注节（承票号）＝P1 其余钉（json/py）零触读数在册（447421e4/58c4029a 在场）✓。

**G-3 termdom 四钉零滚（验收格③）＝PASS**
termdom **225/0** 全绿＝四钉现值直过（`_lane_worker` 7476f929…／`_run_h3` 4c767009…／`tsplit` d08c73e5…／`_ab_leg_b` 05f58e6d…）；`git diff --name-only ec49dd2^..ec49dd2`＝四件名单内**无 termdom 册**＝该册零触直证（连随修注都零触＝四钉面值未动）✓。

**G-4 diff 面恰一 hunk＋邻函数段哈希零改（验收格④）＝PASS**
- `git diff -U0 ec49dd2^..ec49dd2 -- gateway/ | grep -c '^@@'`＝**恰 1**＝hunk `@@ -3869,3 +3869,5 @@ def _aux_gate_release(job):`＝落 `_aux_gate_release` 函数体邻域（改前 3867-3874 区间±）✓；
- hunk 内容独立现读＝恰删 `if not samecard_switch_face():`＋`return` 两行（§②-1 唯一删面）＋docstring 一行展开为五行（§②-2 允许面＝三要素①卸记无条件化②OFF 恒态零差／唯一行为差＝目标窄窗③pop 幂等安全均在岗）＝**逻辑行零增删**（判定行两删零新）＝守卫删除与 docstring 随修同处一 hunk＝如实；
- **段哈希本窗独立现算**（沿 termdom `_body` 切片口径＝`.scratch/TK-OPS-P5GATE-O1/qa_seg_hash.py` 一次性核验件＝改前 blob／改后 blob／工作区文件三份各跑）＝对拍票 §事实面⑥锚面值逐枚 HIT：
  - `_aux_gate_mark` = `af72457f…5639` 改前改后**恒等** ✓（挂记侧守卫保留直证＝函数体现读 `samecard_switch_face` 守卫＋job/pid 缺位守卫均在岗）
  - `samecard_switch_face` = `ee214200…86d1` **恒等** ✓
  - `_samecard_gate_conflict` = `7c8644b6…27ca` **恒等** ✓
  - `_samecard_gate_note` = `04832597…6aa6` **恒等** ✓
  - `_aux_gate_release` 改前现算 = `580e78e7…0406`＝票⑥基线锚字面等✓；改后现算 = **`70d5e6122c3d08bb7c2fac622c642495d8f4692f66aabd371d78216b7640c920`**＝与回执随登值字面等✓（本票不预钉沿册）
- 四枚调用点位＝P-7a 现跑读数行 `marks=4 rels=4` 不变 ✓（该格绿即含此证）。

**G-5 禁重启硬门（验收格⑤）＝PASS**
本窗现跑 `Get-Process`＋`Get-NetTCPConnection`＝pid 五值 StartTime 与既有登记值**字面恒等**＝`60096`(2026-12-15 14:06:12)／`46504`(2026-12-18 10:56:22)／`61160`(2026-12-18 10:56:22)／`53688`(2026-12-16 03:37:48)／`45900`(2026-12-18 20:38:19)；端口归属恒等＝8080→45900／1101→60096／2001→46504／3001→61160／8787→53688；本席验收全程零重启零进程动作；生效随换码窗沿宣（第九笔随注候补入册归主理段＝禁现效外推＝现窗零收益承诺＝现网 45900 StartTime 早于载荷笔＝旧码在场白纸）。

**话术与纯度＝PASS**
- 「结果缓存」＝回执＋本判词域 grep 零命中口径沿册（回执现跑＝0）✓；
- **启停族独立 grep**＝`git diff ec49dd2^..ec49dd2 -- gateway/ tests/` 新增行内 `taskkill/start_runtime/Popen/subprocess/launch/restart/重启/启动`＝**零命中** ✓（O-2 口径防再发＝P-4 在册格现跑 `hits=[]` 同证）；
- 调试残留族（pdb/breakpoint/TODO/FIXME/HACK）＝diff 新增行零命中 ✓；
- 写面闭集＝`git diff --name-only` 四件（三 glob 内三枚＋回执一枚）＝**⊆ 票 §① 写域** ✓；
- P-8a 语义面补核（消费侧读码直证）＝`_samecard_gate_conflict` 信号②消费 `_AUX_GATE`＝滞留 pid 可致幻影顺延＝本修后 OFF 期释放腿无条件卸＝滞留面消除＝与票 §事实面②行为差闭集论证（OFF 恒态 pop 空转零差／ON 恒态守卫恒不触发零差／唯一行为差＝目标窄窗）对位成立；候裁清单＝无沿票直陈（删 mark 守卫破出厂逐字节现路＝不可采＝判定复核成立）。

## 红黄计数与结论

- **红＝0／黄＝0／缺陷＝0**；缺陷票不开（O-1＝benign 登记级销案对象＝本票即候办兑现＝零新缺陷面）
- 观察随登（如实注一行非问题项）＝G-4 hunk 内 docstring 展开新增四行字面上与 §②-1「无新行」措辞有语义张力＝§②-2 docstring 随修条款明文允许面＝逻辑判定行零增删＝合规直证非偏离——登记供签字席免疑
- **结论＝PASS 可签**＝节点4 独立验收通过＝**4→5 放行输入成立**（工程师交付签＋QA 审计签两枚签的判词输入在岗）；后续节点5/6 签不归本窗
- 回退可取可算沿票 §④＝`git revert` 载荷回退另笔＝comfy_gateway blob 回 `c541d2dac62e…`＋P1 钉随滚回＋P-8a 格随回（回退面该格回红＝如实）＝字节级回承诺态（本票无开关随码）

## 席位与投递行

- 投递前对账槽行＝**不适用申明**：本判词零引用 claim 登记表（claim-commitment-governance templates/claim-register.md）实例件内主张＝如实申报（CACHEON／SENTCHECK／P5GATE／SETPATH 先例形制＝票面 :14 申明沿宣）
- 临时工作物＝`.scratch/TK-OPS-P5GATE-O1/`（qa_seg_hash.py 段哈希核验件＋pkg_pre 改前码包副本＋qa_p8_pre.py 先验红复现册＋gw_pre/gw_head 两版码副本）＝判词落笔后**用毕自清**（目录整体删除＝随本回执）
- 本席零 git 写、零账本、零状态机、零改施工面；夹具/复现形制＝沿先例 import 模块跑夹具＋改前码副本包隔离复现＝未拉真服务未重启任何进程（G-5 现网五进程零扰动＝窗尾复核 pid 恒等）
- 受控查证＝本窗零外部仓检索（全部现读面居本仓票面／回执／码面／守卫册／链上 blob／现网进程只读＝锚点定位级＝无自选取证）；P3[未验证] 诚实申报沿席位卡
- 判词归签字席口径＝本件＝节点4 审计验收结论件（4→5 签字输入）＝节点5/6 判词不归本席自写

（判词体例＝逐格现跑值直陈·真源＝本窗 git/夹具/复现窗/PowerShell 现算；G 系面值↔票 §完工判据一一对位）
