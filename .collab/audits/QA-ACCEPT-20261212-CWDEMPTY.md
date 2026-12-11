# QA-ACCEPT-20261212-CWDEMPTY · DEF-QA-20261211-CWDEMPTY（P2）修后独立小验收判词

- 日期：2026-12-11 · 席位：QA（沈得严）· 载体：租约段＋B5 · 验收档＝缺陷票修后小验收（票 §三验收面全量独立现跑）
- 对象：DEF-QA-20261211-CWDEMPTY 修复 · 功能件 commit `b9493a0`（HEAD 现读）← 开工锚 `c84d826`
- 票真源＝`.collab/tickets/DEF-QA-20261211-CWDEMPTY.md`（sha256 现算 `04b8d7eea85e08f5a92f59124e819ef9ae9fbd7987093e2bc3498663f41ca639`＝§五修订笔后工作区现态·修订前态 sha256 `ecec99b39d11e3ca87f5376a91368baccfeb08f7559c7efcbd5b393642314982`·本席出票·票内 §三＝本验收判据定义处）
- 对照件（非判据）＝`.collab/returns/engineer/DEF-QA-20261211-CWDEMPTY-return.md`（sha256 现算 `c402a6d1be2185e391d07117ac0c92aed45afad694ecc9f307af36b5a31878f1`）
- 独立验收申明：本席全部关键断言自行现跑（五套 selftest 全套现跑＋**自搭 E 臂真机实拉起夹具**（与工程席夹具不同码不同端口）＋自写偏差直探针＋diff 面现算＋编码直探针＋回退五态自写探针），未照抄回执读数。全程 git 只读（log/diff/show/status），零 git 写。夹具与读数留证＝`.scratch/QA-CWDEMPTY/`（测毕清理登记见 §六-4）。

## 一、关键待核＝工程师席呈报规格偏差（§⑤黄）独立裁定

**裁定＝偏差成立·可接受·票面措辞修订登记（修票权归 QA·代码零改）。** 三段独立实证：

### a) 票 §三-1 字面形 `via_script["cwd"] or HERE` 确会崩＝坐实【本席自写最小直探针】

探针 `.scratch/QA-CWDEMPTY/probe_deviation.py`（现跑）：
- `read_proxy_launch(cfg_无proxy_launch键)` → **None**（键缺失＝默认直起路态＝生产现势天天在走这条·主理回退后无键现状沿册）。
- 对该 None 态求字面表达式 `vs["cwd"] or HERE` → **`TypeError: 'NoneType' object is not subscriptable`**（读数逐字在册）。
- `--launch-cmd` 分支 `via_script` 初始化＝None（launch_ledger :673 现读）＝同崩面。

＝字面形在 via_script=None 态必崩。票 §四「缺省直起路由字节对等」边界＋票 §三-2 补锁＋在册回退六锁＝按字面改则同判红＝**票两验收项按字面互斥成立**，工程席呈报属实。根因＝票 §三-1 转引 DF S-1 原文语境为「via_script 在场时」的字段级 or，票面未写 None 态守卫＝票面措辞缺陷（本席出票时疏漏·如实登记），非实施偏差性质问题。

### b) 守卫形三态语义正确＝坐实【launch_ledger 直调＋Popen shim 捕获 kw】

现跑读数（shim 捕获 popen `cwd` kw）：
- None 态（无键）→ cwd kw＝`D:\Projects\token-ledger-proxy\gateway`＝**HERE** ✓（且 cmd＝直起路由 `[sys.executable, collector_proxy.py, --config, …]` 字节对等）
- 合法 dict 缺 cwd 键（→ read_proxy_launch 返回 `cwd=""`）→ cwd kw＝**HERE** ✓（本票缺陷修本体）
- `cwd=""` 显式态 → cwd kw＝**HERE** ✓
- 有效 cwd 相对值 → cwd kw＝`expand_path` 展开值**原样**入 popen（eq 期望展开路径 True）＝OPS-1212 真机锁不回归 ✓

### c) 偏差可接受性判定

实施形 `(via_script["cwd"] if via_script else HERE) or HERE`＝None→HERE（字节对等）∧ ""→HERE（缺陷修）∧ 有效值原样＝三态全覆盖＝对 cwd 字段收敛到 launch_guarded :451／launch_engine :726 的 or 语义同族（该两点 svc/cwd 恒非 None 故字面 or 在其处成立，本处 None 态真实存在＝形制差异有据）。**代码无需回字面形；修票面措辞即可**→已随修票权登记于票 §五（append 笔）。

