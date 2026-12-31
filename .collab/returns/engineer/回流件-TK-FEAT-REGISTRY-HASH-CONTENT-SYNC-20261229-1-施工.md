# 回流件 · TK-FEAT-REGISTRY-HASH-CONTENT-SYNC-20261229-1 施工（完成）

- 席位：工程师席（regsync-v2-eng）
- 日期：2026-12-29
- 票：`.collab/tickets/TK-FEAT-REGISTRY-HASH-CONTENT-SYNC-20261229-1.md`（sha256 `c3ef02cd…`·全文现读；裁定修订版口径：删闭集而非扩围）
- 回流四型：**完成**（施工与自验全绿，零部署、零 git 写）

## 改动面（git status --short 核实）

仅写域内：

| 文件 | 改动要点 |
|---|---|
| `gateway/plugins/comfy_split/registry_face.py` | 删 `_MODE_CLOSED` 与 `_entry_shape_bad` mode 闭集分支（删闭集而非扩围）；`_FIELD_TYPES` 收窄为渲染安全最小结构闸（bindings/defaults/params/references dict）；`declared_paths_ex()` 四因细归因（`declared_paths()` 折叠二元零改）；`last_rejections()`/`note_template_rejections()` 归因清单；`registry_load()` 记装载层拒因 |
| `gateway/plugins/comfy_split/split_gateway.py` | 新增 `GET /comfy/admin/registry-status`（`h_admin_registry_status`）与 `POST /comfy/admin/registry-content-sync`（`h_admin_registry_content_sync`）+ 两行路由（紧邻 registry-sync）；`_registry_gate` 四值 `load_state` 拒发 + 完整 403 码表 `_registry_403_body`（申报侧族码 + file_absent/parse_failed/load_rejected/degraded）；`_registry_h_generate` 复用同一映射；`:5183-5185` intake refused 打印补 detail；`_registry_weight_face` 逐条 skip 记入 `last_rejections`；落位禁调 `invalidate()`、备份→原子写→写后重读→全量回滚 |
| `tests/selftest_registry_hash_content_sync.py`（新建） | A-1~A-10 行为钉 47 格 |
| `tests/selftest_registry_consume.py` | 新增 R12b（music 三枚无词表过闸正例 + degraded 格）；旧钉零改 |
| `tests/selftest_comfy_split_parity.py` | `:858/:884` 两枚源 sha 现算滚更（CRLF→LF 归一态 `08724d9f…` / `c6f7b41f…`） |
| `tests/selftest_termdom_rename.py` | 路由闭集 18→20 + VA-1 两枚本体 sha 随动滚更（`h_prompt` intake 打印 diff、`_registry_h_generate` 码表映射 diff，均为票 S-7 必改点） |

零新增 `.py` 件（parity P0 目录闭集 18 枚不动）；旧接口 `h_admin_registry_sync` 与 `_SYNC_CONTENT_KEYS` 零改。

## 测试结果（基座 `py-base-cu130`，逐册）

| 册 | 结果 | 备注 |
|---|---|---|
| `tests/selftest_registry_hash_content_sync.py`（新建） | **47 passed, 0 failed** | A-1~A-10 全绿 |
| `tests/selftest_registry_sync.py` | **34 passed, 0 failed** | S1–S8 零改全绿 |
| `tests/selftest_registry_consume.py` | **55 passed, 1 failed** | 唯一红 R7b 为预存环境命中（`gateway/models/*/tokenizer.json`、`vocab.json` 含 `synonym`，基线施工前已红，与本票写域无关）；R11b（music 拒载活证据）施工后转绿 |
| `tests/selftest_comfy_split_parity.py` | **78 passed, 0 failed** | 两枚源 sha 滚更后绿 |
| `tests/selftest_termdom_rename.py` | **233 passed, 0 failed** | T0a 路由 20 枚 + VA-1 滚更后绿（基线 V-e5 红为他席未提交改动所致，已自愈） |
| `tests/selftest_switchctrl.py` | **24 passed, 0 failed** | 申报零改直绿 |
| `tests/selftest_plugin_registry.py` | **77 passed, 0 failed** | 申报零改直绿 |

## 声明

- 未改申报面（`plugin_declaration.json` / `plugin_declaration.py`）、内核（`collector_proxy.py` / `keyauth.py` / `gate_registry.py` / `plugin_bootstrap.py` / `plugin_registry.py` / `hook_registry.py`）、RoundAbout 上游仓。
- 未动任何进程，未重启 8080，未部署，未 git 写（无 add/commit/push），未外发。
- B 侧身份按勘误件表述：代码注释称「B 侧数据真源加载期 `_build`（上游仓 gateway/registry.py:391-558）」，未称 B 侧为网关。
- 票内歧义登记（零裁量扩大）：设计件 D-4/§3.8「扩围含 music」与裁定修订版冲突——按派单与票修订版（删闭集）施工；A-5 冲突检测按票 S-4「同模型同字段不同值即 `content_field_conflict`」执行，夹具以字段缺位方式验证覆盖生效。
