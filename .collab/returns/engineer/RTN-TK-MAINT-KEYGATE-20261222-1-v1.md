# RTN-TK-MAINT-KEYGATE-20261222-1-v1 — 施工回执（回流四型＝完成）

- 席位＝software-team-engineer-7（工程师席·柯会码·一票一新鲜实例）· 2026-12-22
- 票源＝`.collab/tickets/TK-MAINT-KEYGATE-20261222-1-key-gate-consolidation.md`（最终版票·主理人纠偏令后重读施工；第一版 CONSOLE 号作废）
- ANCHOR＝HEAD `27f24a1`（票头开端读数对拍一致）· 开工前置＝主理人裁决「在途过渡件 admin.js/admin.html/selftest_switchctrl.py S6b 随本票一并提交」＝本席 git status 现读确认三件 M 态在场＝与裁决相符＝未自行处置（随本票 commit 入链）
- 解释器口径＝`C:/ProgramData/anaconda3/python.exe`（3.11.5＋aiohttp/yaml 在岗＝六册与邻册复跑同谱系；miniconda 缺 aiohttp 不适跑＝如实登记）
- claim 登记表引用申报＝本回执零引用 claim 登记表实例件（全部主张挂仓内现码现读＋现跑读数＋票面/裁决件在册裁定）＝投递前对账槽行义务不适用＝如实申报沿各 RTN 先例句式
- 状态账本如实登记：states.json 无本票条目（迁移登记债沿册归主理 B2 面＝工程席不自改账本）
- 取证目录＝`.scratch/TK-MAINT-KEYGATE-20261222-1/`（d1-d6/g4/final-grep 逐判据读数件随附）

## 一、改动文件清单＋逐文件哈希（git hash-object 口径·施工后现值）

| 文件 | 改动摘要 | 现值哈希 |
|---|---|---|
| `gateway/plugins/comfy_split/comfy_gateway.py` | 插件闸退役腿：auth_key_middleware 函数定义整删＋middlewares 挂点退（序余两枚注册序零动）＋四别名绑定（_keys_load/_key_fp_from_headers/_keys_shape_ok/_keys_path）随退役消解（import keyauth as _keyauth 绑定保留＝测试册夹具面 cg._keyauth 消费恒在）＋main() 归因横幅一行＋rev-KEYGATE 退役登记注释落 _build_app 尾（零受钉邻域） | `05e966f2d86e4a152d89cfb89529194b3ad61f15` |
| `gateway/collector_proxy.py` | 聚合腿免 key 直调：_agg_plugin_ledger/_agg_credentials 两函数整删（含 docstring 内 GATEWAY_RAW_KEYS/plugin_agg_key_file 字样随退役消解）＋_aggregate_plugin_domains 删 cred 取数腿＋headers dict(cred) 改 {}＋退役登记注释块 | `adc0e24405f7362d73ea5dab7fe38ac1ac6560d2`（3317 行） |
| `docs/product-requirements.md` | 第 23 条整条改写＝「生成域路由与鉴权分界」票面 §②-5 替换文本照誊＋旁注 `<!-- rev-TK-MAINT-KEYGATE-20261222-1 -->`；第 59 条恒等零触 | `53d0e7c747a96a2754c1faceb1054346f706d233` |
| `tests/selftest_switchctrl.py` | S3a/S3h 无 key 判据滚新（直通语义）＋S3e key_fp=None 挂值缺位不猜＋S3f 行数随动＋S3 夹具 key 册写面退役（零闸语义）＋call 缺省 headers {}＋册头 S3 描述随滚 | `975eb220e21d030757c2d2714d98f2f4c475e87c` |
| `tests/selftest_comfy_split_parity.py` | PINNED comfy_gateway.py 钉滚更 9af97f36→05e966f2（随修注随登）；keyauth.py 钉 e5e7468c 恒等零滚（§②-3 零改直证）；plugin_declaration.py 钉 58c4029a 恒等零滚（§②-4 GATEWAY_WORK 不摘除判定） | `9ce1e013b7bf4ec6171d0615fe4363847ccd048b` |
| `tests/selftest_termdom_rename.py` | T5 格无 key 判据滚新（直通 200 具名出包零 401）＋册头 T-5 描述随滚；G-V4/VA-1 十四枚函数体哈希钉全恒等零滚（_vq_abody 选段终止律纳入紧邻注释＝两枚历史注释块原文保恒等 rev-KEYGATE 登记注释另落零受钉邻域＝实测 14/14 恒等） | `6b93f7df19a89562026e5d3ca76ccde6693a8b8d` |
| `tests/selftest_facade_route_arm.py` | F4 格无 key 判据滚新（route-miss 404 具名零 401）＋册头 F-4 描述与 key 册夹具注随滚；F1/F2/F3 其余格零触 | `d5653daeb4f2589caa143c8354c189af6938fc02` |
| `tests/selftest_registry_consume.py` | R4a 格无 key 判据滚新（直通 200 受理经准入链零 401）；R4b/R4c 其余格零触 | `f664e882eb20ef3f8148df731ade4e738b978a72` |
| `tests/selftest_consume_legs.py` | C8 钉 collector_proxy 滚更 37d9dc50/3376→adc0e244/3317（随修注随登）；其余四枚钉恒等零触 | `f33fe0b0395bbdb68cea280a6c92179bab600b44` |
| `gateway/plugins/comfy_split/admin/admin.js` | 开工前在途过渡件（rev-AGGKEY 校验按钮）＝主理人裁随本票一并提交＝本席零触一字 | `d0a501b374bd28a01cc8157c036324d6600d669a` |
| `gateway/plugins/comfy_split/admin/admin.html` | 同上＝主理人裁随本票一并提交＝本席零触一字 | `18ec5fac17247b7ec2e067d0271b0d1f0a680794` |

