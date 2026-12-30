# -*- coding: utf-8 -*-
"""plugin_declaration.py — backend-plugin/v0 申报件装载器（TK-UNIGW-20261213-P1-PLUGIN 刀体②）.

沿 profile.py 分面装载先例形制＝形状预检（失配整拒）＋装载＋last-good 保旧
（契约 §五 F-4 族＝漂移降格不阻塞服务）＋漂移归因 print-once＋归因账随账复用
facade_profile_events.jsonl（复用现成账＝禁第二本账·票 §二-2）。

形状律＝契约 §一 最小集八字段（plugin_id/domain/engine/business_gate/
observability/metering/guard_entries/env_profile_deps）＋白纸附挂节四枚顶层
白名单（contract/strategy_refs/face_values/launch_flags_mirror＝随修注① 黄①
定形＝白名单之外即野键）＋guard_entries[i] 严格 16 键闭集（watch-guard/v0 §2
引用制照登＝随修注① 黄④＝launch_flags_mirror 不在段内）。同值律辅钉
（engine == guard_entries[i].model＝插件侧 fail-early 辅钉＝主钉归 C1 注册
校验器沿契约 §五 K-6＝本装载器只查字符串等同＋非空＋闭集形状，禁查引擎词表）。

漂移校验（port 对表/enabled 映射等价律/六键对 watch 段合成分）＝降格不阻塞＝
只归因（print-once＋事件行），现腿保服务。
"""
import json
import os
import threading
import time

HERE = os.path.dirname(os.path.abspath(__file__))
DECLARATION_PATH = os.environ.get(
    "GATEWAY_DECLARATION", os.path.join(HERE, "plugin_declaration.json"))

CONTRACT_ID = "backend-plugin/v3"  # 三处一体第三钉（rev-OBSFACE 2026-12-15＝契约 v2→v3＝observability 段扩可选键 source_face＝门内只读路路径面值指针＝向后兼容超集；三钉同源机检＝tests/selftest_plugin_registry.py G-C1 格＝OPS-1215-CONTRACTID-RETRO C-1 整改腿）

# 顶层闭集白名单＝契约八字段＋白纸附挂节六枚（随修注① 黄①＝rev-EXPVIZ 刀一
# 扩名分一枚 status_exposure＝ADR-EXPVIZ-vport暴露面裁定-20261216 §四.5＝
# 插件自持装载面消费＝内核零消费＝不入契约闭集＝零契约滚更义务沿 face_values 先例；
# rev-SWITCHCTRL 再扩一枚 split_switch＝TK-UNIGW-SWITCHCTRL-20261217-1 条目35
# 白纸「开关真源在申报面（config 插件申报段布尔）」＝同形制插件自持装载面消费＝
# 内核 plugin_registry.validate 零顶层野键闸零触＝零契约滚更义务＝租约扩目经
# 主理裁 HU-SWITCHCTRL-1 甲案在册）
REQUIRED_FIELDS = ("plugin_id", "domain", "engine", "business_gate",
                   "observability", "metering", "guard_entries",
                   "env_profile_deps")
# rev-REGCONSUME（TK-UNIGW-REGCONSUME-20261217-1 §②-3）＝再扩一枚 registry_paths
# ＝每受管实例注册表路径申报节（读腿 registry_face.declared_paths 消费＝码面零
# 路径字面硬律的申报面载体）＝同形制插件自持装载面消费＝内核 plugin_registry.
# validate 零顶层野键闸零触＝零契约滚更义务＝租约扩目经主理裁 HU-REGCONSUME-1
# 甲案在册（leases.jsonl lease_amend 笔）
# rev-CONDCACHE（TK-FEAT-CONDCACHE-20261218-1 裁定二＋rev-2 C-1·J-1 甲案＋S-5
# 租约扩目主理已裁）＝再扩两枚 cond_cache／cond_cache_cap＝跨会话输入 hash 缓存
# 命中机制·载体一（ComfyUI cond 桥）总闸＋容量配置项（＝J-1 甲案先例三件套沿
# split_switch/registry_paths 同形制＝插件自持装载面消费＝内核 plugin_registry.
# validate 零顶层野键闸零触＝零契约滚更义务；开关与容量两节正交＝cond_cache.
# value 总闸缺省 false 出厂零流量、cond_cache_cap.value 缺省 0＝自动派生态）
# rev-REFLATENT（TK-FEAT-REFLATENT-20261218-1 裁定四面·§②-3 写面＝沿 S-5 租约
# 扩目先例同形制白纸在册）＝再扩两枚 reflatent_cache／reflatent_cache_cap＝
# 跨会话输入 hash 缓存命中机制·载体二（参考素材输入面 VAE-encode latent）总闸
# ＋容量配置项（规格件 §12 附挂节名册预宣兑现＝同形制插件自持装载面消费＝内核
# plugin_registry.validate 零顶层野键闸零触＝零契约滚更义务；开关与容量两节
# 正交＝reflatent_cache.value 总闸缺省 false 出厂零流量（G-L7）、
# reflatent_cache_cap.value 缺省 0＝自动派生态）
# rev-DITOUT（TK-FEAT-DITOUT-20261219-1 裁定五·§②-3 写面＝沿 S-5 租约扩目
# 先例同形制白纸在册）＝再扩两枚 ditout_cache／ditout_cache_cap＝跨会话输入
# hash 缓存命中机制·载体三（D→V 桥面扣押 DiT 采样段产出物跨请求保温）总闸
# ＋容量配置项（规格件 §12 附挂节名册预宣兑现＝同形制插件自持装载面消费＝
# 内核 plugin_registry.validate 零顶层野键闸零触＝零契约滚更义务；开关与
# 容量两节正交＝ditout_cache.value 总闸缺省 false 出厂零流量（J-1 甲案＝
# G-D4）、ditout_cache_cap.value 缺省 0＝自动派生态）
# rev-P5GATE（TK-FEAT-P5GATE-20261219-1 §②-4·J-4 甲落裁＝沿 S-5 租约扩目
# 先例同形制白纸在册）＝再扩一枚 samecard_gate＝Pro5000 同卡对门面互斥闸
# 总闸（派发侧「同 uuid 上 D 段工作 × 非 D 段工作」互斥顺延闸·开关形制＝
# 沿 ditout_cache/split_switch 同形制插件自持装载面消费＝内核 plugin_registry.
# validate 零顶层野键闸零触＝零契约滚更义务；value 出厂 false＝装载零行为差
# ＝开闸＝value→true 另笔沿 CACHEON/DITOUTON 开闸案型）
# rev-REGISTRY-SYNC（TK-FEAT-REGISTRY-SYNC-20261225-1 §②-3·订正 v2 必补②）＝
# 再扩一枚 sync_caller_ips＝注册表同步受理面 POST /comfy/admin/registry-sync
# 的 handler 内 UA∧IP 合取硬门源 IP 名单（申报面自持消费＝内核零消费·
# plugin_registry.validate 零顶层野键闸零触＝零契约滚更义务·沿 registry_paths
# 扩目先例同形制；与内核 config key_snapshot_source_ips 两本账分立·禁互相引用；
# 节缺位＝缺省态合法·消费腿 _sync_caller_ips_face fail-closed 恒拒 403·缺位不猜）
DECLARATION_ATTACHMENTS = ("contract", "strategy_refs", "face_values",
                           "launch_flags_mirror", "status_exposure",
                           "split_switch", "registry_paths",
                           "cond_cache", "cond_cache_cap",
                           "reflatent_cache", "reflatent_cache_cap",
                           "ditout_cache", "ditout_cache_cap",
                           "samecard_gate", "sync_caller_ips")
