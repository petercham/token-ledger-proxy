# TK-OPS-CACHEON-20261219-1 — comfy_split 两载体输入缓存开闸（switch 换值随滚）（维护票·微档·施工票通道）

## 票头（登记区）

- 票 ID：`TK-OPS-CACHEON-20261219-1`
- 票名：开闸＝缓存开关换值随滚——`plugin_declaration.json` 两枚 `cond_cache.value`／`reflatent_cache.value` false→true（cap 两节零动＝走自动派生），随滚 termdom 六格改判开闸态读数＋parity P1 钉滚更
- 票型：**维护票（微档·施工票通道）**——开关换值＋守卫册随修，零新增功能面、非缺陷修复
- 落位说明（起草席如实注）：主理指令模板路径 `docs/drafts/…` 与布局原则（过程件一律居 `.collab/`；`docs/`＝受保护区全域＝架构席明确不可写域）冲突＝起草席行使席位守则指出违例并请改定落位＝本件落 `.collab/tickets/drafts/` 沿本仓 drafts 先例（OPS-1211-KEYPULL／TK-OPS-SENTCHECK 同族体例）；若主理坚持 docs/ 路径，转正代写＝状态机脚本唯一合法写入形态，非席位直写。
- 缘起＝两载体收口登记白纸候排在册：`收口登记-TK-FEAT-CONDCACHE-20261218.md` :58「灰度开闸窗＝cond_cache.value→true＝另笔人工动作＝候载体二后现场水位现读再排（手段类归主理自决不呈拍）」＋`收口登记-TK-FEAT-REFLATENT-20261218.md` :43「开闸＝cond_cache.value→true／reflatent_cache.value→true＝另笔人工动作不入本票」＋:63「灰度开闸窗＝reflatent_cache.value→true（＋cond_cache.value→true 同勘）＝另笔人工动作＝候换码窗后现场水位现读再排」；MANIFEST 2.61／2.62 两票完结在册。触发实例＝主理试改 true 被守卫册拦下＝开闸合法性由收口白纸承接，本票承接"另笔"载体。
- 开闸合法性四支柱（现读在册不复述证据链）：①收口登记白纸"开闸另笔候排"两枚在册；②手段类归主理自决不呈拍（收口登记条款原文）；③comfy 分段 1101／2001 在岗＝收益窗口已开；④cap 保持 0＝走自动派生 `min(盘余−4GiB 安全垫, 8GiB)`＝拒存降级不撑盘（水位腿既有四界回收＋拒存面零触）。
- 开端读数（起草席当轮实跑）：ANCHOR＝`a9a5a15`（`git rev-parse --short HEAD`）；`git status --porcelain`＝`?? gateway/plugins/.work/`（未跟踪夹具面不入本票写域）；declaration 现值四节＝`cond_cache:false`／`cond_cache_cap:0`／`reflatent_cache:false`／`reflatent_cache_cap:0`（:115-126 现读）；raw 态 sha8＝`ced3885c`（CRLF 工作树）＝git canonical LF 态 blob sha1＝`b720d86c76dccf0e979ff505b31974699c99c60d`（parity P1 钉现值 :189）；本仓 `core.autocrlf=true` 在册（LF 态钉沿先例）。
- 起草席位／修票权席位：架构席（维护票→架构席修·架构基线表注「修票权＝票类作者权」在册）
- 修订记录：**v1**（初稿；本票放行前零施工）

### 通道判定登记

直修档不适用逐条核：①无被戳破的失败主张——主理试改被拦＝守卫册按设计咬合（预期行为非缺陷）；②零新增功能面；③需守卫册随修（验收面改判）；④单点开关换值属灰度动作。四枚不贴合直修＝**走维护票（轻量工作分支·载体施工票通道·通道五类口径不变·准入四判据）**；未达判据转流程变更票重审（架构基线 §17 维护票词条＋§12.1⑦「无 API 变更之轻量工作由维护票承接」在册）。

### 微档入界自证签（三判据自证段）

