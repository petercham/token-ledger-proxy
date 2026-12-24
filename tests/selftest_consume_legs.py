#!/usr/bin/env python3
"""TK-UNIGW-CONSUME-20261214-1 守卫册：申报消费腿接线（C1–C8·exit≠0 即红）.

判据真源＝票 §②S-2 C1-C8＋§③ G1；三裁落值在册＝G-C1 甲（接线段全落
plugin_bootstrap 扩段＝零新写枚）／G-C2 甲-1（仅门接线＋节拍启动＋target＝
内核 config upstream 面值＝relay 等价）／G-C3 甲（fail-soft＋申报缺位/校验红/
装载失败＝零门注册不起拍＝现势对等＋热更不重接线白纸）。

免真机 in-process 形制（沿 selftest_gate_registry/selftest_llm_probe 先例＝
loopback listen 探活夹具＋一次性夹具 config＝跑毕关停自清）。
临时件＝仓根 .scratch/TK-UNIGW-CONSUME-20261214-1/guard/（沿 SCRATCH 制）。

C1 接线正格钉＝合成有效集（plugin_id＋business_gate 九前缀形制夹具）→接线→
   _DOORS 注册目对形＝门键 plugin_id 直用钉＋route_prefixes 申报面值直传零筛补
   钉＋target＝config upstream 面值钉＋数值槽＝register_gate 缺省值面钉；
C2 校验红臂＝engine≠model 漂移申报→装载器 drop→接线腿零注册（K-6 链路贯穿）；
C3 缺省零注册钉＝键缺位/空列表/装载失败/target 缺位四臂＝问讯腿恒缺位＋不起拍
   ＝零线程在岗＝现势对等（G4 组互锁）；
C4 幂等臂＝二次接线＝重指定路一行归因＝注册目不倍增＋节拍线程不重起（计数＝1）；
C5 节拍在岗钉＝夹具 target 起 loopback listen→接线起拍（单 daemon 线程 door_patrol
   环）→门开态可达→door_hit 前缀命中；撤 listen→下一拍门闭＋门亡账亡（GATE T
   系滚用）；零申报零线程钉在 C3；
C6 fail-soft 独立臂＝装载面/注册面抛异常→吞一行归因→零注册→现路径不变＝
   永不 raise；
C7 词表纯度＋import 纯度 AST 钉＝接线腿件非 docstring 字符串常量零路径前缀
   字面量零引擎词表零 backend_plugins 键名＋import 根 ⊆ stdlib ∪ 内核三件＋
   零动态装载字样＋禁预埋值面钉（零 register_leg/clear_legs 调用位）；
C8 零回改钉＝GATE/REG/HOOK/OBS/collector_proxy 五件 blob＋行数恒等对钉
   （票面起笔现钉值＝import 只读直证）。

rev-CTKEYS 加格（TK-UNIGW-CTKEYS-20261214-1 S-5＝票 §③＋契约 §七 W1-W4）＝
接线腿 target 派生三级链格＝W1 两键在场→target==gate_serve／W2 仅 gate_target
→target==gate_target／W3 两键俱缺→target==upstream 逐字节恒等（现网对等硬钉＝
C1 夹具零两键保持＝两键臂与零键臂并存不红）／W4 两键坏形→装载器 drop→接线腿
零注册（K-6 链路贯穿＝接线腿零二次防御直证）。夹具 URL 走 ephemeral free_port
或 scheme-only 无解析面零写死端口（沿 CONSUME 先例＝G5 口径）。

exit≠0 即红。
"""
import ast
import io
import json
import os
import shutil
import socket
import subprocess
import sys
import threading
import time
from contextlib import redirect_stdout

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "gateway"))
# Bash sessions carry HTTP_PROXY, which answers 127.0.0.1 urllib calls with a
# fake 502. The production process never has it; strip it for this run too
# (selftest_proxy harness precedent :1061-1064).
for _pk in ("HTTP_PROXY", "HTTPS_PROXY", "ALL_PROXY",
            "http_proxy", "https_proxy", "all_proxy"):
    os.environ.pop(_pk, None)
os.environ["NO_PROXY"] = "127.0.0.1,localhost"
import collector_proxy as cp          # noqa: E402  (import-safe: main() guarded·问讯腿对读面)
import gate_registry as gr            # noqa: E402
import plugin_bootstrap as pb         # noqa: E402
import plugin_registry as pr          # noqa: E402

BOOT_FILE = os.path.join(ROOT, "gateway", "plugin_bootstrap.py")
SCRATCH = os.path.join(ROOT, ".scratch", "TK-UNIGW-CONSUME-20261214-1", "guard")
RESULTS = []