TOP_CLOSED_SET = frozenset(REQUIRED_FIELDS + DECLARATION_ATTACHMENTS)

# guard_entries[i] 16 键闭集＝watch-guard/v0 §2 引用制照登（不缩列不重列）
GUARD_KEYS = ("name", "port", "launch", "grace_s", "cooldown_s", "wait_for",
              "stabilize_s", "wait_timeout_s", "dep_timeout_action",
              "family", "watch_url", "enabled", "use", "role", "model")
DEP_TIMEOUT_ACTIONS = ("hold", "launch")

# face_values 节四枚报文面值名分（票 §二-T3 白纸附加面）
# face_values 节四枚报文面值名分（票 §二-T3 白纸附加面）＝键名沿册（票面
# 裁定五刀二载荷②白纸＝只滚面值 "comfyui-split-facade"→"comfyui-split"＝
# 键名 facade_kind 零动＝三处一体律申报件/config 镜像零触面保持）
FACE_VALUE_KEYS = ("engine", "domain_value", "facade_kind", "bench_id")

# business_gate 键闭集＝契约 v2（rev-CTKEYS 四枚＋rev-BHANDLER 滚五枚＝
# route_prefixes/method_scope 必填＋gate_target/gate_serve/gate_kind 可选；
# 与内核主钉 plugin_registry.BG_KEYS_CLOSED 同势＝J-1 甲插件侧辅钉随迁＝
# 形状闸/伴随律主钉归内核装载腿＝本面只查键闭集形状＋gate_kind 二值辅钉）
BG_KEYS_CLOSED = frozenset(
    ("route_prefixes", "method_scope", "gate_target", "gate_serve", "gate_kind"))
GATE_KIND_CLOSED = ("url", "handler")   # 面值二值辅钉（fail-early＝主钉归内核）

# ---- rev-BHANDLER S-2 装载腿运行环境自申报面（选型 1 主理批形 2026-12-15）----
# 插件运行时（split_gateway start_runtime）import 时冷读 env.py 三键＋启动参数＝
# 插件自持环境事实（值归插件＝内核装载腿零解释＝只 setdefault 注入＋直递
# start_runtime）＝不落契约申报 JSON（契约 v2 只加 gate_kind＝票面白纸）＝不落
# config 键（内核零第二参数源）。形制＝模块常量＝插件侧改环境＝改本件随票滚。
# 迁址登记（TK-MAINT-DATA-SEMANTIC-SPLIT-20261225-1）：运行态 data/comfy-split-leg/
# → .work/comfy-split-leg/、本机档案 → 仓根 gateway_profile.json（data/ 一级
# 已随 TK-STRUCT-DATA-DISSOLVE-20261230-1 data/ 分流消亡删除）；只换值不删键。
RUNTIME_ENV = {
    "COMFY_ROOT": "C:/Work/ComfyUI-cu130/ComfyUI",
    "GATEWAY_WORK": "C:/Work/Projects/token-ledger-proxy/.work/comfy-split-leg",
    "GATEWAY_PROFILE": "C:/Work/Projects/token-ledger-proxy/gateway_profile.json",
    "PYTHONUNBUFFERED": "1",
}
RUNTIME_ARGS = {"host": "127.0.0.1", "port": None, "role": "local-split"}
# port None＝runtime 形制不建 TCPSite＝端口键无绑定对象＝虚拟口身份归申报
# gate_target（内核门表面值）＝零真实监听口＝B 案裁语面值载体。

_DECL_LOCK = threading.Lock()   # 本装载面 last-good _holder 锁（装载腿专属；
                                # 事件账写入锁归 event_writer 侧＝零共锁沿三锁各族律）
_LAST_GOOD = None               # (path, (mtime_ns, size), decl|None)
_DRIFT_STAMP = None             # print-once 族沿 _DEGRADE_STAMP 先例形制


class DeclarationShapeError(ValueError):
    pass


def _nonempty_str(v):
    return isinstance(v, str) and v.strip() != ""


