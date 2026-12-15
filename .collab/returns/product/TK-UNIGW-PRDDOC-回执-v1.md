# TK-UNIGW-PRDDOC-20261216-1 · 产品席回执 v1

- 席位：产品
- 日期：2026-12-16

## 产出

- 草案一枚：`.collab/drafts/PRDDOC/产品需求书-v0.1.md`（六节体例按票面要件 1–6＋末行基准日/版本面值）

## 自审读数（DOCPROD 判据）

- 对草案正文跑自审 grep 模式 `TK-|OPS-|[0-9a-f]{7,}|刀[一二]|取证|沿册|挂账|候A|租约|签注`（大小写不敏感，另含 `facade`）＝**零命中**。
- 正文零票号、零 commit 哈希、零席位术语、零过程词。

## 面值对账口径（现读实测，未照抄开票提示）

- 内核版本针：`gateway/collector_proxy.py:286` `GATEWAY_VERSION = "rev17z"`＝现读属实。
- 插件申报：`gateway/plugins/comfy_split/plugin_declaration.json` `plugin_id = "comfy-split-gateway"`；`guard_entries` 三枚＝comfy-A/1101/role D、comfy-B/2001/role T、comfy-V6/3001/role V＝现读属实。
- `/comfy/status` 面形制：`comfy_gateway.py` `h_gateway_status`＝`ports` 行键 `vport/open/upstream_up/role`＋`in_flight` 逐 vport＋顶层 `role`＝现读属实。
- 业务路由册：`comfy_gateway.py:4072-4094` 现读（prompt/history/queue/view/object_info/system_stats/free/interrupt/ws/status/ports/metering）。
- key 闸：内核面 `_AUTH_ALLOW` 白名单闭集＋default-deny（`collector_proxy.py:1177-1182`）；插件面 method×path 全矩阵 default-deny＋`gateway_keys.json` 指纹账本（`keyauth.py`＋example 模板）＝现读属实。
- 依赖边界：`requirements.txt` 仅 `psutil>=5.9`（注释自证主链纯标准库）；插件 `comfy_gateway.py:53` `import aiohttp`；`requirements.txt` 不含 aiohttp＝冲突面属实，已入呈拍一。
- 插件装载＝配置键 `backend_plugins` 登记驱动（`plugin_registry.py` 热读＋`plugin_bootstrap.py` 接线；`config.json.example` 缺省空数组）＝「未登记零痕迹」口径现读属实。

## 呈拍两枚（未代拍，详见草案第六节）

1. 插件 aiohttp 依赖对外口径：甲＝并入 requirements 全家桶（主链零依赖叙事需改单一口径）／乙＝文档声明边界「主链零依赖·插件腿需 aiohttp」（装机者启用生成域需自补一步）。
2. 插件装机定位：甲＝默认随包（安装工序增插件安置步，说明书变厚）／乙＝选配单列（主链工序加边界句，生成能力可发现性降）。

## 边界申报

- 只写草案＋本回执两枚；未改 README、未 commit、未 push。
- `DECISIONS.md` 全文与 `keyauth.py`（内核）读取遭敏感检测拦回显＝未绕行未重试，三裁口径改以命名域相关代码现读＋申报面＋票面背景交叉核证，草案内未引用被拦文件原文。
