# 回流件：TK-STRUCT-IMPORT-NORMALIZE-G10-20261231-1（G-10 import 归一·部分可归一）

- 回流型：**部分完成**（九册中 consume_legs 既存红经 stash 基线对照定谳非本票归因；其余八册全绿，详见 §四）
- 施工席：g10-import-eng（工程席·一票一新鲜实例）
- 依据：`.collab/architect/G-10-import-normalize-design-20261231.md`（G10-DESIGN-REVERIFY3 首行 PASS）
- 基线：HEAD `69a7b49`（施工前工作树已跟踪面干净，`git diff` 零行）；**未提交**（主理人裁定后入链）

## 一、写域逐件 diff 摘要（闭集内，零业务逻辑变更）

新增（两枚，零 import 语句·AST 直证）：

1. `gateway/__init__.py`（15 行）：包域声明＝服务主链（反代＋看护＋换载闸＋内核族）＋依赖单向红线（内核族不 import 插件代码），形制对齐 `plugins/__init__.py`。
2. `plugins/comfy_split/__init__.py`（17 行）：包域声明＝ComfyUI 分段插件本体＋import 闭集红线（stdlib ∪ {aiohttp, yaml} ∪ 兄弟叶 ∪ keyauth），含兄弟叶扁平形制保留理由（§四.1）。

补守卫（`if X not in sys.path:` 包装行独立成行、插入语句缩进、注入表达式零变、各净增 1 行）：

3. `gateway/collector_proxy.py` :79-80 两处（`_SCRIPT_DIR`、monitor 注入），后续行号顺延 +2。
4. `gateway/keys_pull.py` :57 一处。
5. `gateway/ledger_watchdog.py` :98 一处。
6. `gateway/switch_proxy.py` :46 一处。

7. `gateway/plugin_bootstrap.py` :183 仅注释补「保留理由＝插件兄弟叶扁平 import 形制（G-10 裁定）」；插入语句零触；:105 注释漂移（O-2）未顺手订正。

8. `tests/selftest_comfy_split_parity.py`（唯一落点）：① `__init__.py` 入 `PINNED`（blade `M-E`）；② `STAGE` 注释随登 `rev-IMPORT-NORMALIZE-G10`、计数 21→22 枚；③ 新增 `p7_package_markers()` 断言（两枚 `__init__.py` 在场且 AST 零 import）＋`main()` 调用。`p0_dir_closure()` / `p1_blob_pins()` / `p2_import_closure()` / `p3_behaviour_baseline()` 四函数体零触（`git diff` 仅 PINNED 增条目＋注释＋断言＋调用行）。

零相对 import 转换、零注入点删除、零业务逻辑变更；`split_gateway.py` 零触（钉 `46ef4c7a75cf88b15d5647375f0445404d28c11f` 零滚更）。

## 二、钉值现算

- `plugins/comfy_split/__init__.py`：`git hash-object` 现算 **`71fb110d08468661d3d892c8c2cb8d81167f3821`**（raw 态与 CRLF→LF 归一态一致·LF 工作面·`or` 语义入册）。

## 三、grep 读数（基线对照）

- `grep -rn 'sys.path.insert' gateway/ plugins/comfy_split/`：**14 行 / 11 文件**（与基线相同，无增无删）。
- `grep -rn 'from \.' gateway/ plugins/comfy_split/`：**零命中**。
- `python -c "import gateway; import plugins.comfy_split"`（仓根）：零副作用——`aiohttp` / `split_gateway` / `collector_proxy` 均未入 `sys.modules`。
- `python -m py_compile` 七件：COMPILE_OK。

## 四、九册逐册读数

| 守卫册 | 读数 | 备注 |
|---|---|---|
| `tests/selftest_comfy_split_parity.py` | **94 passed, 0 failed**（+P7 四行 PASS：两枚在场＋零 import） | P0 恰 22 枚；P1 `__init__.py` 钉 `71fb110d…` PASS；`split_gateway.py` 钉零滚更 |
| `tests/selftest_bzone_hooks.py` | **7 green, 0 red** | |
| `tests/selftest_plugin_registry.py` | **77 passed, 0 failed** | |
| `tests/selftest_consume_legs.py` | **15 green, 5 red** | **既存红·非本票归因**：C8×3（observability_container/collector_proxy blob 漂移，锚旧钉）＋C9×2（`split_gateway.py` `h_prompt` 段 110 行/b2c333ed…≠钉 108 行/b2a531df…）。`git stash -u` 回基线 HEAD 69a7b49（本票改动全撤）复跑同为 15 绿/5 红、FAIL 行逐字相同；本票零触 `split_gateway.py`/`observability_container.py`、仅对 `collector_proxy.py` 守卫包装——C8 collector_proxy 钉锚在途 +45 行已入链状态之前，亦非本票。stash pop 已恢复本票改动（`git stash list` 空） |
| `tests/selftest_termdom_rename.py` | **232 passed, 0 failed**（基座 `py-base-cu130` 解释器） | 系统 `python` 缺 aiohttp 直接报错（册头口径＝基座 anaconda，解释器口径问题非本票） |
| `tests/selftest_registry_consume.py` | **56 passed, 0 failed**（基座 `py-base-cu130` 解释器） | 同上 |
| `tests/selftest_llm_probe.py` | **6 green, 0 red** | |
| `tests/selftest_gate_registry.py` | **8 green, 0 red** | |
| `tests/selftest_env_profile.py` | **17 passed, 0 failed** | |

## 五、出界自检

- 守卫册红归因本票：无（consume_legs 红为基线既存，stash 对照闭合）。
- `__init__.py` 出现 import / 相对 import / 注入点删除 / `split_gateway.py` 被触碰 / tests 判定结构改动：均无。
- 未 `git commit`。

## 六、待主理人裁定

`consume_legs` C8/C9 既存红的钉值滚更面（锚 `split_gateway.py` `h_prompt` 段与 `collector_proxy.py` blob）不在本票写域闭集内，请另立滚更处置或并入后续票；本票 diff 与之零交叉。
