# 回流件（只读调查）VRAM-RETIRE-BASALT-BOUNDARY-VERIFY-20261226

- 调查席：vram-basalt-boundary-verify；日期：2026-12-26
- 交付件：`.collab/evidence/VRAM-RETIRE-BASALT-BOUNDARY-VERIFY-20261226.md`
- 大小：15691 字节；md5：`231149464718b8c09761037b3450bc7c`
- 纪律自证：零改文件（报告＋本回流件除外）；零进程操作；零 `/free`；零 git 写；未读 `api-key.txt`/`team-keys.txt`。

## 结论（≤8 行）

1. Basalt 分层保护载体 = 配置文件 `launch/glimmer-1.5-30b-0.10.0.json`（`gpu:"0"` + `vram-reserve-mib:700`）＋ `start-basalt.bat:32` 钉死默认配置；现岗 PID 89372 实参与配置逐项一致，无 `--vram-headroom`（该旗标属 ComfyUI 宿主）。
2. 13 个 M 文件 `git diff HEAD` 对 `headroom|reserve-vram|vram-headroom|basalt|--gpu|highvram|lowvram|normalvram` 零命中（计数 0）；`vram` 命中全部落在网关显存准入腿退役本身。
3. 退役后网关剩余 VRAM 面：`_resident_observe` 只落归因行永不拒；RAM 腿 `/free` 只置段宿主卸载旗标、消费须等下次 prompt；全部 `/free` 目标闭集 1101/2001/3001，对 8787 零请求面。
4. 2001（75644）＋3001（61892）＋Basalt（89372）同卡 GPU0 现读属实，实跑 headroom 均 12；`samecard_gate` 申报 `value=true` 在位、diff 未动；退役对 `_lane_worker`/`_samecard_gate_conflict` 零行为改动。
5. **边界确认：退役只动网关显存准入腿，Basalt 分层 VRAM 保护宿主侧 flag 与网关零交集。**
6. 入链：13 个 M 文件无任何文件横跨 Basalt 保护面，可按原两票切分入链；`split_gateway.py` 双票同文件行域分离（显存腿 vs TE-SM 段），分段提交即可。
7. 未证项 5 枚已在报告 §六 诚实申报（档案 launch 过期、PID 9964 双开分工、看门狗 comfy 拉起 flag 来源、自测未跑、显存下沉行为未实测）。
