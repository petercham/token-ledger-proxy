# 完工回传（回流四型＝完成）TK-UNIGW-MMDINT-20261214-1 工序①转递叶四刀链（M-B→M-C→M-D→M-E）

- 席位＝engineer（工程席·一票一新鲜实例＝eng-mmdint）·回流时戳＝2026-12-14（施工笔当轮）
- 票面真源＝`.collab/tickets/TK-UNIGW-MMDINT-20261214-1-mmd-kernel-integration.md`（167 行·active·票体四字段零改＝如实申报）
- 租约对钉＝leases.jsonl 2026-12-14T13:56:37Z 笔·lease hash `b7a1d43be93899dd41a900651d764922aae9045dd8833ea4d503809ce8d39e3b`·countersign `architect:d9dd11e6ab8683f1`·path_globs＝["gateway/plugins/**", "tests/**"]
- 起笔现读＝ANCHOR 现读＝`61c08bee6c53cf5bd49fe012f2a99adec5dcfe7c`（＝派工文书指定 61c08be 系·M-A 登记笔顶＝零前进）；起笔跟踪面零脏（三枚 archive/config-bak/ untracked＝租约写域外＝零触碰零 add）
- 转递源冻结面对表＝插件仓 `comfy-split-gateway` 派工文书指定钉 `1d3f4076c0c07094b6f012f6d5e46a3d19bec7a4` 现读存在＝HEAD `c6bc92a` 系顶（1d3f407 为 HEAD 祖先✓）＝`git diff 1d3f407..HEAD -- gateway/` **空**＝15 枚源面零漂移＝SUPPLYOBJ-MMD-BODY-v1 格一钉值逐枚现算对表 15/15 恒等（全量 sha1 展开值见下）
- claim 登记表零引用＝投递前对账槽行不适用＝如实申报（票 §五白纸）

## 一、四笔 commit（每刀一笔·不 push）

| 刀 | commit | 写面（diff-tree exact） |
|---|---|---|
| M-B | `c6055124be33f821d942e503cd3fcdd7bf9a14bb` | comfy_split/{env.py, profile.py, stage_timing.py}＋parity 册开册（STAGE=1） |
| M-C | `9c538741b1e4fbb1855b4823951102a3a6e8ea59` | comfy_split/{cond_split, split_graphs, split_rules, safety_lines}.py＋{tiers, weights, safety_lines}.yaml＋parity 册 STAGE=2 |
| M-D | `0a629f8d49fc777ce4d0bf1a69fbf07c2c36e463` | comfy_split/{plugin_declaration.py, plugin_declaration.json, keyauth.py, facade_keys.example.json}＋parity 册 STAGE=3 |
| M-E | `1cdb9af970022d0b90fc4ba9bf246696c16f1ae0` | comfy_split/comfy_gateway.py（5128 行整体逐字·零拆刀零删节）＋parity 册 STAGE=4 终态 |

subject 前缀〔TK-UNIGW-MMDINT-20261214-1〕＋〔M-x〕段位标＋Refs 三钉（SUPPLYOBJ-MMD-BODY-v1／countersign d9dd11e6ab8683f1／票 §②子刀表段位）照登＝零 at-sign。

## 二、复制法与 blob 恒等自证（逐刀双验＝落盘 hash-object＋暂存面 ls-files --stage）

复制＝`git -C <插件仓> show 1d3f4076…:gateway/<f> > <主仓落位>`（管道落盘＝零手改）；每刀落盘后 `git hash-object` 现算对钉＋commit 前 `git ls-files --stage` 暂存面 blob 复验＝两闸全过＝**15/15 零不匹配零擅改**。全量钉值（＝SUPPLYOBJ 格一短哈希全量展开＝本席开工轮插件仓现读直证）：

```
comfy_gateway.py      fc0336326fcca356a0023b0c251e69ee3bb94074 /5128
env.py                b01a7843156dcedf1cc8f0b3489c08529aee44ce /140
profile.py            ee1cc9e87f0f69ca8b80ef5c1f6aa8502fcad1c9 /168
stage_timing.py       82121a0158af494e1a1d1a88b5431851d1393afa /262
cond_split.py         7ad97257a3484bae9024ac7d7b57855d50735b68 /382
split_graphs.py       884ff9230d45497764430039f2cc2bcf2724d749 /224
split_rules.py        795d8e06fb0b797f16a7c21cc4712f28aab0714a /544
safety_lines.py       b6078682badecf06f503a3393ce82eaaaf84e1f5 /369
plugin_declaration.py 9dba5a815c39c16e55b440d14b6d403abe8ac648 /434
keyauth.py            4d39522632a034904942068779fa8595ebdc30c6 /165
plugin_declaration.json aebab42d0190c1ffc11507f5844506a6c429b6f5 /137
gateway_tiers.yaml    4fb235333ca13db7535ebc8356874aa59faa9211 /50
gateway_weights.yaml  f7f73f8e907f39da0221425879b98b0b196da069 /103
gateway_safety_lines.yaml bf8a4b890fb27ef15b25a3a950e875f312cd17d1 /187
facade_keys.example.json  a400b2cc14116374e5ea1b4786b857e1e80872b9 /4
```