def check_shape(decl):
    """契约闭集形状律＝J1 断言族（落件整拒面）＋同值律辅钉。

    返回 errors: list[str]＝空＝形状过关。只查字符串等同/枚举域内/闭集/非空/
    `_id` 后缀制字段形制，禁查引擎词表合法性（契约 §五 K-6 校验器纪律）。
    """
    errors = []
    if not isinstance(decl, dict):
        return ["申报件顶层不是对象"]
    # 顶层闭集零野键（白名单＝八字段＋四附挂节）
    wild = set(decl) - TOP_CLOSED_SET
    if wild:
        errors.append("顶层野键 %s" % sorted(wild))
    for f in REQUIRED_FIELDS:
        if f not in decl:
            errors.append("缺契约字段 %s" % f)
    if "contract" in decl and decl["contract"] != CONTRACT_ID:
        errors.append("contract 附挂节面值应 %s，得 %r"
                      % (CONTRACT_ID, decl.get("contract")))
    # domain 类级枚举（LEVELS 两层律＝类级只 llm|mmd）
    if decl.get("domain") not in ("llm", "mmd"):
        errors.append("domain 应 ∈ {llm,mmd}，得 %r" % decl.get("domain"))
    # engine 引擎级具名＝非空字符串（禁查词表＝词表自洽归插件自持）
    if not _nonempty_str(decl.get("engine")):
        errors.append("engine 应非空具名字符串，得 %r" % decl.get("engine"))
    # business_gate 五键闭集（契约 v2＝rev-CTKEYS＋rev-BHANDLER＝与内核主钉
    # plugin_registry.BG_KEYS_CLOSED 同势＝J-1 甲插件侧随迁；可选键形状律/
    # 伴随律主钉归内核装载腿＝本装载器自限只查闭集＋非空＋gate_kind 二值辅钉＝
    # 禁查 URL 形制＝零扩面）
    bg = decl.get("business_gate")
    if not isinstance(bg, dict):
        errors.append("business_gate 应对象")
    else:
        if set(bg) - BG_KEYS_CLOSED:
            errors.append("business_gate 键闭集应 ⊆ {route_prefixes,method_scope,"
                          "gate_target,gate_serve,gate_kind}，得 %s" % sorted(bg))
        rp = bg.get("route_prefixes")
        if not (isinstance(rp, list) and rp and all(_nonempty_str(x) for x in rp)):
            errors.append("route_prefixes 应非空字符串数组")
        if not _nonempty_str(bg.get("method_scope")):
            errors.append("method_scope 应非空字符串")
        for k in ("gate_target", "gate_serve"):
            if k in bg and not _nonempty_str(bg[k]):
                errors.append("business_gate.%s 在场应非空字符串" % k)
        if "gate_kind" in bg and bg["gate_kind"] not in GATE_KIND_CLOSED:
            errors.append("business_gate.gate_kind 应 ∈ {url,handler}，得 %r"
                          % (bg["gate_kind"],))
        if bg.get("gate_kind") == "handler" and "gate_serve" in bg:
            errors.append("business_gate.gate_serve 在 gate_kind=handler 模式"
                          "缺位即终态（携键＝孤立承载键＝rev-BHANDLER 伴随律）")
    # observability 段（section_id 唯一＋source/render_hint 非空＋
    # shape_policy_ref 可缺省＝契约 rev-CHECKOUT K-3 增补段）
    ob = decl.get("observability")
    seen_sections = set()
    if not isinstance(ob, list) or not ob:
        errors.append("observability 应非空数组")
    else:
        for i, sec in enumerate(ob):
            if not isinstance(sec, dict):
                errors.append("observability[%d] 应对象" % i)
                continue
            # rev-OBSFACE（契约 v2→v3）＝段键闭集扩可选键 source_face
            # （门内只读路路径面值＝非空字符串＝内核零解释只查形状＝K-6 律；
            # 与内核主钉 plugin_registry observability 形状闸同势＝J-1 甲
            # 插件侧辅钉随迁＝缺位＝纯元数据卡现势合法）
            # rev-PLUGSEM（TK-MON-PLUGSEM-20261222-1）＝段键闭集再扩两枚可选
            # 展示元数据键 value_key／value_unit＝fetch-frame 腿主数值位的
            # 声明驱动指针（键名面值与单位面值皆申报面词汇＝内核零解释）：
            # 零声明＝渲染侧现势序不变（向后兼容超集）；缺位则不携键、携则非空。
            # rev-PLUGCARD（TK-MON-PLUGCARD-20261222-1）＝段键闭集再扩三枚可选
            # 副行声明键 sub_rows／sub_port_byp／sub_port_key＝副行「三元组
            # 键序臂」的声明面词汇（键名/行序/旁路面皆申报面词汇＝内核零解释
            # 只查形状＝K-6 律）：零声明＝渲染侧现势序不变（向后兼容超集）。
            # 形状臂＝sub_rows 非空数组＋行对象 key 非空＋value 禁对象＋
            # sub_port_key 非空字符串（行内 key=="port" 时须有 sub_port_key
            # 或 value＝副行端口位两形制之一）；sub_port_byp 非空字符串。
            # 内核主钉 plugin_registry 零触（只查在场键形状不查野键＝新键
            # 天然合法＝票面禁动面合规）＝本辅钉扩闭集防 J-1 甲辅钉误判野键。
            # rev-SYMCARDS（TK-MON-PLUGCARD-SYMCARDS-20261223-1 §②-1）＝段键
            # 闭集再扩一枚可选段级静态键 backend＝后端名面值（卡面段①；申报
            # 面词汇零解释直出＝内核零解释 K-6 律）：缺省则不携键、携则非空
            # 字符串；行级 label/value_kind 两键形状臂随 sub_rows 臂段滚（下）。
            sec_keys = set(sec) - {"section_id", "source", "render_hint",
                                   "shape_policy_ref", "source_face",
                                   "value_key", "value_unit", "backend",
                                   "sub_rows", "sub_port_byp", "sub_port_key"}
            if sec_keys:
                errors.append("observability[%d] 野键 %s" % (i, sorted(sec_keys)))
            for k in ("section_id", "source", "render_hint"):
                if not _nonempty_str(sec.get(k)):
                    errors.append("observability[%d].%s 应非空字符串" % (i, k))
            if "shape_policy_ref" in sec and not _nonempty_str(
                    sec["shape_policy_ref"]):
                errors.append("observability[%d].shape_policy_ref 缺省则不携键、"
                              "携则非空" % i)
            if "source_face" in sec and not _nonempty_str(sec["source_face"]):
                errors.append("observability[%d].source_face 缺省则不携键、"
                              "携则非空字符串（契约 v3 rev-OBSFACE）" % i)
            # rev-PLUGCARD（TK-MON-PLUGCARD-20261222-1 §2.5）白纸留痕＝
            # source_face=/ext.json＝内核自有观察面入插件申报（主理人 L2 裁定
            # 2026-12-22·K-6 形状闸合法）：契约 K-6 律＝内核零解释只查形状
            # （source_face 只是路径面值字符串，内核不校验其归属）；/ext.json
            # 经同口（8080）可达＝fetch-frame 腿凭监控页现制 apiKey 可取。
            for k in ("value_key", "value_unit"):
                if k in sec and not _nonempty_str(sec[k]):
                    errors.append("observability[%d].%s 缺省则不携键、携则非空"
                                  "字符串（rev-PLUGSEM）" % (i, k))
            # rev-SYMCARDS（TK-MON-PLUGCARD-SYMCARDS-20261223-1 §②-1）＝段级
            # backend 键形状臂：缺省则不携键、携则非空字符串（后端名面值＝
            # 卡面段①；申报面词汇零解释直出）。
            if "backend" in sec and not _nonempty_str(sec["backend"]):
                errors.append("observability[%d].backend 缺省则不携键、携则非空"
                              "字符串（rev-SYMCARDS 段①后端名面值）" % i)
            if "value_key" in sec and "source_face" not in sec:
                errors.append("observability[%d].value_key 是 fetch-frame 腿的"
                              "取数指针伴随键＝source_face 缺位即孤立承载键" % i)
            # rev-PLUGCARD（TK-MON-PLUGCARD-20261222-1）＝副行三元组声明键
            # 形状臂（内核零解释只查形状＝K-6 律；键名/行序/旁路面皆申报面
            # 词汇）：sub_rows 非空数组＋行对象 key 非空字符串＋value 禁嵌套
            # （静态声明面值标量合法）＋box 非空字符串（点路径取数臂＝行值
            # 从响应子对象内直读）＋sub_port_key 非空字符串（跨面旁路臂）。
            # 行三臂互斥律＝value（静态声明如实标）／box（同源面点路径直读）
            # ／sub_port_key（跨面旁路读数）三选一：行携两臂即形制歧义。
            # rev-SYMCARDS（TK-MON-PLUGCARD-SYMCARDS-20261223-1 §②-1）＝行级
            # 两枚扩键随滚：label＝非空字符串对象标签面值（卡面段②③对象名·
            # 行内修饰键＝可与任意取数臂共存）；value_kind＝取数语义声明·
            # 闭集二值 live／estimate（面值本身不入渲染＝声明语义册词汇·
            # 内核零解释 K-6 律）；互斥律随滚为四臂——value_kind 与 value
            # 互斥（读数语义声明与静态面值两臂语义相斥＝行携两臂形制歧义
            # ＝形状闸拒）；取数臂计数＝value/box/sub_port_key/value_kind
            # 四臂至多携一＋label 任意。
            if "sub_rows" in sec:
                sr = sec["sub_rows"]
                if not isinstance(sr, list) or not sr:
                    errors.append("observability[%d].sub_rows 在场应非空数组" % i)
                else:
                    for j, row in enumerate(sr):
                        if not isinstance(row, dict):
                            errors.append("observability[%d].sub_rows[%d] 应对象"
                                          % (i, j))
                            continue
                        if not _nonempty_str(row.get("key")):
                            errors.append("observability[%d].sub_rows[%d].key "
                                          "应非空字符串" % (i, j))
                        if "value" in row and isinstance(row["value"], (dict, list)):
                            errors.append("observability[%d].sub_rows[%d].value "
                                          "禁嵌套结构（静态声明面值＝标量）" % (i, j))
                        if "box" in row and not _nonempty_str(row["box"]):
                            errors.append("observability[%d].sub_rows[%d].box "
                                          "在场应非空字符串" % (i, j))
                        if "sub_port_key" in row and not _nonempty_str(row["sub_port_key"]):
                            errors.append("observability[%d].sub_rows[%d].sub_port_key "
                                          "在场应非空字符串" % (i, j))
                        # rev-SYMCARDS 行级 label 形状臂（修饰键非取数臂）
                        if "label" in row and not _nonempty_str(row["label"]):
                            errors.append("observability[%d].sub_rows[%d].label "
                                          "缺省则不携键、携则非空字符串"
                                          "（rev-SYMCARDS 对象标签面值）" % (i, j))
                        # rev-SYMCARDS 行级 value_kind 形状臂（二值闭集）
                        if "value_kind" in row and (
                                not isinstance(row["value_kind"], str)
                                or row["value_kind"] not in ("live", "estimate")):
                            errors.append("observability[%d].sub_rows[%d].value_kind "
                                          "缺省则不携键、携则闭集二值 live/estimate"
                                          % (i, j))
                        arms = sum(1 for k in ("value", "box", "sub_port_key",
                                               "value_kind")
                                   if k in row)
                        if arms > 1:
                            errors.append("observability[%d].sub_rows[%d] 取数臂 "
                                          "value/box/sub_port_key/value_kind 应四选一"
                                          "（行携 %d 臂）" % (i, j, arms))
            if "sub_port_byp" in sec and not _nonempty_str(sec["sub_port_byp"]):
                errors.append("observability[%d].sub_port_byp 缺省则不携键、"
                              "携则非空字符串（rev-PLUGCARD 旁路面面值）" % i)
            sid = sec.get("section_id")
            if _nonempty_str(sid):
                if sid in seen_sections:
                    errors.append("section_id 重复 %r" % sid)
                seen_sections.add(sid)
    # metering 接口③a＝行制语义册具名指针（row_semantics＝描述性附挂节＝
    # 票 §一-1.5 词汇登记面不落行为）
    mt = decl.get("metering")
    if not isinstance(mt, dict):
        errors.append("metering 应对象")
    else:
        if not _nonempty_str(mt.get("row_schema_id")):
            errors.append("metering.row_schema_id 应非空具名")
        mt_wild = set(mt) - {"row_schema_id", "row_semantics"}
        if mt_wild:
            errors.append("metering 段野键 %s" % sorted(mt_wild))
        if "row_semantics" in mt and not isinstance(mt["row_semantics"], dict):
            errors.append("metering.row_semantics 应描述性对象")
    # guard_entries 复数数组（契约 K-1①）逐条 16 键闭集（黄④＝段内零附加字段）
    ge = decl.get("guard_entries")
    if not isinstance(ge, list) or not ge:
        errors.append("guard_entries 应非空数组（复数＝一插件多受守实例）")
    else:
        for i, g in enumerate(ge):
            if not isinstance(g, dict):
                errors.append("guard_entries[%d] 应对象" % i)
                continue
            if set(g) != set(GUARD_KEYS):
                errors.append("guard_entries[%d] 应严格 16 键闭集，缺 %s 野 %s"
                              % (i, sorted(set(GUARD_KEYS) - set(g)),
                                 sorted(set(g) - set(GUARD_KEYS))))
                continue
            if not _nonempty_str(g.get("name")):
                errors.append("guard_entries[%d].name 必填非空（外部拉方账键禁漂）" % i)
            port = g.get("port")
            if not (isinstance(port, int) and 1 <= port <= 65535):
                errors.append("guard_entries[%d].port 应 int 1-65535" % i)
            launch = g.get("launch")
            if not (isinstance(launch, dict)
                    and set(launch) == {"cmd", "cwd"}
                    and isinstance(launch.get("cmd"), list) and launch["cmd"]
                    and all(_nonempty_str(x) for x in launch["cmd"])
                    and _nonempty_str(launch.get("cwd"))):
                errors.append("guard_entries[%d].launch 应 {cmd:非空字符串数组,"
                              "cwd:非空字符串}" % i)
            if not (isinstance(g.get("grace_s"), (int, float))
                    and 1.0 <= g["grace_s"] <= 3600.0):
                errors.append("guard_entries[%d].grace_s 应 1.0-3600.0" % i)
            if not (isinstance(g.get("cooldown_s"), (int, float))
                    and 1.0 <= g["cooldown_s"] <= 3600.0):
                errors.append("guard_entries[%d].cooldown_s 应 1.0-3600.0" % i)
            if g.get("wait_for") is not None and not (
                    isinstance(g["wait_for"], int) and 1 <= g["wait_for"] <= 65535):
                errors.append("guard_entries[%d].wait_for 应缺位 None 或 int"
                              " 1-65535" % i)
            if not (isinstance(g.get("stabilize_s"), (int, float))
                    and 0.0 <= g["stabilize_s"] <= 3600.0):
                errors.append("guard_entries[%d].stabilize_s 应 0.0-3600.0" % i)
            if not (isinstance(g.get("wait_timeout_s"), (int, float))
                    and 1.0 <= g["wait_timeout_s"] <= 3600.0):
                errors.append("guard_entries[%d].wait_timeout_s 应 1.0-3600.0" % i)
            if g.get("dep_timeout_action") not in DEP_TIMEOUT_ACTIONS:
                errors.append("guard_entries[%d].dep_timeout_action 闭集 hold/"
                              "launch" % i)
            for k in ("family", "watch_url", "use", "role", "model"):
                if g.get(k) is not None and not _nonempty_str(g[k]):
                    errors.append("guard_entries[%d].%s 应缺位 None 或非空字符串"
                                  % (i, k))
            if g.get("enabled") not in (0, 1):
                errors.append("guard_entries[%d].enabled 应 0/1（映射等价律沿"
                              "契约 K-1①注）" % i)
            # 同值律辅钉（K-6 插件侧 fail-early＝只查字符串等同）
            if g.get("model") is not None and g.get("model") != decl.get("engine"):
                errors.append("guard_entries[%d] 同值律破＝engine %r != model %r"
                              % (i, decl.get("engine"), g.get("model")))
        # name 唯一（注册表/账键面＝自持命名空间禁漂）
        names = [g.get("name") for g in ge if isinstance(g, dict)]
        if len(names) != len(set(names)):
            errors.append("guard_entries name 重复")
    # env_profile_deps 字符串数组（只读引用档案键名）
    ed = decl.get("env_profile_deps")
    if not (isinstance(ed, list) and ed and all(_nonempty_str(x) for x in ed)):
        errors.append("env_profile_deps 应非空字符串数组")
    # 附挂节形状（描述性＝不落行为）
    if "face_values" in decl:
        fv = decl["face_values"]
        if not isinstance(fv, dict) or not all(
                _nonempty_str(fv.get(k)) for k in FACE_VALUE_KEYS):
            errors.append("face_values 节应对象且含四枚非空面值 %s"
                          % list(FACE_VALUE_KEYS))
    if "launch_flags_mirror" in decl:
        lm = decl["launch_flags_mirror"]
        if not isinstance(lm, dict) or not all(
                isinstance(v, list) and all(_nonempty_str(x) for x in v)
                for v in lm.values()):
            errors.append("launch_flags_mirror 节应 {name: 旗标字符串数组}")
    # rev-EXPVIZ 刀一（ADR-EXPVIZ §四.5）＝status_exposure 附挂节形状闸：
    # 节在场应对象、expose 在场应字符串数组（携则非空元素）；节缺位＝缺省态
    # ＝零实例身份外露（不携键合法）。name 命中校验＝降格臂不整拒＝
    # check_exposure_face fail-open 族（不命中该元素降格不采＋print-once 归因）。
    if "status_exposure" in decl:
        se = decl["status_exposure"]
        if not isinstance(se, dict):
            errors.append("status_exposure 节应对象（ADR-EXPVIZ §四.5）")
        elif "expose" in se and not (
                isinstance(se["expose"], list)
                and all(_nonempty_str(x) for x in se["expose"])):
            errors.append("status_exposure.expose 应字符串数组（携则非空元素）")
    # rev-SWITCHCTRL（TK-UNIGW-SWITCHCTRL-20261217-1 条目35）＝split_switch
    # 附挂节形状闸：节在场应对象、value 在场应布尔（严格 bool＝int/字符串
    # 拒＝禁真值性猜值沿册）；节缺位/value 缺位＝缺省态（消费腿 _split_switch_face
    # 缺省 False＋一行归因＝缺位不猜）。写面 h_admin_switch 唯一在册写手＝
    # 原子写整节 {"value": true|false}。
    if "split_switch" in decl:
        sw = decl["split_switch"]
        if not isinstance(sw, dict):
            errors.append("split_switch 节应对象（条目35 申报面真源）")
        elif "value" in sw and not isinstance(sw["value"], bool):
            errors.append("split_switch.value 应布尔，得 %r" % (sw["value"],))
    # rev-CONDCACHE（TK-FEAT-CONDCACHE-20261218-1 裁定二＋rev-2 C-1·J-1 甲案
    # 先例随滚）＝cond_cache／cond_cache_cap 附挂节形状闸（沿 split_switch
    # 形状闸逐字同制）：节在场应对象；cond_cache.value 在场应布尔（严格 bool＝
    # int/字符串拒＝禁真值性猜值沿册）；cond_cache_cap.value 在场应非负整数
    # （0 合法＝自动派生态＝内核 §5.2 缺省派生；bool 拒、负值/非整数拒＝禁真值
    # 性猜值沿册）。节缺位/value 缺位＝缺省态合法（消费腿 cond_cache_switch_face
    # 缺省 False／cond_cache_cap_face 缺省 0＝自动派生＋一行归因＝缺位不猜）＝
    # 开关与容量两节正交＝开关 false 时 cap 面值零效力（出厂零流量语义不动摇）。
    if "cond_cache" in decl:
        cc = decl["cond_cache"]
        if not isinstance(cc, dict):
            errors.append("cond_cache 节应对象（J-1 甲案 申报面真源）")
        elif "value" in cc and not isinstance(cc["value"], bool):
            errors.append("cond_cache.value 应布尔，得 %r" % (cc["value"],))
    if "cond_cache_cap" in decl:
        cap = decl["cond_cache_cap"]
        if not isinstance(cap, dict):
            errors.append("cond_cache_cap 节应对象（rev-2 C-1 容量配置项）")
        elif "value" in cap and (isinstance(cap["value"], bool)
                                 or not isinstance(cap["value"], int)
                                 or cap["value"] < 0):
            errors.append("cond_cache_cap.value 应非负整数（0＝自动派生），"
                          "得 %r" % (cap["value"],))
    # rev-REFLATENT（TK-FEAT-REFLATENT-20261218-1 §②-3·规格件 §12 附挂节名册
    # 预宣兑现）＝reflatent_cache／reflatent_cache_cap 附挂节形状闸（沿
    # cond_cache／split_switch 形状闸逐字同制）：节在场应对象；
    # reflatent_cache.value 在场应布尔（严格 bool＝int/字符串拒＝禁真值性
    # 猜值沿册）；reflatent_cache_cap.value 在场应非负整数（0 合法＝自动
    # 派生态＝内核 §5.2 缺省派生；bool 拒、负值/非整数拒＝禁真值性猜值沿册）。
    # 节缺位/value 缺位＝缺省态合法（消费腿 reflatent_switch_face 缺省 False／
    # reflatent_cap_face 缺省 0＝自动派生＋一行归因＝缺位不猜）＝开关与容量
    # 两节正交＝开关 false 时 cap 面值零效力（出厂零流量语义不动摇）。
    if "reflatent_cache" in decl:
        rl = decl["reflatent_cache"]
        if not isinstance(rl, dict):
            errors.append("reflatent_cache 节应对象（载体二总闸 申报面真源）")
        elif "value" in rl and not isinstance(rl["value"], bool):
            errors.append("reflatent_cache.value 应布尔，得 %r" % (rl["value"],))
    if "reflatent_cache_cap" in decl:
        rcap = decl["reflatent_cache_cap"]
        if not isinstance(rcap, dict):
            errors.append("reflatent_cache_cap 节应对象（载体二容量配置项）")
        elif "value" in rcap and (isinstance(rcap["value"], bool)
                                  or not isinstance(rcap["value"], int)
                                  or rcap["value"] < 0):
            errors.append("reflatent_cache_cap.value 应非负整数（0＝自动派生），"
                          "得 %r" % (rcap["value"],))
    # rev-DITOUT（TK-FEAT-DITOUT-20261219-1 裁定五·§②-3）＝ditout_cache／
    # ditout_cache_cap 附挂节形状闸（沿 cond_cache／reflatent_cache／
    # split_switch 形状闸逐字同制）：节在场应对象；ditout_cache.value 在场
    # 应布尔（严格 bool＝int/字符串拒＝禁真值性猜值沿册）；ditout_cache_cap.
    # value 在场应非负整数（0 合法＝自动派生态＝内核 §5.2 缺省派生；bool 拒、
    # 负值/非整数拒＝禁真值性猜值沿册）。节缺位/value 缺位＝缺省态合法（消费
    # 腿 ditout_switch_face 缺省 False／ditout_cap_face 缺省 0＝自动派生＋
    # 一行归因＝缺位不猜）＝开关与容量两节正交＝开关 false 时 cap 面值零效力
    # （出厂零流量语义不动摇）。
    if "ditout_cache" in decl:
        dt = decl["ditout_cache"]
        if not isinstance(dt, dict):
            errors.append("ditout_cache 节应对象（载体三总闸 申报面真源）")
        elif "value" in dt and not isinstance(dt["value"], bool):
            errors.append("ditout_cache.value 应布尔，得 %r" % (dt["value"],))
    if "ditout_cache_cap" in decl:
        dcap = decl["ditout_cache_cap"]
        if not isinstance(dcap, dict):
            errors.append("ditout_cache_cap 节应对象（载体三容量配置项）")
        elif "value" in dcap and (isinstance(dcap["value"], bool)
                                  or not isinstance(dcap["value"], int)
                                  or dcap["value"] < 0):
            errors.append("ditout_cache_cap.value 应非负整数（0＝自动派生），"
                          "得 %r" % (dcap["value"],))
    # rev-P5GATE（TK-FEAT-P5GATE-20261219-1 §②-4·J-4 甲）＝samecard_gate
    # 附挂节形状闸（沿 ditout_cache／split_switch 形状闸逐字同制）：节在场
    # 应对象；samecard_gate.value 在场应布尔（严格 bool＝int/字符串拒＝禁真值性
    # 猜值沿册）。节缺位/value 缺位＝缺省态合法（消费腿 samecard_switch_face
    # 缺省 False＝出厂零挂＋一行归因＝缺位不猜）。
    if "samecard_gate" in decl:
        scg = decl["samecard_gate"]
        if not isinstance(scg, dict):
            errors.append("samecard_gate 节应对象（同卡对互斥闸总闸 申报面真源）")
        elif "value" in scg and not isinstance(scg["value"], bool):
            errors.append("samecard_gate.value 应布尔，得 %r" % (scg["value"],))
    # rev-REGCONSUME（TK-UNIGW-REGCONSUME-20261217-1 §②-3·HU-REGCONSUME-1
    # 甲案两笔之二）＝registry_paths 附挂节形状闸（形状沿 split_switch/
    # status_exposure 附挂节形制＝只查形状不查路径存在性＝禁查引擎词表同款
    # K-6 律＝路径可指向未挂载载体＝装载面 declared_paths 现读缺位自具名拒）：
    # 节在场应对象、instances 应非空数组、条目应 {name:非空串, models:非空串
    # [必], local?:非空串, vram_gb?:数值}；vram_gb 严格数值（bool 拒＝禁真值性
    # 猜值沿册）。节缺位＝缺省态合法（读腿具名 registry_path_unset＝缺位不猜）。
    if "registry_paths" in decl:
        rp = decl["registry_paths"]
        if not isinstance(rp, dict):
            errors.append("registry_paths 节应对象（§②-3 申报面真源）")
        else:
            rpw = set(rp) - {"instances"}
            if rpw:
                errors.append("registry_paths 段野键 %s" % sorted(rpw))
            insts = rp.get("instances")
            if not (isinstance(insts, list) and insts):
                errors.append("registry_paths.instances 应非空数组")
            else:
                seen_names = set()
                for i, e in enumerate(insts):
                    if not isinstance(e, dict):
                        errors.append("registry_paths.instances[%d] 应对象" % i)
                        continue
                    if set(e) - {"name", "models", "local", "vram_gb"}:
                        errors.append("registry_paths.instances[%d] 野键 %s"
                                      % (i, sorted(set(e)
                                                   - {"name", "models", "local",
                                                      "vram_gb"})))
                    if not _nonempty_str(e.get("name")):
                        errors.append("registry_paths.instances[%d].name"
                                      " 应非空字符串" % i)
                    if not _nonempty_str(e.get("models")):
                        errors.append("registry_paths.instances[%d].models"
                                      " 应非空字符串（注册表基路径）" % i)
                    if "local" in e and not _nonempty_str(e["local"]):
                        errors.append("registry_paths.instances[%d].local"
                                      " 缺省则不携键、携则非空字符串" % i)
                    vg = e.get("vram_gb")
                    if "vram_gb" in e and (isinstance(vg, bool)
                                           or not isinstance(vg, (int, float))):
                        errors.append("registry_paths.instances[%d].vram_gb"
                                      " 缺省则不携键、携则数值（bool 拒）" % i)
                    nm = e.get("name")
                    if _nonempty_str(nm):
                        if nm in seen_names:
                            errors.append("registry_paths.instances name"
                                          " 重复 %r" % nm)
                        seen_names.add(nm)
    # rev-REGISTRY-SYNC（TK-FEAT-REGISTRY-SYNC-20261225-1 §②-3）＝
    # sync_caller_ips 附挂节形状闸：节在场应非空字符串数组、逐元素应精确
    # IPv4 形制（字符串、非空、点分四段数值 0-255、禁 CIDR `/`、禁通配）；
    # 节缺位＝缺省态合法（消费腿 fail-closed 恒拒·缺位不猜）。isinstance
    # 守卫先行（ipaddress.ip_address 对非字符串抛 ValueError 家族）。
    if "sync_caller_ips" in decl:
        sci = decl["sync_caller_ips"]
        if not isinstance(sci, list) or not sci:
            errors.append("sync_caller_ips 节在场应非空字符串数组")
        else:
            for i, x in enumerate(sci):
                ok = False
                if isinstance(x, str) and "/" not in x and "*" not in x:
                    try:
                        import ipaddress
                        ok = isinstance(ipaddress.ip_address(x),
                                        ipaddress.IPv4Address)
                    except Exception:
                        ok = False
                if not ok:
                    errors.append("sync_caller_ips[%d] 应精确 IPv4 形制，"
                                  "得 %r" % (i, x))
    if not _nonempty_str(decl.get("plugin_id")):
        errors.append("plugin_id 应非空具名小写连字符")
    return errors


