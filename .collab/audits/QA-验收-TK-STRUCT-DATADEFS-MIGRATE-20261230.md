# QA 独立验收：票 4 data-defs 逐文件迁移 + 票 1 必改归属修正件

- 验收席：data-defs-migrate-qa（software-team-qa 验收席）
- 日期：2026-12-30
- 验收对象（基线 `19adcdd` → HEAD `1c38e02`）：
  - `46a8ba7` 归属修正件：`.collab/returns/HJH-EXTRA-MODEL-PATHS-OWNERSHIP-20261230.md`
  - `0e00a9d` 票 4 迁移：`TK-STRUCT-DATADEFS-MIGRATE-20261230-1`
  - `1c38e02` 施工回执：`.collab/returns/TK-STRUCT-DATADEFS-MIGRATE-ENGINEER-RETURN-20261230.md`
- 验收依据：拆票 v2.1（`.collab/architect/结构原则拆票-models-plugins-data-archive-20261230-v2.1.md`）票 4 全文（§296 起）；票 1 QA 验收订正版（`.collab/audits/QA-验收-TK-STRUCT-PLUGINS-HOIST-20261230.md`）§7 出界点判定。
- 方法：独立现算，不信任工程师席回执自证。全部核验于 HEAD `1c38e02611ac65dace3cf8702646396320f3a050` 现读 / git 对象面执行；实跑合并单日志（`.scratch/QA-DATADEFS/accept.qalog`），复核后已删除临时日志与临时 worktree。

## 总判词

**DATADEFS-MIGRATE-QA: PASS**

票 4 迁移与票 1 必改归属修正件均闭合：9 件 `git mv` 全 R100、blob 逐字节恒等、读取锚按现读订正、引用面纯字面替换、parity 钉双态复算命中、9 册验收册全绿、红点抽查定谳与工程师席一致、无本票引入新红、原件未动、工作树已跟踪面干净。

## 1. 归属修正件（票 1 必改闭合）——闭合

- `git show 19adcdd -- gateway/models/extra_model_paths.yaml` 现读：仅一枚 hunk `@@ -50,6 +50,19 @@`，**+13 行、零删除**：`birefnet`（本地 `BiRefNet` 首行 + NAS UNC 追加行）+ `ViT` / `dlib` / `FaceRestore` / `Rembg` 五键，与修正件 §1 现读定谳一致。
- 修正件全文 49 行 / 5,069 B，sha256 `cb741206813219e3f783fc4ab413dc1c723f4571fd9bf330e67fceb82828f20d`，与派单一致。
- 内容核对：
  - 归属登记（§2）：归属 HJH 启用链（`hjh-enable-eng` 20261228），非票 1 射程。
  - 入链缘由如实登记（§2）：在途工作树残留被票 1 施工席 `git add` 误带，未掩饰。
  - QA 签锚点（§3）：引用票 1 QA 报告哈希 `8d884896…`（现读复核一致）+ §7「唯一必改＝★ 出界点」与推荐处置口径逐字摘录（现读票 1 QA §7:91-95 对照一致）。
  - 结论（§3 末）：「归属已登记、内容保持、无需回退」，即票 1 QA §7 推荐口径落地。
  - 票 2 前置确认（§4）：五键不随票 2 改动、票 2 只改 `:6` 注释与 junction 派生面、票 2 人类闸未解除——与拆票 v2.1 票 2 形制一致。
- 历史零改写：HEAD 父链现读 `1c38e02 → 0e00a9d → 46a8ba7 → 19adcdd` 单父线性，无 rebase/reset/amend 痕迹；`git diff 19adcdd HEAD -- gateway/models/extra_model_paths.yaml` 输出 **0 字节**（内容未被改动）。
- 判定：票 1 QA §7 唯一必改（★ 出界点）按推荐口径闭合，票 2 开工前置「归属登记」已满足。

## 2. 9 件归宿与内容零改动——通过

`git show --name-status 0e00a9d` 现读，9 件 rename 全 **R100**：

| 源 | 目标 | 状态 |
|---|---|---|
| `data-defs/backend-plugins-note.md` | `docs/backend-plugins.md`（改名） | R100 |
| `data-defs/cond-cache-kernel-spec.md` | `docs/cond-cache-kernel-spec.md` | R100 |
| `data-defs/env-profile-keys.md` | `docs/env-profile-keys.md` | R100 |
| `data-defs/gate-mechanism-note.md` | `docs/gate-mechanism-note.md` | R100 |
| `data-defs/guard-services-note.md` | `docs/guard-services-note.md` | R100 |
| `data-defs/keys-pull-note.md` | `docs/keys-pull-note.md` | R100 |
| `data-defs/render-hint-components.md` | `docs/render-hint-components.md` | R100 |
| `data-defs/benchmark-registry.json` | `gateway/benchmark-registry.json` | R100 |
| `data-defs/api-price-table.csv` | `reporting/api-price-table.csv` | R100 |

