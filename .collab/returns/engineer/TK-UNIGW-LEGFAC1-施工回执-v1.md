# TK-UNIGW-LEGFAC-20261215-1 施工回执 v1（完成型·回流件模板形制）

- 席位＝工程席（fresh 实例）· 2026-12-15 · 票＝TK-UNIGW-LEGFAC-20261215-1（Status=active·ANCHOR `e41ae31`）
- 载荷＝裁定二唯一码改臂（R-2 502 兜底臂分形制）＋tests 新行为钉册＋parity PINNED 随修滚＝§一-6 R-1 零码零触
- 租约＝笔一 `gateway/plugins/comfy_split/comfy_gateway.py`＋`tests/**`（e5ba12db）／笔二 `.collab/returns/engineer/`（cd65f5e5）＝本回执与全部写入零越界（git status 直证＝改动三枚文件全居租约路径集）
- 插件腿仓 `C:\Work\Projects\comfy-split-gateway`＝零写（只读冻结沿票 §四-2）

## 一、改动逐处（行号＝改后面值·改前值具名）

### 1. `gateway/plugins/comfy_split/comfy_gateway.py`（改前 blob `9506cf0a8b996a23cfb3dd7f3ff8f18b1f97b848`／5488 行 → 改后 `8a92c134ea7817c7456cfc3460885836af6330d0`／5514 行）

**处①＝:5382-5387 注释对位（裁定二-5）**＝handle_request 头注「任何异常＝502 具名 fixed（对位 _door_forward 502 语义＝永不 raise＝default-deny 不放宽）」改为「异常面永不 raise＝两形制分折…HTTPException…折自身 status 具名 code（闭集两值 route_not_registered／http_error_<status>），其余异常＝502 具名 runtime_handler_failed fixed（对位 _door_forward 502 语义＝default-deny 不放宽）」＝注释与行为对位＝代码纯度纪律。

**处②＝:5403-5423 新增 `except web.HTTPException as he:` 臂（前置于现 `except Exception as exc:` 之前＝裁定二-1 落点选 handle_request 异常链位＝非 _runtime_fixed_async 外围＝中间件层零改＝auth 401 腿零扰动）**：

```python
    except web.HTTPException as he:
        # R-2 分形制（TK-UNIGW-LEGFAC-20261215-1 裁定二）＝route-miss 系
        # HTTPNotFound／405 族＝aiohttp 本征返回（runner.setup 后 middlewares
        # 在岗＝auth 401 腿已在其位干净应答＝能穿到本臂的 HTTPException 必是
        # 路由面错误）。HTTPException 本身是 Response＝折自身 status 具名
        # fixed＝契约外路径不再被 502 兜底臂吞＝可诊断性沿 default-deny 律。
        # 具名 code 闭集两值＝route_not_registered（404）／http_error_<status>
        # （其余 HTTPException 按 exc.status 透传归因）；三段体沿 _key_denial
        # 同款形制。print 行与 502 臂同规格（控制台可见面沿 WINCONSOLE 现状）。
        code = ("route_not_registered" if he.status == 404
                else "http_error_%d" % he.status)
        print("[facade] runtime route error: %s %s"
              % (code, str(he)[:200]), flush=True)
        return {"kind": "fixed", "status": int(he.status), "headers": {},
                "body": json.dumps(
                    {"error": {"message": "route not registered"
                                     if he.status == 404
                                     else "http error %d" % he.status,
                               "type": "route_error",
                               "code": code}
                     }).encode()}
```

落形自决项具名（票面「落形由工程席定」两处）＝①code 两值闭集＝404→`route_not_registered`／其余 HTTPException→`http_error_<status>`（如 405→`http_error_405`）；②三段体 type 统一 `route_error`（message 分形制＝404＝"route not registered" 面值沿裁定二-2 白纸／其余＝"http error <status>"）＝405 族属路由面错误不属 runtime_error＝归因语义对位。

**处③＝:5424-5432 原 502 臂零退让（裁定二-3）**＝`except Exception as exc:` 起整臂逐字零触（diff 直证＝该臂零改动行）＝runtime_handler_failed 具名＋具名 print 行＋永不 raise 全保持。

**零触面**＝`h_view`／`h_history`／door 族（:4391-4408）／路由册（:5032-5060 零新增）／中间件层／`_runtime_fixed_async` 本体＝全部零触（裁定二-6 零扩面白纸）。

### 2. `tests/selftest_comfy_split_parity.py`（PINNED 随修滚·:83）

`"comfy_gateway.py": ("9506cf0a…", "M-E")` → `("8a92c134ea7817c7456cfc3460885836af6330d0", "M-E")`＋随修注五行（LEGFAC 载荷具名＝沿 OBSFIX/CONSUME/HANDLER-S2 随修先例口径＝合法改码非弱化＝插件仓 HEAD bb64df4 转递源 fc033632 只读冻结零触）。

新钉值现算双态恒等＝raw git-blob＝`8a92c134ea7817c7456cfc3460885836af6330d0`＝CRLF→LF 归一态同值（`git hash-object` 与 parity 册 `git_blob_sha1` 两式对表恒等直证）。

### 3. `tests/selftest_facade_route_arm.py`（新行为钉册·落册名工程席定＝G-3 授权）

