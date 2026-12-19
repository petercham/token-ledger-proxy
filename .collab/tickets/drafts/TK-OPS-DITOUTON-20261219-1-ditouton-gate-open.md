# TK-OPS-DITOUTON-20261219-1 — comfy_split 载体三 ditout_cache 开闸（declaration 换值随滚）（维护票·微档·施工票通道）

## 票头（登记区）

- 票 ID：`TK-OPS-DITOUTON-20261219-1`
- 票名：开闸＝载体三开关换值随滚——`plugin_declaration.json` 一枚 `ditout_cache.value` false→true（`ditout_cache_cap` 节零动＝走自动派生＝现读坐实见 §②-1 附注），随滚 termdom 载体三格族三格改判开闸态读数＋flip-back 回切自证格两枚新增＋parity P1 钉滚更
- 票型：**维护票（微档·施工票通道）**——开关换值＋守卫册随修，零新增功能面、非缺陷修复
- 落位说明（起草席如实注）：主理指令模板路径＝`.collab/tickets/drafts/`＝与布局原则（过程件一律居 `.collab/`）相符＝零违例（CACHEON 票头落位违例请改案型不复用）；本件沿本仓 drafts 先例落位。
- 缘起＝载体三收口登记白纸候排在册：`收口登记-TK-FEAT-DITOUT-20261219.md` §一 :10「J-1＝declaration 出厂 ditout_cache false／ditout_cache_cap 0（开闸另笔沿 CACHEON）」＋§五 :47「现网生效须换码＝归四段部署独立票闸（8080 现载旧码）」＋§六 :59「开闸读数轮随窗核＝cap 册（64 条目/8GiB）对大 latent 体积（架构交付签 f185e861 latent 体积册数未推演观察在册）＝开闸另笔 OPS 薄票时随票核」；CACHEON 先例＝两载体开闸 159fc24 案型（开闸＝value 换字面＋termdom 改判＋P1 滚钉三件形制逐字沿）。本票承接"另笔"载体＋完成 §六 随票核义务。
- 开闸合法性四支柱（现读在册不复述证据链）：①收口登记白纸"开闸另笔候排"在册；②手段类归主理自决不呈拍（CACHEON 收口条款沿）；③载体三载荷 74d17f1 已入主干（九腿＋两分叉＋declaration 两枚附挂节出厂 false/0＝收口登记 §三在册）＝机制体在场只欠总闸；④cap 保持 0＝走自动派生 `max(0, min(盘可用−4GiB 安全垫, 8GiB))`＋64 枚条目界独立常量＋store 前置拒存降级不撑盘（§②-1 附注代码面现读坐实）。
- 开端读数（起草席当轮实跑）：ANCHOR＝`99dc2cb`（`git rev-parse --short HEAD`）；`git status --porcelain`＝`?? nul`（仓根未跟踪杂物＝收口登记 O-4 清洁窗候办＝不入本票写域不碰）；declaration（`gateway/plugins/comfy_split/plugin_declaration.json`）现值＝`ditout_cache:false`（:127-129）／`ditout_cache_cap:0`（:130-132）＋两载体开闸态 `cond_cache:true`／`reflatent_cache:true`／cap 两节 `0`（:115-126＝CACHEON 159fc24 开闸态在岗）；工作树 raw 态（CRLF）sha8＝`fe1a48df`＝git canonical LF 态 blob sha1＝`98a243f6f05deb01c56513a810272bad34060ccb`（`git ls-files -s` 链上值＝parity P1 钉现值 :227 三方对等吻合）；本仓 `core.autocrlf=true` 在册（LF 态钉沿先例）。现网在场（只读）：8080 网关主进程＝pid 45900（anaconda python·`gateway/collector_proxy.py`·PowerShell `Get-Process` 现读 StartTime＝12/18/2026 20:38:19）；comfy 实例 1101/2001/3001 三腿 LISTENING（pid 60096/46504/61160）。
- 起草席位／修票权席位：架构席（维护票→架构席修·架构基线表注「修票权＝票类作者权」在册）
- 修订记录：**v1**（初稿；本票放行前零施工）

### 通道判定登记

直修档不适用逐条核：①无被戳破的失败主张（出厂关闸＝J-1 甲案按设计在场＝非缺陷）；②零新增功能面；③需守卫册随修（验收面改判）；④单点开关换值属灰度动作。四枚不贴合直修＝**走维护票（轻量工作分支·载体施工票通道·通道五类口径不变·准入四判据）**；未达判据转流程变更票重审（架构基线 §17 维护票词条＋§12.1⑦在册）。