## 二、验收清单逐条读数（八条·全 PASS）

1. **闭集＝PASS**：`git diff --name-only c84d826..b9493a0`＝**恰好两文件**＝`gateway/ledger_watchdog.py`＋`tests/selftest_watchdog.py` ⊆ 允许集 ✓；diffstat＝watchdog `+1 −1`（单行改点）／selftest `+76`＝与回执 ② 对合。
2. **改点现读＝PASS**：:698＝`"cwd": (via_script["cwd"] if via_script else HERE) or HERE,` ✓；:695-697 注释述 "or HERE" 形制意图（见 §三黄-2 如实登记）；read_proxy_launch/cmd 选取/std/邻面零触（diff 单行坐实）。
3. **E 臂独立复现＝PASS【本席自搭夹具·非工程席夹具】**：`.scratch/QA-CWDEMPTY/earm_run.py` 自写 listener＋GBK bat＋config `proxy_launch={"cmd":["cmd.exe","/c","<绝对bat>"]}`（合法 dict·**无 cwd 键**＝票 §二 E 臂形制）；throwaway **19244**／锁 **43994**（预扫 free）。`python gateway/ledger_watchdog.py --config … --port 19244 --lock-port 43994 --cycles 2` 实跑 → **`E-ARM port_up(19244) -> True`**；看门狗日志 `relaunch issued: pid=9060 cmd=['cmd.exe','/c','…qa-abs-start.bat']`＝bat 路由真拉起。＝修前可用形制（3f67ee1 可用）修后恢复可用＝回归修复实路证。测毕 listener pid taskkill／端口/锁复扫 `post-cleanup port_up=False/False` free ✓。
4. **五态回退仍绿＝PASS【自写探针＋全套现跑双证】**：探针直调 `read_proxy_launch` 五态＝键缺失／非 dict／cmd 非 list／空 cmd／空串 token → **全部 None**（FIVE-STATE ALL NONE: True）；None 态经 launch_ledger 直调 → cmd＝直起路由＋cwd＝HERE 字节对等读数在册。全套 selftest_watchdog 内既有回退锁六枚（no key→direct cmd/cwd identical／non-dict／cmd non-list／empty cmd／blank token／broken key→direct route）本窗全绿在场 ✓。
5. **五套现跑＝PASS**：
   - watchdog：`python tests/selftest_watchdog.py` → **48 passed, 0 failed**／exit 0（基线 44＋新 4 只增；新锁段 `proxy_launch empty-cwd direct proof` 两枚＋`abs-bat no-cwd-key real launch (nt)` E 臂＋cleanup free 两枚＝具名全绿）。
   - proxy：**93/93 PASS**／exit 0。
   - monitor：**78/80**／红集具名＝{`ext.json optional key gate_at only`，`ext.json without a fresh push carries neither gate nor gate_at`}＝{gate_at×2} ⊆ 允许集 ✓。
   - gateway_status：**15/18**／红集具名＝{GS-2, GS-4, GS-5} ⊆ 允许集 ✓（旧红案沿册·对开工快照零增长）。
   - registry：**6/6**／exit 0；daily_report：**15/15**／exit 0。
6. **编码锁＝PASS【直探针】**：ledger_watchdog.py＝noBOM＋CRLF 1024／LF-only 0／loneCR 0 ✓；selftest_watchdog.py＝noBOM＋CRLF 578／LF-only 0／loneCR 0 ✓。
7. **在岗零扰＝PASS**：验收前 netstat 实扫＝8080 LISTENING PID **6396**／8787 LISTENING PID **44288**；验收后复扫＝8080 PID **6396**／8787 PID **44288**＝逐字一致；全程零 taskkill／零重启（本席仅 kill 自产夹具 pid 34032）。throwaway 全线复扫（19122/43982/19120/43980/19180/43988/19231/43991/19244/43994/19080/19090/43976）＝**0 枚监听**（free）✓。
8. **GATEWAY_VERSION 零 bump＝PASS**：`grep -c rev17u gateway/collector_proxy.py`＝**1** ✓；`git diff b9493a0 -- gateway/ledger_watchdog.py tests/selftest_watchdog.py` 空＝工作区对该两文件与 HEAD 零差 ✓（collector_proxy 不在 diff 面＝bytes 零触）。

