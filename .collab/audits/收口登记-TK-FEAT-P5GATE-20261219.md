# 收口登记 TK-FEAT-P5GATE-20261219-1（Pro5000 同卡对门面互斥闸＝功能票·标准档·完结）

## §一 链次走账全列

- establish 46040c89→2 ba466bfa（三签齐＝产品交付18471d98／架构PRD接收37a735c9／QA可验收6c7248dd）→3 cae09f1b（架构交付4491b38b／QA质量属性审计975c7429）→4 86b43f9b（架构生成e5f1a591／产品范围8c502de0／QA充分性dcea33ad）→5 7b9b47f8（完成回流＝工程师交付签＋QA审计签）→6 af0460ff（产品签／release-qa签／集成验收结论／引用继承）→完结 80a042fe（full-rollout QA按声明判据单签）；租约 410953a1（seat engineer·countersign architect:a98c620d）。
- 提交链＝开票转正 f5c4b0a→节点2签齐 2d6065a→节点3签齐 4a1cd86→载荷 86b0a04→节点4判词 aa96fcc→节点5签齐 c9e6879→（本收口笔）。

## §二 载荷三件＋测试面

- `comfy_gateway.py` c8409144→**c541d2da**＝五具名新码段（samecard_switch_face mtime 守卫／_aux_gate_mark·_aux_gate_release Y2 对称挂卸记四点／_samecard_gate_conflict uuid 现算判定腿／_samecard_gate_note 归因落现成账 facade_profile_events.jsonl 事件名 samecard_gate_defer＝QA-GA-1 禁第二本账兑现）＋_lane_worker popleft 前置判定段（J-2 甲＝不 pop 顺延＝队头零扰动＝O-A1 按取工动作归类含 passthrough）。
- `plugin_declaration.json` da5f2bab→**447421e4**＝附挂节 samecard_gate value:false 出厂（J-4 甲）；`plugin_declaration.py` 686cfd18→**58c4029a**＝check_shape 形状闸随扩。
- 测试＝termdom 钉族随修滚值四枚（_lane_worker 19ffb017→7476f929 等）＋parity P1 三钉滚值＋新册 `tests/selftest_p5gate_samecard.py` 52db71bc（P 系 24 格）；split_rules 2235a0ee 零滚白纸兑现。

## §三 验收读数（节点4 fbb3f152＝红0黄0缺陷0）

G-0 两解释器恒等（termdom 225/0＋parity 55/0 P0恰16＋switchctrl 23/0＋p5gate 24/0）；G-1 QA 自写 band_runner 三带×13 场景 BAND_DIFF=PASS（busy 顺延／aux 挂记触发／passthrough 纳闸／卸记解除）；G-2 开关 OFF 带＝ANCHOR 带全等＝逐字节现路直证；G-3 T×V 同卡并行零扰动；G-4 启停族 diff 面零命中；G-5 缺位臂四式回现路；G-6 transition 一行制；G-7 pid 四值 StartTime 多窗恒等＝现网零扰动禁重启过关。节点6 full-rollout 45d35fee＝无保留签（保留项空）。

## §四 换码窗冻结名册滚更（本笔承值）

冻结主干＝**七笔在册**＝CACHEON/DITOUT/VISQUERY/SEATLIVE/DITOUTON/REFPARSE（REFPARSE 收口 :33 六笔）＋**P5GATE（载荷 86b0a04）**（RELEASE-QA 签 75445c9c 滚更行承值在册＝G-7 随注兑现笔）。观察臂随登＝开闸后 samecard_gate_defer 读数归换码窗＋换码装载腿真读复验不预支＋plugin_declaration_drift 野键 fail-open（旧码宿主对新申报形状拒收＝换码装载后自解＝登记级非缺陷）。

## §五 生效面三态

落盘全量／生效候换码窗第七笔（现网未换码＝门面宿主 45900 StartTime 早于载荷笔＋8188/8189 无 LISTENING 直证）／开闸另笔（value→true＝L2 用户专属另笔 OPS 薄票沿 CACHEON/DITOUTON 案型）。现窗射程窄如实＝1001 未起＋Pro5000 free＜50GB surge 不满足＝闸装载后现窗可达面窄＝不硬造触发。

## §六 观察与候名

- **候名入册 `P5GATE-O1`**＝开关热翻在飞窗残留挂记（保守向＝只多顺延不误放行）＝卸记无条件化薄修候名（产品节点5签提请＝本笔转正入候办）。
- 清洁窗候办扩目＝QA 窗遗留 selftest watchdog 进程 pid 13916（锁 43976·cmdline wd-selftest-ewhrkv4d）仍在岗（QA 两窗现读零擅杀）＋`.scratch/QA-P5GATE-N4/`＋`.scratch/QA-P5GATE-N6/` 读数留档＋仓根 `nul` 沿册。
- O-2（G-4 全 diff grep 口径注）／O-4（首判基线律零行预期语义）＝登记级沿判词件不另立。

## §七 治理随注

- 落裁性质案型在册（账本注记＝用户四枚采甲属按建议推进授权非知情实裁＝DECISIONS CLOSE-ADJ 自纠笔＝呈拍失守案型＝今后 L1 技术择路主理自决报知情）。
- 邻面 watchdog 册环境竞争面归因＝持锁者精化 pid 13916（非现网在岗 watchdog 锁 43176）＝非载荷引入沿判词 O-3。
- 判定件零滚动（03e1a2e8 九度窗值恒等）＝产品判定面零变更。

（收口登记·完＝本票全链收官）
