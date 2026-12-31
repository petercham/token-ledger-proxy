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
方零中断；重复接线＝幂等（register_gate 重指定路＝close+re-add 在册＝天然幂等
直证）。

---- rev-HOTWIRE 门级热接线段（TK-UNIGW-HOTWIRE-20261216-1 S-1·主理裁定①档）----

G-C3 乙旧白纸（申报热更不重接线＝生效＝进程重启）随本段滚替＝门级热接线在册：
巡检拍（PATROL 线程＝一 task 一机制＝零新环零新线程）每拍热读申报集
（load_declarations＝mtime 守卫缓存＝未变零读零解析）→ 派生 want 门实体集
（_derive_want＝与启动接线段同源一腿＝target 三级链/handler 装载臂逐字共用）→
交 gate_registry.ensure_gates 差分一条路（增申报＝新门注册＝探活后开；删申报
＝close+摘除＝门亡账亡；改 target/前缀＝重指定路 close+re-add）。机制本体
（gate_registry）零触碰＝差分/健康门/一行归因/门亡账亡全沿现路＝消费侧只换
差分源（启动一次性 → 每拍对账＝供体段「Doors added/removed … travel the same
diff path」语义对位兑现）。

生效边界白纸＝本段射程＝门级（挂/摘/改路由/改 target＝免重启 ≤ 巡检拍生效）；
插件代码更新＝不在射程（进程内运行时不卸载＝_RUNTIME_HANDLE 常驻＝删申报只闭门
不杀运行时线程＝运行时装载的卸载属②档排空重启＝本票不做＝模块热替换新旧代码
混跑半升级态＝明确不采＝装载库字样不落本件沿 C7 钉）。装载臂幂等＝
_load_plugin_runtime 已装载复用现 handle＝热增 handler 门复用进程内运行时零重起。

对账拍 fail-soft＝_derive_want 自带 try＝装载面炸＝本拍 None＝零差分＝现门
照探活照开闭（last-good 保旧语义＝坏 config 不误摘健康门＝H 系钉）；节拍线程
在岗条件随滚＝bootstrap_gates 常驻起拍（零申报窗亦起＝热增载体＝G-C3 甲「零
申报不起拍」旧钉随本票滚更为「零申报零门零命中＋对账拍常驻」＝合法改码随修注
沿 OBSFIX/CTKEYS 形制）。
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
_REPO_ROOT = os.path.dirname(HERE)                          # 仓根（plugins/ 提升平级后装载根＝TK-STRUCT-PLUGINS-HOIST-20261230-1）
if _REPO_ROOT not in sys.path:
    sys.path.insert(0, _REPO_ROOT)                         # 仓根插入＝plugins.comfy_split.* 经仓根解析（:175/:185）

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

# rev-HOTWIRE 对账跳变标记＝(path, mtime)（最近一次接线用的申报源＝与巡检拍
# 同值＝零读零解析零差分＝常驻拍成本≈一次 stat；mtime 变＝人工编辑 config 才
# 派生差分；None＝未接线窗＝不读缺省生产 config＝夹具隔离面＝生产路
# bootstrap_gates 必先置源）。
_WIRING_CONFIG_PATH = None
_WIRING_MARK = None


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
    ＝独立启动形制同款路径语义（零动态装载＝静态 import 语句不变）；G-7 收敛
    步骤 2/3（TK-STRUCT-PLUGINS-HOIST-20261230-1 同窗附加义务）＝插件 B 叶
    keyauth 已退役、split_gateway 的 import keyauth 唯一解析到内核 A 叶
    （gateway/keyauth.py）＝同名双叶遮蔽面消解＝原摘册重解析白纸退役。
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
            sys.path.insert(0, pkg_dir)                   # 插件兄弟叶解析面＝独立形制对位；保留理由＝插件兄弟叶扁平 import 形制（G-10 裁定）
        import plugins.comfy_split.split_gateway as _plugin_runtime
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


def _derive_want(decls, config_path=None):
    """申报集 → want 门实体集（rev-HOTWIRE＝接线派生腿＝启动/热拍同源一腿）.

    → (want dict, 本派生可对账读数)；永不 raise（整体 try＝坏输入出空册）。
    逐申报派生＝与旧 bootstrap_gates 内联段逐字同源＝门键 plugin_id 直用／
    target 三级链（gate_serve→gate_target→config upstream 懒读单源）／
    kind=="handler" 装载臂（_load_plugin_runtime 幂等复用现 handle＝热增零重起）
    ／target 缺位跳过一行归因（首枚具名）。派生集交 ensure_gates 差分一条路＝
    本腿零注册零差分＝只出 want 面（差分归 gate_registry 唯一收口＝零第二差分）。
    """
    want = {}
    try:
        config_face = None          # 三级链末臂源＝懒读单次（沿现腿同源一次读）
        config_read = False
        no_target_attributed = False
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
            else:
                entity = {"target": target, "route_prefixes": prefixes}
            want[pid] = entity
        return want, len(want)
    except Exception as e:
        print("[plugin-bootstrap] want derivation failed (%s: %s) -> empty want "
              "face this beat (fail-soft, never raises)"
              % (type(e).__name__, e), flush=True)
        return want, len(want)


