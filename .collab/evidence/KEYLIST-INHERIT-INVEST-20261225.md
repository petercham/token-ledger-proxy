# KEYLIST-INHERIT-INVEST-20261225 — 继承源 key 列表 txt 只读调查证据件

- 调查席：keylist-inherit-invest（只读调查席）
- 日期：2026-12-25
- 约束执行：全程只读——未改任何文件、未发任何 HTTP 请求、未提交任何任务、未使用任何发现的 key 值；报告只含路径/计数/形制/归属/引用关系，**未回显、未复制、未落盘任何明文 key 值**（候选文件仅用 `grep -c 'sk-'` / 键长分布 / 键名统计脱敏法核查，未 cat/type 正文）。

## ① 搜索范围与方法

### 1.1 本仓（C:\Work\Projects\token-ledger-proxy，8080 网关仓）
- `git log --all --name-only --pretty=format:` 全历史曾跟踪文件名，过滤 `*key*` / `*keys*` / `*api*` 类 `.txt/.json/.yaml/.yml`；
- `git log --all --diff-filter=D --summary` 曾删除文件清单；
- 当前工作树 `Glob **/*key*.txt` 与 `find -iname '*.txt' | grep -i key`；
- `grep -rn` 核 `config.json` 与 `gateway/` 下 `auth_key_files`、`key_snapshot*`、`gateway_keys`、`facade_keys`、`keyauth` 引用；
- 现行册结构核：`data/auth-keys.json`（键名全量列出）、`config.json` 的 `key_labels` / `auth_key_files` / `key_snapshot_file`；`gateway/keyauth.py` `load_keybook` 判据现读；`archive/config-bak/` key 册脱敏结构统计。

### 1.2 继承源目录（存在性已探测，均存在）
| 目录 | 角色 | 方法 |
|---|---|---|
| `C:\Work\Projects\basalt-fork` | Basalt（8787 引擎侧 serve.server） | `find` 文件名含 key/api 的 txt/json/yaml/yml（排除 `.venv*`/`.git`）；git 全历史同过滤；`serve/` 内 `api-key`/`keys_file` 引用 grep |
| `C:\Work\Projects\basalt-0100-baseline`、`basalt-073-baseline` | Basalt 基线快照 | 同上（find + txt 含 key 名） |
| `C:\Work\Projects\strata-official` | Strata（LLM 后端） | find 同过滤 + git 全历史同过滤 + `terminal/strata_control/update_keys.json` 结构核 |
| `C:\Work\Projects\comfy-split-gateway` | 门面源仓（继承链上游） | find `*key*` txt/json/yaml + git 全历史同过滤 |
| `C:\Work\AI-Service` | 继承源候选区 | 顶两层 find（maxdepth 3）同过滤 |
| `C:\Work\ComfyUI-cu130` | 继承源候选区 | 顶两层 find（maxdepth 2）同过滤 |

未递归扫整个 C:\ 或用户目录。

## ② 候选清单（结构级）

### 2.1 `*key*.txt` / `*keys*.txt` 类文件：**全范围零命中**
- 本仓工作树 `Glob **/*key*.txt`：无文件；`find -iname '*.txt'` 含 key 的仅 `.scratch/TK-MAINT-KEYGATE-20261222-1/` 下 8 个自测输出件（`d1.txt`…`g4.txt`、`final-grep.txt`）——临时工作物，非 key 列表。
- 本仓 git 全历史：曾跟踪的 key 类数据文件仅 `gateway/plugins/comfy_split/facade_keys.example.json`（已更名 `gateway_keys.example.json`）——示例册，结构为 `{_usage: str, "00000000": str}` 占位指纹，无明文。**从未出现过 `*key*.txt`。**
- Basalt 三仓、Strata、门面源仓 git 全历史：同过滤均无 `*key*.txt` / `*keys*.txt` 命中；文件系统 find 亦无（唯一含 `key` 的 .txt 是 basalt-fork `.venv-test` 内 numpy 的 `API_CHANGES.txt`，第三方包文档）。
- `C:\Work\AI-Service` 顶两层：仅 conda-meta 包元数据（fastapi / zlib-wapi），非 key 列表。`C:\Work\ComfyUI-cu130` 顶两层：仅 `ComfyUI/openapi.yaml`，非 key 列表。