### 微档入界自证签（三判据自证段）

1. **声明闭集文件数＝4**（`gateway/plugins/comfy_split/plugin_declaration.json`、`tests/selftest_termdom_rename.py`、`tests/selftest_comfy_split_parity.py`、施工回执 `.collab/returns/engineer/` 一枚＝登记面回执沿 CACHEON 回流先例；不含票本体）——≤5 微档阈值命中（CACHEON 三文件面入微档同族先例）。
2. **入线四词预核**＝本仓无该词表放行登记在册（沿 OPS-1211／CACHEON 先例）＝不适用申明一行。
3. **入档结论＝微档**；错判即红条款未触发申明。攒批枚数账＝不适用（单票）。

### 轻量维护准入四判据逐条自证（架构基线 §17 维护票词条：无 API 变更／无数据迁移／单域文件集／可逆回滚）

1. **无 API 变更**：declaration 形状两节零动＝只换 `ditout_cache` 节 `value` 布尔值（`ditout_cache`／`ditout_cache_cap` 两节节名与键结构字节级零动，仅一枚 `value: false→true`）；`plugin_declaration.py` `check_shape` 形状闸两式零触动（GD8-f/f2 夹具臂值不依赖＝现读 :2994-3007 断言形状不断言面值）；网关对外面（401 报文／端点闭集／capabilities 键面）零触；契约文档零触。
2. **无数据迁移**：缓存根 `cache/ditout_cache/`／索引册零预置＝开闸后首投自然建索引（索引册 mtime 守卫＋tmp+os.replace 原子写＋专属锁 `_DITOUT_LOCK`＝comfy_gateway :2493-2502/:2645-2652 现读在册形制）；索引版本键 `{"__v__":1}` 不合＝空索引全 miss 自然重演＝零迁移零清盘工序沿册。
3. **单域文件集**：写域恰三处＝comfy_split 插件域 declaration 一枚＋tests 判据真源两册（termdom／parity）＝单域闭合，无邻面外溢（回执落位 `.collab/returns/engineer/`＝登记面另腿沿册）。
4. **可逆回滚**：回退＝`ditout_cache.value→false` 另笔＝declaration 字节级回出厂承诺态（LF 态 sha 回 `98a243f6…`＝P1 钉随滚回）＝GD-c2 出厂态「A 图字节级不变＋缓存根零触」承诺态复现；flip-back 两枚自证格白纸「开关单点可回切 false＝回切即字节级回 G-D4 承诺态」＝回切后改判格读数复位。

（灰度判据读取＝票内声明字段＝§④节本体，不现场裁量；decision-pack 装配核对面沿册。）

## ①写域（租约候实例化·三 glob）

```
gateway/plugins/comfy_split/plugin_declaration.json
tests/**
.collab/returns/engineer/
```

租约段候架构签注由 B2 实例化（租约签注唯一生产权在册）；`docs/**`、`.collab/` 其余登记面、代码域其余（`split_rules.py`／`comfy_gateway.py`／`plugin_declaration.py` 零入写域＝机制体零触＝G-D6 哈希钉零回改）、`.archive/**` 零入写域。MANIFEST／账本随滚＝登记面沿册另腿不入本票代码写域。

## ②施工判据（三件）

1. **declaration 换值**：`ditout_cache.value` false→true；`ditout_cache_cap` 节字节级零动；其余全节字节级零动。换行态沿现文件＝git 内 LF 态纪律沿先例（`core.autocrlf=true`＝入库 LF＝P1 钉按 LF 态现算）。**改后 LF 态 blob sha1 预测值（起草席构造性预演＝git show 现值单处 `value: false→true` 换字面＝替换命中计数现算＝1）＝`da5f2bab387647de169c06ab9e95a4aed31c09e5`（raw CRLF 态预测 sha8＝`030893a8`）**——预测值只作票面预期对注，P1 钉随滚值＝施工轮落盘后现值现算（先例口径＝「载荷后现值现算滚更」＝CACHEON 票面预测命中案型沿）。
   **cap 随票核（收口登记 §六随票核义务兑现·代码面现读勿猜坐实）**：`ditout_cache_cap.value=0`＝**自动派生态非无界**——`ditout_cap_face()`（comfy_gateway :2556-2603）读该节＝非负整数闸（0 合法＝自动派生态＝内核 §5.2）；`ditout_effective_cap()`（:2617-2627）＝`cap>0` 用配置值／`cap=0` 派生 `max(0, min(盘可用−DITOUT_SAFETY_PAD_B, DITOUT_MAX_TOTAL_B))`；常量册现读（:2487-2491）＝`DITOUT_TTL_S=259200`（72h）／`DITOUT_MAX_ENTRIES=64`（条目数界＝sweep ③ 独立常量**不经 cap 节**）／`DITOUT_MAX_TOTAL_B=8589934592`（8 GiB 静态护城河）／`DITOUT_SAFETY_PAD_B=4294967296`（4 GiB 安全垫）；store 前置检查（:2730-2752）＝free < 待存＋4GiB →先回收→复读→仍不足→拒存降级一行具名归因 `ditout refuse-store`＝任务面零扰动。＝**cap 节保持 0 语义成立**（沿用常量册缺省派生＝与两载体 CACHEON 开闸态 cap=0 同制）；大 latent 体积观察（架构交付签 f185e861 册数未推演）＝本票核结论＝**不预调**（票面白纸沿 DITOUT 施工码注 :2485「单枚 latent 体积大于载体一/二维度＝容量实态候开闸后读数另宣＝本票不预调（YAGNI＝cap 可配沿册）」）＝随开闸后首周观察臂三载体合采读数归登记面另腿；若读数示需显式枚数＝另笔换值薄票沿册。
