#!/usr/bin/env python3
"""内核族装载腿（TK-UNIGW-LLMPROBE-20261214-1 S-2·候裁 P-2 终裁＝①甲在册）
＋申报→门实体接线腿（TK-UNIGW-CONSUME-20261214-1 S-1·候裁 G-C1 甲＝本件扩段）.

装载腿形制（LLMPROBE 先例沿册）＝对具名插件模块**静态显式 import＋register_hook
显式调用**＝零动态发现／零名册查表／动态装载字样（builtin import 函数与装载库
两枚＝字样本身不落本件＝针撞字样防犯沿 DAYPROC 登记口径）零出现（守卫册 T4 ast
钉＝静态显式 import 白名单枚举在场）。

红线共存白纸（DEC-HOST-20261214-LLMPROBE-ADJ P-2 ①甲）＝架构书 §七「内核永不
import 插件代码」射程＝主链内核件（collector_proxy／hook_registry）永不动态探
插件＝本装载腿属内核族装载面＝静态白名单指名单一插件＝单一装载收口＝fail-soft。
装载方向＝本件 import 插件模块并把其函数递给内核注册原语＝依赖图单向（插件本体
对内核零 import＝llm_probe.py 册头白纸）。

插件 import 落 bootstrap_hooks 函数体内＝装载失败（ImportError 族）整体落
fail-soft 兜＝挂载方（collector_proxy main 挂载段一问讯行）零中断＝一行归因＋
零注册现势＝缺位＝内核 adapters 现势逐字节对等（P-1 甲双轨保留＝回退载体在场）。

注册归因＝source 字符串 "plugin:llm-probe"（守卫册 T6 钉＝注册面唯一归因值＝
零装载态 get_hook 恒 None 对等钉同册）。

挂载点＝collector_proxy main 启动段一问讯行（insert-only 沿 GWABSORB/HOOK
先例＝缺省即注册插件本体＝装载腿 fail-soft＋挂点问讯在 adapters 前＝注册后
provider 在岗但输出经 T1 逐字节对等钉＝行为等价＝缺省零换窗需求沿 HOOK 先例＝
config 面零改＝申报键零在场＝完整申报流归契约另票）。

import 面＝stdlib ∪ {hook_registry（内核挂点内核件）} ∪ 函数体内静态显式
plugins.llm_probe（白名单唯一一枚＝P-2 ①甲射程具名＝包内 import 形制＝gateway/
在 sys.path 上＝票 §②S-2「或等价包内 import」在册）。

---- 申报→门实体接线腿（TK-UNIGW-CONSUME-20261214-1 S-1·三裁落值照施工）----

三裁落值（DEC-HOST-2026-12-14-CONSUME-ADJ＝主理直裁）＝G-C1 甲（接线段全部落
本件扩段＝零新写枚零新挂载行＝挂载行现成零改）／G-C2 甲-1（仅门接线＝申报
business_gate→register_gate 实体化＋巡检节拍启动在岗＝target＝内核 config
`upstream` 面值＝门转发 relay 等价＝变沿最小面；guard_entries→看护面与 hook
absorb 供值两枝驳回沿册＝本段零触）／G-C3 甲（缺省律沿 GATE/REG/HOOK 三先例＝
fail-soft＋申报缺位/校验红/装载失败＝零门注册不起拍＝现势逐字节对等；热更不
重接线＝生效＝进程重启白纸）。

三段形制（票 §②S-1）＝
  ① 申报读取腿＝只经 plugin_registry.load_declarations 公开 API 读有效集
     ＝装载器形状闸＋K-6 主钉＋last-good 保旧语义不重造＝该件本体零改（GATE 票
     S-2.4 同款硬钉滚用）；
  ② 门实体派生段＝每有效申报→register_gate(门键, 实体)＝门键＝plugin_id 直用
     （形状合 GATE_KEY_RE＝PLUGIN_ID_RE 同族）＝route_prefixes＝申报面值直传
     （内核不筛不补＝契约 §一 闭集随申报数据流进＝零前缀字面量入本件）＝
     target＝逐申报三级链（rev-CTKEYS S-2＝契约 §二 门 target 派生三级链）＝
     gate_serve 在场→其面值直用（伴随律收口＝校验器保证在场必与 gate_target
     俱在＝孤立 serve 已 drop＝本腿零二次防御）→缺 serve 回退 gate_target 面值
     直用→两键俱缺回退内核 config `upstream` 面值（G-C2 甲-1＝relay 等价＝
     `_config_target_face` 本体零改＝只作回退源）＝数值槽＝register_gate 缺省值面
     在册（零新数值键）；
  ③ 节拍启动段＝≥1 门注册后起**单 daemon 线程**跑 gate_registry.door_patrol 环
     （「一 task 一机制」零新环律宿主对位＝gate_registry :472-473「常驻启动权
     白纸归消费侧」兑现＝只注册不开拍＝门永闭＝现读直证沿票面引用真源条）＝
     申报零枚／target 缺位＝不起拍＝现势对等钉＝重复接线不重起线程（幂等）。

四空册缺省零装载＝本段零调 register_leg/clear_legs＝禁预埋值面（GATE G-2 甲律
滚用）＝机制段自足。词表纯度＝接线腿零门语义词族（want-face/梯级/门语义算式）
零引擎词表零路径前缀字面量零装载库字样零动态发现＝守卫册 C7 ast 钉。

fail-soft＋热读口径（票 §②S-1.4）＝接线段整体 try 兜一行归因永不 raise＝挂载
方零中断；申报热更（mtime 变）运行期不重接线＝生效＝进程重启白纸（热挂归后续
票＝G-C3 乙驳回沿册）；重复接线＝幂等（register_gate 重指定路＝close+re-add
在册＝天然幂等直证）。
"""
from __future__ import annotations

