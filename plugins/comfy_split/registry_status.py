# -*- coding: utf-8 -*-
"""registry_status.py - registry 状态/哈希面（G-8 外移自 split_gateway.py）。

七枚 _registry_status_* / _registry_load_state 家族的纯计算实现单源：
四值 load_state 判定序（unavailable / last_good_kept / degraded 三析取 /
ok）＋文件 sha256 同拍 fstat＋guard 规范化 JSON 代＋生效语义摘要＋三类
内容 hash。行为逐字等价于外移前 split_gateway.py 原体（G-8 设计 §③）。

依赖闭集：hashlib / json / os / yaml（局部）/ registry_face。
禁止 import split_gateway（单向依赖，防循环导入）。
_registry_weight_face 的 _REG_FACE 守卫缓存所有权留 split_gateway.py，
经 load_state 第三参 weight_face_fn 惰性注入 fwhy（两条早返之后才调，
禁止调用方预取）。_CONTENT_SYNC_WORKFLOW_FIELDS 常量所有权留
split_gateway.py，content_hashes 以 workflow_fields 参数接收。
"""
import hashlib
import json
import os

import registry_face as _registry_face  # noqa: E402



def load_state(state, why, weight_face_fn):
    """新接口四值装载态（裁定 §4.2）：state None → unavailable；why 含
    last-good → last_good_kept；why 非空或 last_rejections() 非空 →
    degraded；其余 → ok（零结构拒 ∧ 零逐条模板 skip ∧ effective_from ==
    "file" 的状态机等价面：why 空即非保旧）。"""
    if state is None:
        return "unavailable"
    if "last-good" in (why or ""):
        return "last_good_kept"
    # 先算权重面刷新逐条 skip 清单（守卫换代时重算），再判降级
    # weight_face_fn 惰性注入：() -> fwhy（仅 degraded 判定前调用）
    fwhy = weight_face_fn()
    if why or fwhy or _registry_face.last_rejections():
        return "degraded"
    return "ok"


def file_hash(path):
    """读字节同拍 fstat 取 (sha256|None, mtime_ns|None, size|None)。"""
    if not path:
        return None, None, None
    try:
        with open(path, "rb") as f:
            raw = f.read()
            st = os.fstat(f.fileno())
    except Exception:
        return None, None, None
    return hashlib.sha256(raw).hexdigest(), st.st_mtime_ns, st.st_size


def guard_generation(paths, guards):
    """guard 规范化 UTF-8 JSON 的 sha256 hex（换代即变·跨重启可复算）。"""
    blob = json.dumps(
        [{"name": g["name"], "models": g["models"],
          "models_mtime_ns": g["models_mtime_ns"], "models_size": g["models_size"],
          "local": g["local"], "local_mtime_ns": g["local_mtime_ns"],
          "local_size": g["local_size"], "vram_gb": g["vram_gb"]}
         for g in guards],
        sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    return hashlib.sha256(blob.encode("utf-8")).hexdigest()


def semantic_hash(state):
    """生效 state 语义摘要（仅 {实例名: {entries, shared, vram_gb}}·
    排除 base 本机绝对路径）；state None → None。"""
    if state is None:
        return None
    try:
        payload = {name: {"entries": inst.get("entries") or {},
                          "shared": inst.get("shared") or {},
                          "vram_gb": inst.get("vram_gb")}
                   for name, inst in (state.get("instances") or {}).items()}
        return hashlib.sha256(json.dumps(
            payload, sort_keys=True, separators=(",", ":"),
            ensure_ascii=False, default=str).encode("utf-8")).hexdigest()
    except Exception:
        return None


def content_hashes(paths, workflow_fields):
    """现算三类内容 hash（零进程状态·跨重启恒等）：weight_registry_sha256
    ＝models.yaml 字节 hash；workflow_registry_sha256＝models.yaml
    models.<name> 工作流声明段规范化 JSON hash；workflow_library_manifest
    ＝workflows/*.json 按文件名排序 [{path,sha256}] 规范化 JSON hash。
    申报缺位/文件缺位对应项 None。"""
    out = {"weight_registry_sha256": None, "workflow_registry_sha256": None,
           "workflow_library_manifest_sha256": None}
    if not paths:
        return out
    models_path = paths[0].get("models")
    if models_path and os.path.isfile(models_path):
        try:
            raw = open(models_path, "rb").read()
            out["weight_registry_sha256"] = hashlib.sha256(raw).hexdigest()
            import yaml
            doc = yaml.safe_load(raw.decode("utf-8")) or {}
            decl = {}
            for name, cfg in ((doc or {}).get("models") or {}).items():
                if isinstance(cfg, dict):
                    decl[str(name)] = {k: cfg[k]
                                       for k in workflow_fields
                                       if k in cfg}
            out["workflow_registry_sha256"] = hashlib.sha256(json.dumps(
                decl, sort_keys=True, separators=(",", ":"),
                ensure_ascii=False, default=str).encode("utf-8")).hexdigest()
        except Exception:
            pass
    if models_path:
        wroot = os.path.join(os.path.dirname(models_path), "workflows")
        try:
            files = sorted(n for n in os.listdir(wroot) if n.endswith(".json"))
        except Exception:
            files = []
        manifest = []
        for fn in files:
            try:
                h, _m, _s = file_hash(
                    os.path.join(wroot, fn))
            except Exception:
                h = None
            manifest.append({"path": fn, "sha256": h})
        out["workflow_library_manifest_sha256"] = hashlib.sha256(json.dumps(
            manifest, sort_keys=True, separators=(",", ":"),
            ensure_ascii=False).encode("utf-8")).hexdigest()
    return out


def build_guard(paths):
    """逐实例 guard 展开（与 h_admin_registry_status 同形制供回包复用）。"""
    guards = []
    for e in paths:
        _h, mm, ms = file_hash(e.get("models"))
        _h2, lm, ls = file_hash(e.get("local"))
        guards.append({"name": e["name"], "models": e.get("models"),
                       "models_mtime_ns": mm, "models_size": ms,
                       "local": e.get("local"), "local_mtime_ns": lm,
                       "local_size": ls, "vram_gb": e.get("vram_gb")})
    return guards
