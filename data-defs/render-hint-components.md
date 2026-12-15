# render_hint 开放组件枚举注记（随包分发面·观察容器组件名册）

- 票＝`TK-UNIGW-OBS-20261213-1`（S-4 配套注记）。
- 本注记只教名册：**组件枚举只指不搬**——机器真源＝`gateway/observability_container.py::COMPONENTS`（码面枚举＝唯一真源），描述面真源＝`docs/backend-plugin-contract.md`（blob `878c3212…`／88 行）§四（观察窗插入段＝只读观测不得反向成控制通道）。本件不复制枚举校验逻辑＝防三源漂移（守卫册 T3 漂移钉对读码面与前端字面值）。

## 开放组件名册（终裁甲在册＝票 §六）

| render_hint 组件名 | opts 旗标子集 | 前端载体取证（monitor.js 现码面） |
| --- | --- | --- |
| `metric-card` | `sparkline` / `speed` / `split-value` | 卡片骨架工厂 `cardHtml`（`st-card metric-card` 骨架＋`st-metric__spark` 波形＋`o.speed`/`o.splitValue` 两列旗标） |
| `multi-sparkline` | （无 opts） | 多序列波形骨架 `drawMultiSpark`（每序列一条彩色线＝SERIES_COLORS 现制） |
| `fetch-frame` | （无 opts＝frozenset() 缺省·rev-OBSFACE） | 门内自渲染臂＝按段 `source_face` 经 8080 同口自取 JSON→标量/数组逐行通用渲染（复用 scalars/arrays 腿＝`renderPlugins` fetch-frame 臂）；取数失败＝该卡一行 "unavailable"（fail-soft 不拖整页）；前端零段名字面分支（G-O3 机检钉） |

## 不开放族（白纸沿票面）

壳内业务卡族（监视页 `monitor.html` 壳内 `state-card`／`ctx-card`／`req-card`／`cc-card` 诸卡）＝**内核自有业务卡，不开放**＝申报面 `render_hint` 填该族名＝容器校验拒收（`render_hint ∈ COMPONENTS` 不入枚举＝该段 drop 一行归因）。本注记只白纸不开放语义，不列该族值为可用值。

## 语义沿册（一行）

`render_hint`＝内核 UI 组件名枚举＝内核自身词汇面（契约 §一 指针制：内核不解释策略册内容）；组件枚举闭集形状查与 K-6「禁查引擎词表」两立不互侵＝引擎/域语义词表零入容器码面（切缝④＝容器禁硬编码域字段＝段内业务字段透传不解释）。

## 变更纪律（三处一体）

组件增删＝三处一体随动＝**观察容器码面**（`gateway/observability_container.py::COMPONENTS`）＋**本注记名册**＋**守卫册**（`tests/selftest_observability_container.py` T3 漂移钉＋前端载体取证腿）；另前端渲染载体（`monitor/monitor.js` 组件字面值）由 T3 对读钉强制恒等＝漂移即红。必经票＝沿契约 §五 :74 字段增删必经票形制。
