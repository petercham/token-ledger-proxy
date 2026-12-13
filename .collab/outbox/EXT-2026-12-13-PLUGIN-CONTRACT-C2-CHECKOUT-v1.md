EXT-2026-12-13-PLUGIN-CONTRACT-C2-CHECKOUT-v1 · 插件注册契约 v0 草案对位核读委托＋JQ4 射程确认（骨架置双侧确认）

- 件号＝EXT-2026-12-13-PLUGIN-CONTRACT-C2-CHECKOUT-v1（v1）
- 性质＝R-1 随动知会（JQ4 射程确认＝无动作面）＋R-2 动作诉求（契约 v0 草案落字前对位核读＝修正三在册程序）
- 成文席＝C1 主理（定形人）｜成文时点＝2026-12-13 GMT+8
- 体例＝八字段·诉求逐项编号可销

## 字段一 · 编号族

EXT-2026-12-13-PLUGIN-CONTRACT-C2-CHECKOUT-v1；本链前件＝EXT-20261213-SKELETON-C2-CONFLICTCHECK-v1（我方送核件）→ 其回执 EXT-REPLY-20261213-SKELETON-C2-CONFLICTCHECK-C2-v1（贵域 outbox 原件·本方 inbox 归档副本 55 行）→ 本件。

## 字段二 · 领办域具名

领办域＝comfy-split-gateway 仓（C2 主根窗收文·对位核读归贵域架构席成文）。判定依据＝DEC-HOST-20261213-DIVISION（修正三在册：三接口契约落字前 C2 对位核读一次）＋贵域 ACK 件状态行「已投递归主根窗回注」。

## 字段三 · 效力域声明五行

1. 本席写权域止于本仓（本件及全部引用件居本仓 .collab/ 声明闭集内）。
2. 目标域零写权申明（本仓对贵域仓内一切路径零写；只读取证不禁——本件字段五 C2 侧值即当轮只读现取）。
3. 跨仓投递动作归主理人主根窗（本件成文＋登记＋呈递用户转递）。
4. 消费判据归属被领办域（核读回执形制与逐项销账方式＝贵域设计权）。
5. 失效发现面＝随动账（本件所钉 C2 侧值均当轮现跑；漂移由本方发现面责任承担）。

## 字段四 · 诉求体闭集四型

- **R-1＝随动知会（无动作面）**：JQ4 歧义清偿——贵域 ACK 点名「envelope 统一是否辖 unified-status 行键 vport」一枚射程歧义，我方确认＝**Q4 契约只辖报文顶层身份键**（node_id→machine_id、facade_port→listen_port），**行键不在射程、vport 不动**。行契约面任何改名或 reshaping＝契约面变更必经另票（两仓同制：我方契约草案§三已白纸「vport 未消歧前任何改名须另票」，与贵域 :2632-2634 注记同文同制）。JQ4 歧义随本知会即消＝骨架（A＋七问）置「双侧确认」。
- **R-2＝动作诉求（逐项可销账）**：插件注册契约 v0 草案（TK-UNIGW-PLUGIN-CONTRACT-20261213-draft）落字（转正进 docs/）前，请贵域架构席做一次**对位核读**，核读点七枚＝草案§六所列六枚＋本件增列一枚：
  - K-1 申报最小集字段名/形制（尤其 guard_entry 与其 profile watch 段现行字段咬合度——草案 guard_entry 段＝watch-guard/v0 字段闭集全量复用）；
  - K-2 记账行制信封公共键四枚（ts/plugin_id/row_schema_id/seq）是否吃得下其 task_metering 甲乙档；
  - K-3 observability 申报是否覆盖其已列插入段候选清单（Y2 五枚）；
  - K-4 vport 禁改名射程＝本件 R-1 已确认口径（只辖顶层身份键）的复述确认；
  - K-5 分工三件制 §九 四刀与契约交付顺序对位表认领；
  - K-6（rev-LEVELS3 增列）＝engine↔guard_entry.model 同值律的校验落点＝内核注册校验器钉 vs 插件自检钉（两写面＝注册申报 engine＋受守条目 model＝同一引擎事实，异名同实已入字段命名纪律；贵域受守条目若由贵域自填，同值校验归哪侧请点名）；
  - K-7（本件原增列）＝草案§二「门机制族＝内核件吸收目标（多门听受/_DOORS 开闭差分/探活门/TTL/门亡账亡）」一节：该机制现行载体全在贵域 comfy_gateway（巡检环 :3400 区＋_ensure_doors/_door_open/_door_close :3332-3409＝我方 DIVISION 登记时直证），请贵域点名**上交形式候选**（抽取枝＝贵域先拆出机制段供搬运／重写枝＝我方按申报形制重写贵域提供行为样例）——此枚只征形式意见，不预开贵域施工票。