## 三、红黄计数

- **红＝0**：票 §三 验收四项（改点／补锁／五套零增长／编码锁）＋票 §四边界（回退字节对等／邻面零触）＝全部 PASS。
- **黄＝4（登记项）**：
  1. **票 §三-1 措辞偏差＝已裁定可接受＋票面修订登记**（§一全程＋票 §五 append 笔）＝本席出票时措辞疏漏如实登记，非实施问题。
  2. :695-697 注释字面仍为 `via_script["cwd"] or HERE`（未括守卫形）＝注释与代码字面差居 bce2090 已存在（当时代码为三元形＝差更大），修后代码含 `or HERE`＝注释意图描述相符＝不构成违例，登记备查（后续如触该行可顺手补守卫字面）。
  3. monitor {gate_at×2}／gateway_status {GS-2,4,5} 旧红案沿册＝对开工快照零增长成立。
  4. CHANGELOG／MANIFEST 登记笔＝主理代记沿册（本席不判笔面，读数供用：watchdog 44→48／E 臂 19244/43994 本席独立复跑读数在册）。

## 四、签结语

**PASS＝建议收口 DEF-QA-20261211-CWDEMPTY（P2）。** 核心主张逐条独立现跑坐实：①:698 守卫 or 形落地＝"" 态落 HERE＝WinError 123 缺陷修本体（直证锁＋本席探针双证）；②回归 E 臂真机恢复＝本席自搭夹具（绝对 bat＋无 cwd 键＋throwaway 19244/43994）实拉起 port_up True＝修前可用形制修后可用；③回退安全面字节对等＝五态探针全 None＋直起路由 cmd/cwd 现读对等＋在册六锁本窗全绿；④闭集两文件／五套零增长／编码锁／在岗零扰／GATEWAY_VERSION 零 bump 全绿；⑤规格偏差独立裁定＝字面形必崩坐实（None→TypeError 直探针）＝守卫形为唯一同时满足票 §三-2＋§四 的实施形＝**可接受**，票面措辞已按修票权修订（不改代码）。

## 五、哈希链

- 票真源 sha256 `04b8d7eea85e08f5a92f59124e819ef9ae9fbd7987093e2bc3498663f41ca639`（§五修订笔后工作区现态现算·修订笔＝本席修票权落票 §五·修订前态 `ecec99b3…` 在册）
- ← 工程席回执 sha256 `c402a6d1be2185e391d07117ac0c92aed45afad694ecc9f307af36b5a31878f1`（现算）
- ← 功能件 `b9493a0` ← 开工锚 `c84d826`（HEAD 现读＝b9493a0）
- ← 上游：OPS-1212 主档判词 `.collab/audits/QA-ACCEPT-20261212-CONTITLE.md`（本票出票源）
- ← 本件 sha256＝见落盘实算（随投递消息报值）

## 六、投递前对账与纪律回执

1. 投递前对账槽行＝**不适用**：本判词不引用 claim 登记表实例件内主张（全部锚点＝本仓代码现读＋本席现跑读数·沿 CONTITLE 判词先例口径）。
2. 验收全程 git 只读：零 commit/checkout/reset（仅 log/diff/status）。
3. 真机臂全程 throwaway（19244/43994）＝未触在岗 8080/8787（PID 前后 6396/44288 一致实扫在册）；测毕自产进程清理＋端口/锁复扫 free。
4. 夹具落位＝`.scratch/QA-CWDEMPTY/`（probe_deviation.py＋earm/ 夹具＋earm_run.py）＝票面要求测毕清理：判词落盘＋回报后由本席 rmtree 清理（清理前判词已录全部读数＝留证不依赖夹具残存）。
5. 跨席经主理：未与产品/架构/工程直连。
6. 本席自产面＝`.collab/audits/` 本判词＋`.collab/tickets/` 票 §五修订笔（修票权在册）＋`.scratch/QA-CWDEMPTY/`＝写域在册。
7. 机械锁绿≠验收绿申明：被验面含真机拉起结果类＝判词以本席真机取证（E 臂 port_up 实扫＋看门狗日志行实录）为输入，未以 selftest 绿凑签。

—— QA 席（沈得严）· DEF-QA-20261211-CWDEMPTY 修后独立小验收判词 · 2026-12-11 · 全程 git 只读＋独立现跑。
