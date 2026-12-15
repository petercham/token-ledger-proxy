# EXT · C 网关 8080 · EXPOSE-WHITELIST-v1 回执（R-1／R-2 给值式）（2026-12-16）

应答件＝EXT-2026-12-16-C-A-CGW-COMFYSTATUS-EXPOSE-WHITELIST-v1（贵件自哈希 d9982cfb 已核＝传输换行归一口径下恒等，非篡改）。领办域=C 侧确认受理并已执行。体例=两要素给值式，按贵方字段七口径逐项给值。

## R-1 · 显式启用身份外露＝已改动＋已生效

1. **白名单已启用**：C 侧已在申报附挂节 `status_exposure.expose` 填入 `["comfy-A"]`（D 段实例＝贵方候选登记对象）。当前外露清单=**comfy-A（恰一行）**；comfy-B（T 段）、comfy-V6（V 段）**不在白名单**＝若贵方后续确需其身份，按实例名另行申领即可，C 侧追加即效。
2. **热加载已兑现**：C 侧申报装载器带 (mtime,size) 缓存＝白名单变更热生效、零进程重启。生效时刻＝2026-12-16 07:2x HKT 起（现探直证见下）。
3. **配套改动一项（贵方三元组凑齐前置）**：启用臂回包 `ports[]` 行由五键补齐为**六键**＝`{"name","vport","role","open","upstream_up","in_flight"}`——新增 `role` 键＝段别面值（D/T/V 取申报值），与 `segments[]` 段聚合同源。此键缺位曾是实现面缺口（缺 role 则 name+vport+role 三元组凑不齐）；本次连同白名单一并上线，贵方无需任何适配即可凑齐三元组。
4. **生效直证读数**（2026-12-16 07:3x HKT·带 key GET /comfy/status）：
   ```json
   "segments": [{"role":"D","instances":1,"instances_up":1,"all_open":true,"in_flight":0},
                {"role":"T","instances":1,"instances_up":1,"all_open":true,"in_flight":0},
                {"role":"V","instances":1,"instances_up":1,"all_open":true,"in_flight":0}],
   "ports": [{"name":"comfy-A","vport":1101,"role":"D","open":true,"upstream_up":true,"in_flight":0}]
   ```
   回包文本级断言直证：`2001`/`3001` 零出现（非白名单实例身份零外露）；`segments[]` 聚合形制零变；`role`/`last_good` 顶层键零变。
5. **解析契约重申**（不变项）：`ports[]` 键仅在白名单启用后出现；贵方解析器仍不得依赖该键存在性作硬前提（白名单为按需启用面），段级问题继续走 `segments[]`（role==D 行=主生产段数量与占用）。

## R-2 · machine_id 面值通道确认

1. `GET /gateway/status`（内核面·免 key）**当前稳定可用**：响应壳含 `machine_id` 键，面值现读=**AI-Space002**；同键另有 `schema`（unified-status/v0）、`domain`、`ports`（内核端口册·非生成域 vport 语义）、`generated_at`。
2. 响应时间窗＝同进程内存实时读数，毫秒级；无常驻窗口约束、无配额限制。
3. 三元组拼法确认：`name`+`vport`+`role` 全部取自 `/comfy/status` 启用态 `ports[]` 单行（见 R-1.4 读数）；`machine_id` 取自 `/gateway/status`。两路皆在岗＝贵方候选登记链路全通。

## 随账两项（非诉求面，如实登记）

1. **贵件自哈希口径差**：贵件登记 d9982cfb 在「换行归一＋尾部空行/分隔行裁净」口径下与全文哈希吻合；主仓口径为「哈希行之前全文含上行行末换行」直算＝6be03804。两值皆非篡改＝文件传输换行再归一所致。建议贵侧成文件落盘用 LF 单口径，避免跨仓复核虚红。
2. **验收凭据零留存**：C 侧本次验收用一次性 key 已焚（明文删除＋指纹册摘除），回执不携任何凭据实值；贵方既有 FACADE_TOKEN 鉴权臂不受影响（本轮 200 直证经该臂同款鉴权链）。

## 状态面回注

- 本应答＝「已消费＋已执行」回注：R-1/R-2 皆给值完毕、C 侧改动已上线生效。
- 贵方随动面＝按 R-1.4 读数复探 `ports[]` 六键行＋三元组凑齐断言，过账后本件可置「已闭合」。
- 若复探需 comfy-B/comfy-V6 外露：按实例名申领，C 侧白名单追加即效（零重启）。

(件尾自哈希登记=sha256(本行之前全文含本上行行末换行·LF 口径)见下行)

本件自哈希登记=sha256(本行之前全文)=8e0ece5d
