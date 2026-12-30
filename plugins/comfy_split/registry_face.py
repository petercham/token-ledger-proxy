# -*- coding: utf-8 -*-
"""registry_face.py — 实例侧注册表直读腿（TK-UNIGW-REGCONSUME-20261217-1 刀一 §②-1）.

单一读腿＝注册数据唯一消费入口：其余文件（split_gateway 提交面/查询面/闸面）
只经本件读面取注册语义＝NAS 换载体（HTTP）时只动本枚件（票 §边界·读腿已抽象）。

载体＝文件直读（架构席会签件 §B 判定）：`models.yaml` ∪ `models.local.yaml`
现读＋(mtime_ns,size) 守卫装载器（_WEIGHTS_CACHE/_TIER_CACHE/_split_switch_face
装载器族同形制＝命中一次 os.stat 零开零解析＝热改下一读拍生效＝P-2 秒级机制面）；
不转存＝守卫缓存非镜像册（票三问②＝跨会话真状态全在实例侧文件，我方零状态镜像）；
不转义＝capabilities/aliases 词汇原样出入零翻译层（条目30/AC-4）。

合并语义＝W-1 对表值照登（对 RoundAbout 仓 gateway/registry.py loader 面现读
对表一次·读数随码新钉锁语义＝selftest_registry_consume R6 臂消费）：
  · `_merge_local_models`＝顶层键 local 浅覆盖（`models` 除外）；`models` 按名合并
    －local 新名＝追加·local 同名＝条目浅合并 {**基, **local}（只覆盖 local 写的键）；
  · `_load_device_overrides`＝device_weights.yaml 按工作流名替换权重文件名
    （node+set 逐条落模板 inputs·本件不校验权重存在性＝host 只 log.warning）；
  · `resolve_workflow_path`＝绝对路径原样／相对名先查 workflows.local/ 命中即用
    回落 workflows/（host BASE_DIR＝节点根＝models.yaml 同目录＝本件以注册表基
    路径所在目录为 base 对表）；
  · `build_workflow`＝effective = {defaults 中命中 bindings 者} ∪ values
    →逐键沿 bindings JSON 路径 set_path（严格：末跳必命中已存在键·失败静默＝
    host 只 log.warning 语义零变）；
  · vram 档位（vram.py select_tier）＝取「min_gb − 0.6 容差 ≤ 显存值」最大一档
    的非 min_gb 键作 defaults 地基（shared defaults.params < 档位 < params 声明
    default < 条目 defaults）；本仓零 torch（parity P2 import 闭集钉在册）＝
    显存取数走申报面 registry_paths.instances[].vram_gb 可选键值，缺位＝不猜＝
    档位臂零参与＝host「探不到显存」旁路同款（模板/声明自带值胜出）。
禁动面白纸＝本件对 RoundAbout 上游仓零写（只读零写＝我方只读不写白纸）。

路径来源＝plugin_declaration.json 申报段 registry_paths 节（每受管实例一枚注册表
路径值）——码面零路径字面（零端口字面硬律扩展具名）；缺位＝具名拒
`registry_path_unset`，禁猜路径、禁兜底默认路径。
"""
import copy
import json
import os
import threading

import yaml

# 装载器族形制（_WEIGHTS_CACHE 四槽先例＝(guard, doc|None, why|None)）：
#   guard＝逐申报条目 ((name, base_path, (mtime_ns,size)|None,
#                        local_path|None, (mtime_ns,size)|None), ...) 元组
#   state＝{"instances": {name: {"base": 注册表目录,
#                                "entries": {注册名: 条目 dict（合并后形制）},
#                                "shared": 顶层 defaults 段}}}
#   why＝None＝合法面；非 None＝异常态面值（unset/absent/parse/shape 归因）
_CACHE = None
_REJECT_STAMP = None        # print-once（_WEIGHTS_REJECT_STAMP 族先例）
_TPL_CACHE = {}             # (path, mtime_ns, size) -> 模板 dict（只增不清＝
                            # 工作流模板低频改·守卫重读自然换绑＝AC-2 语义级
                            # 兜底＝渲染图与实例侧同名提交产物对等）
_LOCK = threading.Lock()    # 装载面锁（三锁各族独立零共锁沿册律）