零触恒等直证（哈希现值对表票面禁动面）：`gateway/plugins/comfy_split/keyauth.py` = `e5e7468c0bb268ab18a1a86b44ab7be776e4b962`（恒等）；`gateway/plugins/comfy_split/plugin_declaration.py` = `58c4029ae823aca7e793b5f81c7b9f87eb5f4bb1`（恒等）；`gateway/keyauth.py`/`ledger_watchdog.py`/`gate_registry.py`/`plugin_registry.py`/`plugin_bootstrap.py`/`env.py`/`profile.py`/`split_rules.py`/`monitor/**`/`config.json`/`config.json.example`/`data/**`＝git status 零差分直证。

## 二、载荷摘要（按票面 §② 规格逐条）

1. **§②-1 插件闸退役**：`def auth_key_middleware` 全仓零命中（grep -c = 0）；`_build_app()` middlewares 序余两枚 `[profile_refresh_middleware, door_routing_middleware]` 注册序零动（4-C g routing innermost 白纸保持）；`_KEY_ATTR`/`_key_denial`/`_key_reject_row` 缓拆保留；main() 段横幅一行「standalone form is legacy, key gate retired with consolidation」在位（grep -c = 1）；三处 `_KEY_ATTR` 消费点（:836/:4409/:6595·原 :6641 随行移）挂值缺位＝None＝行键缺位不猜沿制零变。
2. **§②-2 聚合腿免 key 直调**：两函数定义零命中＋`cred = _agg_credentials(cfg)` 零命中＋`dict(cred)` 零命中＋headers 改 `{}`（:1337）；config 键 plugin_agg_key_file（config.json:312）退役标注＝数据面登记（本回执 §四-2）；GATEWAY_RAW_KEYS env 注入面随函数退役自然消解（全仓零代码消费者直证）；内核闸族 _auth_ok/key_identity/_AUTH_ALLOW/_PROBE_ALLOW_ROUTES/_gate_dispatch/_gate_account 零触（key_identity 四枚调用点计数恒等＝4；git diff 零命中）。
3. **§②-3 keyauth.py 零改**：哈希恒等直证（上表）；插件册退役标注＝数据面登记（§四-2）。
4. **§②-4 GATEWAY_WORK 键评估**：判定不摘除（票面起草轮实证照纳：env.work_dir() 为计量/审计/缓存共同载体）＝plugin_declaration.py 零触＝parity 钉零滚。
5. **§②-5 PRD 改写**：替换文本照誊＋旁注票号；:59 恒等（git diff 零命中「内核/插件射程分立」行）。
6. **§②-6/8/9/10 测试滚值**：S3a/S3h/T5/F4/R4a 五格同口径滚新＝「无 key → 直通具名（200/400/404），零 401」候选面值（理由见 §三）；S3e key_fp 源＝None 挂值缺位不猜（缺位不猜律＝内核闸承载前过渡期如实登记，key_fp 记账链改内核承载候另刀）。
7. **§②-7 parity 滚值**：comfy_gateway 钉 9af97f36→05e966f2；keyauth/plugin_declaration 两钉恒等零滚。
8. **§②-11 C8 钉滚值**：collector_proxy 37d9dc50/3376→adc0e244/3317。
9. **§②-12 过渡件随动说明（主理人纠偏令第 1 条裁示口径）**：admin.js 校验按钮零改→fetch 调用位不变→S6b 钉零滚值（现势判据保留＝开工前在途改动原样随票提交）；校验按钮语义随内核闸（收归后 `/comfy/ports` 带 key 校验对象归内核闸统一鉴权＝按钮零改语义自然随主册）＝候另刀或用户裁退役。
10. **§②-13 回执与取证落位**：本件＋`.scratch/TK-MAINT-KEYGATE-20261222-1/`。