import asyncio
import json
import os
import sys
import threading

HERE = os.path.dirname(os.path.abspath(__file__))          # gateway/
if HERE not in sys.path:
    sys.path.insert(0, HERE)                               # 同目录小件装载形制（沿 plugin_registry HERE 插入先例）

import hook_registry as _hook_registry                     # noqa: E402  内核族 import 内核族＝合规
import plugin_registry as _plugin_registry                 # noqa: E402  申报读取腿唯一入口＝load_declarations 公开 API（消费面只读）
import gate_registry as _gate_registry                     # noqa: E402  门注册/巡检环消费面＝register_gate/door_patrol（只消费 API＝零回改）

# 节拍启动段＝巡检拍唯一线程位（一 task 一机制＝门机制族对位＝零第二环零第二线程）.
PATROL_THREAD_NAME = "gate-registry-patrol"                # 线程名＝在岗观测钉面（守卫册 C3/C5＝计数判幂等）
_PATROL_THREAD = None                                      # 起线程后在岗＝None＝未起拍（现势对等面）
_PATROL_LOCK = threading.Lock()                            # 重复接线不重起线程＝单次起挂闸

# rev-BHANDLER S-2 装载腿＝插件运行时在岗柄（单装载收口＝重复接线幂等复用）
_RUNTIME_HANDLE = None
_STOP_HOOK_ON = False
_STOP_HOOK_LOCK = threading.Lock()


def _stop_hook():
    """内核退出腿（atexit＝正常退出收口＝stop_runtime 幂等永不 raise）."""
    global _RUNTIME_HANDLE
    h = _RUNTIME_HANDLE
    if h is None:
        return
    try:
        h["stop"]()
    except Exception as e:
        print("[plugin-bootstrap] runtime stop hook failed (%s: %s) -> "
              "kernel exits (fail-soft, never raises)"
              % (type(e).__name__, e), flush=True)


def _install_stop_hook_once():
    global _STOP_HOOK_ON
    try:
        with _STOP_HOOK_LOCK:
            if _STOP_HOOK_ON:
                return
            import atexit
            atexit.register(_stop_hook)
            _STOP_HOOK_ON = True
    except Exception:
        pass