# 渲染安全最小结构闸（TK-FEAT-REGISTRY-HASH-CONTENT-SYNC-20261229-1 S-7／
# 裁定 §3.3）：只保留会直接导致 C 渲染器崩溃／误注入的结构约束——顶层
# mapping、条目 mapping、workflow 非空字符串、bindings/defaults/params 若
# 在场须为 dict、references 若在场须为 dict。语义校验权（mode 词表／
# ParamSpec 类型与 choices/min-max／bindings 语义）唯一在 B 侧数据真源
# 加载期 _build（上游仓 gateway/registry.py:391-558），C 侧不再复制判官：
# _MODE_CLOSED 闭集已删（曾与数据真源漂移拒 mode=music），集外键不拒
# （不转义律＝词汇面全收＝条目内容质量归数据真源维护方＝票三问③）。
# aliases/capabilities 元素形制仍在 _entry_shape_bad 逐项核（渲染取数
# 直接消费面）＝最小结构闸的一部分，非类型词表。
# rev-REFWIRE（TK-DEFECT-REFWIRE-20261217-1 §②-1）＝references 顶层 dict
# 闸沿用（集内在场非 dict 坏形具名拒＋last-good 臂照走；内部形状不校验
# ＝族内不筛＝内容质量归注册表维护方沿册）。
_FIELD_TYPES = {
    "bindings": dict,
    "defaults": dict,
    "params": dict,
    "references": dict,
}

# vram 档位匹配容差（GiB）＝host vram.py _TIER_TOLERANCE_GB 逐字对表值（W-1）
_TIER_TOLERANCE_GB = 0.6


# ---------------------------------------------------------------------------
# 申报面路径回读（零路径字面·缺位具名拒 registry_path_unset）
# ---------------------------------------------------------------------------
def declared_paths():
    """申报段 registry_paths → 逐受管实例注册表基路径（+同目录 local 层）。

    申报文件路径单源＝plugin_declaration.DECLARATION_PATH（装载器同文件零第二源
    ＝_split_switch_face 先例形制）。返回 (paths, why)：
      paths＝[{"name": 实例名, "models": 基路径, "local": 同目录 local 路径|None,
               "vram_gb": float|None}, ...]
      节缺位/instances 缺位/条目非法（name 重复·models 非字符串）全剔后为空
      → ([], "registry_path_unset")＝具名缺位（禁猜路径＝零兜底默认路径）。
    vram_gb＝申报面可选键（缺位不猜＝档位臂零参与＝见模块头 W-1 注）。
    细归因单源＝declared_paths_ex()（四因拆分）；本二元返回折叠 why 恒为
    "registry_path_unset"（既有全部消费面与钉零改）。
    """
    paths, code, _detail = declared_paths_ex()
    return paths, ("registry_path_unset" if code else None)


def declared_paths_ex():
    """申报侧细归因出口（TK-FEAT-REGISTRY-HASH-CONTENT-SYNC-20261229-1 S-7／
    裁定 §5.1）：返回 (paths, code, detail)，申报侧四因拆分（族码兼容由
    declared_paths() 折叠）：
      declaration_read_failed（附异常摘要）／registry_paths_section_missing
      （registry_paths 非 dict）／registry_paths_instances_invalid
      （instances 非 list）／registry_path_unset_no_valid_instance
      （合法条目剔后为空）；成功 → (paths, None, "")。"""
    import plugin_declaration as _pdecl
    path = _pdecl.DECLARATION_PATH
    try:
        with open(path, encoding="utf-8") as f:
            doc = json.load(f)
    except Exception as exc:
        return [], "declaration_read_failed", str(exc)[:200]
    rp = doc.get("registry_paths") if isinstance(doc, dict) else None
    if not isinstance(rp, dict):
        return [], "registry_paths_section_missing", \
            "registry_paths section absent or not a mapping"
    raw = rp.get("instances")
    if not isinstance(raw, list):
        return [], "registry_paths_instances_invalid", \
            "registry_paths.instances absent or not a list"
    out, seen = [], set()
    for e in raw:
        if not isinstance(e, dict):
            continue
        name = e.get("name")
        models = e.get("models")
        if not (isinstance(name, str) and name.strip()
                and isinstance(models, str) and models.strip()):
            continue
        if name in seen:                    # 重复名＝后条不覆前条（不猜冲突处置）
            continue
        vram_gb = e.get("vram_gb")
        if isinstance(vram_gb, bool) or not isinstance(vram_gb, (int, float)):
            vram_gb = None
        seen.add(name)
        local = os.path.join(os.path.dirname(models), "models.local.yaml")
        out.append({"name": name, "models": models,
                    "local": local if os.path.exists(local) else None,
                    "vram_gb": vram_gb})
    if not out:
        return [], "registry_path_unset_no_valid_instance", \
            "no valid registry_paths instance after filtering"
    return out, None, ""


