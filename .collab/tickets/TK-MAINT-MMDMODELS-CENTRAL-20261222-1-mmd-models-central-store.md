# 施工票：MMD 权重 models 集中存储包（维护·架构变更）

状态：**draft**（开票轮＝只写票面；不动代码不动租约不动账本；租约候主理排程后经 B2 lease-issuer 实例化；**开工前置＝候裁点 C-0/C-2/C-3/C-4/C-5/C-6 全数候裁完毕**＝六枚候裁点未裁前禁开工）

## 票头（登记区）

- 票 ID：`TK-MAINT-MMDMODELS-CENTRAL-20261222-1`
- 票型：维护（轻量工作分支·架构变更载体·**大动作票**＝迁移窗停宿主）
- 起草席位／修票权席位：架构席 `mmdlayout-arch`（开票实例·零施工）
- 开端读数：ANCHOR＝`a11a89b`（起草轮实跑 `git rev-parse --short HEAD`）
- 前置票：无（与刀一 `TK-MAINT-MMDWEIGHTS-RENAME-20261222-1` 写域零交集＝可并行；**但刀二迁移窗停宿主时刀一若未施工完＝天然隔离**＝顺位建议刀一先行）
- 候裁点：**6 枚**（C-0 平级落点／C-2 迁移形制三案／C-3 迁移范围闭集／C-4 cu130 原目录处置／C-5 对账观察面／C-6 迁移窗排程＝逐枚见 §⑥＝**全数候裁前禁开工**）
- 候处置完成条件＝六枚候裁点裁毕＋停宿主窗排程定谳（C-6）＋（若裁丙案变体）仓外写域扩展白纸声明
- 止痛归因声明：不适用（架构治理票非缺陷兜底；资源布局分散系结构性布局债——cu121/cu130 多包各自存权重违「网关包内集中存储」原则＝非临时止血）
- 回执收口并笔：回执收口并笔
- 放行登记落位：本票放行登记＝票面尾段 append＝不单落放行登记文件
- 三问可答字段（机制类·三答必填）：
  - ① 执行点问＝**Windows 文件系统原语**（junction 建删／实体 move）＝零新造 harness、零新探测；（若裁丙案变体＝写 extra_model_paths.yaml＋实体 move＝亦原语级）；
  - ② 状态持有问＝**零新状态账**＝gateway/models/ 运行树数据面（不入 git·.gitignore 行在册）＋cu130 junction 链接点（文件系统层）＝**禁第二本账**（沿 QA-GA-1）；族册 mmd_weights.yaml 恒 git-tracked 声明面≠数据面；
  - ③ 失效归属问＝junction 断裂（实体移走未建 link）＝宿主扫描空目录＝权重不可见＝**拒准入**（fail-closed 沿族册缺席律）；回退面＝删 junction＋实体移回两步可逆（§④）。
- 三域归属：资源布局域（gateway/models/ 新建＋cu130 子目录换形）＋声明域（.gitignore 增行）＋（若裁丙案变体）仓外声明域（cu130 根 extra_model_paths.yaml）；**零运行时代码新增**
- 威胁实例背书＝用户主理裁定原话（票源锚·§① 照誊）＋起草轮现读实态表（设计稿 §2.1：cu130 441GB／C 盘 130GB 余／cu121 空占位／三宿主 bat 工作目录／junction 非提权自证）
- 产品闸状态＝用户 L2 直拍面值即产品闸在场（「和 mmd_weights 平级并列放置网关辖下所有 mmd 的权重存储包 models」「正确的资源存储是在网关的包内或者指定的 models 路径下集中存储」）；零对外报文新增＝零对外词汇新增
- 产品符合性确认＝验收格全机械可判（三宿主探针枚数恒等＋fsutil reparsepoint 直证＋git status 干净）；关键例子＝见 §④
- 灰度判据＝迁移窗灰度三判据（§⑤·票内声明字段·机械比对·不得现场裁量）
- 投递前对账槽行＝本票零引用 claim 登记表内主张（主张面全指用户裁定原话＋本仓现码现读＋起草轮实跑读数＋设计稿 §2 在册表）＝槽行义务不适用＝如实申报沿 KEYGATE/REFWIRE/REGCONSUME 先例句式