# C8 零回改钉＝票面起笔现钉 blob／行数（施工窗现读＝与票面引用真源段同值）
# OBSFIX 随修钉（TK-UNIGW-OBSFIX-20261214-1 随修枚）＝observability_container
# 钉随该票载荷滚更（8c88699＝归因去重合法改码）＝零回改承诺对象＝改前基线
# a7a86fda/110＝载荷后现值合法滚更非弱化（blob＋行数恒等校验本体零触＝
# 形制沿 CONSUME T4 随修注口径）；其余四枚钉零触。
ZERO_TOUCH = (
    # B-UNIGW-8188-HANDLER-20261215 S-1 随修钉（门实体 kind 判别键＝handler 门
    # alive 探针腿＝本票合法改码＝gate_registry/collector_proxy 两钉随本票载荷
    # 滚更＝载荷后现值现算＝形制沿 CONSUME T4 随修注/OBSFIX/NEEDLE/CTKEYS 同款
    # ＝合法改码非弱化＝零回改承诺对象＝blob＋行数恒等校验本体零触＝其余三枚
    # 钉零触＝禁动面 plugin_registry/hook_registry/observability_container 照钉恒等）
    # GATEACCT 再随修（TK-UNIGW-GATEACCT-20261215-1 rev-2② 甲案＝register_gate
    # 在册 dict insert-only 插 gate_key 身份载体键＝本票合法改码＝载荷后现值
    # 现算滚更＝同上形制＝door_roster 逐键构造零触＝只读面零破坏）
    ("gateway/gate_registry.py", "30de95b1fa36df343f436e8b01d4e7d45e3641fe", 651),
    # CTKEYS 随修钉（TK-UNIGW-CTKEYS-20261214-1 S-1 载荷＝本票合法改码＝契约
    # v1 三处一体之校验器处＝rev-CTKEYS 四键闭集＋两可选键形状闸＋伴随律）＝
    # plugin_registry 钉随本票载荷滚更（载荷后现值现算＝形制沿 CONSUME T4
    # 随修注/OBSFIX/NEEDLE 同款＝合法改码非弱化＝零回改承诺对象＝blob＋行数
    # 恒等校验本体零触＝其余四枚钉零触＝禁动面 gate_registry 照钉恒等）
    # B-UNIGW-8188-HANDLER-20261215 S-2 再随修（契约 v2 三处一体之校验器处＝
    # gate_kind 两值闭集闸＋handler 携 serve 伴随律滚＋CONTRACT_FACE 三钉第二钉＝
    # 本票合法改码＝载荷后现值现算滚更＝形制沿 CTKEYS/S-1 随修注同款＝合法改码
    # 非弱化＝零回改承诺对象＝blob＋行数恒等校验本体零触）
    # rev-OBSFACE 再随修（TK-UNIGW-OBSFACE-20261215-1 S-3＝契约 v2→v3 三处一体
    # 之校验器处＝observability 段扩可选键 source_face 形状闸＋CONTRACT_FACE
    # 三钉第二钉滚 v3＝本票合法改码＝载荷后现值现算滚更＝同上形制）
    # ＝ TK-MON-PLUGSEM-20261222-1 再随修（插件卡「语义误读」直修＝observability
    # 段扩两枚可选展示元数据键 value_key／value_unit 形状闸＋value_key 伴随律
    # （无 source_face＝孤立承载键＝drop）＝本票合法改码＝载荷后现值现算滚更
    # （19be48b4/281→9c871ee3/293）＝同上形制＝合法改码非弱化）
    ("gateway/plugin_registry.py", "9c871ee3fbf1efbe8eb5933e7572e64b00ee0243", 293),
    ("gateway/hook_registry.py", "d66a46bd59729eb19dfccecf73358d7798c83cc2", 111),
    # OBSFIX 随修＋rev-OBSFACE 再随修（TK-UNIGW-OBSFACE-20261215-1 S-1 载荷＝
    # COMPONENTS 扩 fetch-frame 通用组件＋SECTION_META_KEYS 滚 source_face＝
    # 本票合法改码＝载荷后现值现算滚更＝形制沿 OBSFIX/NEEDLE 同款＝合法改码
    # 非弱化＝零回改承诺对象＝blob＋行数恒等校验本体零触）
    # ＝ TK-MON-PLUGSEM-20261222-1 再随修（SECTION_META_KEYS 再滚两枚 fetch-frame
    # 主数值位声明指针键 value_key／value_unit＝与前端 PLUGIN_META 同势＝容器
    # 零解释只透传＝本票合法改码＝载荷后现值现算滚更（8ba3e4b2/138→96e5d12c/142）
    # ＝同上形制＝合法改码非弱化）
    ("gateway/observability_container.py", "96e5d12c36cb6344ddfd68228de0416b92b5ed30", 142),
    # OPS-1214-NEEDLE 随修钉（S-1 换码后现跑现算）＝proxy 钉随本票 rev17y->rev17z 滚更（門反向型/消费腿/OBSFIX 三载荷入针后现值合法滚更非弱化＝零回改承诺对象＝DEC-HOST 落裁 b 授权随修枚）
    # ＝ B-UNIGW-8188-HANDLER-20261215 S-1 再随修（handler 门分发腿＋ws 桥接
    # 机构面＋两命中位 kind 分派＝本票合法改码＝现值现算滚更＝同上形制）
    # ＝ GATEACCT 再随修（TK-UNIGW-GATEACCT-20261215-1＝_gate_account 单点
    # 记账包装＋send_response 覆写两约束＋两门分流支收口改线＝kind 行制入
    # requests 册＝本票合法改码＝载荷后现值现算滚更＝同上形制）
    # rev-TERMDOM 再随修（TK-UNIGW-TERMDOM-20261215-1 裁定四＝内核
    # _gateway_status_payload generated_at 换 int(time.time()) epoch 秒一臂
    # （插件面先例并轨＝免疫 stdlib era 补丁污染显示层＝OPS-1216 根因另案）
    # ＝本票合法改码＝票 §四-5 写面闭集白纸列该件仅此一臂＝载荷后现值现算
    # 滚更＝同上形制＝合法改码非弱化＝其余四枚钉零触）
    # ＝ TK-OPS-QRYLEDGER-20261219-1 再随修（查询族路由记账降档＝打标过滤案＝
    # _gate_account 收口载荷字典单点条件加键 qf:1＋模块级名册具名冻结集
    # _QRY_ROSTER_EXACT/_QRY_ROSTER_PREFIX＋_qry_roster_hit 谓词三腿＝本票
    # 合法改码＝票 §租约段写域闭集枚＝载荷后现值现算滚更＝同上形制沿
    # GATEACCT/TERMDOM 随修注同款＝合法改码非弱化＝零回改承诺对象＝blob＋
    # 行数恒等校验本体零触＝其余四枚钉零触）
    # ＝ TK-OPS-GWENGP-20261220-1 再随修（/gateway/status ports[0] 行补
    # engine_port 对表键＝_gateway_status_payload 行构造前 rpartition 派生腿
    # 加键条件写入＋语义注释＝本票合法改码＝票 §租约写域 gateway/** 枚＝
    # 载荷后现值现算滚更（500930b7/3050）＝同上形制沿 QRYLEDGER/GATEACCT
    # 随修注同款＝合法改码非弱化＝零回改承诺对象＝blob＋行数恒等校验本体
    # 零触＝其余四枚钉零触）
    # ＝ TK-UNIGW-GWFACADE-20261220-1 再随修（票 §二-1 白纸点名写面＝
    # _gateway_status_payload v1 换代（domains[] envelope＝顶层 domain/ports[]
    # 退场）＋聚合腿六函数插入（_agg_plugin_gates/_agg_sections/_agg_plugin_
    # ledger/_agg_credentials/_agg_call_handler/_aggregate_plugin_domains）＋
    # gpu 自报腿三件（_ENGINE_GPU_TTL_S/_engine_gpu_cache/_ENGINE_METRICS_BODY
    # ＋_engine_gpu_from_body/_engine_gpu_snapshot＝_engine_fetch insert-only
    # 停留）＋key 闸两闭集（_AUTH_ALLOW 删一枚/_PROBE_ALLOW_ROUTES 增一枚）＋
    # do_GET 门面臂闸前→闸后迁移＝本票合法改码＝载荷后现值现算滚更
    # （500930b7/3050→2a6b55e5/3375）＝同上形制沿 GWENGP/QRYLEDGER/GATEACCT
    # 随修注同款＝合法改码非弱化＝零回改承诺对象＝blob＋行数恒等校验本体
    # 零触＝其余四枚钉零触＝gate_registry 照钉恒等（门表活面只读消费零改））
    # ＝ TK-DEF-BRIDGECID-20261220-1 再随修（票 §②-刀二 白纸点名写面＝
    # 内核门 101 响应补 Connection: Upgrade 一行＝RFC6455 §4.1 手响应闭集
    # 三头补全＝aiohttp 族严格客户端可接 /comfy/ws＝本票合法改码＝载荷后
    # 现值现算滚更（2a6b55e5/3375→37d9dc50/3376）＝同上形制沿 GWENGP/
    # QRYLEDGER/GATEACCT 随修注同款＝合法改码非弱化＝零回改承诺对象＝blob＋
    # 行数恒等校验本体零触＝其余四枚钉零触＝gate_registry 照钉恒等）
    # ＝ TK-MAINT-KEYGATE-20261222-1 再随修（票 §②-2 白纸点名写面＝聚合腿
    # 凭证退役：_agg_plugin_ledger/_agg_credentials 两函数整删＋
    # _aggregate_plugin_domains 删 cred 取数腿＋headers dict(cred) 改 {}＝
    # 内核闸族 _auth_ok/key_identity/_AUTH_ALLOW/_PROBE_ALLOW_ROUTES 与
    # _gate_dispatch/_gate_account 零触＝本票合法改码＝载荷后现值现算滚更
    # （37d9dc50/3376→adc0e244/3317）＝同上形制沿 GWFACADE/BRIDGECID
    # 随修注同款＝合法改码非弱化＝零回改承诺对象＝blob＋行数恒等校验本体
    # 零触＝其余四枚钉零触＝gate_registry 照钉恒等）
    # ＝ rev-ATTRIBUTION-IP 再随修（2026-12-23 归因规范 §2 补目＝
    # _gate_dispatch 构造 req 增 client_ip 透传键（与记账行 ip 同源
    # client_ip()）＝handler 消费 req 新增键零行为差＝本处置合法改码＝
    # 载荷后现值现算滚更（adc0e244/3317→9f6ce238/3343）＝同上形制沿
    # KEYGATE 随修注同款＝合法改码非弱化＝零回改承诺对象＝blob＋行数
    # 恒等校验本体零触＝其余四枚钉零触）
    # ＝ TK-MAINT-AGGLEG-LOCALFACE-20261223-1 再随修（聚合腿两刀＝
    # _aggregate_plugin_domains 增 client_ip_val 透传键（缺位 "-" 禁猜）
    # ＋节循环先查 _monitor_ext.answer 本地直答（命中 fixed/200 喂既有
    # 校验链、未命中走 handler 零触、异常 payload_invalid fail-soft）
    # ＋_gateway_status_payload 调用点 try 兜底取 client_ip(handler)
    # （缺属性直调夹具 "-" 禁猜＝payload 面永不因透传键崩面）＝本票
    # 合法改码＝载荷后现值现算滚更（9f6ce238/3343→3c08ee7b/3377）＝同上
    # 形制沿 ATTRIBUTION-IP 随修注同款＝合法改码非弱化＝零回改承诺对象＝
    # blob＋行数恒等校验本体零触＝其余四枚钉零触）
    # ＝ TK-MAINT-COMFY-GATEWAY-RENAME-20261224-1 再随修（collector_proxy
    # 两处注释字面 comfy_gateway→split_gateway＋:2721/:2814 行号锚漂移删行号
    # 保留语义＝行为零动＝本票合法改码＝载荷后现值现算滚更（3c08ee7b/3377→
    # f1b7b5b0/3377）＝同上形制沿 AGGLEG 随修注同款＝合法改码非弱化＝零回改
    # 承诺对象＝blob＋行数恒等校验本体零触＝其余四枚钉零触）
    ("gateway/collector_proxy.py", "f1b7b5b09efc574d5f38b6080a523f70621f1dd4", 3377),
)