# 装载层拒因清单（TK-FEAT-REGISTRY-HASH-CONTENT-SYNC-20261229-1 S-7）：
# registry_load() 每次装载重算并整体换绑（GIL 原子赋值＝装载器族同形制）；
# 条目形制与消费层 _registry_weight_face 逐条 skip 共用同一清单：
# [{"instance","name","reason","layer":"load"|"template"}]。
_LAST_REJECTIONS = []


def last_rejections():
    """最近一拍归因清单只读出口（消费层逐条 skip 与装载层拒因共用同一清单）：
    不改 registry_load() 三元返回签名；读腿拒放与状态查询旁供消费。
    返回副本（调用侧零触内部清单面）。"""
    return list(_LAST_REJECTIONS)


def note_template_rejections(skips):
    """消费层逐条 skip 换绑（_registry_weight_face 每换代重算一次）：
    清除上一拍 template 层清单并追加本拍 (instance, name, reason) 形制
    skip；load 层清单保留（装载层拒因由 registry_load() 单源维护）。"""
    global _LAST_REJECTIONS
    base = [r for r in _LAST_REJECTIONS if r.get("layer") != "template"]
    _LAST_REJECTIONS = base + [{"instance": inst, "name": name,
                                "reason": str(reason)[:240],
                                "layer": "template"}
                               for inst, name, reason in skips]


# ---------------------------------------------------------------------------
# 形状闸（坏形具名拒＋last-good 保上一份合法面＝profile 坏读臂先例）
# ---------------------------------------------------------------------------
def _entry_shape_bad(name, cfg):
    if not isinstance(cfg, dict):
        return "entry `%s` is not a mapping" % name
    wf = cfg.get("workflow")
    if not (isinstance(wf, str) and wf.strip()):
        return "entry `%s` missing non-empty `workflow`" % name
    for f, typ in _FIELD_TYPES.items():
        v = cfg.get(f)
        if v is not None and not isinstance(v, typ):
            return "entry `%s` field `%s` has wrong type" % (name, f)
    al = cfg.get("aliases")
    if al is not None and (not isinstance(al, list) or not al or not all(
            isinstance(a, str) and a.strip() for a in al)):
        return "entry `%s` aliases must be a non-empty list of strings" % name
    caps = cfg.get("capabilities")
    if caps is not None and (not isinstance(caps, list)
                            or not all(isinstance(c, str) for c in caps)):
        return "entry `%s` capabilities must be strings" % name
    return None


# ---------------------------------------------------------------------------
# 合并语义（W-1 对表值照登·_merge_local_models 形制 parity）
# ---------------------------------------------------------------------------
def _merge_local(raw, local):
    merged = dict(raw)
    for key, value in local.items():
        if key == "models":
            continue
        merged[key] = value                 # 顶层键 local 浅覆盖
    entries = dict(raw.get("models") or {})
    local_models = local.get("models") or {}
    for name, cfg in local_models.items():
        if name in entries:
            if not isinstance(cfg, dict) or not isinstance(entries[name], dict):
                raise ValueError("local model `%s` must be a mapping" % name)
            base = dict(entries[name])
            base.update(cfg)                # 同名条目浅合并（只覆盖 local 写的键）
            entries[name] = base
        else:
            entries[name] = cfg             # 新名＝追加
    if local_models:
        merged["models"] = entries
    return merged


def _guard_key(paths):
    parts = []
    for e in paths:
        row = [e["name"], e["models"]]
        try:
            st = os.stat(e["models"])
            row.append((st.st_mtime_ns, st.st_size))
        except Exception:
            row.append(None)                # absent＝自有态（非命中）
        lp = e.get("local")
        row.append(lp)
        try:
            st = os.stat(lp) if lp else None
            row.append((st.st_mtime_ns, st.st_size) if st else None)
        except Exception:
            row.append(None)
        row.append(e.get("vram_gb"))
        parts.append(tuple(row))
    return tuple(parts)


