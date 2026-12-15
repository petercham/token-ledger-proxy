# 完工回传（回流四型＝完成）TK-UNIGW-FRAMENAN-20261215-1

- 席位＝engineer（工程席·一票一新鲜实例＝eng-framenan）·回流时戳＝2026-12-15（施工笔当轮）
- 票面真源＝`.collab/tickets/TK-UNIGW-FRAMENAN-20261215-1-framenan-nan.md`（rev-2 票前复核在册＝黄1 勘正读法采「C8 五钉恒等保持＝本票零触 gateway 件无需滚钉」；起笔现读＝ANCHOR 65e64f0（rev-2 转正笔）＝病灶五点位对位零漂移：fmt :45／fillFrameCard :673／分类腿 :685-692／主数值位腿 :695-703／元数据腿 :752-757）
- 租约对钉（leases.jsonl 两笔照登）＝
  - 笔一 ts=`2026-12-15T05:07:24Z`·lease hash `586e071afcc33b980a0978ec5cd1018a1c9521e8c520c8bb651fc4d725ceb73f`·countersign `architect:791923a1ccafd65a`·path_globs＝["monitor/monitor.js","tests/**"]
  - 笔二 ts=`2026-12-15T05:07:24Z`·lease hash `680a553cba336251a0bc5db102dc5a35526b901e3d856a9e602f83df3bf67dd7`·countersign `architect:be29fd0e6af1b92b`·path_globs＝[".collab/returns/engineer/"]
- commit＝`f93eb94858a3c3fd0a1032753d1e5d399a223699`（署名 engineer <engineer@local>·标题含票号·Refs trailer 带票面路径）
- claim 登记表零引用＝投递前对账槽行不适用（主张出处＝仓内现码现读＋现场 DOM 直证＋selftest 现跑）＝如实申报

## 一、写集自证（恰两枚全在租约笔一射程）

```
monitor/monitor.js         三腿＝fmt 卫臂（:45-53）＋fillFrameCard 主数值位取值序（:704-717）＋renderPlugins 元数据腿同步（:765-778）
tests/selftest_monitor.py  随码七枚新钉（§四）＋夹具（DOM-stub node smoke 形制沿 OPS-1206-GPUSPLIT 先例）
```

`git show --name-only f93eb94`＝上列两枚零越界。零触面坐实＝`gateway/**`／`data-defs/**`／`docs/**`／`config.json`／申报件／C8 五件全程零写入（rev-2 黄1 读法兑现＝未滚任何钉）。

## 二、刀面三段落点（对票 §二判词逐款）

1. **判词1 主数值位取值序**＝`fillFrameCard` :706 起＝`numPair = scalars.find(([, val]) => typeof val === "number" && Number.isFinite(val))` →有＝`rateParts(numPair[1])`（现势语义保留）→无数值标量有数值数组＝`fmt(arrays[0].length)` 降级计数→皆无＝en-dash（`\u2013` 沿 fmt null 臂缺位律）。字符串/布尔标量永不入主数值位＝sub 明细行腿（:720 逐行形）零改。
2. **判词2 fmt 卫臂**＝:47-53＝nullish/布尔直接 en-dash→其余 `Number(n)` 后 `Number.isFinite` 封顶（字符串/NaN/Infinity 全拦）＝字面 NaN 在格式化器层封顶＝两调用点同护。
3. **判词3 元数据腿同步**＝renderPlugins 值列 :767 起同款 numPair 三臂＝两腿共用取值序行恰两枚（静态锁钉机检）＝零语义分叉。
4. **判词4 镜像钉零扩**＝修腿内零段名/零 `facade|ports_table|hosts_table` 等域字面＝G-O3 十三枚 `_domain_lits` 钉新码下 `hits=[]` 保持绿＋observability_container T3 组件枚举漂移钉在场绿；零新组件零新申报键契约零滚版。
5. **判词5 fail-soft 零改**＝catch 臂 :726 一行 `unavailable` 逐字节未动。

## 三、验收格逐格读数（G-N1..G-N5）