def _load_plugin_runtime():
    """插件运行时进程内装载（rev-BHANDLER S-2 装载腿主体）→ handle dict 或 None.

    形制＝LLMPROBE 静态显式 import 先例沿册（白名单枚举＝守卫册 C7 两枚随滚）
    ＋选型 1 主理批形（2026-12-15）＝运行环境事实插件自持：先 import 插件申报
    件读 RUNTIME_ENV/RUNTIME_ARGS（插件自申报面＝内核零解释零路径字面）→
    os.environ.setdefault 注入（已在场值不覆＝夹具/env 覆写腿在岗）→插件目录
    上 sys.path 首＝其兄弟叶 import（env/profile/cond_split/…）在位解析
    ＝独立启动形制同款路径语义（零动态装载＝静态 import 语句不变）；同名叶
    keyauth 遮蔽白纸＝内核侧 keyauth 已随 collector_proxy 模块绑引用（_keyauth
    ＝模块对象直绑＝改册零触已绑引用），插件运行时 import keyauth 须命中插件
    自持 fp8 账本叶＝按 __file__ 目录判在册叶归属＝非插件叶则摘册重解析。
    →import 插件运行时（其 env 层 import 时冷读＝注入先行）→start_runtime
    (RUNTIME_ARGS 直递)＝环线程＋siteless AppRunner＋车道线程就位＝插件独立
    进程退场。任何失败（ImportError/yaml 缺/start_runtime raise）＝一行归因＋
    None＝该门零注册（fail-soft＝F-4 族＝内核主链零中断＝门永不开＝default-
    deny）。幂等＝已装载复用现 handle（重复接线不重起环）。永不 raise。
    """
    global _RUNTIME_HANDLE
    try:
        if _RUNTIME_HANDLE is not None:
            return _RUNTIME_HANDLE
        import plugins.comfy_split.plugin_declaration as _plugin_decl_face
        for key, val in (_plugin_decl_face.RUNTIME_ENV or {}).items():
            os.environ.setdefault(key, str(val))
        pkg_dir = os.path.dirname(os.path.abspath(_plugin_decl_face.__file__))
        if pkg_dir not in sys.path:
            sys.path.insert(0, pkg_dir)                   # 插件兄弟叶解析面＝独立形制对位
        _leaf = sys.modules.get("keyauth")
        if _leaf is not None and os.path.dirname(
                os.path.abspath(getattr(_leaf, "__file__", "") or "")) != pkg_dir:
            del sys.modules["keyauth"]                    # 同名叶遮蔽（见册头白纸＝内核已绑引用零触）
        import plugins.comfy_split.comfy_gateway as _plugin_runtime
        handle = _plugin_runtime.start_runtime(
            dict(_plugin_decl_face.RUNTIME_ARGS or {}))
        _RUNTIME_HANDLE = {
            "loop": handle["loop"],
            "alive": _plugin_runtime.runtime_alive,
            "handler": _plugin_runtime.handle_request,
            "stop": _plugin_runtime.stop_runtime,
        }
        _install_stop_hook_once()
        print("[plugin-bootstrap] plugin runtime loaded in-process "
              "(kind=handler door face armed, standalone process form retired)",
              flush=True)
        return _RUNTIME_HANDLE
    except Exception as e:
        print("[plugin-bootstrap] plugin runtime load failed (%s: %s) -> "
              "zero handler gate, kernel default path (fail-soft, never raises)"
              % (type(e).__name__, e), flush=True)
        return None


def bootstrap_hooks():
    """装载腿主体（票 §②S-2）→ 注册数（0/1）；永不 raise.

    静态显式 import＝白名单枚举唯一一枚（守卫册 T4 白名单钉在场直证）；装载
    失败＝此处 try 一行归因＋零注册现势（fail-soft＝F-4 族滚用＝挂载方零中断）。
    register_hook 自带永不 raise＝此处再兜一层＝装载腿整体永不 raise 硬钉。

    接线腿挂载＝本函数射程内一问讯（TK-UNIGW-CONSUME-20261214-1 G-C1 甲＝挂载
    行现成零改＝接线段随装载腿件走＝票面引用真源「装载腿挂载点一问讯行射程」）；
    接线腿自带 try＝此处返回值语义零变（装载腿注册数＝hook 腿读数）。
    """
    try:
        import plugins.llm_probe as _llm_probe             # 静态显式＝白名单枚举唯一一枚
        ok = _hook_registry.register_hook(
            "engine_live_provider", _llm_probe.provide_engine_live,
            source="plugin:llm-probe")
        n = 1 if ok else 0
    except Exception as e:
        print("[plugin-bootstrap] load failed (%s: %s) -> zero registration, "
              "kernel default path (fail-soft, never raises)"
              % (type(e).__name__, e), flush=True)
        n = 0
    bootstrap_gates()                                      # 接线腿＋节拍启动段自带 fail-soft＝返回值语义零变
    return n


