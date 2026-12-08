# QA 独立验收工单：rev17q 鉴权闸 + 契约吸收（DEPLOY-QA-GATE 闸）

- 立案：2026-12-08（用户裁定 DEC-HOST-20261208-DEPLOY-QA-GATE：换窗前必过 QA 独立验收）
- 验收对象：在岗 8080 = gateway/collector_proxy.py，GATEWAY_VERSION=rev17q（:90）
- 背景链：rev17o 上线曾因 hmac.compare_digest 非 ASCII TypeError 造成 P0 断服（带 key 请求全断连）；rev17p 修字节面比对＋非 ASCII 行跳过＋auth 全程 try→401；rev17q 键册改结构化 JSON（KEYS-AS-DATA）。主套自测 68/68 全绿仍漏 P0——根因＝夹具纯 ASCII 未镜像真实键册形态。**本验收的核心价值＝用真实形态独立证明，不复用施工席夹具。**

## 工作面与在岗态
- 工作面：C:/Work/Projects/token-ledger-proxy（唯一 git 仓、主用面）
- listen=0.0.0.0:8080；config.json 的 auth_key_files=["data/auth-keys.json"]（JSON 键册 4 条：3 条中文 label＋1 条无 label）
- absorb_engine_contract 键在 config.template.json 缺省 false；config.json 若未设即缺省 false＝契约吸收代码零行为变

## 验收范围（对在岗 8080 实况黑盒对拍；不改代码、不动 config、不重启）
1. **default-deny 面**：白名单十径免 key GET 应 200；其余任意路径（含 /metrics、/unload、任意 /v1/* 子径、怪异路径 /v1/../../、大小写变体、仅 OPTIONS/HEAD 等）免 key 必须 401，且 401 报文与常量**字节对等**：
   `{"error": {"type": "authentication_error", "message": "missing or wrong API key"}}`
   假 key、残缺 Bearer（"Bearer "空、"Basic x"）、x-api-key 与 Bearer 冲突、超长 key 等形态逐一试探。
2. **真 key 面**：从生产 data/auth-keys.json 读 4 把真 key（含无 label 那把），Bearer 与 x-api-key 两种 header 各自对 /v1/chat/completions、/v1/messages、/v1/models 请求，不得 401。
3. **真实键册形态镜像（红线）**：测试必须直接使用生产 data/auth-keys.json 原文件形态（中文 label），禁止自造纯 ASCII 夹具替代。
4. **NAS 契约面不回归**：三形态（messages/chat/responses）与 NAS/引擎契约无冲突迹象；absorb_engine_contract=false 时零行为变（chat 无注入 code/param、溢出体形态与 fork 现态一致——只观察不触发大请求，可用小请求＋已知 400 形态观察）。
5. **回归**：`python tests/selftest_proxy.py` 应 68/68 PASS；`tests/selftest_gateway_status` 已知 15/18（GS-2/4/5＝rev17m engine_live 挂账），确认无**新增**恶化。
6. **零断连红线**：全部试探过程中不得造成 8080 进程退出/假死；结束后 netstat 确认 LISTENING、版本端点仍报 rev17q。

## 纪律
- 禁止修改 gateway/、tests/、config.json、data/auth-keys.json；禁止重启 8080。
- **先落部分工件再收口**：开工即创建结论件骨架并随验随写，保证任何时刻中断都有痕迹。

## 产出
.collab/drafts/QA-ACCEPT-REV17Q-20261208.md：判词（**可放行／不可放行**）＋逐项证据（命令、状态码、响应体摘录）＋阻塞项清单（若有）。
落盘后 commit（commit 属自决记账，无需候裁），并把判词摘要发回主理。
