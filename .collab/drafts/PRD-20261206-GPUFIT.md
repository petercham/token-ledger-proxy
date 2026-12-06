# PRD 交接件 — 显卡卡右列「/ N GB」单位裁切（GPUFIT）

- 日期：2026-12-06 · 席位：产品（product-5）· 性质：维护票（微档）输入件，轻链不多加工
- 来源＝人类输入 INTK-0075（ledger seq 75 已登记；输入件 `.scratch/intake-20261206-gpufit.txt`，sha256 `9d0f68683440aa70462c980506af79202e6c402c31b85c2432d4fa5ec2557bdd` 本席现跑校验一致）。本件只引 intake，解读另立标注。
- 取证件（现读）：
  - DOM 几何取证 `.collab/evidence/20261206-gpufit-dom-geometry.json`（sha256 前8 `18cccb76`；Playwright 真机 1400x900 视口，rev17k）
  - 真机截图 `.collab/evidence/20261206-gpufit-live-1400.png`（「/ 72 GB」「/ 24 GB」单位贴卡框右缘外溢现证）
- 现场 CSS 读数（本席当轮现读）：monitor.css `:175` `.speed-values > div{…min-width:0}`；`:182-184` ＝ OPS-1206-GPUOVERFLOW 三条显卡卡专属规则在场（右列值实测已降至 22px 档）。

---

## 1. 缺陷复述（用户视角）

监视页显卡卡主数据行右端内存读数（如「60.8 / 72 GB」「0.5 / 24 GB」）的单位段「/ N GB」被卡片右框裁切伸出框外；1400 与 1920 两档视口均复现。用户原话（intake 逐字）：⟦「你管这个叫修好了？不自己截屏检查一下的吗？」⟧——前票 OPS-1206-GPUOVERFLOW 修后此缺陷仍在。

几何现证（intake＋evidence json，非解读）：卡框 x=24..350（宽 326）；右列容器 `.speed-prefill` 被压至实宽仅 46px，而右列 nowrap 内容（大数字＋「 / 72 GB」）固宽 ≈91px；`<small>`「 / 72 GB」实伸 x=332..376，超出卡框右缘 x=350 约 26px＝溢出本体。

## 2. 需求一句话

显卡卡右列「大数字 / N GB」整体完整落在卡片内容区内：任何 ≥320px 卡宽下不裁切、不贴边（右列内容右缘与内容区右缘之间留 ≥4px 呼吸量）。

## 3. 验收判据（逐枚可机械判）

- **A-1 真机浏览器截图取证＝必交物**：≥1400 与 ≥1920 两档视口各一张截图，两张显卡卡（RTX PRO 5000 / RTX 4090）右列「/ N GB」完整在卡框内；同轮 DOM 几何读数（boundingClientRect）落 evidence 件：`small` 右缘 ≤ 卡内容区右缘 − 4px（呼吸量硬数值），两档视口各一组。仅 JS/CSS 静态自测锁不算本枚验收。
- **A-2 左列不破版**：左列内容（大数字 util%＋模式徽章＋可换行 sub）仍正常换行，徽章 `height:20px` 基线锁不回归。
- **A-3 邻面零位移**：速度卡/CPU 卡等非显卡卡版式零位移＝选择器作用域断言（新规则须含 `[data-mx-section="gpu"]` 类限定；辅证 `clamp(20px,2.2vw` 计数改前后均＝1、`.st-metric__value small`（:122）verbatim 未动）。
- **A-4 编码锁不破**：monitor.js / monitor.css 均 noBOM＋全 CRLF；js 内 en-dash 以 `\u2013` 转义。
- **A-5 主套全绿**：`tests/selftest_monitor.py` 全绿（允许新增溢出几何/结构锁；既有锁面零改动零回归，现基线沿前票 72/72 起点）。

## 4. 明确不做

不改数据流（/ext.json 零字段增减）；不动 `-pv` 写入逻辑语义（数值口径 toFixed(1)/toFixed(0) 与「GB」文案零变）；不 bump GATEWAY_VERSION（rev17k 不动）。修复机制（flex `0 0 auto`／grid `minmax(0,1fr) auto`／左列退让等）由架构席裁定，intake 已给方向不限定手段；字号阶梯保留或调整属技法面。

## 5. 对上一票的关系＝二次回流票

OPS-1206-GPUOVERFLOW（已完结）判据缺陷＝只锁字号阶梯、未锁「整体落框」——本轮真机坐实该三条规则已生效（右列值 22px）但溢出照旧，根因是 flex `min-width:0` 把右列压到 nowrap 固宽之下，非字号。本票（GPUFIT）验收必含 A-1 真机截图＋几何读数，堵住「自测绿但真机没修好」通道；GPUOVERFLOW 三条规则允许被本票覆盖/替换，但覆盖须在票面记裁。

---

*引用面自查：本件只引 INTK-0075 登记件与链上实物（evidence 两件、monitor.css :175/:182-184、OPS-1206-GPUOVERFLOW 票面），行号均本席当轮现读；未引用账本外状态源；未复制改写 intake 正文（引用处已 ⟦⟧ 标注）。*