NINE = ["/prompt", "/history", "/queue", "/view", "/object_info",
        "/system_stats", "/free", "/interrupt", "/ws"]   # 夹具申报面值（九前缀形制＝票面现势申报同值）


def rec(name, ok, detail=""):
    RESULTS.append((name, bool(ok), detail))
    print(("PASS  " if ok else "FAIL  ") + name + ("" if ok else "  :: " + detail))


def _decl(pid="comfy-split-facade", prefixes=None, engine="comfyui", entries=None,
          gate_extra=None):
    """合成有效申报（契约 §一 最小集形状＝过 validate 闸正格形制）.

    rev-CTKEYS 加臂＝gate_extra＝business_gate 段可选两键夹具（gate_target/
    gate_serve＝面值由调用方具名＝夹具零写死端口沿 ephemeral 制）。
    """
    bg = {"route_prefixes": list(NINE if prefixes is None else prefixes)}
    if gate_extra is not None:
        bg.update(gate_extra)
    return {
        "plugin_id": pid,
        "contract": "backend-plugin/v0",
        "domain": "mmd",
        "engine": engine,
        "business_gate": bg,
        "observability": [],
        "metering": {"row_schema_id": "mmd-comfyui-task-metering/v0"},
        "guard_entries": [] if entries is None else entries,
        "env_profile_deps": [],
    }


def _cfg(name, plugins, upstream):
    """一次性夹具 config（运行树 config.json 零触＝scratch 具名件）."""
    path = os.path.join(SCRATCH, name)
    body = {"upstream": upstream}
    if plugins is not None:
        body["backend_plugins"] = plugins
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(body, fh, ensure_ascii=False)
    return path


def _listen():
    """一次性 loopback listen 夹具（探活活臂＝accept 泵排空 backlog）＝(srv, port)."""
    srv = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    srv.bind(("127.0.0.1", 0))
    srv.listen(16)

    def _pump():
        while True:
            try:
                c, _ = srv.accept()
                c.close()
            except OSError:
                return
    threading.Thread(target=_pump, daemon=True).start()
    return srv, srv.getsockname()[1]


def _patrol_threads():
    return [t for t in threading.enumerate() if t.name == pb.PATROL_THREAD_NAME]


