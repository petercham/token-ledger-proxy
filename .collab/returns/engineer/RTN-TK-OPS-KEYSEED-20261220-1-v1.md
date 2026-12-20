# RTN-TK-OPS-KEYSEED-20261220-1-v1 — 完工回流件（回流四型＝完成）

- 席位＝工程席（software-team-engineer）· 2026-12-20 · 票型＝维护·微档 · 租约 hash f22ea7e0（leases.jsonl :88 现读＝path_globs＝gateway/**、tests/**、.collab/inbox/engineer/**、.collab/returns/engineer/**）
- 流程＝写测试→首跑缺位直证→施工→复跑新册→邻册回归（票面 §四 序制）

## 一、改动文件清单＋逐文件哈希（git hash-object）

| 文件 | 类型 | git hash-object |
|---|---|---|
| `gateway/keybook_tool.py` | 新（工具脚本） | `6b3f4ebcb334fccd6605ed1294dc725f9d40eede` |
| `tests/selftest_keybook_tool.py` | 新（钉册 G-KS1..4） | `473e49721be1ea31d24e3e29fe30737a9de2359a` |
| `.collab/returns/engineer/RTN-TK-OPS-KEYSEED-20261220-1-v1.md` | 新（本回流件） | 自引用不哈希（随走账链登记） |

恰两枚代码面＝票 §四「两枚恰集」租约写域内；零他文件触。

## 二、载荷落地摘要

- 三动作闭集＝`seed`／`check`／`burn`（CLI 单遍解析＝动作位与选项序无关）。
- 种＝stdin 或 env `KEYBOOK_RAW_KEY` 收裸 key→`keyauth.fp_of` 单源算 fp8→temp 文件（`.tmp-<pid>` 名制）＋`os.replace` 原子合入→stdout 只回 `seeded fp=… label=…` 零回显裸 key；缺册创建带 `"_usage"` 载体行；同 fp 换 label 拒种（`fp-already-present` 具名零写）／同 label 重种幂等。
- 检＝`load_keybook` 同款行判据预演＝脏行具名归因（`reason=key-not-8-hex-fp`／`reason=label-not-nonempty-string`＝具名行只报 reason＋行号＋键长，零键内容回显＝脏键可能即裸 key 形制行）；退出码闭集 0 干净／2 具名不满足。
- 焚＝按 label 删条目（同 label 多枚全删＝label 零残留）；未知 label＝`label-not-found` 具名败＋册面逐字节零扰动。
- 两册路径参数化零硬编＝只从 config 读键（config.json 只读不写）＋`paths.expand_path` 展开（@here/相对按 config 所在目录）。
- 原子写字节面定态 LF（`newline="\n"`）＝合入重写零平台换行漂移（G-KS4 复跑中发现夹具钉出 CRLF 换体面→落码修复→复跑全绿）。

### 勘正与形制白纸两则（如实登记）

1. 票面/裁面写 config 键 `auth_keys_files[0]`＝盘上真键为 **`auth_key_files`**（config.json :111＋paths.py `LIST_PATH_FIELDS` 现读）＝工具按盘上真键读，勘正登记于此，票面四字段零触（不改票）。
2. `plugin_agg_key_file` 指向件＝**法定单行裸 key 供件形制**（`collector_proxy._agg_credentials` :1311-1317 readline 消费形制＋MANIFEST 2.83 :1035 运维供件先例，现册 fp8=86bb2283 对插件册查集命中），非 fp JSON 册＝工具对该面分形制处理：种＝写单行供件（该面裸 key 居供件系既有法定形制）／检＝linelen+fp 读数／焚＝整件摘除；输出三路零回显裸 key（G-KS3 agg 臂机判在册）。auth 面（fp 册）裸 key 零落盘律不变。

## 三、测试通过数

| 册 | 结果 |
|---|---|
| `tests/selftest_keybook_tool.py`（新钉） | **19 passed, 0 failed**（G-KS1×4／G-KS2×7／G-KS3×6／G-KS4×2） |
| 邻册 `tests/selftest_qryledger.py` | 15/15 PASS |
| 邻册 `tests/selftest_proxy.py` | 97/98 PASS（唯红＝③-7 encoding guard MANIFEST.md 面＝MANIFEST 2.78/2.83 在册环境层旧案＝本票对 MANIFEST 零触＝非本票伤＝stash 双窗旧案沿册） |
| 邻册 `tests/selftest_keys_pull.py`（key 族邻册加跑） | 11 passed, 0 failed |
| 邻册 `tests/selftest_gateway_status.py`（key 闸邻面加跑） | 35/35 PASS |

新册首跑（施工前）＝0 passed/18 failed 全「tool absent」＝**新文件缺位直证＝非先验红**。

## 四、「无先验红族」如实登记

新工具零既有消费者（新面独立＝旧面零 import 零接线）＝先验红不适用＝**无先验红族**（票面 §四 口径）。对旧面扰动面＝零：`keyauth.py`／`collector_proxy.py`／真册／config.json 零触（见 §五 mtime 自证）。

## 五、违例自查（三自证）

1. **裸 key 三路零落盘自证**：工具源码零日志面、输出面只出 fp8/label/linelen/具名归因行；钉册 G-KS3 六格机判 stdout/stderr/册面零字面＋夹具目录零 temp/日志残留＋焚后 label（含 CJK）零残留；本回流件零裸 key 字面（只出现 fp8）。工具运行期在仓内零 `.tmp-*` 残留（`ls gateway/*.tmp-* tests/*.tmp-*` 零命中）。测试夹具 key 全为合成串（GKSFIXTURE 族）＋合成 40-hex 脏行键＝零真实凭据入测试面。
2. **写域外零触自证**：`git status --porcelain` 本席名下仅 `gateway/keybook_tool.py`＋`tests/selftest_keybook_tool.py`＋本回流件三枚（其余 untracked＝他席位 ZOMBIECLEAN 案文件＝本席零触）；`.collab/tickets/`、`config.json`、`.collab/ledger/` 零写；零 commit、零走账、票面四字段零触。
3. **真册 mtime 未变自证**（现读值）：`data/auth-keys.json` ＝2026-12-20 19:56:47／414B（＝开工前值，本窗 21:0x 后零变）；`data/comfy-split-leg/.agg_key` ＝2026-12-20 17:57:15／50B（零变）；`config.json` ＝2026-12-20 17:57:22／11117B（只读零变）。全部夹具册居系统 temp 树。

## 六、投递前对账登记

本回流件零引用 claim 登记表实例件（claim-commitment-governance 模板未于本仓实例化＝沿各 RTN 先例）＝槽行义务不触发＝如实登记缺位不适用。

## 七、遗留与边界

- 热读 mtime 生效＝本工具纯文件面零进程触＝种/焚后网关下一次请求经 `key_ring` mtime 守卫自然生效（沿制零重启）。
- 真册种焚＝归装载窗主理程序消费本工具（本票测试零触真册＝边界白纸）。
