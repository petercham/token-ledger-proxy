#!/usr/bin/env python3
"""backend-plugin registry ground (TK-UNIGW-REG-20261213-1 S-1).

rev-BHANDLER（B-UNIGW-8188-HANDLER-20261215 S-2 码面）＝契约 v1→v2 随动（三处
一体之校验器处）＝business_gate 段滚五键闭集 {route_prefixes, method_scope,
gate_target, gate_serve, gate_kind}＋gate_kind 面值闭集二值形状闸（∈ {"url",
"handler"}＝缺省 "url"＝出集＝该申报条目 drop＝内核只查 ∈ 集零解释）＋伴随律
随滚＝gate_serve 在场要求 gate_target 在场 AND gate_kind ≠ "handler"（handler
模式携 serve＝孤立承载键＝drop 单条；url 模式伴随律逐字不变）。零 gate_kind＝
v1 形制继续合法（v2＝向后兼容超集＝现势逐字节对等）。

rev-CTKEYS（CT 扩键票 S-1 码面）＝契约 v0→v1 随动（三处一体之校验器处）＝
business_gate 段滚四键闭集 {route_prefixes, method_scope, gate_target,
gate_serve}（J-1 甲＝内核侧与插件侧严格闸同势＝集外未知键＝该申报条目 drop）＋
两可选键形状闸＝gate_target/gate_serve 在场＝非空字符串（strip 后非空）＋URL
面值带 scheme（形状层只查 scheme 前缀＝内核零解释＝不查端口值域/不查 host
白名单/不解析端口语义＝K-6 禁查词表律镜像＝内核不持端口名册）＋伴随律＝
gate_serve 在场要求 gate_target 在场（孤立承载键＝形状违规＝drop 单条）＝
坏形一律 drop 单条永不 raise（K-6 主钉同面＝校验器＝唯一收口闸）。
零两键＝v0 形制继续合法（v1＝向后兼容超集＝现势逐字节对等）。

本件＝注册收口点＝「三处一体」的校验器处（契约 §五 :74 变更纪律＝契约文档
docs/backend-plugin-contract.md（blob 878c3212…/88）＋本件＋守卫册
tests/selftest_plugin_registry.py＝字段增删必经票三处随动）。本票零改契约
文档＝字段集不变＝三处一体自动维持。

四腿（票 §S-1）：
  read_plugin_declarations    config 键 "backend_plugins" 热读（mtime 守卫缓存，
                              形制先例＝ledger_watchdog.py::read_guard_services
                              :344-373＋keyauth.py::KEYS_CACHE :182）；
  validate_plugin_declaration 申报最小集闭集形状校验（契约 §一 引用制照登＝
                              本件不复写契约正文＝只指不搬）；
  K-6 主钉（契约 §五 :75）    engine 非空＋对 guard_entries 每一元素
                              engine == entry.model 字符串等同；guard_entries
                              空数组＝只查 engine 非空；异值＝该申报 drop。
                              引擎名合法性永不校验：任何 "engine in {...}"
                              白名单式判定＝违「内核不解释语义册内容」律
                              （契约 §一 注）＝词表自洽归插件自持；
  load_declarations           形状预检＋装载＋last-good 保旧（F-4 族·漂移降格
                              不阻塞服务）：config 读失败/JSON 坏/顶层非列表＝
                              保留上一有效申报集＋stdout 一行归因，永不 raise
                              永不退出；单条坏申报＝drop 单条（沿
                              ledger_watchdog.py::_validate_guard_item drop 制
                              :271-341）。产物＝{plugin_id: decl} 有效集。

缺省零注册＝键缺位/键空列表＝有效集空＝现势逐字节对等（Q5 甲载体律＝config
键热读缺省；消费腿接线属后续票＝本票主链零触碰）。

import 面＝stdlib ∪ {paths}（沿 watchdog import 清单纯制 :78-87）；永不
import 任何 gateway 主链模块或插件代码（架构书 §七 红线＝docs/
unigw-architecture.md blob 185b1fc3…/48）。
"""
from __future__ import annotations

