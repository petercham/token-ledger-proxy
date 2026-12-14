# 收口登记 · OPS-1214-NEEDLE（版本针滚更 rev17y→rev17z＝CONSUME 落裁1b 挂账兑现）

- 收口时点＝2026-12-14（host 主理）
- 链＝开票 e1569e6（draft 73 行）→QA 票前复核绿放行（红0黄1观察4·V0 排程闸当轮直证有效）→rev-1 随修 ecdf0e8（Y1 V0 宽窗 N=12＋O1-O4 勘正）→转正 e5d349e→租约签注 b6492c2（lease-issuer hash efb0b4e8＝tests/** 通配实例化＋--allow-overlap 显式豁免明细入 rev-2 可审）→施工笔 7929ea3（五枚＝四 exact＋consume_legs 随修枚＝落裁(b) 授权＝违纪一枚 amend→reset-soft 重做如实自登＝原笔离链零外泄 merge-base 直证）→节点4 独立验收**放行（红0黄1备注5）**（qa-needle-accept 新实例）。
- 节点4 关键直证＝94/94×两环境＋新针断言直证；numstat 1/1＋hunk 单行；V4 禁动面空＋blob 恒等（observability 以载荷后现值 a7a335ac/129 对钉）；reflog 与自报吻合＋离链无孤儿；V0 两处复盘＋O4 人检两处即闭。
- host 清算随收口笔两枚＝①Y1 consume_legs :74 随修注行引入单枚 CRLF→滚回 LF（该册纯 LF 形制恢复＝8/8 复跑绿）；②N1 MANIFEST 2.57 节题「11 恒等」→「12 恒等（开票轮 11＝历史面差随登）」对齐现跑。
- 备注入案＝N2 开工 ANCHOR 漂移一行（主理落账笔落链致 parent 差＝V2 起算 5cce918 合规）；N3 「同内容重做」措辞精化（重做枚五枚＞违纪枚两枚＝链面更合规）；N4 换码窗对读归 ops（现网 pid 42748 仍 rev17y）；N5 grep 计数口径注记非缺陷。
- 租约现势笔自本登记出飞；**rev17z 现网生效＝用户重启 8080 时点**＝三载荷同窗对读（门转发＋刷屏止＋版本针）。
- countersign 族体 30c33db8a3d9e468／含后缀 d9e6277ce46b2d72。
