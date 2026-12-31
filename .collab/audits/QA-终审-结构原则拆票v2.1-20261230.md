# QA 终审：结构原则拆票 v2.1（两项必改闭合确认）

- 终审席：QA 席（struct-split-v21-final）
- 终审日期：2026-12-30
- 工作目录：`C:\Work\Projects\token-ledger-proxy`
- 性质：只读现读终审。零代码改动、零文件移动/删除/重命名、零 git 写、零外发。唯一写入＝本件。
- HEAD 现读：`9f56299`；`git status --porcelain` 已修改恰 11 件，与 G-1 在途基线一致（终审全程未引入新改动；其中 `gateway/models/extra_model_paths.yaml` 的 ` M` 为 G-1 基线，非本轮引入）。

## 输入锚点复核（开工前实测 sha256，全部一致）

| 输入 | 期望 sha256 | 实测 | 结果 |
|---|---|---|---|
| `.collab/architect/结构原则拆票-models-plugins-data-archive-20261230-v2.1.md` | `7ff96146b3f9790c7985b5cf8dc60afd8590ae9806ea731d6d66086e4e62341f` | `7ff96146b3f9790c7985b5cf8dc60afd8590ae9806ea731d6d66086e4e62341f` | ✓ 一致（472 行 / 50,495 字节） |
| `.collab/architect/结构原则拆票-models-plugins-data-archive-20261230-v2.md` | `e4e4f83157001b3c694212cee4f0184dc4588ed610b26e4d3099c8c1b06096a8` | `e4e4f83157001b3c694212cee4f0184dc4588ed610b26e4d3099c8c1b06096a8` | ✓ 一致（453 行 / 47,140 字节） |
| `.collab/audits/QA-复核-结构原则拆票v2-20261230.md` | `8d7a975f3305225e63c3fec5b57a5a6b7649b1658f890394418bad84db5d47cf` | `8d7a975f3305225e63c3fec5b57a5a6b7649b1658f890394418bad84db5d47cf` | ✓ 一致（138 行 / 19,740 字节） |
| `.collab/audits/QA-审计-结构原则拆票-20261230.md` | `fc7223b3391013e4cd769fac0d580ef1499c681f93bf3d12e60a1bd46c2537bd` | `fc7223b3391013e4cd769fac0d580ef1499c681f93bf3d12e60a1bd46c2537bd` | ✓ 一致（153 行 / 21,285 字节） |

## 总判词

```
STRUCT-SPLIT-V2.1-FINAL: PASS
```

复核件 `PASS-带必改` 的 2 项必改已全部闭合（逐处现读 + 锚点本体直读复算），v2 → v2.1 差异恰限派单预告的 6 个 hunk，未引入新错误；未被改动的关键锚（M-1～M-7、O-1 落实结论）抽查仍成立。终审 PASS，主理人可派施工票。

## 终审重点 1：必改 1 闭合——票 2 注释行号 `:8` → `:6`（裁定：闭合）

**锚点本体直读复算**（`gateway/models/extra_model_paths.yaml`）：

```
1  # 网关权威权重寻址表（单点生成源）。宿主 yaml 由本文件逐字誊写派生，禁止手改宿主 yaml 键表。
2  # 段级 is_default: true 使全部网关条目置于各扫描键路径表首位（folder_paths.py:382-396）。
3  gateway:
4      base_path: .
5      is_default: true
6      # —— 内置键：网关相对目录（= gateway/models/<子目录>）——
7      checkpoints: checkpoints
8      diffusion_models: |
9          diffusion_models
10         unet
```

注释确在 `:6`，`:8` 为 `diffusion_models: |` 键行，与复核件裁定一致（v1 与审计件锚 :6 语义，v2 订正时误标 :8）。

**v2.1 落点双处现读**：

- L27（修订对照表 M-3 行）：「注释锚订正为 `:6`（`:8` 为 `diffusion_models: \|` 键行，不触碰，见 v2.1 必改 1）」。
- L153（票 2 逐文件改动清单）：「`:6` 注释「网关相对目录（= gateway/models/<子目录>）」改 `models/<子目录>`（**唯一注释锚**：现读确认 `:6` 文本 `# —— 内置键：网关相对目录（= gateway/models/<子目录>）——`，须随搬迁同步改写「= gateway/models/<子目录>」为「= models/<子目录>」；`:8` 为 `diffusion_models: \|` 键行，不触碰）」。

两处均订正；全件无残留「`:8` 注释」错误表述（`grep` 命中 `:8` 仅出现在「`:8` 为键行，不触碰」的订正语境中）。施工席照 L153 改会改对行且不误伤键行。**闭合。**

## 终审重点 2：必改 2 闭合——票 1 §C-2 补 `selftest_offline_derive.py:35` TOOL 锚（裁定：闭合）

**锚点本体直读复算**：`tests/selftest_offline_derive.py:35-36` 为

```python
TOOL = os.path.join(ROOT, "gateway", "plugins", "comfy_split",
                    "offline_derive.py")
```

`gateway/plugins/comfy_split/offline_derive.py:50` Run 行实测 `Run:  python gateway/plugins/comfy_split/offline_derive.py --workflows <dir> [--write]` 属实（该文件为未跟踪，与 G-1 入链本体同批）。

**v2.1 落点现读**（§C-2，L87，紧随 `offline_derive.py:50` 条目并列）：

