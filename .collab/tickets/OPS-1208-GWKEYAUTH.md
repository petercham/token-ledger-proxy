# OPS-1208-GWKEYAUTH 网关侧 key 校验（鉴权闸补装·维护票·微档·rev bump·紧急）

## 票头（登记区）

- 票 ID：`OPS-1208-GWKEYAUTH`
- 票名：/v1/* 全路径网关侧 key 校验补装——引擎放开 key 后整条链路零鉴权、网关听 0.0.0.0:8080＝局域网免 key 可用（用户实测网关免 key chat 200）；401 报文字节对齐引擎形态；恒时比较；键文件热读
- 票型：**维护票（微档·rev bump＝GATEWAY_VERSION rev17n→rev17o）·紧急优先级**——安全缺陷修复票（审计坐实类）
- 来源＝人类输入 INTK-0081（已登记；原件 `.scratch/intake-20261208-gwkeyauth.txt`，sha256[:16]＝`5b04933f4a21df6e`，本席当轮 `sha256sum` 实跑一致）。用户原话（intake 逐字）＝⟦以前是引擎在拦人（靠我们的多 key 补丁），网关从来只是透明转发。现在引擎放开了，等于整条链路零鉴权，而网关听在 0.0.0.0:8080——局域网任何机器免 key 可用。实测确认：网关免 key chat 返回 200。这个必须马上补。⟧工单要点五条 verbatim 在册（校验范围/双 header/401 字节对齐/白名单/恒时比较），本票②按此展开。延续硬裁＝DEC-HOST-20261208-NAS-CONTRACT-FROZEN（401 报文对齐引擎形态＝NAS 报错解析不改）。
- 开端读数（起草席当轮实跑）：ANCHOR＝`931aaed`（GWABSORB 完工收口登记笔；rev17n 代码笔＝`1e36b8a`）；`git status --porcelain`＝**0**；`wc -l gateway/collector_proxy.py`＝**1507**；`GATEWAY_VERSION = "rev17n"`（:89 现读）。基线五套（当轮实跑，退出码 0）：selftest_proxy **53/53**（GWABSORB 上线后）、selftest_monitor **79/79**、selftest_registry **6/6**、selftest_daily_report **15/15**、selftest_gateway_status **15/18 在岗红**（GS-2/GS-4/GS-5＝rev17m engine_live 既成红，主理已裁归另案直修，本票按「对基线不恶化」口径）。编码守卫现跑：collector_proxy.py／selftest_proxy.py／config.template.json＝noBOM＋全 CRLF；CHANGELOG.md＝带 BOM＋全 CRLF（既有态，改动须保持）。
- 起草席位／修票权席位：架构席
- 修订记录：**v1**（初稿；本票放行前零施工）

### 分档判据读数（微档入档）

- 声明闭集文件数＝**5**（gateway/collector_proxy.py、tests/selftest_proxy.py、config.template.json、CHANGELOG.md、MANIFEST.md；不含票本体）——≤5 微档阈值命中。
- 入线四词预核＝本仓无该词表放行登记在册（沿先例），不适用申明一行。
- 入档结论＝**微档**；错判即红条款未触发申明。
- 攒批枚数账＝不适用（单票）。

### 准入自查（票面自证）

1. **对外契约变化面已裁**：NAS↔网关面——**带 key 请求零变化**（401 报文字节对齐引擎 0.7.1 形态＝NAS 报错解析不改；成功路径零动）；**无 key/错 key 请求由 200（洞）变 401（补闸）＝本票目标本身**，属安全修复非契约漂移（用户原话坐实＋硬裁口径下唯一允许的语义变化＝洞的关闭）。/health、/gateway/status、/capabilities、/monitor*、ext.json 监控面零动（白名单放行）；台账 rec 新增 `auth_reject` 可选字段（JSONL 增字段，NAS 不读台账）。网关不写 Basalt 面文件（只读，读权先例＝engine_metrics_key_file 已在 config 在岗）。
2. **口径已裁**：用户工单五条＝规格输入直接采纳；热读/装载、fail-open/closed、开关有无、台账联动属技法面＝本席 A-x 自裁（现网证据在册：NAS 请求带 key＝②-0-4）。候裁 2 枚（H-1/H-2，见候裁单列）。
3. **可机械验收**：③＝闭集核验＋行为锁（假键/无 key/真键/双 header/白名单/热读/fail-closed/401 字节/台账行）＋静态锁（compare_digest 在场＋比较反锁＋白名单闭集 verbatim＋版本钉）＋主套＋回归对基线＋编码锁。
4. **不触真源与邻面**：`monitor/**`、gateway 其余四件、`config.json`（本机不入仓）、`reporting/**`、`data/**`、`logs/**`、四邻测试套、Basalt 面（只读）零触碰；在岗 8080/8787 不触（selftest 走 throwaway 端口沿例）。

### 影响面分析必答栏

- 装载面变化：collector_proxy.py 增鉴权函数组（`_key_ring` 热读＋`_auth_ok` 判定＋401 合成）＋do_POST/do_GET/_pass_post 三入口前置闸＋`import hmac`；config.template.json 增一键；重启＝**主理候窗部署**（在岗 8080 换 rev17o；本票无 flag＝部署即生效＝「必须马上补」语义）。
- 用户会话面变化：带合法 key 的 NAS/浏览器会话零变化；无 key/错 key 的局域网请求从可用变 401（＝修复目标）；监控页/健康探针/状态面零变化。
- 反例枚举（明确不影响面）：①监控与本地路由——白名单闭集＋非 /v1/ 面不判（③-3 白名单各路径 200 锁钉）；②成功转发节奏——闸只在本机入口判（urlopen 之前），401 短路＝无转发发生，SSE/Content-Length 纪律零触，既有 401/500 透传锁保持（那是上游 401 面，本闸在其前对无 key 请求短路＝上游 401 只可能来自带 key 请求＝引擎面，两面无叠合；归因见 A-6）；③gate 语义——401 短路发生在 gate acquire 之前（不进闸不排队＝③-8 禁动锁＋行为锁）；④absorb 引擎契约面——鉴权与 `absorb_engine_contract` flag 零耦合（A-4）；⑤台账既有字段语义零动（`auth_reject` 为新增可选）。

---

## 票体四字段（自包含）

### ① 目标

在网关入口补装鉴权闸（此前全链路鉴权实际由引擎多 key 补丁承担，补丁撤除后网关透明转发＝0.0.0.0:8080 局域网免 key 可用）：**对 /v1/* 全部路径（POST 与 GET）实施 key 校验**——键集＝`team-keys.txt`＋`api-key.txt` 两文件并集（mtime 热读，改 key 免重启），双 header 形态（`Authorization: Bearer`／`x-api-key`，scheme 大小写不敏感沿 key_identity 现读口径），**恒时比较 hmac.compare_digest 禁 ==**；校验失败＝本机合成 401 字节对齐引擎 0.7.1 形态 `{"error": {"type": "authentication_error", "message": "missing or wrong API key"}}`（NAS 报错解析不改）；监控/本地路由白名单放行（闭集枚举）；鉴权失败入账本一行（error=401＋fp＋auth_reject）。无开关直接生效＝安全闸不设关（A-5）。

### ② 规格

#### ②-0 取证必答栏（起草席当轮现读·全部实跑/实读）

1. **洞的坐实（intake 三铁证＋本席复核）**：全仓 401 生成面＝仅 do_GET :1350 注释「pass real status through (401 etc.)」＝上游 401 透传面，网关自身零 401 代码（当轮 grep 复核）；`key_identity`（:669）＝纯账本指纹（sha256[:8]＋key_labels 标签），非校验；config.json `listen`＝`0.0.0.0:8080`（现读）。
2. **401 引擎形态字节（对样真源）**：v0.7.1 `serve/handler.py` :459（`git show v0.7.1:` 现读）＝`self._json(401, {"error": {"type": "authentication_error", "message": "missing or wrong API key"}})`；intake 工单第 3 条逐字同款。本票 401 体＝**模块级 verbatim bytes 常量**（③-4 字节锁），不走 json.dumps 运行时拼装＝字节级钉死；Content-Type 引擎 `_json` 渲染头未逐字节核验＝登记为「body 字节对等硬锁＋头走网关既有 application/json 形状」（归因登记，NAS 解析 body 不解析该头细节＝风险不入 H）。
3. **键文件面（Basalt 域只读）**：`C:/Work/LLM/Basalt/team-keys.txt`＝注释头行＋`姓名: sk-…` 行（现读结构，键值不入票）；`C:/Work/LLM/Basalt/api-key.txt`＝单行键文件（无换行尾）；`keys-arg.py`＝键串拼装口径（含敏感值，本席未逐行读＝敏感门拒登记；口径按 intake＝两文件并集）。解析规则（S-1 钉死）＝逐行 strip；跳过空行与 `#` 注释；行内含 `:` 取冒号右侧 token，否则整行 token；token strip 后非空即入键集。**读权先例在场**＝config.engine_metrics_key_file 已指同域文件且 :331 在读。
4. **现网 NAS 带 key 实证（「无开关直接生效」的断供风险排除）**：台账近三日（requests-2026-12-06/07/08.jsonl）现跑＝**11502 行全部带 fp**（fp 非 "none"＝请求头携 key），distinct fp＝**4**＝与 key_labels 四枚一致＝NAS 侧全部请求已带 key，闸生效不断 NAS。
5. **路由面白名单核定（当轮 do_GET/do_POST/monitor_ext.answer 现读枚举）**：本地应答路由（不判）＝`/capabilities`、`/v1/capabilities`（:1282）、`/gateway/status`（:1298）、monitor_ext 面（answer :632 现读闭集）＝`/ext.json`、`/monitor`、`/monitor.js`、`/monitor.css`、`/monitor-sprite.svg`、`/ext.js`、`/health`。白名单闭集（代码硬钉）＝上述全部（含 /v1/capabilities——intake 点名放行；位于 /v1/* 前缀内＝须显式出白名单）。**/metrics /ports /slots 归因**：网关无这些本地路由（当轮 grep 无定义＝仅 `_engine_fetch` 内部探针对上游取数与 pass-through 面）；`/metrics` 双重身份＝网关自身探针取数面（_engine_fetch，不涉客户端鉴权）＋浏览器/局域网直访透传面——本票鉴权范围＝/v1/* 前缀（工单第 1 条），/metrics 透传不判＝**非 /v1/ 控制面敞口（/metrics、/unload、/sleep、/tokenize 等）登记 H-1 呈裁**，本票不擅自扩面。
6. **落点锚（现读行号）**：do_POST :1068（`body=self._read_body()` 后、kind 判定前后皆可在 urlopen 前短路）、_pass_post :997（/v1/responses 等 POST 走此＝同样要判）、do_GET :1279（本地路由应答之后、透传之前判——本地路由先行 return 天然白名单化，闸＝对落到透传面且 path 以 /v1/ 开头的请求判）、key_identity :669（提 key 口径复用：`Authorization` 或 `x-api-key`、`bearer ` 前缀大小写不敏感 strip）、_send_fixed :902（401 走既有精确 CL 通道）、imports :54-68 **无 hmac**（S-1 须补）、mtime 热读先例＝`_gate_params` per-request mtime-guarded cache（:1491 注释在册，零线程）。

#### ②-1 声明闭集（本票唯一可写仓内面）

```
gateway/collector_proxy.py                 (S-1 函数组＋S-2 三入口前置闸＋GATEWAY_VERSION→rev17o)
tests/selftest_proxy.py                    (S-3 新增行为锁组＋静态锁；既有 53 枚断言零改动)
config.template.json                       (S-4 新键 auth_key_files)
CHANGELOG.md                               (S-5 rev17o 登记节·保持既有 BOM)
MANIFEST.md                                (S-5 第二节同拍登记)
.collab/tickets/OPS-1208-GWKEYAUTH.md      (本票本体，登记面，不计施工验收 diff 面)
```

其余全部零触碰，含：`monitor/**`、`gateway/ledger_watchdog.py`、`gateway/switch_proxy.py`、`gateway/paths.py`、`gateway/watchdog-*`、`config.json`（本机不入仓）、`reporting/**`、`data/**`、`logs/**`、`docs/**`、`tests/` 其余套、`README.md`、`INSTALL.md`、`.collab/drafts/**`、`.collab/decisions/**`、`C:\Work\LLM\Basalt\**`（**只读面＝零写**）。

#### ②-2 禁动面

- 转发链零动：鉴权只在本机入口判（urlopen 之前）；401 短路＝无上游请求发生；既有上游 401/403/500 透传语义零动（带 key 请求到引擎后的 401 面＝引擎自己的判定，本闸不重复不掩码）。
- gate 语义零动：401 短路在 gate acquire **之前**（不进闸、不排队、不 release）；既有 gate 锁面保持。
- SSE/Content-Length 纪律：401 走 `_send_fixed`（精确 CL）；`responded`/`close_connection`/`_start_chunked`/`_pump` 零改（③-8 禁动机检）。
- 台账既有字段语义零动：CANON_INT、model 回写、queue_wait_ms 等零改；新增仅 `auth_reject: true`（可选字段）。
- 键值不泄漏：401 报文/台账/日志零含键明文（台账用 fp＝sha256[:8] 沿 key_identity 既有口径；日志行仅计数/状态变化）。
- 既有测试锁零改动：selftest_proxy 53 枚逐名保持；只新增不重排。**既有锁带 key 实证（当轮 grep 实跑）**：marker key 定义闭集＝`KEY`(:38)/`KEY_WAIT`(:45)/`KEY_FAST`(:46)/`KEY_3RD`(:49)/`KEY_3DROP`(:51)/`KEY_GE1-3`(:53-55)/`KEY_A1`(:112) 九枚＋字面键 `secret-xyz`(:848 非 chat 中继)/`sk-via-x-api-key`(:995) 共 **11 枚**；`KEY_*` 引用计数＝**41 行**；提 key 面锚＝:740/:974/:995/:1263/:1269/:1361/:1399/:1781。既有 /v1/* 行为锁绝大多数带 key＝天然过闸。**适配方案（H-2 预裁体）**＝harness cfg（:772 构造→写 tmp `config.json`→子进程 `--config` 直传）追加 `"auth_key_files": [<tmp 键文件>]`，该文件含上述 11 枚键闭集＝既有 53 锁零改即过闸；不加则 `_key_ring` 缺省读 Basalt 真实文件＝既有锁成片红＝施工首步必做此注入（属 harness 面非既有锁断言面，不触「私改既有锁」红线）。个别以无 key 打 /v1/* 的既有锁（若有）＝按「既有锁语义优先」回报主理，不得私改断言逻辑（归因先例＝GS 红处理同款）。
- 不改引擎面、不写 Basalt 面文件（只读）。

#### ②-3 逐条施工规格

**S-1 模块级鉴权函数组（插入位＝`key_identity` 之后；imports 补 `hmac`）**：

```
_AUTH_401_BODY = b'{"error": {"type": "authentication_error", "message": "missing or wrong API key"}}'   # byte-exact engine 0.7.1 shape (INTK-0081 work-item 3; NAS parser unchanged)
_AUTH_ALLOW = ("/capabilities", "/v1/capabilities", "/gateway/status",
               "/ext.json", "/monitor", "/monitor.js", "/monitor.css",
               "/monitor-sprite.svg", "/ext.js", "/health")     # closed set, code-pinned (②-0-5); config-reload-proof by design

def _key_ring(cfg):
    # mtime-guarded hot read (precedent: _gate_params): cache (mtimes tuple, keys set) at module level
    # files = cfg.get("auth_key_files") or [defaults]; read each existing file, parse per ②-0-3;
    # mtime unchanged -> cached set; changed/missing -> re-read; both missing -> keys = None (fail-closed, A-3)

def _auth_ok(headers, cfg):
    # keys = _key_ring(cfg); keys None or empty -> False (fail-closed)
    # extract raw key exactly like key_identity (Authorization / x-api-key, bearer prefix case-insensitive)
    # empty key -> False; else any(hmac.compare_digest(raw, k) for k in keys) -> bool
```

纪律：`_AUTH_401_BODY`/`_AUTH_ALLOW` 两枚 verbatim（③-4 字节/行锁）；比较仅经 compare_digest（③-4 反锁＝鉴权函数组内禁 `==` 用于键值）；白名单＝代码硬钉不入 config（配置错不得开洞）。

**S-2 三入口前置闸**：

```
# do_POST（:1068 body 读取后、:1075 _absorb 行前后均可，须在 gate acquire 之前）：
path0 = path.split("?", 1)[0]
if path0.startswith("/v1/") and path0 not in _AUTH_ALLOW and not _auth_ok(self.headers, cfg):
    rec401 = {"ts": ..., "src": "proxy", "model": req_obj.get("model", ""), "key": tag, "fp": fp,
              "ip": client_ip(self), "error": 401, "auth_reject": True, "route": path0}
    self.recorder.write(rec401)
    print("[gateway] auth reject: 401 from %s route=%s fp=%s" % (rec401["ip"], path0, fp), flush=True)  # 计数/状态行，无键明文
    self._send_fixed(401, {"Content-Type": "application/json"}, _AUTH_401_BODY)
    return
# _pass_post（:997 入口）：同款判定（该面无台账行语义沿例——401 在此枝**仍写一行** auth_reject，可观测性裁 A-7；若施工发现该枝无 key_labels/tag 可算面＝fp 用 key_identity 同款现算）
# do_GET（:1279）：本地路由应答全部之后（:1332 return 之后）、cfg 透传之前：同款（GET 面无既有 rec＝只写 auth_reject 行＋stdout）
```

纪律：三处判定共用 `_auth_ok`；闸后既有代码零重排；tag/fp 复用 key_identity（提 key 口径同源＝A-2）。

**S-3 tests/selftest_proxy.py 新增锁（名字锁定·挂 INTK-0081）**：
- `INTK-0081 A: wrong key -> 401 byte-exact engine shape on /v1/chat/completions + ledger auth_reject row`——假键 marker→客户端 401 body 与 `_AUTH_401_BODY` verbatim 相等；tmp 台账读回该行 error=401＋auth_reject＋fp。
- `INTK-0081 A: no key -> 401 (fail-closed) incl. /v1/responses via _pass_post`——两路径无 key 均 401 等字节。
- `INTK-0081 B: valid key via Authorization Bearer AND via x-api-key both pass (200 relay)`——tmp 键文件一把，两形态各 200 且上游收到原 Authorization（沿既有透传断言面）。
- `INTK-0081 B: key ring hot-read without restart (mtime change -> new key accepted, old rejected)`——写 tmp 键文件二次（新键）→ 下一请求新键 200。
- `INTK-0081 A-3: both key files missing -> /v1/* all 401 (fail-closed), /health & /gateway/status still 200`。
- `INTK-0081 whitelist closed set: /capabilities /v1/capabilities /gateway/status /health /monitor /ext.json keyless all 200 (GET) + non-/v1/ GET passthrough unjudged`——白名单逐径＋一条非 /v1/ 透传不判证（假上游计数）。
- `INTK-0081 gate untouched: keyless 401 never occupies a gate slot (gate events count 0)`——限 gate_on 态打无 key 请求＝gate 事件零＋槽位不占。
- 静态锁 `INTK-0081 static: compare_digest present, no == on key path, _AUTH_401_BODY/_AUTH_ALLOW verbatim, GATEWAY_VERSION rev17o, template auth_key_files list`。
- 既有 53 枚逐名保持（marker key 带 key 面天然通过；无 key 打白名单面天然放行——若撞红按②-2 回报主理）。
- flag/键文件注入＝harness cfg（:772 dict→tmp `config.json`→`--config` 子进程直传，当轮现读）追加 `auth_key_files`→tmp 键文件（含既有 marker key 11 枚闭集＝见②-2 适配方案），不触本机 config.json。

**S-4 config.template.json**：追加 `"auth_key_files": ["C:/Work/LLM/Basalt/team-keys.txt", "C:/Work/LLM/Basalt/api-key.txt"]`（缺省即 Basalt 面两路径＝在岗实况；键注释归 comment 键沿例；BOM/编码守卫沿现跑）。

**S-5 CHANGELOG.md（保持 BOM）＋MANIFEST.md 登记**：rev17o 节＝一句话摘要：网关补装 /v1/* 鉴权闸（INTK-0081 审计坐实＝引擎放开 key 后全链路零鉴权、0.0.0.0:8080 局域网免 key 可用）——双 header 提 key＋team-keys/api-key 两文件并集 mtime 热读＋hmac.compare_digest＋401 字节对齐引擎形态＋白名单闭集＋fail-closed＋鉴权失败入账本；无开关直接生效；NAS 带 key 实证（三日台账 11502 行全带 fp）＝生效不断供；重启在岗 8080＝主理候窗。

### ③ 验收标准（全机械可判）

> 母本仓根跑，基线＝ANCHOR `931aaed`；回执逐条附命令原文与读数。禁 git 写操作（验收全程只读 diff）。

1. **闭集核验**：`git diff --name-only 931aaed | grep -vE '^(gateway/collector_proxy\.py|tests/selftest_proxy\.py|config\.template\.json|CHANGELOG\.md|MANIFEST\.md|\.collab/tickets/OPS-1208-GWKEYAUTH\.md)$' | wc -l` ＝ **0**。
2. **Basalt 面零写**：验收面＝`git diff` 无 Basalt 路径＋回执申明施工期对 `C:\Work\LLM\Basalt\**` 零写操作（只读面纪律）。
3. **主套全绿＋新锁**：`python tests/selftest_proxy.py` 退出码 **0**，末行两数相等且 **≥61**（53 基线＋≥8 新锁；八枚新断言名逐名 PASS＝S-3 名单）；既有 53 枚逐名 PASS 零回归。
4. **静态锁**：`grep -c 'compare_digest' gateway/collector_proxy.py` ≥**1**；鉴权函数组内键值比较 `==` 反锁＝`grep -nE 'raw *==|key *==|k *==' gateway/collector_proxy.py`＝**0**；`_AUTH_401_BODY` verbatim 行 `grep -cF`＝**1**；`_AUTH_ALLOW` 闭集枚举行 `grep -cF '/v1/capabilities", "/gateway/status'`＝**1**；`grep -n 'GATEWAY_VERSION = "rev17o"' gateway/collector_proxy.py | wc -l`＝**1** 且 `rev17n` 计数＝**0**；`grep -cF '"auth_key_files"' config.template.json`＝**1**。
5. **回归对基线不恶化**：selftest_monitor **79/79**；selftest_registry **6/6**；selftest_daily_report **15/15**；selftest_gateway_status **≥15/18 且红集合仍＝{GS-2,GS-4,GS-5}**（既成红沿开端，新增红＝本票责任即 FAIL）。
6. **邻面零触碰**：`git diff 931aaed -- monitor/ reporting/ gateway/ledger_watchdog.py gateway/switch_proxy.py gateway/paths.py gateway/watchdog-launcher.py gateway/watchdog-console.bat config.json tests/selftest_monitor.py tests/selftest_gateway_status.py tests/selftest_registry.py tests/selftest_daily_report.py tests/selftest_watchdog.py | wc -l` ＝ **0**。
7. **编码守卫**：collector_proxy.py／selftest_proxy.py／config.template.json noBOM＋全 CRLF 断言式 **0**；CHANGELOG.md BOM 在场＋CRLF；MANIFEST.md noBOM＋CRLF。
8. **禁动面机检**：`git diff 931aaed -- gateway/collector_proxy.py | grep -cE '^-.*(responded|close_connection|gate\.|_send_fixed|_start_chunked|_pump|recorder\.write)'`＝**0**（节奏行零删除）；③-3 之 gate untouched 锁绿。
9. **在岗面不触**：验收全程不重启 8080；selftest 端口跑毕 LISTENING 计数＝0（port-preflight 锁自证）。
10. **非机械判据（如实申明·不入机械闸）**：换脑生效后主理以真 NAS 会话＋真键冒烟一枚（NAS 侧报错解析不改＝人类核验面）＋局域网第二机无 key 401 实测一枚＝主理程序；机械面以假上游 harness 兜前置。

### ④ 边界约束

- **票间关系**：安全缺陷修复票（INTK-0081），与 OPS-1208-GWABSORB（rev17n 已闭合）同文件不同函数面零耦合（A-4 独立性在册）；与 GWSTATUS GS 三红零交叠。
- **契约红线（硬裁沿例）**：带 key 成功/错误路径字节零改；401 报文＝引擎 0.7.1 形态 verbatim（NAS 解析不改）；闸只拦无 key/错 key＝「关闭洞」非「新增消费面」；/v1/* 之外不改行为（控制面敞口 H-1 呈裁不自扩）。
- **已知边界（如实登记）**：①非 /v1/ 控制面（/metrics 读、/unload /sleep 写、/tokenize 等）仍免 key＝H-1 呈裁，本票按工单范围不扩；②键文件全缺＝全部 /v1/* 401（fail-closed 语义＝正确行为），恢复＝运维补文件（热读免重启）；③compare_digest 逐个比对＝O(键数)，键量级 <10 无时序面意义；④`keys-arg.py` 口径按 intake 转述落解析规则（原件含敏感值未逐行读＝登记），若解析规则与实际文件形态不符（如逗号串同行）＝命中即回流件；⑤浏览器监控页不涉 /v1/*＝零影响，引擎控制台页透传不在本闸面。
- **运行面**：重启依赖＝在岗 8080 换 rev17o＝主理候窗（本票无 flag＝部署即生效）；selftest 不触在岗；Basalt 面只读纪律。
- **施工面纪律**：临时工作物只落仓根 `.scratch/OPS-1208-GWKEYAUTH/`，完工清零；单一工程师席新鲜实例（engineer-7 待命）、同席禁多实例；**键明文禁入票面/代码注释/测试固定串**（测试键用 `test-key-*` 假键）。
- **链衔接与程序**：单 pathspec add 紧邻 commit；禁 add -A／禁 amend／禁 --no-verify；message 挂票号；push 归主理。紧急票程序＝主理可压缩签字链（用户「必须马上补」），租约段签注沿例由架构签注＋B2 实例化。
- **交付与回执**：完工回执＝开端 HEAD＋写入清单（字节数＋sha256 前→后）＋③-1..9 读数＋八枚新断言逐名＋`.scratch/` 清零＋Basalt 零写申明。
- **票放行**＝主理人程序确认（紧急档）；本票 v1 起草不启施工。

## 租约段（票内·经架构签注由 B2 lease-issuer 实例化）

- path_globs：`gateway/collector_proxy.py`、`tests/**`、`config.template.json`、`CHANGELOG.md`、`MANIFEST.md`
- deny_globs：`monitor/**`、`gateway/ledger_watchdog.py`、`gateway/switch_proxy.py`、`gateway/paths.py`、`gateway/watchdog-launcher.py`、`gateway/watchdog-console.bat`、`config.json`、`reporting/**`、`data/**`、`logs/**`、`README.md`、`INSTALL.md`、`docs/**`、`.collab/drafts/**`、`.collab/decisions/**`、`tests/selftest_monitor.py`、`tests/selftest_gateway_status.py`、`tests/selftest_registry.py`、`tests/selftest_daily_report.py`、`tests/selftest_watchdog.py`、`D:\Strata-toolkit\**`
- 灰度判据（票内声明字段·decision-pack 读取）：`python tests/selftest_proxy.py` 全绿退出码 0（≥61/61）＋③-5 回归对基线不恶化＋③-6 邻面 diff＝0＋③-4 静态锁全中——测试环境判据，不依赖重启在岗服务（在岗生效＝主理候窗重启后）。
- 席位 ID／票 ID／哈希：由状态机签发，非人工填写

## 票裁已决（A-x·起草席决；推翻走回流件）

- **A-1｜校验点＝本机入口前置闸（三入口：do_POST/_pass_post/do_GET 落透传面）**：urlopen 之前短路＝401 不产生上游流量；改「转发后判」＝洞流量已到引擎＝弃。_pass_post 必须同判＝/v1/responses POST 现走该枝（rev17n 现读），漏判＝工单范围未兑现。
- **A-2｜提 key 口径复用 key_identity**：双 header＋`bearer ` 前缀大小写不敏感（:669 现读既有语义）＝校验面与账本面同一把 key＝fp 可审计对应；另起提取口径＝两身份风险（历史上 SPEED_DECODE 类不同源事故先例）。
- **A-3｜键文件缺失/空＝fail-closed（拒全部 /v1/*）**：安全闸在键面失能时不得退化为免 key 开放（洞的根形态）；断供风险已由②-0-4 实证排除（NAS 全带 key）＋恢复路径＝热读补文件免重启；运维可见性＝stdout 一行（状态变化限频）＋401 台账行计数（fp 审计面）。fail-open 枝弃＝与补闸目标自相矛盾。
- **A-4｜与 absorb_engine_contract 零耦合**：两旗标两函数面（absorb＝400 错误路径改写；auth＝入口 401）；无共享状态；行为锁互不叠合（A 面测试带真键过闸＝GWABSORB 锁五十三枚零触）。
- **A-5｜无开关直接生效**：安全闸不设关（用户⟦必须马上补⟧语义＋H-3 类「配置开洞」反模式规避）；若主理要求灰度过渡＝回流件加 flag，本票不预设。
- **A-6｜上游 401 透传面与本闸无叠合**：本闸生效后到引擎的请求全部带合法 key＝引擎 401（如引擎未来重新设 key 且键不匹配）仍走 :1350 透传＝两判定面无交叠（带 key 请求不可能在本闸 401）；既有「GET upstream 401 passes through」锁仍成立（该锁用假上游＝不经本闸键集校验？＝注意：该既有锁若无 key 打非白名单 GET 路由将被本闸先 401＝字节不同即红＝施工时按②-2 既有锁语义优先条款处置＝给既有锁补 marker key 属「既有锁适配」边界＝须逐枚归因照登主理，不得私改断言逻辑）。
- **A-7｜鉴权失败入账本一行**：error=401＋auth_reject＋fp（无 key 时 fp="none"）＋ip/route＝审计链完整（用户审计场景复现需要）；台账 JSONL 新增可选字段＝NAS 不消费面（准入自查第 1 条）。
- **A-8｜白名单代码硬钉不入 config**：可配置白名单＝配置错＝开洞＝安全面反模式；键文件路径可配（运维面），放行集不可配。
- **A-9｜GATEWAY_VERSION bump rev17o**：网关功能改动占 rev 号（沿 :89 口径）。
- **A-10｜401 报文＝模块级 verbatim bytes 常量**：字节合同不依赖 json.dumps 运行时键序/分隔符（硬裁「字节对等」口径下＝常量钉死最稳）；Content-Type 用网关既有 application/json（引擎 _json 头未字节核验＝②-0-2 归因）。

## 候裁单列（H-x·决策者/主理人拍板，本席不裁）

- **H-1｜非 /v1/ 控制面敞口是否随批补闸**：/metrics（引擎读数/显存/路径信息）、/unload /sleep（引擎控制）、/tokenize 等现仍免 key（0.0.0.0 监听面）；用户工单范围＝/v1/*＝本票照范围施工；扩面＝改行为面须拍板（另票或修票）。
- **H-2｜既有锁适配边界（A-6 注）**：主案＝harness cfg（:772）注入 `auth_key_files` tmp 键文件（含既有 marker/字面键 11 枚闭集，②-2 当轮 grep 实证）＝既有 53 锁零改动天然过闸——此注入属测试 harness 面非断言面，本票视为施工必做而非适配裁量。残余问题＝若个别既有锁**语义上要求无 key** 打 /v1/*（如上游 401 透传类以无 key 请求构造），补 key 是否属允许适配＝主理预裁；本票默认＝允许补 key（不改断言逻辑）＋逐枚归因照登，若主理判否＝该锁红属既成语义冲突，归主理处置。

## 临时口径登记行＝不适用

三问可答字段＝豁免直送·仅在场性（入口鉴权闸＝安全机制非状态机机制，无新状态）；三域归属＝仓机制层（网关 HTTP 入口）；威胁实例背书＝**有**＝用户实测「网关免 key chat 返回 200」（intake 在册）＝本票为威胁关闭票；产品闸状态＝安全审计类输入，产品闸不适用＝用户工单五条即验收样张；止痛归因声明＝不适用（无损耗口径命名）；回执收口并笔申明＝不适用（起草席无放行登记字段）；产品符合性确认＝机械判据③-1..9＋主理真机冒烟③-10 两段在岗；投递前对账槽行＝不适用（本票工件不引用 claim 登记表实例件——②-0 全部为源码/台账/配置文件直读读数，就地登记证据级）。

## 可施工性判定（架构席自评）

- 挂点实读在册：三入口锚（do_POST :1068/_pass_post :997/do_GET :1279 全部当轮现读）；白名单闭集＝本地路由枚举（monitor_ext.answer :632 现读七径＋do_GET 两枚本地应答）；提 key 口径复用源（key_identity :669 verbatim）；mtime 热读先例（_gate_params :1491 注释在册）；imports 缺 hmac 实证；tests 挂点＝tmp cfg 注入面（:705 先例）＋假上游 `_fixed`（:122）＋台账读回面在场。
- 判别力自评：③-1/②-1/③-2 对越领地/写 Basalt 判红；③-3 八枚行为锁对「无闸/字节走样/单 header 偏废/装载不热读/fail-open/白名单破口/占闸槽」逐一对红；③-4 对「== 比较/白名单入 config/版本未钉/常量走样」判红；③-8 对节奏行被删判红。
- 未实跑面（留施工/QA/主理）：真 NAS 会话＋局域网第二机实测＝③-10 人类核验；既有锁适配枚数＝施工期现撞现登（H-2 预裁）。判定＝**可施工**，无阻塞点。

—— 架构席 · OPS-1208-GWKEYAUTH v1 · 开端 HEAD 实测 `931aaed`（git -C C:\Work\Projects\token-ledger-proxy rev-parse --short HEAD）· 台账/源码/键文件结构取证居当轮现读（键明文不入票）· 起草实核居本仓 .collab/ · 2026-12-08