def _reset_registry_state():
    """测试复位腿＝装载器缓存面（_DECL_CACHE/_LAST_GOOD/_LAST_BAD_MARK）＋
    门容器全清＋对账跳变标记拔面（rev-HOTWIRE）；节拍线程为 daemon 常驻＝
    以门容器清空＋线程计数判读隔离."""
    pr._DECL_CACHE = None
    pr._LAST_GOOD = None
    pr._LAST_BAD_MARK = None
    pb._WIRING_CONFIG_PATH = None
    pb._WIRING_MARK = None
    gr.clear_gates()


# ---------------------------------------------------------------- C3 缺省零注册
def c3():
    """缺省四臂＝键缺位/空列表/装载失败/target 缺位＝零门注册＋问讯恒缺位.

    本格先跑＝节拍线程尚未在岗＝「未挂载零线程」直证窗口（C5 起拍后不可复现）。
    rev-HOTWIRE 随滚注＝G-C3 甲旧「零申报不起拍」钉滚为「零申报零门零命中＋
    对账拍常驻」＝节拍线程随装载腿挂载常驻起拍（热增载体＝合法改码随修沿
    OBSFIX/CTKEYS 形制＝问讯腿恒缺位/门表面空＝现势对等语义不变）。
    """
    fails = []
    _reset_registry_state()
    if pb.patrol_thread() is not None or _patrol_threads():
        fails.append("C3 pre-state: patrol thread already on")
    # 臂一＝backend_plugins 键缺位
    p1 = _cfg("c3-absent.json", None, "http://127.0.0.1:1")
    # 臂二＝键空列表
    p2 = _cfg("c3-empty.json", [], "http://127.0.0.1:1")
    # 臂三＝装载失败（JSON 坏＝last-good 复位后＝有效集空）
    p3 = os.path.join(SCRATCH, "c3-broken.json")
    with open(p3, "w", encoding="utf-8") as fh:
        fh.write("{ this is not json")
    # 臂四＝target 缺位（config 无 upstream 键＝申报在岗亦零注册）
    p4 = _cfg("c3-notarget.json", [_decl()], None)
    for tag, path in (("absent", p1), ("empty", p2), ("broken", p3), ("notarget", p4)):
        buf = io.StringIO()
        with redirect_stdout(buf):
            n = pb.bootstrap_gates(path)
        if n != 0:
            fails.append("C3 %s arm registered %d gate(s)" % (tag, n))
        if gr._DOORS:
            fails.append("C3 %s arm: gate face not empty: %r" % (tag, list(gr._DOORS)))
    # 问讯腿恒缺位＝现势对等（GATE T6 滚用）
    for path_face in NINE + ["/v1/chat/completions", "/"]:
        if gr.door_hit(path_face) is not None or cp._gate_query(path_face) is not None:
            fails.append("C3 query leg hit on %r with empty registry" % path_face)
    # rev-HOTWIRE＝对账拍常驻＝线程恰一枚在岗（幂等＝四臂重复挂载不重起）
    if len(_patrol_threads()) != 1:
        fails.append("C3 hotwire: patrol thread count %d (want exactly 1)"
                     % len(_patrol_threads()))
    return fails


# ---------------------------------------------------------------- C1 接线正格
def c1():
    fails = []
    _reset_registry_state()
    srv, port = _listen()
    try:
        target = "http://127.0.0.1:%d" % port
        path = _cfg("c1-valid.json", [_decl()], target)
        buf = io.StringIO()
        with redirect_stdout(buf):
            n = pb.bootstrap_gates(path)
        if n != 1:
            fails.append("C1 registration count: %r" % n)
        if list(gr._DOORS) != ["comfy-split-facade"]:
            fails.append("C1 gate key != plugin_id direct-use: %r" % list(gr._DOORS))
        d = gr._DOORS.get("comfy-split-facade")
        if d is None:
            return fails
        if list(d["prefixes"]) != NINE:
            fails.append("C1 route_prefixes not verbatim from declaration: %r" % list(d["prefixes"]))
        if d["target"] != target:
            fails.append("C1 target != config upstream face: %r want %r" % (d["target"], target))
        if (d["patrol_s"], d["probe_timeout_s"], d["obs_ttl_s"]) != (gr.GUARD_CYCLE_S, 0.35, 5.0):
            fails.append("C1 numeric slots not register_gate defaults: %r" % d)
        if d["open"]:
            fails.append("C1 gate open at registration (health gate only opens by patrol)")
        attrs = [L for L in buf.getvalue().splitlines() if L.startswith("[gate-registry]")]
        if not any("registered" in L for L in attrs):
            fails.append("C1 registration attribution missing: %r" % attrs)
    finally:
        srv.close()
    return fails


# ---------------------------------------------------------------- C4 幂等臂
def c4():
    fails = []
    _reset_registry_state()
    path = _cfg("c4-idem.json", [_decl()], "http://127.0.0.1:1")
    buf = io.StringIO()
    with redirect_stdout(buf):
        n1 = pb.bootstrap_gates(path)
        n2 = pb.bootstrap_gates(path)
    if n1 != 1 or n2 != 1:
        fails.append("C4 double wiring counts: %r/%r" % (n1, n2))
    if len(gr._DOORS) != 1:
        fails.append("C4 registration face multiplied: %r" % list(gr._DOORS))
    # rev-HOTWIRE 随滚注＝启动接线改走 ensure_gates 差分一条路＝二次同值接线
    # ＝差分空转（门在册且 target/prefixes 未变＝零摘零注＝零"re-registered"
    # 行）＝幂等语义从"重指定一行归因"滚为"差分空转零倍增"（合法改码随修沿
    # OBSFIX/CTKEYS 形制）；重指定归因路改由 H3 改指定钉射程覆盖。
    attrs = [L for L in buf.getvalue().splitlines() if L.startswith("[gate-registry]")]
    if any("registered" in L for L in attrs[1:]):
        fails.append("C4 second wiring re-registered (diff should be a no-op): %r" % attrs)
    th = _patrol_threads()
    if len(th) != 1:
        fails.append("C4 patrol thread count after double wiring: %d (want 1)" % len(th))
    return fails


# ---------------------------------------------------------------- C2 校验红臂
def c2():
    fails = []
    _reset_registry_state()
    drift = _decl(entries=[{"name": "comfy-A", "port": 1101,
                            "launch": {"cmd": ["python", "x.py"], "cwd": "."},
                            "model": "other-engine"}], engine="comfyui")
    path = _cfg("c2-drift.json", [drift], "http://127.0.0.1:1")
    buf = io.StringIO()
    with redirect_stdout(buf):
        n = pb.bootstrap_gates(path)
    if n != 0 or gr._DOORS:
        fails.append("C2 K-6 drift arm registered: n=%r doors=%r" % (n, list(gr._DOORS)))
    out = buf.getvalue()
    if "dropped declaration index" not in out:
        fails.append("C2 loader drop attribution missing (K-6 chain): %r" % out[:300])
    return fails