import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))          # gateway/
if HERE not in sys.path:
    sys.path.insert(0, HERE)                               # find paths.py (同目录小件)
import paths                                               # noqa: E402

CONTRACT_FACE = "backend-plugin/v3"   # 内核装载面认的契约面值（C-1 三钉同源机检第二钉＝OPS-1215-CONTRACTID-RETRO 整改腿＝内核零消费沿 §五 附挂节律＝面值只随三处一体票滚；rev-OBSFACE＝契约 v2→v3＝observability 段扩可选键 source_face＝向后兼容超集＝v0/v1/v2 形制申报继续合法·零滚更义务）
CONFIG_KEY = "backend_plugins"      # 票 §六 终裁甲＝与契约名族 backend-plugin/ 域前缀对称（C-2 面值滚正＝契约名族随版本滚＝域前缀不变）
DEFAULT_CONFIG_PATH = os.path.join(paths.PKG_DIR, "config.json")

PLUGIN_ID_RE = re.compile(r"^[a-z0-9][a-z0-9-]*$")         # 形状非名册
DOMAIN_CLOSED_SET = ("llm", "mmd")  # 类级选择器＝契约 §一 枚举行制＝形状闭集（非引擎名判定）

GATE_KIND_CLOSED = frozenset(("url", "handler"))   # rev-BHANDLER＝gate_kind 面值闭集二值（内核只查 ∈ 集＝零解释沿 K-6 镜像律）

# rev-CTKEYS（CT 扩键票 S-1）＝business_gate 键闭集滚四枚＋rev-BHANDLER（S-2）
# 滚五枚（契约 §一 闭集行＝J-1 甲＝内核侧与插件侧严格闸同势＝集外未知键＝该申报
# 条目 drop）。
BG_KEYS_CLOSED = frozenset(
    ("route_prefixes", "method_scope", "gate_target", "gate_serve", "gate_kind"))
# 形状层只查 scheme 前缀＋"://" 后非空白＝内核零解释（不查端口值域/不查 host
# 白名单/不解析端口语义＝K-6 禁查词表律镜像＝内核不持端口名册）。
URL_SCHEME_RE = re.compile(r"^[A-Za-z][A-Za-z0-9+.\-]*://[^\s]+$")


def _nonempty_str(value):
    return isinstance(value, str) and bool(value.strip())


def _url_face(value):
    """gate_target/gate_serve 形状闸＝strip 后非空字符串＋URL 面值带 scheme.

    只查形状层（scheme 令牌＋"://"＋其后非空白）＝端口/host/端口语义零解释。
    """
    return (isinstance(value, str) and bool(value.strip())
            and URL_SCHEME_RE.match(value.strip()) is not None)


def _string_list(value, allow_empty=True):
    return (isinstance(value, list) and (allow_empty or bool(value))
            and all(_nonempty_str(x) for x in value))


