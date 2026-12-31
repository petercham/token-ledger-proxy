# 回流件 TK-FIX-GATEWAY-8080-ALIAS-400-20261228-1：技术所有权复核

- 票 ID：TK-FIX-GATEWAY-8080-ALIAS-400-20261228-1
- 席位 ID：alias400-arch-ownership（架构席独立复核实例）
- 复核态：**完成——五项确认、一项修订（修订 5）**
- 复核件：`.collab/architect/技术所有权复核-8080别名400-20261228.md`
- 同步修订：设计文末修订 5 记录（§四-0-4 触发门、§四-1 谓词 4 门前提、§七-2 T14）；票文末修订 5 记录（§二-1-6、§二-2-1 前置门钉死、§三-6 T14）
- 复核基线：`gateway/collector_proxy.py` 现读 3634 行（HEAD `b8a5a41` 未提交）、设计修订 4（69,630 字节）、票（29,757 字节）、施工回流件（9,641 字节）、QA 复审判词「通过可施工」

## ① 复核结论（六项逐项）

| # | 技术选择 | 结论 | 判据摘要 |
|---|---|---|---|
| 1 | `alias400_retry` 缺省 true + 取数面缺位 fail-closed | **确认** | 开关缺位取真只进取数门；canonical None 时 `_rewrite_predicates` 恒假、逐字节转发（T12/T7 已钉）；缺省 false 使新装静默退回别名透传隐患，违用户裁定 |
| 2 | `upstream_error_capture` 缺省 true、`upstream_error_max_bytes` 缺省 512、bool 按非 int 收敛 | **确认** | 捕获只读上游错误体字节、回样零改动、fail-soft；512 覆盖引擎 400 句式锚 + 余量；bool 排除与 `_fit_rewrite` / `_pos` 先例同形（防收敛为 1 字节） |
| 3 | 双 400 回样取第一个、捕获腿记第二个 | **确认** | 首发报文归因信息完整、第二发 model 面增量为零；回样取首保客户端语义等价，捕获记终局与 `model_retry` 同行可定谳（T2 已钉） |
| 4 | `_ENGINE_MODELS_TTL_S = 30.0` | **确认** | 转发面语义 vs GPU 探针展示面（2.0s）分层成立；后端登记漂移分钟计，30s 收敛延迟无感知、上游 GET 摊薄；None 不入缓存兜瞬时失败 |
| 5 | None 不入缓存 + force_refresh 至多一次（旁路 TTL） | **修订（R-1）** | (a) 选型成立、优于 (b) 退化谓词单测；但重试判定段 `force_refresh` 调用缺 `alias400_retry` 前置门（:3042-3053 无条件取数），置假时对话腿 400 仍发 `/v1/models` GET，违反触发门钉死与 §四回滚承诺 |
| 6 | loaded 筛选 `status.value == "loaded"`；任一 loaded 行 `id` 脏值 → 整体 None | **确认** | `/v1/models` 返回全部已配置行（含占位行），只筛 loaded 行是唯一与引擎语义对齐的判据；脏 id 整体 fail-closed 优于跳过取其余（登记面脏误读为单模型确定的风险） |

## ② 返工清单（工程师席按修订 5 执行，本席零代码）

1. `gateway/collector_proxy.py` 重试判定段（现 :3042-3056）：`force_refresh` 调用前加 `kind == "openai" and _retry_config(cfg)` 前置门——与入口腿（:2918）同形；门外直接 `raise` 走外层终局。谓词签名、状态机、取数腿、config 键零改。
2. `tests/selftest_proxy.py` 增 T14 臂：`alias400_retry=false` 配置重启段 + 对话腿 400（`models-single` 臂在位）→ `MODELS_HITS` delta == 0、upstream 对话命中 1 次、无 `model_retry`、无 `model_alias`、回样原样 400。
3. 返工后全量自测：T1–T14 全部 PASS（唯一既有 FAIL `keydist ③-7` 编码守卫为基线污染，非本票写域）；静态钉三件零命中；返工回流件登记 T14 采用形态。

## ③ 边界申报

- 零代码、零进程、零 key 册：本复核只读代码、设计、票、自测与回流件，未运行自测、未杀/重启任何进程、未触碰施工件与测试件（返工由工程师席执行）。
- 六项选型本体除 R-1 门缺位外冻结：缺省值、截断、回样取首、TTL、loaded 筛选、None 不入缓存 + force_refresh (a) 选型均按已施工形制确认，无修订。
- 主理人据此派 QA 独立验收的路径**须待修订 5 返工与 QA 复审闭合后**执行；本回流件不构成可验收放行。