2. **termdom 载体三格族随修（三格改判＋flip-back 两枚新增＝只增不减律 198→200）**：
   - **三格改判开闸态读数**（逐格现读定位）：`GD-c0` :2412（declaration 值钉：「factory values false/0」→「开闸态 value=true 在场／cap 0 零动」）／`GD-c1` :2417（真装载腿热读：`ditout_switch_face() is False`→`is True`＝开闸态在场零 monkeypatch）／`GD-c2` :2428（行为现路格：出厂态「A 图字节恒等＋缓存根零触」→开闸态 ab 真值路读数＝首投 miss→A/D 照常提交＋缓存根一枚 `facade_dfp_<fp>.latent`＋索引一行＝沿 K-c :1073 改判形制逐字）。**格名保持不改**＝G-D 命名点名臂（:3033 载体三 48 枚点名）零回改；点名臂新格入册沿 G-L4 形制＝开工轮随改核认。
   - **flip-back 回切自证格两枚新增**（沿 CACHEON K-c/GL-c flip-back 案型＝夹具垫点＝GD-a 系 monkeypatch 同制）：①ab 路＝「GD-c2 flip-back False (ab-path)：`ditout_switch_face` 垫 False→A 图字节级回现路＋ditout 缓存根/索引零触（单点回切＝字节级回 G-D4 承诺态自证）」；②tsplit 路＝「GD5 flip-back False (tsplit-path)：垫 False→T/D/B 现路字节恒等＋ditout 缓存根/索引零触（G-D4 出厂臂 tsplit 分支补全自证＝GD5-1/2/3 夹具 true 驱动格零触不动）」。
   - **零触动清单（只增不减律沿册）**：D 系指纹十六格（纯函数零依赖申报面值）／GD-a/GD-b/DS-2 行为格（夹具垫点驱动）／GD5-1/2/3（夹具 true 驱动）／GD7 回收七格＋场景二/三（夹具驱动）／GD8-f/f2 形状闸（断形状不断面值＝现读坐实）／G-D6 零触 40 枚＋新落 10 枚哈希钉（代码域零触＝钉零回改）／G-D8 注入号四臂／G-D9 话术三词格＝全零触动。
3. **parity P1 钉滚更**：:227 钉 `("98a243f6f05deb01c56513a810272bad34060ccb", "M-D")` → 滚施工轮现值（预测 `da5f2bab387647de169c06ab9e95a4aed31c09e5`），随修口径注带旧→新对注 `98a243f6→da5f2bab（预测·施工现算为准）`；注释体例沿 CACHEON/DITOUT 随修注先例（rev-CACHEON :217-221／rev-DITOUT :222-226 双态并收沿本册先例＝raw CRLF 态预测 `030893a8` 随注）。

### 完工判据（机械面·G 系草拟）

