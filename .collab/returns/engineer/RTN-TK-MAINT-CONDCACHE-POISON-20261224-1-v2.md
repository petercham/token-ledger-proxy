# RTN-TK-MAINT-CONDCACHE-POISON-20261224-1-v2 — 清盘段执行回流件（本轮实跑输出）

- 票 ID：`TK-MAINT-CONDCACHE-POISON-20261224-1`
- 席位：工程师席 `poison-eng`
- 基线 HEAD：`c2e1abd`（名单门代码段已入链 `3a58418`）
- 本件只写本轮实跑输出与独立复验结果。上一轮无证据回报已作废（根因：工具默认根走 `env.work_dir()`，`GATEWAY_WORK` 未设时回落 `.work` 空目录）；本轮全程钉死 `GATEWAY_WORK=data/comfy-split-leg`（真实缓存根＝`plugin_declaration.py:107` 声明值）。
- 零碰网关代码/配置/进程，零碰 3001/hfree。

## 一、dry-run（实跑原始 stdout）

命令：`GATEWAY_WORK=data/comfy-split-leg python gateway/plugins/comfy_split/condcache_purge_tool.py`

```
[condcache-purge] 运维约束：实删窗须在 cond_cache 开关关态或网关停态运行（避免与网关进程索引写竞态＝票面 §②-4 白纸）
[condcache-purge] 点名清单 fp=['e0d8c7215f43e47ae819ed88']
[condcache-purge] DRY-RUN 待删 fp=e0d8c7215f43e47ae819ed88
[condcache-purge] dry-run 零删＝实删须显式旗标 --apply
EXIT=0
```

## 二、--apply（实跑原始 stdout）

命令：`GATEWAY_WORK=data/comfy-split-leg python gateway/plugins/comfy_split/condcache_purge_tool.py --apply`

```
[condcache-purge] 运维约束：实删窗须在 cond_cache 开关关态或网关停态运行（避免与网关进程索引写竞态＝票面 §②-4 白纸）
[condcache-purge] 点名清单 fp=['e0d8c7215f43e47ae819ed88']
[condcache-purge] purged fp=e0d8c7215f43e47ae819ed88（条目件具名点删＋index 摘行）
[condcache-purge] 实删完成：fp=['e0d8c7215f43e47ae819ed88']
EXIT=0
```

## 三、独立复验（实跑原始输出）

1. `ls -la data/comfy-split-leg/cache/cond_cache/ | grep -i e0d8` → 无输出，`grep-e0d8-in-ls EXIT=1`（两个 `facade_cfp_e0d8c7215f43e47ae819ed88_{neg,pos}.safetensors` 不在目录中）；
2. `grep -c e0d8c7215f43e47ae819ed88 data/comfy-split-leg/cache/cond_cache/index.json` → `0`；
3. 索引现读：`entries: 28  e0d8 in entries: False`（执行前 29 条，减 1）；
4. apply 后无参干跑（带 `GATEWAY_WORK`）：

```
[condcache-purge] 运维约束：实删窗须在 cond_cache 开关关态或网关停态运行（避免与网关进程索引写竞态＝票面 §②-4 白纸）
[condcache-purge] 点名清单 fp=['e0d8c7215f43e47ae819ed88']
[condcache-purge] 零毒条目现势＝目标清单为空（清理目标零态即达成）
EXIT=0
```

## 四、判定

毒指纹 `e0d8c7215f43e47ae819ed88` 已清：两件在盘文件缺位、索引摘行（29→28）、工具复跑报零毒条目现势。命中侧名单门（`3a58418`）与本轮清盘双面闭合。