## 三、测试通过数（施工前基线／施工后复跑·anaconda 谱系）

**票面点名六册（D-6）**：

| 册 | 施工前 | 施工后 |
|---|---|---|
| selftest_switchctrl.py | 23/0 | **23 passed, 0 failed** |
| selftest_comfy_split_parity.py | 55/0 | **55 passed, 0 failed** |
| selftest_termdom_rename.py | 230/0 | **230 passed, 0 failed** |
| selftest_facade_route_arm.py | 12/0 | **12 passed, 0 failed** |
| selftest_registry_consume.py | 52/0 | **52 passed, 0 failed** |
| selftest_consume_legs.py | 17 green/0 red | **17 checks, 17 green, 0 red** |

**扩围回归十四册（邻面恒绿或随动·全绿）**：bridgecid_gateface 11/0、extenum_passthru 32/0、preview_bridge 9/0、taskerr 18/0、viewstat_passthru 11/0、wsequiv_passthru 26/0、p5gate_samecard 25/0、gateway_status 35/35、keybook_tool 19/0、qryledger 15/15、registry 6/6、watchdog 95/0、plugin_registry 53/0、meter_exit 6/6 格 PASS。

**meter_exit exit=1 如实登记（非码面红）**：六格判据全 PASS；exit 1 系测试自清 `.scratch/TK-METEREXIT-SYM-20261212-1/guard` 目录被本会话环境安全策略拦截（SAFE_DELETE_BULK_CONFIRM_REQUIRED 删除请求被拒）＝环境层非码面层＝该册走内核 collector_proxy HTTP 面与插件闸零涉＝与本票改动零因果。

**selftest_proxy 邻面读数如实登记**：现值 97/98 PASS，唯一红格＝keydist ③-7 编码守卫 MANIFEST.md 项（MANIFEST.md 属禁动面·BOM 状态非本票所能改）＝git stash 对拍 HEAD 基线 96/98（红格含同项＋一现网时态格）＝本票零因果（本票未触 proxy 被测面；内核闸族四枚调用点计数恒等直证）。

**S3a/S3h 新判据面值选择理由（票面两候选择一）**：选「无 key → 直通具名（200/400/404），零 401」候选。理由＝①内嵌形制下插件进程内 handle_request 零闸语义是收归后的真实语义，直通判据直证退役本体（闸退＝无 key 不再被插件侧拦截）；②「夹具面注入内核闸 mock 验 401」候选验的是内核闸语义＝内核闸恒等沿用零改（票面 §②-2 禁动面）＝mock 验之属重复建设且内核闸 401 语义已由内核侧测试册（meter_exit G3/proxy 族）承载；③直通面值全具名可机械判（admin 写面 200 受理／prompt 空图 400 具名／admin 页 200／status 200／view 裸径 404 route_not_registered／generate 200 受理）。

**S3e key_fp 源处置**：原取插件闸挂值 `fp = cg._keyauth.fp_of(key_raw)`；收归后插件闸挂值腿退役＝`_KEY_ATTR` 挂值缺位＝None＝审计行 key_fp=None（缺位不猜律沿制）＝判据滚为 `key_fp is None` 并如实登记「key_fp 记账身份源改内核闸承载或退役」候另刀（票面 §①-3 目标 3 的过渡期形态＝行键闭集零扰动判据 D-5 恒等直证不违）。

## 四、数据面退役标注登记（§①-6/§②-3：登记即可·删除与否候用户·零删）