1. **声明闭集文件数＝3**（`gateway/plugins/comfy_split/plugin_declaration.json`、`tests/selftest_termdom_rename.py`、`tests/selftest_comfy_split_parity.py`；不含票本体）——≤5 微档阈值命中（同族先例＝OPS-1211-KEYPULL／OPS-1211-KEYSYM 五文件面入微档）。
2. **入线四词预核**＝本仓无该词表放行登记在册（沿 OPS-1211 先例）＝不适用申明一行。
3. **入档结论＝微档**；错判即红条款未触发申明。攒批枚数账＝不适用（单票）。

### 轻量维护准入四判据逐条自证（架构基线 §17 维护票词条：无 API 变更／无数据迁移／单域文件集／可逆回滚）

1. **无 API 变更**：declaration 形状四节零动＝只换 `value` 布尔值（`cond_cache`／`cond_cache_cap`／`reflatent_cache`／`reflatent_cache_cap` 四节节名与键结构字节级零动，仅两枚 `value: false→true`）；`plugin_declaration.py` `check_shape` 形状闸两式零触动；网关对外面（401 报文／端点闭集／capabilities 键面）零触；契约文档零触——`docs/backend-plugin-contract.md` 不含开关值语义（现读无该四节值面条款）。
2. **无数据迁移**：缓存根／索引册零预置＝开闸后首投自然建索引（索引册 mtime 守卫＋原子写＋专属锁＝两载体收口在册形制）；零存量数据面改形。
3. **单域文件集**：写域恰三处＝comfy_split 插件域 declaration 一枚＋tests 判据真源两册（termdom／parity）＝单域闭合，无邻面外溢。
4. **可逆回滚**：回退＝两枚 value→false 另笔＝declaration 字节级回出厂态＝G-K7／G-L7「出厂缺省 false＝现路字节级不变」承诺态复现；六格随修口径白纸「开关单点可回切 false」＝回切后改判格读数复位。

（灰度判据读取＝票内声明字段＝§⑤节本体，不现场裁量；decision-pack 装配核对面沿册。）

## ①写域（租约候实例化·恰三处）

```
gateway/plugins/comfy_split/plugin_declaration.json
tests/selftest_termdom_rename.py
tests/selftest_comfy_split_parity.py
```

租约段候架构签注由 B2 实例化（租约签注唯一生产权在册）；`docs/**`、`.collab/**` 登记面、代码域其余、`.archive/**` 零入写域。MANIFEST／账本随滚＝登记面沿册另腿不入本票代码写域。

## ②施工判据（三件）

1. **declaration 换值**：`cond_cache.value` false→true＋`reflatent_cache.value` false→true；`cond_cache_cap`／`reflatent_cache_cap` 两节字节级零动；其余全节字节级零动。换行态沿现文件＝git 内 LF 态纪律沿先例（`core.autocrlf=true`＝入库 LF＝P1 钉按 LF 态现算）。**改后 LF 态 blob sha1 预测值（起草席构造性预演＝git show 现值仅两节 value 换字面）＝`8f2a7347bafe034074f0969fe22516b669e8a1e3`（raw CRLF 态预测 sha8＝`d2148463`）**——预测值只作票面预期对注，P1 钉随滚值＝施工轮落盘后现值现算（先例口径＝「载荷后现值现算滚更」）。
2. **termdom 六格随修**（K-c0／K-c／K-c1／GL-c0／GL-c1／GL-c）：口径从「出厂缺省 false＝现路字节级不变」重写为「开闸态 value=true 在场＋开关单点可回切 false（回切即字节级回 G-K7／G-L7 承诺态）」＝六格改判开闸态读数。逐格现读定位：K-c0 :1046（declaration 值钉）／K-c :1060（tsplit 现路前缀字面＋缓存根零触）／K-c1 :1068（switch face 读数）／GL-c0 :1735／GL-c1 :1740／GL-c :1753（AB 现路字节恒等＋缓存根零触）。**格名保持不改**＝G-L4 载体一点名册（:2146 含 "K-c0"／"K-c1" 点名）零回改；K-c／GL-c 行为格内建 reset 后真装载腿驱动＝开闸后真值路读数改判（夹具 monkeypatch 面 K-a／GL-a 系零触）。K-a／K-b／GL-a／GL-b／GL-d／GL-f／G-K9／R 系／RS-a／RS-b 形状闸／只紧不松出口清单等其余 G-K7／G-L7 相关格**零触动**（只增不减律沿册）。
3. **parity P1 钉滚更**：:189 钉 `("b720d86c76dccf0e979ff505b31974699c99c60d", "M-D")` → 滚施工轮现值（预测 `8f2a7347bafe034074f0969fe22516b669e8a1e3`），随修口径注带旧→新对注 `b720d86c→8f2a7347（预测·施工现算为准）`；注释体例沿 REFLATENT 随修注先例（§②-4 开闸＝两枚 value 换字面＝其余节字节零动＝LF 态钉双态并收沿本册先例）。