def registry_load():
    """守卫装载腿（族形制逐字）：命中零开零解析；变更下一读拍生效＝零重启。

    返回 (guard, state|None, why)＝与 _CACHE 同构。坏形/解析败＝last-good 保旧
    （F-4 族＝坏面不撤已装值）＋print-once 归因；某实例基路径缺位＝该实例本拍
    零装（其余实例照装＝如实登记）；全缺位＝整面 absent 态无 state；申报缺位＝
    具名 `registry_path_unset`。GIL 原子换绑＝末行单赋值（_WEIGHTS_CACHE 先例）。
    """
    global _CACHE, _REJECT_STAMP, _LAST_REJECTIONS
    paths, pwhy = declared_paths()
    if pwhy:
        guard = ("unset", pwhy)
        if _CACHE is not None and _CACHE[0] == guard:
            return _CACHE
        if _REJECT_STAMP != guard:
            print("[gateway] registry face unset: declared registry_paths "
                  "section absent = registry_path_unset (禁猜路径)", flush=True)
            _REJECT_STAMP = guard
        _LAST_REJECTIONS = [{"instance": None, "name": None,
                             "reason": pwhy, "layer": "load"}]
        _CACHE = (guard, None, pwhy)
        return _CACHE
    guard = _guard_key(paths)
    cache = _CACHE
    if cache is not None and cache[0] == guard:
        return cache                        # hit: zero open, zero parse
    state, why = None, None
    absent_seen = False
    instances = {}
    try:
        with _LOCK:
            for e in paths:
                try:
                    raw = yaml.safe_load(
                        open(e["models"], encoding="utf-8")) or {}
                except FileNotFoundError:
                    absent_seen = True
                    continue
                except Exception as exc:
                    raise ValueError("models.yaml read/parse failed: %s"
                                     % str(exc)[:200]) from None
                if not isinstance(raw, dict):
                    raise ValueError("models.yaml top-level must be a mapping")
                if e.get("local"):
                    local = yaml.safe_load(
                        open(e["local"], encoding="utf-8")) or {}
                    if not isinstance(local, dict):
                        raise ValueError("models.local.yaml top-level must "
                                         "be a mapping")
                    raw = _merge_local(raw, local)
                entries = {}
                for name, cfg in (raw.get("models") or {}).items():
                    bad = _entry_shape_bad(str(name), cfg)
                    if bad:
                        raise ValueError(bad)
                    entries[str(name)] = cfg
                instances[e["name"]] = {"base": os.path.dirname(e["models"]),
                                        "entries": entries,
                                        "shared": raw.get("defaults") or {},
                                        "vram_gb": e.get("vram_gb")}
            if instances:
                state = {"instances": instances}
                _REJECT_STAMP = None
            elif absent_seen:
                why = "absent"
            else:
                why = "shape rejected: no models defined"
    except Exception as exc:
        state, why = None, "shape/parse rejected: %s" % str(exc)[:240]
    if state is None and cache is not None and cache[1] is not None:
        state = cache[1]                    # last-good 保旧
        why = (why or "") + " (last-good kept)"
    if why is not None and "absent" not in why:
        stamp = (guard, why)
        if _REJECT_STAMP != stamp:
            print("[gateway] registry face rejected: %s" % why, flush=True)
            _REJECT_STAMP = stamp
    # 装载层拒因清单换绑（why 载具名拒因＝instance/name 缺位不猜＝
    # 消费层逐条 skip 由 _registry_weight_face 按 guard 换代追加 template
    # 层清单；命中读拍零重算时清单沿用上拍值＝guard 恒定则文件恒定）
    _LAST_REJECTIONS = ([{"instance": None, "name": None,
                          "reason": why[:240], "layer": "load"}]
                        if why else [])
    _CACHE = (guard, state, why)
    return _CACHE


def invalidate():
    """守卫缓存显式作废臂（夹具/热改对账面＝零路径参数＝下一读拍重装载）."""
    global _CACHE, _LAST_REJECTIONS
    _CACHE = None
    _LAST_REJECTIONS = []


def resolve_entry(name):
    """注册名（含别名）→ (instance_name, base_dir, entry, shared, vram_gb).

    未命中＝None；多实例同名＝首见胜出（不猜冲突＝申报条目序定序）。
    装载面不可用＝透传装载归因 (None, why)。"""
    _guard, state, why = registry_load()
    if state is None:
        return (None, why)
    for inst_name, inst in state["instances"].items():
        idx, _order = alias_index(inst["entries"])
        hit = idx.get(name)
        if hit is not None:
            reg_name, entry = hit
            return (inst_name, inst["base"], reg_name, entry,
                    inst["shared"], inst["vram_gb"])
    return (None, None)   # (None, None) = loaded face, name absent