def patrol_thread():
    """巡检拍线程在岗读面（守卫册 C3/C5 观测点）→ Thread 或 None；永不 raise。"""
    return _PATROL_THREAD


def _config_target_face(config_path=None):
    """target 派生源＝内核 config `upstream` 面值（G-C2 甲-1＝relay 等价）.

    只读内核现 config 面＝零写入零键扩写（甲-2 host 另立 target 键已裁不采）；
    config 路径缺省＝plugin_registry.DEFAULT_CONFIG_PATH（申报件同源＝一次读两
    用）；读失败/顶层非映射/键缺位/非非空字符串＝None＝接线腿据此零注册不起拍
    ＝现势对等。永不 raise。
    """
    try:
        path = os.path.abspath(os.path.expanduser(
            str(config_path or _plugin_registry.DEFAULT_CONFIG_PATH)))
        with open(path, encoding="utf-8") as fh:
            cfg = json.load(fh)
        if not isinstance(cfg, dict):
            return None
        face = cfg.get("upstream")
        if not isinstance(face, str) or not face.strip():
            return None
        return face.strip()
    except Exception:
        return None


def _patrol_host():
    """巡检拍环宿主（door_patrol 常驻＝gate_registry 启动权白纸归消费侧兑现）.

    「一 task 一机制」＝本线程内 asyncio.run 唯一环＝零第二环零新探针＝数值缺省
    ＝door_patrol 现值面（cycle 缺省＝GUARD_CYCLE_S＝零新数值键）。环体异常＝
    吞一行归因＝线程自身退出＝不碰主链（fail-soft＝永不 break 挂载方）。
    """
    try:
        asyncio.run(_gate_registry.door_patrol())
    except Exception as e:
        print("[plugin-bootstrap] patrol host ended (%s: %s) -> doors stay as "
              "registered (fail-soft, never breaks the kernel)"
              % (type(e).__name__, e), flush=True)


def _start_patrol_once():
    """节拍启动＝单 daemon 线程起挂一次（重复接线不重起＝幂等）；永不 raise。"""
    global _PATROL_THREAD
    try:
        with _PATROL_LOCK:
            if _PATROL_THREAD is not None and _PATROL_THREAD.is_alive():
                return False
            th = threading.Thread(target=_patrol_host, name=PATROL_THREAD_NAME,
                                  daemon=True)
            th.start()
            _PATROL_THREAD = th
            return True
    except Exception as e:
        print("[plugin-bootstrap] patrol start failed (%s: %s) -> zero patrol, "
              "kernel default path (fail-soft, never raises)"
              % (type(e).__name__, e), flush=True)
        return False