def _patrol_want_face():
    """对账拍差分源＝热读申报→派生 want（rev-HOTWIRE 每拍一问讯）.

    对账跳变标记＝(path, mtime)：与最近一次接线同值＝本拍 None＝零读零解析
    零差分（常驻拍成本≈一次 stat）＝mtime 变（人工编辑 config）才派生差分；
    装载器 mtime 守卫＋last-good 保旧沿册＝config 坏＝本拍用上一有效集＝不误摘
    健康门；接线源缺位（未接线窗）＝None＝不读缺省生产 config（夹具隔离面＝
    生产路 bootstrap_gates 必先置源）；本腿自身异常＝None＝本拍零差分＝现势
    对等。差分一条路归 gate_registry（want=None＝ensure 直返＝零第二差分）。
    """
    try:
        path = _WIRING_CONFIG_PATH
        if path is None:
            return None
        try:
            mtime = os.path.getmtime(path)
        except OSError:
            return None                     # config 缺位拍＝静默零差分＝装载器路自洽
        if _WIRING_MARK == (path, mtime):
            return None
        decls = _plugin_registry.load_declarations(path)
        want, _n = _derive_want(decls, path)
        return want
    except Exception as e:
        print("[plugin-bootstrap] hotwire beat skipped (%s: %s) -> doors stay "
              "as registered (fail-soft, never raises)"
              % (type(e).__name__, e), flush=True)
        return None


async def _patrol_host():
    """巡检拍环宿主（door_patrol 等价环体＋rev-HOTWIRE 每拍热读对账）.

    「一 task 一机制」＝本线程内 asyncio.run 唯一环＝零第二环零新探针＝数值缺省
    ＝门表数值槽/GUARD_CYCLE_S（零新数值键）。每拍＝_patrol_want_face() 热读
    派生 want → patrol_once 差分一条路＋逐门探活（同拍同机制）。want 面缺位
    （None）＝本拍零差分＝现势对等。任何一拍异常＝吞一行归因续下一拍＝不碰主链
    （fail-soft＝永不 break 挂载方＝环不死）。
    """
    gr = _gate_registry
    try:
        loop = asyncio.get_running_loop()
        while True:
            try:
                want = await loop.run_in_executor(None, _patrol_want_face)
                await gr.patrol_once(want=want)
            except Exception as e:
                print("[plugin-bootstrap] patrol beat failed (%s: %s) -> doors "
                      "stay as registered (fail-soft, never breaks the kernel)"
                      % (type(e).__name__, e), flush=True)
            await asyncio.sleep(gr.GUARD_CYCLE_S)
    except Exception as e:
        print("[plugin-bootstrap] patrol host ended (%s: %s) -> doors stay as "
              "registered (fail-soft, never breaks the kernel)"
              % (type(e).__name__, e), flush=True)


def _start_patrol_once():
    """节拍启动＝单 daemon 线程起挂一次（重复接线不重起＝幂等）；永不 raise。

    rev-HOTWIRE 随滚＝环体为 async＝线程体经 asyncio.run 驱动（本线程内唯一
    环＝一 task 一机制律不变＝asyncio 装载沿 door_patrol 现腿同款在册）。
    """
    global _PATROL_THREAD
    try:
        with _PATROL_LOCK:
            if _PATROL_THREAD is not None and _PATROL_THREAD.is_alive():
                return False
            th = threading.Thread(target=asyncio.run, args=(_patrol_host(),),
                                  name=PATROL_THREAD_NAME, daemon=True)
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

    rev-HOTWIRE 随滚＝派生段抽腿 `_derive_want`（启动/热拍同源一腿＝逐字迁移
    旧内联段＝门键 plugin_id 直用／target 三级链 gate_serve→gate_target→config
    `upstream` 懒读单源／handler 装载臂），注册面交 gate_registry.ensure_gates
    差分一条路（want=派生集＝与巡检拍同一条差分＝零第二差分路）；节拍启动段
    条件随滚＝**常驻起拍**（旧「≥1 门注册后起拍」滚为「装载腿挂载即起拍」＝
    零申报窗亦起＝热增门有了生效载体＝G-C3 甲旧「不起拍」钉随本票合法滚更＝
    随修注沿 OBSFIX/CTKEYS 形制；线程仍单枚幂等＝_start_patrol_once 本体零改）。
    缺省律随滚口径＝申报缺位/键空列表/校验红/装载失败/target 缺位/本段异常
    ＝零门注册＋对账拍常驻＝问讯腿恒缺位＝现势逐字节对等（门表空＝零命中）。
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
        global _WIRING_CONFIG_PATH, _WIRING_MARK
        _start_patrol_once()                # 常驻起拍＝对账拍载体（幂等＝重复挂载不重起）
        decls = _plugin_registry.load_declarations(config_path)
        # 对账源置位＝接线用过的 config（巡检拍以此为准跳变对账＝夹具隔离＝
        # 生产路 = DEFAULT_CONFIG_PATH＝热编辑 mtime 变才派生差分）
        _WIRING_CONFIG_PATH = os.path.abspath(os.path.expanduser(
            str(config_path or _plugin_registry.DEFAULT_CONFIG_PATH)))
        try:
            _WIRING_MARK = (_WIRING_CONFIG_PATH, os.path.getmtime(_WIRING_CONFIG_PATH))
        except OSError:
            _WIRING_MARK = None
        if not decls:
            return 0
        want, n = _derive_want(decls, config_path)
        asyncio.run(_gate_registry.ensure_gates(want=want))
        live = [k for k in _gate_registry.door_roster() if k in want]
        return len(live)
    except Exception as e:
        print("[plugin-bootstrap] declaration wiring failed (%s: %s) -> zero "
              "gate registration, kernel default path (fail-soft, never raises)"
              % (type(e).__name__, e), flush=True)
        return 0