def load_declaration(hosts=None, event_writer=None):
    """装载＝形状预检＋装载＋last-good 保旧（F-4 族）＋漂移归因（降格不阻塞）。

    返回 (decl, drifts)：shape 失配＝整拒＝(last_good, drifts 含形状归因)；
    文件缺位＝(last_good, ["申报件缺位"])；形状过关＝装载（漂移只入 drifts）。
    hosts＝档案 hosts 列表（port 对表/enabled 映射等价律的漂移校验对象；
    缺位＝只跑形状面＝对表校验缺位不猜）。
    event_writer＝归因账写入回调（门面侧传 _profile_events_write＝复用现成账
    facade_profile_events.jsonl＝禁第二本账；缺省＝本装载器直写同文件自带锁）。
    """
    global _LAST_GOOD, _DRIFT_STAMP
    path = DECLARATION_PATH
    try:
        st = os.stat(path)
        guard = (st.st_mtime_ns, st.st_size)
    except Exception:
        guard = None
    cache = _LAST_GOOD
    if cache is not None and cache[0] == path and cache[1] == guard:
        return cache[2], (cache[3] or [])
    drifts = []
    decl = None
    try:
        with open(path, encoding="utf-8") as f:
            raw = json.load(f)
    except Exception as exc:
        drifts.append("申报件装载失败: %s" % str(exc)[:200])
        raw = None
    if raw is not None:
        shape_errors = check_shape(raw)
        if shape_errors:
            drifts.append("申报件形状被拒: %s" % "; ".join(shape_errors)[:300])
        else:
            decl = raw
            drifts.extend(check_guard_face(raw, hosts, full=True))
            # rev-EXPVIZ 刀一＝expose name 命中降格归因（fail-open 族＝只归因
            # 不阻塞＝与六键对表漂移同路 print-once＋事件账）
            drifts.extend(check_exposure_face(raw))
    if decl is None and cache is not None:
        decl = cache[2]      # last-good 保旧（F-4＝漂移/拒收不撤已装面）
    _LAST_GOOD = (path, guard, decl, drifts or None)
    if drifts and _DRIFT_STAMP != (path, guard, tuple(drifts)):
        print("[gateway] plugin declaration degraded %s: %s -- last-good kept, "
              "现腿照跑（F-4 降格不阻塞）" % (path, "; ".join(drifts)[:300]),
              flush=True)
        rec = {"ts": int(time.time()), "event": "plugin_declaration_drift",
               "path": path, "drifts": [d[:300] for d in drifts],
               "declared": bool(decl), "unlock_ref": "declaration_fix"}
        if event_writer is not None:
            event_writer(rec)
        else:
            _default_event_write(rec)
        _DRIFT_STAMP = (path, guard, tuple(drifts))
    elif not drifts:
        _DRIFT_STAMP = None
    return decl, drifts


