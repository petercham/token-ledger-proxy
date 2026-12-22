# RTN-TK-MAINT-MMDWEIGHTS-RENAME-20261222-1-v1 — 完工回流件（回流四型＝完成）

- 席位＝mmdrename-eng（工程师席·本票唯一新鲜实例）· 2026-12-22 · 票源＝主理人派工单（照票面 §② 闭集施工）
- 票 ID＝TK-MAINT-MMDWEIGHTS-RENAME-20261222-1 · ANCHOR＝a11a89b（施工轮 `git rev-parse --short HEAD` 复核一致）
- 候裁点裁定在册＝C-1 env 名 GATEWAY_WEIGHTS **不改**（2026-12-22 23:47 用户拍·白纸登记「env 名沿 GATEWAY_WEIGHTS 制＝部署面约定与文件名解耦」）＝票面默认施工面照办

## 一、改动文件清单（§② 五件闭集内·零越界）

| # | 文件 | 改动 |
|---|---|---|
| 1 | `gateway/plugins/comfy_split/gateway_weights.yaml` → `mmd_weights.yaml` | `git mv` 形制（保历史 rename 记录在册）＋头注 :1 自指随改 `# gateway_weights.yaml —` → `# mmd_weights.yaml —`（触字节＝钉值滚更联动）；weights: 段 81 枚条目逐字零触 |
| 2 | `gateway/plugins/comfy_split/env.py` | :35 缺省字面 `os.path.join(HERE, "gateway_weights.yaml")` → `"mmd_weights.yaml"`；:31-33 注块随改＋原注路径失准随刀勘正为 `gateway/plugins/comfy_split/mmd_weights.yaml`（票面 §②-2 候工程师席勘细面＝取建议案勘正）＋随登票号一行 |
| 3 | `gateway/plugins/comfy_split/comfy_gateway.py` | :459 注释 `Truth source = git-tracked gateway/gateway_weights.yaml` → `gateway/plugins/comfy_split/mmd_weights.yaml`（改名＋路径勘正·重排两行注面）；:664 注释「族册 gateway_weights.yaml」→「族册 mmd_weights.yaml」。四枚状态常量/_weights_shape_ok 及准入腿函数体/三 handler 零触 |
| 4 | `gateway/plugins/comfy_split/plugin_declaration.json` | :114 policy_books 数组第二元素 `"gateway_weights.yaml"` → `"mmd_weights.yaml"`（余两元素恒等；strategy_refs 余键/DECLARATION_ATTACHMENTS 零触） |
| 5 | `tests/selftest_comfy_split_parity.py` | :158 钉键名 `"gateway_weights.yaml"` → `"mmd_weights.yaml"`＋钉值滚更；另 env.py/comfy_gateway.py/plugin_declaration.json 三枚 P1 钉值随本票合法改码现值现算滚更（沿在册 KEYGATE/CONDCACHE 先例「载荷后现值现算滚更」口径·各随附在册随修注·P0 目录闭集零变） |

禁动面自证：mmd_weights.yaml weights: 段零触（判据 5 直证）；env 名 GATEWAY_WEIGHTS 恒等（env.py 内 grep 命中 2 处零改）；gateway_tiers.yaml/gateway_safety_lines.yaml 兄弟册 `git diff HEAD --stat` 零输出＝零触；comfy_gateway.py 函数体零触（改动全在注释行）；仓外件/现网进程/archive//.scratch//.collab 历史文档零触。

## 二、六条验收判据逐条自证读数