# ---------------------------------------------------------------------------
# JSON 路径读写（host registry.get_path/set_path 语义级 parity·W-1 照登）
# ---------------------------------------------------------------------------
def _split(path):
    return [seg for seg in path.split(".") if seg != ""]


def get_path(obj, path):
    cur = obj
    for seg in _split(path):
        if isinstance(cur, list):
            try:
                cur = cur[int(seg)]
            except (ValueError, IndexError):
                return None
        elif isinstance(cur, dict):
            if seg not in cur:
                return None
            cur = cur[seg]
        else:
            return None
    return cur


def set_path(obj, path, value):
    segs = _split(path)
    if not segs:
        return False
    cur = obj
    for seg in segs[:-1]:
        if isinstance(cur, list):
            try:
                cur = cur[int(seg)]
            except (ValueError, IndexError):
                return False
        elif isinstance(cur, dict):
            if seg not in cur or not isinstance(cur[seg], (dict, list)):
                return False
            cur = cur[seg]
        else:
            return False
    last = segs[-1]
    if isinstance(cur, list):
        try:
            cur[int(last)] = value
            return True
        except (ValueError, IndexError):
            return False
    if isinstance(cur, dict):
        # 严格校验沿 host 逐字：末跳必命中已存在键（host 白纸＝允许新建 key
        # 只会让 typo 静默无效＝提交后被 ComfyUI 忽略）
        if last not in cur:
            return False
        cur[last] = value
        return True
    return False


# ---------------------------------------------------------------------------
# workflow 模板解析（resolve_workflow_path／device_weights＝W-1 parity）
# ---------------------------------------------------------------------------
def resolve_workflow_path(wf_name, base_dir):
    p = str(wf_name)
    if os.path.isabs(p):
        return p
    local = os.path.join(base_dir, "workflows.local", p)
    if os.path.exists(local):
        return local
    return os.path.join(base_dir, "workflows", p)


def _device_overrides(base_dir):
    """device_weights.yaml 覆盖表（host _load_device_overrides 形制 parity）：
    文件缺位＝无覆盖（与历史行为一致）；形状不合＝具名 ValueError（坏形拒＝
    渲染腿 fail-soft 归因＝last-good 语义在装载面）。本仓不校验权重存在性＝
    host `_weight_not_found` 只 log.warning＝零提交语义差（host 亦不拦）。"""
    path = os.path.join(base_dir, "device_weights.yaml")
    if not os.path.exists(path):
        return {}
    raw = yaml.safe_load(open(path, encoding="utf-8")) or {}
    entries = raw.get("overrides") or []
    if not isinstance(entries, list):
        raise ValueError("device_weights.yaml `overrides` must be a list")
    out = {}
    for i, entry in enumerate(entries):
        if not isinstance(entry, dict):
            raise ValueError("device_weights.yaml overrides[%d] must be "
                             "a mapping" % i)
        wf = str(entry.get("workflow") or "")
        if not wf:
            raise ValueError("device_weights.yaml overrides[%d] missing "
                             "`workflow`" % i)
        if entry.get("node") is None:
            raise ValueError("device_weights.yaml overrides[%d] missing `node`" % i)
        setmap = entry.get("set")
        if not isinstance(setmap, dict) or not setmap:
            raise ValueError("device_weights.yaml overrides[%d] `set` must be "
                             "a non-empty mapping" % i)
        out.setdefault(wf, []).append({
            "node": str(entry["node"]),
            "set": {str(k): v for k, v in setmap.items()},
        })
    return out


def _template_raw(path):
    try:
        st = os.stat(path)
        guard = (path, st.st_mtime_ns, st.st_size)
    except Exception:
        return None
    hit = _TPL_CACHE.get(guard)
    if hit is not None:
        return hit
    doc = json.loads(open(path, encoding="utf-8").read())
    if not isinstance(doc, dict):
        raise ValueError("workflow template is not a JSON mapping: %s" % path)
    _TPL_CACHE[guard] = doc
    return doc