_DEFAULT_EVENTS_LOCK = threading.Lock()


def _default_event_write(rec):
    """装载器独立运行面（测试/CLI）＝直写现成账 facade_profile_events.jsonl
    ＝复用文件不新建账；门面运行面由 event_writer 回调走门面侧锁。"""
    try:
        import env
        with _DEFAULT_EVENTS_LOCK:
            with open(os.path.join(env.work_dir(),
                                   "facade_profile_events.jsonl"),
                      "a", encoding="utf-8") as f:
                f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    except Exception as exc:
        print("[gateway] declaration drift ledger write failed: %s" % exc,
              flush=True)


def _port_of(url, default=0):
    try:
        from urllib.parse import urlparse
        return urlparse(url).port or default
    except Exception:
        return default


def _decl_enabled(g):
    return g.get("enabled") not in (0, False, "0", "false", "off")


def check_exposure_face(decl):
    """rev-EXPVIZ 刀一（ADR-EXPVIZ §四.5）＝status_exposure.expose name 命中
    校验＝降格臂不整拒：元素应命中 guard_entries[].name 集，不命中＝该元素
    降格不采＋归因（沿装载器 fail-open 族＝print-once 由 load_declaration
    归因面持）。只归因不阻塞＝消费腿（split_gateway._decl_expose_names）对
    不上的 name 天然零行。"""
    drifts = []
    if not isinstance(decl, dict):
        return drifts
    se = decl.get("status_exposure")
    if not isinstance(se, dict):
        return drifts
    ex = se.get("expose")
    if not isinstance(ex, list):
        return drifts
    names = {g.get("name") for g in decl.get("guard_entries", [])
             if isinstance(g, dict)}
    for x in ex:
        if _nonempty_str(x) and x not in names:
            drifts.append("status_exposure.expose 元素 %r 未命中 "
                          "guard_entries[].name 集（降格不采）" % x)
    return drifts