1. **config 键 `plugin_agg_key_file`**（config.json:312＝`data/comfy-split-leg/.agg_key` 供件路径）：随 `_agg_credentials` 退役＝零代码消费者（全仓 grep 直证）；`.agg_key` 文件现读零存在（RTN-AGGKEY-20261221-1 在册＝裸 key 三路穷举不可恢复）＝收归后该供件面死结自然消解＝无需运维供件。config.json 本体零触（删除与否候用户）。
2. **插件册 `data/comfy-split-leg/gateway_keys.json`**：现读 6 枚 fp8（2818a2b4/355d4460/3cf17374/4e4127cb/86bb2283/f6d9412f·全为联调窗/配供 key）＝插件侧自持查集源挂点退役后零运行时消费者（聚合腿免 key 直调＋插件闸退役）＝退役标注在册；文件零删（data/** 零触直证·删除与否候用户）。

## 五、验收判据自证（票面 §③ D 系全机械·逐条取证件随附）

- **D-1 插件闸退役在位**：`grep -c "def auth_key_middleware"` = 0（退出非零）；middlewares 注册序面零 auth_key_middleware 字样（`.scratch/.../d1.txt`）；
- **D-2 横幅归因在位**：同件 main() 段字面 grep -c = 1（:7157·`.scratch/.../d2.txt`）；
- **D-3 聚合腿零凭证直证**：两函数定义零命中＋cred 取数腿零命中＋dict(cred) 零命中＋headers {} 在位（:1337·`.scratch/.../d3.txt`）；
- **D-4 PRD 条文改写在位**：:47 三要件（「生成域路由与鉴权分界」/「插件不另设 key 闸」/旁注票号）grep 各 = 1；:59 恒等（git diff 零命中·`.scratch/.../d4.txt`）；
- **D-5 行键闭集零扰动**：`_metering_submit_row`/`_metering_close_row` 两函数体 sha256 对 termdom 册 :3698-3701 现值恒等（4144bf13…/b840c89b…零滚·`.scratch/.../d5.txt`）；三处 _KEY_ATTR 消费点缺位语义零变；三 handler 体（h_prompt/_registry_h_generate/h_admin_switch）HEAD 对拍恒等；扩面十四枚函数体哈希（G-V4 九枚＋VA-1 四枚＋_named_close_stub）全恒等；
- **D-6 测试全绿**：六册全绿（§三表）＋随动格面值与施工后码面一致；
- **D-7 现网零扰动**：本票零现网动作＝零进程操作（G-4 硬门自证·`.scratch/.../g4.txt`）；watchdog/五业务端口 pid 恒等与 nvidia-smi 在场集对拍＝QA 验收当拍现读义务（本席 nvidia-smi 只读查询在场集与起草轮在册读数同谱系＝无新增业务进程）；
- **F-1/F-2 现网验收判据＝换码装载后生效面**：本票零现网动作＝**F 系判据候换码窗复验**（禁为验收动现网＝票面白纸）；
- **G-4 硬门**：全程零 taskkill/零杀 pid/零启 bat/零重启宿主/零重启网关；nvidia-smi 只 --query-* 只读子命令；config.json 零触（git diff 空）；data/** 零删（git status 空）。

## 六、违例自查三自证

1. **写域自证**：改动恰落租约 path_globs 十一目（comfy_gateway.py/collector_proxy.py/docs/product-requirements.md/六册测试/.collab/returns/engineer/本件/.scratch/取证目录）＋开工前在途过渡件两件（admin.js/admin.html＝主理人裁随票提交＝本席零触）＝域外零写（git status 全量核账直证）；deny 面（gateway/keyauth.py/ledger_watchdog/gate_registry/plugin_registry/plugin_bootstrap/插件 keyauth.py/env/profile/split_rules/data/**/monitor/**/config.json.example/仓外 ComfyUI-cu130）零触；
2. **票体四字段零回改**：票面正文零触（architect 臂 path_glob＝已落件零改）；
3. **硬门自证**：零现网进程操作（施工命令面零 taskkill/杀 pid/启 bat/重启在册）；零 commit 前 push（push 冻结沿主理）；完工 commit 前缀〔KEYGATE〕候主理排程（本席不自行 push）；同席多并发零＝本票单实例；MANIFEST 版本针随滚义务＝**MANIFEST.md 不在本票租约 path_globs＝域外零触＝如实呈报候主理裁**（沿 2.86/2.87 先例该针随完结收口笔走账面，归主理/收口席处置）。

## 七、遗留与边界（如实登）

1. **独立形制残壳**（main()/TCPSite 8189）服务面已退役但代码未拆＝登记级（横幅缓解已落＝裁决件 §六-1）＝代码缓拆另刀；
2. **key_fp 记账身份源**过渡期形态＝None 挂值缺位不猜（§三说明）＝改内核闸承载或退役候另刀；
3. **管控页 key 校验按钮**（admin.js rev-AGGKEY 过渡件）＝零改随票提交＝校验语义随内核闸（§二-9 登记）＝候另刀或用户裁退役；
4. **插件册/config 键退役标注**＝数据面登记在册（§四）＝删除与否候用户；
5. **F-1/F-2 现网验收**候换码窗复验（四段部署另闸＝L2 用户专属）；
6. **状态机迁移登记债**沿册归主理 B2 面。