def validate_plugin_declaration(decl):
    """Shape check of ONE backend-plugin declaration (契约 §一 最小集).

    逐字段闭集形状＝顶层映射／plugin_id 非空字符串小写连字符形状／domain ∈
    闭集（契约枚举＝形状闭集）／engine 非空字符串／business_gate.route_prefixes
    非空字符串数组／observability 数组（元素＝section_id/source/render_hint
    非空字符串＋shape_policy_ref 可选字符串＝render_hint 值域枚举止于本面＝
    值域校验归 OBS 票容器，本票只查形状）／metering.row_schema_id 非空字符串／
    guard_entries 数组（元素＝存在级形状：对象＋name/port/launch{cmd,cwd}
    在场形制＝深度合法性归看护侧 _validate_guard_item＝两层各持不互侵）／
    env_profile_deps 字符串数组（键名存在性归 ENVFACT 键名册在场钉）。

    过闸＝返回该申报（dict）；任何缺件/坏形＝None（drop 该条）＝永不 raise。
    """
    if not isinstance(decl, dict):
        return None
    pid = decl.get("plugin_id")
    if not isinstance(pid, str) or not PLUGIN_ID_RE.match(pid.strip()):
        return None
    if decl.get("domain") not in DOMAIN_CLOSED_SET:
        return None
    engine = decl.get("engine")
    if not _nonempty_str(engine):
        return None
    gate = decl.get("business_gate")
    if not isinstance(gate, dict):
        return None
    if not _string_list(gate.get("route_prefixes"), allow_empty=False):
        return None
    # rev-CTKEYS＝四键闭集严格闸（J-1 甲＝与插件侧 plugin_declaration.py :92
    # 同款整拒＝集外未知键＝该条目 drop＝永不 raise）＋两可选键形状闸＋伴随律
    # （gate_serve 在场要求 gate_target 在场＝孤立承载键＝形状违规＝drop 单条）。
    # rev-BHANDLER＝闭集滚五枚＋gate_kind 面值二值闸（∈{"url","handler"}＝缺省
    # "url"＝出集 drop）＋伴随律随滚（kind="handler" 时 gate_serve 在场＝drop＝
    # handler 模式 serve 缺位即终态；url/缺省臂逐字不变）。
    if set(gate) - BG_KEYS_CLOSED:
        return None
    kind = gate.get("gate_kind", "url")
    if kind not in GATE_KIND_CLOSED:
        return None
    gt_present = "gate_target" in gate
    sv_present = "gate_serve" in gate
    if gt_present and not _url_face(gate.get("gate_target")):
        return None
    if sv_present:
        if not gt_present:                              # 伴随律＝孤立 gate_serve
            return None
        if kind == "handler":                           # rev-BHANDLER＝handler 模式携 serve＝孤立承载键
            return None
        if not _url_face(gate.get("gate_serve")):
            return None
    obs = decl.get("observability")
    if not isinstance(obs, list):
        return None
    for sec in obs:
        if not isinstance(sec, dict):
            return None
        if not all(_nonempty_str(sec.get(k))
                   for k in ("section_id", "source", "render_hint")):
            return None
        ref = sec.get("shape_policy_ref")
        if ref is not None and not isinstance(ref, str):
            return None
        # rev-OBSFACE（TK-UNIGW-OBSFACE-20261215-1 S-3＝契约 v2→v3 三处一体
        # 之校验器处）＝observability 段扩可选键 source_face＝键在场即非空
        # 字符串形状闸（门内路路径面值＝内核零解释＝不解析路径/不查路由在册
        # ＝K-6 律镜像；null/空串/非字符串＝非字符串形状＝该申报 drop 单条
        # 律沿册＝与插件侧 check_shape 同势 J-1 甲）＝缺位＝不携键＝段退化
        # 为纯元数据卡＝v2 及更早形制继续合法（向后兼容超集）。
        if "source_face" in sec and not _nonempty_str(sec["source_face"]):
            return None
        # rev-PLUGSEM（TK-MON-PLUGSEM-20261222-1＝插件卡「语义误读」直修）
        # ＝observability 段再扩两枚可选展示元数据键 value_key／value_unit
        # （fetch-frame 腿主数值位的声明驱动指针＝键名面值与单位面值皆申报面
        # 词汇＝内核零解释只查形状＝K-6 律镜像）：缺位则不携键、携则非空字符串；
        # 伴随律＝value_key 在场要求 source_face 在场（取数指针的伴随键＝孤立
        # 承载键＝形状违规＝drop 单条，沿 rev-BHANDLER gate_serve 伴随律同势）；
        # 零声明＝渲染侧现势序不变（向后兼容超集＝v2 及更早形制继续合法）。
        for k in ("value_key", "value_unit"):
            if k in sec and not _nonempty_str(sec[k]):
                return None
        if "value_key" in sec and "source_face" not in sec:
            return None
    metering = decl.get("metering")
    if not isinstance(metering, dict) or not _nonempty_str(metering.get("row_schema_id")):
        return None
    entries = decl.get("guard_entries")
    if not isinstance(entries, list):
        return None
    for ent in entries:
        if not isinstance(ent, dict):
            return None
        if not _nonempty_str(ent.get("name")):
            return None
        port = ent.get("port")
        if not isinstance(port, int) or isinstance(port, bool) \
                or not 1 <= port <= 65535:
            return None
        launch = ent.get("launch")
        if not isinstance(launch, dict):
            return None
        if not _string_list(launch.get("cmd"), allow_empty=False):
            return None
        if not _nonempty_str(launch.get("cwd")):
            return None
        # K-6 主钉（契约 §五 :75）＝engine 与 guard_entries[i].model 同事实
        # 双写＝字符串等同强制（禁漂移）；空数组不触此腿（上方 engine 非空已查）。
        # 引擎名合法性＝永不在此查（内核持引擎名册＝违契约 §一 注）。
        if ent.get("model") != engine:
            return None
    if not _string_list(decl.get("env_profile_deps")):
        return None
    return decl


