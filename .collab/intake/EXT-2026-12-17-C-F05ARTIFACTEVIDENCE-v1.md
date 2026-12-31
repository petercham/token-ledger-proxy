# ext · C 侧（002 机域·产物面）· F-05 video 产物可取证性对账工单（草案·2026-12-17）

性质＝**v1 投递态**（主理人核定升格经 outbox 转递通道投递 C 侧领办）。体例＝百工他域工单规范卷八字段裁剪形制（沿 outbox 先例 3606ba5 EXT·UPLOADROUTE v1 之字段骨架与口径惯例）。本件所称「A」＝NAS 算力池网关侧（192.168.31.230·本仓会话）；「C」＝002 机（AI-Space002·192.168.31.148 域）引擎/产物面。开票依据＝终审判词 §七残留风险 2／§八动作清单第 4 条（7cbd0e4）＋超时体系设计案 §九未尽项 4（ee341b5「output_paths 缺席上游根因候 C 日志权限」）。

## 字段一：编号族

件号＝ext-f05-video-artifact-evidence-c-side-2026-12-17（append-only，修订走件尾 rev 段滚版）。一号两问 Q-1/Q-2 同领办域＝并单合规，逐项可独立销账。

## 字段二：领办域具名

领办域＝**C 侧 history/输出区语义面与 output 持久化通道口径**（贵侧对外唯一读数面经 facade /comfy/* 代理可达部分＋C 私有日志/磁盘域）。发起域＝A。判定依据＝两问皆落在贵侧产物生命周期内部语义上＝A 侧对贵域零写权零读权（盲区申明见字段六）。

## 字段三：现象段（A 侧在册铁证转录·只读归因）

1. **F-05 二轮实投**（2026-12-16）：REST 受理 200 queued `t-fdff484edff44bd1` → t2v minimax_h3_t2v @ machine=AI-Space002 run_time_s=1398.693（≈23 分钟真实 DiT 档·账本终行在册）→ get_task 转发臂直证 **status=completed progress=100**（`.scratch/QA-R66/out_attr.txt` GETTASK_F05R2 verbatim）。
2. **产物字节三面不可达**（判词 §三主表 F-05 行）：C history 全域零视频条目（HIST_TOTAL=11 尾条无 video·INTK-0305 ephemeral 清库候选不可分辨）／B 容器 find 零 mp4／宿主 /share/Container 限深扫描零命中。
3. **A 侧回填链只读定性（A 零缺陷宣言依据段）**＝A 消费 completed 事件帧携带 `output_paths`（契约占位键面）→缺失退 /history 兜底解析 outputs[*].images[*]（submit_assembly.py :1009-1035/:939-965）→落点 GET /view 拉字节→桶写→presign 签发。**若 completed 帧零 output_paths 且 history 无该任务条目，A 侧只能 last_error 具名上浮（:1028 断股字面·设计案 §三行 80 定性在册），产物无从取证**——即「completed 宣称」信号源在引擎/B 状态面，「产物字节」真值在贵侧输出区，两面现势分歧不可由 A 单侧仲裁（D-4 双源分歧签名延续样本）。
4. **定性**＝A 网关行为链全程正常具名不吞；断点或分歧位于〔贵侧 history 清库时序 vs A 取件时刻〕、〔engine 完成上报未携产物路径〕、〔产物落盘位置不在 A 可见扫描面〕三者之一或其组合——**C 私有盲区不可外断，如实申报**。

**〔Q-1·历史语义给值〕** 请给值：INTK-0305 ephemeral 清库机制对 t-fdff484e 提交窗（2026-12-16 16:3x–17:0x HKT±）的适用语义——history 条目存活期多长？11 条存量是否为清库后正常水位（即「查无视频条目」能否反证「当时未产出」）？等价自查命令（贵机本机可跑）：

      # 判别看板：history 现存量 vs 引擎 output 目录现存量对照
      curl -s http://127.0.0.1:<facade端口>/comfy/history | python -c "import sys,json;print(len(json.load(sys.stdin)))"

**〔Q-2·产物持久化通道口径〕** 判词 §八.4 要求「C output 持久化通道或 presigned 真签核验后再议 video 族承诺」。请贵侧给值：video 产物是否有计划落 A 可读持久面（输出区共享挂载/对象存储上行/presigned 直挂任一形制），抑或维持 ephemeral 现状（→A 侧转案：video 族上线承诺前必须解决产物可取证性，维持缩面条目申名）。两问独立可销。

## 字段四：钉值取证面

- 时间窗＝A 侧 2026-12-16 当轮真实开火验收（QA-FINALGATE-R66 留盘原件 `.scratch/QA-R66/out_attr.txt`/`out_dump.txt` 照录可复核）；凭据面零明文零回显沿册。
- 关键钉＝t-fdff484e run_time_s=1398.693／GETTASK verbatim completed@100／HIST_TOTAL=11 零 video 条目／三面扫描零命中（均判词 §三/§七在册读数转录）。
- 本席全程零探针零开火（证据全部取自 A 侧在册判词与留盘原件转录）。

## 字段五：响应面与时效

候对方回执口径＝口径给值式（Q-1 给值清库语义判定＋Q-2 给值持久化通道取向）。回执落贵方 outbox＝投递归主理转递窗。时效＝随贵面下一收口拍；禁「尽快」类不可判值。我方随动＝Q-1 坐实清库假象则 A 侧登记「F-05 消解候复测窗」；Q-2 若给持久化通道则修法票归架构席另立（本件不预设修法）。

## 字段六：效力域申明五行

一＝本席写权域止于本仓 drafts/；二＝对 002 机与贵面仓内一切路径零写申明、全程零探针；三＝跨仓投递归主理人转递通道（本席成文不投递）；四＝消费判据归属贵面侧；五＝失效发现面＝随动账各自负责。**C 私有盲区申明**：凡涉 C 内部状态之断语本件均标不可定盘。

## 字段七：依据链

①判词 7cbd0e4 §三主表 F-05 行/§七.2/§八.4；②设计案 ee341b5 §三（回填链单点全貌）/§九未尽项 4；③蓝本 :5（D-4 终态双源无仲裁行）；④码面锚 submit_assembly.py :1009/:1024-1035/:939-965/:969-1004；task_ledger.py finalize :170（簿行零扩注记＝事后取证面局限佐证）。

## 字段八：P0 转发臂交叠辨明（随件如实注）

FG1FIX-P0-FWDARH（8520108）仅改 A 面 `_tool_get_task` miss 一跳 B 只读转发兜底——它使 QA 能**看见** B 侧 completed verbatim 读数（本件铁证 1 之来源），但不参与、不改变状态判定信号本身，更不参与产物取件回填链；双源分歧签名早于该臂存在（wave2 期同款在册蓝本 :5「三层分歧+假签」）。转发臂与本案关系＝**暴露者非成因者**。批一双源对账（73be50e presign 在场闸 fail-closed）已保证「缺产物必不发可达 URI」——故本轮观测形态为「无 URL 可验」而非假签泄漏，与该闸语义自洽。D4 案乙对账面（e00ed07 divergence_of）消费方注入接线仍候装配窗登册（跨件写域他件申报沿册）。

*草拟＝工程席 eng-red-clear1（一票一新鲜实例·−RED-CLEAR-WAVE1·2026-12-17 HKT·纯本地零开火）。临时物居 .scratch/ENG-RED-CLEAR1/ 不入仓。fp8=31acd3ee 唯一指纹形沿册。*