def bootstrap_gates(config_path=None):
    """申报→门实体接线段＋节拍启动段（票 §②S-1）→ 门注册数；永不 raise.

    缺省律（G-C3 甲）＝申报缺位/键空列表/校验红/装载失败/target 缺位/本段异常
    ＝零门注册＋不起拍＝现势逐字节对等（REG/HOOK/GATE 三先例同族形制）。
    门实体＝{target, route_prefixes} 两键＝数值槽零注入＝register_gate 缺省值面；
    门键＝plugin_id 直用（G-C2 甲-1）＝内核不筛不补不重命名。
    target＝逐申报三级链（rev-CTKEYS S-2＝契约 §二）＝gate_serve 在场→其面值
    直用→缺 serve 回退 gate_target 面值直用→两键俱缺回退 config `upstream`
    面值（懒读单源＝`_config_target_face` 本体零改）＝派生面值缺位＝该申报跳过
    ＝现势对等（零两键＋无 upstream＝零注册）。
    四空册零触＝禁预埋值面＝读数腿/周期腿归消费侧按需重挂（GATE G-2 甲律滚用）。

    rev-BHANDLER S-2 装载腿扩段（B-UNIGW-8188-HANDLER-20261215＝契约 v2
    gate_kind）＝business_gate.gate_kind == "handler" 的申报＝进程内门＝
    三级链自然派生 target（handler 申报件零 gate_serve＝回退臂＝gate_target
    面值＝虚拟口身份载体）＋register_gate 实体携 kind/alive/handler/loop 四键
    （S-1 §⑤ 键位白纸＝gate_registry 注册闸 alive／分发闸 handler/loop）。
    运行时装载＝_load_plugin_runtime()＝插件自持运行环境注入（RUNTIME_ENV
    setdefault＝选型 1 主理批形 2026-12-15＝插件自申报环境事实＝内核零解释）
    →静态显式 import 插件运行时→start_runtime(RUNTIME_ARGS 直递)＝插件独立
    进程退场（8189 TCPSite 随申报不启用退场＝runtime 形制零监听）。装载失败
    （ImportError 族/start_runtime raise）＝一行归因＋零注册该门＝现势对等
    （fail-soft＝F-4 族＝内核主链零中断）。内核退出腿＝atexit 挂
    stop_runtime（装载腿自带＝collector_proxy 主链零改＝正常退出收口干净；
    被杀进程走门表 alive 闭态路＝非退出腿射程）。kind 缺省/"url" 臂＝现腿
    逐字零改（向后兼容＝契约 v2 超集律）。
    """
    try:
        decls = _plugin_registry.load_declarations(config_path)
        if not decls:
            return 0
        config_face = None          # 三级链末臂源＝懒读单次（沿现腿同源一次读）
        config_read = False
        no_target_attributed = False
        n = 0
        for pid in sorted(decls):
            gate_face = decls[pid].get("business_gate") or {}
            prefixes = list(gate_face.get("route_prefixes") or [])
            kind = gate_face.get("gate_kind", "url")
            # 三级链＝读键解键零二次防御（形状合法性＝校验器唯一收口＝孤立
            # serve/坏形已 drop＝本腿只见合法值＝双闸漂移＝两真源违例＝禁）。
            gt = gate_face.get("gate_target")
            sv = gate_face.get("gate_serve")
            if sv is not None:
                target = sv
            elif gt is not None:
                target = gt
            else:
                if not config_read:
                    config_read = True
                    config_face = _config_target_face(config_path)
                target = config_face
            if target is None:
                if not no_target_attributed:
                    no_target_attributed = True
                    print("[plugin-bootstrap] declaration wiring: no usable kernel "
                          "target face -> zero gate registration, patrol stays off, "
                          "kernel default path (fail-soft, never raises)", flush=True)
                continue
            if kind == "handler":
                # rev-BHANDLER 装载腿＝进程内门＝运行时先行（alive 探针＝装载
                # 成功才挂＝装载失败零注册＝零假开门）＝失败一行归因续下一申报
                handle = _load_plugin_runtime()
                if handle is None:
                    continue
                entity = {"target": target, "route_prefixes": prefixes,
                          "kind": "handler",
                          "alive": handle["alive"],
                          "handler": handle["handler"],
                          "loop": handle["loop"]}
                if _gate_registry.register_gate(pid, entity):
                    n += 1
                continue
            if _gate_registry.register_gate(pid, {"target": target,
                                                  "route_prefixes": prefixes}):
                n += 1
        if n:
            _start_patrol_once()
        return n
    except Exception as e:
        print("[plugin-bootstrap] declaration wiring failed (%s: %s) -> zero "
              "gate registration, patrol stays off, kernel default path "
              "(fail-soft, never raises)" % (type(e).__name__, e), flush=True)
        return 0
