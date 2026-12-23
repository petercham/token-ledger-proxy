#!/usr/bin/env python3
"""OPS-1123-GWSTATUS · selftest for GET /gateway/status (unified-status/v0).

Import-direct stub suite (LOADSWEEP-T1 A-6 precedent): `import collector_proxy`
starts nothing (main() is guarded at :1160, module level has no side effects),
so this suite touches zero ports, zero threads, zero ledger, zero monitor, zero
registry and zero config.json. Each case builds its own throwaway config file
inside .scratch/OPS-1123-GWSTATUS/ plus a stub handler (SimpleNamespace with
cfg / cfg_path / gate) and calls cp._gateway_status_payload directly.

GS-1 envelope five-field lock · GS-2 ports row closed-set (no-archive form)
GS-3 machine_id source lock · GS-4 available synthesis lock ·
GS-5 machine_profile + engine_backend declared form
F-1 engine_port 三态钉（TK-OPS-GWENGP-20261220-1：在场＝int／缺位＝键缺位／
坏形＝键缺位＝缺位不猜沿 rev17l 律）
"""
import json
import os
import re
import shutil
import socket
import sys
import time
from types import SimpleNamespace

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "gateway"))

import collector_proxy as cp          # noqa: E402  (import-safe: see docstring)

RESULTS = []

SCRATCH = os.path.join(ROOT, ".scratch", "OPS-1123-GWSTATUS")
_counter = [0]


def rec(name, ok, detail=""):
    RESULTS.append((name, bool(ok), detail))
    print(("PASS  " if ok else "FAIL  ") + name + ("  " + detail if detail else ""))


def stub(cfg_dict, extra_files=None):
    """Throwaway config file + stub handler (cfg / cfg_path / gate).

    The dict is written verbatim to .scratch/ and handler.cfg is the SAME file
    re-read through cp.load_config — exactly what main() does in production —
    so config_dir/config_path bookkeeping keys and path normalisation match
    the live handler byte-for-byte, and the per-request _gate_params re-read
    sees the same values.
    extra_files: {name: obj} written next to the config, name usable as a file
    reference in config values (e.g. some_file.json).
    """
    _counter[0] += 1
    d = os.path.join(SCRATCH, "gs%02d" % _counter[0])
    os.makedirs(d, exist_ok=True)
    for name, obj in (extra_files or {}).items():
        with open(os.path.join(d, name), "w", encoding="utf-8") as f:
            json.dump(obj, f)
    cp_path = os.path.join(d, "config.json")
    with open(cp_path, "w", encoding="utf-8") as f:
        json.dump(cfg_dict, f)
    # TK-MAINT-AGGLEG-20261223-1：聚合腿 client_ip 透传＝_gateway_status_payload
    # 内 client_ip(handler) 读 client_address（:304 形制）＝stub 补真机探针
    # 地址（192.168.31.230＝_probe_ip_ok 注释先例值）＝F-3 client_ip 断言面。
    return SimpleNamespace(cfg=cp.load_config(cp_path), cfg_path=cp_path,
                           gate=None,
                           client_address=("192.168.31.230", 12345))


def _llm_row(p):
    """TK-UNIGW-GWFACADE 换址腿＝llm 域行取位（v1 domains[] 寻址＝F-2 换址重钉
    唯一寻址面；v0 顶层 ports[] 退场＝本腿随载荷 A 换址生效）。
    先验红窗口期（未施工码）寻址缺位＝出 {}＝断言红而不炸册。"""
    for d in (p.get("domains") or []):
        if d.get("domain") == "llm":
            ports = (d.get("sections") or {}).get(
                "kernel/llm-status", {}).get("ports") or []
            return ports[0] if ports else {}
    return {}