# ---------------------------------------------------------------- C5 节拍在岗
def c5():
    fails = []
    _reset_registry_state()
    srv, port = _listen()
    try:
        target = "http://127.0.0.1:%d" % port
        path = _cfg("c5-beat.json", [_decl()], target)
        buf = io.StringIO()
        with redirect_stdout(buf):
            n = pb.bootstrap_gates(path)
        if n != 1:
            fails.append("C5 wiring count: %r" % n)
            return fails
        th = _patrol_threads()
        if len(th) != 1 or not th[0].is_alive():
            fails.append("C5 patrol thread not on: %r" % [t.name for t in th])
            return fails
        # 节拍驱动门开态可达（cycle 1.0s＝等待窗 4s 上限）＝线程归因行随
        # redirect 窗口捕获（threads share sys.stdout＝沿 gate 册翻转行口径）
        buf2 = io.StringIO()
        with redirect_stdout(buf2):
            opened = _wait(
                lambda: gr._DOORS.get("comfy-split-facade", {}).get("open"), 4.0)
            if not opened:
                fails.append("C5 gate not opened by patrol beat within window")
            else:
                hit = gr.door_hit("/prompt")
                if hit is None or hit["target"] != target:
                    fails.append("C5 door_hit face: %r" % hit)
                if gr.door_hit("/v1/chat/completions") is not None:
                    fails.append("C5 door_hit hit outside declared prefixes")
                gr.put_gate_obs("comfy-split-facade", {"depth": 1})
            # 撤 listen→下一拍门闭＋门亡账亡（GATE T 系滚用）
            srv.close()
            closed = _wait(
                lambda: not gr._DOORS.get("comfy-split-facade", {}).get("open"), 4.0)
            if not closed:
                fails.append("C5 gate stayed open after listen closed")
            if "comfy-split-facade" in gr._GATE_READS:
                fails.append("C5 gate-death obs ledger not dropped")
        attrs = [L for L in buf2.getvalue().splitlines()
                 if L.startswith("[gate-registry]")]
        if not any("opened" in L for L in attrs) or not any("closed" in L for L in attrs):
            fails.append("C5 open/close flip lines missing: %r" % attrs)
    finally:
        try:
            srv.close()
        except OSError:
            pass
    return fails


def _wait(pred, secs):
    t0 = time.monotonic()
    while time.monotonic() - t0 < secs:
        if pred():
            return True
        time.sleep(0.15)
    return pred()


# ---------------------------------------------------------------- C6 fail-soft
def c6():
    fails = []
    _reset_registry_state()
    path = _cfg("c6-soft.json", [_decl()], "http://127.0.0.1:1")
    # 装载面炸＝吞一行归因→零注册→永不 raise
    saved_load = pr.load_declarations

    def boom_load(*a, **k):
        raise RuntimeError("loader-boom")
    pr.load_declarations = boom_load
    buf = io.StringIO()
    try:
        with redirect_stdout(buf):
            n = pb.bootstrap_gates(path)
    finally:
        pr.load_declarations = saved_load
    if n != 0 or gr._DOORS:
        fails.append("C6 exploding loader leaked: n=%r doors=%r" % (n, list(gr._DOORS)))
    if "declaration wiring failed" not in buf.getvalue():
        fails.append("C6 wiring attribution missing: %r" % buf.getvalue()[:300])
    # 注册面炸＝同款兜（register_gate 本体永不 raise＝此处兜外层语义直证）
    saved_reg = gr.register_gate
    gr.register_gate = boom_reg
    buf2 = io.StringIO()
    try:
        with redirect_stdout(buf2):
            n2 = pb.bootstrap_gates(path)
    finally:
        gr.register_gate = saved_reg
    if n2 != 0 or gr._DOORS:
        fails.append("C6 exploding register leaked: n=%r doors=%r" % (n2, list(gr._DOORS)))
    # rev-HOTWIRE 随滚注＝注册面炸现落差分一条路收口（ensure_gates 内吞归因
    # "ensure diff failed"）＝fail-soft 语义不变＝归因面从接线外层滚至差分腿
    # ＝合法改码随修＝两路任一在册即绿（接线外层路仍兜装载面炸臂）。
    out2 = buf2.getvalue()
    if "declaration wiring failed" not in out2 and "ensure diff failed" not in out2:
        fails.append("C6 wiring attribution (register arm) missing: %r" % out2[:300])
    # 现路径不变＝问讯腿仍缺位
    if gr.door_hit("/prompt") is not None or cp._gate_query("/prompt") is not None:
        fails.append("C6 query leg hit after fail-soft arms")
    return fails


def boom_reg(*a, **k):
    raise RuntimeError("register-boom")


# ------------------------------------------------- W1-W4 rev-CTKEYS 接线腿格
# （TK-UNIGW-CTKEYS-20261214-1 S-5＝票 §③＋契约 §七＝target 派生三级链格）
def w1():
    """两键在场→门实体 target 恰 gate_serve 面值."""
    fails = []
    _reset_registry_state()
    srv, port = _listen()
    try:
        upstream = "http://127.0.0.1:%d" % port       # config upstream（干扰源）
        srv2, port2 = _listen()
        try:
            serve_face = "http://127.0.0.1:%d" % port2  # gate_serve＝真实指向腿
            target_gt = "http://127.0.0.1:%d" % port
            decl = _decl(gate_extra={"gate_target": target_gt,
                                     "gate_serve": serve_face})
            path = _cfg("w1-both-keys.json", [decl], upstream)
            buf = io.StringIO()
            with redirect_stdout(buf):
                n = pb.bootstrap_gates(path)
            if n != 1:
                fails.append("W1 wiring count: %r" % n)
                return fails
            d = gr._DOORS.get("comfy-split-facade")
            if d is None:
                return fails + ["W1 gate not registered"]
            if d["target"] != serve_face:
                fails.append("W1 target != gate_serve face: %r want %r"
                             % (d["target"], serve_face))
        finally:
            srv2.close()
    finally:
        srv.close()
    return fails