### 完工判据（机械面）

- termdom 全绿＝两解释器恒等：`anaconda 3.11.5`＋`C:/Work/ComfyUI-cu130/python/python.exe 3.13.11`（六格改判后只增不减＝计数 ≥ 现基线）；
- parity **55 passed / 0 failed**（P0 计数恰 **16** 不变）；
- switchctrl **23/0** 复跑坐实＝控制面热读面零扰动；
- 守卫册其余族（proxy／registry 族）不咬 declaration 值＝不随修点名（开工轮现读复核一次，若出现预期外红＝停手回流不硬修）。

## ③生效面界定

- **mtime 守卫热读＝换值落盘即生效不需重启**：`cond_cache_switch_face`／`reflatent_switch_face` 均为 mtime 守卫 declaration 热读（comfy_gateway.py :2073-2083／:2380 形制在册）＝无换码窗／无门面重启依赖＝本票非换码票（沿 A-口径勘正 a9a5a15：换码窗实义＝C 网关主进程重启窗，本票零触该窗）。
- **开闸≠H3 受益**：H3 零命中白纸沿册（两载体收口在册）＝禁「省重编 VAE」话术红线沿册（REFLATENT 收口话术红线三词零命中口径承接）；本票回执与后续登记面禁该词组。
- **即时收益面**＝SeedVR2 图片族＋非 H3 族重复素材（cond 载体 T 腿摘除＋reflatent 载体 encode 摘除命中面＝两收口登记兑现面口径逐字，不外推）。
- 观察臂转登候排：开闸后首周缓存命中／拒存降级读数＝收口登记观察项承接面，归登记面另腿不入本票写域。

## ④灰度／回退判据（票内声明字段）

- 开闸即灰度起点：cap=0 自动派生水位（`min(盘余−4GiB 安全垫, 8GiB)`）＋四界回收＋拒存降级＝容量面自限不撑盘。
- 回退＝`cond_cache.value→false`／`reflatent_cache.value→false` **另笔**＝declaration 字节级回出厂态（sha 回 `b720d86c…` LF 态＝P1 钉随滚回）＝G-K7／G-L7 承诺态复现＝六格随修口径「回切即字节级回承诺态」自证闭环。
- 回退不需重启＝同一 mtime 热读面。

## ⑤排程与备注

- 排程＝候排（不堵任何在途链）；放行窗＝主理放行拍（手段类归主理自决不呈拍沿收口登记条款）。
- 投递前对账槽行＝不适用申明：本票面未引用 claim 登记表实例件内主张（沿 SENTCHECK 票呈拍族面「不适用如实申明」先例；sentcheck 闸件补装在册候排）。
- 主理指令中「现读依赖清单已钉死」六枚判红＋P1 钉失配读数与本席现读互证吻合（K-c0／K-c／K-c1＝G-K7 钉；GL-c0／GL-c1／GL-c＝G-L7 钉；parity :189 钉 b720d86c 咬 declaration LF 字节）＝票面②节三件恰承接全部判红面＝零预期外红申报前提在册。

（维护票·微档 draft v1·完·候放行窗）