## ① 目标（需求面值全誊·用户裁定原话照誊）

**「和 mmd_weights 平级并列放置网关辖下所有 mmd 的权重存储包 models」**（2026-12-22 23:34 用户裁定·方向权威源）

**「网关相当于是扩展了 ComfyUI 的引擎能力，变成 3段式了，所以分散在 cu121、cu130 等不同包里的 ComfyUI 源码仓，不可能各自存一套完整的权重啊，正确的资源存储是在网关的包内或者指定的 models 路径下集中存储」**（用户架构原则·背景）

1. **models 集中存储包**＝网关包内建 `models/`（与 mmd_weights.yaml 语义平级＝落点候裁 C-0·本席建议 `gateway/models/`）＝网关辖下所有 MMD 权重实体唯一存储位；
2. **迁移形制**＝零拷贝形制（C 盘余 130GB < 441GB 实体拷贝不可行）＝目录 junction／symlink／extra_model_paths.yaml 三案候裁（C-2·本席建议甲案 junction）；
3. **迁移范围闭集**＝五类主权重（diffusion_models/text_encoders/vae/checkpoints/loras）入闭集；unet/clip 空占位处置候裁（C-3）；cu130 原目录处置候裁（C-4）；
4. **宿主零扰动**＝三宿主（1101/2001/3001）folder_paths 扫描根不变（甲案）或 yaml 注入（丙案变体）＝bat 零改动＝仓外件零触（禁杀禁启禁重启宿主＝停宿主窗候用户裁排程 C-6）；
5. **族册对账观察面**＝候裁（C-5·本席建议建一次性勘察非守卫）＝漏枚风险直证（cu130 五子目录 88 实体枚 vs 族册 81 file 键数差 7 须勘察直证）。

## ② 规格（声明闭集＝本票唯一可写面·写域级·**形制候裁后锁定**）

**本节按甲案（junction·本席建议）书写作默认规格；若候裁改丙案变体则 §②-3/§②-4 随裁重定（裁前禁开工）。**

1. `gateway/models/`（新建·运行树数据面）
   - **新建五子目录**＝diffusion_models/text_encoders/vae/checkpoints/loras（迁移范围闭集候裁 C-3·建议五类全入）；
   - **unet/clip 空占位**＝候裁 C-3（建议建空占位沿 cu130 put_*_here 形制·零风险）；
   - **禁动面**：gateway/ 根余件零触；plugins/ 子域零触。
2. `.gitignore`（增行）
   - **增** `gateway/models/` 行（沿 data/ 先例形制：运行树数据面不入 git）；
   - **禁动面**：既有 ignore 行零触。