def w2():
    """仅 gate_target→target 恰 gate_target 面值（缺 serve 回退直用）."""
    fails = []
    _reset_registry_state()
    srv, port = _listen()
    try:
        upstream = "http://127.0.0.1:%d" % port
        gt_face = "http://virtual-identity.invalid"
        decl = _decl(gate_extra={"gate_target": gt_face})
        path = _cfg("w2-target-only.json", [decl], upstream)
        buf = io.StringIO()
        with redirect_stdout(buf):
            n = pb.bootstrap_gates(path)
        if n != 1:
            fails.append("W2 wiring count: %r" % n)
            return fails
        d = gr._DOORS.get("comfy-split-facade")
        if d is None:
            return fails + ["W2 gate not registered"]
        if d["target"] != gt_face:
            fails.append("W2 target != gate_target face: %r want %r"
                         % (d["target"], gt_face))
    finally:
        srv.close()
    return fails


def w3():
    """两键俱缺→target == config upstream 面值逐字节恒等（现网对等硬钉）.

    ＝现 C1 格语义滚用（C1 夹具保持零两键＝夹具两键臂并存不红＝本册 W 系
    夹具与 C 系夹具并存直证）。
    """
    fails = []
    _reset_registry_state()
    srv, port = _listen()
    try:
        upstream = "http://127.0.0.1:%d" % port
        decl = _decl()                                  # 零两键＝v0 形制
        path = _cfg("w3-no-keys.json", [decl], upstream)
        buf = io.StringIO()
        with redirect_stdout(buf):
            n = pb.bootstrap_gates(path)
        if n != 1:
            fails.append("W3 wiring count: %r" % n)
            return fails
        d = gr._DOORS.get("comfy-split-facade")
        if d is None:
            return fails + ["W3 gate not registered"]
        if d["target"] != upstream or d["target"].encode() != upstream.encode():
            fails.append("W3 target not byte-identical to upstream: %r want %r"
                         % (d["target"], upstream))
    finally:
        srv.close()
    return fails


def w4():
    """两键坏形申报→装载器 drop→接线腿零注册（K-6 链路贯穿＝零二次防御）."""
    fails = []
    _reset_registry_state()
    bad_arms = [
        ("orphan-serve", _decl(pid="w4-orphan",
                               gate_extra={"gate_serve": "http://x.invalid"})),
        ("blank-target", _decl(pid="w4-blank",
                               gate_extra={"gate_target": "  "})),
        ("int-serve", _decl(pid="w4-int",
                            gate_extra={"gate_target": "http://x.invalid",
                                        "gate_serve": 7})),
    ]
    path = _cfg("w4-broken.json", [d for _, d in bad_arms],
                "http://127.0.0.1:1")
    buf = io.StringIO()
    with redirect_stdout(buf):
        n = pb.bootstrap_gates(path)
    if n != 0 or gr._DOORS:
        fails.append("W4 broken-shape arms registered: n=%r doors=%r"
                     % (n, list(gr._DOORS)))
    if "dropped declaration index" not in buf.getvalue():
        fails.append("W4 loader drop attribution missing (K-6 chain): %r"
                     % buf.getvalue()[:300])
    return fails


# ------------------------------------------------- H1-H4 rev-HOTWIRE 热接线格
# （TK-UNIGW-HOTWIRE-20261216-1＝门级热接线＝巡检拍热读对账→ensure_gates 差分
# 一条路：增/删/改申报 ≤4s 窗内免重启生效＋坏 config last-good 不误摘健康门）
def _hot_decl(pid, target_face):
    return _decl(pid=pid, gate_extra={"gate_target": target_face})


def _rewrite_cfg(path, plugins, upstream):
    with open(path, "w", encoding="utf-8") as fh:
        json.dump({"upstream": upstream, "backend_plugins": plugins},
                  fh, ensure_ascii=False)
    time.sleep(0.05)                      # mtime 跳变窗（秒级文件系统守卫兜）


def h1_hot_add():
    """热增臂＝接线后追加申报→对账拍 ≤4s 内新门注册（免重启）."""
    fails = []
    _reset_registry_state()
    srvA, portA = _listen()
    try:
        path = _cfg("h1-add.json", [_hot_decl("hot-a", "http://127.0.0.1:%d" % portA)],
                    "http://127.0.0.1:1")
        buf = io.StringIO()
        with redirect_stdout(buf):
            n = pb.bootstrap_gates(path)
        if n != 1:
            fails.append("H1 initial wiring: %r" % n)
            return fails
        srvB, portB = _listen()
        try:
            _rewrite_cfg(path, [_hot_decl("hot-a", "http://127.0.0.1:%d" % portA),
                                _hot_decl("hot-b", "http://127.0.0.1:%d" % portB)],
                         "http://127.0.0.1:1")
            got = _wait(lambda: "hot-b" in gr._DOORS, 4.0)
            if not got:
                fails.append("H1 hot-added gate not registered within window: %r"
                             % list(gr._DOORS))
            else:
                d = gr._DOORS["hot-b"]
                if d["target"] != "http://127.0.0.1:%d" % portB:
                    fails.append("H1 hot-added target face: %r" % d["target"])
                opened = _wait(lambda: gr._DOORS.get("hot-b", {}).get("open"), 4.0)
                if not opened:
                    fails.append("H1 hot-added gate never opened by health gate")
        finally:
            srvB.close()
    finally:
        srvA.close()
    return fails


def h2_hot_remove():
    """热删臂＝接线后撤申报→对账拍 ≤4s 内门摘除＋门亡账亡（问讯腿转缺位）."""
    fails = []
    _reset_registry_state()
    srv, port = _listen()
    try:
        target = "http://127.0.0.1:%d" % port
        path = _cfg("h2-rm.json", [_hot_decl("hot-rm", target)], "http://127.0.0.1:1")
        buf = io.StringIO()
        with redirect_stdout(buf):
            n = pb.bootstrap_gates(path)
        if n != 1:
            fails.append("H2 initial wiring: %r" % n)
            return fails
        _wait(lambda: gr._DOORS.get("hot-rm", {}).get("open"), 4.0)
        gr.put_gate_obs("hot-rm", {"depth": 3})
        _rewrite_cfg(path, [], "http://127.0.0.1:1")
        gone = _wait(lambda: "hot-rm" not in gr._DOORS, 4.0)
        if not gone:
            fails.append("H2 removed declaration: gate still in face: %r" % list(gr._DOORS))
        elif "hot-rm" in gr._GATE_READS:
            fails.append("H2 gate removed but obs ledger kept (门亡账亡 broken)")
        attrs = buf.getvalue()
        hit = gr.door_hit("/prompt")
        if hit is not None and hit.get("gate_key") == "hot-rm":
            fails.append("H2 query leg still hits removed gate")
    finally:
        srv.close()
    return fails