- **G-T0 换值面值三面**：改后 declaration 现读＝`ditout_cache.value=true`／`ditout_cache_cap.value=0`／其余全节字节级零动（diff 恰一行 value 字面）；
- **G-T1 现值三方恒等**：链上 blob sha1＝工作树 LF 归一现算＝parity P1 新钉（预测 `da5f2bab` 施工落盘现算为准）；**装载腿面差异白纸**：现网 8080 旧码无 ditout 装载腿（现读直证见 §③）＝开闸态三方恒等＝链上/工作树/守卫册三面对齐，装载腿真读改判随换码后复验（换码窗另票）；
- **G-T2 cap 语义在册**：`ditout_cache_cap=0`＝自动派生态＝§②-1 附注代码面现读逐值在票＝完工不新增 cap 面值＝常量册零触；
- **G-T3 守卫册绿**：termdom 全绿＝两解释器恒等（`anaconda 3.11.5`＋`C:/Work/ComfyUI-cu130/python/python.exe 3.13.11`）＝三格改判＋两枚新增后计数 ≥200 只增不减；parity **55 passed / 0 failed**（P0 计数恰 **16** 不变）；switchctrl **23/0** 复跑坐实＝控制面热读面零扰动；
- **G-T4 话术红线承接**（收口登记 §五话术契约沿）：三词（省重编 VAE／必然免／结果缓存）本票回执与登记面零正面表述＋命中率不承诺＋宣「命中返回上次产出物」口径承接＝GPU 非严格位级确定＝同 key 重烧产物可微差白纸沿册。

## ③生效面界定

- **mtime 守卫热读＝换值落盘即生效不需重启**：`ditout_switch_face`＝(mtime_ns,size) 守卫 declaration 热读＝命中一次 os.stat 零开零解析＝热改随下一守卫拍生效 ≤5s（comfy_gateway :2506-2552 形制现读在册＝沿 CACHEON 勘正口径＝8080 装载腿热读面）。
- **开闸对现网零现效（现读直证在册）**：现载 8080＝pid 45900（`gateway/collector_proxy.py`）StartTime＝12/18/2026 20:38:19（PowerShell `Get-Process` 现读）＜ ditout 机制体入场笔 `74d17f1`（12-19 03:34:15）＝该进程装载码面早于机制体＝旧码无 ditout 消费臂——直证＝开工锚前代码树现读 `git grep -c -i ditout 32665b8 -- gateway/plugins/comfy_split/comfy_gateway.py gateway/plugins/comfy_split/plugin_declaration.json`＝**exit 1 零命中**（32665b8＝12-19 03:00 走账笔、其码树即 74d17f1 前在场态⊇12-18 20:38 装载面）＝换值对现网＝无消费臂在场＝**无害空转零现效**（预期态非缺陷）。
- **开闸笔与换码序无关两立白纸**：换值先→换码后新码启动即读现值 true＝开闸就位；换码先→换值后经 mtime 热读 ≤5s 生效。换码窗＝归四段部署独立票闸（收口登记 §五白纸＝本票零触该窗＝非换码票）。
- **开闸≠收益承诺**：即时可命中面＝桥面 ab/tsplit 17 枚（收口登记 §五口径逐字承接不外推）；H3 专属 AVLatentCache 桥路径＝沿 H3LATENTBRIDGE（a7d7ea3f）前置候办不混账。
- 观察臂转登候排：开闸后（换码后）首周 ditout 命中／拒存降级／保温体积读数＝收口登记 §六首周观察臂三载体合采承接面（真实投图任务在场时采＝应采直证清单 ditout 命中 legs 无 A 行一枚），归登记面另腿不入本票写域。

## ④灰度／回退判据（票内声明字段）

- 开闸即灰度起点：cap=0 自动派生水位（`max(0, min(盘可用−4GiB, 8GiB))`）＋64 枚条目界＋四界回收＋store 前置拒存降级＝容量面自限不撑盘（§②-1 现读形制）。
- 回退＝`ditout_cache.value→false` **另笔**＝declaration 字节级回出厂承诺态（LF 态 sha 回 `98a243f6…`＝P1 钉随滚回）＝GD-c2 出厂态承诺面复现＝flip-back 两枚「单点回切＝字节级回 G-D4 承诺态」自证闭环。
- 回退不需重启＝同一 mtime 热读面（沿 §③）。

## ⑤排程与备注

- 排程＝候排（不堵任何在途链）；放行窗＝主理放行拍（手段类归主理自决不呈拍沿 CACHEON 收口条款）。
- **候裁清单＝无**：cap 面值一枚经 §②-1 现读坐实＝`ditout_cache_cap=0`＝自动派生缺省语义成立＝不预调不呈拍沿宣（若主理欲给显式枚数＝另笔换值薄票）；除此之外本票零候裁点。
- 投递前对账槽行＝不适用申明：本票面未引用 claim 登记表实例件内主张（沿 CACHEON／SENTCHECK「不适用如实申明」先例）。
- 起草席零 git 写零账本零租约＝draft 落盘即止；租约签注／开票笔／MANIFEST 随滚＝候主理走账另腿。

（维护票·微档 draft v1·完·候放行窗）
