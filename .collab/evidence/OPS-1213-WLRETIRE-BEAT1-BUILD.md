# OPS-1213-WLRETIRE 拍一（前置兼容件）完工取证 — engineer-9

- 票＝`.collab/tickets/drafts/OPS-1213-WLRETIRE.md`（ANCHOR＝`a596674`＝票体 v1 登记放行笔）
- 施工范围＝票 S-5 拍一边界（S-2 取头改写腿＋WWW-Authenticate 头＋S-3 switch_proxy 持 key 腿＋S-6 新增锁；版本针不动）
- **S-1 清零刀零字面落盘**（受 S-5 时序硬门：E-①A 回执／E-②订阅腿首下发两枚验证候）
- 席位＝engineer-9（工程席）；日期＝2026-12-13

## 一、改动闭集（git diff --name-only a596674）

```
CHANGELOG.md
MANIFEST.md
gateway/collector_proxy.py
gateway/switch_proxy.py
tests/selftest_proxy.py
```

＋本取证件＋票面（票零改动＝四字段禁改合规）。config.json.example diff＝0 行（本次未触＝S-1 面归拍三）。租约六件＋evidence 面内＝闭集核验过。

## 二、施工内容对票逐条

1. **S-2 `_basic_key_view(headers)`**（collector_proxy.py 策略面新函数，import base64 随动）：
   - `Authorization: Basic ` 前缀大小写不敏感（RFC 7235 auth-scheme，沿 raw_key 先例）；
   - base64 解码（validate=True）→ UTF-8 decode → `partition(":")` 拆 user:pass；
   - key＝pass，pass 空取 user（浏览器凭据窗 key 入 password 字段）；
   - 非 Basic 前缀／无效 b64／非 UTF-8／双空 → **返回原 headers 对象**（诚实回落＝原判定字节不变）；
   - 视图＝原 headers 去 Authorization 行＋`x-api-key: <key>`（小写精确键＝keyauth.raw_key `headers.get("x-api-key")` 查面）；其余头原样随行（User-Agent 在＝face_of 归因腿零触）。
   - 接入点＝POST 顶闸 `_auth_ok(authv,cfg)`＋GET 兜底闸 `_auth_ok(authv,cfg)`＋401 拒行/台账身份 `key_identity(authv, ...)` 三处（POST/GET 闸＋chat hoist＝改取头不改身份＝C2 R2-3⑤）；**闸结构与白名单合取项零动**。
   - 函数居 collector_proxy 本体不入 keyauth＝零第二 auth 源（OPS-1211-KEYSYM ① 面别对称沿守）。
2. **S-2 WWW-Authenticate 头**：GET/POST 两处 401 `_send_fixed(..., extra={"WWW-Authenticate": 'Basic realm="gateway"'})`＝两面恒加零路径判别；`extra` 通道＝_send_fixed :1408 既有语义（精确大小写落线）；**`_AUTH_401_BODY` 字节零动**（verbatim 静态针＝1 在场，selftest body401 锁绿）。
3. **S-3 switch_proxy health()**：`urllib.request.Request`＋条件 `Authorization: Bearer <TOKEN_LEDGER_GATEWAY_KEY>`（H-1 主理裁候选①环境变量）；无环境变量＝不带 key 照发＝落既有 `except` 错误面语义（ERR 行可见＝禁静默当 PASS）；错误面不新立（HTTPError 特判=票外枝，自决不落）；既有 `r.status, r.read(120)` 返回形制零变。
4. **S-6 新增行为锁**：rec 名锁定 `WLRETIRE basic face: prompt header + decode leg + no second source`（白名单在场态可判子集）：
   - 判项① 既有 401 两面（GET /metrics 免 key＋POST /unload 免 key）响应带 `www-authenticate: basic realm="gateway"` 头＋401 body 字节对等＝**True**；
   - 判项② Basic b64(":"+KEY) 对非白名单 POST 面（/metrics）＝200 进闸（中继到上游夹具）＝**PASS**；
   - 判项③ 错 key Basic＝401 字节对等＝**PASS**；
   - 判项④ 解码失败（`!!!!not-base64!!!!`）＝401 字节对等（诚实回落走原判定）＝**PASS**；附加 user-field 腿 b64("KEY:")＝200＝**PASS**；
   - 静态反锁：`def _basic_key_view(` 恰 1／`_auth_ok(authv, cfg)` 恰 2／`key_identity(authv, cfg, client_ip(self))` 恰 3（含 chat hoist＝台账身份面对 Basic 聊天请求取真 key fp）／WWW-Authenticate extra 恰 2／keyauth.py 零 "asic"＋零 "base64" 字样＝解码面单源在策略件。
5. **CHANGELOG／MANIFEST 登记笔**：各一枚（编码守卫＝CHANGELOG BOM＋全 CRLF 保持、MANIFEST noBOM＋全 CRLF；python 断言式读数＝bare LF 0、CRLF==LF）。