换行面白纸＝源 15 枚零 CRLF（grep 现扫）＋本仓 `core.autocrlf=true`＝工作面落盘可能转 CRLF 而**入库 blob 恒 LF 恒等钉值**（ls-files --stage 直证）＝parity 册 P1 腿 raw/CRLF 归一双态并收＝钉的是 blob 面。

## 三、parity 守卫册终态读数（tests/selftest_comfy_split_parity.py）

`python tests/selftest_comfy_split_parity.py`＝**STAGE=4 终态＝51 passed, 0 failed, exit 0**（两解释器复跑同绿＝主仓 python 3.13.14＋测试解释器 `C:/Work/ComfyUI-cu130/python/python.exe`＝COMFY_SPLIT_PY env 可覆写）。格数构成：

- **P0 目录闭集格 ×1**＝comfy_split/ 现面恰 15 枚（missing=- extra=-＝多一枚少一枚皆红）＋`__pycache__/` 点前缀零计；
- **P1 逐枚 blob 恒等格 ×15**＝现算 sha1("blob <len>\0"+内容) 对表全中；
- **P2 import 闭包格 ×30**（10 枚代码叶 ×3 腿）＝AST 级 import 根 ⊆ stdlib ∪ {aiohttp, yaml} ∪ 随迁兄弟叶名（offlist 全 -）＋内核名册 14 名零命中＋import 语句形禁用 token 零命中——白纸防混直证＝本体 :2588 注释面 prose 提及 keys_pull／keyauth.py :15 申报性零触注＝非 import 引用＝AST 面零命中直证（P2 只查随迁面＝内核消费面反向臂归 G8 节点4 另一臂）；
- **P3 行为等价基线格 ×5**＝解释器在场钉＋py_compile ×10 绿＋yaml/json 装载解析 ×5 绿（cu130 环境 yaml/json）＋本体 import 面拉起直证（模块级 `safety_lines.load_required()`＋env 四腿全过＝IMPORT_OK）＋**`comfy_gateway.py -h` argparse exit 0 直证**（main() :5026 有 argparse＝票面「若 main 有 argparse 则 -h exit 0」臂成立）。子进程环境钉＝COMFY_ROOT/GATEWAY_WORK/GATEWAY_PROFILE 全指系统 temp＝零仓内落盘＝顺带直证 env 层 env 键覆盖腿在岗（工序③ M-F launch 面值依赖此语义）。

M-E 六格⑥具名锚点随迁在场直证＝h_ws :3150-3151（`web.WebSocketResponse`）／门 ws 代理 :4434（同款）／bridge supervisor 段 :2251 起（`_bridge_supervisor` 常连形制 fail-soft 注释白纸）＝blob 逐字恒等＝行号与票面值天然恒等。

## 四、G2 diff exact 读数（ANCHOR..HEAD）

`git diff --name-only 61c08be..HEAD`＝恰 16 枚＝`gateway/plugins/comfy_split/**` 15 枚＋`tests/selftest_comfy_split_parity.py` 一枚＝exact 成立零越界。逐刀面：四笔 diff-tree 各仅触本格写面＋parity 册（票 G2 子刀臂「各笔仅触 comfy_split/**＋parity 册」逐笔绿）。

## 五、禁动面与插件仓零写自证

- 主仓内核禁动面 HEAD blob 恒等现跑＝gate_registry `bdf90652`／hook_registry `d66a46bd`／keys_pull `daa6c772`／observability_container `a7a335ac`／ledger_watchdog `d37e1fb2`／collector_proxy `86995707`／plugin_registry `324e91c5`／plugin_bootstrap `c6dad5dc`＝票开端读数八枚全恒等（S-1/S-2/S-3 归主接线笔＝本席四刀零触）；
- config.json／docs/**／.collab/**（票面与 DECISIONS）零触；host 树零触；
- 插件仓全仓只读＝本席零写零 commit＝回流时 HEAD 复读 `c6bc92a` 与开工轮同值（1d3f407 冻结钉在祖先链在岗）。

## 六、如实呈报面（零阻塞·三件登记）

1. **票面「配置面 6 枚」对位更正沿 M-A 件在册**＝转递配置面恰 5 枚（keys_pull 不入转递面＝SUPPLYOBJ 格一白纸）＝本席按 15 枚闭集施工与件内清单恒等＝非票面歧义新发现＝照登沿册；
2. **本票四刀写集不含 CHANGELOG/MANIFEST**（票 §②写面 exact 零含＝沿 OBSFIX 先例登记归主理收口笔）＝本回执件沿 DAYPROC/OBSFIX host 记账先例＝untracked 落 `.collab/returns/engineer/` 不随施工笔 commit；
3. **M-E 行为等价全套件（插件仓 facade_* 对主仓副本跑）归节点4/主理窗**＝票 §②M-E 行「插件仓 facade_* 行为等价套件对主仓副本跑＝行为等价回执」＝插件仓 tests 面跑主仓副本需跨仓夹具面＝本席 P3 落基线格（py_compile＋装载＋import 拉起＋argparse）＝全套件臂随节点4 呈请排窗；
4. 求助包零发＝全程零授权外阻塞；同类失败零连发在册；票体四字段零改；commit 零 amend／零 --no-verify／不 push。

（完工回传·完成型·完）
