# OPS-1214-NEEDLE 施工回执 v1（完工回传·完成型）

- 席位＝engineer-needle（新实例·一票一新鲜实例）
- 票＝.collab/tickets/OPS-1214-NEEDLE-version-needle.md（blob 5e4da3e4f45b015e569654be2a0c1a94cb2f71b1 开工现算对钉✓）
- 租约＝leases.jsonl 末行 efb0b4e8285805f94bfd6ae0165e7d73c42433fa8a55d90bd934fd82de64aebd（ts 2026-12-14T04:11:21Z／seat engineer／countersign architect:d9e6277ce46b2d72 对钉§五✓）
- 开工 ANCHOR＝8c88699（OBSFIX 施工笔＝链顶现读覆写开票轮 ab7a9ef）
- 完工笔＝7929ea3（唯一笔＝见 §六违纪登记）＝不 push（主理冻结）
- 脏面上岗读数＝四枚 untracked（OBSFIX 回执件＋archive/config-bak 三枚）＝零 tracked 脏面

## 一、V0 排程前置（开工当轮现跑·两处具名读数）

1. **主判据（rev-1 宽窗 N=12）**＝git log --oneline -12 于 ANCHOR 段内〔TK-UNIGW-OBSFIX-20261214-1〕施工笔字样＝**命中**（首尾＝ANCHOR 8c88699 自身）＝**过**。
2. **第二句并列判据（照登现值）**＝.collab/audits/ 现跑＝仅「票前复核-TK-UNIGW-OBSFIX-20261214-1.md」在场＝收口登记命名件候节点4 后落盘＝**此刻未落**＝按派工文书白纸「主判据命中即过·第二句如实照登」＝照登不入停手（O4 人检面两处＝本回执具名读数＋节点4 复跑消费）。

## 二、S-1..S-4 落点

- **S-1**＝gateway/collector_proxy.py :162 单行 replace＝GATEWAY_VERSION rev17y→rev17z＋行尾注释沿 GATE 先例句式追加「OPS-1214-NEEDLE: TK-UNIGW-CONSUME-20261214-1 族针随册 rev17y->rev17z＝消费腿接线载荷入针＝落裁挂账兑现＝OBSFIX 归因去重同瓶换码窗只开一次」。numstat **1/1**＝hunk 只含该行＝:939 读取腿零触。
- **S-2**＝tests/selftest_proxy.py 两 rec 随钉（六处 byte-precise replace 各恰一枚命中）：
  1. ④-8 keyauth law-verbatim 族：dict 两针行滚更（rev17s 退场→**rev17y 计数期望 0**＋**rev17z 计数期望 1**）＋:2684 断言段随滚＋:2672 注释链追加一行（OPS-1214-NEEDLE 版本针薄票＝族针随册 bump rev17y -> rev17z）。
  2. ③-8 keydist 族：_vneed 滚 rev17y=0／rev17z=1／fam=1（族计数形制零变）＋rec 描述行 rev17y pinned→rev17z pinned＋沿「needle follows the bump」先例句式追加「OPS-1214-NEEDLE 族针随册 bump rev17y->rev17z (needle follows the bump)」。
  3. 格名与总格数 **94 零变**（随钉非加格）直证＝两环境 94/94。
- **S-3**＝CHANGELOG.md 顶格 version-needle-17z 条目（一行摘要＋载荷对读＋换码窗工序注记）＝**BOM+CRLF 形制保持**（落笔后现跑：BOM=True 全 CRLF＝④-7 编码守卫 rec 复绿内含）。
- **S-4**＝MANIFEST.md 2.57 节（尾追 2.56 后·开工现读落号）＝**noBOM+CRLF 保持**（现跑读数同左＝③-7 六面编码守卫复绿内含）。

## 三、闸全表（全机械可判臂）

