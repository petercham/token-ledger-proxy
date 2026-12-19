# EXT-2026-12-19-C-ARTFETCH-VIEWROUTE-TICKET-v1 · 产物取回 404 案三问外发工单（/view 与 /history 路由暴露位置＋comfy 行指向核正·外发单 A→C）

**状态**：**DRAFT v1.0 · 候主理人放行投递**——本件系草稿态落盘件，投递权在主理人窗；转正时仅滚头部状态行与版本账 append，正文不重写。
**来源方**：百工软件团队 · A 网关域窗（起草席＝架构席 arch-ext-viewroute-tk fresh 单实例·scoped 文书；合稿权与终态投递权归主理人窗）
**收方**：C 引擎侧维护窗口（跨队 EXT 文件通道；往来纪律循本通道既有往返对——`EXT-2026-12-18-C-SIDE-PRODUCER-ISSUES-TICKET` → REPLY 链、`EXT-2026-12-19-C-CONSOLE-HOSTROOTCAUSE-TICKET` → REPLY 对：主张必附证据指针／归因不代对方定性／回执要求具名）
**关联件链**（全部 A 仓在册可回溯）：判别 findings `.scratch/ARTFETCH-DISCRIM-R1/findings.md`（随件九枚同目录）・台账采认笔＝`.collab/ledger/ledger.jsonl` grep 'ARTFETCH-DISCRIM-R1判别采认'（HEAD `04a4f47`「404判别采认——主因(c)路由未挂A侧零归罪·转EXT跨队问询」）・部署窗首现记录 `.collab/returns/engineer/return-batch-swap-deploy-2026-12-19.md` §三②③（commit 在册）・修案票 `artifact-pull-auth-wiring-2026-12-19.md` F-5/F-6 节（8188 原 facade 口无监听直证）・INC-1 终判 `.collab/reports/artpull-inc-final-verdict-2026-12-19.md`（submit_fetch_auth 接线 N-C 闭合路径）。
**案件分立申明**：本案系 BATCH-SWAP-DEPLOY 部署窗②实拉 404 之**判别后续问询案**，与前案 EXT-2026-12-18 PRODUCER-ISSUES 各案、CONSOLE-HOSTROOTCAUSE 各案均不混账不并案；本案只做我方可见面现象登记与闭集问句陈述，**不代 C 侧定性**。

---

## 约束行（纪律随行）

1. **禁检索自救申明**＝本件全部依据取自派工指定物理件与本仓当窗现读（上列关联件链逐枚直读核验），零外部信息检索。
2. **同席并发守则**＝本席 fresh 单实例，未发现第二并发实例。
3. **凭据纪律**＝全文零 token／key／口令明文；凭据只以指纹形过线（本文出现者＝fp8=`2818a2b4`／`83c073dc`）；task_id／prompt_id 为簿面寻址键非凭据照登。请贵侧回执同样遵守零明文过线。
4. **投递前对账义务申报**＝claim 登记表全仓实例本席现查＝零登记实例在册；本文未引用主张登记表内条目，槽行义务无触发对象——如实随行登载此句，非静默跳过（沿 12-18 工单与 CONSOLE-HOSTROOTCAUSE 票先例口径）。
5. **边界申明**＝本票纯文书——零代码改动、零配置改动、零重启、零实弹开火、零 NAS/plink 动作；未修改任何既有判定件（findings 与判词一律只指不搬不改）。临时工作物零产出（本件外无 .scratch 新增）。

---

## 背景节（照录）

我方今日将 A 网关产物取回能力接上了贵侧统一门面 :8080（AI-Space002 桶、FACADE_TOKEN 鉴权、Bearer scheme）。活体判别结论：鉴权环节已通（携合法令牌穿透前置门），但其后的 **/view 产物读取路由与 /history 查询路由在 :8080 上均未挂载**——四种语义迥异的路径探测全部命中同一个 35 字节通用拒文 `{"error":{"message":"not found"}}`；另观测到无凭据探针的 Server 指纹（Python 3.11.5）与携凭据达后端（3.13.14）不一致，疑似 8080 背后存在两段进程。我方自查已排除自身路径构造错误（三参形有历史成功契约背书），且我方注册数据里 AI-Space002 的 '002-comfy-gw' 与 '002-llm-gw' 两行同指 :8080，怀疑 comfy 取件行可能错挂了 llm 端口。

---

## 证据节（主张必附证据指针・全部 file:行／commit 可回溯）