## 三、验收读数（逐套具名·实跑）

- selftest_proxy：**94/94 全绿**（基线 93/93＋新锁只增不减；本席三跑＝93/94〔自票静态针计数误配＝席位自查即修＝归因＝identites 预期值写 2 实为 3〕→94/94→94/94；gate 族计时敏感偶发红本窗零命中）。
- selftest_monitor：**79/81**（红集＝gate_at×2 既成红＝基线同集不恶化）。
- selftest_gateway_status：**15/18**（红集＝GS-2/4/5 既成红＝基线同集不恶化）。
- selftest_watchdog：**47/48**（红＝「relaunched pid is the fake service」环境敏感既成红＝基线同红不恶化）。
- selftest_registry：**6/6**；selftest_daily_report：**15/15**；selftest_meter_exit：**6/6**（g1..g6 全 PASS 输出在册；该套自带 .scratch 旧夹具目录清理删除动作被权限面拒＝套件本身全绿＝运行期噪音登记备查）。
- 独立 smoke（`.scratch/OPS-1213-W1/wlretire_smoke.py`＝临时工作物落位合规）：**12/12**＝Basic 四判项＋Bearer 现面零变＋白名单在场 GET /health 200＋Basic 聊天 200＋台账行 fp＝真 key fp（身份面）＋拒行 fp＝错 key fp（归因面）＋GET /monitor 无 key 现态 200（白名单在场＝拍三判据不落）。

## 四、禁动清单逐枚读数

| 对象 | 读数 | 判定 |
|---|---|---|
| `_AUTH_ALLOW` 计数（工作区／ANCHOR） | 9／9 | 现值不变 |
| `_PROBE_ALLOW_ROUTES` 计数 | 5／5 | 现值不变 |
| `_probe_ip_ok` 计数 | 3／3 | 现值不变 |
| `probe_allow_ips` 计数（collector_proxy.py） | 3／3 | 现值不变 |
| `git hash-object gateway/keyauth.py` | `148bc0d364e32de748b620af7fcd40d0afb04aeb` | ＝票 S-6-6 指定值（blob 全等） |
| monitor/monitor.js、monitor/ext.js、ledger_watchdog.py、watchdog-launcher.py、gateway/keyauth.py、config.json.example | `git diff a596674 --` 全空 | diff＝0 |
| GET 闸 :1864-1869／POST 闸 :1572 豁免合取项 | 白名单常数与 probe 合取项原样在位（diff 只加视图行与注释） | 闸结构零动 |
| `_AUTH_401_BODY` | verbatim 行计数＝1＋selftest 字节锁绿＋smoke 两路字节对等 | 零动 |
| GATEWAY_VERSION | `"rev17v"`（:105） | 版本针不动（沿票 S-5 拍一） |

## 五、归因登记（候补／不落清单）

1. **INSTALL.md `TOKEN_LEDGER_GATEWAY_KEY` 释义一行＝租约外**（票定六件不含 INSTALL.md）＝释义文本建议：「switch_proxy 健康腿持 key 载体：设环境变量 `TOKEN_LEDGER_GATEWAY_KEY=<网关裸key>`（消费者侧凭证，不入 config 不入仓内文件；未设时 /health 探针诚实显 401/ERR）；消费侧自设，启动 bat 不改」——**候主理补**（本席未自写）。
2. **S-6-3 拍三态判据不落清单**：`GET /monitor 无 key＝401`＋`WWW-Authenticate` 在场（monitor 面）＝白名单退役后才可判＝本次以「既有 401 两面带 prompt 头」可判子集替代；smoke 已证现态 GET /monitor 无 key＝200（白名单在场）。
3. **KEYPULL 静态 callsites 针随形改钉**（family-needle 先例＝同 INTK-0080/0081 版本针随 bump 改钉口径）：三处 `key_identity` 入参从 `self.headers` 改喂 `authv` 视图；意图锁（三处带 client_ip＋旧形零枚）改钉参数尾面 `cfg, client_ip(self))`＝视图无关；新锁补 `view_sites == 3`。
4. **harness 补 key 腿枚举归因**：本次**零新增补 key 调用点**——白名单在场态下 harness 既有免 key 腿语义不变，新锁复用既有 401 面；归拍三随白名单退役一并处理（票 S-6-3 harness 枚举条款属刀笔窗工序）。
5. 在岗 8080/8787 零触＝真机两场景取证（S-2 ③-9）属换码窗后工序；E-①E-② 两枚验证回执＝外部挂账面不落本笔。

## 六、commit

- 一枚：message 前缀 `[OPS-1213-WLRETIRE 拍一]`；不 push（冻结归主理）。
- commit hash＝见回执正文（SendMessage 主理件）。