in-process 免真机形制（沿 selftest_consume_legs/selftest_llm_probe 先例＝start_runtime 装载面拉起＝runner.setup 后 middlewares 在岗＝生产形制同源＋GATEWAY_WORK/GATEWAY_PROFILE/COMFY_ROOT 指系统 temp＝零仓内落盘沿 SCRATCH 纪律）。格子：
- F-0 静态臂形制钉＝`except web.HTTPException` 在 `except Exception` 之前＋502 臂字面值在场（分形制非替换）；
- F-1 route-miss→404 具名＝带 key `GET /view/cec5798e…` → fixed 404＋三段体 `route_not_registered`＋响应体零 `runtime_handler_failed` 字样（G-2 ①进程内等价臂）；
- F-2 真异常→502 具名（G-3 回归钉＝mock `_runtime_fixed_async` 抛 RuntimeError）→仍 fixed 502＋`runtime_handler_failed`＋永不 raise；
- F-3 405 族→405 具名 `http_error_405`（带 key POST /history＝闭集第二值 exc.status 透传）；
- F-4 auth 401 腿零扰动＝不带 key route-miss 径 → 401 `key_unset`（G-2 ③进程内等价＝闸先于路由＝401 不进 HTTPException 臂）；
- F-5 两臂 print 行同规格直证（stdout 具名行捕获＝WINCONSOLE 停写现状下进程内直证面）。

现跑对读注＝本册中间件在岗态现读直证：401 无 key＝RETURN（auth 干净应答）／route-miss＝RAISE HTTPNotFound（穿透中间件链达兜底臂）／405＝RAISE HTTPMethodNotAllowed——三态两谱系（aiohttp 3.8.5 anaconda／3.13.3 GPY）语义恒等＝开票轮 §一-2 现跑直证同款复现。

## 二、tests 结果粘贴（基座口径＝anaconda `C:\ProgramData\anaconda3\python.exe`）

| 册 | 结果 | 口径 |
|---|---|---|
| `selftest_facade_route_arm.py`（新册） | **12 passed 0 failed** exit 0 | anaconda（aiohttp 3.8.5）**＋** GPY（aiohttp 3.13.3）双跑双绿 |
| `selftest_comfy_split_parity.py`（随修滚后） | **51 passed 0 failed** exit 0 | anaconda 跑·P3 子进程腿＝GPY |
| `selftest_proxy.py` | **94/94 PASS** exit 0（重跑值） | 首跑 88/94＝六枚 `gate:` 时序红（fifo order／queue_wait_ms／gate-events 两枚／queued visible／3rd stream）＝**重跑全绿**＝环境时序族非回归（改动面零触 collector_proxy＝git diff 直证）；如实登记首跑读数 |
| `selftest_gate_registry.py` | 8 green 0 red exit 0 | 邻册零波及 |
| `selftest_plugin_registry.py` | 53 passed 0 failed exit 0 | 邻册零波及 |
| `selftest_consume_legs.py` | 12 green 0 red exit 0 | 邻册零波及（C7 import 白名单三枚钉恒零＝新臂零新增 import 直证） |
| `selftest_watchdog.py` | 67 passed **3 failed** exit 1 | 三枚红＝down port relaunch／wake flag 8.17s／ledger fake survived＝**ANCHOR 基线副本同机同窗对拍直证同三枚红**（`git worktree add .scratch/anchor-baseline e41ae31` 现跑＝67/3 同名单同值 wake 8.16s）＝环境时序非回归（票面点名口径在册）；对拍后 worktree 已清（`git worktree remove --force`＋`git worktree list` 直证归一） |

wake flag 红值 8.17s/8.16s 与 ANCHOR 基线窗 1.64~1.67s 同族（阈值型时序红＝本窗机况放大读数＝两态同名单＝非新红）。

## 三、G 格在场性对位（本席合码面＝QA 验收窗射程零触）

- G-1/G-2（现网对读三笔）＝归 QA fresh 窗在换代/滚码窗后跑＝**8080 进程本席零触**（三段序律在册＝未触看护＝无需回报候裁事件）；
- G-3＝新行为钉＋502 臂回归邻面＝本回执 §二 在册（404 具名／502 具名／邻册全绿＝G-3 钉面已落 tests）；
- G-4＝滚码窗约束＝本席未触进程＝不适用。

## 四、偏差与如实登记

1. 偏差一（勘误级）＝票面 §二-2 message 面值裁「route not registered／type route_error／code route_not_registered」＝404 臂逐字照落；405 族三要素系票面留白（「落形由工程席定」）＝本席落形＝message "http error 405"＋type "route_error"＋code "http_error_405"（具名 code 必在场律满足）；
2. 偏差二（登记级）＝selftest_proxy 首跑六枚 gate: 时序红重跑全绿＝环境时序族（改动面与 collector_proxy 零交集）；selftest_watchdog 三枚红＝ANCHOR 对拍同红直证；两案均无新红；
3. claim 登记表引用申报＝本回执零引用 claim 登记表（主张出处＝仓内现码现读＋现跑 tests＋票面白纸）＝投递前对账槽行不适用＝如实申报；
4. .scratch 夹具＝对拍 worktree 用后即清＝gitignored 零入册。

（完工回传＝完成型·hash 链＝commit 报文 [TK-UNIGW-LEGFAC-20261215-1] trailer＝回执内 hash 以 git log 为准＝本笔合入后现 hash 经主理回报）
