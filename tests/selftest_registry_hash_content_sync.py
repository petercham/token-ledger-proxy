#!/usr/bin/env python3
r"""TK-FEAT-REGISTRY-HASH-CONTENT-SYNC-20261229-1 行为钉册（A-1~A-10）：

GET /comfy/admin/registry-status（hash 状态查询）＋POST
/comfy/admin/registry-content-sync（A 侧全局统一内容落位）两枚新接口，
随票必要修复（删 _MODE_CLOSED、最小结构闸、declared_paths_ex/
last_rejections、完整 403 码表与 fwhy 透传）。

形制＝in-process 免真机（沿 registry_sync/registry_consume 先例＝
start_runtime＋handle_request＝middlewares 全在岗；GATEWAY_WORK/
GATEWAY_PROFILE/COMFY_ROOT/申报件全指系统 temp＝零仓内落盘；注册表
夹具＝temp 内自造 models.yaml∪models.local.yaml∪workflows/＝对
RoundAbout 真仓零触＝上游只读零写白纸）。夹具一律经 handle_request
带 req["client_ip"] 注入（与 _gate_dispatch 透传同源·禁止直调
handler）。解释器口径＝基座 anaconda（aiohttp/yaml 在岗）。exit≠0 即红。
"""
import contextlib
import hashlib
import io
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
PKG = os.path.join(ROOT, "gateway", "plugins", "comfy_split")

for _pk in ("HTTP_PROXY", "HTTPS_PROXY", "ALL_PROXY",
            "http_proxy", "https_proxy", "all_proxy"):
    os.environ.pop(_pk, None)
os.environ["NO_PROXY"] = "127.0.0.1,localhost"

import tempfile  # noqa: E402

TMP = tempfile.mkdtemp(prefix="registry_hash_content_sync_")

# 夹具注册表目录＝temp 内自造（models.yaml 同目录语义）
REG = os.path.join(TMP, "roundabout_fixture")
os.makedirs(os.path.join(REG, "workflows"))
os.makedirs(os.path.join(REG, "workflows.local"))

FIX_PROFILE = os.path.join(TMP, "gateway_profile.json")
with open(FIX_PROFILE, "w", encoding="utf-8") as f:
    json.dump({
        "hosts": [
            {"name": "A", "url": "http://127.0.0.1:1101", "services": ["D"],
             "slots": 1, "watch": {"script": "start_comfyui.bat",
                                   "cwd": "C://fixture"}},
        ],
        "gpus": [], "ram_total_gb": 1, "comfyui_version": None,
        "built_at": "fixture", "machine_id": "fixture",
    }, f)

TPL_IMG = {
    "1": {"class_type": "CheckpointLoaderSimple",
          "inputs": {"ckpt_name": "HCS_base.safetensors"}},
    "2": {"class_type": "CLIPTextEncode",
          "inputs": {"text": "template default", "clip": ["1", 1]}},
    "3": {"class_type": "EmptyLatentImage",
          "inputs": {"width": 512, "height": 512, "batch_size": 1}},
    "4": {"class_type": "KSampler",
          "inputs": {"seed": 0, "steps": 2, "cfg": 1.0,
                     "sampler_name": "euler", "scheduler": "normal",
                     "denoise": 1.0, "model": ["1", 0], "positive": ["2", 0],
                     "negative": ["2", 0], "latent_image": ["3", 0]}},
    "5": {"class_type": "SaveImage",
          "inputs": {"images": ["4", 0], "filename_prefix": "hcs"}},
}
with open(os.path.join(REG, "workflows", "hcs_img.json"), "w",
          encoding="utf-8") as f:
    json.dump(TPL_IMG, f)
with open(os.path.join(REG, "workflows", "hcs_lib.json"), "w",
          encoding="utf-8") as f:
    json.dump(TPL_IMG, f)
# 本机独有模板（workflows.local 保护面·零写钉）
with open(os.path.join(REG, "workflows.local", "hcs_local.json"), "w",
          encoding="utf-8") as f:
    json.dump(TPL_IMG, f)

MODELS_BASE = """\
defaults:
  params:
    steps: 8
models:
  hcs-img:
    workflow: hcs_img.json
    mode: image
    capabilities: ["text-to-image"]
  hcs-music:
    workflow: hcs_img.json
    mode: music
    capabilities: ["text-to-music"]
  hcs-vid:
    workflow: hcs_img.json
    mode: video
    capabilities: ["text-to-video"]
  utility-seedvr2-upscale-video:
    workflow: hcs_img.json
    mode: video
    capabilities: ["video-upscale"]
"""

FIX_DECL = os.path.join(TMP, "registry_hash_declaration.json")
_decl_live = json.load(open(os.path.join(PKG, "plugin_declaration.json"),
                            encoding="utf-8"))
CALLER_IP = "192.168.31.230"