def template_for(base_dir, wf_name):
    """工作流模板（含 device_weights 覆盖）＝守卫缓存命中零读；返回新副本
    （深拷贝＝调用侧注入零触缓存面）."""
    wf_path = resolve_workflow_path(wf_name, base_dir)
    doc = _template_raw(wf_path)
    if doc is None:
        raise ValueError("workflow file not found: %s" % wf_path)
    doc = copy.deepcopy(doc)   # 覆盖腿只写副本＝守卫缓存面零污染（同模板多
                               # 覆盖/多工作流名零互染＝缓存只增不清的不变式）
    for ov in _device_overrides(base_dir).get(str(wf_name), []):
        nid = ov["node"]
        if nid not in doc:
            raise ValueError("device override: node `%s` not found in %s"
                             % (nid, os.path.basename(wf_path)))
        node_inputs = doc.setdefault(nid, {}).setdefault("inputs", {})
        for key, value in ov["set"].items():
            node_inputs[key] = value
    return copy.deepcopy(doc)


# ---------------------------------------------------------------------------
# 语义面（bindings/defaults/capabilities 合并·档位＝host _build 语义级 parity）
# ---------------------------------------------------------------------------
def param_binds_defaults(cfg):
    """params 声明派生 bindings/defaults（host _parse_param_specs 逐形制）：
    bind 字符串→[字符串]·default 非 None 才入 defaults."""
    binds, defs = {}, {}
    raw = cfg.get("params")
    if not isinstance(raw, dict):
        return binds, defs
    for pname, pcfg in raw.items():
        if not isinstance(pcfg, dict):
            continue
        bind = pcfg.get("bind")
        if bind:
            paths = [bind] if isinstance(bind, str) else [str(p) for p in bind]
            binds[str(pname)] = [str(p) for p in paths]
        if pcfg.get("default") is not None:
            defs[str(pname)] = pcfg["default"]
    return binds, defs


def select_tier(vram_gb, tiers):
    """档位选档（host vram.select_tier 逐字 parity）＝取 min_gb − 0.6 ≤ 显存值
    的最大一档的非 min_gb 键；表缺位/显存缺位＝空档（不猜）."""
    if not tiers or vram_gb is None:
        return {}
    picked, picked_min = None, float("-inf")
    for entry in tiers:
        if not isinstance(entry, dict):
            continue
        try:
            floor = float(entry.get("min_gb"))
        except (TypeError, ValueError):
            continue
        if floor - _TIER_TOLERANCE_GB <= vram_gb and floor > picked_min:
            picked, picked_min = entry, floor
    if picked is None:
        return {}
    return {k: v for k, v in picked.items() if k != "min_gb"}


def normalize_bindings(cfg):
    """bindings 段＋params 声明并入（host _normalize_bindings＋_build 并入腿
    parity＝键名集＝bindings∪params 声明名·只归一形状＝零 KNOWN_PARAMS 白名
    单＝词汇面不转义不筛词）."""
    out = {}
    raw = cfg.get("bindings") or {}
    if isinstance(raw, dict):
        for key, value in raw.items():
            paths = [value] if isinstance(value, str) else list(value or [])
            out[str(key)] = [str(p) for p in paths]
    binds, _defs = param_binds_defaults(cfg)
    for key, paths in binds.items():
        out.setdefault(key, paths)
    return out


def effective_defaults(cfg, shared, vram_gb):
    """defaults 地基四层叠加（host _build merged_defaults 逐字 parity）＝
    shared defaults.params < vram 档位 < params 声明 default < 条目 defaults."""
    tier = {}
    if cfg.get("vram_adaptive") is True:
        tier = select_tier(vram_gb, (shared or {}).get("vram_tiers"))
    _b, defs = param_binds_defaults(cfg)
    return {
        **((shared or {}).get("params") or {}),
        **tier,
        **defs,
        **(cfg.get("defaults") or {}),
    }


def capabilities_for(cfg, bindings):
    """capabilities 缺省 text-to-image＋image 绑定在场追加 image-to-image
    （host _build `caps.add(CAP_IMG2IMG)` 语义 parity·词汇面值原样零翻译）."""
    caps = list(cfg.get("capabilities") or ["text-to-image"])
    if "image" in bindings and "image-to-image" not in caps:
        caps.append("image-to-image")
    return caps


