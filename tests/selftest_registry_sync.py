#!/usr/bin/env python3
r"""TK-FEAT-REGISTRY-SYNC-20261225-1 行为钉册（S1–S8）：POST /comfy/admin/registry-sync
注册表同步受理面。

判据真源＝票 §②-4（S1 接口存在性／S2 体形制／S3 鉴权面注入形制／S4 同步生效
／S5 回执与失败态／S6 幂等与单调／S7 审计行／S8 不转存）＋§③ 验收（V-5 计数
直证／V-7 双面核代码面 grep 臂／V-8 五键钉）。

形制＝in-process 免真机（沿 switchctrl/registry_consume 先例＝start_runtime＋
handle_request＝middlewares 全在岗；GATEWAY_WORK/GATEWAY_PROFILE/COMFY_ROOT/
申报件全指系统 temp＝零仓内落盘）。夹具申报件＝真件副本改 registry_paths 指
temp 注册表夹具＋sync_caller_ips 指夹具源 IP。夹具一律经 handle_request 带
req["client_ip"] 注入（订正 v2 必补①·与 _gate_dispatch 透传同源·经
_runtime_fixed_async 的 mr["client_ip"] 挂值到达 handler·禁止直调 handler）；
req 缺 client_ip 键 → handler 缺位 fail-closed 恒 403 格。S4 夹具纪律：
夹具外手动 invalidate() 禁止（同步臂守卫换代重读、不调 invalidate()，
保 last-good 保旧入口·夹具只改文件）。

执行腿桩计（run_split/run_passthrough＝registry_consume 先例）＝零真宿主提交。
解释器口径＝基座 anaconda（aiohttp/yaml 在岗）。exit≠0 即红。
"""
import io
import json
import os
import sys
import contextlib
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
PKG = os.path.join(ROOT, "gateway", "plugins", "comfy_split")

for _pk in ("HTTP_PROXY", "HTTPS_PROXY", "ALL_PROXY",
            "http_proxy", "https_proxy", "all_proxy"):
    os.environ.pop(_pk, None)
os.environ["NO_PROXY"] = "127.0.0.1,localhost"

import tempfile  # noqa: E402

TMP = tempfile.mkdtemp(prefix="registry_sync_")

# 夹具注册表目录＝temp 内自造（＝base_dir 对表＝models.yaml 同目录语义）
REG = os.path.join(TMP, "roundabout_fixture")
os.makedirs(os.path.join(REG, "workflows"))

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

MODELS_BASE = """\
models:
  fxt-img:
    workflow: fxt_img.json
    mode: image
    capabilities: ["text-to-image"]
  fxt-vid:
    workflow: fxt_vid.json
    mode: video
    capabilities: ["text-to-video"]
"""

FIX_DECL = os.path.join(TMP, "registry_sync_declaration.json")
_decl_live = json.load(open(os.path.join(PKG, "plugin_declaration.json"),
                            encoding="utf-8"))
CALLER_IP = "192.168.31.230"   # 夹具源 IP（与现网 config key_snapshot_source_ips
                               # 同面值·两本账分立·夹具申报面自持填值）