3. cu130 子目录换形（**仓外件·写域扩展须白纸声明**）
   - **形制（甲案）**＝`C:\Work\ComfyUI-cu130\ComfyUI\models\` 下五子目录＋（若 C-3 裁建占位）unet/clip＝实体 move 至 gateway/models/ 后原位换 junction → `C:\Work\Projects\token-ledger-proxy\gateway\models\<子目录>`；
   - **原目录处置**＝候裁 C-4（建议 junction 回指＝甲案内建语义）；
   - **禁动面**：cu130 models/ 余子目录（embeddings/controlnet/clip_vision/upscale_models 等）零触；cu130 根 bat 零触；cu130 ComfyUI 代码树零触。
4. （**仅丙案变体**）`C:\Work\ComfyUI-cu130\ComfyUI\extra_model_paths.yaml`（新建·仓外件）
   - **形制**＝沿 .example：`comfyui: base_path: C:/Work/Projects/token-ledger-proxy/gateway/ + checkpoints: models/checkpoints/ …`（五类主权重）；
   - **禁动面**：yaml 余键零触（若裁丙案）。
5. **零触面**（deny 级·见 §④）：三宿主 bat／cu121 全树／aki 壳／现网进程／网关代码件（comfy_gateway.py/env.py 等零触＝刀二不触代码域）。

## ③ 验收标准（机械可判）

1. **三宿主权重可见性直证**＝迁移后三宿主各拉一次权重可见性探针：
   - D 段（1101）/object_info 或 /comfy/ports 探针核 diffusion_models 类别枚数；
   - T 段（2001）核 text_encoders 枚；
   - V 段（3001）核 vae 枚；
   - **判据＝迁移前后枚数恒等**（直证零丢枚；迁前基线＝设计稿 §2.1 实态表在册）；
2. **族册准入零扰动**＝迁移后起一单含权重的提交（沿族册 mmd_weights.yaml 在册枚）＝准入放行（403 拒放语义零变＝白名单腿零触）；
3. **零生成任务扰动**＝迁移窗内零在途任务（停宿主窗自证）＋迁移后首单生成全链绿；
4. **实体唯一存储位直证**＝cu130 models/ 五子目录现为 junction（`fsutil reparsepoint query` 直证 0xa0000003 Name Surrogate）＋gateway/models/ 实体枚数＝cu130 迁前枚数（零漏枚）；
5. **git 面零触**＝gateway/models/ 不入 git（.gitignore 行在册）＋`git status` 干净（零已跟踪改动）；
6. **回退可逆自证**＝删 junction＋实体移回两步演练（窗内或干跑面）＝回退路径在册。

## ④ 边界约束（deny_globs＋写域）

- **写域闭集**＝§② 五件（gateway/models/ 新建／.gitignore／cu130 子目录换形【仓外·候裁后白纸声明】／【仅丙案】cu130 根 yaml）＝**禁越界**；
- **deny_globs**：
  - `C:\Work\ComfyUI-cu130\*.bat`（三宿主 bat 零触＝仓外件零触）；
  - `C:\Work\ComfyUI-cu130\ComfyUI\**`（**除 §②-3 五子目录换形面＋【仅丙案】根 yaml 外**零触＝ComfyUI 代码树／custom_nodes／output 等零触）；
  - `C:\Work\ComfyUI-cu121\**`（仓外零触＝cu121 全树不触）；
  - `C:\Work\ComfyUI-aki-v3.2\**`（仓外零触＝aki 壳不触）；
  - 现网进程（1101/2001/3001 python 宿主）＝**禁杀禁启禁重启**（停宿主窗候用户裁排程 C-6＝非本席权限自决）；
  - `gateway/plugins/comfy_split/**`（**代码域零触**＝刀二不触网关代码件＝与刀一写域零交集）；
  - `archive/**`、`.scratch/**`、`.collab/decisions|audits|product|inbox|outbox/**`（历史文档与临时域零触）；
- **仓外件触面声明**＝若裁甲案：cu130 models/ 五子目录（换形面）＝白纸声明写域扩展（本票 §②-3 已列）；若裁丙案变体：另加 cu130 根 extra_model_paths.yaml（§②-4 已列）；
- **租约段**＝候主理排程后经 B2 lease-issuer 实例化（`architect:` 前缀签注·唯一生产权）；
- **迁移窗声明**＝停宿主窗权限非本席自决（C-6 候用户定窗）＝本票施工完成≠迁移完成＝迁移窗候用户裁排程。

## ⑤ 灰度判据（票内声明字段·机械比对·不得现场裁量）

迁移窗灰度三判据（声明字段＝迁前基线枚数表·设计稿 §2.1 在册）：

| 判据 | 声明字段 | 机械比对 |
|---|---|---|
| ① 三宿主权重可见性枚数恒等 | 迁前基线＝diffusion_models 16／text_encoders 20／vae 16／checkpoints 6／loras 30（含占位文件·设计稿 §2.1 表） | 探针读数 vs 迁前基线逐目录恒等 |
| ② 族册准入放行零扰动 | 族册 mmd_weights.yaml 在册枚（81 file 键） | 迁移后含权重提交探针＝403 语义零变（拒放/放行面值恒等） |
| ③ 实体唯一存储位直证 | cu130 五子目录迁前＝实体目录（fsutil 4390 非 reparse） | 迁后 fsutil reparsepoint query＝0xa0000003 Name Surrogate 直证 |

## ⑥ 候裁点（呈裁不自拍·六枚全列·裁前禁开工）

| # | 候裁点 | 本席建议 | 利害 |
|---|---|---|---|
| C-0 | 「平级并列」落点：`gateway/models/`（甲·建议）抑或 `gateway/plugins/comfy_split/models/`（乙） | **甲＝gateway/models/** | 乙＝代码子域内嵌 441GB 数据包＝gitignore 与代码面纠缠＋「网关辖下」语义指网关包整体；甲＝「网关的包内」字面直读（设计稿 §1.1 判读） |
| C-2 | 迁移形制三案（junction／symlink／extra_model_paths） | **甲案＝目录 junction** | junction 非提权已自证（23:35 实测建删成功）＋唯一存储位语义保真＋宿主零改动＋回退两步可逆；symlink 权限面现网未证；丙案与「网关包内集中存储」语义张力（yaml 指 cu130 则数据没进网关包违原意；yaml 指 gateway/models/ 则 cu130 原目录悬＝双目录并存）（设计稿 §2.2 三案对比表） |
| C-3 | 迁移范围闭集（五类主权重＋unet/clip 空占位处置） | **五类入闭集；unet/clip 建空占位（保守）** | 不建则宿主扫描缺目录警告（零功能影响）；建则沿 cu130 put_*_here 形制零风险；其余 models/ 子目录不入闭集（非 MMD 权重族）＝若用户意欲全树平移射程另算（设计稿 §2.3） |
| C-4 | cu130 原目录处置（junction 回指／留空占位／删除） | **junction 回指（甲案内建）** | 唯一存储位＋宿主透明；若裁丙案变体＝删除或腾空留占位须裁（设计稿 §2.3） |
| C-5 | 族册对账观察面（首刀建否·YAGNI 准入） | **建一次性勘察（非守卫）** | 漏枚风险真实（cu130 五子目录 88 实体枚 vs 族册 81 file 键数差 7 须勘察直证占位文件差还是真漏枚）；形制＝一次性勘察报告（.collab/evidence/）非在册守卫＝YAGNI 守得住；若用户对账缺口无顾虑可省（设计稿 §2.4） |
| C-6 | 迁移窗排程（三宿主同停窗／逐宿主滚动／候用户定窗） | **候用户定窗（本席不排程）** | 停宿主窗权限非本席自决（禁杀禁启禁重启宿主＝deny_globs）；三宿主同停最简；逐宿主滚动须核 T/V 依赖 D 产物链式停序（设计稿 §2.6） |

## ⑦ 开票依据与设计稿指针

- 设计稿＝`.collab/architect/设计-mmd权重资源布局-20261222.md` §2（刀二全设计·现势实态表 §2.1／三案对比 §2.2／迁移范围 §2.3／对账关系 §2.4／路径推导 §2.5／窗排程回退验收 §2.6）；
- 用户裁定原话照誊＝设计稿 §0；
- 现势实态＝起草轮现读（cu130 441GB／C 盘 130GB 余／cu121 空占位／三宿主 bat／extra_model_paths 载入库／junction 非提权自证）全数在册设计稿 §2.1。

## ⑧ 顺位与互斥声明

- **顺位建议＝刀一先行**＝刀二零仓外件可即开即施工；刀二候六枚裁毕后开＝顺位非互斥；
- **互斥面**＝刀一改 gateway/plugins/comfy_split/ 代码域；刀二触 gateway/models/ 新建＋cu130 仓外件＝**两刀写域零交集**＝可并行无互斥；
- **迁移窗隔离**＝刀二迁移窗停宿主时刀一若未施工完＝天然隔离（改名属装载面件·迁移窗内宿主停＝零碰撞）。

---

*起草席位落笔＝架构席 mmdlayout-arch·2026-12-22·零代码零文件改动零 commit（本票件为起草轮产出面之一；六枚候裁点裁前禁开工）。*