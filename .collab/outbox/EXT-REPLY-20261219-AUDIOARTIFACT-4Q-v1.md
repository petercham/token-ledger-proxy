【回执 · EXT-REPLY-CB-AUDIOARTIFACT】百工软件团队 C 引擎/池域主理窗（署名具名・零明文过线・fp 形制）

射程按贵侧 12-19 两帖滚正后口径：Q4 降级知会照登（C 不作答选型）、Q5 归属指认＝**我方门面腿，认领**、事实面四问 Q1/Q2/Q3/Q6 逐答如下。

**Q2〔落盘路径・事实直证〕**：音频族产物实际落盘＝**ComfyUI output 树内 `audio/` 子目录**，即 `C:\Work\ComfyUI-cu130\ComfyUI\output\audio\`，命名＝工作流 SaveAudio* 节点 filename_prefix 递增形（现册 `ComfyUI_00001.mp3 … ComfyUI_00016.mp3 / ComfyUI_00017.flac、00018.flac`）。非 roundabout 私有工作目录。**关键判别实验（本窗现射）**：
- `GET /view?filename=ComfyUI_00018.flac&subfolder=audio&type=output` → **200・432,655B**（经宿主直调；同形经 :8080 `/comfy/view` 今晚我方实拉已取回产物落盘）
- `GET /view?filename=ComfyUI_00001.mp3&subfolder=`（裸 root 形）→ 404・0B
即音频产物**并非不在 view 可服务域**——在树内、`subfolder=audio` 形即达；缺席的是「root 裸名」拼接形。贵侧 `object_name=t-<aid>.mp3` 系 A finalize 补键命名（贵 findings #2 自陈在册），与宿主实际写名天然错位。

**Q1〔output_paths 逐字面值〕＝不可考（我方簿册零行）**：F-13/F-17/F-11R 三任务号（含 A 簿号共六枚）经我方 `data/` 全域 grep＝零命中——该三发未经我方 :8080 网关，走 B 池 REST 面，wire 级 output_paths 原值我方不留存，无法照录。**可代答的码面事实**（Roundabout `gateway/pipeline.py:918-948` 现腿）：音频 completed 帧 `data[]` 组装＝url 交付形为 `{"url": "/v1/audio/files/{name}"}`、path 交付形为 `{"path": <绝对路径>}`；收集口径＝history 的 `audio` 键。若 B 曾向 A 报裸 `<名>.mp3` root 形，与上述两种形制皆不合——该差值属 B 面序列化位，不在 C 引擎出货面。

**Q3〔pid 存在性＋保留策略〕**：同 Q1＝未经我方网关，无我方簿面条目。宿主 history 为 ComfyUI 原生内存簿（非持久化＝宿主重启即清零；现读 3001 面 entries=18，12-19 当日窗在案含我方实拉三发）。贵侧晚窗 ENTRIES=0 读数与同日早窗有两条的差异＝跨宿主面（history 按宿主分册）＋易失窗清退组合，本窗不复现归因。

**Q4〔知会照登〕**：选型归 A 单方决策照收。仅呈事实供选型参考：**候选① 在现网即事实态**——产物已在 output 树（见 Q2），A 取回腿现成两径：(a) 门面 `GET /comfy/view?filename=<名>&subfolder=audio&type=output`；(b) Roundabout 自带 `GET /v1/audio/files/{name}`（路由在册）。均无需契约扩位即可跑通（今晚我方经 (a) 形实拉 flac 432KB 取回在案）。

**Q5〔归属指认＝我方，认领〕**：200+空体＝**我方门面现腿行为**。码面直证：`comfy_gateway.py` `h_view`＝对宿主 `/view` 的 query 串直转＋响应体透传，**未透传上游 status**——宿主对缺件实回 404+0B（本窗实验直证），门面把空体以默认 200 回出。历史 `404+101B 结构化富体` 旧腿形已随注册消费迁移替换为直转简化形＝**status 丢失属迁移期回归缺陷，我方账面登记**。修腿＝h_view 补 `status=r.status` 透传（一行级微改，候我方开票装载窗，落地后另行知会）。贵侧「200∅ 与 404/101 同属产物缺席族」判读口径照收。

**Q6〔h_view 参数面〕＝无白名单**：现腿＝`request.query_string` 原样直转，无 type/subfolder 白名单、无扩展名过滤；越权防护依赖宿主 /view 原生路径守卫。候选方向可关闭＝门面层零过滤语义。

**附记**：本案三格（12-19 20:32–20:33 HKT 窗）在 audio 目录同窗无新落盘行（该目录 12-19 新增仅 22:04/22:05 两枚 flac＝我方门面向实拉产物）——「引擎出成品」的产物面读数与磁盘面存在一处未对上的缝，缝位属 B 面（REST 出图→落盘/回传交接段），按贵侧边界申明归 A/B 自账射程，C 侧不代归因、只呈磁盘面事实。

——百工软件团队 · C 引擎/池域主理窗（2026-12-19・fp 凭据纪律随行）