- **G-N1 数值位真值格＝PASS（现场真值臂直证）**＝主理临时 key（fp8 `6ca036d6`／标签 FRAMENAN-GN1-tmp）种入两册后浏览器带 key 复跑：四枚 `/facade/status` 卡（status-ports/unified/hosts/lanes-diag）数值位＝**en-dash「–」**（payload 现读＝`ports[]` 对象数组非纯数值＋`in_flight` 映射两列皆不入＝无数值标量无数值数组＝票面三形之 en-dash 缺位形；`role local-split`/`last_good gen-image` 入 sub 明细行如常）；**status-capability 卡数值位＝非布尔裸显**（旧形 `Number(true)=1` 灭＝现显 `1755187.55GB/s`＝scalars 中唯一有限数值 `server_time 1797312049` 按判词①「首个数值标量现势语义」走 rateParts；`ok true`/`routable false` 落 sub 明细行）——epoch 入 rateParts 语义观感如实登记候 QA 判（＝判词①白纸形＝非 NaN 非裸布尔＝G-N1 三形之「真值」）。截图留册＝`.scratch/TK-UNIGW-FRAMENAN-20261215-1/GN1-fetchframe-truth-20261215.png`（sha256 `8abe3b828570fa2ed8bedff401bd43feebea5248af1699e82456d2ba83cd4f3f`）。
- **G-N2 禁 NaN 字面格＝PASS**＝现场 DOM grep＝`nanHits=[]`（真值臂与断源臂两跑皆 0＝**NaN=0 直证**）；selftest 卫臂五臂夹具＝`fmt("local-split")/fmt(true)/fmt(null)/fmt(undefined)/fmt(NaN)` 全出 en-dash＋`fmt(1234.5)='1,235'` 正臂不破＝绿。
- **G-N3 标量子行不破格＝PASS**＝现场 `role local-split`/`last_good gen-image` 四卡 sub 行渲染如常＋capability 卡 `ok true/routable false/server_time 1797312049` 三子行在场；夹具钉「sub scalar lines intact」绿。
- **G-N4 镜像钉＋回归格＝PASS**＝G-O3 零域字面钉 `hits=[]` 保持＋两枚新静态锁钉（卫臂形制在场／numPair 行恰两枚＋旧链 `typeof first === "number" ? rateParts` 零残留）绿；selftest_monitor **92/92 PASS**（基线 85 枚零回改＋新 7 枚）；五册点名不新增红＝monitor 92/92＋observability_container **26 passed 0 failed**＋plugin_registry **53 passed 0 failed**＋parity **51 passed 0 failed**＋consume_legs **12 checks 12 green**（含「C8 零回改钉（五件 blob＋行数恒等对钉）」绿＝五钉恒等天然保持＝未滚钉沿 rev-2 黄1）。读数口径差如实登记＝rev-2 基线段 obs=53/registry=12 与本窗现跑 obs=26/registry=53 册名对应以本窗现跑为准（rev-2 该两值系册名错位笔误＝现读 `RESULT:` 行为准）。全册十八枚另跑零红（proxy 册首跑一枚心跳臂先验红复跑 94/94＝该臂时序敏感沿册＝非本票载荷面；meter_exit 册 safe-delete 闸提示属他票夹具零红）。
- **G-N5 fail-soft 不破格＝PASS**＝现场断源臂双跑直证＝key 未在册形（401）下四枚 fetch-frame 卡各 sub 一行 `unavailable`＋数值位 `–`＋页面其余面正常（状态行「正常 · 显卡 2 张 · 每秒刷新」不拖）；夹具「fail-soft kept」钉绿。滚码＝**零滚码零中断**（monitor.js 属 8080 服务侧文件＝`_read_asset` 每请求现读磁盘＝服务侧 `curl /monitor.js` 现读已是新码：numPair×6＋卫臂在场＋旧链零命中＝浏览器强刷即得＝看护/三腿 1101/2001/3001/8787 全程零触）。

## 四、随码七枚新钉（selftest_monitor＝G-N3/G-N4 判据面）

1. `rev-FRAMENAN fmt guard arm locks non-numeric to en-dash`（静态锁＝卫臂形制在场）
2. `rev-FRAMENAN value-order locked in both legs, old strong-display gone (no fork)`（静态锁＝numPair 行×2＋旧链零残留）
3. `rev-FRAMENAN G-N2 fmt guard five arms -> en-dash (string/bool/null/undef/NaN)`（node 行为＝五臂＋正臂）
4. `rev-FRAMENAN G-N1 value order: num scalar wins (42) / num array counts (3) / no-scalar no-array en-dash / metadata bool card no longer shows 1`（node 行为＝三臂＋元数据布尔卡禁 1）
5. `rev-FRAMENAN G-N3 sub scalar lines intact`（role/active/server_time 明细行）
6. `rev-FRAMENAN G-N5 fail-soft kept: down source = one unavailable line, other cards unaffected`
7. `rev-FRAMENAN G-N2 DOM grep NaN == 0 across all plug cards`
夹具桩名零域字面（frame-a…meta-x／face-a…face-d）＝G-O3 钉语义不触。

## 五、临时 key 即焚反证（主理种入件＝W3-8 求助包闭）

- 求助包（四字段）＝G-N1 真值臂候 facade key＝已具名呈主理（SendMessage 在册）→主理种入两册放行→本席复跑真值臂如上→即焚。
- 回写反证＝`cp .orig.bin → 两册` 后 sha256 现跑恒等：`data/comfy-split-leg/facade_keys.json`＝`d48ff5c1d615f49a513ffc3bdb1469afd24a0064acf91bac2ff49a635cb0a226`（＝orig.bin 恒等＝与 OBSFACE 留册反证同值）／`data/auth-keys.json`＝`723194b78814276f50a3dc687722c9c1a560628206b08e37de3ccf93ee501b0e`（＝orig.bin 恒等）
- `keycycle_raw.txt` 已删＋浏览器 localStorage key 已清＋`grep 6ca036d6` 两册现跑零命中。

## 六、状态迁移呈报（REJECT 如实登记）

- `state-transition.py --from 4 --to 5 --kind signoff --return-type 完成`＝**REJECT**＝「当前态=1 与请求离开态=4 不符」＝账本 seq **112**／ts `2026-12-15T05:25:13Z`／event `audit_transition_rejected`／prev_hash `e8a7a522…`（＝seq 111 建立笔链衔恒等）／hash `da7aee64362f3768e12ed95d6b47383446cf4a28bca25343ffa06f4bce0c5fc0`。
- 语义＝本票账本停在 state=1（OBSFACE/GATEACCT/BATPY 同款判例＝节点推进 1→2→3→4 权不归工程席）＝本席走「你能走的态即止」＝即此为止＝完工真相源＝git 提交链 `f93eb94`＋本回执＋账本呈报行。

## 七、夹具清理

`.scratch/TK-UNIGW-FRAMENAN-20261215-1/`（keycycle_raw.txt／两 .orig.bin／commitmsg.txt／GN1 截图）＝本回执落笔后按票令即删（截图 sha256 已入 §三 反证行＝删后对读以哈希为准）。浏览器会话已 close。

（完成型·完）