### 2.2 现行网关 key 册（全是指纹形制，非明文）
- `data/auth-keys.json`（404 B）：现行 10 键 dict——`_usage` 载体注 + 9 枚 8 位小写 hex 指纹键（`9eb6250d`、`31acd3ee`、`b21d2552`、`514c6a7e`、`2818a2b4`、`3cf17374`、`4e4127cb`、`e54f8553`、`f6d9412f`），值均为非空 label 字符串；`grep -c 'sk-'` = **0**。`config.json` `auth_key_files: ["data/auth-keys.json"]`，唯一在岗引用。
- `config.json` `key_labels`：4 枚指纹（`514c6a7e`=机主、`9eb6250d`、`31acd3ee`、`b21d2552`），`grep -n 'sk-' config.json` 唯一命中第 171 行 `row_schema_id` 的 `task-` 误报。
- `gateway/keyauth.py` `load_keybook` 判据现读确认：键须恰 8 位小写 hex 且 label 非空字符串，否则静默跳过（`_usage` 特判跳过）；全量 key 形制键自动跳过。`key_ring` 仅读 `auth_key_files` 列出的册，热读 mtime。
- `key_snapshot` 腿：`config.json` 有 `key_snapshot_file: data/key-snapshot.json` 与拉取 URL/token 配置；`key_snapshot_file` 与 `auth_key_files` 是否同址由 `keyauth.py` / `collector_proxy.py` 双侧同址拒读守卫处理——拉取面，**不是继承来的本地明文清单**；本调查未读取该快照内容（无 HTTP 请求、未用其值）。

### 2.3 继承源侧 key 相关物（均非明文 key 列表 txt）
- **Basalt `serve/`**：无任何 key 文件/清单。`serve/config.py` 明确拒绝把 `api-key` 写进配置文件（"api-key can't be set in a config file; pass --api-key on the command line"），`serve/api/openapi.py` 仅声明 `--api-key` 命令行参数形制；`serve/handler.py` 运行时只读内存 `shared.api_key`。**Basalt 设计上不落 key 清单。**
- **Strata `terminal/strata_control/update_keys.json`**（359 B，mtime 2026-12-06）：结构 `{schema_version: int, keys: list[{alg: "ed25519", key_id: …}], app_minisign_public: str}`——**更新签名（minisign）公钥册**，非网关鉴权 key；`grep -c 'sk-'` = 0。网关代码零引用。
- **门面源仓 `comfy-split-gateway`**：git 历史 key 类文件仅 `gateway/facade_keys.example.json`（示例占位）；工作树 `*key*.json` 命中全为 `.scratch/` 自测夹具产物（`facade_keys.json` 等测试工作目录副本）。网关仓 `archive/config-bak/` 内 `facade_keys.json.*` 三册（146/183/216 B）与 `auth-keys.json.pre-s2probe/pre-stratafp`（228/268 B）均为指纹形制（`sk-` 计数 0）。

### 2.4 唯一明文形制遗存（已归档、现行未引用）
- `archive/config-bak/auth-keys.json.pre-fp-migration-20261214`（383 B，mtime 2026-12-14 11:24:38）：`grep -c 'sk-'` = **4**，结构为单键 `{"key": [...]}` 列表形制——指纹化迁移（2026-12-14）前的旧明文册备份。现行 `config.json` / `gateway/` 零引用（`auth_key_files` 只指 `data/auth-keys.json`）；该文件在 git 历史中存在（随 archive 归档入链），但已退役。**本调查未回显其中任何值，仅报计数与形制。**
- 注：`archive/config-bak/` 内 11 枚 `config.json.pre-*` 备份的 `sk-` 计数各为 1，系订阅/快照 token 字段，非 key 列表；不在定谳射程内。

## ③ 结论定谳：**(c) 继承源与本仓均无 key 列表 txt**

三选一中 (a) 不成立：全范围无 `*key*.txt` / `*keys*.txt` 文件（工作树与 git 全历史、Basalt 三仓与 Strata 及门面源仓）；Basalt 侧更以代码明文拒绝配置文件承载 api-key。 (b) 部分成立但不完整：继承源侧确有 key 形制文件（Strata 签名公钥册、门面示例册），但**均非明文鉴权 key 列表**，故不满足 (b) 的「继承源存在…但形制为指纹册」对网关鉴权 key 的描述——网关现行指纹册（`data/auth-keys.json` + `key_labels`）是本仓自持的指纹化产物，其来源为 2026-12-14 指纹化迁移（`pre-fp-migration` 备份为唯一明文形制遗存，现行零引用），非从 Basalt/Strata 继承。

**对用户质疑的直接回答**：网关从 Basalt/Strata 配置继承时**没有**带下来可供取用的明文 key 清单 txt——Basalt 无 key 文件、Strata 只有签名公钥册、门面源只有示例占位册；现行网关只持 8 位指纹 + label 指纹册，`load_keybook` 对明文形制键自动跳过。明文 key 仍只存在于用户消息面（与前置核实一致）。

### ④ (a) 补充项
不适用——定谳为 (c)，无 (a) 情形。附带事实：唯一含明文形制的遗存 `archive/config-bak/auth-keys.json.pre-fp-migration-20261214`（4 行 `sk-` 前缀计数）为已归档退役备份，现行网关零引用；其是否含机主指纹 `514c6a7e` 对应条目**未核**（核查需读正文，违反脱敏纪律，故不做）。