| 臂 | 读数 | 判定 |
|---|---|---|
| V0 | 两处读数见 §一＝主判据命中＋第二句照登 | 过（开工许可成立） |
| V1 主臂 | python 3.13.14＝**94/94 exit 0**（94 格计数恒等）；.venv 3.11.5＝**94/94 exit 0**（残窗清后复跑绿＝此前两红均系测试窗互撞＝占口进程具名甄清在册） | 绿×两环境 |
| V2 | git diff --name-only ANCHOR..完工笔＝恰五枚＝四枚 exact（collector_proxy／selftest_proxy／CHANGELOG／MANIFEST）＋随修枚 tests/selftest_consume_legs.py 具名（落裁 b 授权＝CONSUME 五枚先例同款） | 绿 |
| V3 | numstat collector_proxy＝**1 1**＋diff -U0 hunk 只含 GATEWAY_VERSION 一行 | 绿 |
| V4 | 禁动面 diff（gate_registry／plugin_bootstrap／plugin_registry／observability_container／keyauth／monitor／config.json／data／data-defs／docs）＝**空**（8c88699..HEAD 现跑 0 行）＋blob 恒等现钉＝bdf90652／c6dad5dc／324e91c5 原位＋observability **a7a335ac**（ANCHOR 现钉＝OBSFIX 载荷后新值＝开工现读为准沿派工白纸） | 绿 |
| V5 邻面 | selftest_observability_container **22/22**（去重后新基线入册）×两环境＋selftest_gate_registry **8/8**×两环境＋selftest_consume_legs **8/8**×两环境（随修枚滚针后全绿） | 绿 |
| V6 | 仓根受版本文件＝现跑 HEAD **12**＝ANCHOR 现跑 **12**＝恒等成立（票面钉值 11 系开票轮历史面差＝两值照登沿主理落裁白纸） | 绿（恒等对现跑） |
| 编码守卫 | ④-7（KEYSYM 族）＋③-7（keydist 六面族）两 rec 两环境复绿＝CHANGELOG BOM+CRLF／MANIFEST noBOM+CRLF／proxy／selftest noBOM+CRLF 直证 | 绿 |

## 四、随修枚登记（落裁 b 授权·CONSUME T4 先例形制）

- tests/selftest_consume_legs.py C8 第五枚 proxy 钉 feb2e9c9/2651→**86995707d0f4f3e8ba499ad7ab11ae4073043116/2651**（完工笔后 blob＝git hash-object 现跑现算＝非工作树预估）＋随修语义注一行具名（钉随 OPS-1214-NEEDLE 换码滚更＝零回改承诺对象＝合法滚更非弱化）＝其余四枚钉零触（observability 钉已由 684e99a 滚妥＝未重复动）＝行数 2651 不变（注释追加在 :162 行内＝行数零变）。
- 求助包两枚全程在册：①OBSFIX 载荷致 obs 两钉脱针＝落裁采(a) 归 OBSFIX 票链＝engineer-obsfix 684e99a 落链✓；②本票换码致 proxy 钉脱针＝落裁采(b) 授权本票随修＝本节✓。

## 五、跨席协作与进程面如实登记

- 测试窗互撞两次（均非本票 diff 因果＝preflight 直证具名）：①本席一次被取消试跑遗留残孩两枚（proxy-selftest-v_le6vyl 夹具）＝甄清；②OBSFIX 席 wt-verify 残窗＋qa-obsfix-accept 验收窗（obsfix-accept-8c88699）在飞＝经 engineer-obsfix 协调收口后复跑绿。生产 8080 两进程（22740/42748）全程未触。
- engineer-obsfix 互提 C8 proxy 钉脱针字样＝与本席求助包二同因合流＝在册。

## 六、违纪如实登记一枚（不静默·CONSUME 先例处置）

- 首笔 fba9efa 落链时误用 `git commit --amend` 并入第二文件（违「禁 amend」硬钉＝正确形制＝五枚一次 add 一次 commit）。
- 处置＝`git reset --soft 5cce918`（主理落账笔＝链上他笔零触）同内容重做＝唯一笔 **7929ea3**＝原笔未 push 零外泄＝commit message 内同段如实登记。

## 七、纪律回执

- 写域＝租约 path_globs 内五枚（四枚 exact＋随修一枚 tests/** 具名授权）＝零越界被拒记录；consume_legs 只触授权 C8 钉段。
- 票体四字段零改＝票面本席零笔。
- 落链＝单 pathspec add 紧邻 commit（完工笔）＝零 add -A／零 --no-verify＝**全消息零 at-sign 零反引号**（grep -c 现跑＝0 才落链×两次）＝不 push（主理冻结）。
- .scratch/OPS-1214-NEEDLE/（s3.py／commitmsg.txt／四份 log）＝即产即清（本回执后 rm）。
- Refs 三钉照登＝DECISIONS CONSUME-BUMPADJ 落裁1／CONSUME-CLOSED 后继点名行／countersign 族体 30c33db8a3d9e468＋含后缀 d9e6277ce46b2d72。
- claim 登记表零引用＝投递前对账槽行不适用＝如实申报。

（完工回传·完成型·完）