def h3_hot_respecify():
    """改指定臂＝申报 target 面值改→对账拍重指定（target 面值更新＝差分一条路）."""
    fails = []
    _reset_registry_state()
    srvA, portA = _listen()
    srvB, portB = _listen()
    try:
        path = _cfg("h3-spec.json", [_hot_decl("hot-spec",
                                               "http://127.0.0.1:%d" % portA)],
                    "http://127.0.0.1:1")
        buf = io.StringIO()
        with redirect_stdout(buf):
            n = pb.bootstrap_gates(path)
        if n != 1:
            fails.append("H3 initial wiring: %r" % n)
            return fails
        new_face = "http://127.0.0.1:%d" % portB
        _rewrite_cfg(path, [_hot_decl("hot-spec", new_face)], "http://127.0.0.1:1")
        moved = _wait(lambda: gr._DOORS.get("hot-spec", {}).get("target") == new_face,
                      4.0)
        if not moved:
            fails.append("H3 respecify not effective: %r"
                         % gr._DOORS.get("hot-spec", {}).get("target"))
        if len([k for k in gr._DOORS if k == "hot-spec"]) != 1:
            fails.append("H3 registration face multiplied")
    finally:
        srvA.close()
        srvB.close()
    return fails


def h4_bad_config_keeps_doors():
    """坏 config 臂＝门在岗后 config 写坏→装载器 last-good 保旧→门不误摘."""
    fails = []
    _reset_registry_state()
    srv, port = _listen()
    try:
        target = "http://127.0.0.1:%d" % port
        path = _cfg("h4-bad.json", [_hot_decl("hot-keep", target)],
                    "http://127.0.0.1:1")
        buf = io.StringIO()
        with redirect_stdout(buf):
            n = pb.bootstrap_gates(path)
        if n != 1:
            fails.append("H4 initial wiring: %r" % n)
            return fails
        opened = _wait(lambda: gr._DOORS.get("hot-keep", {}).get("open"), 4.0)
        if not opened:
            fails.append("H4 gate not opened before config broke")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write("{ broken json")
        time.sleep(0.05)
        time.sleep(2.5)                   # 两拍以上＝对账窗
        if "hot-keep" not in gr._DOORS:
            fails.append("H4 broken config wrongly removed healthy gate")
        elif not gr._DOORS["hot-keep"]["open"]:
            fails.append("H4 healthy gate closed by broken config beat")
    finally:
        srv.close()
    return fails


# ---------------------------------------------------------------- AST 公共腿
def _import_roots(path):
    tree = ast.parse(open(path, encoding="utf-8").read())
    roots = set()
    for n in ast.walk(tree):
        if isinstance(n, ast.Import):
            roots.update(a.name.split(".")[0] for a in n.names)
        elif isinstance(n, ast.ImportFrom) and n.module:
            roots.add(n.module.split(".")[0])
    return tree, roots


def _non_docstring_consts(tree):
    """ast 字符串常量面（docstring 除外＝文档自述字样不入判定面＝沿 bzone T5 注口径）."""
    docs = set()
    for n in ast.walk(tree):
        if isinstance(n, (ast.Module, ast.FunctionDef, ast.AsyncFunctionDef,
                          ast.ClassDef)) and n.body and \
                isinstance(n.body[0], ast.Expr) and \
                isinstance(n.body[0].value, ast.Constant) and \
                isinstance(n.body[0].value.value, str):
            docs.add(id(n.body[0].value))
    return [n.value for n in ast.walk(tree)
            if isinstance(n, ast.Constant) and isinstance(n.value, str)
            and id(n) not in docs]


# ------------------------------------------------- C7 词表纯度＋import 纯度
def c7():
    fails = []
    src = open(BOOT_FILE, encoding="utf-8").read()
    # 零动态装载字样（LLMPROBE T4 同款＝builtin 装载函数＋装载库两枚字样不落）
    if "__import__" in src or "importlib" in src:
        fails.append("C7 plugin_bootstrap.py: dynamic-import wording present")
    tree, roots = _import_roots(BOOT_FILE)
    # import 纯度＝非 stdlib 根 ⊆ {hook_registry, plugin_registry, gate_registry}
    # ＋函数体内静态显式 plugins.llm_probe 白名单唯一一枚（LLMPROBE T4 白名单
    # 钉滚用＝G8 口径含现势已有 hook_registry）＝零 collector_proxy import
    outside = sorted(r for r in roots if r not in sys.stdlib_module_names)
    if set(outside) - {"hook_registry", "plugin_registry", "gate_registry",
                       "plugins"}:
        fails.append("C7 plugin_bootstrap import roots outside closed set: %s" % outside)
    static_plugin = []
    for n in ast.walk(tree):
        if isinstance(n, ast.Import):
            static_plugin += [a.name for a in n.names]
        elif isinstance(n, ast.ImportFrom) and n.module:
            static_plugin.append(n.module)
    static_plugin = [m for m in static_plugin if m.split(".")[0] == "plugins"]
    # B-UNIGW-8188-HANDLER S-2 白名单滚更（装载腿 handler 臂＝主理批复选型一在册）：
    # plugins.llm_probe 唯一一枚 → 三枚（comfy_split 申报面＋runtime 面＝静态显式
    # 仍零动态装载）；次序＝ast.walk 现序现读＝合法扩非弱化
    if static_plugin != ["plugins.comfy_split.plugin_declaration",
                         "plugins.comfy_split.split_gateway",
                         "plugins.llm_probe"]:
        fails.append("C7 plugin_bootstrap static plugin import whitelist drift: %s"
                     % static_plugin)
    if "collector_proxy" in roots:
        fails.append("C7 plugin_bootstrap imports proxy mainline")
    # 词表纯度＝非 docstring 常量面＝零路径前缀字面量零引擎词表零申报键名
    consts = _non_docstring_consts(tree)
    prefix_hits = sorted(s for s in consts if s.startswith("/"))
    if prefix_hits:
        fails.append("C7 route-prefix literals in code face constants: %s" % prefix_hits)
    vocab = ("comfy", "comfyui", "vllm", "sglang", "llamacpp", "want_door",
             "want_face", "tier", "ladder", "waterline", "strategy_refs",
             "door_semantics", "梯级")
    hits = sorted({(w, s) for s in consts for w in vocab if w in s.lower()})
    if hits:
        fails.append("C7 engine/door-semantics vocabulary in code face constants: %s" % hits)
    if any("backend_plugins" in s for s in consts):
        fails.append("C7 declaration config key literal in code face constants")
    # 禁预埋值面钉＝接线腿零挂腿注册调用位（GATE G-2 甲律滚用＝AST 调用扫
    # ＝register_leg/clear_legs/unregister_gate/clear_gates 零调用位；
    # register_hook＝装载腿既有合法调用＝不在禁列）
    attr_called = {n.func.attr for n in ast.walk(tree)
                   if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)}
    called = {n.func.id for n in ast.walk(tree)
              if isinstance(n, ast.Call) and isinstance(n.func, ast.Name)}
    banned = {"register_leg", "clear_legs", "unregister_gate", "clear_gates"}
    if (called | attr_called) & banned:
        fails.append("C7 pre-embedded value face call site present: %s"
                     % sorted((called | attr_called) & banned))
    return fails