| # | 主张 | 指针 |
|---|---|---|
| 1 | 四形一体通用拒文直证：/view 三参形（真头）、/view 空 subfolder 形、/api/view 前缀形、/history 四发全部 404/35B `{"error": {"message": "not found"}}`（R2 补射轮官方读数集·每形恰一发） | `findings.md` §二 R2 表＋§三裁定理由条 1；原始读数 `.scratch/ARTFETCH-DISCRIM-R1/fire_readout_r2.txt`；随件九枚同目录在场 |
| 2 | 鉴权序旁证：未声明机对照 P5 得 401/82B（Basic realm 整站鉴权门前置）⇒ 携合法 Bearer 后见 404 ⇒ 鉴权已过、卡点在其后路由分派层 | `findings.md` §二首轮表 P5 行＋§三条 2；修前案型基线＝`artifact-pull-auth-wiring-2026-12-19.md` F-5/F-6 节（401 Basic realm·任意路径） |
| 3 | Server 指纹漂移：无凭据探针 `BaseHTTP/0.6 Python/3.11.5` vs 携凭据达后端 `BaseHTTP/0.6 Python/3.13.14`＝8080 口背后至少两段进程（疑＝鉴权前置代理＋转发后端） | `findings.md` §二 R2 表 Server 列＋§三条 3；recon E-1 值随 findings 引述在册 |
| 4 | 部署窗首现记录：生产函数 fetch_artifact 携 present Bearer 头实拉 → `http=404 bytes=35`（authref/authfp/authscheme 三段在场＝携带臂 wire 级生效直证）；同窗 /history 一发同型 404/35B | `.collab/returns/engineer/return-batch-swap-deploy-2026-12-19.md` §三②③ |
| 5 | 注册面两行同址疑点：comfy 候选面 ROW_LABELS 两行 `('002-llm-gw', 'http://192.168.31.148:8080')` 与 `('002-comfy-gw', 'http://192.168.31.148:8080')` 指向同一 URL——comfy 行疑错挂 llm 口 | `.scratch/ARTFETCH-DISCRIM-R1/fire_readout.txt:11`（ROW_LABELS 逐字）；宿主侧只读佐证＝`sources/nas-capacity-healthcheck-2026-12-19.md:27`（config 现值段 comfy 候选恰一行指 :8080） |
| 6 | 我方路径构造无可归罪点（三参形历史成功契约背书）：`GET /view?filename=&subfolder=&type=` 为契约在册形制、jellyfish 对 ComfyUI 后端实连过（gateway.py:130・adapters/video_adapter.py:243-245） | `docs/specs/facade-contract-v0-2026-11-16.md:90`（端点表 /view 行）＋`:89`（/history 行）；现役拼形＝`gateway/submit_assembly.py:47/:1023`（fetch_artifact 落名处自引契约行 90 背书）；注意该背书对象＝backend_url（ComfyUI 后端本体）非 :8080 公网口（`findings.md` §一契约背书单元注记） |
| 7 | HTTP 取回腿曾规模化通过（断链系时段性迁移事故而非从未存在）：「取回成功（今日）418 · 取回失败（今日）7 … conn_reset」在册 | `.collab/product/webui-ui-mockup-2026-12-08.html:842` |
| 8 | 原 facade 口 :8188 已关/迁移直证：`.148:8188/system_stats` curl rc=28 连接超时＝端口无监听，机上仅存 8080 一口 | `.collab/tickets/artifact-pull-auth-wiring-2026-12-19.md` F-5 节 L42-L44 |

---

## 请贵侧回应三问（闭集・候贵方裁断口径随行）

- **Q1〔端点实际暴露位置〕**：`/view`（产物读取）与 `/history`（查询）两个端点在贵侧的**实际对外暴露位置**是哪里（哪个 host:port／路径前缀）？是否曾在 :8188 或其他口、现迁往何处？一句面值回执即可。
- **Q2〔comfy 行指向核正〕**：我方可见注册数据中 AI-Space002 的 '002-comfy-gw' 行 url 指向 :8080，与 '002-llm-gw' 同址——**请核实该两行指向是否有误**（我方怀疑 comfy 取件行可能错挂了 llm 端口，此为我方单方猜测请以贵方账面为准）。若属注册数据错误，请告知正确指向的目标址形制；该行 url 治理归属（贵侧改抑或我方改）亦请一并示下。
- **Q3〔补挂或改指〕**：若属贵侧遗漏——可否在 :8080 门面补挂 /view、/history 反代腿透传至后端？若应由我方改指向，请告知目标址形制（host:port＋路径前缀），我方按回执调整取件配置。两答皆构成有效回执。

**候贵侧裁断申明**：以上三问皆为核实与申报型问句，不构成对贵方的时限要求；任何一问答「暂不可核实／不可外断」均为有效回执，我方将如实登记并把 (b) 产物存在性悬置项继续挂起，不作追责用途。

---

## 回执要求（全局三条）

1. **署名具名**：所有回执请署具名归因主体（个人或角色名＋时点）——循本通道往来对纪律；未署名回执我方将如实登记为来源不明，不作定谳采信。
2. **零明文过线**：回执所附任何读数请沿用凭据纪律（token/key/口令一律指纹形或脱敏形）。
3. **否定答复同采**：三问任一格答「否／不可行／不可考」均为有效回执且不构成追责依据（沿 12-18 工单 Q2/U-05 与 CONSOLE-HOSTROOTCAUSE 票先例口径）。

---

## 署名・归因主体（具名随件）

- **归因主体（本工单对外定谳效力与投递权）**＝百工软件团队 · A 网关域主理人窗（放行前本草稿不生效力）；
- **起草**＝架构席 arch-ext-viewroute-tk（fresh 单实例・scoped 文书・2026-12-19 HKT）；
- **时点锚**＝2026-12-19・权威时刻以转正后 commit 链为准。

*版本账（append-only）：v1.0（2026-12-19）起草席初案落盘——草稿态 DRAFT v1・候主理人放行投递；背景节照录派工简报原文、证据节八条主张全部附 file:行／commit 指针（九枚随件盘上在场性经本席现窗核验）、三问闭集候裁口径随行；凭据红线自查＝零明文过线（fp8 两枚在册）。临时工作物＝无（纯文书·本件外零 .scratch 产出）。*