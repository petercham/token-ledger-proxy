# TK-OPS-WSEQUIV-20261220-1 · WS 透传等价律落地（投影面整机退场·桥退化为 pid 重映射转发器）

## 一、票源与裁定（自包含）

- 票源＝用户（作者）裁定 2026-12-20 18:46（原话要义）：「ComfyUI 分段插件就是要聚合内部分段后的 WS 为对上游的统一 WS，上游的体验和直接接入 ComfyUI 的 WS 完全一致，一切额外的动作都是画蛇添足的多余动作！只要上游消费分段插件的 WS 和消费不分段工作流投 ComfyUI 直接得到的 WS 有任何一点儿交互消息上的不同，就是不合格。然后才是分段插件需要负责按 task_id 或指纹做任务路由、分段任务聚合等任务管理职责。」＝**WS 透传等价律**定版。
- **翻案入册（白纸·不留双形）**＝推翻 J-18 甲裁定（2026-11-25「零 node 键／带重投影／段明细丢弃」投影面）。J-18 甲及全部衍生形制（带投影、单调钳制、node 键剥离、超白名单键帧丢弃、合成 progress）自本票载荷笔起退场，不留双形、不留开关。
- 裁定件＝`.collab/architect/ADR-WSEQUIV-WS透传等价律裁定-20261220.md`（blob b9840f5b；本票直装其 §一/§二/§三/§五 结论；施工口径以其为准）。
- 现读起点码面＝comfy_gateway.py blob `397151ef…`（EXTENUM 入链后现值＝本票钉起点）。

## 二、载荷（comfy_gateway.py 单刀不合拆＝同一律四面，拆窗＝半网关携投影残留过夜）

1. `_bridge_event`（:4242-4302）重写＝退化为「SEG_JOBS 查键→抑制闭集五枚 {status, execution_start, execution_success, executing(node=null), 段级 execution_error}→data 内 prompt_id 单键换值→_send_ws 定向转发」转发器；集外帧（含未知新帧型）默认前转＝未来兼容臂；node 键保留；progress 逐段原生 value/max 直透。
2. E1 `_job_bands`（:4200-4239）整机删除不留双形；E2 `Job.seg_bands`/`Job.progress_last`（:310-311）属性删除。
3. `run_passthrough`（:3646）补登记 `_seg_register(fpid, job, "full")`＋finally `_seg_release` 对称臂（passthrough 任务 WS 现制失明＝与直投不等价；自然键闭集扩 full 一枚＝与 _LEG_RECOVERY full 行同词汇）。
4. `_lane_worker` :4126 合成 execution_error 补原生键 `exception_type`＝具名面值 `gateway_lane_execution_error`；宿主内部键（node_id/node_type/exception_stack_trace/audit_type）缺位不猜＝缺位恰是「无宿主节点败」事实面。
5. 律文注释面五处滚正（:19 文件头 /ws 面值行／:310-311 随体／:3881-3882 k_table 注记／:4176-4195 节头／:4242 系 docstring＋native-sample 随体注）＝律源注「作者裁 12-20 18:46」。
- 幸存零改＝TASKERR 臂B（execution_error 先判入册再转发，臂形制零改＝`selftest_taskerr.py` 夹具复跑恒绿＝幸存直证）；`h_ws`/`_conn_targets`/`_deliver` 定向语义沿原生零触；`_BRIDGE_SUB_NS` 零外泄律沿册；lane 合成 start/success 两腿零改（D2 timestamp 键律沿册）。

## 三、§F 测项（照 ADR §三）

- 新钉册＝`tests/selftest_wsequiv_passthru.py` W-1..W-7（原生帧序列逐型回放→pid 重映射后逐字节恒等＋回退序列零钳直证＋SEG_JOBS 不在册零前转＋passthrough full 腿在册＋合成 error 三键面＋定向三臂＋文本级恰零命中＝`_job_bands` 名／`seg_bands`／`progress_last`／`"max": 1` 合成字面／`"weight"` 带残迹）。
- 先验红在册＝开工轮对未施工码（397151ef）直跑新册，红读数落 `.scratch/TK-OPS-WSEQUIV-20261220-1/`。
- 随修钉＝parity P1 `397151ef`→现值滚＋termdom G-V4 `_lane_worker` `e9e54acd`→现值滚（合成 error 补一键＝合法改码）；VA-1 `_deliver` 钉零触恒等；邻册 taskerr/p5gate/registry_consume 等复跑全绿。
- 翻案诚实申报＝tests/ 现面无行为钉锁投影为正确（V-d 红态钉族现读不可指认）＝翻案对象＝律文面＋API-DOC 对外面两族（API-DOC §3.2 :354 承诺行滚正＝随装载窗对外知会另笔，不入本票码面）。

## 四、纪律与回流

先验红在册→载荷→随修→复跑全册→回流 `.collab/returns/engineer/RTN-TK-OPS-WSEQUIV-20261220-1-v1.md`。零 commit／零走账／票面四字段零触。租约写域＝`gateway/**` `tests/**`。解释器基座＝C:/ProgramData/Anaconda3/python.exe。无开关随码（等价律＝正确性律非特性）。
