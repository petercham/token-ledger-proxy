# ext · 环境资产面（utility 运行机域）· U-05 yoloe 权重离线导入请求工单（草案·2026-12-17）

性质＝**v1 投递态**（主理人核定升格经 outbox 转递通道投递运行机环境面领办；环境件人工处置诉求·零施工令）。体例沿 outbox 先例 3606ba5 八字段裁剪形制。归属判定结论先行：**U-05 非 A/B 任何一侧码面职责，系运行机环境资产缺席**——依据三条在册互证：①蓝本 :26「权重缺席（yoloe-26s-seg.pt·auto_download 无外联通道）｜**环境件非码面**（NAS 侧补权重或供离线通道）｜候窗人工处置」；②判词 §三主表 U-05 行「completed=True 而 outputs=[]」＋§八.6「yoloe 权重离线通道（环境件人工处置）」；③FIX-D2-OPS-FULL 票 :26/:53/:94 在册：yoloe api 形模板可注入但含 `_readme` 顶层键被 C 拒案型随登、权重缺席 error 面上报如实（FU-5 预钉）——即 **A 受理链与 B 转发链行为均正确**（受理 200 completed 回执形制无错），断点纯在权重文件不在位。

## 一、现象段（在册铁证转录）

- U-05 格输入原文：「检测下这张图里都有什么物体，给我类别和坐标」（casebook v1 照录）。
- 现势读数：cfire 受理 200 pid=3c16d507 completed=True 而 outputs=[]（判词 §三主表）；同族 U-01/U-02/U-03 utility 三枚真产物恒等绿在册——**utility 执行链本身健全**，唯 yoloe 条目权重缺。
- 结构性根因：C 无外联通道→ultralytics auto_download 路径死路；权重 yoloe-26s-seg.pt 需人工离线导入运行机模型目录。

## 二、诉求闭集二问（独立可销）

- **Q-1〔补重请求〕**：请在 utility workflow 实际运行机（AI-Space002 域 comfy 模型目录所在机）离线导入 `yoloe-26s-seg.pt` 权重（源＝ultralytics 官方发布物，经有外联介质中转）。回执要素＝导入完成读数（模型目录 ls 对照或一次实调 completed∧outputs 非空）。
- **Q-2〔不供申明〕**：若判定不供该权重，请明示口径——A/产品侧将转缩面条目申名流程（yoloe detect 能力自对外承诺清单除名具名声明），避免验收面持续挂红误导上线判断。

## 三、邻域注记（候并案考量非本票主张）

U-04 face_detect（🟡DEF-FG-2）与本件同属 utility 供给族但根因异侧：U-04＝B 名册治理域缺陷（available_models 自含 face_detect 而同拒 model_not_found·矛盾铁证·候另票），**勿与本权重件并账**。yoloe `_readme` 顶层键拒收案型（D2 票 FU-5）待 Q-1 落地复测时一并观察是否再现。

## 四、依据链

①判词 7cbd0e4 §三主表 U-05 行/§八.6；②蓝本 2026-12-16-QA-UAT-A-RERUN-BLUEPRINT-draft-v1.md :26/:38；③FIX-D2-OPS-FULL 票 :26/:31/:53/:94；④casebook U-05 输入原文（QA-R66 casebook_ref.md 沿用件）。

## 五、状态面与效力申明

本件状态＝**草案·候主理路由**（目标投递面＝决策者/池主人工处置窗或 C 侧运维席，由主理人择一裁携）。工程席对运行机文件系统零写权零探针申明；全程零开火；凭据零明文。**C 私有盲区申明**随件：权重应落的确切目录路径以贵侧 models 目录实况为准，本件不猜路径字面。

*草拟＝工程席 eng-red-clear1（一票一新鲜实例·−RED-CLEAR-WAVE1·2026-12-17 HKT·纯本地零开火零 NAS 触）。临时物居 .scratch/ENG-RED-CLEAR1/ 不入仓。*