def check_guard_face(decl, hosts, full=False):
    """漂移校验面（票 §五 装载映射枝的机检腿）＝只归因不阻塞：

    ①port 对表＝申报 port ↔ 档案 hosts[].url port（缺位不猜＝无对表宿主＝漂移）；
    ②enabled 映射等价律（契约 K-1①注白纸＝enabled=0 ↔ watch.script 缺位整行
      不出）＝双向对表：申报 enabled=1 而档案 script 缺位＝漂移；申报 enabled=0
      而档案 script 在场＝漂移；
    ③六键对 watch 段合成分（full=True 时装载期直证＝name/port/launch.cmd/
      launch.cwd/grace_s/cooldown_s 与现腿合成分毫不差；缺位＝不猜＝漂移）。
    """
    drifts = []
    if not isinstance(decl, dict) or hosts is None:
        return drifts           # 对表面缺位＝不猜＝不产漂移（装载期如实标注）
    by_port = {}
    for h in hosts or []:
        if isinstance(h, dict):
            by_port.setdefault(_port_of(h.get("url", "")), h)
    for g in decl.get("guard_entries", []):
        name, port = g.get("name"), g.get("port")
        h = by_port.get(port)
        if h is None:
            drifts.append("申报条目 %s(port=%s) 档案无对表宿主" % (name, port))
            continue
        w = h.get("watch") or {}
        script = w.get("script")
        if _decl_enabled(g) and not script:
            drifts.append("条目 %s 申报 enabled=1 而档案 watch.script 缺位"
                          "（映射等价律＝应 enabled=0）" % name)
        if not _decl_enabled(g) and script:
            drifts.append("条目 %s 申报 enabled=0 而档案 watch.script 在场"
                          "（映射等价律反向）" % name)
        if full and script:
            expect = _compose_watch_row(h, w, port)
            got = _decl_watch_row(g)
            if got is not None and got != expect:
                drifts.append("条目 %s 申报六键与现腿合成分不咬合" % name)
    declared_ports = {g.get("port") for g in decl.get("guard_entries", [])
                      if isinstance(g, dict)}
    for port, h in by_port.items():
        w = h.get("watch") or {}
        if w.get("script") and port not in declared_ports:
            drifts.append("档案宿主 %s(port=%s) watch.script 在场而申报条目缺位"
                          % (h.get("name"), port))
    return drifts