> 未跟踪的 `tests/selftest_offline_derive.py:35-36`（`TOOL = os.path.join(ROOT, "gateway", "plugins", "comfy_split", "offline_derive.py")`）——与 `gateway/plugins/comfy_split/offline_derive.py:50` 并列入射程（搬迁后 `gateway/plugins/comfy_split` → `plugins/comfy_split`，须改 `"gateway", "plugins", "comfy_split"` 为 `"plugins", "comfy_split"`）；该测试文件未跟踪、属 G-1 入链同批，先后关系：**G-1 入链先行，票 1 施工时已跟踪**。

TOOL 锚行号、改写形制、与 :50 并列入射程、G-1 入链先行注记四要素齐备。**闭合。**

## 终审重点 3：diff 范围自证（独立复算）

`diff -u v2.md v2.1.md`：共 **6 个 hunk**（`grep -c '^@@'` = 6）、72 行输出（含 `---`/`+++` 头 2 行），`grep -c '^[-+]'` = 33（含头 2 行）。逐 hunk：

| hunk | 差异 | 与预告范围 |
|---|---|---|
| `@@ -1,9 +1,9 @@` | 头部 3 行：标题 v2→v2.1、拆票席 `struct-split-revise-v2`→`struct-split-revise-v21`、性质行原件指向 v2（453 行 / 47,140 字节 / sha `e4e4f831…`）并述两必改闭合与术语订正 | ✓ 头部 3 行 |
| `@@ -24,7 +24,7 @@` | 修订对照表 M-3 行：`:8` 注释属实保持 → 注释锚订正为 `:6`（必改 1 的对照表落点） | ✓ L27 M-3 行 |
| `@@ -84,6 +84,7 @@` | §C-2 增 1 行：`tests/selftest_offline_derive.py:35-36` TOOL 锚并列入射程（必改 2） | ✓ §C-2 增 1 行 |
| `@@ -149,7 +150,7 @@` | 票 2 逐文件表 `extra_model_paths.yaml` 行：`:8` 注释 → `:6` 唯一注释锚 + `:8` 键行不触碰（必改 1 的票体落点） | ✓ 票 2 注释行 |
| `@@ -237,7 +238,7 @@` | 票 3 §B `plugin_declaration.py` 行：parity 钉「sha256 钉」→「git blob SHA-1 钉」，钉值 `dbc5eedd8a719fc26cc3ee4f39839cd818c483a5` 与 CRLF→LF 归一态现算滚更义务不变 | ✓ parity 钉术语行 |
| `@@ -451,3 +452,21 @@` | 末尾追加「v2.1 必改落实位置」表（3 行）+「v2.1 输入锚点复核」表（3 行）+ 现读确认段落（行数 453→472，恰 +19） | ✓ 末尾追加 |

无其他顺手改动：6 个 hunk 全部落入预告闭集，删除/修改行均为两必改与术语订正本身，余皆原样照搬。

**术语订正真值复算**：`tests/selftest_comfy_split_parity.py:948-949` `def git_blob_sha1(raw): return hashlib.sha1(b"blob %d\x00" % len(raw) + raw).hexdigest()`；`:978` `def p1_blob_pins()` 以 `git_blob_sha1` 判 raw / CRLF→LF 归一双态。v2.1 L241「git blob SHA-1 钉」术语正确，钉值与滚更义务未动。✓

## 终审重点 4：未改动关键锚未漂移抽查（v2.1 现读）

- **PKG 锚 24/23**：L73-74 工作树 24 件 / 已跟踪 23 件（未跟踪 1 件 `selftest_registry_hash_content_sync.py`），§C-1 逐件清单完整。✓
- **票 3 分类 156 件**：L207 深度 1 共 156 件，分类 54/23/17/53/1/2/3/2/1，字节锚派发时点快照口径保留。✓
- **票 5 凭据面 19 件**：L29 / L385 写死 6 凭据备份 + 13 `config.json.pre-*`（11 含 `key_snapshot_token` / 2 不含 `pre-p5reg`、`pre-subtoken-20261214`）= 19，未跟踪 `.bak-*` 13 件。✓
- **执行顺序**：L434-442 写死 G-1 → G-7 → 票 1 → 票 4 → 票 3 → 票 5 → 票 2 → G-8/G-9 → G-10 → G-12。✓
- **O-1 步骤 1/2-3**：L32 / L423 / L429 写死步骤 1 票 1 前独立小票、步骤 2/3 并入票 1 同窗附加义务；L105 步骤 1 锚 `fp_of` :422 补 `surrogateescape`。✓
- **M-1～M-7 修订对照表**（L25-31）与票体对应落点未被 v2.1 改动（diff 仅触及 M-3 行的注释锚订正）。✓

## 终审重点 5：原件只读与零副作用

v2 与 v2.1 均为未跟踪件，终审实测 v2 sha256 与锚一致（`e4e4f831…`），终审全程只读：`sha256sum` / `wc` / `diff -u` / `sed -n` / `grep -n` / `git status --porcelain` 仅查询，未运行任何测试册。`git status` 已修改恰 11 件，与复核件基线一致，终审未引入任何新改动；零代码改动、零文件移动/删除/重命名、零 git 写、零外发。唯一写入为本终审件。

## 自证

- 复算手段：`sha256sum` / `wc -c -l` / `diff -u` / `sed -n` 行号直读 / `grep -n` / `git status --porcelain`，全程只读，未运行测试册（文档终审不需执行面）。
- 写入面：仅本件 `.collab/audits/QA-终审-结构原则拆票v2.1-20261230.md`。
- 落盘后以 Bash 实测行数/字节数/sha256 并随回执上报。