def _write_decl(registry_present=True, caller_ips="present"):
    """申报夹具现写：registry_paths 指 temp（present=False＝整节缺位）；
    sync_caller_ips：'present' 填 [CALLER_IP]／'absent' 删节／列表原样写入。"""
    d = json.loads(json.dumps(_decl_live))
    if registry_present:
        d["registry_paths"] = {"instances": [
            {"name": "fxt-A",
             "models": os.path.join(REG, "models.yaml"),
             "vram_gb": 24.0},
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
    time.sleep(0.01)   # mtime_ns 分辨窗（守卫一拍语义＝改后必新读）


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
    time.sleep(0.01)   # mtime_ns 分辨窗


def _reg_stat():
    return os.stat(os.path.join(REG, "models.yaml"))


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


def _audit_rows():
    audit = os.path.join(TMP, "comfy-admin-audit.jsonl")
    if not os.path.isfile(audit):
        return []
    with open(audit, encoding="utf-8") as f:
        return [json.loads(x) for x in f if x.strip()]


def _sync_rows():
    return [r for r in _audit_rows() if r.get("object") == "registry_sync"]


def _reset_sync_state():
    """臂间状态复位：最高版复位＋缓存/守卫缓存清＋夹具申报与注册表恢复标准面。"""
    cg._SYNC_HIGHEST_VERSION = None
    cg._SYNC_CALLER_IPS_CACHE = None
    cg._SYNC_CALLER_IPS_STAMP = None
    rf.invalidate()
    _write_decl(True, "present")
    _write_models()


# ============================================================================
# S1 接口存在性＋S2 体形制＋S3 鉴权面（runtime 面·注入形制夹具）
# ============================================================================
def s1_s2_s3_runtime():
    key_raw = "registry-sync-fixture-key"
    orig_sp, orig_pp = cg.run_split, cg.run_passthrough
    cg.run_split = lambda job, lane=None: None
    cg.run_passthrough = lambda job: None
    handle = cg.start_runtime(cfg={})
    try:
        def call(method, path, headers=None, body=b"", client_ip="__default__"):
            hdrs = headers if headers is not None else {
                "x-api-key": key_raw, "User-Agent": "NASGateway/1.0"}
            req = {"method": method, "path": path, "headers": hdrs, "body": body}
            if client_ip != "__default__":
                req["client_ip"] = client_ip   # 缺键形制＝__default__ 外的显式注入
            return cg.handle_request(req)

        def call_nocip(method, path, headers=None, body=b""):
            """req 无 client_ip 键（缺位形制·必补① fail-closed 格）."""
            return cg.handle_request({
                "method": method, "path": path,
                "headers": headers if headers is not None else {
                    "x-api-key": key_raw, "User-Agent": "NASGateway/1.0"},
                "body": body})

        good_body = json.dumps({"registry_version": "v-sync-s1",
                                "instances": ["fxt-A"]}).encode("utf-8")
        _reset_sync_state()

        # --- S1 接口存在性：POST 可达（200/400/403/409 之一·零 502/404）
        r = call("POST", "/comfy/admin/registry-sync", body=good_body,
                 client_ip=CALLER_IP)
        rec("S1a POST /comfy/admin/registry-sync reachable via handle_request "
            "(no 502/404)",
            r.get("status") in (200, 400, 403, 409),
            "status=%s body=%r" % (r.get("status"), _body_of(r)))
        # GET 同路径 → 405 折形制 http_error_405
        rg = call("GET", "/comfy/admin/registry-sync", client_ip=CALLER_IP)
        rec("S1b GET same path -> 405 folded http_error_405",
            rg.get("status") == 405 and _err_of(rg).get("code") == "http_error_405",
            "status=%s body=%r" % (rg.get("status"), _body_of(rg)))

        # --- S2 体形制：枚举坏体 → 400 bad_sync_body
        bads = (("empty", b""),
                ("notjson", b"{"),
                ("missing-key", b'{"registry_version": "v1"}'),
                ("version-not-str", b'{"registry_version": 1, "instances": ["fxt-A"]}'),
                ("version-empty", b'{"registry_version": "", "instances": ["fxt-A"]}'),
                ("version-too-long", json.dumps(
                    {"registry_version": "v" * 257, "instances": ["fxt-A"]}).encode()),
                ("instances-not-array", b'{"registry_version": "v1", "instances": "fxt-A"}'),
                ("instances-empty", b'{"registry_version": "v1", "instances": []}'),
                ("instances-non-str", b'{"registry_version": "v1", "instances": [1]}'),
                ("extra-key", b'{"registry_version": "v1", "instances": ["fxt-A"], "x": 1}'))
        allok, seen = True, []
        for tag, bb in bads:
            rb = call("POST", "/comfy/admin/registry-sync", body=bb,
                      client_ip=CALLER_IP)
            ok = (rb.get("status") == 400
                  and _err_of(rb).get("code") == "bad_sync_body"
                  and _err_of(rb).get("type") == "shape_error")
            allok = allok and ok
            seen.append("%s=%s" % (tag, rb.get("status")))
        rec("S2a bad bodies x10 -> 400 named bad_sync_body (shape_error family)",
            allok, "seen=%s" % seen)
        # 内容键 → 400 content_not_accepted（逐枚注册表数据键）
        allc = True
        for ck in ("models", "workflow", "bindings", "params", "entries"):
            cb = json.dumps({"registry_version": "v-c", "instances": ["fxt-A"],
                             ck: []}).encode()
            rc = call("POST", "/comfy/admin/registry-sync", body=cb,
                      client_ip=CALLER_IP)
            allc = allc and rc.get("status") == 400 \
                and _err_of(rc).get("code") == "content_not_accepted"
        rec("S2b registry content keys x5 -> 400 named content_not_accepted",
            allc, "")
        # 未知实例名 → 400 unknown_instance
        ru = call("POST", "/comfy/admin/registry-sync",
                  body=b'{"registry_version": "v-u", "instances": ["no-such-inst"]}',
                  client_ip=CALLER_IP)
        rec("S2c unknown instance -> 400 named unknown_instance",
            ru.get("status") == 400 and _err_of(ru).get("code") == "unknown_instance",
            "status=%s body=%r" % (ru.get("status"), _body_of(ru)))
        # 400 臂不落同步审计行（S1a 合法受理行已落·以受理行数为基线）
        base_sync_rows = len(_sync_rows())
        rb = call("POST", "/comfy/admin/registry-sync", body=b"",
                  client_ip=CALLER_IP)
        rec("S2d 400 shape refusals leave zero sync audit rows",
            rb.get("status") == 400 and len(_sync_rows()) == base_sync_rows,
            "base=%d after=%d" % (base_sync_rows, len(_sync_rows())))

        # --- S3 鉴权面（注入形制夹具·进程内零闸语义下测 handler 层合取）
        _reset_sync_state()
        # UA 不合 → 403
        r1 = call("POST", "/comfy/admin/registry-sync",
                  headers={"x-api-key": key_raw, "User-Agent": "curl/8.0"},
                  body=good_body, client_ip=CALLER_IP)
        rec("S3a UA not NASGateway/ -> 403 caller_not_pool_gateway",
            r1.get("status") == 403
            and _err_of(r1).get("code") == "caller_not_pool_gateway",
            "status=%s body=%r" % (r1.get("status"), _body_of(r1)))
        # IP 不合 → 403
        r2 = call("POST", "/comfy/admin/registry-sync", body=good_body,
                  client_ip="10.9.9.9")
        rec("S3b source IP not in sync_caller_ips -> 403 caller_not_pool_gateway",
            r2.get("status") == 403
            and _err_of(r2).get("code") == "caller_not_pool_gateway",
            "status=%s body=%r" % (r2.get("status"), _body_of(r2)))
        # 缺 client_ip 键 → 403 fail-closed（必补① 缺位格）
        r3 = call_nocip("POST", "/comfy/admin/registry-sync", body=good_body)
        rec("S3c req missing client_ip key -> 403 fail-closed (injection absent)",
            r3.get("status") == 403
            and _err_of(r3).get("code") == "caller_not_pool_gateway",
            "status=%s body=%r" % (r3.get("status"), _body_of(r3)))
        # client_ip 挂 None → 403
        r4 = call("POST", "/comfy/admin/registry-sync", body=good_body,
                  client_ip=None)
        rec("S3d client_ip=None -> 403 fail-closed",
            r4.get("status") == 403
            and _err_of(r4).get("code") == "caller_not_pool_gateway",
            "status=%s" % r4.get("status"))
        # X-Forwarded-For 兜底禁：IP 不合但 XFF 自报在册 → 仍 403
        r5 = call("POST", "/comfy/admin/registry-sync",
                  headers={"x-api-key": key_raw, "User-Agent": "NASGateway/1.0",
                           "X-Forwarded-For": CALLER_IP},
                  body=good_body, client_ip="10.9.9.9")
        rec("S3e X-Forwarded-For spoofed in-roster IP -> still 403 (no XFF fallback)",
            r5.get("status") == 403
            and _err_of(r5).get("code") == "caller_not_pool_gateway",
            "status=%s" % r5.get("status"))
        # sync_caller_ips 申报缺位 → 恒拒 403（fail-closed·缺位不猜）
        _write_decl(True, "absent")
        cg._SYNC_CALLER_IPS_CACHE = None
        r6 = call("POST", "/comfy/admin/registry-sync", body=good_body,
                  client_ip=CALLER_IP)
        rec("S3f sync_caller_ips absent -> fail-closed 403",
            r6.get("status") == 403
            and _err_of(r6).get("code") == "caller_not_pool_gateway",
            "status=%s" % r6.get("status"))
        # UA∧IP 全合 → 不落 403（同步臂 200）
        _reset_sync_state()
        r7 = call("POST", "/comfy/admin/registry-sync", body=good_body,
                  client_ip=CALLER_IP)
        rec("S3g UA and IP both match -> not 403 (sync arm applies)",
            r7.get("status") == 200 and _body_of(r7).get("applied") is True,
            "status=%s body=%r" % (r7.get("status"), _body_of(r7)))
        # 合取在版本比对之前：旧版本但 UA 不合 → 403 非 409（防探知最高版）
        r8 = call("POST", "/comfy/admin/registry-sync",
                  headers={"x-api-key": key_raw, "User-Agent": "curl/8.0"},
                  body=b'{"registry_version": "a-old", "instances": ["fxt-A"]}',
                  client_ip=CALLER_IP)
        rec("S3h conjunction before version compare: stale + bad UA -> 403 not 409",
            r8.get("status") == 403, "status=%s" % r8.get("status"))
    finally:
        cg.stop_runtime(handle)
        cg.run_split = orig_sp
        cg.run_passthrough = orig_pp


# ============================================================================
# S4 同步生效＋S5 回执失败态（夹具外手动 invalidate 禁止）
# ============================================================================
def s4_s5_runtime():
    key_raw = "registry-sync-fixture-key"
    orig_sp, orig_pp = cg.run_split, cg.run_passthrough
    cg.run_split = lambda job, lane=None: None
    cg.run_passthrough = lambda job: None
    handle = cg.start_runtime(cfg={})
    try:
        def call_sync(version, instances=("fxt-A",), headers=None,
                      client_ip=CALLER_IP):
            return cg.handle_request({
                "method": "POST", "path": "/comfy/admin/registry-sync",
                "headers": headers if headers is not None else {
                    "x-api-key": key_raw, "User-Agent": "NASGateway/1.0"},
                "body": json.dumps(
                    {"registry_version": version,
                     "instances": list(instances)}).encode("utf-8"),
                "client_ip": client_ip})

        # S4：夹具注册表增名（local 追加）→ 下达同步指令 → reload ok＋names 含新名
        _reset_sync_state()
        _write_models(local="models:\n  fxt-sync-new:\n    workflow: fxt_img.json\n")
        # 夹具纪律：只改文件，零手动 invalidate —— 同步臂守卫换代重读
        # （不调 invalidate()，保 last-good 保旧入口）
        r = call_sync("v-s4-1")
        jb = _body_of(r) or {}
        rec("S4a sync after registry add-name -> reload ok + names contain new name",
            r.get("status") == 200 and jb.get("reload") == "ok"
            and "fxt-sync-new" in (jb.get("names") or [])
            and jb.get("applied") is True,
            "status=%s body=%r" % (r.get("status"), jb))
        hit = rf.resolve_entry("fxt-sync-new")
        rec("S4b resolve_entry new name hits after sync (zero restart, "
            "no manual invalidate outside handler)",
            len(hit) == 6, "hit=%r" % (hit[:1] if hit else hit,))

        # S5 坏形文件 → last_good_kept＋具名 detail（不谎报 ok）
        # 前置：合法面先读入 _CACHE（last-good 对象在场·坏形不撤已装值语义·
        # 同步臂守卫换代重读（不调 invalidate()，保 last-good 保旧入口）后
        # 坏形重读由 last-good 保旧臂回显）
        _reset_sync_state()
        rf.registry_load()
        _write_models(local="models:\n  fxt-bad:\n    workflow: fxt_img.json\n"
                            "    aliases: not-a-list\n")
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            r2 = call_sync("v-s5-1")
        jb2 = _body_of(r2) or {}
        rec("S5a bad-shape file -> reload last_good_kept + named detail, not ok",
            r2.get("status") == 200 and jb2.get("reload") == "last_good_kept"
            and "last-good" in (jb2.get("detail") or "")
            and "fxt-img" in (jb2.get("names") or []),
            "status=%s body=%r" % (r2.get("status"), jb2))

        # S5 申报缺位 → unavailable＋detail registry_path_unset
        _reset_sync_state()
        _write_decl(registry_present=False, caller_ips="present")
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            r3 = call_sync("v-s5-2")
        jb3 = _body_of(r3) or {}
        rec("S5b registry_paths absent -> reload unavailable + detail "
            "registry_path_unset",
            r3.get("status") == 200 and jb3.get("reload") == "unavailable"
            and jb3.get("detail") == "registry_path_unset"
            and jb3.get("names") == [],
            "status=%s body=%r" % (r3.get("status"), jb3))
    finally:
        cg.stop_runtime(handle)
        cg.run_split = orig_sp
        cg.run_passthrough = orig_pp


# ============================================================================
# S6 幂等与单调＋S7 审计行＋S8 不转存＋V-5/V-8 计数直证
# ============================================================================
def s6_s7_s8_runtime():
    key_raw = "registry-sync-fixture-key"
    orig_sp, orig_pp = cg.run_split, cg.run_passthrough
    cg.run_split = lambda job, lane=None: None
    cg.run_passthrough = lambda job: None
    handle = cg.start_runtime(cfg={})
    try:
        def call_sync(version, headers=None, client_ip=CALLER_IP):
            return cg.handle_request({
                "method": "POST", "path": "/comfy/admin/registry-sync",
                "headers": headers if headers is not None else {
                    "x-api-key": key_raw, "User-Agent": "NASGateway/1.0"},
                "body": json.dumps(
                    {"registry_version": version,
                     "instances": ["fxt-A"]}).encode("utf-8"),
                "client_ip": client_ip})

        _reset_sync_state()
        before_sync_rows = len(_sync_rows())
        # 重读计数器：包裹 _registry_face.registry_load（handler 消费面单源）
        orig_load = cg._registry_face.registry_load
        count = {"n": 0}

        def counting_load():
            count["n"] += 1
            return orig_load()

        cg._registry_face.registry_load = counting_load
        try:
            # 首发同步臂 → 200 applied:true（恰 1 次 registry_load）
            r1 = call_sync("v-s6-2")
            n_first = count["n"]
            # 同版本重复 3 次 → 幂等臂 applied:false（恰 1 次 registry_load·缓存命中）
            r2 = call_sync("v-s6-2")
            r3 = call_sync("v-s6-2")
            r4 = call_sync("v-s6-2")
            n_after = count["n"]
        finally:
            cg._registry_face.registry_load = orig_load
        rec("S6a same version x3 after first -> applied:false, terminal state same",
            all(_body_of(x).get("applied") is False for x in (r2, r3, r4))
            and all(x.get("status") == 200 for x in (r1, r2, r3, r4)),
            "first=%r reps=%r" % (r1.get("status"),
                                  [_body_of(x) for x in (r2, r3, r4)]))
        rec("V5a reload count: sync arm 1 load, idempotent arms 1 load each "
            "(cache hit, zero reparse)",
            n_first == 1 and n_after == 4,
            "first_loads=%d after_loads=%d" % (n_first, n_after))
        sync_new = _sync_rows()[before_sync_rows:]
        rec("V5b audit rows for repeated version: exactly 1 row",
            len([r for r in sync_new if r.get("new") == "v-s6-2"]) == 1
            and all(r.get("object") == "registry_sync" for r in sync_new),
            "rows=%r" % sync_new)
        # 旧版本 → 409 stale_version 且不作废缓存（重读计数不变·零 registry_load）
        count["n"] = 0
        cg._registry_face.registry_load = counting_load
        try:
            r_old = call_sync("v-s6-1")
            n_old = count["n"]
        finally:
            cg._registry_face.registry_load = orig_load
        rec("S6b older version -> 409 stale_version, zero registry_load touched",
            r_old.get("status") == 409
            and _err_of(r_old).get("code") == "stale_version"
            and _err_of(r_old).get("type") == "conflict" and n_old == 0,
            "status=%s body=%r loads=%d" % (r_old.get("status"),
                                            _body_of(r_old), n_old))

        # S7 审计行：受理/403/409 各一行五键；400 不落行（S2d 已钉）
        _reset_sync_state()
        before = len(_audit_rows())
        ok_r = call_sync("v-s7-1")
        bad_ua = call_sync("v-s7-2", headers={
            "x-api-key": key_raw, "User-Agent": "curl/8.0"})
        stale = call_sync("v-s7-0")   # 低于 v-s7-1 → 409
        rows = _audit_rows()[before:]
        sync_rows = [r for r in rows if r.get("object") == "registry_sync"]
        rec("S7a accept/403/409 each one row, five keys ts/key_fp/object/old/new",
            ok_r.get("status") == 200 and bad_ua.get("status") == 403
            and stale.get("status") == 409 and len(sync_rows) == 3
            and all(set(r) == {"ts", "key_fp", "object", "old", "new"}
                    for r in sync_rows),
            "statuses=%s rows=%r" % ((ok_r.get("status"), bad_ua.get("status"),
                                      stale.get("status")), sync_rows))
        rec("S7b key_fp computed from x-api-key header (8-hex), old/new chain",
            sync_rows and all(isinstance(r.get("key_fp"), str)
                              and len(r.get("key_fp") or "") == 8
                              for r in sync_rows)
            and sync_rows[0].get("old") is None
            and sync_rows[0].get("new") == "v-s7-1"
            and sync_rows[1].get("new") == "v-s7-2"
            and sync_rows[2].get("old") == "v-s7-1"
            and sync_rows[2].get("new") == "v-s7-0",
            "rows=%r" % sync_rows)
        # fp_of 异常兜底：用抛错桩替换 _keyauth.fp_of → key_fp null，行照落
        # （vendor fp_of 用 surrogateescape 编码不抛·异常臂以桩直证 try 兜底）
        _reset_sync_state()
        orig_fp = cg._keyauth.fp_of

        def _boom(_raw):
            raise UnicodeEncodeError("utf-8", _raw, 0, 1, "non-ascii boom")

        cg._keyauth.fp_of = _boom
        try:
            r_fp = call_sync("v-s7-fp")
        finally:
            cg._keyauth.fp_of = orig_fp
        fp_rows = [r for r in _sync_rows() if r.get("new") == "v-s7-fp"]
        rec("S7c fp_of exception fallback -> key_fp null, audit row still lands",
            r_fp.get("status") == 200 and len(fp_rows) == 1
            and fp_rows[0].get("key_fp") is None,
            "status=%s rows=%r" % (r_fp.get("status"), fp_rows))

        # S8 不转存：接口零写注册表文件（mtime_ns/size 同步前后不变）
        _reset_sync_state()
        _write_models(local="models:\n  fxt-s8:\n    workflow: fxt_img.json\n")
        st_before = _reg_stat()
        r8 = call_sync("v-s8-1")
        st_after = _reg_stat()
        rec("S8a sync arm zero-write: registry file mtime_ns/size unchanged",
            r8.get("status") == 200
            and (st_before.st_mtime_ns, st_before.st_size)
                == (st_after.st_mtime_ns, st_after.st_size),
            "before=(%d,%d) after=(%d,%d)"
            % (st_before.st_mtime_ns, st_before.st_size,
               st_after.st_mtime_ns, st_after.st_size))
    finally:
        cg.stop_runtime(handle)
        cg.run_split = orig_sp
        cg.run_passthrough = orig_pp


# ============================================================================
# 静态面：V-7 双面核代码面 grep 臂（handler 零写注册表文件面）＋申报形状臂
# ============================================================================
def static_pins():
    src = open(os.path.join(PKG, "split_gateway.py"),
               encoding="utf-8").read()
    # handler 体段提取：h_admin_registry_sync 本体（止于 _sync_reload_state）；
    # 注释含禁字串（face_of/key_snapshot_source_ips/remote= 形制说明）·
    # grep 面只判代码面：剥行内 # 注释后比对
    try:
        seg = src[src.index("async def h_admin_registry_sync"):src.index(
            "def _sync_reload_state")]
    except ValueError:
        seg = ""
    code_seg = "\n".join(line.split("#", 1)[0] for line in seg.splitlines())
    rec("V7a handler code face: zero open(...,'w') / json.dump writes to "
        "registry face (no write leg)",
        bool(code_seg) and "open(" not in code_seg
        and "json.dump" not in code_seg and "os.replace" not in code_seg
        and "os.remove" not in code_seg,
        "handler seg bytes=%d" % len(code_seg))
    rec("V7b handler never touches _REG_FACE/_TPL_CACHE directly "
        "(guard-key self-heal only)",
        "_REG_FACE" not in code_seg and "_TPL_CACHE" not in code_seg, "")
    rec("V7c handler zero face_of direct call / zero key_snapshot_source_ips "
        "(conjunction self-written)",
        "face_of(" not in code_seg and "key_snapshot_source_ips" not in code_seg,
        "")
    rec("V7d injection line present: mr[\"client_ip\"] = req.get(\"client_ip\")",
        'mr["client_ip"] = req.get("client_ip")' in src, "")
    rec("V7e handler takes request.get(\"client_ip\"), zero remote= "
        "make_mocked_request form",
        'request.get("client_ip")' in code_seg and "remote=" not in src, "")
    rec("V7f sync handler never calls X-Forwarded-For fallback",
        "X-Forwarded-For" not in code_seg and "x-forwarded-for" not in code_seg,
        "")
    # 申报形状臂：sync_caller_ips 精确 IPv4 判据（check_shape）
    d_ok = json.loads(json.dumps(_decl_live))
    d_ok["sync_caller_ips"] = ["192.168.31.230"]
    d_bad = json.loads(json.dumps(_decl_live))
    d_bad["sync_caller_ips"] = ["192.168.31.230/24"]
    d_absent = json.loads(json.dumps(_decl_live))
    d_absent.pop("sync_caller_ips", None)
    rec("PD1 check_shape accepts exact IPv4 sync_caller_ips / rejects CIDR / "
        "absent is legal default state",
        not pdecl.check_shape(d_ok)
        and any("sync_caller_ips" in e for e in pdecl.check_shape(d_bad))
        and not pdecl.check_shape(d_absent),
        "ok=%r bad=%r absent=%r" % (pdecl.check_shape(d_ok)[:1],
                                    pdecl.check_shape(d_bad)[:1],
                                    pdecl.check_shape(d_absent)[:1]))
    rec("PD2 sync_caller_ips in DECLARATION_ATTACHMENTS closed set",
        "sync_caller_ips" in pdecl.DECLARATION_ATTACHMENTS, "")


def main():
    print("registry sync guard (TK-FEAT-REGISTRY-SYNC-20261225-1, py=%s)"
          % sys.version.split()[0])
    s1_s2_s3_runtime()
    s4_s5_runtime()
    s6_s7_s8_runtime()
    static_pins()
    fails = [r for r in RESULTS if not r[1]]
    print("\nRESULT: %d passed, %d failed" % (len(RESULTS) - len(fails),
                                              len(fails)))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
