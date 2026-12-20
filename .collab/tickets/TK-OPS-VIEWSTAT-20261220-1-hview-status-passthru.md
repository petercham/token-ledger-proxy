# TK-OPS-VIEWSTAT-20261220-1 · h_view 补上游 status 透传（#3 Q5 认领兑现腿）

## 一、票源与裁定（自包含）

- 票源＝#3 线程我方回帖 `7868798709` Q5 节白纸承诺（2026-12-19）：「200+空体＝我方门面现腿行为……status 丢失属迁移期回归缺陷……修腿＝h_view 补 `status=r.status` 透传（一行级微改，候我方开票装载窗，落地后另行知会）」。A 侧判读口径「200∅ 与 404 同属产物缺席族」已照收在册。
- 病灶现读＝`gateway/plugins/comfy_split/comfy_gateway.py` `h_view`（:4533-4538）：query 串直转宿主 `/view`＋响应体透传，`web.Response(body=...)` 未带 `status`＝上游 404+0B 出门面成 200+空体＝缺席伪装成功＝A 侧采回腿误判源。

## 二、载荷（射程闭集）

`h_view` 响应构造补 `status=r.status` 一枚＝上游 status 全谱 verbatim 透传（200/404/其他）；`content_type` 腿零动（上游空 content_type 回退 "image/png" 沿现码＝如实保留并注记）；其余腿零动。

## 三、§F 测项

- F-1 夹具级＝假上游三态（200+body／404+0B／403+富体）→ 门面逐态 status 恒等直证。
- F-2 生产现效候装载窗＝`GET :8080/comfy/view?filename=不存在.png&type=output` → 404（装载前该格现读应为 200 红＝先验红）。
- F-3 邻面零触＝h_upload（:4549 已带 status=r.status＝对照先例）／h_history／路由册零动；comfy_gateway 哈希钉随滚（G-V4 现算）＋parity P1 滚钉。
- F-4 码面零端口字面沿册；知会债＝落地装载后 #3 线程回帖知会 A 侧（主理面）。

## 四、纪律与回流

先验红在册→载荷→随修→复跑（termdom 全册＋parity＋涉 view 钉册）→回流 `.collab/returns/engineer/RTN-TK-OPS-VIEWSTAT-20261220-1-v1.md`。零 commit／零走账／票面四字段零触。租约写域＝`gateway/**` `tests/**`。解释器基座＝C:/ProgramData/Anaconda3/python.exe。
