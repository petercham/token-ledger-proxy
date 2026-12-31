# 回流件 — TK-MAINT-DATA-SEMANTIC-SPLIT-20261225-1 — eng-8 搬迁执行

- 票号：TK-MAINT-DATA-SEMANTIC-SPLIT-20261225-1
- 执行席：data-semantic-split-eng-8（工程师席，唯一新鲜实例）
- 开始时刻：2026-12-26 05:55:30 +0800
- 初始 8080 LISTENING PID：93336
- 状态：完成（eng-8）

## 杀进程

- 初始 PID：93336
- 杀进程时刻：2026-12-26 05:55:30 +0800
- 触发路径：killed-port-down（杀后 1 秒内端口 down；30 秒轮询未触发 watchdog 重启分支）
- 杀进程形制：`cmd //c "taskkill /PID 93336 /F"`（Git Bash 斜杠转义修正形制）

### kill-output.txt 原文摘录

```
成功: 已终止 PID 为 93336 的进程。
taskkill_rc=0
```

## apply

- 触发路径：killed-port-down
- apply rc：0
- apply 日志路径：.scratch/TK-MAINT-DATA-SEMANTIC-SPLIT-20261225-1/apply-output.txt
- 对拍报告路径：.scratch/TK-MAINT-DATA-SEMANTIC-SPLIT-20261225-1/migration-report.txt
- 停手断言标记：无

## 只读验证（rc=0 后，订正轮复验）

- 源 data/comfy-split-leg/ 目录存在：yes；文件数：0（判据：存在且文件数=0 ✓）
- .work/comfy-split-leg/ 目录存在：yes；文件数：172
  - 注：172 = 源 171 文件 + 目标已存误置单文件 facade_profile_events.jsonl（2132 B，运行期 append-only 事件账，禁删禁覆盖；preflight 具名登记，合并移动时与源同名文件汇合，apply 日志已自证）。非多计。
- data/gateway_profile.json：存在，大小 10766 B（= 10,766 B ✓）
- data/facade_weight_gauges.json 仍缺位：present=no（缺位零动作具名登记 ✓）
- cond_cache index（.work/comfy-split-leg/cache/cond_cache/index.json）：entries=17；keys 全部 34 条为绝对路径且含 `.work\comfy-split-leg` 段，bad_prefix=0；抽查 3 条路径真实存在（facade_cfp_aff769867b128b4d35e8943b_neg/pos.safetensors、facade_cfp_04f4fc83b32b7ab9c71566ab_neg.safetensors）✓
- ditout_cache index（.work/comfy-split-leg/cache/ditout_cache/index.json）：entries=64；keys 全部 64 条为绝对路径且含 `.work\comfy-split-leg` 段，bad_prefix=0；抽查 3 条路径真实存在（facade_dfp_58d4840e3a2494d92693bceb.latent 等）✓
- reflatent_cache：目录存在，无 index.json（空断言在位 ✓）
- 首次内嵌 verify 脚本路径写错仓根（查 cond_cache/ 根目录而非 .work/comfy-split-leg/cache/ 内），曾误报 MISSING；已只读按 apply 日志核对的正确路径复验通过。keys 形制为 dict（id → {keys: {语义键: 绝对路径}}），非列表路径。

## 收尾观察（不重启）

- 观察时刻：2026-12-26 05:55:35 +0800
- 8080 状态：LISTENING 恢复（看门狗自动拉起，观察窗内未见“仍 down”状态）
- 新 PID：66856

## 声明

- 零 commit / 零 push；零改生产代码、票面、设计件；仅杀 8080（初始 PID 93336），看门狗与宿主（8787/1101/2001/3001）零触，未重启任何进程。
- 当前 HEAD（只读）：fa7227b
- 状态：完成（eng-8）