- 逐件 blob 对照（`git rev-parse 8226c6f:data-defs/<file>` vs `git rev-parse HEAD:<新路径>`）：9/9 SHA-1 **SAME**（判定以 blob 为准，csv/json 的 CRLF 工作树面 vs LF blob 差异属 autocrlf 归一、提交态 blob 恒等）。`git ls-files data-defs/` 零命中；磁盘 `data-defs/` 目录不存在。
- 提交 `0e00a9d` 规模：23 files、44 insertions / 32 deletions，与派单一致。

## 3. 读取锚订正——通过

- 票面字面失效现读定谳：`gateway/collector_proxy.py:77-78` `_SCRIPT_DIR` = `gateway/`、`_PKG_ROOT = os.path.dirname(_SCRIPT_DIR)` = 仓根；`tests/selftest_registry.py:28` `HERE` = 仓根。故票面字面 `os.path.join(_PKG_ROOT, "benchmark-registry.json")` / `os.path.join(HERE, "benchmark-registry.json")` 确会落仓根错位，施工席改带 `gateway` 段为正确处置。
- 现读改后行：`collector_proxy.py:1233-1234` 与 `:1240-1242` 均为 `os.path.join(_PKG_ROOT, "gateway", "benchmark-registry.json")`；`tests/selftest_registry.py:29` 为 `os.path.join(HERE, "gateway", "benchmark-registry.json")`。
- 实跑 `tests/selftest_registry.py`：**6/6 PASS**（rc=0）。

## 4. 引用面替换——通过

`git show 0e00a9d` 代码面 diff 逐件抽查：14 文件 30 行纯字面替换，改动仅 `data-defs/` → `docs/`、`data-defs/api-price-table.csv` → `reporting/api-price-table.csv`、读取锚补 `gateway` 段；含 `plugins/comfy_split/split_gateway.py`、`split_rules.py` 两处裸字面「data-defs 落位件」→「docs 落位件」、4 个测试锚与钉文案（T5、G-K8①、ROSTER、NOTE）——无行为改动、无其他字面变动。

全仓 `grep -rn 'data-defs'`（排除 `.collab/` 历史件、`.scratch/`、`.work/`）剩余字面逐条定性：

- `*.py` 仅 `tests/selftest_comfy_split_parity.py:199-200/918-919` 四行滚钉注释（旧→新对照，非引用点，保留正确）。
- `*.md` 剩余：`CHANGELOG.md` 2 处（历史事件登记）、`MANIFEST.md` 6 处（历史搬迁登记）、`docs/STRUCTURE.md` 2 处（目录清单待 G-12 扩充滚）、`docs/unigw-architecture.md` 1 处、`docs/watch-guard-contract.md` 1 处（现行文档引用，待后续文档滚更票——拆票 v2.1 票 4 row 6/7 口径「不强制回改」）、迁入件正文自述 3 处（`docs/cond-cache-kernel-spec.md` 头注/落位注、`docs/gate-mechanism-note.md` 标题，属 9 件内容零改动约束内、不得顺带编辑）。
- `.collab/` 内 343 处均为历史件 append-only 在册，零触碰。

## 5. parity 钉滚更——通过

按册内算式（`git_blob_sha1(raw)` 与 `git_blob_sha1(raw.replace(b"\r\n", b"\n"))`）对工作树实算：

| 件 | raw | norm（钉值） | 钉文 |
|---|---|---|---|
| `plugins/comfy_split/split_gateway.py` | `ec3e88ec5268c372bf6a4d97d12cef83b8f36a98` | `613e6a15ee1253ee6f3aa7276394582037cecbbd` | 命中 `:923` |
| `plugins/comfy_split/split_rules.py` | `6fd05db3d2229149d06bdcc06678341b221db2e9` | `6d8a3d72dc184d9f687667cd0de8274b11b82d9e` | 命中 `:204` |

旧钉 `643b0ec5…` / `2faab870…` 随注在案（`:922`/`:203`），raw 态随注双态并收——与工程师席回执一致。`tests/selftest_comfy_split_parity.py` 实跑 **78/78**（见 §6）。

## 6. 实跑验收册（单次调用合并执行，单日志）——全绿

解释器 `C:/Work/ComfyUI-cu130/py-base-cu130/python.exe`，9 册合并一次调用、输出重定向 `.scratch/QA-DATADEFS/accept.qalog`（复核后已删除）：

