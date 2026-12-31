# 回流件：Basalt 第一居民边界拉起 flag 来源调查

- 类型：完成（只读调查）
- 日期：2026-12-26
- 席位：basalt-headroom-source-verify

## 产物

| 产物 | 路径 | 大小 | md5 |
|---|---|---|---|
| 调查报告 | `.collab/evidence/BASALT-FIRST-RESIDENT-HEADROOM-SOURCE-20261226.md` | 21,374 B | `0424a807e637d9783a3b155b28df3d06` |

## 结论（≤8 行）

1. 拉起 flag 来源＝宿主 bat 硬编码：看门狗只 Popen `config.json` 的 `cmd.exe /c <bat>`（`ledger_watchdog.py:733`），flag 在 `start_comfyui_tv.bat:105` / `start_comfyui_vae.bat:66` 写死 12；`ledger_watchdog.py` grep `headroom|reserve|vram|VRAM` 零命中。
2. 档案 `data/gateway_profile.json` `hosts[].launch` headroom 2（mtime 2026-12-24）与两处 `launch_flags_mirror`（`config.json:305-327`、`plugin_declaration.json:160-164`）均为描述面，无执行消费点（`split_gateway.py:181-182` 只取 name/url）——死数据，重拉不降级。
3. 现岗：61892（3001，12-22）/ 75644（2001，12-24）/ 22464（1101，12-25 15:56，无 headroom）/ 89372（Basalt，12-25 22:26，`--vram-reserve-mib 700 --gpu 0`）；Basalt 非启动首发，「第一居民」＝钉卡优先＋reserve 语义＋看门狗 family 排序。
4. headroom（GiB，`cli_args.py:177`）只在 DynamicVRAM 生效（`main.py:296`）；`--highvram` 关 DynamicVRAM（`cli_args.py:339`），3001 的 `--vram-headroom 12` 空写。
5. Basalt `vram-reserve-mib`（`flags.toml:351-353`）＝Basalt 自留（expert-cache auto 减项），非对他者预留；与 headroom 12 语义面不相交、叠加生效。
6. 网关零下发面：无启动 flag 注入、无图内显存节点；剩余＝`_resident_observe` 归因行 + RAM 腿 `/free` 旗标（段宿主闭集）+ `vram_lines` 残留段（无读点）+ 观测上报。
7. 风险登记（零改）：镜像面失真（B 停在 2）与 3001 headroom 空写，建议另票订正镜像/档案至 bat 现值，3001 空写保留与否交架构裁定。
8. 纪律自证：零改文件（报告＋回流除外）、零进程操作、零提交；`git status` 的 13 个 M 为既有退役施工未入链件，本席未触碰。