# rev-SETPATH-DEF（TK-OPS-SETPATH-DEF-20261219-1 §②-1/2）＝build_graph 消费侧
# 具名归因腿＝host build_workflow（RoundAbout registry.py:917-918）
# `log.warning("... failed to inject %s at %s")` 对位补全＝W-1 照登（:23-24
# 「失败静默＝host 只 log.warning 语义零变」）实码兑现（归因腿此前未落）。
# 落点判定＝消费侧＝set_path 本体（:332-363）逐字 parity 保持零 IO 零改＝永不
# raise／永不兜底／永不改写图＝注入结果面字节级零变（fail-soft 语义零变）。
# 载体两枚形制差登 G-3 判读口径内：host logging→本仓 print 先例（:220/:278＝
# [gateway] 前缀＋flush=True）；host 逐请求 warn→本仓 (path,key) stamp print-once
# （_REJECT_STAMP 先例＋M-3 无周期裸 print 律＝同坏面 ≤1 行防刷屏＝G-5 直证）。
_INJECT_REJECT_STAMP = set()   # (path, key) 已归因坏面集（print-once 防刷屏）


def build_graph(template, bindings, defaults, values):
    """语义参数注入渲染整图（host build_workflow 形制 parity·AC-1 同图一致）＝
    deepcopy 模板→effective＝defaults 中命中 bindings 者 ∪ values→逐键沿路径
    set_path（失败＝消费侧具名归因一行＝host log.warning 语义零变·stamp
    print-once＝注入结果面字节级零变）."""
    wf = copy.deepcopy(template)
    effective = {k: v for k, v in (defaults or {}).items()
                 if k in (bindings or {})}
    effective.update(values or {})
    for key, value in effective.items():
        if value is None:
            continue
        for path in (bindings or {}).get(key, []):
            if set_path(wf, path, value):
                continue
            stamp = (path, key)
            if stamp not in _INJECT_REJECT_STAMP:
                print("[gateway] registry face: model binding failed to "
                      "inject %r at %r (path miss = silent skip)"
                      % (key, path), flush=True)
                _INJECT_REJECT_STAMP.add(stamp)
    return wf


# ---------------------------------------------------------------------------
# 渲染后守卫（rev-REFWIRE·TK-DEFECT-REFWIRE-20261217-1 裁定三·进程内臂＝纯件）
# ---------------------------------------------------------------------------
# 占位字面前缀＝真表参考图族模板 LoadImage 占位值词汇（qwen/h3 族
# `__REF_N__.png` 案型＝qa5 判词锚1）＝只检字符串**值**前缀＝键名含该字面
# 不算命中（五形夹具在册＝selftest_registry_consume R10 臂）；本臂居读腿件
# ＝单一渲染语义面＝受理腿渲染后、进受理链前调用＝命中抛 ValueError 落调用侧
# 既有 500 `generate_render_failed` 臂＝零新码（守卫＝渲染失败臂内衬＝YAGNI）。
_REF_PLACEHOLDER_PREFIX = "__REF"


def assert_no_ref_placeholder(graph):
    """渲染整图序列化面占位字面检测（纯件·零 IO）：任一字符串**值**以
    `__REF` 前缀起头＝参考图槽未接线未剪枝＝具名 ValueError（归因携带命中
    路径＝可回读可修）。dict/list 递归＝只走访值＝键面词汇不判（不转义律）。
    命中＝raise ValueError；干净＝返回 None（调用侧照走受理链）。"""
    hits = []

    def _walk(node, path):
        if isinstance(node, dict):
            for key, value in node.items():
                _walk(value, "%s.%s" % (path, key))
        elif isinstance(node, list):
            for i, value in enumerate(node):
                _walk(value, "%s[%d]" % (path, i))
        elif isinstance(node, str) and node.startswith(_REF_PLACEHOLDER_PREFIX):
            hits.append(path)

    _walk(graph, "$")
    if hits:
        raise ValueError("rendered graph carries reference placeholder "
                         "literal(s) %r at %s"
                         % (_REF_PLACEHOLDER_PREFIX, ",".join(hits[:8])))


def alias_index(entries):
    """aliases→注册名 索引（host _build 别名入模索引同款＝原样词汇零翻译）：
    返回 (index, order)＝index: 查询名（注册名∪别名）→ (注册名, 条目)；
    别名撞名＝首现胜出（不猜冲突）."""
    index, order = {}, []
    for name, cfg in entries.items():
        if name not in index:
            index[name] = (name, cfg)
            order.append(name)
        for a in (cfg.get("aliases") or []):
            key = str(a)
            if key not in index:
                index[key] = (name, cfg)
    return index, order