def main():
    if os.path.isdir(SCRATCH):
        shutil.rmtree(SCRATCH)
    os.makedirs(SCRATCH, exist_ok=True)

    # ---------------- GS-1 envelope 四键锁（TK-UNIGW-GWFACADE v1 换代） ----------
    # 先验红形制（G4PRIORRED 先例）＝本段断言先滚 v1 目标形制，对未施工码必红；
    # 载荷 A 落码后转绿＝F-1 v1 封套键集恰等钉。
    # v0 顶层 domain 单值键＋顶层 ports[] 单行制退场不留双形（ADR §一-2/§4.1）。
    h = stub({"listen": "127.0.0.1:18181"})
    p = cp._gateway_status_payload(h)
    rec("GS-1: envelope keys == {schema, machine_id, generated_at, domains}",
        set(p.keys()) == {"schema", "machine_id", "generated_at", "domains"},
        "got=%s" % sorted(p.keys()))
    rec("GS-1: schema/machine_id/generated_at/domains with llm domain row",
        p.get("schema") == "unified-status/v1"
        and "domain" not in p and "ports" not in p
        and isinstance(p.get("machine_id"), str) and p["machine_id"] != ""
        # TK-UNIGW-TERMDOM-20261215-1 裁定四随码滚钉＝generated_at 换 epoch 秒
        # （int(time.time())＝插件面 :2721/:2814 先例并轨＝免疫装载态 stdlib
        # 显示层 era 补丁污染＝OPS-1216-GWNOISE-1 环境层根因另案）＝旧
        # strftime "%Y-%m-%d %H:%M:%S" 形制钉随裁滚为 int epoch 窗内恒等钉
        and isinstance(p.get("generated_at"), int)
        and not isinstance(p.get("generated_at"), bool)
        and abs(p["generated_at"] - __import__("time").time()) < 120
        and isinstance(p.get("domains"), list) and len(p["domains"]) >= 1
        and p["domains"][0].get("domain") == "llm"
        and isinstance(p["domains"][0].get("sections"), dict)
        and "kernel/llm-status" in p["domains"][0]["sections"],
        "schema=%s mid=%r gen=%r domains=%s" % (
            p.get("schema"), p.get("machine_id"),
            p.get("generated_at"),
            [d.get("domain") for d in (p.get("domains") or [])]))

    # ---------------- GS-2 llm 行换址恒等锁（无档案形态·F-2 换址重钉） ----------
    # rev-GWFACADE＝换址重钉（domains["kernel/llm-status"].ports[0] 寻址）＋
    # 行闭集滚九键面值册（八旧键含在场才写的 engine_port＋新增 gpu＝§三之二
    # GS-2 随滚）＝本夹具 upstream 缺位（engine 死）＝engine_port/gpu 两在场才
    # 写键俱缺位＝缺位不猜沿制（engine_port 三态在 F-1、gpu 三态在 GW3 具名钉）。
    row = _llm_row(p)
    _GS2_CLOSED = {"vport", "engine", "gpu_bind", "vram_gb", "available",
                   "current_tasks", "engine_live", "engine_port", "gpu"}
    rec("GS-2: row keys ⊆ nine-key closed set (eight legacy + gpu)",
        set(row.keys()) <= _GS2_CLOSED
        and {"vport", "engine", "gpu_bind", "vram_gb", "available",
             "current_tasks", "engine_live"} <= set(row.keys()),
        "got=%s" % sorted(row.keys()))
    rec("GS-2: speed_bias key ABSENT (no archive = field absent, not null)",
        "speed_bias" not in row)
    rec("GS-2: current_tasks keys == {in_flight, queued}",
        isinstance(row.get("current_tasks"), dict)
        and set(row["current_tasks"].keys()) == {"in_flight", "queued"},
        "got=%s" % sorted((row.get("current_tasks") or {}).keys()))
    rec("GS-2: gate off + no launch config -> available None, counters 0, vport from listen",
        row.get("available") is None
        and (row.get("current_tasks") or {}).get("in_flight") == 0
        and (row.get("current_tasks") or {}).get("queued") == 0
        and row.get("vport") == 18181
        and row.get("engine") is None
        and row.get("gpu_bind") is None
        and row.get("vram_gb") is None
        # engine 死（无 upstream）＝gpu 整键缺位＝缺位不猜（GW3 缺位臂同制）
        and "gpu" not in row,
        "row=%s" % row)

    # ---------------- GS-3 machine_id 来源锁（A-4 两段） ----------------
    p = cp._gateway_status_payload(stub({"listen": "127.0.0.1:1", "machine_id": "nas-box-7"}))
    rec("GS-3: declared machine_id wins",
        p.get("machine_id") == "nas-box-7", "got=%r" % p.get("machine_id"))
    for label, cfg in (("empty string", {"listen": "127.0.0.1:1", "machine_id": ""}),
                       ("blank string", {"listen": "127.0.0.1:1", "machine_id": "   "}),
                       ("absent", {"listen": "127.0.0.1:1"})):
        p = cp._gateway_status_payload(stub(cfg))
        rec("GS-3: machine_id %s -> socket.gethostname()" % label,
            p.get("machine_id") == socket.gethostname(),
            "got=%r want=%r" % (p.get("machine_id"), socket.gethostname()))

    # ---------------- GS-4 available 合成式锁（available = serving - inflight） ----------------
    g = cp.Gate()
    g.inflight = 1                      # test-process local object, no threads: direct set is legal
    h = stub({"listen": "127.0.0.1:1", "max_inflight": 2})
    h.gate = g
    row = _llm_row(cp._gateway_status_payload(h))
    rec("GS-4: limit 2, inflight 1 -> available 1",
        row.get("available") == 1, "got=%r" % row.get("available"))
    g.inflight = 3                      # forced over-run state (:228 semantics)
    row = _llm_row(cp._gateway_status_payload(h))
    rec("GS-4: inflight 3 over-run -> available -1 (no clamp)",
        row.get("available") == -1, "got=%r" % row.get("available"))
    g._waiters.append([0, False])       # one live waiter
    row = _llm_row(cp._gateway_status_payload(h))
    rec("GS-4: live waiter -> current_tasks.queued == 1",
        (row.get("current_tasks") or {}).get("queued") == 1,
        "got=%r" % row.get("current_tasks"))

    # serving 退路（rev17l 语义）：闸关（limit 0）＋engine_live 快照在场（live 源＝引擎 /metrics 实读，
    # 启动配置解析腿已废）-> serving = live capacity。桩＝当票裁甲口径：就地替换
    # cp._engine_live_snapshot（payload 内模块级名引用＝patch 生效），零端口零线程不破；用毕 finally 复原。
    g2 = cp.Gate()
    g2.inflight = 1
    h = stub({"listen": "127.0.0.1:1", "max_inflight": 0,
              "engine_backend": "basalt"})
    h.gate = g2
    _orig_live = cp._engine_live_snapshot
    cp._engine_live_snapshot = lambda cfg: {"capacity": 4, "active": 2, "queued": 1}
    try:
        row = _llm_row(cp._gateway_status_payload(h))
    finally:
        cp._engine_live_snapshot = _orig_live
    rec("GS-4: gate off + engine_live capacity 4 -> available 3",
        row.get("available") == 3
        and row.get("engine_live") == {"capacity": 4, "active": 2, "queued": 1},
        "got=%r live=%r" % (row.get("available"), row.get("engine_live")))
    # 两源皆不可得（闸关＋engine_live 快照缺位）-> available null 缺位弃权
    h = stub({"listen": "127.0.0.1:1", "max_inflight": 0})
    h.gate = cp.Gate()
    row = _llm_row(cp._gateway_status_payload(h))
    rec("GS-4: gate off + no engine_live source -> available None",
        row.get("available") is None, "got=%r" % row.get("available"))

    # ---------------- GS-5 machine_profile + engine_backend 在场形态 ----------------
    h = stub({"listen": "127.0.0.1:1",
              "machine_profile": {"gpu_bind": "GPU-abc123", "vram_gb": 72},
              "engine_backend": "basalt"})
    row = _llm_row(cp._gateway_status_payload(h))
    rec("GS-5: declared gpu_bind/vram_gb/engine pass through verbatim",
        row.get("gpu_bind") == "GPU-abc123" and row.get("vram_gb") == 72
        and row.get("engine") == "basalt", "row=%s" % row)
    rec("GS-5: declared row keys stay the closed set; speed_bias still ABSENT",
        set(row.keys()) == {"vport", "engine", "gpu_bind", "vram_gb", "available", "current_tasks", "engine_live"}
        and "speed_bias" not in row,
        "got=%s" % sorted(row.keys()))
    # 申报半截：machine_profile 在场但子键缺位 -> 该键 null（H-2＝A-5 在场但 null）
    h = stub({"listen": "127.0.0.1:1", "machine_profile": {"vram_gb": 72}})
    row = _llm_row(cp._gateway_status_payload(h))
    rec("GS-5: machine_profile without gpu_bind -> gpu_bind None (present but null)",
        "gpu_bind" in row and row["gpu_bind"] is None and row.get("vram_gb") == 72,
        "row=%s" % row)

    # ---------------- F-1 engine_port 三态钉（TK-OPS-GWENGP-20261220-1） ----------------
    # engine_port＝引擎在岗口＝对表身份读数（label＋账行对到具体后端实例），非连接入口；
    # 值源＝config upstream 端口段 rpartition 派生（沿 :1139 vport 腿先例＝多冒号 hosts 稳）；
    # upstream 缺位/坏形＝int ValueError＝键不写入＝缺位不猜（rev17l config-declared 律）。
    h = stub({"listen": "127.0.0.1:1", "upstream": "http://127.0.0.1:9"})
    row = _llm_row(cp._gateway_status_payload(h))
    rec("F-1: upstream http://127.0.0.1:9 -> engine_port == 9 (int)",
        row.get("engine_port") == 9
        and isinstance(row.get("engine_port"), int)
        and not isinstance(row.get("engine_port"), bool),
        "row=%s" % row)
    rec("F-2: upstream 在场＝七旧键＋engine_port 恰集（超集律＝既有键零动）",
        set(row.keys()) == {"vport", "engine", "gpu_bind", "vram_gb", "available",
                            "current_tasks", "engine_live", "engine_port"},
        "got=%s" % sorted(row.keys()))
    h = stub({"listen": "127.0.0.1:1"})
    row = _llm_row(cp._gateway_status_payload(h))
    rec("F-1: upstream absent -> engine_port key ABSENT (缺位不猜)",
        "engine_port" not in row, "row=%s" % row)
    h = stub({"listen": "127.0.0.1:1", "upstream": "http://x"})
    row = _llm_row(cp._gateway_status_payload(h))
    rec("F-1: upstream 坏形 http://x -> engine_port key ABSENT (int 败＝键不写入)",
        "engine_port" not in row, "row=%s" % row)

    # ==================================================================
    # TK-UNIGW-GWFACADE-20261220-1 聚合腿夹具格＝F-3/F-4/GW2（§三 §F）
    # 夹具形制＝门表活面 _DOORS 直插 handler 门（gate_registry selftest
    # 直插先例在册＝零 register_gate 零巡检线程零端口）＋申报件走 config
    # backend_plugins 装载真路（plugin_registry 校验器在岗＝形状合契约 v3
    # ＝K-6 律不破）＋fake handler 免插件侧 auth（夹具级＝F-3 白纸档位
    # ＝生产级现效候装载直证入回执）。vport 面值三枚从真申报件
    # guard_entries 派生＝测试码面零端口字面入写沿律。
    # ==================================================================
    _fx_ports = [g["port"] for g in json.load(open(
        os.path.join(ROOT, "gateway", "plugins", "comfy_split",
                     "plugin_declaration.json"), encoding="utf-8")
        ).get("guard_entries", []) if isinstance(g, dict)
        and isinstance(g.get("port"), int)]
    _fx_decl = {
        "plugin_id": "agg-fixture-domain",
        "domain": "mmd",
        "engine": "agg-fixture-engine",
        "business_gate": {"route_prefixes": ["/aggfx"]},
        "observability": [{"section_id": "fx-section", "source": "fixture",
                           "render_hint": "fetch-frame",
                           "source_face": "/fx/status"}],
        "metering": {"row_schema_id": "fx/v1"},
        "guard_entries": [],
        "env_profile_deps": [],
        "face_values": {"domain_value": "fxdomain"},
    }

    def _fx_door(handler_fn):
        return {"gate_key": "agg-fixture-domain",
                "target": "http://fixture.invalid",
                "prefixes": ["/aggfx"], "kind": "handler", "patrol_s": 1.0,
                "probe_timeout_s": 0.35, "obs_ttl_s": 5.0, "open": True,
                "alive": lambda: True, "handler": handler_fn}

    def _payload_with(h, doors):
        for gk, d in doors.items():
            cp._gate_registry._DOORS[gk] = d
        try:
            return cp._gateway_status_payload(h)
        finally:
            for gk in doors:
                cp._gate_registry._DOORS.pop(gk, None)

    # ---------------- F-3 字节级透传钉（夹具档） ----------------
    _fx_obj = {"segments": [{"role": "D", "instances": 1, "instances_up": 1,
                             "all_open": True, "in_flight": 0}],
               "instances_total": 3, "instances_up": 1, "in_flight_total": 0}
    _fx_body = json.dumps(_fx_obj, separators=(",", ":")).encode("utf-8")
    _reqs = []

    def _fx_ok(req):
        _reqs.append(req)
        return {"kind": "fixed", "status": 200, "body": _fx_body}

    h = stub({"listen": "127.0.0.1:18182", "backend_plugins": [_fx_decl]})
    p = _payload_with(h, {"agg-fixture-domain": _fx_door(_fx_ok)})
    _fxrow = {}
    for d in (p.get("domains") or []):
        if d.get("domain") == "fxdomain":
            _fxrow = d
    _emb = (_fxrow.get("sections") or {}).get("fx-section")
    rec("F-3: 进程内 GET req 形制＝method/path＝申报 source_face 面值直读＋body None",
        len(_reqs) == 1 and _reqs[0].get("method") == "GET"
        and _reqs[0].get("path") == "/fx/status"
        and _reqs[0].get("body") is None,
        "reqs=%s" % _reqs)
    rec("F-3: 聚合腿 req 透传 client_ip（TK-MAINT-AGGLEG 刀一＝与 _gate_dispatch 同源）",
        len(_reqs) == 1 and _reqs[0].get("client_ip") == "192.168.31.230",
        "reqs=%s" % _reqs)
    rec("F-3: 域面值＝face_values.domain_value 直读（零词表）＋sections 按 section_id 嵌入",
        _fxrow.get("sections", {}).get("fx-section") == _fx_obj
        and "error" not in _fxrow,
        "row=%s" % _fxrow)
    rec("F-3: 字节级透传钉＝嵌入段再序列化与 handler 回包逐字节对等（内核零解释）",
        _emb is not None
        and json.dumps(_emb, separators=(",", ":")).encode("utf-8") == _fx_body,
        "emb=%r" % (_emb,))

    # ---------------- F-3L 本地路由 source_face 直答钉（AGGLEG 刀二） ----------------
    # source_face 命中 _monitor_ext.answer 本地路由（/health 轻量无采样依赖
    # ＝answer 恒返 b'{"ok":true}'）＝聚合腿直答嵌入、零 handler 调用；
    # 插件面 /fx/status 仍走 handler（F-3 上钉已覆盖，零改）。fake handler
    # 若被调用则计数＋返回 404 形（死探针案型）＝本钉证实未被探。
    _local_decl = dict(_fx_decl)
    _local_decl["observability"] = [
        {"section_id": "fx-health", "source": "fixture",
         "render_hint": "fetch-frame", "source_face": "/health"}]
    _local_calls = [0]

    def _local_probe(req):
        _local_calls[0] += 1
        return {"kind": "fixed", "status": 404, "body": b'{"error": "nope"}'}

    h = stub({"listen": "127.0.0.1:18182", "backend_plugins": [_local_decl]})
    p = _payload_with(h, {"agg-fixture-domain": _fx_door(_local_probe)})
    _lrow = {}
    for d in (p.get("domains") or []):
        if d.get("domain") == "fxdomain":
            _lrow = d
    rec("F-3L: source_face 命中本地路由 /health -> 段嵌入 {ok: True} 且 handler 调用计数 0",
        (_lrow.get("sections") or {}).get("fx-health") == {"ok": True}
        and "error" not in _lrow
        and _local_calls[0] == 0,
        "row=%s calls=%s" % (_lrow, _local_calls))

    # ---------------- F-4 败域具名 error 三态钉 ----------------
    # (a) gate_unregistered＝门在岗但申报缺位（装载真路＝有效集空＝取数
    #     载体未注册语义＝域面值退门键＋error 恰等＝sections 缺位）
    h = stub({"listen": "127.0.0.1:18182"})       # 无 backend_plugins 键
    p = _payload_with(h, {"agg-fixture-domain": _fx_door(_fx_ok)})
    _ar = [d for d in (p.get("domains") or []) if d.get("domain") != "llm"]
    rec("F-4a: 门在岗＋申报缺位 -> {domain=门键, error==gate_unregistered}＋sections 缺位",
        len(_ar) == 1 and _ar[0].get("domain") == "agg-fixture-domain"
        and _ar[0].get("error") == "gate_unregistered"
        and "sections" not in _ar[0],
        "rows=%s" % _ar)

    # (b) handler_timeout＝预算超时（_AGG_GATE_TTL_S 夹具缩窗＝模块级名
    #     引用 patch 生效沿 GS-4 patch 先例＝零码面值改）
    def _fx_slow(req):
        time.sleep(1.0)
        return {"kind": "fixed", "status": 200, "body": _fx_body}

    _ttl_prev = cp._AGG_GATE_TTL_S
    cp._AGG_GATE_TTL_S = 0.2
    h = stub({"listen": "127.0.0.1:18182", "backend_plugins": [_fx_decl]})
    try:
        p = _payload_with(h, {"agg-fixture-domain": _fx_door(_fx_slow)})
    finally:
        cp._AGG_GATE_TTL_S = _ttl_prev
    _br = [d for d in (p.get("domains") or []) if d.get("domain") != "llm"]
    rec("F-4b: handler 超预算 -> error==handler_timeout＋sections 缺位（best-effort 弃线程不重试）",
        len(_br) == 1 and _br[0].get("domain") == "fxdomain"
        and _br[0].get("error") == "handler_timeout"
        and "sections" not in _br[0],
        "rows=%s" % _br)

    # (c) payload_invalid＝回包非 JSON 对象（两变体＝坏 JSON／非 200 具形
    #     ＝生产缺凭证 401 案型同臂＝fail-soft 不猜）
    def _fx_badjson(req):
        return {"kind": "fixed", "status": 200, "body": b"not-json-at-all"}

    def _fx_401(req):
        return {"kind": "fixed", "status": 401,
                "body": b'{"error": {"code": "key_unset"}}'}

    p = _payload_with(stub({"listen": "127.0.0.1:18182",
                            "backend_plugins": [_fx_decl]}),
                      {"agg-fixture-domain": _fx_door(_fx_badjson)})
    _cr = [d for d in (p.get("domains") or []) if d.get("domain") != "llm"]
    p2 = _payload_with(stub({"listen": "127.0.0.1:18182",
                             "backend_plugins": [_fx_decl]}),
                       {"agg-fixture-domain": _fx_door(_fx_401)})
    _cr2 = [d for d in (p2.get("domains") or []) if d.get("domain") != "llm"]
    rec("F-4c: 回包非 JSON 对象／非 200 -> error==payload_invalid（两变体＝坏 body＋401 缺凭证案型）",
        len(_cr) == 1 and _cr[0].get("error") == "payload_invalid"
        and "sections" not in _cr[0]
        and len(_cr2) == 1 and _cr2[0].get("error") == "payload_invalid"
        and "sections" not in _cr2[0],
        "rows=%s rows2=%s" % (_cr, _cr2))

    # ---------------- GW2 §4.3 零出现机判两子臂（文本级·夹具档） ----------------
    # 判定面对象＝插件域行序列化文本（envelope 的 generated_at/机器名数字
    # 噪声隔离＝epoch 秒串含子串误判免疫＝文本级机判臂形制如实收窄入注）；
    # llm 域自身 vport 行豁免沿 JQ4（判定面已不含 llm 行＝豁免天然成立）。
    # 臂 A＝expose 缺位态（handler 回包无 ports 键＝插件外露臂缺位语义
    # 透传）＝三枚 vport 面值全零出现；臂 B＝收敛态（ports[] 恰一枚＝真
    # 申报首枚对位）＝首枚在、它枚零出现。
    def _fx_noports(req):
        return {"kind": "fixed", "status": 200,
                "body": json.dumps(
                    {"segments": [{"role": "D", "instances": 1},
                                  {"role": "T", "instances": 1},
                                  {"role": "V", "instances": 1}],
                     "instances_total": 3, "instances_up": 3,
                     "in_flight_total": 0},
                    separators=(",", ":")).encode("utf-8")}

    def _fx_converged(req):
        return {"kind": "fixed", "status": 200,
                "body": json.dumps(
                    {"segments": [{"role": "D", "instances": 1}],
                     "instances_total": 3, "instances_up": 1,
                     "in_flight_total": 0,
                     "ports": [{"name": "fx-entry", "vport": _fx_ports[0],
                                "open": True, "upstream_up": True,
                                "in_flight": 0}]},
                    separators=(",", ":")).encode("utf-8")}

    p = _payload_with(stub({"listen": "127.0.0.1:18182",
                            "backend_plugins": [_fx_decl]}),
                      {"agg-fixture-domain": _fx_door(_fx_noports)})
    _a_txt = json.dumps([d for d in (p.get("domains") or [])
                         if d.get("domain") != "llm"])
    rec("GW2 臂A: expose 缺位态＝插件段文本级三枚 vport 字面全零出现（段行计数不含端口身份）",
        all(str(pt) not in _a_txt for pt in _fx_ports),
        "ports=%s txt=%s" % (_fx_ports, _a_txt[:240]))
    p = _payload_with(stub({"listen": "127.0.0.1:18182",
                            "backend_plugins": [_fx_decl]}),
                      {"agg-fixture-domain": _fx_door(_fx_converged)})
    _b_txt = json.dumps([d for d in (p.get("domains") or [])
                         if d.get("domain") != "llm"])
    rec("GW2 臂B: 收敛态＝首枚 vport 在、它枚 vport 字面零出现（ports[] 收敛臂透传）",
        str(_fx_ports[0]) in _b_txt
        and all(str(pt) not in _b_txt for pt in _fx_ports[1:]),
        "ports=%s txt=%s" % (_fx_ports, _b_txt[:240]))

    # ---------------- GW3 llm 行 gpu 钉（ADR §9.3·rev17l 自报律） ----------------
    # 停留面夹具＝cp._ENGINE_METRICS_BODY（_engine_fetch 单点读腿停留面
    # ＝模块级名引用 patch 沿 GS-4 先例）＋_engine_gpu_cache 复位；engine
    # 死臂＝停留缺位＋upstream 不可连＝fetch 败＝整键缺位（缺位不猜）。
    _gpu_prev = (cp._engine_gpu_cache, cp._ENGINE_METRICS_BODY)
    try:
        cp._engine_gpu_cache = None
        _mbody = json.dumps({
            "hardware_static": {"gpus": [{"index": 1, "name": "FX GPU HEAD"},
                                         {"index": 0,
                                          "name": "FX GPU MAIN : alloc"}]},
            "hardware": {"gpus": [{"index": 0, "mem_total": 24 * 2 ** 30,
                                   "mem_used": 10 ** 9},
                                  {"index": 1, "mem_total": 8 * 2 ** 30}]}},
        )
        cp._ENGINE_METRICS_BODY = ("http://127.0.0.1:9", time.monotonic(),
                                   _mbody)
        row = _llm_row(cp._gateway_status_payload(
            stub({"listen": "127.0.0.1:18183",
                  "upstream": "http://127.0.0.1:9"})))
        rec("GW3: hardware 段在场 -> gpu=={name(index-0 自报串原样), vram_total_gb==24.0}＋vram_free_gb 键缺位（零 free 源＝零算术推导）",
            row.get("gpu") == {"name": "FX GPU MAIN : alloc",
                               "vram_total_gb": 24.0}
            and "vram_free_gb" not in (row.get("gpu") or {}),
            "gpu=%r" % (row.get("gpu"),))
        # hardware 段俱缺＝两节缺位＝整键缺位
        cp._engine_gpu_cache = None
        cp._ENGINE_METRICS_BODY = ("http://127.0.0.1:9", time.monotonic(),
                                   json.dumps({"live": {"slots": 1}}))
        row = _llm_row(cp._gateway_status_payload(
            stub({"listen": "127.0.0.1:18183",
                  "upstream": "http://127.0.0.1:9"})))
        rec("GW3: hardware 两节俱缺 -> gpu 整键缺位（缺位不猜）",
            "gpu" not in row, "row=%s" % sorted(row.keys()))
        # engine 死臂＝停留缺位＋upstream 拒连＝gpu 缺位行照出
        cp._engine_gpu_cache = None
        cp._ENGINE_METRICS_BODY = None
        row = _llm_row(cp._gateway_status_payload(
            stub({"listen": "127.0.0.1:18183",
                  "upstream": "http://127.0.0.1:9"})))
        rec("GW3: engine 死（停留缺位＋fetch 败）-> gpu 整键缺位＋行照出零扰动",
            "gpu" not in row and "engine_live" in row,
            "row=%s" % sorted(row.keys()))
    finally:
        cp._engine_gpu_cache, cp._ENGINE_METRICS_BODY = _gpu_prev

    # ---------------- GW5 monitor 零伤直证（文本级零触） ----------------
    _mjs = open(os.path.join(ROOT, "monitor", "monitor.js"),
                encoding="utf-8").read()
    rec("GW5/F-8: monitor.js 全文零 /gateway/status 引用（监视页取数腿零触直证）",
        "/gateway/status" not in _mjs,
        "hits=%s" % _mjs.count("/gateway/status"))
    rec("GW5: fetch-frame 主数值位标量律在位（ports[] 对象数组不入 arrays 不渲＝收敛+gpu 零伤）",
        "val.every((x) => typeof x === \"number\")" in _mjs,
        "")

    shutil.rmtree(SCRATCH, ignore_errors=True)

    bad = [n for n, ok, _ in RESULTS if not ok]
    print("\n%d/%d PASS" % (len(RESULTS) - len(bad), len(RESULTS)))
    if bad:
        print("FAILED:", ", ".join(bad))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
