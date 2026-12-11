# INTK-IN-20261211-KEYDIST · 外部工单收件登记

- 来源件＝comfy-split-gateway 仓 `.collab/decisions/EXT-2026-12-11-keydist-proxy-receiver-v1.md`（rev-4 定版；迁位后 blob 2325ed9a2ea3a73ee4d16f92dcb51e35283a97aa／91 行＋四枚 rev 勘正节）
- 收件时点＝2026-12-11 11:1x（用户转递）
- 类型＝审查审计（R-1 缺陷登记）＋产品需求（R-2 接收腿）双诉求，带声明性先序 R-1→R-2

## 本面现势判定（主理只读取证当轮现跑）

- **R-1（入栈闸 fail-closed）＝本面已闭合**，工单钉码为陈旧拷贝：
  - 工单取证枚一钉 `C:/Work/LLM/Strata/dist/strata-ledger-proxy/collector_proxy.py`＝666 行 blob 7658496b…＝**旧 dist 拷贝**（2026-11-09 发行形态，无鉴权闸世代）。
  - 本面真源＝`gateway/collector_proxy.py` 2,011 行 rev17s：default-deny 鉴权闸（OPS-1208-GWKEYAUTH，rev17o 起）、白名单闭集外全径 must-key、键册 fail-closed、401 verbatim 引擎字节体；**拒行独立台账**（rejects-<day>.jsonl，带 fp/ip/route/method 归因＝INTK-0001 拆分链，恰与工单取证枚三 reject_key 族形制对称）。
  - 在岗直证＝POST /v1/chat/completions keyless → `{"error":{"type":"authentication_error",...}}`（当轮 curl 现测）。
  - 结论＝R-1 定性对旧拷贝成立、对现势不成立；本面按「已消费」销账，回执引用工单取证枚三对称基准（拒行归因＋fail-closed 三态语义齐备：keys 册不可读＝全拒 fail-closed＝其③语义）。
- **R-2（册来源集中化接收腿）＝新诉求，真依赖阻塞**：NAS 统一接口供给侧未建成（工单自陈「真机腿 6/7 候 NAS 供给侧首下发」）。契约四点是：全量快照 fp8→label＋"_usage" 版本行；fp 律同款（本面 key_identity sha256[:8] 已逐字同款）；pull＋订阅 token；落点形制归本面自定。
  - 落点形制预判（非承诺）：本面键册 JSON（auth_key_files，mtime 热读）已支持多册并集＝集中册到达后可作新增册落点；**注意契约 payload＝fp8→label 映射只够喂归因标签层（key_labels 兼容覆盖层），喂不动鉴权键环（键环比对需裸 key）**——该语义缝隙需与发单面在 NAS 供给侧定案前对齐，属收口拍议题。
- 先序声明知悉：R-1 先于 R-2；本面 R-1 已在产（rev17s 在盘，在岗 rev17r 亦含闸＝rev17o 起每代都有），先序事实上满足。

## 路由

- R-1＝不建票（已闭合），销账回执＝本件＋向发单面回流引用其对称基准。
- R-2＝挂候裁序列：NAS 供给侧首下发＝面外真依赖（非自设闸）；供给侧上线前不预建空腿（无可对端点）。供给侧就绪知会到达即开接收腿维护票。