| 册 | 结果 |
|---|---|
| `selftest_registry.py` | 6/6 PASS，rc=0 |
| `selftest_plugin_registry.py` | 77 passed, 0 failed，rc=0 |
| `selftest_env_profile.py` | 17 passed, 0 failed，rc=0 |
| `selftest_observability_container.py` | 28 passed, 0 failed，rc=0 |
| `selftest_keys_pull.py` | 11 passed, 0 failed，rc=0 |
| `selftest_daily_report.py` | 20/20 PASS，rc=0 |
| `selftest_termdom_rename.py` | 232 passed, 0 failed，rc=0 |
| `selftest_proxy.py` | 136/136 PASS，rc=0 |
| `selftest_comfy_split_parity.py` | 78 passed, 0 failed，rc=0 |

## 7. 全量 48 册 32 绿 / 16 红基线对照——抽查定谳一致，无本票新红

按派单抽查至少 3 册红点（三类各一例）+ monitor 复跑，独立实跑：

1. **基线同红一册 `selftest_consume_legs.py`**：HEAD 红点 5 条（C8 两件 blob 钉过期 + 行数 3694≠3377、C9 h_prompt 段 sha1/行数漂移）；临时 worktree 检出基线 `19adcdd` 同解释器实跑同册：4 条红（C8 collector_proxy blob/行数、C9 sha1/行数），C9 段行数同样 110≠108。C8/C9 钉锚过期属基线在册红（票 1 QA §7 必改闭合路径观察项 2 已登记），票 4 只动 collector_proxy 两行读取锚与 observability_container 两行注释，C8 对两件的过期钉在基线已红。**非本票引入。**
2. **R7b `selftest_registry_consume.py`**：HEAD 55 passed, 1 failed，唯一红点 `R7b gateway face zero translation vocab`，命中 `tokenizer.json:synonym` / `vocab.json:synonym`（未跟踪权重面）——与票 1 QA §6.3 / §7 观察项定谳一致，环境面。**非本票引入。**
3. **SAFE_DELETE 拦截类**：`selftest_stdio_tee.py` HEAD 复跑 7/7 绿（rc=0）——该册红点随 `.scratch/<票号>/guard` 夹具残留态而变（工程师席「HEAD 红基线绿 5 册红点均为 `[safe-delete][SAFE_DELETE_BULK_CONFIRM_REQUIRED]` 护栏拦截」定谳属夹具清理环境面，实跑确认该册不涉本票改动面——其红点机理为 `.scratch` 夹具清理护栏，基线 worktree 无该拦截故绿）。同类 `selftest_taskerr.py` 现读 `SCRATCH = .scratch/TK-OPS-TASKERR-20261220-1/guard` 夹具面坐实。**非本票引入。**
4. `selftest_monitor.py` 复跑 **106/106 PASS**（并发清理竞态首轮红、复跑绿，与工程师席定谳一致）。
- 基线 worktree 已 `git worktree remove --force` 清理，`git worktree list` 仅主仓。
- 未发现本票引入的新红：票 4 改动面（9 件搬迁 + 引用面字面 + 两行读取锚 + parity 钉）对应 9 册验收册全绿；抽查三类红点性质与工程师席定谳一致。

## 8. 原件未动与工作树干净——通过

- 拆票 v2.1：472 行，sha256 `7ff96146b3f9790c7985b5cf8dc60afd8590ae9806ea731d6d66086e4e62341f` 现读一致。
- 票 1 QA 验收订正版：107 行 / 16,575 B，sha256 `8d884896395303d3494432f37b2d6c36197993caefc27ccc8440413e33662d4c` 现读一致。
- 票 1 施工回执：sha256 `f2be66e3d111be2e105589445dcdb4cda277dd12dca271312937007b4c73dbcd` 现读一致。
- 施工回执 `1c38e02`：97 行 / 9,715 B，sha256 `f0f029174607b90a49bbc3bd5cba26d460a0dcaec0e26e9bfb3af458c9380943` 现读一致。
- `git status --short --untracked-files=no` 零行（已跟踪面干净）；验收全程零代码改动、零提交、零 git 写（仅临时 worktree 检出对照后已清理）。

## 验收结论

**DATADEFS-MIGRATE-QA: PASS**

票 4 迁移射程（9 件归宿 / 读取锚 / 引用面 / parity 钉）与票 1 必改归属修正件全部闭合；无必改项。残留 `data-defs` 字面均为历史件 / 迁入件正文自述 / parity 滚钉对照，登记备查（`docs/STRUCTURE.md` 清单与 `docs/watch-guard-contract.md`、`docs/unigw-architecture.md` 现行引用待后续文档滚更票）。票 2 开工前置「归属登记」已满足。

— data-defs-migrate-qa，2026-12-30