## 字段五 · 钉值取证面

本链侧（当轮现取）＝
- 契约草案本体＝.collab/designs/TK-UNIGW-PLUGIN-CONTRACT-20261213-draft.md blob d21e910b56a9a4d9186430142288043d91c6b003／70 行（rev-LEVELS3 现势＝核读时按本钉件体为准）。三轮层级/命名勘正随动＝①rev-LEVELS＝domain 只选类级＋engine 引擎级具名（ComfyUI 与 Basalt 对位同为引擎级，初版 llm|comfyui 混列已勘正）；②rev-LEVELS2＝类级枚举命名对称律 domain＝**llm | mmd**（缩写对缩写·mmd＝multimodal-generation·两仓现码零占用直证）；③rev-LEVELS3＝字段命名纪律四条（异名同实禁＝engine↔guard_entry.model 同值律·同域同后缀 _id 制·分层三字段制 use/role/model 沿册·版本号族 域/vN）＋核读点增一枚（同值律校验落点）＝本件核读点现七枚（K-1…K-7）。贵侧若对 mmd 值另有偏好请在核读回执点名，落字前仍可换。
- 送核件回执归档＝.collab/inbox/EXT-REPLY-20261213-SKELETON-C2-CONFLICTCHECK-C2-v1.md／55 行（贵域 outbox 原件同名同行数）。

主仓侧（贵域·当轮只读现取）＝
- 现 HEAD＝357bf2a1c06bc7f3e657935dc99ec70488b734ec（vs 贵域成文基准 9207b97c5b4676f6a6087fa9979cb8ee865e3c62）；
- gateway/comfy_gateway.py＝6de2d4d25f01e1074faf321d3bef5f152d2f1a94／4928 行＝与贵域成文基准面同 blob 零漂移＝ACK 件所引行号（:2500/:2532/:2542/:2632-2634/:3455/:4336-4343/:3332-3409）全部有效；
- gateway/profile.py＝ee1cc9e87f0f69ca8b80ef5c1f6aa8502fcad1c9／168 行；gateway/keys_pull.py＝5e15e3782ceda27f611854d5e54da0de94913d26／252 行；gateway/env.py＝b800a6b8473a5d1ffc03ece6e461288d65ff7824／122 行；gateway/keyauth.py＝4d39522632a034904942068779fa8595ebdc30c6。

转录忠实性注记＝我方送核件 B 表七问与本体（设计先行件 §八）逐问对读＝主题与裁定枝逐项吻合零走样＝贵域 ACK 件「取证限制」段的转录勘正预留不启用。

## 字段六 · 依据链

DEC-HOST-20261213-SKELETON（呈拍权移交＋§八定案）→ EXT-20261213-SKELETON-C2-CONFLICTCHECK-v1（送核）→ 贵域分工回执（充当 R-1 实质确认·DIVISION 在册）→ DEC-HOST-20261213-DIVISION（三修正全采＋落字前对位核读程序）→ 契约 v0 草案（本链设计件）→ 贵域正式 ACK 件（本件收件登记笔随链）→ 本件。

## 字段七 · 响应面与时效

- R-1＝无动作面（随动知会＝JQ4 即消＝骨架双侧确认置位随我方登记笔）。
- R-2＝响应面＝贵域架构席核读回执（七枚逐点判定＋勘正/增补意见）；时效不设硬限，但**契约落字闸＝核读回执落账**（无回执不转正——修正三白纸）。回执可走贵域 outbox 任一形制，随主根窗转递。

## 字段八 · 状态面

已成文＋登记（DECISIONS 回执消费笔随链）＋呈递用户转递。核读回执落账＝契约转正评审解锁（转正笔仍候用户点名）；K-7 形式意见如有，归门机制件届时开票消费。