# ---------------------------------------------------------------- C8 零回改
def c8():
    fails = []
    for rel, blob, lines in ZERO_TOUCH:
        r = subprocess.run(["git", "hash-object", rel], capture_output=True,
                           text=True, cwd=ROOT, timeout=30)
        got = r.stdout.strip()
        if got != blob:
            fails.append("C8 %s blob drifted: %s want %s" % (rel, got, blob))
        n = sum(1 for _ in open(os.path.join(ROOT, rel), "rb"))
        if n != lines:
            fails.append("C8 %s line count: %d want %d" % (rel, n, lines))
    return fails


# ---------------------------------------------------------------- C9 rev-REGCONSUME
# AC-5 整图路零回归钉（TK-UNIGW-REGCONSUME-20261217-1 §②-6 随滚＝只增钉不回改）
# ＝h_prompt 现行为对表现势读数逐字恒等：AST 段级 sha1＋行数＝施工窗现算现钉
# （锚＝本票开工基线 HEAD＝段哈希 315d406a…/108 行现读自证＝HEAD 与工作区段
# 哈希对表同值＝本票对 h_prompt 零字节直证在册）；反转变体零＝本票载荷只在
# 其外（派发名 _weights_gate 调用位字节零动＝闸源归一发生在其 callee 内）。
# rev-SPLITSWITCH-REVERSAL 随修（TK-MAINT-SPLITSWITCH-SEMANTIC-REVERSAL-
# 20261224-1＝消费腿 `if _split_switch_face():`→`if not _split_switch_face():`
# ＋双模注释滚正＝本票合法改码随登＝段哈希 315d406a…→b2a531df…/108 行
# 守恒＝条件取反行数零增减）。
H_PROMPT_PIN = ("b2a531dfa907902f9603cf54ac90c1ed4a4b31a3", 108)


def c9():
    import hashlib
    fails = []
    rel = os.path.join(ROOT, "gateway", "plugins", "comfy_split",
                       "split_gateway.py")
    src = open(rel, encoding="utf-8-sig").read()
    tree = ast.parse(src)
    target = None
    for n in tree.body:
        if (isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))
                and n.name == "h_prompt"):
            target = n
            break
    if target is None:
        return ["C9 h_prompt def absent on current face"]
    seg = ast.get_source_segment(src, target)
    got = hashlib.sha1(seg.encode("utf-8")).hexdigest()
    lines = seg.count("\n") + 1
    want_h, want_l = H_PROMPT_PIN
    if got != want_h:
        fails.append("C9 h_prompt segment sha1 drifted: %s want %s" % (got, want_h))
    if lines != want_l:
        fails.append("C9 h_prompt segment lines: %d want %d" % (lines, want_l))
    return fails


def main():
    if os.path.isdir(SCRATCH):
        shutil.rmtree(SCRATCH, ignore_errors=True)
    os.makedirs(SCRATCH, exist_ok=True)
    try:
        for label, fn in (("C3 缺省零注册钉（四臂＋问讯恒缺位＋零申报零线程）", c3),
                          ("C1 接线正格钉（门键直用＋前缀直传＋target 面值＋缺省数值槽）", c1),
                          ("C4 幂等臂（重指定一行归因＋注册目不倍增＋线程计数 1）", c4),
                          ("C2 校验红臂（K-6 漂移 drop→接线零注册＝链路贯穿）", c2),
                          ("W1 两键在场→target==gate_serve（rev-CTKEYS）", w1),
                          ("W2 仅 gate_target→target==gate_target（rev-CTKEYS）", w2),
                          ("W3 两键俱缺→target==upstream 逐字节恒等（rev-CTKEYS）", w3),
                          ("W4 两键坏形→装载 drop→接线零注册（rev-CTKEYS K-6 贯穿）", w4),
                          ("C5 节拍在岗钉（起拍线程＋门开可达＋hit＋撤 listen 闭＋账亡）", c5),
                          ("C6 fail-soft 独立臂（装载/注册炸→吞归因→现路径不变）", c6),
                          ("H1 热增臂（追加申报→对账拍免重启注册＋健康门开态）", h1_hot_add),
                          ("H2 热删臂（撤申报→对账拍摘门＋门亡账亡＋问讯转缺位）", h2_hot_remove),
                          ("H3 改指定臂（target 面值改→差分重指定 ≤4s 生效）", h3_hot_respecify),
                          ("H4 坏 config 臂（last-good 保旧→健康门不误摘）", h4_bad_config_keeps_doors),
                          ("C7 词表纯度＋import 纯度＋禁预埋值面 AST 钉", c7),
                          ("C8 零回改钉（五件 blob＋行数恒等对钉）", c8),
                          ("C9 rev-REGCONSUME h_prompt 段哈希恒等钉（AC-5 零回归）", c9)):
            fails = fn()
            if fails:
                for f in fails:
                    rec(label, False, f)
            else:
                rec(label, True)
    finally:
        gr.clear_gates()
        pr._DECL_CACHE = None
        pr._LAST_GOOD = None
        pr._LAST_BAD_MARK = None
        shutil.rmtree(SCRATCH, ignore_errors=True)
    red = [n for n, ok, _ in RESULTS if not ok]
    print("\n%d checks, %d green, %d red" % (len(RESULTS), len(RESULTS) - len(red), len(red)))
    return 1 if red else 0


if __name__ == "__main__":
    sys.exit(main())
