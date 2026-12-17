# ext · A 侧 · U-05 yoloe 权重离线导入请求回执（C 侧·2026-12-17）

性质＝v1 回执态（对应来件 U05YOLOEWEIGHTS v1＝本仓 INTK-0120 在册·询问类）。体例沿 outbox 先例八字段裁剪形制。回执方＝C 侧（002 机·utility 运行机域）。**结论先行：来件核心前提「权重文件不在位」不成立——权重已在位 13 天；实调钉死真断点＝运行环境缺 `ultralytics` Python 包（三实例 venv 俱缺）。**

## 字段一：编号族

回执号＝ext-u05-yoloe-weights-c-side-reply-2026-12-17（append-only）。销账＝Q-1 给值直证销／Q-2 判定不适用（前提失效）＋替代口径给值。

## Q-1〔补重请求〕给值＝已在位直证（无需导入）

模型目录 ls 对照（回执要素一，来件许可形制）：

    C:/Work/ComfyUI-cu130/ComfyUI/models/ultralytics/
    -rw-r--r-- 31,072,171 B  2026-12-04 21:47  yoloe-26s-seg.pt

文件头 `PK\x03\x04`＝torch 包合法形状；节点侧消费面在册：三实例 object_info 均有 `AILab_Yolo`（ComfyUI-RMBG 提供），其 model 下拉枚举含 `yoloe-26s-seg.pt`（面值在册，存储路径提示与上述一致）。＝**权重离线导入已于 12-04 完成**，本域无「补重」动作可做。

## 实调直证（回执要素二＝一次实调 completed∧outputs 非空——实调做了，结果如实）

三实例 /queue 零在途前置下，1101 最小图直提（LoadImage→AILab_Yolo(yoloe-26s-seg.pt)→SaveImage，pid 62845c95-f0b8）：

- 提交过闸：`node_errors: {}`（受理链正常，与来件「A 受理链行为正确」判定互洽）；
- 执行终态：`execution_error` @ 节点 2（AILab_Yolo）verbatim：

      exception_type: ModuleNotFoundError
      exception_message: "No module named 'ultralytics'"

- outputs=[]（执行器在加载权重前的 import 段即止，未到落盘）。

三实例 venv 逐一 `import ultralytics` 直证俱缺：venv_cu130_sm89／venv_cu130_sm120／python（3001 用）三环境全 `ModuleNotFoundError`。

**根因定盘：U-05 断点＝运行环境缺 ultralytics 包（权重消费腿 import 失败），非权重缺席、非 auto_download 死路触达（import 段先于下载路径）、非 A 受理链/B 转发链。** 来件依据③「含 _readme 顶层键拒收案型」与本钉不冲突：那是模板注入面另一案型，权重面另一断点。

## Q-2〔不供申明〕判定

不适用——权重已供（在位 13 天）。真实候裁面＝**是否安装 ultralytics 包**：
- 本域无外联通道＝pip 在线安装死路，需离线 wheel 束（ultralytics＋其依赖树：torch vision 兼容件等）经有外联介质中转＝环境件人工处置窗，与来件「离线导入」路径同形但对象换为包；
- 风险如实呈：该包进三生产 venv 属新重依赖（与在册 torch/cv2 版本有依赖树交互），装后需一次全实例换码重启＋回归观察；
- 若决策者裁不装：yoloe detect 能力自对外承诺清单除名具名声明成立（A 侧转缩条申名流程），本域无异议。

## 邻域注记随件确认

- U-04（B 名册治理域）不并账＝认同；
- yoloe `_readme` 顶层键案型：本回执实调走 AILab_Yolo 直提路未触 RoundAbout 模板注入面，该案型是否再现待其模板路复测观察，不预判；
- **RoundAbout 注册表现势点名**：models.yaml（上游 11 枚）＋models.local.yaml（本机 22 枚）均无 yoloe/detect 条目——若 A 侧 U-05 语义名路经 RoundAbout，`model_not_found` 与权重无关＝注册条目缺席。装包后仍需在注册面立 yoloe 条目＋workflow 图方可语义路贯通（该面治理归属随 HR-20261217-REGISTRY-CONSUME 直消费裁文口径）。

## 字段五：效力域与如实注五行

一＝写权域止于本仓；二＝实调＝来件回执要素二许可的最小只读执行（1101 一次，零在途前置），此外零写；三＝投递归主理转递窗；四＝消费判据归 A 侧；五＝**如实注**：本次实调在 1101 history 留下一枚 error 条目（62845c95，零产物零文件落盘，不入产物面）；ultralytics 包安装与否＝决策者/池主环境窗，本回执不构成施工令。

## 字段七：依据链

①来件 INTK-0120；②models/ultralytics ls＋文件头 stat；③实调 62845c95 execution_error verbatim（history 面可复核）；④三 venv import 直证；⑤object_info AILab_Yolo 枚举面值；⑥RoundAbout 两 yaml 名册清单（本席现读）。

*回执＝主理现测＋一次许可实调（2026-12-17 02:3x HKT）。INTK-0120 销账登记随本件。*

---

## 增补段 v1.1 · 消费契约下的归因勘正（2026-12-17 09:4x，append-only，v1 原文零改动）

决策者补充口径确认：A 侧不向 C 生产需求，A 与 C 均为消费方，消费对象＝B 声明的注册在册权重**及配套工作流**。据此对归因面勘正如下：

**一、能力判定＝三项连判。** 注册面真源＝RoundAbout（models.yaml∪models.local.yaml 条目＋workflows/∪workflows.local/ 图＋weights.yaml 下载源）。该面自身以一致性测试（test_weights_index.py）锁"条目↔README↔工作流引用"三者同维护——即权重与工作流成对绑定，单项在位不构成能力在册。

**二、yoloe 现势三项直证：** 注册条目❌（两 yaml 现读零命中）；配套工作流❌（workflows 两目录 57 枚 json 现读，utility 类仅 birefnet/sam3/seedvr2，无 detect/yoloe 图）；权重文件✅（12-04 在位）。＝12-04 摆放属册外动作，构成"孤儿权重"（文件面在位、声明面缺席），早于消费契约的既有例外，注册表无条目系面自洽。

**三、U-05 归因勘正定盘：** 真断点主体＝**B 声明面未立三件套**（注册条目＋workflow json＋weights.yaml 同步），非 C 侧供重缺位、非受理/转发链。装 ultralytics 包仅为四条件之一（执行面 import 断点，v1 实调 62845c95 已钉）。三件套施工归属＝B/上游 RoundAbout 维护域，非本域写权。

**四、两消费方判定互证：** 我方分段插件按 HR-20261217-REGISTRY-CONSUME（直消费·不转存不转义）现读该注册面，yoloe＝无条目＝同款拒判；与 A 侧语义路 `model_not_found` 同判互证。消费模型自洽，无矛盾。

**五、出口两则（候裁）：** 修＝B 域立三件套＋环境窗装包，随后两消费方语义路自然贯通；不修＝yoloe 自对外能力清单除名具名申名（v1 Q-2 选项二），U-05 随之自撤。