_DECL_CACHE = None      # (path, mtime) -> raw list（热读守卫＝沿 KEYS_CACHE 形制）
_LAST_GOOD = None       # 上一有效 {plugin_id: decl}＝F-4 族 last-good 载体
_LAST_BAD_MARK = None   # (path, mtime) 已归因＝一行归因不刷屏（状态变更才一行）


def read_plugin_declarations(config_path=None):
    """config 键 backend_plugins 的热读原始列表（mtime 守卫＝未变零读零解析）.

    键缺位/键 None＝[]（缺省零注册＝现势逐字节对等）；读失败/JSON 坏/顶层非
    映射/键值非列表＝None（＝装载侧保旧信号；本函数自身永不 raise）。
    """
    global _DECL_CACHE
    path = os.path.abspath(os.path.expanduser(str(config_path or DEFAULT_CONFIG_PATH)))
    try:
        mtime = os.path.getmtime(path)
    except OSError:
        return None
    if _DECL_CACHE is not None and _DECL_CACHE[0] == path and _DECL_CACHE[1] == mtime:
        return _DECL_CACHE[2]
    try:
        with open(path, encoding="utf-8") as f:
            cfg = json.load(f)
    except (OSError, ValueError, TypeError, AttributeError):
        return None
    if not isinstance(cfg, dict):
        return None
    raw = cfg.get(CONFIG_KEY)
    if raw is None:
        out = []
    elif not isinstance(raw, list):
        return None
    else:
        out = list(raw)
    _DECL_CACHE = (path, mtime, out)
    return out


def load_declarations(config_path=None):
    """形状预检＋装载＋last-good 保旧（F-4 族）→ {plugin_id: decl} 有效集.

    每轮热读：config 读失败/JSON 坏/顶层非列表＝保留上一有效申报集＋stdout
    一行归因，永不 raise 永不退出＝漂移降格不阻塞服务；单条坏申报＝drop 单条
    （_validate_guard_item drop 制滚用）；plugin_id＝注册表主键＝后到重复 drop。
    """
    global _LAST_GOOD, _LAST_BAD_MARK
    path = os.path.abspath(os.path.expanduser(str(config_path or DEFAULT_CONFIG_PATH)))
    raw = read_plugin_declarations(path)
    if raw is None:
        try:
            mark = (path, os.path.getmtime(path))
        except OSError:
            mark = (path, None)
        if mark != _LAST_BAD_MARK:
            print("[plugin-registry] %s: unreadable config or %r not a list -> "
                  "keeping last-good declarations (%d plugin(s))"
                  % (path, CONFIG_KEY, len(_LAST_GOOD or {})), flush=True)
            _LAST_BAD_MARK = mark
        return dict(_LAST_GOOD or {})
    valid = {}
    dropped = []
    for i, decl in enumerate(raw):
        ent = validate_plugin_declaration(decl)
        if ent is None:
            dropped.append(i)
            continue
        pid = ent["plugin_id"].strip()
        if pid in valid:                 # 主键唯一＝后到重复 drop 单条
            dropped.append(i)
            continue
        valid[pid] = ent
    if dropped:
        print("[plugin-registry] %r: dropped declaration index %s "
              "(shape pre-check or K-6 pin; service never blocked)"
              % (CONFIG_KEY, dropped), flush=True)
    _LAST_GOOD = valid
    _LAST_BAD_MARK = None
    return dict(valid)
