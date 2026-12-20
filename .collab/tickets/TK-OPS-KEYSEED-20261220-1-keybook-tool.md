# TK-OPS-KEYSEED-20261220-1 · 装载窗凭据工序脚本化（种/检/焚三动作闭集）

## 一、票源与裁定（自包含）

- 票源＝DECISIONS.md `DEC-HOST-2026-12-20-ZHICAI4` 直裁一（三锚之凭据锚）＋架构席裁面 `.collab/architect/裁面-SAFELOAD-立项-20261220.md` §二-2 KEYSEED-1 形制＋§五 G-KS 系（本票直装；施工口径以其为准）。
- 病灶＝装载窗凭据工序零工具＝当日两窗人肉三步试错（auth-keys.json 台账形制＝fp8→label 平映射裸 key 不落盘＝keyauth.load_keybook :185-218 真形制；两册种焚＝MANIFEST 2.79/2.82 直证）＝每窗重摸形制成本。
- fp 律单源已在盘＝keyauth.fp_of＋--fp 工具腿＝脚本腿只组装既有单源零新律。

## 二、载荷

新工具脚本 `gateway/keybook_tool.py`：三动作闭集＝**种**（stdin/env 收裸 key→`keyauth.fp_of` 单源算 fp8→原子合入指定册 temp+rename→stdout 只回 fp+label 零回显裸 key）／**检**（按 load_keybook 同判据预演＝脏行具名归因）／**焚**（按 label 删条目）。两册路径参数化零硬编＝config.json `auth_keys_files[0]`（data/auth-keys.json）＋`plugin_agg_key_file`（data/comfy-split-leg/.agg_key）。硬约束＝裸 key 零落盘零入 stdout/日志；fp 律零复写（新脚本零 `sha256` 字面＝只 import keyauth）；册热读 mtime 生效零重启。

## 三、§F 测项（G-KS1..4 照裁面 §五）

- G-KS1 fp 律单源＝新脚本零 sha256 字面 grep 机判＋fp 输出与 --fp 腿对等钉；G-KS2 形制恒等＝种后 load_keybook 读回恰等预期＋脏行夹具零入门面；G-KS3 裸 key 三路（stdout/日志/册面）零字面机判＋焚后 label 零残留；G-KS4 原子性＝合入中断夹具旧册不破。
- 新钉册＝`tests/selftest_keybook_tool.py`。

## 四、纪律与回流

先验红不适用＝新工具零既有消费者（对旧面零扰动＝如实登记无先验红族）→载荷→复跑全册＋邻册（proxy/qryledger 零伤）→回流 `.collab/returns/engineer/RTN-TK-OPS-KEYSEED-20261220-1-v1.md`。零 commit／零走账／票面四字段零触。租约写域＝`gateway/keybook_tool.py` `tests/selftest_keybook_tool.py`（两枚恰集）。解释器基座＝C:/ProgramData/Anaconda3/python.exe。