1. **历史保真**＝`git diff HEAD -M --summary` 直证 `rename gateway/plugins/comfy_split/{gateway_weights.yaml => mmd_weights.yaml} (98%)` 在册；旧名历史链 `git log -- gateway_weights.yaml` 可见（9c53874 MMDINT 落笔在册）。注：`git log --follow` 需 commit 后方对改名后路径全链显示＝本票纪律不 commit＝rename 记录以 staged 面 `R` 状态＋-M 检测在册直证（入链后 --follow 即全链可见）。
2. **活引用清零**＝`grep -rn "gateway_weights" gateway/ tests/`（除 __pycache__）零命中（exit 1）。施工中途自查发现 parity 册随修注释残留一处旧名字面＝即时改写为「gateway→mmd 前缀制」形制后终态零命中。GATEWAY_WEIGHTS env 名命中面恒等（C-1 不改前提）。
3. **parity 全绿**＝`python tests/selftest_comfy_split_parity.py` → **59 passed, 0 failed**（exit 0）。钉值滚更四枚读数：mmd_weights.yaml `f7f73f8e…→507d61ad4d5438e424919e6d229bde93b7be3b9c`（头注触字节＝预期哈希变＝与票面 §②-5 预期一致·勘察确认改动面零溢出 weights: 段）；env.py `b01a7843…→86f35020…`；comfy_gateway.py `6d2b6751…→3b0f21e2…`；plugin_declaration.json `5fe636e0…→c69f3899…`（后三枚系合法改码钉值随滚·沿在册先例口径）。
4. **热改语义零变**＝env.py 直跑：缺省 WEIGHTS_PATH 解析＝`C:\Work\Projects\token-ledger-proxy\gateway\plugins\comfy_split\mmd_weights.yaml`（指向新名）；设 `GATEWAY_WEIGHTS=X:\tmp\custom_weights.yaml` 后解析取 env 值＝覆盖语义恒等（沿 TIERS_PATH 先例形制）。取档腿/_tier_window_s/_profile_raw/comfy_root 函数体零触＝热改即生效语义零变。
5. **条目恒等**＝旧名 HEAD blob 的 `weights:` 段与新名文件 `weights:` 段 `diff` 零输出＝**恒等直证**（82 行＝weights: 行＋81 枚条目）。
6. **其余测试册不红**＝`python tests/selftest_termdom_rename.py`（cu130 解释器·aiohttp 在岗环境）→ **233 passed, 0 failed**。如实登记：系统默认 python 无 aiohttp 该册 import 期即崩＝施工前后基线一致（stash 对照验证旧状态同样崩）＝非本票引入。comfy_gateway.py 仅注释改动零函数体触面＝termdom 册全绿直证。

## 三、git status / diff 摘要（施工终态·未 commit）

```
M  gateway/plugins/comfy_split/comfy_gateway.py
M  gateway/plugins/comfy_split/env.py
R  gateway/plugins/comfy_split/gateway_weights.yaml -> gateway/plugins/comfy_split/mmd_weights.yaml
M  gateway/plugins/comfy_split/plugin_declaration.json
M  tests/selftest_comfy_split_parity.py
```

- rename 相似度 98%（唯一差异＝头注 :1 一行）。
- 施工过程注记：中途基线对照用过 `git stash push/pop`（stash 链终态 0 残留验证在册）＝pop 后曾致 index 内 rename 对拆散＝已重新 `git add` 复原 `R` 状态在册。
- **不 commit**＝入链候主理人裁（交付纪律照办）。

## 四、装载面声明（沿票面 §④）

改名件（env.py 缺省字面）属网关装载面＝**换码装载候四段部署另票闸**（沿 CONDCACHE-EMPTYTEXT 先例）＝本票施工完成≠现网生效＝生效窗候部署票。现网进程（1101/2001/3001）零触零扰动。

## 五、违例自查

- 写域自证：本票名下改动＝§② 五件闭集内＋本回流件；票体四字段零触；docs//.archive//.collab 其余/.scratch/ 仓根 tests/（除票面授权 parity 册随修）零触。
- 临时工作物：基线对照走 `git stash`（零仓内落盘）；未用仓外临时路径。
- 零宿主扰动：未杀未启未重启任何现网进程；parity P3 子进程全部指系统 temp 零仓内落盘。

## 六、投递前对账登记

本回流件零引用 claim 登记表实例件（claim-commitment-governance 模板未于本仓实例化＝沿各 RTN 先例句式）＝槽行义务不触发＝如实登记缺位不适用。

---

*回流席落笔＝工程师席 mmdrename-eng·2026-12-22·零 commit（入链候主理人裁）。*