def _compose_watch_row(h, w, port):
    """现腿合成分复演（形制沿 split_gateway.h_watchlist 现腿逐字节，
    含 ComSpec 缺省字面 `C://Windows//System32//cmd.exe` 的双斜杠面值原样）＝
    只读漂移校验用，不改现腿本体。"""
    cmd = [os.environ.get("ComSpec", r"C://Windows//System32//cmd.exe"),
           "/c", w.get("script")] + list(w.get("args", []))
    return {
        "name": "comfy-%s" % h.get("name"),
        "port": port,
        "launch": {"cmd": cmd,
                   "cwd": w.get("cwd") or os.path.dirname(w.get("script") or "")},
        "grace_s": w.get("grace_s", 300),
        "cooldown_s": w.get("cooldown_s", 30),
    }


def _decl_watch_row(g):
    """申报条目 → watchlist 载荷六键行（其余十字段不入载荷＝载荷键集现册不变＝
    切缝②/J4-b 钉＝watchlist 载荷归看护申报面、十字段随刀五上账）。"""
    if not isinstance(g, dict) or set(g) != set(GUARD_KEYS):
        return None
    launch = g.get("launch") or {}
    if not isinstance(launch.get("cmd"), list) or not launch["cmd"]:
        return None
    return {
        "name": g["name"],
        "port": g["port"],
        "launch": {"cmd": list(launch["cmd"]), "cwd": launch.get("cwd")},
        "grace_s": g["grace_s"],
        "cooldown_s": g["cooldown_s"],
    }


# rev-TERMDOM 刀二（TK-UNIGW-TERMDOM-20261215-1）＝watchlist_rows 申报回读腿退场：
# 唯一消费腿 h_watchlist（/watchlist 遮位死注册）随裁定五⑤清算退场＝本腿成死码＝
# AST 引用闭包现读零消费在册（_compose_watch_row/_decl_watch_row 仍被活腿
# check_guard_face S-6 申报消费腿持用＝留）。


def face_value(decl, key, fallback=None):
    """T3 容器面域字面→申报回读（face_values 节＝白纸附加面）。"""
    if not isinstance(decl, dict):
        return fallback
    fv = decl.get("face_values") or {}
    v = fv.get(key)
    return v if _nonempty_str(v) else fallback


if __name__ == "__main__":
    d, dr = load_declaration()
    print("declaration:", "LOADED" if d else "ABSENT/REJECTED")
    print("drifts:", dr)
