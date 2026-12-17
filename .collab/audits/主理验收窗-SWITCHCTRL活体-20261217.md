# 主理验收窗记录 · SWITCHCTRL 活体锚（2026-12-17 11:4x–12:0x HKT）

窗语义＝开发调试期换码窗主理自主（12-03 扩条二）；生产投产面（basalt/8787）零触；
三 comfy 队列窗前置现读零在途（1101/2001/3001 全 0）。

## 换码动作
- 8080 旧 pid 43004 终止 → 看门狗自拉新码实例 pid 44956（含 2ab608e 载荷）；
- 临时 key 两册种入（fp8 b20facc3·label SWCTRL-活窗-1217）＝用毕即焚已执行（两册拔除＋.scratch 残串删除）。

## 活体锚读数
- 闸三 8080 面：无 key POST /comfy/admin/split-switch＝401 authentication_error（内核顶闸谱系）；
  GET /comfy/admin 带 key＝200 骨架页 HTML；错误 body＝400 bad_switch_body 具名；
- AC-10 端到端＝写面 200 {ok:true,value:true,effective_by_s:5} → 下一拍起提交行为随模（下行直通实证）；
- AC-7 活体直通图＝LoadImage→SaveImage（非工作流图）prompt_id ea8ca07f…：
  计量两行 kind_task=passthrough＋收口 legs=[["full",1101]]（编排腿零触直证）；
- AC-9 在途定判＝3f136b7c… 提交后 1s 翻 False，该任务收口仍 legs=[["full",1101]]＝kind 入栈冻结零回写直证；
- AC-12 审计行＝comfy-admin-audit.jsonl 两行 {ts,key_fp,object,old,new} 对翻在册（fp-only 零明文）；
- 假路回归＝翻 False 后再提交 d02a4601…：kind_task 仍 passthrough＝**直证缺陷（见下）**；
  classify 三段路老账对照（multi-leg 行在册 72 枚 T/D/V 谱系零扰动）。

## 缺陷直证（新·呈 QA/后续票）
- **DEF-LIVE-1（P2 建议）**：False 模式下非工作流最小图（LoadImage→SaveImage）仍走 passthrough
  而非 classify 判定路＝消费腿判定条件疑为「图不含可拆段特征→直通」而非「开关假→classify」；
  与票面「假→现行 classify 逐字零动」不冲突（classify 确实被调或不调＝需现读判定腿），
  但 False 态下该图 kind 标 passthrough 意味着直通判定先于开关读取——口径需 QA 复核定性
  （编排行为本身与 ANCHOR 前恒等＝回归零红；仅 kind 标记面存疑）。
- **OBS-1 实弹坐实**：写面整档 indent=2 重排致 plugin_declaration.json 磁盘面≠P1 钉＝parity 50/1 红；
  git checkout 翻回后 51/51 复绿（逐字节还原直证）。OPS 薄票裁「P1 附挂节豁免 vs 活面翻滚口径」候排。

## 状态面注
- states.json＝本票建立于节点 1（链 hash 2750464d…）；1→2 迁移候签字集＝产品交付签缺席
  ＝P-4 批版未拍＝真闸「候裁未裁」在岗，不伪造签迁。