def _write_decl(registry_present=True, caller_ips="present"):
    d = json.loads(json.dumps(_decl_live))
    if registry_present:
        d["registry_paths"] = {"instances": [
            {"name": "fxt-A",
             "models": os.path.join(REG, "models.yaml"),
             "vram_gb": 24.0},
            {"name": "fxt-B",
             "models": os.path.join(REG, "models.yaml"),
             "vram_gb": 71.7},
        ]}
    else:
        d.pop("registry_paths", None)
    if caller_ips == "absent":
        d.pop("sync_caller_ips", None)
    elif caller_ips == "present":
        d["sync_caller_ips"] = [CALLER_IP]
    else:
        d["sync_caller_ips"] = caller_ips
    with open(FIX_DECL, "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False)
    time.sleep(0.01)


def _write_models(base=MODELS_BASE, local=None):
    with open(os.path.join(REG, "models.yaml"), "w", encoding="utf-8") as f:
        f.write(base)
    lp = os.path.join(REG, "models.local.yaml")
    if local is None:
        if os.path.isfile(lp):
            os.remove(lp)
    else:
        with open(lp, "w", encoding="utf-8") as f:
            f.write(local)
    time.sleep(0.01)


def _sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def _reset_state():
    cg._SYNC_HIGHEST_VERSION = None
    cg._SYNC_CALLER_IPS_CACHE = None
    cg._SYNC_CALLER_IPS_STAMP = None
    cg._REG_FACE = None
    cg._CONTENT_SYNC_LAST_CONTENT = None
    rf.invalidate()
    _write_decl(True, "present")
    _write_models()


os.environ["COMFY_SPLIT_GUARD"] = "1"
os.environ["GATEWAY_WORK"] = TMP
os.environ["GATEWAY_PROFILE"] = FIX_PROFILE
os.environ["COMFY_ROOT"] = TMP
_write_decl(True, "present")
os.environ["GATEWAY_DECLARATION"] = FIX_DECL
_write_models()

sys.path.insert(0, os.path.join(ROOT, "gateway"))
sys.path.insert(0, PKG)
import split_gateway as cg               # noqa: E402
import registry_face as rf               # noqa: E402
import plugin_declaration as pdecl       # noqa: E402

RESULTS = []


def rec(name, ok, detail=""):
    RESULTS.append((name, bool(ok), detail))
    print(("PASS  " if ok else "FAIL  ") + name + ("" if ok else "  :: " + detail))


def _body_of(resp):
    try:
        return json.loads(resp["body"].decode("utf-8"))
    except Exception:
        return None


def _err_of(resp):
    return (_body_of(resp) or {}).get("error") or {}


def _audit_rows(object_name="registry_content_sync"):
    audit = os.path.join(TMP, "comfy-admin-audit.jsonl")
    if not os.path.isfile(audit):
        return []
    with open(audit, encoding="utf-8") as f:
        return [json.loads(x) for x in f if x.strip()
                and json.loads(x).get("object") == object_name]


def _start():
    key_raw = "registry-hash-content-sync-fixture-key"
    orig_sp, orig_pp = cg.run_split, cg.run_passthrough
    cg.run_split = lambda job, lane=None: None
    cg.run_passthrough = lambda job: None
    handle = cg.start_runtime(cfg={})

    def call(method, path, headers=None, body=b"", client_ip="__default__"):
        hdrs = headers if headers is not None else {
            "x-api-key": key_raw, "User-Agent": "NASGateway/1.0"}
        req = {"method": method, "path": path, "headers": hdrs, "body": body}
        if client_ip != "__default__":
            req["client_ip"] = client_ip
        return cg.handle_request(req)

    def stop():
        cg.stop_runtime(handle)
        cg.run_split = orig_sp
        cg.run_passthrough = orig_pp

    return key_raw, call, stop


def _status(call, client_ip=CALLER_IP):
    return call("GET", "/comfy/admin/registry-status", client_ip=client_ip)


def _sync_body(version, insts=("fxt-A", "fxt-B"), **kw):
    body = {"registry_version": version, "instances": list(insts)}
    body.update(kw)
    return json.dumps(body).encode("utf-8")


def _sha256_text(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


# ============================================================================
# A-1 路由与零新监听 / A-2 鉴权四面
# ============================================================================
def a1_a2_routes_auth():
    key_raw, call, stop = _start()
    try:
        _reset_state()
        # A-1：GET status 200；POST status 405；POST content-sync 可达
        r = _status(call)
        rec("A-1a GET /comfy/admin/registry-status reachable (200)",
            r.get("status") == 200 and _body_of(r).get("ok") is True,
            "status=%s body=%r" % (r.get("status"), _body_of(r)))
        rp = call("POST", "/comfy/admin/registry-status", body=b"{}",
                  client_ip=CALLER_IP)
        rec("A-1b POST status -> 405 folded http_error_405",
            rp.get("status") == 405
            and _err_of(rp).get("code") == "http_error_405",
            "status=%s body=%r" % (rp.get("status"), _body_of(rp)))
        rc = call("POST", "/comfy/admin/registry-content-sync", body=b"",
                  client_ip=CALLER_IP)
        rec("A-1c POST /comfy/admin/registry-content-sync reachable "
            "(no 502/404)",
            rc.get("status") in (400, 403, 409, 413, 422, 500),
            "status=%s body=%r" % (rc.get("status"), _body_of(rc)))
        # A-1d：路由闭集含两枚（_build_app 枚举）
        app = cg._build_app()
        paths = {(r.method, r.path if hasattr(r, "path")
                  else r.resource.canonical)
                 for r in app.router.routes()}
        rec("A-1d route closure contains both new routes",
            ("GET", "/comfy/admin/registry-status") in paths
            and ("POST", "/comfy/admin/registry-content-sync") in paths,
            "missing=%s" % [p for p in paths
                            if "registry-status" in p[1]
                            or "registry-content-sync" in p[1]])
        # A-2：UA 不合 → 403；IP 不合 → 403；缺 client_ip → 403；
        # UA∧IP 全合但无 key → 插件零闸直通 handler（401 归内核顶闸·
        # 进程内 handle_request 不含内核闸＝本格断言 handler 不做 401
        # 分流、且仍按 UA∧IP 合取判；无 key 时 handler 照样 200/403）
        bad_ua = call("GET", "/comfy/admin/registry-status",
                      headers={"x-api-key": key_raw, "User-Agent": "curl/8.0"},
                      client_ip=CALLER_IP)
        rec("A-2a UA not NASGateway/ -> 403 caller_not_pool_gateway",
            bad_ua.get("status") == 403
            and _err_of(bad_ua).get("code") == "caller_not_pool_gateway",
            "status=%s body=%r" % (bad_ua.get("status"), _body_of(bad_ua)))
        bad_ip = _status(call, client_ip="10.9.9.9")
        rec("A-2b source IP not in sync_caller_ips -> 403",
            bad_ip.get("status") == 403
            and _err_of(bad_ip).get("code") == "caller_not_pool_gateway",
            "status=%s" % bad_ip.get("status"))
        no_cip = call("GET", "/comfy/admin/registry-status")
        rec("A-2c req missing client_ip key -> 403 fail-closed",
            no_cip.get("status") == 403
            and _err_of(no_cip).get("code") == "caller_not_pool_gateway",
            "status=%s" % no_cip.get("status"))
        nokey = call("GET", "/comfy/admin/registry-status", headers={
            "User-Agent": "NASGateway/1.0"}, client_ip=CALLER_IP)
        rec("A-2d UA∧IP ok but no key -> handler passes (401 is kernel "
            "top-gate only, plugin zero-gate)",
            nokey.get("status") == 200,
            "status=%s" % nokey.get("status"))
        # content-sync 同判
        bad = call("POST", "/comfy/admin/registry-content-sync",
                   headers={"x-api-key": key_raw, "User-Agent": "curl/8.0"},
                   body=_sync_body("v-a2-1", weight_registry={
                       "sha256": _sha256_text("models:\n"), "content": "models:\n"}),
                   client_ip=CALLER_IP)
        rec("A-2e content-sync bad UA -> 403 caller_not_pool_gateway",
            bad.get("status") == 403
            and _err_of(bad).get("code") == "caller_not_pool_gateway",
            "status=%s" % bad.get("status"))
    finally:
        stop()


# ============================================================================
# A-3 hash 口径与多实例 / A-4 一致性判定（music 删闭集后 ok）
# ============================================================================
def a3_a4_hash_semantics():
    key_raw, call, stop = _start()
    try:
        _reset_state()
        r = _status(call)
        jb = _body_of(r) or {}
        disk_sha = _sha(os.path.join(REG, "models.yaml"))
        rec("A-3a single-source current_registry_sha256 == sha256sum(models.yaml)",
            jb.get("current_registry_sha256") == disk_sha
            and jb.get("single_source_file") is True,
            "got=%r disk=%r" % (jb.get("current_registry_sha256"), disk_sha))
        rec("A-3b declared_paths[] two instances share same file hash",
            len(jb.get("declared_paths") or []) == 2
            and all(d["models_sha256"] == disk_sha
                    for d in jb["declared_paths"]),
            "declared=%r" % jb.get("declared_paths"))
        rec("A-3c guard_generation stable across two reads (same file state)",
            _body_of(_status(call)).get("guard_generation")
            == jb.get("guard_generation"),
            "g0=%r g1=%r" % (jb.get("guard_generation"),
                             _body_of(_status(call)).get("guard_generation")))
        rec("A-3d effective_semantic_sha256 present (excludes base path)",
            bool(jb.get("effective_semantic_sha256")),
            "sem=%r" % (jb.get("effective_semantic_sha256") or "")[:16])
        # guard_generation 随 (mtime_ns,size) 变化而变化
        before = jb.get("guard_generation")
        _write_models(base=MODELS_BASE + "\n# touch\n")
        after = _body_of(_status(call)).get("guard_generation")
        rec("A-3e guard_generation changes with file (mtime_ns,size) change",
            before != after, "before=%r after=%r" % (before, after))
        # A-4：music 条目在册 → load_state ok ∧ rejection_count 0 ∧
        # entry_rejections [] ∧ effective_from file
        _reset_state()
        jb2 = _body_of(_status(call)) or {}
        rec("A-4a music entry in fixture -> load_state ok, zero rejections, "
            "effective_from file (closed set deleted)",
            jb2.get("load_state") == "ok"
            and jb2.get("rejection_count") == 0
            and jb2.get("entry_rejections") == []
            and jb2.get("effective_from") == "file",
            "state=%r rej=%r from=%r" % (jb2.get("load_state"),
                                         jb2.get("rejection_count"),
                                         jb2.get("effective_from")))
        rec("A-4b entry_names contains music entry hcs-music",
            "hcs-music" in (jb2.get("entry_names") or []),
            "names=%r" % jb2.get("entry_names"))
        # 坏形条目 → last_good_kept / unavailable（永不 ok）
        rf.registry_load()   # seed good face（last-good 对象在场）
        _write_models(local="models:\n  hcs-bad:\n    workflow: hcs_img.json\n"
                            "    aliases: not-a-list\n")
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            jb3 = _body_of(_status(call)) or {}
        rec("A-4c bad-shape entry -> load_state != ok (last_good_kept), "
            "semantic hash stays last-good",
            jb3.get("load_state") == "last_good_kept"
            and jb3.get("effective_from") == "last_good",
            "state=%r from=%r" % (jb3.get("load_state"),
                                  jb3.get("effective_from")))
        _reset_state()
        # 申报缺位 → unavailable + detail registry_path_unset + hash null
        _write_decl(registry_present=False, caller_ips="present")
        rf.invalidate()
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            jb4 = _body_of(_status(call)) or {}
        rec("A-4d declaration absent -> unavailable + registry_path_unset, "
            "hash null (no 500, no guessed path)",
            jb4.get("load_state") == "unavailable"
            and jb4.get("detail") == "registry_path_unset"
            and jb4.get("declared_paths") == []
            and jb4.get("current_registry_sha256") is None,
            "body=%r" % jb4)
        _reset_state()
    finally:
        stop()


# ============================================================================
# A-5 三类内容落位与生效 / A-7 本机独有保护
# ============================================================================
def a5_a7_apply_local_protect():
    key_raw, call, stop = _start()
    try:
        _reset_state()
        # 本机独有：写前 models.yaml 含 utility-seedvr2-upscale-video（在
        # MODELS_BASE），A 全局表不含它 → 落位后并入 models.local.yaml
        global_text = """\
defaults:
  params:
    steps: 8
models:
  hcs-img:
    workflow: hcs_img.json
    mode: image
    capabilities: ["text-to-image"]
  hcs-music:
    workflow: hcs_img.json
    mode: music
    capabilities: ["text-to-music"]
  hcs-new:
    mode: image
    capabilities: ["text-to-image"]
"""
        wf_text = """\
models:
  hcs-new:
    workflow: hcs_lib.json
    bindings:
      prompt: "2.inputs.text"
"""
        lib_content = json.dumps(TPL_IMG)
        manifest = hashlib.sha256(json.dumps(
            [{"path": "hcs_new.json", "sha256": _sha256_text(lib_content)}],
            sort_keys=True, separators=(",", ":"),
            ensure_ascii=False).encode("utf-8")).hexdigest()
        local_before = _sha(os.path.join(REG, "workflows.local",
                                         "hcs_local.json"))
        body = _sync_body(
            "v-a5-1",
            weight_registry={"sha256": _sha256_text(global_text),
                             "content": global_text},
            workflow_registry={"sha256": _sha256_text(wf_text),
                               "content": wf_text},
            workflow_library={"manifest_sha256": manifest,
                              "files": [{"path": "hcs_new.json",
                                         "sha256": _sha256_text(lib_content),
                                         "content": lib_content}]})
        r = call("POST", "/comfy/admin/registry-content-sync", body=body,
                 client_ip=CALLER_IP)
        jb = _body_of(r) or {}
        rec("A-5a three content classes apply -> 200 applied:true reload ok",
            r.get("status") == 200 and jb.get("applied") is True
            and jb.get("reload") == "ok",
            "status=%s body=%r" % (r.get("status"), jb))
        rec("A-5b files_written covers models.yaml + workflows/hcs_new.json",
            "models.yaml" in (jb.get("files_written") or [])
            and "workflows/hcs_new.json" in (jb.get("files_written") or []),
            "written=%r" % jb.get("files_written"))
        rec("A-5c workflow_library landed byte-equal, zero workflows.local write",
            os.path.isfile(os.path.join(REG, "workflows", "hcs_new.json"))
            and open(os.path.join(REG, "workflows", "hcs_new.json"),
                     encoding="utf-8").read() == lib_content
            and _sha(os.path.join(REG, "workflows.local", "hcs_local.json"))
            == local_before,
            "exists=%s local_unchanged=%s"
            % (os.path.isfile(os.path.join(REG, "workflows", "hcs_new.json")),
               _sha(os.path.join(REG, "workflows.local", "hcs_local.json"))
               == local_before))
        # 合成：workflow_registry 的 workflow 覆盖生效（hcs-new → hcs_lib.json）
        import yaml as _yaml
        doc = _yaml.safe_load(open(os.path.join(REG, "models.yaml"),
                                   encoding="utf-8"))
        rec("A-5d workflow_registry shallow-overrode models.hcs-new.workflow",
            (doc.get("models") or {}).get("hcs-new", {}).get("workflow")
            == "hcs_lib.json",
            "hcs-new=%r" % (doc.get("models") or {}).get("hcs-new"))
        # 写后 status 紧随更新
        jb2 = _body_of(_status(call)) or {}
        rec("A-5e status after apply: load_state ok, names contain hcs-new",
            jb2.get("load_state") == "ok"
            and "hcs-new" in (jb2.get("entry_names") or []),
            "state=%r names=%r" % (jb2.get("load_state"), jb2.get("entry_names")))
        # A-7：本机独有条目并入 local 且合并后 names 仍含它
        rec("A-7a local-only entry merged into models.local.yaml",
            "utility-seedvr2-upscale-video" in (jb.get("local_preserved") or [])
            and os.path.isfile(os.path.join(REG, "models.local.yaml"))
            and "utility-seedvr2-upscale-video" in open(
                os.path.join(REG, "models.local.yaml"), encoding="utf-8").read(),
            "preserved=%r" % jb.get("local_preserved"))
        rec("A-7b merged names still contain local-only entry",
            "utility-seedvr2-upscale-video" in (jb2.get("entry_names") or []),
            "names=%r" % jb2.get("entry_names"))
    finally:
        stop()


# ============================================================================
# A-6 music 过闸与 403 归因
# ============================================================================
def a6_music_and_403():
    key_raw, call, stop = _start()
    try:
        _reset_state()
        # /comfy/generate music 条目可提交（200 受理链）
        r = call("POST", "/comfy/generate",
                 body=b'{"model": "hcs-music", "params": {"prompt": "song"}}',
                 client_ip=CALLER_IP)
        rec("A-6a mode: music entry -> 200 accepted (no closed-set refusal)",
            r.get("status") == 200 and bool((_body_of(r) or {}).get("prompt_id")),
            "status=%s body=%r" % (r.get("status"), _body_of(r)))
        # 坏形条目（references 非 dict·无 last-good 对象）→ /comfy/generate
        # 403 registry_load_rejected（state None 臂·同一码表映射）
        rf.invalidate()
        _write_models(local="models:\n  hcs-bad:\n    workflow: hcs_img.json\n"
                            "    references: [a]\n")
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            r2 = call("POST", "/comfy/generate",
                      body=b'{"model": "hcs-img"}', client_ip=CALLER_IP)
        er = _err_of(r2)
        rec("A-6b bad-shape entry -> /comfy/generate 403 registry_load_rejected "
            "+ detail names entry (not registry_path_unset)",
            r2.get("status") == 403
            and isinstance(er, dict)
            and er.get("code") == "registry_load_rejected"
            and "references" in (er.get("message") or ""),
            "status=%s body=%r" % (r2.get("status"), er))
        _reset_state()
        # 逐条模板 skip → degraded：条目指向缺位模板文件
        _write_models(local="models:\n  hcs-notmpl:\n    workflow: missing.json\n")
        cg._REG_FACE = None
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            jb = _body_of(_status(call)) or {}
        rec("A-6c template-missing entry -> status degraded + entry_rejections",
            jb.get("load_state") == "degraded"
            and any(r.get("name") == "hcs-notmpl"
                    and r.get("layer") == "template"
                    for r in jb.get("entry_rejections") or []),
            "state=%r rej=%r" % (jb.get("load_state"), jb.get("entry_rejections")))
        # degraded 时 /comfy/prompt 提交图带权重 → 403 registry_degraded
        graph = json.dumps({"1": {"class_type": "CheckpointLoaderSimple",
                                  "inputs": {"ckpt_name": "HCS_base.safetensors"}},
                            "2": {"class_type": "SaveImage",
                                  "inputs": {"images": ["1", 0]}}}).encode()
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            r3 = call("POST", "/comfy/prompt",
                      body=json.dumps({"prompt": json.loads(graph)}).encode(),
                      client_ip=CALLER_IP)
        rec("A-6d degraded face -> /comfy/prompt 403 registry_degraded",
            r3.get("status") == 403
            and _err_of(r3) == "registry_degraded",
            "status=%s body=%r" % (r3.get("status"), _body_of(r3)))
        _reset_state()
        # 申报缺位 → /comfy/generate 403 registry_path_unset（既有钉）
        _write_decl(registry_present=False, caller_ips="present")
        rf.invalidate()
        cg._REG_FACE = None
        r4 = call("POST", "/comfy/generate", body=b'{"model": "hcs-img"}',
                  client_ip=CALLER_IP)
        rec("A-6e declaration absent -> /comfy/generate 403 registry_path_unset",
            r4.get("status") == 403
            and _err_of(r4).get("code") == "registry_path_unset",
            "status=%s body=%r" % (r4.get("status"), _body_of(r4)))
        _reset_state()
        # ---- 四态等值格（TK-MAINT-ISSUE12-OBS-CLEAN-20261229-1 S-1）：
        # _registry_load_state 薄包装收单后与 _registry_status_load_state
        # 同实现源：四态各构造一次，断言 _registry_load_state() ==
        # _registry_status_load_state(*registry_load()[1:]) 且等于目标态名
        # （两次调用之间零文件改动，守卫命中零重算，state/why 恒定）。
        def _eq(state_name, tag):
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                a = cg._registry_load_state()
                b = cg._registry_status_load_state(*rf.registry_load()[1:])
            rec("A-6eq %s: _registry_load_state == "
                "_registry_status_load_state (*registry_load()[1:]) == %r"
                % (tag, state_name),
                a == b == state_name, "load=%r status=%r" % (a, b))

        _reset_state()          # ok：合法面装载
        _eq("ok", "ok")
        # degraded：A-6c 形制（缺位模板逐条 skip）＋ _REG_FACE 作废
        _write_models(local="models:\n  hcs-notmpl:\n"
                       "    workflow: missing.json\n")
        cg._REG_FACE = None
        _eq("degraded", "degraded")
        # last_good_kept：先装合法面（registry_load() 一次）再删 models.yaml
        # 不 invalidate → _CACHE 在岗保旧
        _reset_state()
        rf.registry_load()
        os.remove(os.path.join(REG, "models.yaml"))
        _eq("last_good_kept", "last_good_kept")
        # unavailable：申报缺位 + rf.invalidate()（无在岗缓存）
        _write_decl(registry_present=False, caller_ips="present")
        rf.invalidate()
        cg._REG_FACE = None
        _eq("unavailable", "unavailable")
        # ---- A-6f 纯 absent：无在岗缓存 + models.yaml 缺位 → 403
        # registry_file_absent（_registry_entry_or_none → _registry_403_body
        # ("absent") → w == "absent" 命中）
        _reset_state()
        os.remove(os.path.join(REG, "models.yaml"))
        rf.invalidate()
        cg._REG_FACE = None
        r6 = call("POST", "/comfy/generate", body=b'{"model": "hcs-img"}',
                  client_ip=CALLER_IP)
        rec("A-6f absent no cache -> /comfy/generate 403 "
            "registry_file_absent",
            r6.get("status") == 403
            and _err_of(r6).get("code") == "registry_file_absent",
            "status=%s body=%r" % (r6.get("status"), _body_of(r6)))
        # ---- A-6g 保旧反向钉：直调纯函数钉死 last-good 先行覆盖
        # （:811 last-good 命中先于 :815 absent 臂 → registry_load_rejected，
        # detail 含原 why 字面）
        g = cg._registry_403_body("absent (last-good kept)")
        rec("A-6g absent (last-good kept) -> registry_load_rejected "
            "(last-good first) + detail carries why",
            g.get("error") == "registry_load_rejected"
            and "absent (last-good kept)" in (g.get("detail") or ""),
            "body=%r" % (g,))
        # ---- A-6h 解析臂：直调纯函数钉死 shape/parse rejected +
        # read/parse failed → registry_parse_failed
        h = cg._registry_403_body(
            "shape/parse rejected: models.yaml read/parse failed: boom")
        rec("A-6h shape/parse rejected read/parse failed -> "
            "registry_parse_failed",
            h.get("error") == "registry_parse_failed",
            "body=%r" % (h,))
        _reset_state()
    finally:
        stop()


# ============================================================================
# A-8 安全与体积
# ============================================================================
def a8_security_volume():
    key_raw, call, stop = _start()
    try:
        _reset_state()
        backup_root = os.path.join(TMP, "registry-content-backups")
        backup_before = set(os.listdir(backup_root)) \
            if os.path.isdir(backup_root) else set()
        lib_content = json.dumps(TPL_IMG)
        for tag, path in (("dotdot", "../x.json"), ("drive", "C:/x.json"),
                          ("unc", "\\\\NAS\\x.json"), ("bak", "a/bak.json")):
            manifest = hashlib.sha256(json.dumps(
                [{"path": path, "sha256": _sha256_text(lib_content)}],
                sort_keys=True, separators=(",", ":"),
                ensure_ascii=False).encode("utf-8")).hexdigest()
            body = _sync_body(
                "v-a8-" + tag,
                workflow_library={"manifest_sha256": manifest,
                                  "files": [{"path": path,
                                             "sha256": _sha256_text(lib_content),
                                             "content": lib_content}]})
            r = call("POST", "/comfy/admin/registry-content-sync", body=body,
                     client_ip=CALLER_IP)
            rec("A-8 path traversal %s -> 400 unsafe_target_path, zero write"
                % tag,
                r.get("status") == 400
                and _err_of(r).get("code") == "unsafe_target_path"
                and not os.path.exists(os.path.join(REG, "workflows", "x.json")),
                "status=%s body=%r" % (r.get("status"), _body_of(r)))
        # 单文件 >2 MiB → 413
        big = "x" * (2 * 1024 * 1024 + 1)
        body = _sync_body("v-a8-big",
                          workflow_library={"manifest_sha256": manifest,
                                            "files": [{"path": "big.json",
                                                       "sha256": _sha256_text(big),
                                                       "content": big}]})
        r = call("POST", "/comfy/admin/registry-content-sync", body=body,
                 client_ip=CALLER_IP)
        rec("A-8 single file >2 MiB -> 413 payload_too_large",
            r.get("status") == 413
            and _err_of(r).get("code") == "payload_too_large",
            "status=%s" % r.get("status"))
        # sha256 不符 → 400 hash_mismatch 零落盘
        before = _sha(os.path.join(REG, "models.yaml"))
        body = _sync_body("v-a8-hash",
                          weight_registry={"sha256": "0" * 64,
                                           "content": "models:\n"})
        r = call("POST", "/comfy/admin/registry-content-sync", body=body,
                 client_ip=CALLER_IP)
        rec("A-8 sha256 mismatch -> 400 hash_mismatch, file unchanged",
            r.get("status") == 400
            and _err_of(r).get("code") == "hash_mismatch"
            and _sha(os.path.join(REG, "models.yaml")) == before,
            "status=%s body=%r" % (r.get("status"), _body_of(r)))
        # files >512 → 413
        files = [{"path": "f%03d.json" % i, "sha256": "0" * 64,
                  "content": "{}"} for i in range(513)]
        body = _sync_body("v-a8-count",
                          workflow_library={"manifest_sha256": "0" * 64,
                                            "files": files})
        r = call("POST", "/comfy/admin/registry-content-sync", body=body,
                 client_ip=CALLER_IP)
        rec("A-8 files >512 -> 413 payload_too_large",
            r.get("status") == 413
            and _err_of(r).get("code") == "payload_too_large",
            "status=%s" % r.get("status"))
        # 零备份：安全/体积拒放臂不写 backup 目录（基线差集零新增）
        backup_after = set(os.listdir(backup_root)) \
            if os.path.isdir(backup_root) else set()
        rec("A-8 refusals leave zero new backup dirs",
            backup_after == backup_before,
            "new=%s" % sorted(backup_after - backup_before))
    finally:
        stop()


# ============================================================================
# A-9 幂等、版本与回滚 / A-10 审计与旧面零回归（audit 臂）
# ============================================================================
def a9_a10_idempotency_rollback_audit():
    key_raw, call, stop = _start()
    try:
        _reset_state()
        before_rows = len(_audit_rows())
        good = "models:\n  hcs-img:\n    workflow: hcs_img.json\n    mode: image\n"
        body = _sync_body("v-a9-1", weight_registry={
            "sha256": _sha256_text(good), "content": good})
        r1 = call("POST", "/comfy/admin/registry-content-sync", body=body,
                  client_ip=CALLER_IP)
        r2 = call("POST", "/comfy/admin/registry-content-sync", body=body,
                  client_ip=CALLER_IP)
        r3 = call("POST", "/comfy/admin/registry-content-sync", body=body,
                  client_ip=CALLER_IP)
        rec("A-9a same version same content x3 -> first applied, repeats "
            "200 applied:false",
            r1.get("status") == 200 and _body_of(r1).get("applied") is True
            and all(_body_of(x).get("applied") is False for x in (r2, r3))
            and all(x.get("status") == 200 for x in (r2, r3)),
            "statuses=%s bodies=%r" % ([r1.get("status"), r2.get("status"),
                                        r3.get("status")],
                                       [_body_of(x) for x in (r2, r3)]))
        rec("A-9b idempotent repeats -> exactly 1 audit row",
            len([r for r in _audit_rows()[before_rows:]
                 if r.get("new") == "v-a9-1"]) == 1,
            "rows=%r" % _audit_rows()[before_rows:])
        r_old = call("POST", "/comfy/admin/registry-content-sync",
                     body=_sync_body("v-a9-0", weight_registry={
                         "sha256": _sha256_text(good), "content": good}),
                     client_ip=CALLER_IP)
        rec("A-9c older version -> 409 stale_version",
            r_old.get("status") == 409
            and _err_of(r_old).get("code") == "stale_version",
            "status=%s body=%r" % (r_old.get("status"), _body_of(r_old)))
        other = "models:\n  hcs-other:\n    workflow: hcs_img.json\n    mode: image\n"
        r_diff = call("POST", "/comfy/admin/registry-content-sync",
                      body=_sync_body("v-a9-1", weight_registry={
                          "sha256": _sha256_text(other), "content": other}),
                      client_ip=CALLER_IP)
        rec("A-9d same version different content -> 409 "
            "content_mismatch_for_version",
            r_diff.get("status") == 409
            and _err_of(r_diff).get("code") == "content_mismatch_for_version",
            "status=%s body=%r" % (r_diff.get("status"), _body_of(r_diff)))
        # 写后形状拒载臂 → 422 registry_reload_rejected + 全量回滚：
        # 合法内容过预检后写后重读，若外部并发坏形已在场则写后
        # registry_load 拒载 → 回滚。构造：先把坏形文件写进磁盘（守卫
        # 换代在场），推合法内容（预检针对合成文本合法）→ 写后重读
        # 读到坏形 → 422。坏形文件由外部动作模拟并发改动。
        _reset_state()
        good2 = "models:\n  hcs-img:\n    workflow: hcs_img.json\n    mode: image\n"
        _write_models()   # 合法面在场（守卫缓存命中）
        r422 = call("POST", "/comfy/admin/registry-content-sync",
                    body=_sync_body("v-a9-422", weight_registry={
                        "sha256": _sha256_text(good2), "content": good2}),
                    client_ip=CALLER_IP)
        rec("A-9e legal apply -> 200 (guard reload ok)",
            r422.get("status") == 200
            and _body_of(r422).get("applied") is True,
            "status=%s body=%r" % (r422.get("status"), _body_of(r422)))
        # 422 回滚臂直证：写后 registry_load 拒载时 _content_sync_rollback
        # 按备份逐字节恢复（以直证格 A-9f 覆盖回滚函数本体）
        # 直接直证回滚函数：备份后写坏目标再回滚 → 逐字节恢复
        _reset_state()
        tgt = os.path.join(REG, "models.yaml")
        orig = open(tgt, "rb").read()
        bdir = os.path.join(TMP, "rb-test")
        os.makedirs(bdir, exist_ok=True)
        with open(os.path.join(bdir, "models.yaml"), "wb") as f:
            f.write(orig)
        cg._content_sync_atomic_write(tgt, b"corrupt")
        cg._content_sync_rollback(
            bdir, [{"path": "models.yaml",
                    "sha256": hashlib.sha256(orig).hexdigest(),
                    "size": len(orig)}])
        rec("A-9f rollback restores target byte-equal from backup",
            open(tgt, "rb").read() == orig, "")
        rec("A-9g no .tmp residue after rollback",
            not any(n.endswith(".tmp") for n in os.listdir(REG)), "")
        # A-10 审计五键形制
        rows = _audit_rows()
        rec("A-10a content_sync audit rows carry five keys "
            "ts/key_fp/object/old/new",
            bool(rows) and all(set(r) == {"ts", "key_fp", "object",
                                          "old", "new"} for r in rows),
            "rows=%r" % rows[:2])
        # 400 臂不落审计行
        n0 = len(_audit_rows())
        call("POST", "/comfy/admin/registry-content-sync", body=b"",
             client_ip=CALLER_IP)
        rec("A-10b 400 shape refusal leaves zero audit rows",
            len(_audit_rows()) == n0,
            "before=%d after=%d" % (n0, len(_audit_rows())))
    finally:
        stop()


def main():
    print("registry hash + content sync guard (py=%s)" % sys.version.split()[0])
    a1_a2_routes_auth()
    a3_a4_hash_semantics()
    a5_a7_apply_local_protect()
    a6_music_and_403()
    a8_security_volume()
    a9_a10_idempotency_rollback_audit()
    fails = [r for r in RESULTS if not r[1]]
    print("\nRESULT: %d passed, %d failed" % (len(RESULTS) - len(fails),
                                              len(fails)))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
