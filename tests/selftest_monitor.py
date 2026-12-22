#!/usr/bin/env python3
r"""Regression selftest for the self-owned monitor page (monitor_ext.py + monitor.html + monitor.js).

Temporary port only (19091). Never touches production 8080 / 8787, never starts
the real proxy, never needs a GPU. Checks:

  * the 18-field nvidia-smi CSV parses into the right keys (uuid, mem_util,
    enc_util, dec_util and the 4 per-card PCIe link fields included)
  * `dmon -s t` tx/rx output parses per index (last full-window sample wins)
  * the page renders ONE PCIe card whose spark draws ALL in-page GPU lines
    at once, one per card, resident regardless of readouts (INTK-0078:
    "PCIe 卡应该同时把所有插槽的线条一起画出来，而不是读数显示谁才显示谁";
    missing samples push 0 = flat line stays on the chart). Big number =
    the current-highest-read card's instant MB/s; two-line sub = fixed
    "当前最高读速" + colour swatch + card name (unchanged). The standalone legend area
    is gone (no mx-legend__row, cardHtml never requests a legend, legend
    container stays empty). The card carries NO degradation-alarm machinery
    (rev4/rev5 rule: x8 is the normal steady state on this platform, never
    alarm — nothing red anywhere)
  * disks/net subs render via innerHTML (their sub lines embed the 10x3
    mx-sw short-stroke legend HTML); the mx-sw glyph is a 10x3 stroke,
    not an 8x8 square
  * short rows (older drivers) are dropped instead of misaligned
  * a card NAME containing a comma cannot shift columns (csv-based parsing)
  * a missing UUID falls back to the card name, NEVER to the slot index
  * index-swap with stable UUIDs: identity by uuid survives
  * routes: /monitor serves the self-owned FUSED page (metrics grid, state
    badges, ctx gauge, request table, conversation cache), /monitor.js,
    /monitor.css and /monitor-sprite.svg serve our own assets,
    /ext.json / /health answer, unknown paths fall through
  * the page references NO official assets (no web/sprite.svg, app.css,
    components.css); js reads the official localStorage key strata.apikey
  * the injection mechanism (attach/pages/Watcher) is really gone
  * monitor.js binds GPU history by uuid, not by index

  python selftest_monitor.py
"""
import http.client
import importlib.util
import json
import os
import socket
import sys
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # tests/ -> project root
PORT = 19091
RESULTS = []

# Two fake cards. Realistic nvidia-smi CSV, nounits, 18 columns:
# index,name,driver_model,memory.total,memory.used,util,-temp,power,power.limit,clocks.sm,
# uuid,mem_util,enc_util,dec_util,pcie.gen.cur,pcie.width.cur,pcie.gen.max,pcie.width.max
# (Pro5000 healthy Gen5 x8 of x16; the 4090 row shows a DEGRADED Gen1 x8 of Gen4 x16 —
#  the exact fingerprint of the decode-speed incident.)
CSV_T0 = (
    "0, NVIDIA GeForce RTX 4090, WDDM, 24576, 1200, 55, 61, 300, 450, 2100,"
    " GPU-aaaa1111-0000-0000-0000-0000000000aa, 30, 0, 12, 1, 8, 4, 16\n"
    "1, NVIDIA RTX PRO 5000 72GB, TCC, 73728, 68000, 97, 70, 280, 300, 1800,"
    " GPU-bbbb2222-0000-0000-0000-0000000000bb, 88, 5, 40, 5, 8, 5, 16\n"
)
# Same two cards NEXT cycle: slot numbers SWAPPED, UUIDs unchanged.
CSV_T1 = (
    "0, NVIDIA RTX PRO 5000 72GB, TCC, 73728, 68000, 96, 71, 281, 300, 1800,"
    " GPU-bbbb2222-0000-0000-0000-0000000000bb, 87, 5, 40, 5, 8, 5, 16\n"
    "1, NVIDIA GeForce RTX 4090, WDDM, 24576, 1200, 56, 62, 301, 450, 2100,"
    " GPU-aaaa1111-0000-0000-0000-0000000000aa, 31, 0, 12, 1, 8, 4, 16\n"
)


def rec(name, ok, detail=""):
    RESULTS.append((name, bool(ok), detail))
    print(("PASS  " if ok else "FAIL  ") + name + ("  " + detail if detail else ""))


# DOM-stub node smoke harness. The monitor.js source is spliced into the
# /*__SRC__*/ marker at runtime. Any undefined identifier (the SPEED_DECODE
# incident class) or stub-visible TypeError throws -> smoke fails.
_NODE_SMOKE = r"""
"use strict";
const fs = require("fs");
// monitor.js is passed as argv[2]; read verbatim (no splicing: the source
// contains backticks and ${...} which would corrupt an embedded literal).
const src = fs.readFileSync(process.argv[2], "utf-8");

const els = {};
function registerIds(id) { els[id] = makeEl(id); return els[id]; }
function makeEl(id) {
  const _s = new Set();
  const el = {
    id, hidden: false, _html: "", textContent: "", className: "",
    dataset: {}, children: [], style: {},
    classList: {
      toggle(c, force) {
        if (force === true) _s.add(c);
        else if (force === false) _s.delete(c);
        else if (_s.has(c)) _s.delete(c); else _s.add(c);
      },
      add(c) { _s.add(c); }, remove(c) { _s.delete(c); },
      contains(c) { return _s.has(c); },
    },
    set innerHTML(v) { this._html = String(v); },
    get innerHTML() { return this._html; },
    querySelector(sel) { return makeEl(id + sel); },
    querySelectorAll(sel) { return [makeEl(id + sel + "0"), makeEl(id + sel + "1")]; },
    setAttribute() {}, getAttribute() { return null; },
    insertAdjacentHTML(pos, html) {
      this._html += html;
      const re = /id="([^"]+)"/g; let m;
      while ((m = re.exec(html))) if (!document.getElementById(m[1])) registerIds(m[1]);
    },
    remove() {},
  };
  return el;
}
// keep in sync with the id="..." set in monitor.html
const IDS = ["api-key", "apikey-note", "apikey-row", "apikey-row-inner",
  "cc-bars", "cc-card", "cc-facts", "cc-mem-bar", "cc-mem-text", "cc-note",
  "cc-slots-bar", "cc-slots-text", "cc-sum", "ctx-fill", "ctx-pct", "ctx-sub",
  "metrics", "mx-status", "ram-bar", "ram-progress", "ram-text", "req-all", "req-more", "req-rej",
  "req-body", "req-totals", "req-wrap", "slots-bar", "slots-text",
  "state-badges", "state-bar", "state-detail", "state-gate",
  "state-label", "state-progress",
  "temp-bar", "temp-text", "theme-btn", "theme-icon"];
for (const id of IDS) els[id] = makeEl(id);

global.document = {
  getElementById: (id) => els[id] || null,
  querySelector: () => null,
  querySelectorAll: () => [],
  addEventListener: () => {},
  documentElement: { dataset: {}, setAttribute() {}, getAttribute() { return null; } },
  matchMedia: () => ({ matches: false, addEventListener: () => {} }),
  // OPS-1206-MONFE S-7：主循环加了可见性门控，桩缺省＝可见态，防既有断言被门控误伤
  visibilityState: "visible",
};
global.localStorage = {
  _m: {},
  getItem(k) { return k in this._m ? this._m[k] : null; },
  setItem(k, v) { this._m[k] = String(v); },
  removeItem(k) { delete this._m[k]; },
};
global.window = global;
global.matchMedia = () => ({ matches: false, addEventListener: () => {} });
global.AbortController = class { constructor() { this.signal = {}; } abort() {} };

// OPS-1206-MONFE S-2：分频靠 Date.now() 时戳门控；桩把时钟虚拟化，
// 每次 setTimeout(fn, ms) 推进 ms，模拟 1s 主循环节拍下的真实流逝。
const realNow = Date.now;
let vnow = realNow();
Date.now = () => vnow;

let metricsCalls = 0;
global.fetch = async (url, opts) => {
  if (String(url).includes("/metrics")) {
    metricsCalls += 1;
    if (metricsCalls === 1) return { status: 401, json: async () => ({}) };
    return {
      ok: true, status: 200,
      json: async () => ({
        engine: { state: "idle", expert_slots: 2, expert_cache_mib: 512, max_context: 131072 },
        live: { state: "idle", prompt_tokens: 0, max_context: 131072 },
        hardware: { cpu: 7, cpu_sockets: [5, 9], gpu_pcie_rx_mb: 12 },
        hardware_static: { cores: 16, threads: 32, cpu_socket_stats: [{ cores: 8, threads: 16 }, { cores: 8, threads: 16 }] },
        history: {}, requests: [], requests_kept: 0,
        totals: { requests: 7, since: 1765960860, prompt_tokens: 1200, reused: 300,
                  output_tokens: 450, prompt_ms: 400, decode_ms: 900 },
        conversation_cache: { enabled: false },
      }),
    };
  }
  if (String(url).includes("/v1/capabilities")) {
    return { ok: true, status: 200,
      json: async () => ({ ok: true, gateway: { kind: "llm-ledger-proxy", version: "rev-smoke" },
                           capacity: { admission_gate: { enabled: true, max_concurrency: 2 } } }) };
  }
  return {
    ok: true, status: 200,
    json: async () => ({
      ok: true, ts: Date.now() / 1000,
      gpus: [{ uuid: "GPU-smoke", index: 0, name: "Smoke GPU", mode: "MCDM",
        mem_total_mib: 24576, mem_used_mib: 100, util: 5, temp: 40, power: 30,
        power_limit: 300, sm_clock: 1200, mem_util: 5, enc_util: 0, dec_util: 0,
        pcie_gen: 5, pcie_width: 8, pcie_gen_max: 5, pcie_width_max: 16,
        pcie_rx_mb: 10, pcie_tx_mb: 1 }],
      pcie_txrx_supported: true,
      cpu_name: "Smoke CPU Model <x>", cpu_mhz: 5000,
      ram: { used: 8e9, total: 32e9 }, swap: { used: 0, total: 0 },
      disks: [{ number: 0, read_mb: 1, write_mb: 2, model: "X", bus: "NVMe", size: 1e12, drives: "c:" }],
      net: [{ name: "Ethernet", kind: "wired", connected: true, down_mb: 3, up_mb: 1 }],
    }),
  };
};

const realSetTimeout = setTimeout;
// OPS-1206-MONFE S-2：分频后一次 /metrics 成功需要更多拍（时戳门控每 2.5s 放行），
// budget 6 不够跑到第二次 200 分支；扩到 12（节拍结构不变）。
// 虚拟时钟只在主循环挂拍（1000/10000ms）推进；fetch 的 2500/3500ms 超时桩不推进。
global.__budget = 12;
global.setTimeout = (fn, ms) => {
  if (ms === 1000 || ms === 10000) vnow += ms;
  if (global.__budget-- <= 0) return 0;
  try { fn(); } catch (e) { console.error("SMOKE FAIL (tick):", (e && e.stack) || e); process.exit(1); }
  return 0;
};

try {
  (0, eval)(src);
  setTimeout(() => {}, 0);
  if (!global.window.__strataLedgerMonitor) throw new Error("IIFE did not execute");
  process.on("uncaughtException", (e) => { console.error("SMOKE FAIL (async):", (e && e.stack) || e); process.exit(1); });
  process.on("unhandledRejection", (e) => { console.error("SMOKE FAIL (rejection):", (e && e.stack) || e); process.exit(1); });
  realSetTimeout(() => {
    if (metricsCalls < 2) { console.error("SMOKE FAIL: metrics 200-branch never exercised (calls=%d)", metricsCalls); process.exit(1); }
    console.log("TOTALS " + JSON.stringify((els["req-totals"] && els["req-totals"].textContent) || ""));
    console.log("SMOKE OK: IIFE + tick + async render chain drained, no ReferenceError");
    process.exit(0);
  }, 300);
} catch (e) {
  console.error("SMOKE FAIL:", (e && e.stack) || e);
  process.exit(1);
}
"""


def load_module():
    spec = importlib.util.spec_from_file_location("monitor_ext",
                                                 os.path.join(HERE, "monitor", "monitor_ext.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def main():
    m = load_module()
    # INTK-0079：monitor_ext.py 源体（静态锁面对拍用，沿例 open 读 bytes）
    with open(os.path.join(HERE, "monitor", "monitor_ext.py"), "rb") as _f:
        PY_SRC = _f.read()

    # ---- 1. parser: keys, values, 18 columns ----
    rows = m.parse_gpu_csv(CSV_T0)
    rec("18-field CSV parses into 2 cards", len(rows) == 2, "rows=%d" % len(rows))
    if len(rows) == 2:
        a, b = rows[0], rows[1]
        rec("uuid / index / name / mode correct",
            a["uuid"] == "GPU-aaaa1111-0000-0000-0000-0000000000aa" and a["index"] == 0
            and a["name"] == "NVIDIA GeForce RTX 4090" and a["mode"] == "WDDM"
            and b["mode"] == "TCC", "a=%s b=%s" % (a.get("mode"), b.get("mode")))
        rec("mem/enc/dec util fields present and parsed",
            a["mem_util"] == 30 and a["enc_util"] == 0 and a["dec_util"] == 12
            and b["mem_util"] == 88 and b["dec_util"] == 40,
            "a=%s/%s/%s" % (a["mem_util"], a["enc_util"], a["dec_util"]))
        rec("legacy fields untouched (util/temp/power/clocks/mem)",
            a["util"] == 55 and a["temp"] == 61 and a["power"] == 300
            and a["power_limit"] == 450 and a["sm_clock"] == 2100
            and a["mem_total_mib"] == 24576 and a["mem_used_mib"] == 1200)
        rec("N/A counters become None, not crashes",
            m.parse_gpu_csv(CSV_T0.replace(", 30, 0, 12", ", N/A, N/A, N/A"))[0]["mem_util"] is None)
        rec("4 per-card PCIe link fields parsed (pcie_gen/width + _max)",
            a["pcie_gen"] == 1 and a["pcie_width"] == 8
            and a["pcie_gen_max"] == 4 and a["pcie_width_max"] == 16
            and b["pcie_gen"] == 5 and b["pcie_gen_max"] == 5,
            "a=%s/%s@%s/%s" % (a["pcie_gen"], a["pcie_width"], a["pcie_gen_max"], a["pcie_width_max"]))
        rec("link fields are neutral data (no alarm semantics in the parser)",
            a["pcie_gen"] == 1 and a["pcie_gen_max"] == 4  # idle downclock value, kept as-is
            and b["pcie_gen"] == 5 and b["pcie_gen_max"] == 5)

    # ---- 2. short rows dropped (driver answering fewer columns than GPU_FIELDS) ----
    short = "0, Some GPU, WDDM, 8192, 100, 10, 40, 50, 100, 900\n"
    rec("rows with <18 columns are dropped", m.parse_gpu_csv(short) == [],
        "got=%s" % m.parse_gpu_csv(short))
    # the previous 14-column shape (pre-PCIe era) must also be dropped, not half-filled
    old14 = ("0, Old Shape Card, WDDM, 8192, 100, 10, 40, 50, 100, 900,"
             " GPU-dddd4444-0000-0000-0000-0000000000dd, 5, 1, 2\n")
    rec("14-column rows (missing the 4 PCIe fields) are dropped",
        m.parse_gpu_csv(old14) == [], "got=%s" % m.parse_gpu_csv(old14))

    # ---- 3. comma inside a card name cannot shift columns ----
    # nvidia-smi quotes fields that contain commas; the csv module honours that.
    weird = ('0, "NVIDIA A, B Special Card", TCC, 4096, 10, 5, 30, 40, 500, 600,'
             ' GPU-cccc3333-0000-0000-0000-0000000000cc, 1, 2, 3, 4, 16, 4, 16\n')
    w = m.parse_gpu_csv(weird)
    rec("comma in card name parsed via csv module",
        len(w) == 1 and w[0]["name"] == "NVIDIA A, B Special Card" and w[0]["dec_util"] == 3,
        "rows=%d" % len(w))

    # ---- 4. missing UUID falls back to name, never to index ----
    nouuid = ("0, Solo Card, TCC, 4096, 10, 5, 30, 40, 500, 500,"
              " N/A, 1, 2, 3, N/A, N/A, N/A, N/A\n")
    n0 = m.parse_gpu_csv(nouuid)
    rec("missing UUID falls back to name-based identity",
        len(n0) == 1 and n0[0]["uuid"] == "name:Solo Card",
        "uuid=%s" % (n0[0]["uuid"] if n0 else "none"))

    # ---- 5. index swap with stable uuid: uuid identity survives ----
    r0 = {r["uuid"]: r for r in m.parse_gpu_csv(CSV_T0)}
    r1 = {r["uuid"]: r for r in m.parse_gpu_csv(CSV_T1)}
    rec("index 0/1 swapped but uuid set identical (history cannot cross cards)",
        set(r0) == set(r1)
        and r0["GPU-aaaa1111-0000-0000-0000-0000000000aa"]["index"] == 0
        and r1["GPU-aaaa1111-0000-0000-0000-0000000000aa"]["index"] == 1
        and abs(r0["GPU-bbbb2222-0000-0000-0000-0000000000bb"]["util"]
                - r1["GPU-bbbb2222-0000-0000-0000-0000000000bb"]["util"]) < 2.0)

    # ---- 5b. dmon tx/rx parsing (per-card PCIe throughput, rev4) ----
    dmon = (
        "# gpu  rxpci  txpci \n"
        "# Idx   MB/s   MB/s \n"
        "    0     19     13 \n"
        "    1      0      0 \n"
        "    0   1168      1 \n"
        "    1      0      0 \n"
    )
    d = m.parse_dmon_txrx(dmon)
    rec("dmon -s t parsed: last full-window sample wins per index",
        d == {0: (1168.0, 1.0), 1: (0.0, 0.0)}, "got=%s" % d)
    rec("dmon garbage/N-A lines skipped, empty output -> {}",
        m.parse_dmon_txrx("# gpu\nN/A junk line\n    2   5   6\n") == {2: (5.0, 6.0)}
        and m.parse_dmon_txrx("") == {})

    # ---- 6. injection machinery is gone ----
    rec("attach()/pages()/Watcher removed",
        not hasattr(m, "attach") and not hasattr(m, "pages") and not hasattr(m, "Watcher"))
    # Driver-verified field names (621.24): utilization.encoder / utilization.decoder.
    # The old names encoder.utilization / decoder.utilization make the WHOLE
    # nvidia-smi query fail (rc=2, every card disappears), so assert the exact names.
    rec("GPU_QUERY asks for the 4 new fields (driver-valid names)",
        all(q in m.GPU_QUERY for q in
            ("uuid", "utilization.memory", "utilization.encoder", "utilization.decoder"))
        and "encoder.utilization" not in m.GPU_QUERY
        and "decoder.utilization" not in m.GPU_QUERY)
    rec("GPU_QUERY asks for the 4 PCIe link fields; GPU_FIELDS == 18",
        all(q in m.GPU_QUERY for q in
            ("pcie.link.gen.current", "pcie.link.width.current",
             "pcie.link.gen.max", "pcie.link.width.max"))
        and m.GPU_FIELDS == 18)

    # ---- 7. routes (in-process) ----
    page = m.answer("/monitor")
    rec("/monitor serves our self-owned fused page",
        page is not None and b'id="metrics"' in page[0]
        and b"/monitor.js" in page[0] and b"/monitor.css" in page[0]
        and b"/monitor-sprite.svg" in page[0]
        and b'state-badges' in page[0] and b'ctx-fill' in page[0]
        and b'req-body' in page[0] and b'cc-card' in page[0],
        "len=%s" % (len(page[0]) if page else 0))
    js = m.answer("/monitor.js")
    rec("/monitor.js serves uuid-bound script",
        js is not None and b"uuid" in js[0] and b"hist.gpus" in js[0],
        "len=%s" % (len(js[0]) if js else 0))
    # ---- rev-OBSFACE（TK-UNIGW-OBSFACE-20261215-1 S-5/S-6＝G-O3 前端镜像钉）----
    # ①fetch-frame 臂在场＝组件词汇分支（render_hint 值＝内核 COMPONENTS 对读面）
    # ②PLUGIN_META 随滚 source_face（与容器 SECTION_META_KEYS 同势）
    # ③取数失败 fail-soft 一行 unavailable
    # ④渲染腿零域字面分支＝七枚旧 hint/段名/门路径名全文件 grep 零命中
    rec("rev-OBSFACE fetch-frame arm present (component-vocabulary branch)",
        js is not None and b'sec.render_hint === "fetch-frame"' in js[0]
        and b"fillFrameCard" in js[0],
        "arm=%s" % (js is not None and b"fillFrameCard" in js[0]))
    rec("rev-OBSFACE PLUGIN_META rolls source_face (kernel meta parity)",
        js is not None and b'"source_face",' in js[0]
        and b"typeof sec.source_face === \"string\"" in js[0],
        "meta=%s" % (js is not None and b'"source_face",' in js[0]))
    rec("rev-OBSFACE fetch failure = one unavailable line, fail-soft",
        js is not None and b"unavailable" in js[0],
        "failsoft=%s" % (js is not None and b"unavailable" in js[0]))
    _domain_lits = (b"ports_table", b"capability_cards", b"unified_ports_table",
                    b"hosts_table", b"lanes_panel", b"report_rows",
                    b"event_stream", b"facade", b"status-ports", b"status-hosts",
                    b"lanes-diag", b"report-tenants", b"ws-events")
    _lit_hits = sorted(h.decode() for h in _domain_lits
                       if js is not None and h in js[0])
    rec("rev-OBSFACE zero domain literals in monitor.js (mirror pin G-O3)",
        not _lit_hits, "hits=%s" % _lit_hits)
    rec("req-totals since line locked to ISO-style date, weekday option gone",
        js is not None
        and b"const sd = new Date(t.since * 1000);" in js[0]
        and b'${sd.getFullYear()}-${String(sd.getMonth() + 1).padStart(2, "0")}' in js[0]
        and b'weekday: "short"' not in js[0],
        "locked-lines=%s weekday-gone=%s" % (
            js is not None and b"const sd = new Date(t.since * 1000);" in js[0],
            js is not None and b'weekday: "short"' not in js[0]))
    css = m.answer("/monitor.css")
    rec("/monitor.css served as text/css with the ported st-* tokens",
        css is not None and "text/css" in css[1]
        and b"--st-accent" in css[0] and b".st-metric__spark" in css[0],
        "len=%s" % (len(css[0]) if css else 0))
    sp = m.answer("/monitor-sprite.svg")
    rec("/monitor-sprite.svg served as svg with the icons we reference",
        sp is not None and "svg" in sp[1]
        and all(("<symbol id=\"i-%s\"" % k).encode() in sp[0]
                for k in ("gauge", "gpu", "memory", "disk", "link", "cpu", "sun", "moon")),
        "len=%s" % (len(sp[0]) if sp else 0))
    rec("page references no official assets (no web/sprite.svg, no app.css)",
        page is not None and b"web/sprite.svg" not in page[0]
        and b"app.css" not in page[0] and b"components.css" not in page[0])
    rec("js reads the official localStorage key for the engine key",
        js is not None and b"strata.apikey" in js[0] and b"/metrics" in js[0])
    rec("js draws ONE PCIe card (rev5): big number = lead card's "
        "instant MB/s, sub = 当前最高读速 + colour swatch + card name",
        js is not None and b"drawMultiSpark" in js[0] and b"SERIES_COLORS" in js[0]
        and b"pcie_rx_mb" in js[0]
        and b"if (!lead || rx > (lead.pcie_rx_mb || 0)) lead = g;" in js[0]  # lead = max pcie_rx_mb this round
        and "当前最高读速".encode() in js[0]                                  # sub line 1 fixed text
        and "sub.innerHTML = `当前最高读速<br>${sw(leadColor)}".encode("utf-8") in js[0]  # sub line 2 = swatch + name
        and b"mx-badge--danger" not in js[0] and b"degraded" not in js[0])
    rec("PCIe spark draws ALL in-page GPU lines, resident (INTK-0078): "
        "series = gpus.map per card (one line each, SERIES_COLORS by enum "
        "order), the lead-only series and the single-line stroke repaint are gone; "
        "missing samples push 0 so idle cards keep a flat resident line",
        js is not None
        and b"const series = gpus.map((g, i) => {" in js[0]
        and b"const hv = bh && Array.isArray(bh[uid]) ? bh[uid] : (hist.pcie[uid] || []);" in js[0]
        and b"return { uid, color: SERIES_COLORS[i % SERIES_COLORS.length], values: hv };" in js[0]
        and b"const series = leadUid" not in js[0]                # lead-only chart forbidden
        and b'ln.setAttribute("stroke", leadColor)' not in js[0])  # per-tick single-line repaint forbidden
    # OPS-1208-LEDGERALL S-3/S-4（「全部」读数源改网关台账）：静态锁＝
    # 引擎视图 12 条切片 verbatim（默认视图零变化＝③-4 的前端面）＋旧
    # 「/metrics?requests=all」取数不在场（读数源切换＝不留双路）＋台账
    # 模式三要素在场（/ledger-recent 取数、byte-offset 游标、auth_reject
    # 标注徽章＝S-4 标注不隐藏）。
    rec("requests table has TWO sources behind one face (LEDGERALL S-3/S-4): "
        "engine view keeps slice(0, 12) verbatim, the retired /metrics?requests=all "
        "fetch is gone, ledger mode fetches /ledger-recent with the byte-offset "
        "cursor and badges auth_reject/401 rows instead of hiding them",
        js is not None
        and b"body.innerHTML = requests.slice(0, 12).map((r) => {" in js[0]
        and b'"/metrics?requests=all"' not in js[0]
        and b'reqShowAll ? "/metrics?requests=all"' not in js[0]
        and b'"/ledger-recent?limit=" + LEDGER_PAGE' in js[0]
        and b'"&before=" + before' in js[0]
        and b"const rej = r.auth_reject || r.error === 401 || r.status === 401;" in js[0]
        and b'reqShowAll = false;              // false = engine view, true = ledger view' in js[0],
        "slice(0,12)=%s old-all-fetch-gone=%s ledger-fetch=%s cursor=%s reject-badge=%s"
        % (b"body.innerHTML = requests.slice(0, 12).map((r) => {" in js[0],
           b'"/metrics?requests=all"' not in js[0],
           b'"/ledger-recent?limit=" + LEDGER_PAGE' in js[0],
           b'"&before=" + before' in js[0],
           b"const rej = r.auth_reject || r.error === 401 || r.status === 401;" in js[0]))
    # INTK-0008（直修·决策者 2026-12-11 22:03「加上」）：拒绝查看面行上增来源 ip 展示。
    # 静态锁＝renderRejects 内 ip muted 小字模板 verbatim＋行时间单元格内 ${ip} 插位在
    # ${method} 后＋拒行行结构完整（colspan=9 空态面计数零变＝随 LEDGERALL 台账
    # 腿滚至 6 面，2026-12-22 随修登记）；既有锁面零触。
    _rej_ip_tpl = ('const ip = r.ip ? ` <span class="muted">${esc(r.ip)}</span>` : "";').encode("utf-8")
    _rej_row_ip = ('<tr><td>${esc(t)} <span class="muted">${who}</span>${route}${method}${ip}</td>').encode("utf-8")
    rec("reject rows carry the source ip as muted small text (INTK-0008): the ip template is "
        "verbatim in renderRejects and interpolated after ${method} inside the time cell; "
        "row structure stays intact (6 colspan=9 faces, one ip template only)",
        js is not None
        and _rej_ip_tpl in js[0]
        and _rej_row_ip in js[0]
        and js[0].count(b'colspan="9"') == 6
        and js[0].count(b'const ip = r.ip') == 1,
        "iptpl=%s rowip=%s colspan9=%s ipcount=%s" % (
            js is not None and _rej_ip_tpl in js[0],
            js is not None and _rej_row_ip in js[0],
            js[0].count(b'colspan="9"') if js else "-",
            js[0].count(b'const ip = r.ip') if js else "-"))
    # INTK-0079（用户 2026-12-07 戳破波形与显卡工作周期对不上；根修＝历史下沉后端）：
    # 静态锁＝js 数据源选择两分支在场＋旧「每 ext 拍无条件 push」唯一路径不在场；
    # py 面＝Sampler 缓冲/发布键 verbatim。行为锁（拷贝隔离＋三键发布）在第九段。
    rec("GPU/PCIe waveform history lives in the backend ring buffers (INTK-0079): "
        "js reads ext.gpu_hist/pcie_hist first and only falls back to local push; "
        "the old unconditional per-ext-tick push paths are gone; "
        "Sampler appends once per GPU tick and publishes gpu_hist/pcie_hist/gpu_hist_step",
        js is not None
        and b"const bh = (data.gpu_hist || {})[uid];" in js[0]     # renderGpus source pick
        and b": push(hist.gpus[uid] || (hist.gpus[uid] = []), g.util), 100);" in js[0]  # fallback only
        and b"const bh = (ext && ext.pcie_hist) || null;" in js[0]  # renderPcie source pick
        and b"if (!bh) {" in js[0]                                  # local push only as fallback
        and b'drawSpark($(id + "-sp"), push(hist.gpus[uid]' not in js[0]  # old unguarded per-tick push forbidden
        and js[0].count(b"push(hist.pcie[uid]") == 1                 # pcie push survives only inside the !bh fallback
        and PY_SRC is not None
        and b"GPU_HIST_LEN = 180" in PY_SRC
        and b"self._gpu_hist = {}" in PY_SRC and b"self._pcie_hist = {}" in PY_SRC
        and b'out["gpu_hist"] = {uid: list(dq) for uid, dq in self._gpu_hist.items()}' in PY_SRC
        and b'out["pcie_hist"] = {uid: list(dq) for uid, dq in self._pcie_hist.items()}' in PY_SRC
        and b'out["gpu_hist_step"] = GPU_INTERVAL' in PY_SRC
        and b"for buf, key in ((self._gpu_hist, \"util\"), (self._pcie_hist, \"pcie_rx_mb\")):" in PY_SRC)
    rec("PCIe standalone legend area removed (no legend rows in js, no legend:true "
        "opt passed, legend container stays empty)",
        js is not None and b"mx-legend__row" not in js[0] and b"legend: true" not in js[0]
        and b'const lg = $(id + "-lg");' in js[0] and b'lg.innerHTML = "";' in js[0])
    rec("disk/net subs render via innerHTML (their lines embed mx-sw legend HTML; "
        "setSub/textContent would show tags literally)",
        # 11-16 sixth-draft: read/write and down/up are now two innerHTML
        # lines under the big number, each led by its own short-stroke glyph.
        js is not None
        and 'sub.innerHTML = `${sw(RW_DOWN)}读 '.encode("utf-8") in js[0]
        and '`<br>${sw(RW_UP)}写 '.encode("utf-8") in js[0]
        and 'subN.innerHTML = `${sw(RW_DOWN)}下行 '.encode("utf-8") in js[0]
        and '`<br>${sw(RW_UP)}上行 '.encode("utf-8") in js[0])
    rec("no degradation alarm machinery anywhere in js/css "
        "(mx-badge--danger / degraded / badgeSlot / mx-bdg all absent)",
        js is not None and b"badgeSlot" not in js[0] and b"mx-bdg" not in js[0]
        and css is not None and b"mx-bdg" not in css[0]
        and b"mx-badge--danger" not in css[0])
    rec("mx-sw legend glyph is a 10x3 short stroke, not an 8x8 square",
        css is not None and b".mx-sw{display:inline-block;width:10px;height:3px" in css[0])
    rec("display-rule baseline (host hotfix, do-not-regress): mode badge rides the "
        "big number, no '% SM', icon via opts.icon",
        js is not None and b'height:20px' in js[0]          # badge in value slot
        and b"% SM" not in js[0]                            # old unit gone
        and b'icon: "gpu"' in js[0]                         # icon path unified
        and b'icon("gpu", "st-icon st-icon--sm")}${label}' not in js[0])  # no icon in label
    # rev7c: GPU card slot number moved BEFORE the name, 1-based like disk cards,
    # muted + tooltip saying the slot number drifts and is not identity.
    rec("display-rule baseline (host hotfix rev7c, do-not-regress): gpu card title "
        "= muted #index+1 (1-based, same style as disk) before the short name; "
        "old 0-based #index form never comes back",
        js is not None
        and ('<span class="muted" title="\u69fd\u4f4d\u53f7\u4f1a\u6f02\uff0c\u4ec5\u4f9b\u5bf9\u7167\uff0c\u4e0d\u4f5c\u4e3a\u8eab\u4efd">#${esc(g.index + 1)}</span> ${esc(shortName)}').encode("utf-8") in js[0]
        and b"${esc(g.index)}" not in js[0])
    # incident regression: a hotfix once referenced undefined SPEED_DECODE /
    # SPEED_PREFILL consts -> ReferenceError killed EVERY readout on the page.
    # The fix is CSS-class based (swc + .mx-sw--decode/--prefill). Never again.
    rec("incident guard: undefined-constant references SPEED_DECODE/SPEED_PREFILL "
        "must never appear in js (ReferenceError killed the whole page once)",
        js is not None and b"SPEED_DECODE" not in js[0] and b"SPEED_PREFILL" not in js[0])
    rec("incident fix in place: swc() helper defined; speed legend uses it; "
        "css carries .mx-sw--decode / .mx-sw--prefill in theme vars",
        js is not None and ('const swc = (cls) => `<i class="mx-sw ${cls}"></i>`;').encode("utf-8") in js[0]
        and b'swc("mx-sw--decode")' in js[0] and b'swc("mx-sw--prefill")' in js[0]
        and css is not None and b".mx-sw--decode{background:var(--st-accent)}" in css[0]
        and b".mx-sw--prefill{background:color-mix(in srgb,var(--st-accent) 65%,black)}" in css[0])
    rec("speed card legend shape (host hotfix): subD/subP innerHTML start with "
        "swc decode/prefill glyphs",
        js is not None
        and b'subD.innerHTML = swc("mx-sw--decode")' in js[0]
        and b'subP.innerHTML = swc("mx-sw--prefill")' in js[0])
    # 11-16 sixth-draft supersedes the &nbsp; big-number shape: the big
    # number is value + <small>MB/s</small> + a code-style spec/kind badge;
    # the 读/下行 markers moved DOWN into the small-text two lines.
    _disk_v6 = ('v.innerHTML = p[0] + `<small>${p[1]}</small>` +').encode("utf-8")
    rec("display-rule baseline (host hotfix rev6, do-not-regress): disk big number "
        "= value + <small>unit</small> + spec badge (bus minus \"Disk N · \" prefix); "
        "title head starts #number+1 (human 1-based)",
        js is not None
        and _disk_v6 in js[0]
        and ('(spec ? ` <span class="st-badge" style="height:20px">${esc(spec)}</span>` : "");').encode("utf-8") in js[0]
        and ('const spec = d.bus ? String(d.bus).replace(/^Disk\\s*\\d+\\s*·\\s*/, "") : "";').encode("utf-8") in js[0]
        and b"const head = [`#${d.number + 1}`];" in js[0]
        # the superseded &nbsp; big-number shapes must never come back
        and ('<small>${p[1]}&nbsp;${sw(RW_DOWN)}读').encode("utf-8") not in js[0]
        and ('${p[1] + "&nbsp;" : ""}${sw(RW_DOWN)}下行').encode("utf-8") not in js[0])
    rec("display-rule baseline (host hotfix rev6b, do-not-regress): wifi adapter is "
        "titled \u65e0\u7ebf\u7f51\u5361 with NO kind badge; wired = real adapter name + "
        "\u6709\u7ebf badge; NET_KIND_LABEL / WLAN gone for good",
        js is not None
        and ('const label = a.kind === "wifi" ? "\u65e0\u7ebf\u7f51\u5361" : esc(a.name);').encode("utf-8") in js[0]
        and ('const badge = a.kind === "wired" ? "\u6709\u7ebf" : "";').encode("utf-8") in js[0]
        and '(badge ? ` <span class="st-badge" style="height:20px">${esc(badge)}</span>` : "");'.encode("utf-8") in js[0]
        and b'cardHtml(id, "net", label, { icon: "link", tone: "info" })' in js[0]
        and b"NET_KIND_LABEL" not in js[0] and b"WLAN" not in js[0])

    rec("cpu card branch shapes locked: single-socket path keeps the old form "
        "+ optional GHz suffix (2026-11-17); "
        "multi-socket branch (hw.cpu_sockets > 1) reuses speed layout + hist.cpuSock buckets",
        js is not None
        # single-socket baseline (this fleet's machines; must not change)
        and b"} else if (hw.cpu != null) {" in js[0]
        and b'v.innerHTML = `${fmt(hw.cpu)}<small>%</small>` +' in js[0]
        # GHz suffix present and gated on cpu_mhz (missing field -> plain % only)
        and b"const mhz = ext && ext.cpu_mhz;" in js[0]
        and b'<small>${fmt(mhz / 1000, 2)}<small> GHz</small></small>' in js[0]
        # the GHz-less old big-number line must never come back verbatim
        and b'v.innerHTML = `${fmt(hw.cpu)}<small>%</small>`;\n' not in js[0]
        # multi-socket branch present and bucketed per socket
        and b"Array.isArray(hw.cpu_sockets) && hw.cpu_sockets.length > 1" in js[0]
        and b"hist.cpuSock" in js[0])
    rec("cpu card title carries static model (ext.cpu_name, both branches) + idempotent "
        "late-ext label refresh; absent field keeps plain 'CPU', never invents a name "
        "(2026-11-17)",
        js is not None
        and 'const cpuLabel = "CPU" + (ext && ext.cpu_name ? ` · ${esc(ext.cpu_name)}` : "");'.encode("utf-8") in js[0]
        and b'setCpuTitle(ensure(host, id, cardHtml(id, "cpu", cpuLabel, { icon: "cpu", tone: "info", speed: true })))' in js[0]
        and b'setCpuTitle(ensure(host, id, cardHtml(id, "cpu", cpuLabel, { icon: "cpu", tone: "info" })))' in js[0]
        and b'lt.innerHTML !== cpuLabel) lt.innerHTML = cpuLabel;' in js[0]
        # bare-title old form must never come back for the cpu card
        and b'cardHtml(id, "cpu", "CPU",' not in js[0])
    rec("cpu_name sampler: stdlib registry (nt) / /proc/cpuinfo (posix), whitespace-collapsed, "
        "64-char cap, empty on any failure -> field omitted",
        getattr(m, "cpu_name", None) is not None
        and b"ProcessorNameString" in open(os.path.join(HERE, "monitor", "monitor_ext.py"), "rb").read()
        and b'"/proc/cpuinfo"' in open(os.path.join(HERE, "monitor", "monitor_ext.py"), "rb").read()
        and b'name = " ".join(name.split())' in open(os.path.join(HERE, "monitor", "monitor_ext.py"), "rb").read()
        and b'return name[:64]' in open(os.path.join(HERE, "monitor", "monitor_ext.py"), "rb").read())
    rec("cpu legend baseline (host hotfix rev7): multi-socket subs led by cpu1/cpu2 "
        "swatch glyphs + subOf(); single-socket sub gets cpu1 glyph + cores/threads or "
        "\u6574\u673a fallback (old setSub threads line gone)",
        js is not None
        and b'sd1.innerHTML = swc("mx-sw--cpu1") + subOf(0);' in js[0]
        and b'sd2.innerHTML = swc("mx-sw--cpu2") + subOf(n)' in js[0]
        and b'sub1.innerHTML = swc("mx-sw--cpu1") + (st.threads ?' in js[0]
        and "\u6574\u673a".encode("utf-8") in js[0]
        and b'setSub(id + "-s", st.threads' not in js[0])
    rec("cpu legend colours: css .mx-sw--cpu1/--cpu2 keyed to info theme vars; "
        ".st-metric__spark .speed-prefill re-based to currentColor so each card's "
        "right/prefill line auto-matches its own main line (accent vs info tone)",
        css is not None
        and b".mx-sw--cpu1{background:var(--st-info)}" in css[0]
        and b".mx-sw--cpu2{background:color-mix(in srgb,var(--st-info) 65%,black)}" in css[0]
        and b".st-metric__spark .speed-prefill{color:color-mix(in srgb,currentColor 65%,black)}" in css[0])
    rec("sub-line alignment skeleton (host hotfix): cardHtml wraps label text in "
        "mx-label-t (always one line + ellipsis); css locks the wrap rule and the "
        "fixed-height big-number row so subs start at the same offset on every card",
        js is not None
        and b'<span class="st-metric__label">${icon(o.icon || "activity", "st-icon st-icon--sm")}<span class="mx-label-t">${labelHtml}</span></span>' in js[0]
        and css is not None
        and b".mx-label-t{white-space:nowrap;overflow:hidden;text-overflow:ellipsis;min-width:0}" in css[0]
        and b"min-height:var(--st-fs-stat);white-space:nowrap}" in css[0]
        # badge baseline fix (rev7b): the inline-block .st-badge on the baseline
        # used to stretch the big-number line box and push subs down; centring it
        # is the real cure. The short-lived inline-flex variant is banned.
        and b".st-metric__value .st-badge{vertical-align:middle}" in css[0]
        and b"display:inline-flex;align-items:center;gap:0" not in css[0])
    # ---- OPS-1206-GPUSPLIT S-3: gpu split-value layout static locks ----
    _pv_tpl = ('${(g.mem_used_mib / 1024).toFixed(1)}<small> / ${(g.mem_total_mib / 1024).toFixed(0)} GB</small>').encode("utf-8")
    rec("gpu split-value skeleton (splitValue opts, no sp2)",
        js is not None
        # INTK-0075 追加直修（用户裁定 2026-12-06 二更）：显卡卡明细小字＝卡级通栏不分列
        # （splitSub:false＝-s 提到两列之外、两列不挂 sub、无「显存」标签与 -ps 占位）
        and ('splitValue: true, splitSub: false').encode("utf-8") in js[0]
        and b"o.speed || o.splitValue" in js[0]
        and b"o.splitSub === false" in js[0]
        # -sp2 波形组条件仍仅 o.speed（splitValue 不产 sp2），sp2 行计数钉死 =3（改前对拍值）
        and b'(o.speed ? `<g id="${id}-sp2"' in js[0]
        and sum(1 for _ln in js[0].splitlines() if b"sp2" in _ln) == 3,
        "sp2lines=%s" % (sum(1 for _ln in js[0].splitlines() if b"sp2" in _ln) if js else "-"))
    rec("gpu old mem segment in parts gone",
        js is not None
        and b"parts.push(`${(g.mem_used_mib" not in js[0]
        and 'GB \u663e\u5b58'.encode("utf-8") not in js[0]          # GPUDEDUP 锁不回归
        and sum(1 for _ln in js[0].splitlines()
                if '\u663e\u5b58\u5229\u7528\u7387'.encode("utf-8") in _ln) == 1,
        "memutil-lines=%s" % (sum(1 for _ln in js[0].splitlines()
                                  if '\u663e\u5b58\u5229\u7528\u7387'.encode("utf-8") in _ln) if js else "-"))
    rec("gpu mem value rides pv slot",
        js is not None
        and _pv_tpl in js[0]                                        # pv 槽模板 verbatim
        and sum(1 for _ln in js[0].splitlines() if b"g.mem_used_mib" in _ln) == 1,  # grep -c 语义＝1（A-4）
        "memlines=%s pvtpl=%s" % (
            sum(1 for _ln in js[0].splitlines() if b"g.mem_used_mib" in _ln) if js else "-",
            js is not None and _pv_tpl in js[0]))
    # ---- OPS-1206-GPUOVERFLOW S-2: gpu right-column overflow fix (css) locks ----
    # INTK-0075 追加直修沿例改锁：22px 字号钳制规则（估算级预算·真机被用户验收证伪）已从 css 删除，
    # 该 rec 改为「gap 保留＋钳制规则与其字面均不在场」断言；右列回归 :177 共享 2.2vw 阶梯由下方
    # 三更 directfix 锁断言。四更（用户裁定 2026-12-06 20:3x＝大字区单位小字跨卡统一）：
    # small 12px/margin 2px 缩单位覆盖同删＝反转为「不在场」断言（含字面 not in）。计数 5->4。
    _gpu_r1 = b'.metric-card[data-mx-section="gpu"] .speed-values{gap:var(--st-s-2)}'
    _gpu_r2 = b'.metric-card[data-mx-section="gpu"] .speed-prefill .st-metric__value{font-size:clamp(var(--st-fs-lg),1.9vw,22px)}'
    _gpu_r3 = b'.metric-card[data-mx-section="gpu"] .speed-prefill .st-metric__value small{font-size:var(--st-fs-xs);margin-left:2px}'
    rec("gpu right column overflow fix: tight gap kept; 22px font clamp + 12px unit override removed "
        "(css, INTK-0075/0076 directfix, unit unified to shared 14px)",
        css is not None
        and _gpu_r1 in css[0]
        and _gpu_r2 not in css[0] and b'1.9vw,22px' not in css[0]
        and _gpu_r3 not in css[0]
        and css[0].count(b'data-mx-section="gpu"]') == 4,  # 5 -> 4: INTK-0076 四更删 small 覆盖一枚（沿例同步）
        "r1=%s r3gone=%s r2gone=%s mxcount=%s" % (
            css is not None and _gpu_r1 in css[0],
            css is not None and _gpu_r3 not in css[0],
            css is not None and _gpu_r2 not in css[0],
            css[0].count(b'data-mx-section="gpu"]') if css else "-"))
    # ---- OPS-1206-GPUFIT S-2: gpu right-column fit (incompressible + breathing) locks ----
    _fit_r1 = b'.metric-card[data-mx-section="gpu"] .speed-prefill{flex:0 0 auto}'
    _fit_r2 = b'.metric-card[data-mx-section="gpu"] .speed-prefill .st-metric__value{padding-right:var(--st-s-1)}'
    rec("gpu right column fit: incompressible right column (flex 0 0 auto) + 4px edge breathing (css)",
        css is not None
        and _fit_r1 in css[0] and _fit_r2 in css[0]
        and css[0].count(b'data-mx-section="gpu"]') == 4,  # 5 -> 4: INTK-0076 四更删 small 覆盖一枚（沿例同步）
        "fit_r1=%s fit_r2=%s mxcount=%s" % (
            css is not None and _fit_r1 in css[0],
            css is not None and _fit_r2 in css[0],
            css[0].count(b'data-mx-section="gpu"]') if css else "-"))
    # ---- INTK-0075 追加直修 S-2: 右列回归共享大数字阶梯＋明细通栏不分列＋徽章回大字行原位（js+css）
    # （用户裁定 2026-12-06 二更：「底部小字部分根本就不应该分成左右两端，只有大字部分参考速度卡片」
    #  ＋「为什么要保留骨架槽位」＝-ps 槽不空挂而是对显卡卡不存在；
    #  三更：「MCDM 和 WDDM 为什么又给放下面去了？！…我的需求从始至终没让动一点点小字区域的版式！」
    #  ＝徽章回 -v 内联原位（原始 GPUSPLIT 形制），小字通栏内零徽章，1920 宽度冲突＝css gpu 作用域
    #  徽章收字一条解决（padding/字号/gap，实测 need 264→246 ≤ 256.7），禁进小字区）----
    _fullsub_s = ('<span class="st-metric__sub" id="${id}-s"></span>').encode("utf-8")
    _v_badge = ('(g.mode ? ` <span class="st-badge" style="height:20px">${esc(g.mode)}</span>` : "");').encode("utf-8")
    # 五更（用户裁定：徽章字号不得变）＝收字规则改写为 padding-only；font-size/gap 覆盖不得回归
    _badge_shrink = b'.metric-card[data-mx-section="gpu"] .speed-values .st-metric__value .st-badge{padding:0 6px}'
    rec("gpu directfix (INTK-0075, user rulings 2026-12-06-2/-3): full-width detail sub (splitSub:false, "
        "no -ps slot, no badge in sub) + mode badge inline in big-number row + gpu-scoped badge shrink "
        "+ shared 2.2vw ladder unlocked (js verbatim + css :177 kept)",
        js is not None and css is not None
        and _fullsub_s in js[0] and _v_badge in js[0]
        # 小字通栏＝纯 setSub textContent，不含徽章（二更 innerHTML 写法不得回归）
        and b's.innerHTML = esc(parts.join' not in js[0]
        and sum(1 for _ln in js[0].splitlines() if b'setSub(id + "-s", parts.join' in _ln) == 2  # gpu＋ram
        and b".speed-values .st-metric__value{font-size:clamp(20px,2.2vw,var(--st-fs-stat))}" in css[0]
        and _badge_shrink in css[0]
        and b".st-metric__sub .st-badge" not in css[0]  # 二更「徽章进小字行」css 不得回归
        # 五更反锁：徽章字号/点距覆盖不得回归（三更 10px/3px 字面不在场）
        and b'font-size:10px;gap:3px' not in css[0] and b'.st-badge{padding:0 6px;font-size' not in css[0],
        "fullsub=%s vbadge=%s nosubbadge=%s shared=%s shrink=%s" % (
            js is not None and _fullsub_s in js[0],
            js is not None and _v_badge in js[0],
            js is not None and b's.innerHTML = esc(parts.join' not in js[0],
            css is not None and b".speed-values .st-metric__value{font-size:clamp(20px,2.2vw,var(--st-fs-stat))}" in css[0],
            css is not None and _badge_shrink in css[0]))
    # ---- 7b. node smoke: eval the whole IIFE against a DOM stub. Any
    # undefined identifier (the SPEED_DECODE-class incident: undefined consts
    # -> ReferenceError -> EVERY readout gone, user-confirmed) throws here.
    # node --check cannot catch undefined identifiers; running can.
    # Harness is generated at runtime (kept out of the shipped file count).
    # Skipped (not failed) on boxes without node — it is a dev/CI guard.
    import shutil as _shutil
    import subprocess as _sp
    import tempfile as _tf
    _node = _shutil.which("node")
    if _node:
        with _tf.NamedTemporaryFile("w", suffix=".js", delete=False, encoding="utf-8") as _t:
            _t.write(_NODE_SMOKE)
            _hp = _t.name
        try:
            _r = _sp.run([_node, _hp, os.path.join(HERE, "monitor", "monitor.js")],
                         capture_output=True, text=True, timeout=30)
            rec("node smoke: monitor.js IIFE + full tick chain run against a DOM "
                "stub, no ReferenceError/TypeError (SPEED_DECODE incident class)",
                _r.returncode == 0 and "SMOKE OK" in (_r.stdout or ""),
                (_r.stderr or _r.stdout or "").strip()[-200:])
            import re as _re
            _tline = ""
            for _ln in (_r.stdout or "").splitlines():
                if _ln.startswith("TOTALS "):
                    _tline = _ln[len("TOTALS "):]
            try:
                _txt = json.loads(_tline)
            except Exception:
                _txt = ""
            rec("req-totals line renders real Y-M-D (smoke)",
                bool(_re.match(r"^自 \d{4}-\d{2}-\d{2} \d{2}:\d{2}：\d", _txt)) and "周" not in _txt,
                "line=%r" % (_txt[:80],))
        finally:
            try:
                os.unlink(_hp)
            except OSError:
                pass
    else:
        rec("node smoke skipped (node not installed on this box)", True)

    # ---- 7c. gate queue merged into state card (2026-11-19 human call): the
    # standalone "等待中" card is retired. ext.gate.queued=2 -> NO card-gate ever
    # (pruned if stale); the state card carries it: label mentions 「网关队列」 + count,
    # engine-queue vs gateway-queue wording distinguished. queued back to 0 ->
    # label returns to idle wording.
    if _node:
        _GATE_SMOKE = r"""
"use strict";
const fs = require("fs");
const src = fs.readFileSync(process.argv[2], "utf-8");
const els = {};
function registerIds(id) { els[id] = makeEl(id); return els[id]; }
function makeEl(id) {
  const _s = new Set();
  const el = {
    id, hidden: false, _html: "", textContent: "", className: "",
    dataset: {}, children: [], style: {}, _removed: false,
    classList: {
      toggle(c, force) {
        if (force === true) _s.add(c);
        else if (force === false) _s.delete(c);
        else if (_s.has(c)) _s.delete(c); else _s.add(c);
      },
      add(c) { _s.add(c); }, remove(c) { _s.delete(c); },
      contains(c) { return _s.has(c); },
    },
    set innerHTML(v) { this._html = String(v); },
    get innerHTML() { return this._html; },
    querySelector(sel) { return makeEl(id + sel); },
    querySelectorAll(sel) { return [makeEl(id + sel + "0"), makeEl(id + sel + "1")]; },
    setAttribute() {}, getAttribute() { return null; },
    insertAdjacentHTML(pos, html) {
      this._html += html;
      const re = /id="([^"]+)"/g; let m;
      const sec = /data-mx-section="([^"]+)"/.exec(html);
      let firstId = true;
      while ((m = re.exec(html))) {
        if (!document.getElementById(m[1])) registerIds(m[1]);
        // 真实 DOM：网格 children 只含外层卡片（-v/-s/-sp 是孙节点），
        // pruneSection 因此只可能收外层卡。
        if (sec && firstId) {
          firstId = false;
          const child = document.getElementById(m[1]);
          if (child && !this.children.includes(child)) {
            child.dataset = child.dataset || {};
            child.dataset.mxSection = sec[1];
            child.remove = () => {
              child._removed = true;
              const i = this.children.indexOf(child);
              if (i >= 0) this.children.splice(i, 1);
            };
            this.children.push(child);
          }
        }
      }
    },
    remove() { this._removed = true; },
  };
  return el;
}
const IDS = ["api-key", "apikey-note", "apikey-row", "apikey-row-inner",
  "cc-bars", "cc-card", "cc-facts", "cc-mem-bar", "cc-mem-text", "cc-note",
  "cc-slots-bar", "cc-slots-text", "cc-sum", "ctx-fill", "ctx-pct", "ctx-sub",
  "metrics", "mx-status", "ram-bar", "ram-progress", "ram-text", "req-all", "req-more", "req-rej",
  "req-body", "req-totals", "req-wrap", "slots-bar", "slots-text",
  "state-badges", "state-bar", "state-detail", "state-gate",
  "state-label", "state-progress",
  "temp-bar", "temp-text", "theme-btn", "theme-icon"];
for (const id of IDS) els[id] = makeEl(id);

global.document = {
  readyState: "complete",
  getElementById: (id) => (els[id] && !els[id]._removed) ? els[id] : null,
  querySelector: () => null,
  querySelectorAll: () => [],
  addEventListener: () => {},
  documentElement: { dataset: {}, setAttribute() {}, getAttribute() { return null; } },
  matchMedia: () => ({ matches: false, addEventListener: () => {} }),
  // OPS-1206-MONFE S-7：既有桩缺省＝可见态，防可见性门控误伤既有断言
  visibilityState: "visible",
};
global.localStorage = { _m: {}, getItem(k) { return k in this._m ? this._m[k] : null; },
  setItem(k, v) { this._m[k] = String(v); }, removeItem(k) { delete this._m[k]; } };
global.window = global;
global.matchMedia = () => ({ matches: false, addEventListener: () => {} });
global.AbortController = class { constructor() { this.signal = {}; } abort() {} };

// OPS-1206-MONFE S-2：分频靠 Date.now 时戳门控；桩把每次 setTimeout 视为时间流逝
// （≥TICK_ENGINE_MS），保持既有桩"每拍都拉 /metrics 与 /slots"的覆盖面。
let vnow = Date.now();
Date.now = () => vnow;

// __gate is swapped between explicit ticks: absent -> queued=2 -> queued=0
global.__gate = undefined;
global.__tick = null;          // captured from monitor.js's own setTimeout(tick, TICK_MS)
global.__slots = undefined;    // /slots fixture: undefined -> 404, else the array
global.fetch = async (url, opts) => {
  if (String(url).includes("/slots")) {
    if (global.__slots === undefined) return { ok: false, status: 404, json: async () => null };
    return { ok: true, status: 200, json: async () => global.__slots };
  }
  if (String(url).includes("/metrics")) {
    return { ok: true, status: 200, json: async () => ({
      engine: { state: "idle", expert_slots: 2, expert_cache_mib: 512, max_context: 131072 },
      live: { state: "idle", prompt_tokens: 0, max_context: 131072 },
      hardware: {}, hardware_static: {}, history: {}, requests: [], requests_kept: 0,
      totals: {}, conversation_cache: { enabled: false } }) };
  }
  const ext = {
    ok: true, ts: Date.now() / 1000, gpus: [], pcie_txrx_supported: false,
    ram: { used: 8e9, total: 32e9 }, swap: { used: 0, total: 0 },
    disks: [], net: [],
  };
  if (global.__gate !== undefined) ext.gate = global.__gate;
  return { ok: true, status: 200, json: async () => ext };
};

// stub setTimeout: capture the scheduled tick, do NOT auto-chain (explicit drive).
// OPS-1206-MONFE S-2：显式驱动的每拍间隔虚拟推进 ≥TICK_ENGINE_MS（2.6s），
// 保持既有桩"每拍都拉 /metrics 与 /slots"的覆盖面语义。
const realSetTimeout = setTimeout;
global.setTimeout = (fn) => { vnow += 2600; global.__tick = fn; return 0; };

const gateCard = () => els["card-gate"] && !els["card-gate"]._removed;

try {
  (0, eval)(src);              // tick #1 starts (gate field absent)
  process.on("uncaughtException", (e) => { console.error("GATE SMOKE FAIL (async):", (e && e.stack) || e); process.exit(1); });
  process.on("unhandledRejection", (e) => { console.error("GATE SMOKE FAIL (rejection):", (e && e.stack) || e); process.exit(1); });
  const settle = () => new Promise((res) => realSetTimeout(res, 80));
  (async () => {
    await settle();                                   // tick #1 rendered with NO gate field
    console.log("G0ABSENT " + (gateCard() ? 0 : 1));
    global.__gate = { inflight: 1, queued: 2, limit: 1, waited_total: 1500, beat_total: 3 };
    await global.__tick();                            // tick #2: gate queued=2 -> state card, NO standalone card
    const shown = gateCard();
    const label = (els["state-label"] && els["state-label"].textContent) || "";
    console.log("G2STATE " + (shown ? 1 : 0) + " LABEL " + JSON.stringify(label));
    global.__gate = { inflight: 1, queued: 0, limit: 1, waited_total: 1500, beat_total: 3 };
    await global.__tick();                            // tick #3: queued back to 0 -> label back to idle
    const label3 = (els["state-label"] && els["state-label"].textContent) || "";
    console.log("G0PRUNED " + (gateCard() ? 0 : 1) + " LABEL3 " + JSON.stringify(label3));
    global.__gate = { inflight: 3, queued: 2, limit: 7, waited_total: 1500, beat_total: 3 };
    await global.__tick();                            // tick #4: fixed one-row gate line, no /slots yet
    const g4 = (els["state-gate"] && els["state-gate"].textContent) || "";
    console.log("G3MN " + JSON.stringify(g4));
    global.__slots = [
      {id:0, is_processing:true, state:"decoding"}, {id:1, is_processing:true, state:"prefill"},
      {id:2, is_processing:true, state:"decoding"}, {id:3, is_processing:false, state:"idle"},
      {id:4, is_processing:false, state:"idle"}, {id:5, is_processing:false, state:"idle"},
      {id:6, is_processing:false, state:"idle"}];
    await global.__tick();                            // tick #5: basalt-shape /slots -> per-state counts
    const g5 = (els["state-gate"] && els["state-gate"].textContent) || "";
    console.log("G4SLOTS " + JSON.stringify(g5));
    global.__slots = [{id:0, is_processing:true}, {id:1, is_processing:false}];
    await global.__tick();                            // tick #6: Strata-shape /slots -> 运行 n
    const g6 = (els["state-gate"] && els["state-gate"].textContent) || "";
    console.log("G5STRATA " + JSON.stringify(g6));
    console.log("GATE SMOKE DONE");
    process.exit(0);
  })().catch((e) => { console.error("GATE SMOKE FAIL:", (e && e.stack) || e); process.exit(1); });
} catch (e) {
  console.error("GATE SMOKE FAIL:", (e && e.stack) || e);
  process.exit(1);
}
"""
        with _tf.NamedTemporaryFile("w", suffix=".js", delete=False, encoding="utf-8") as _t:
            _t.write(_GATE_SMOKE)
            _gp = _t.name
        try:
            _gr = _sp.run([_node, _gp, os.path.join(HERE, "monitor", "monitor.js")],
                          capture_output=True, text=True, timeout=30)
            _out = _gr.stdout or ""
            _g0 = "G0ABSENT 1" in _out
            _line2 = ""
            for _ln in _out.splitlines():
                if _ln.startswith("G2STATE"):
                    _line2 = _ln
            _nocard = "G2STATE 0" in _out
            _gw = "网关队列" in _line2 and "2" in _line2
            _gp0 = "G0PRUNED 1" in _out
            rec("gate queue: standalone card retired, state card carries it", _g0 and _nocard and _gw and _gp0,
                "absent-hidden=%s no-card-on-queued=%s state-label-carries=%s pruned=%s (%s)"
                % (_g0, _nocard, _gw, _gp0, (_gr.stderr or _out or "").strip()[-120:]))
            rec("gate queue label source-worded", _gw,
                "line=%r" % (_line2[:120],))
            # 2026-11-19 human call: state card shows concurrency m/n (inflight/
            # limit, gateway-side counters) in EVERY state, and per-source queue
            # counts (闸排队 vs 引擎排队) whenever either is non-zero.
            _l4 = _d4 = ""
            for _ln in _out.splitlines():
                if _ln.startswith("G3MN"):
                    _l4 = _ln[5:]
            _mn = "最大并发 7" in _l4 and "闸排队 2" in _l4 and "引擎排队 0" in _l4
            _g5 = ""
            for _ln in _out.splitlines():
                if _ln.startswith("G4SLOTS"):
                    _g5 = _ln[9:]
            _sl = "读取 1 · 生成 2" in _g5 and "闸排队 2" in _g5 and "引擎排队 0" in _g5
            _g6 = ""
            for _ln in _out.splitlines():
                if _ln.startswith("G5STRATA"):
                    _g6 = _ln[10:]
            _st = "运行 1" in _g6
            rec("gate row: limit + per-state running + both queue counts, one line", _mn and _sl and _st,
                "no-slots=%r basalt=%r strata=%r" % (_l4[:120], _g5[:120], _g6[:120]))
        finally:
            try:
                os.unlink(_gp)
            except OSError:
                pass
    else:
        rec("gate-card behaviour smoke skipped (node not installed)", True)

    # ---- 7c-bis. RTN-MONITOR-GATE-LIM-20261221：「最大并发」与引擎侧 /metrics 解耦。
    # 两向用例（票 §④）：
    #   ① /ext.json 有 gate 段 → 状态行必显 gate.limit 数值（网关自有真源，不依赖 /metrics）；
    #   ② /metrics 挂起（永不落定）→ renderState 不被卡住：/ext.json 到位即画状态行，
    #      状态行显出 gate 段限值（证明渲染不被引擎侧请求阻塞）。
    # 桩要点：__metricsHang 置真时 /metrics 返回一个永不 resolve 的 Promise（模拟引擎未
    # 加载/无 key 时该请求长时间挂起），tick() 的 Promise.all 因此不落定——但状态行仍须在
    # ext 到位那一拍被画出（本修把 renderState 从 `if (met)` 块解耦出来）。
    if _node:
        _GATELIM_SMOKE = r"""
"use strict";
const fs = require("fs");
const src = fs.readFileSync(process.argv[2], "utf-8");
const els = {};
function registerIds(id) { els[id] = makeEl(id); return els[id]; }
function makeEl(id) {
  const _s = new Set();
  const el = {
    id, hidden: false, _html: "", textContent: "", className: "",
    dataset: {}, children: [], style: {}, _removed: false,
    classList: {
      toggle(c, force) {
        if (force === true) _s.add(c);
        else if (force === false) _s.delete(c);
        else if (_s.has(c)) _s.delete(c); else _s.add(c);
      },
      add(c) { _s.add(c); }, remove(c) { _s.delete(c); },
      contains(c) { return _s.has(c); },
    },
    set innerHTML(v) { this._html = String(v); },
    get innerHTML() { return this._html; },
    querySelector(sel) { return makeEl(id + sel); },
    querySelectorAll(sel) { return [makeEl(id + sel + "0"), makeEl(id + sel + "1")]; },
    setAttribute() {}, getAttribute() { return null; },
    insertAdjacentHTML(pos, html) {
      this._html += html;
      const re = /id="([^"]+)"/g; let m;
      while ((m = re.exec(html))) if (!document.getElementById(m[1])) registerIds(m[1]);
    },
    remove() { this._removed = true; },
  };
  return el;
}
const IDS = ["api-key", "apikey-note", "apikey-row", "apikey-row-inner",
  "cc-bars", "cc-card", "cc-facts", "cc-mem-bar", "cc-mem-text", "cc-note",
  "cc-slots-bar", "cc-slots-text", "cc-sum", "ctx-fill", "ctx-pct", "ctx-sub",
  "metrics", "mx-status", "ram-bar", "ram-progress", "ram-text", "req-all", "req-more", "req-rej",
  "req-body", "req-totals", "req-wrap", "slots-bar", "slots-text",
  "state-badges", "state-bar", "state-detail", "state-gate",
  "state-label", "state-progress",
  "temp-bar", "temp-text", "theme-btn", "theme-icon"];
for (const id of IDS) els[id] = makeEl(id);

global.document = {
  readyState: "complete",
  getElementById: (id) => (els[id] && !els[id]._removed) ? els[id] : null,
  querySelector: () => null,
  querySelectorAll: () => [],
  addEventListener: () => {},
  documentElement: { dataset: {}, setAttribute() {}, getAttribute() { return null; } },
  matchMedia: () => ({ matches: false, addEventListener: () => {} }),
  visibilityState: "visible",
};
global.localStorage = { _m: {}, getItem(k) { return k in this._m ? this._m[k] : null; },
  setItem(k, v) { this._m[k] = String(v); }, removeItem(k) { delete this._m[k]; } };
global.window = global;
global.matchMedia = () => ({ matches: false, addEventListener: () => {} });
global.AbortController = class { constructor() { this.signal = {}; } abort() {} };

let vnow = Date.now();
Date.now = () => vnow;
const realSetTimeout = setTimeout;

// __metricsHang=true → /metrics 返回永不落定的 Promise（模拟引擎侧请求挂起）；
// __gate 为状态行的网关自有真源；__slots 控 /slots。
global.__metricsHang = false;
global.__gate = undefined;
global.__slots = undefined;
// H-1 夹具驱动纪律：弃置的挂起 tick（用例②）其 fetch promise 永挂在微任务队列——
// 其后每拍「先完成在前的 ext/slots（同步 resolve 即入队），再撞挂起的 metrics」。
// 故显式驱动的拍必须 await settle()：让本拍 fetch 链全部落定、渲染完成后再读数
// （不 settle 则读到的是上一拍文案＝假绿/假红源头，H-1 补夹具时实测踩中）。
global.fetch = async (url, opts) => {
  if (String(url).includes("/slots")) {
    if (global.__slots === undefined) return { ok: false, status: 404, json: async () => null };
    return { ok: true, status: 200, json: async () => global.__slots };
  }
  if (String(url).includes("/metrics")) {
    if (global.__metricsHang) return new Promise(() => {});   // 永不落定：tick 的 Promise.all 卡住
    return { ok: true, status: 200, json: async () => ({
      engine: { state: "idle", expert_slots: 2, expert_cache_mib: 512, max_context: 131072 },
      live: { state: "idle", prompt_tokens: 0, max_context: 131072 },
      hardware: {}, hardware_static: {}, history: {}, requests: [], requests_kept: 0,
      totals: {}, conversation_cache: { enabled: false } }) };
  }
  const ext = {
    ok: true, ts: Date.now() / 1000, gpus: [], pcie_txrx_supported: false,
    ram: { used: 8e9, total: 32e9 }, swap: { used: 0, total: 0 },
    disks: [], net: [],
  };
  if (global.__gate !== undefined) ext.gate = global.__gate;
  return { ok: true, status: 200, json: async () => ext };
};

global.setTimeout = (fn) => { vnow += 2600; global.__tick = fn; return 0; };
global.clearTimeout = () => {};

const gateLine = () => (els["state-gate"] && els["state-gate"].textContent) || "";

try {
  (0, eval)(src);              // tick #1 starts
  process.on("uncaughtException", (e) => { console.error("GATELIM SMOKE FAIL (async):", (e && e.stack) || e); process.exit(1); });
  process.on("unhandledRejection", (e) => { console.error("GATELIM SMOKE FAIL (rejection):", (e && e.stack) || e); process.exit(1); });
  const settle = () => new Promise((res) => realSetTimeout(res, 80));
  (async () => {
    await settle();                                   // tick #1（gate 缺席）渲染完成
    // 用例①：/ext.json 有 gate 段（limit=6）→ 状态行必显「最大并发 6」。
    // metrics 正常落定，tick 正常走完。
    global.__gate = { inflight: 1, queued: 0, limit: 6, waited_total: 0, beat_total: 0 };
    await global.__tick();
    const l1 = gateLine();
    console.log("GL1 " + JSON.stringify(l1));
    // 用例③（H-1·QA 验收黄项补）：gate 段存在但 limit 异形（null/负数/非整数）
    // ＝「网关没报 limit」，绝不当作 0 误报「未开启」，应走退链：本夹具无 caps 快照
    // （fetch 桩 /v1/capabilities 缺席→capsSnap=null）→ 退「闸状态未知」。
    // 反证：limit=0（严格数值 0）才显「未开启」——网关自 decl 未开闸，非「读不到」。
    // 次序纪律（H-1 补夹具时实测踩中）：异形拍必须在挂起拍（用例②）之前——挂起 fetch
    // 永挂在微任务管道，其后任何 await tick() 都会撞进同一条永挂管道而静默不渲染，
    // 读数全是上一拍文案＝假绿/假红源头。故先跑完全部可渲染拍，挂起拍置末。
    global.__gate = { inflight: 0, queued: 0, limit: null, waited_total: 0, beat_total: 0 };
    await global.__tick(); await settle();
    console.log("GL4NULL " + JSON.stringify(gateLine()));
    global.__gate = { inflight: 0, queued: 0, limit: -3, waited_total: 0, beat_total: 0 };
    await global.__tick(); await settle();
    console.log("GL4NEG " + JSON.stringify(gateLine()));
    global.__gate = { inflight: 0, queued: 0, limit: 2.5, waited_total: 0, beat_total: 0 };
    await global.__tick(); await settle();
    console.log("GL4FRAC " + JSON.stringify(gateLine()));
    global.__gate = { inflight: 0, queued: 0, limit: 0, waited_total: 0, beat_total: 0 };
    await global.__tick(); await settle();
    console.log("GL4ZERO " + JSON.stringify(gateLine()));
    // 恢复有效限值：状态行回显真值（退链可逆）
    global.__gate = { inflight: 1, queued: 0, limit: 6, waited_total: 0, beat_total: 0 };
    await global.__tick(); await settle();
    console.log("GL5BACK " + JSON.stringify(gateLine()));
    // 用例②（置末·挂起拍）：/metrics 挂起（永不落定）→ tick 的 Promise.all 不落定。
    // 判据＝挂起拍不返回（hung=0）＝渲染管线被引擎侧请求阻塞的事实坐实；本修的价值
    // 在解耦语义本身（ext 到位即画、metrics 缺席不冻状态行——用例①③④已直证渲染链
    // 不依赖 metrics 成功），挂起拍只证「metrics 挂起时 tick 不落定」这一既有事实。
    // 挂起拍的 promise 必须弃置（不留可等待引用）：挂起 fetch 永挂微任务管道，若
    // await 它则本夹具后续任何拍都静默不渲染（H-1 补夹具时实测踩中）。
    global.__metricsHang = true;
    let hung = false;
    global.__tick().then(() => { hung = true; }, () => {});   // 不 await、不留可等待引用
    await settle();                                    // 给挂起的 tick 一点时间（它不会落定）
    console.log("GL2HUNG " + (hung ? 1 : 0));          // 期望 0：metrics 挂起 → tick 未落定
    console.log("GATELIM SMOKE DONE");
    process.exit(0);
  })().catch((e) => { console.error("GATELIM SMOKE FAIL:", (e && e.stack) || e); process.exit(1); });
} catch (e) {
  console.error("GATELIM SMOKE FAIL:", (e && e.stack) || e);
  process.exit(1);
}
"""
        with _tf.NamedTemporaryFile("w", suffix=".js", delete=False, encoding="utf-8") as _t:
            _t.write(_GATELIM_SMOKE)
            _glp = _t.name
        try:
            _glr = _sp.run([_node, _glp, os.path.join(HERE, "monitor", "monitor.js")],
                           capture_output=True, text=True, timeout=30)
            _glout = _glr.stdout or ""
            _gl1 = ""
            _gl2h = ""
            _gl4 = {}
            _gl5 = ""
            for _ln in _glout.splitlines():
                if _ln.startswith("GL1 "):
                    _gl1 = _ln[4:]
                elif _ln.startswith("GL2HUNG "):
                    _gl2h = _ln[8:].strip()
                elif _ln.startswith("GL4"):
                    # 标签切分须到首个空格为止（"GL4NEG ..." 标签 5 字符、"GL4NULL ..."
                    # 标签 6 字符——定长切片会把短标签切进值里＝键名错配假红，实测踩中）
                    _gl4[_ln[3:].split(" ", 1)[0]] = _ln[3:].split(" ", 1)[1].strip() if " " in _ln[3:] else ""
                elif _ln.startswith("GL5"):
                    # 同 GL4 纪律：标签到首个空格为止（"GL5BACK ..." 无空格式标签）
                    _gl5 = _ln[3:].split(" ", 1)[1].strip() if " " in _ln[3:] else ""
            _gl1_s = _gl1 if isinstance(_gl1, str) else ""
            _gl5_s = _gl5 if isinstance(_gl5, str) else ""
            # 用例①：ext 有 gate 段（limit=6）→ 状态行显「最大并发 6」
            _case1 = "最大并发 6" in _gl1_s
            # 用例②（置末·挂起拍）：metrics 挂起时 tick 不落定（hung=0）＝渲染管线被
            # 引擎侧请求阻塞的事实坐实；解耦语义由用例①③直证（渲染链不依赖 metrics 成功）。
            _case2 = (_gl2h == "0")
            # 用例③（H-1）：limit 异形（null/负/非整数）→ 不当 0 误报「未开启」，
            # 无 caps 快照退「闸状态未知」；limit=0（严格数值 0）→ 显「未开启」（网关自 decl）；
            # 恢复有效限值 → 回显真值（退链可逆）。
            _h1_lines = [_gl4.get(k, "") for k in ("NULL", "NEG", "FRAC")]
            _case3 = (all("未开启" not in s and "闸状态未知" in s for s in _h1_lines)
                      and "未开启" in _gl4.get("ZERO", "")
                      and "最大并发 6" in _gl5_s)
            rec("RTN-MONITOR-GATE-LIM: ext.json gate segment drives the limit row (case 1)",
                _case1 and "GATELIM SMOKE DONE" in _glout,
                "line1=%r done=%s (%s)" % (_gl1_s[:80], "GATELIM SMOKE DONE" in _glout,
                                           (_glr.stderr or _glout or "").strip()[-120:]))
            rec("RTN-MONITOR-GATE-LIM: /metrics hang leaves the tick unsettled (case 2)",
                _case2,
                "hung=%s" % (_gl2h,))
            rec("RTN-MONITOR-GATE-LIM H-1: malformed gate.limit never misreads as 未开启 "
                "(null/negative/fractional -> fallback chain; strict 0 -> 未开启)",
                _case3,
                "h1=%r zero=%r back=%r" % ([s[:40] for s in _h1_lines],
                                           _gl4.get("ZERO", "")[:40], _gl5_s[:40]))
        finally:
            try:
                os.unlink(_glp)
            except OSError:
                pass
    else:
        rec("RTN-MONITOR-GATE-LIM decoupling smoke skipped (node not installed)", True)

    # ---- 7d. OPS-1206-MONFE S-7: cadence / freshness / one-shot capabilities /
    # gate session diff curve. Static locks first (no node needed), behaviour
    # via one extra harness in three modes (full / caps404 / capsdisabled).
    rec("cadence constants and visibility gate present, old single-cadence gone",
        js is not None
        and b"const TICK_EXT_MS = 1000;" in js[0]
        and b"const TICK_ENGINE_MS = 2500;" in js[0]
        and b"const TICK_HIDDEN_MS = 10000;" in js[0]
        and b"document.visibilityState" in js[0]
        and b'"visibilitychange"' in js[0]
        # S-1 施工纪律：旧 TICK_MS 单节拍行不保留（分频后 /metrics 不再每秒拉）
        and b"setTimeout(tick, TICK_MS)" not in js[0])

    _CAD_MODES = ("full", "caps404", "capsdisabled")
    if _node:
        _CADENCE_SMOKE = r"""
"use strict";
const fs = require("fs");
const src = fs.readFileSync(process.argv[2], "utf-8");
const mode = process.argv[3] || "full";
const els = {};
function registerIds(id) { els[id] = makeEl(id); return els[id]; }
function makeEl(id) {
  const _s = new Set();
  const el = {
    id, hidden: false, _html: "", textContent: "", className: "",
    dataset: {}, children: [], style: {}, _removed: false,
    classList: {
      toggle(c, force) {
        if (force === true) _s.add(c);
        else if (force === false) _s.delete(c);
        else if (_s.has(c)) _s.delete(c); else _s.add(c);
      },
      add(c) { _s.add(c); }, remove(c) { _s.delete(c); },
      contains(c) { return _s.has(c); },
    },
    set innerHTML(v) { this._html = String(v); },
    get innerHTML() { return this._html; },
    querySelector(sel) { return makeEl(id + sel); },
    querySelectorAll(sel) { return [makeEl(id + sel + "0"), makeEl(id + sel + "1")]; },
    setAttribute() {}, getAttribute() { return null; },
    insertAdjacentHTML(pos, html) {
      this._html += html;
      const re = /id="([^"]+)"/g; let m;
      const sec = /data-mx-section="([^"]+)"/.exec(html);
      let firstId = true;
      while ((m = re.exec(html))) {
        if (!document.getElementById(m[1])) registerIds(m[1]);
        // 真实 DOM 里网格容器的 children 只含外层卡片（-v/-s/-sp 是孙节点）；
        // 桩照此只把首个 id（外层卡）登记进 children，避免 pruneSection 误伤子节点。
        if (sec && firstId) {
          firstId = false;
          const child = document.getElementById(m[1]);
          if (child && !this.children.includes(child)) {
            child.dataset = child.dataset || {};
            child.dataset.mxSection = sec[1];
            child.remove = () => {
              child._removed = true;
              const i = this.children.indexOf(child);
              if (i >= 0) this.children.splice(i, 1);
            };
            this.children.push(child);
          }
        }
      }
    },
    remove() { this._removed = true; },
  };
  return el;
}
const IDS = ["api-key", "apikey-note", "apikey-row", "apikey-row-inner",
  "cc-bars", "cc-card", "cc-facts", "cc-mem-bar", "cc-mem-text", "cc-note",
  "cc-slots-bar", "cc-slots-text", "cc-sum", "ctx-fill", "ctx-pct", "ctx-sub",
  "metrics", "mx-status", "ram-bar", "ram-progress", "ram-text", "req-all", "req-more", "req-rej",
  "req-body", "req-totals", "req-wrap", "slots-bar", "slots-text",
  "state-badges", "state-bar", "state-detail", "state-gate",
  "state-label", "state-progress",
  "temp-bar", "temp-text", "theme-btn", "theme-icon"];
for (const id of IDS) els[id] = makeEl(id);

global.__visHandler = null;
global.document = {
  readyState: "complete",
  visibilityState: "visible",           // S-7 桩缺省＝可见态（既有断言不被门控误伤）
  getElementById: (id) => (els[id] && !els[id]._removed) ? els[id] : null,
  querySelector: () => null,
  querySelectorAll: () => [],
  addEventListener: (type, fn) => { if (type === "visibilitychange") global.__visHandler = fn; },
  documentElement: { dataset: {}, setAttribute() {}, getAttribute() { return null; } },
  matchMedia: () => ({ matches: false, addEventListener: () => {} }),
};
global.localStorage = { _m: {}, getItem(k) { return k in this._m ? this._m[k] : null; },
  setItem(k, v) { this._m[k] = String(v); }, removeItem(k) { delete this._m[k]; } };
global.window = global;
global.matchMedia = () => ({ matches: false, addEventListener: () => {} });
global.AbortController = class { constructor() { this.signal = {}; } abort() {} };

// 分频门控靠 Date.now：只有主循环挂拍（1000/10000ms）推进虚拟时钟；
// fetch 的 2500/3500ms 超时桩不推进、不驱动。
let vnow = Date.now();
Date.now = () => vnow;
const realSetTimeout = setTimeout;
global.__tick = null;
global.__lastArmMs = -1;
global.setTimeout = (fn, ms) => {
  if (ms === 1000 || ms === 10000) { vnow += ms; global.__lastArmMs = ms; global.__tick = fn; }
  return 0;
};
global.clearTimeout = () => {};

const calls = { ext: 0, metrics: 0, slots: 0, caps: 0 };
global.__gate = undefined;
global.fetch = async (url, opts) => {
  url = String(url);
  if (url.includes("/v1/capabilities")) {
    calls.caps += 1;
    if (mode === "caps404") return { ok: false, status: 404, json: async () => null };
    return { ok: true, status: 200, json: async () => ({
      ok: true, object: "gateway.capabilities",
      gateway: { kind: "llm-ledger-proxy", version: "rev-test" },
      capacity: { admission_gate: { enabled: mode !== "capsdisabled", max_concurrency: mode === "capsdisabled" ? null : 7 } },
    }) };
  }
  if (url.includes("/slots")) { calls.slots += 1; return { ok: false, status: 404, json: async () => null }; }
  if (url.includes("/metrics")) {
    calls.metrics += 1;
    return { ok: true, status: 200, json: async () => ({
      engine: { state: "idle", expert_slots: 2, expert_cache_mib: 512, max_context: 131072 },
      live: { state: "idle", prompt_tokens: 0, max_context: 131072 },
      hardware: {}, hardware_static: {}, history: {}, requests: [], requests_kept: 0,
      totals: {}, conversation_cache: { enabled: false } }) };
  }
  calls.ext += 1;
  const ext = {
    ok: true, ts: vnow / 1000, gpus: [], pcie_txrx_supported: false,
    ram: { used: 8e9, total: 32e9 }, swap: { used: 0, total: 0 },
    disks: [], net: [],
  };
  if (global.__gate !== undefined) {
    ext.gate = global.__gate;
    ext.gate_at = vnow / 1000 - 3;      // fixture：推送于 3s 前 → 「闸 3s」
  }
  return { ok: true, status: 200, json: async () => ext };
};

const curveText = () => {
  const v = els["card-gate-curve-v"], s = els["card-gate-curve-s"];
  return (v ? v.innerHTML : "") + "|" + (s ? s.textContent : "");
};
const statusLine = () => (els["mx-status"] && els["mx-status"].textContent) || "";
const gateLine = () => (els["state-gate"] && els["state-gate"].textContent) || "";
const drive = async () => { await global.__tick(); };

try {
  (0, eval)(src);                  // tick #1 立即开跑（readyState=complete）
  process.on("uncaughtException", (e) => { console.error("CADENCE SMOKE FAIL (async):", (e && e.stack) || e); process.exit(1); });
  process.on("unhandledRejection", (e) => { console.error("CADENCE SMOKE FAIL (rejection):", (e && e.stack) || e); process.exit(1); });
  const settle = () => new Promise((res) => realSetTimeout(res, 80));
  (async () => {
    await settle();                                   // tick #1 完成
    console.log("CAD GATE0 %s", JSON.stringify(gateLine()));   // gate 缺席期闸文案（S-3 两文案判点）
    for (let i = 0; i < 7; i++) await drive();        // 再驱动 7 拍（共 8 拍可见）
    console.log("CAD ENGINE ext=%d met=%d slots=%d caps=%d", calls.ext, calls.metrics, calls.slots, calls.caps);

    // S-1 行为锁：hidden 拍零 fetch；回可见经 visibilitychange 即时缩回 1s 节拍
    const before = calls.ext + calls.metrics + calls.slots;
    document.visibilityState = "hidden";
    await drive();                                    // 空拍：不发任何 fetch
    const hiddenDelta = (calls.ext + calls.metrics + calls.slots) - before;
    const hiddenArm = global.__lastArmMs;
    document.visibilityState = "visible";
    if (global.__visHandler) global.__visHandler();   // 事件即时重置节奏
    const visArm = global.__lastArmMs;
    await drive();                                    // 恢复拍
    const visDelta = (calls.ext + calls.metrics + calls.slots) - before - hiddenDelta;
    console.log("CAD VIS handler=%d hiddenDelta=%d hiddenArm=%d visArm=%d visDelta=%d",
      global.__visHandler ? 1 : 0, hiddenDelta, hiddenArm, visArm, visDelta);

    // S-5 差分曲线：beat_total 3 → 7（+4）→ 缺席一拍（冻结）→ 10（+3）→ 回落 2（重建）
    global.__gate = { inflight: 1, queued: 2, limit: 7, waited_total: 1500, beat_total: 3 };
    await drive();
    global.__gate = { inflight: 1, queued: 1, limit: 7, waited_total: 2500, beat_total: 7 };
    await drive();
    console.log("CAD CURVE1 %s", JSON.stringify(curveText()));
    global.__gate = undefined;
    await drive();                                    // gate 缺席拍：冻结不差分
    console.log("CAD CURVE2 %s", JSON.stringify(curveText()));
    global.__gate = { inflight: 1, queued: 1, limit: 7, waited_total: 3500, beat_total: 10 };
    await drive();                                    // Y-2：缺席拍后跳升，冻结实现才给 7
    console.log("CAD CURVE3 %s", JSON.stringify(curveText()));
    global.__gate = { inflight: 0, queued: 0, limit: 7, waited_total: 200, beat_total: 2 };
    await drive();                                    // 进程重启样回落：缓冲清零重建
    console.log("CAD CURVE4 %s", JSON.stringify(curveText()));
    console.log("CAD STATUS %s", JSON.stringify(statusLine()));
    console.log("CAD GATELINE %s", JSON.stringify(gateLine()));
    console.log("CADENCE SMOKE DONE");
    process.exit(0);
  })().catch((e) => { console.error("CADENCE SMOKE FAIL:", (e && e.stack) || e); process.exit(1); });
} catch (e) {
  console.error("CADENCE SMOKE FAIL:", (e && e.stack) || e);
  process.exit(1);
}
"""
        _cadOut = {}
        for _mode in _CAD_MODES:
            with _tf.NamedTemporaryFile("w", suffix=".js", delete=False, encoding="utf-8") as _t:
                _t.write(_CADENCE_SMOKE)
                _cp = _t.name
            try:
                _cr = _sp.run([_node, _cp, os.path.join(HERE, "monitor", "monitor.js"), _mode],
                              capture_output=True, text=True, timeout=30)
                _cadOut[_mode] = _cr.stdout or ""
                if _cr.returncode != 0 or "CADENCE SMOKE DONE" not in (_cr.stdout or ""):
                    _cadOut[_mode] += "\nSTDERR:" + (_cr.stderr or "")[-400:]
            finally:
                try:
                    os.unlink(_cp)
                except OSError:
                    pass

        def _cadline(out, tag):
            for ln in out.splitlines():
                if ln.startswith(tag):
                    return ln[len(tag):].strip()
            return ""

        def _cadjson(out, tag):
            raw = _cadline(out, tag)
            try:
                return json.loads(raw)
            except Exception:
                return raw

        _full = _cadOut.get("full", "")
        _m404 = _cadOut.get("caps404", "")
        _moff = _cadOut.get("capsdisabled", "")

        # 断言 1：cadence-visibilitychange gated
        _vis = _cadline(_full, "CAD VIS")
        import re as _re2
        _vm = dict(_re2.findall(r"(\w+)=(-?\d+)", _vis))
        rec("cadence-visibilitychange gated",
            _vm.get("handler") == "1" and _vm.get("hiddenDelta") == "0"
            and _vm.get("hiddenArm") == "10000" and _vm.get("visArm") == "1000"
            and int(_vm.get("visDelta", "0")) > 0,
            _vis or _full[-160:])

        # 断言 2：cadence-engine sources downshifted（静态锁见上一条 rec；此处行为锁）
        _eng = _cadline(_full, "CAD ENGINE")
        _em = dict(_re2.findall(r"(\w+)=(\d+)", _eng))
        _extN, _metN = int(_em.get("ext", "0")), int(_em.get("met", "0"))
        rec("cadence-engine sources downshifted",
            _extN >= 8 and _metN >= 1 and _metN * 2 <= _extN
            and int(_em.get("slots", "0")) == _metN,
            _eng or _full[-160:])

        # 断言 3：freshness: status line carries source ages
        _st = _cadjson(_full, "CAD STATUS")
        _stS = _st if isinstance(_st, str) else json.dumps(_st, ensure_ascii=False)
        rec("freshness: status line carries source ages",
            "硬件 " in _stS and "s ·" in _stS and "闸 " in _stS,
            "line=%r" % (_stS[:160],))

        # 断言 4：gateway version from one-shot capabilities
        _engF = dict(_re2.findall(r"(\w+)=(\d+)", _eng))
        _st404 = _cadjson(_m404, "CAD STATUS")
        _st404S = _st404 if isinstance(_st404, str) else json.dumps(_st404, ensure_ascii=False)
        rec("gateway version from one-shot capabilities",
            "反代 rev-test" in _stS and _engF.get("caps") == "1"
            and "反代" not in _st404S,
            "caps=%s full=%r 404=%r" % (_engF.get("caps"), _stS[:100], _st404S[:100]))

        # 断言 5：gate diff curve 卡已撤销（2026-12-07 人类裁定·未经界面裁定的新增面）
        # 反转反锁：card-gate-curve 不得渲染（probe 读数恒空）；在岗页缓存残留由 prune 清除。
        # RTN-MONITOR-GATE-LIM-20261221：闸文案随「自有配置永不可失读」裁定改写——
        # gate 段缺席期（tick#1，gate=undefined）的 state-gate 行，限值兜底次序改为：
        #   ① gate 段在 → 显 gate.limit（full/caps404 的 tick#1 gate 缺席，故不走此支）；
        #   ② caps 快照可用 → full 报 enabled=true/max=7 → 显真值「7」（自有配置永不可失读：
        #      caps 有数就显数，绝不退「观测过期」）；capsdisabled 报 enabled=false → 显「未开启」；
        #   ③ gate 与 caps 皆不可得（caps404＝快照 null）→ 显「闸状态未知」（旧「观测过期」已废，
        #      网关自己的闸态不该自称「观测过期/不知道」）。
        # 判点反转：full 显真值「7」＋全文零「观测过期」；caps404 显「闸状态未知」；capsdisabled 显「未开启」。
        _c1, _c2, _c3, _c4 = (_cadjson(_full, "CAD CURVE%d " % i) for i in (1, 2, 3, 4))
        _cS = [x if isinstance(x, str) else json.dumps(x, ensure_ascii=False) for x in (_c1, _c2, _c3, _c4)]
        _g0f = _cadjson(_full, "CAD GATE0")
        _g0fS = _g0f if isinstance(_g0f, str) else json.dumps(_g0f, ensure_ascii=False)
        _g04 = _cadjson(_m404, "CAD GATE0")
        _g04S = _g04 if isinstance(_g04, str) else json.dumps(_g04, ensure_ascii=False)
        _g0o = _cadjson(_moff, "CAD GATE0")
        _g0oS = _g0o if isinstance(_g0o, str) else json.dumps(_g0o, ensure_ascii=False)
        rec("gate diff curve card removed (human ruling 2026-12-07)",
            all(s.strip() in ("", "|") for s in _cS)          # 卡不渲染：probe 恒空
            and all("自本页打开" not in s for s in _cS)
            and "card-gate-curve" not in (js[0].decode("utf-8", "replace") if js else "")
            and "最大并发 7" in _g0fS            # full：caps 快照报闸开启 max=7 → tick#1 显真值
            and "闸状态未知" in _g04S            # caps404：gate 与 caps 皆无 → 诚实未知
            and "未开启" in _g0oS                # capsdisabled：caps 报 enabled=false
            and "观测过期" not in _g0fS and "观测过期" not in _g04S and "观测过期" not in _g0oS,
            "c=%r g0=%r/%r/%r" % (_cS, _g0fS[:60], _g04S[:60], _g0oS[:60]))

        rec("cadence smoke harness ran all three modes (full/caps404/capsdisabled)",
            all("CADENCE SMOKE DONE" in _cadOut.get(_mo, "") for _mo in _CAD_MODES),
            "" if all("CADENCE SMOKE DONE" in _cadOut.get(_mo, "") for _mo in _CAD_MODES)
            else _cadOut.get("full", "")[-200:])
    else:
        rec("cadence-visibilitychange gated", False, "node not installed — cadence asserts need node")
        rec("cadence-engine sources downshifted", False, "node not installed")
        rec("freshness: status line carries source ages", False, "node not installed")
        rec("gateway version from one-shot capabilities", False, "node not installed")
        rec("gate diff curve (session scope)", False, "node not installed")
        rec("cadence smoke harness ran all three modes (full/caps404/capsdisabled)", False, "node not installed")

    # ---- 7e. OPS-1206-GPUSPLIT node 行为锁：显卡卡主数据行右列（-pv）承载显存值；
    # 缺数降级右列 \u2013（en-dash）。桩 fixture 沿规格口径 mem_used_mib:100/
    # mem_total_mib:24576（→ 0.1 / 24 GB），util:5、mode MCDM（左列零动辅证）。
    if _node:
        _GPUSPLIT_SMOKE = r"""
"use strict";
const fs = require("fs");
const src = fs.readFileSync(process.argv[2], "utf-8");
const els = {};
function registerIds(id) { els[id] = makeEl(id); return els[id]; }
function makeEl(id) {
  const _s = new Set();
  const el = {
    id, hidden: false, _html: "", textContent: "", className: "",
    dataset: {}, children: [], style: {}, _removed: false,
    classList: {
      toggle(c, force) {
        if (force === true) _s.add(c);
        else if (force === false) _s.delete(c);
        else if (_s.has(c)) _s.delete(c); else _s.add(c);
      },
      add(c) { _s.add(c); }, remove(c) { _s.delete(c); },
      contains(c) { return _s.has(c); },
    },
    set innerHTML(v) { this._html = String(v); },
    get innerHTML() { return this._html; },
    querySelector(sel) { return makeEl(id + sel); },
    querySelectorAll(sel) { return [makeEl(id + sel + "0"), makeEl(id + sel + "1")]; },
    setAttribute() {}, getAttribute() { return null; },
    insertAdjacentHTML(pos, html) {
      this._html += html;
      const re = /id="([^"]+)"/g; let m;
      while ((m = re.exec(html))) if (!document.getElementById(m[1])) registerIds(m[1]);
    },
    remove() { this._removed = true; },
  };
  return el;
}
const IDS = ["api-key", "apikey-note", "apikey-row", "apikey-row-inner",
  "cc-bars", "cc-card", "cc-facts", "cc-mem-bar", "cc-mem-text", "cc-note",
  "cc-slots-bar", "cc-slots-text", "cc-sum", "ctx-fill", "ctx-pct", "ctx-sub",
  "metrics", "mx-status", "ram-bar", "ram-progress", "ram-text", "req-all", "req-more", "req-rej",
  "req-body", "req-totals", "req-wrap", "slots-bar", "slots-text",
  "state-badges", "state-bar", "state-detail", "state-gate",
  "state-label", "state-progress",
  "temp-bar", "temp-text", "theme-btn", "theme-icon"];
for (const id of IDS) els[id] = makeEl(id);
global.document = {
  readyState: "complete",
  visibilityState: "visible",
  getElementById: (id) => (els[id] && !els[id]._removed) ? els[id] : null,
  querySelector: () => null,
  querySelectorAll: () => [],
  addEventListener: () => {},
  documentElement: { dataset: {}, setAttribute() {}, getAttribute() { return null; } },
  matchMedia: () => ({ matches: false, addEventListener: () => {} }),
};
global.localStorage = { _m: {}, getItem(k) { return k in this._m ? this._m[k] : null; },
  setItem(k, v) { this._m[k] = String(v); }, removeItem(k) { delete this._m[k]; } };
global.window = global;
global.matchMedia = () => ({ matches: false, addEventListener: () => {} });
global.AbortController = class { constructor() { this.signal = {}; } abort() {} };
let vnow = Date.now();
Date.now = () => vnow;
const realSetTimeout = setTimeout;
global.__tick = null;
global.setTimeout = (fn) => { vnow += 2600; global.__tick = fn; return 0; };
global.clearTimeout = () => {};
global.__memdrop = false;
global.fetch = async (url) => {
  if (String(url).includes("/metrics")) {
    return { ok: true, status: 200, json: async () => ({
      engine: { state: "idle", expert_slots: 2, expert_cache_mib: 512, max_context: 131072 },
      live: { state: "idle", prompt_tokens: 0, max_context: 131072 },
      hardware: {}, hardware_static: {}, history: {}, requests: [], requests_kept: 0,
      totals: {}, conversation_cache: { enabled: false } }) };
  }
  const gpu = { uuid: "GPU-gpusplit", index: 0, name: "Split Smoke GPU", mode: "MCDM",
    mem_total_mib: 24576, util: 5, temp: 40, power: 30, power_limit: 300, sm_clock: 1200,
    mem_util: 5, enc_util: 0, dec_util: 0, pcie_gen: 5, pcie_width: 8,
    pcie_gen_max: 5, pcie_width_max: 16, pcie_rx_mb: 10, pcie_tx_mb: 1 };
  if (!global.__memdrop) gpu.mem_used_mib = 100;
  return { ok: true, status: 200, json: async () => ({
    ok: true, ts: vnow / 1000, gpus: [gpu], pcie_txrx_supported: false,
    ram: { used: 8e9, total: 32e9 }, swap: { used: 0, total: 0 }, disks: [], net: [] }) };
};
const gpuBase = () => Object.keys(els).filter((k) => /^gpu-[0-9a-z]+$/.test(k) && els[k + "-pv"])[0] || null;
const gpuOut = () => {
  const b = gpuBase();
  if (!b) return null;
  // 三更（用户裁定 2026-12-06 20:1x）：徽章回 -v 内联；-s ＝纯通栏明细（setSub＝textContent）；
  // -ps 槽对显卡卡不存在（二更结论保持）
  const slot = (suf) => els[b + suf] ? (suf === "-s" ? els[b + suf].textContent : els[b + suf].innerHTML) : null;
  return { pv: slot("-pv"), ps: els[b + "-ps"] ? "PRESENT" : null, v: slot("-v"), s: slot("-s") };
};
try {
  (0, eval)(src);
  process.on("uncaughtException", (e) => { console.error("GPUROW SMOKE FAIL (async):", (e && e.stack) || e); process.exit(1); });
  process.on("unhandledRejection", (e) => { console.error("GPUROW SMOKE FAIL (rejection):", (e && e.stack) || e); process.exit(1); });
  const settle = () => new Promise((res) => realSetTimeout(res, 80));
  (async () => {
    await settle();                                     // tick #1（ext 带全量显存数据）
    for (let i = 0; i < 4 && !gpuBase(); i++) {         // 确保显卡卡已渲染
      if (global.__tick) await global.__tick();
      await settle();
    }
    console.log("GPUROW1 " + JSON.stringify(gpuOut()));
    global.__memdrop = true;                            // 缺数拍：mem_used_mib 缺席
    if (global.__tick) await global.__tick();
    await settle();
    console.log("GPUROW2 " + JSON.stringify(gpuOut()));
    console.log("GPUROW SMOKE DONE");
    process.exit(0);
  })().catch((e) => { console.error("GPUROW SMOKE FAIL:", (e && e.stack) || e); process.exit(1); });
} catch (e) {
  console.error("GPUROW SMOKE FAIL:", (e && e.stack) || e);
  process.exit(1);
}
"""
        with _tf.NamedTemporaryFile("w", suffix=".js", delete=False, encoding="utf-8") as _t:
            _t.write(_GPUSPLIT_SMOKE)
            _rp = _t.name
        try:
            _rr = _sp.run([_node, _rp, os.path.join(HERE, "monitor", "monitor.js")],
                          capture_output=True, text=True, timeout=30)
            _rout = _rr.stdout or ""

            def _grow(tag):
                for _ln in _rout.splitlines():
                    if _ln.startswith(tag + " "):
                        try:
                            return json.loads(_ln[len(tag) + 1:])
                        except Exception:
                            return None
                return None

            _row1, _row2 = _grow("GPUROW1"), _grow("GPUROW2")
            _pv1 = (_row1 or {}).get("pv") or ""
            _v1 = (_row1 or {}).get("v") or ""
            _ps1 = (_row1 or {}).get("ps")  # None＝槽不存在（通栏结构）；不得 or "" 吞掉
            _s1 = (_row1 or {}).get("s") or ""
            # INTK-0075 沿例同步（三更·用户裁定 2026-12-06 20:1x）：徽章回大字行内联原位（-v 含
            # MCDM），小字通栏纯明细无徽章（-s 不含 MCDM），-ps 槽不存在保持。
            rec("gpu card mem value rides main row (right-aligned)",
                _rr.returncode == 0 and "0.1" in _pv1 and "/ 24 GB" in _pv1
                and "5" in _v1 and "MCDM" in _v1
                and "\u663e\u5b58\u5229\u7528\u7387" in _s1 and "MCDM" not in _s1 and "/ 24 GB" not in _s1
                and _ps1 is None,  # -ps 槽不存在＝通栏明细不分列（骨架不产出该元素）
                "pv=%r v=%r ps=%r s=%r (%s)" % (_pv1[:70], _v1[:70], _ps1, _s1[:70],
                                          (_rr.stderr or _rout or "").strip()[-120:]))
            _pv2 = (_row2 or {}).get("pv")
            _v2 = (_row2 or {}).get("v") or ""
            rec("gpu pv falls back to en-dash when mem data missing",
                _pv2 == "\u2013" and "5" in _v2,
                "pv=%r v=%r" % (_pv2, _v2[:70]))
        finally:
            try:
                os.unlink(_rp)
            except OSError:
                pass
    else:
        rec("gpu card mem value rides main row (right-aligned)", False, "node not installed")
        rec("gpu pv falls back to en-dash when mem data missing", False, "node not installed")

    # ---- 7f. rev-FRAMENAN（TK-UNIGW-FRAMENAN-20261215-1）：主数值位取值序＋fmt 卫臂随码钉 ----
    # 静态锁：①fmt 卫臂（布尔直 en-dash＋有限数值判定＝字面 NaN 格式化器层封顶）
    # ②两腿共用取值序＝rev-PLUGSEM 后由「两处同码」收敛为「单点函数
    # pluginMainValue」（判词3 禁语义分叉的更强形态）＝numPair 序行恰一枚、
    # 调用点恰三枚（def 一行＋两腿各一行）
    # ③旧链「typeof first ... [fmt(first), ""]」非数值强显腿零残留。
    rec("rev-FRAMENAN fmt guard arm locks non-numeric to en-dash",
        js is not None and b'typeof n === "boolean"' in js[0]
        and b"Number.isFinite(x)" in js[0],
        "guard=%s" % (js is not None and b'typeof n === "boolean"' in js[0]))
    _order_line = (b"const numPair = scalars.find(([, val]) => "
                   b'typeof val === "number" && Number.isFinite(val));')
    _old_chain = b'typeof first === "number" ? rateParts(first)'
    _call_site = b"pluginMainValue("
    rec("rev-FRAMENAN value-order locked in both legs, old strong-display gone (no fork)",
        js is not None and js[0].count(_order_line) == 1
        and js[0].count(_call_site) == 3
        and _old_chain not in js[0],
        "legs=%s calls=%s old=%s" % (js[0].count(_order_line) if js else -1,
                                     js[0].count(_call_site) if js else -1,
                                     _old_chain in (js[0] if js else b"")))
    # node 行为钉：fetch-frame 三臂（数值标量优先→数值数组降级计数→en-dash）
    # ＋元数据腿同序（布尔/字符串卡不再出「1」）＋fail-soft 保持＋DOM grep NaN=0。
    # 桩 section/face 名零域字面（frame-a…meta-x／face-a…face-d≠"facade"）。
    if _node:
        _FRAMENAN_SMOKE = r"""
"use strict";
const fs = require("fs");
const src = fs.readFileSync(process.argv[2], "utf-8");
const els = {};
function registerIds(id) { els[id] = makeEl(id); return els[id]; }
function makeEl(id) {
  const _s = new Set();
  const el = {
    id, hidden: false, _html: "", textContent: "", className: "",
    dataset: {}, children: [], style: {}, _removed: false,
    classList: {
      toggle(c, force) {
        if (force === true) _s.add(c);
        else if (force === false) _s.delete(c);
        else if (_s.has(c)) _s.delete(c); else _s.add(c);
      },
      add(c) { _s.add(c); }, remove(c) { _s.delete(c); },
      contains(c) { return _s.has(c); },
    },
    set innerHTML(v) { this._html = String(v); },
    get innerHTML() { return this._html; },
    querySelector(sel) { return makeEl(id + sel); },
    querySelectorAll(sel) { return [makeEl(id + sel + "0"), makeEl(id + sel + "1")]; },
    setAttribute() {}, getAttribute() { return null; },
    insertAdjacentHTML(pos, html) {
      this._html += html;
      const re = /id="([^"]+)"/g; let m;
      while ((m = re.exec(html))) if (!document.getElementById(m[1])) registerIds(m[1]);
    },
    remove() { this._removed = true; },
  };
  return el;
}
const IDS = ["api-key", "apikey-note", "apikey-row", "apikey-row-inner",
  "cc-bars", "cc-card", "cc-facts", "cc-mem-bar", "cc-mem-text", "cc-note",
  "cc-slots-bar", "cc-slots-text", "cc-sum", "ctx-fill", "ctx-pct", "ctx-sub",
  "metrics", "mx-status", "ram-bar", "ram-progress", "ram-text", "req-all", "req-more", "req-rej",
  "req-body", "req-totals", "req-wrap", "slots-bar", "slots-text",
  "state-badges", "state-bar", "state-detail", "state-gate",
  "state-label", "state-progress",
  "temp-bar", "temp-text", "theme-btn", "theme-icon"];
for (const id of IDS) els[id] = makeEl(id);
global.document = {
  readyState: "complete",
  visibilityState: "visible",
  getElementById: (id) => (els[id] && !els[id]._removed) ? els[id] : null,
  querySelector: () => null,
  querySelectorAll: () => [],
  addEventListener: () => {},
  documentElement: { dataset: {}, setAttribute() {}, getAttribute() { return null; } },
  matchMedia: () => ({ matches: false, addEventListener: () => {} }),
};
global.localStorage = { _m: {}, getItem(k) { return k in this._m ? this._m[k] : null; },
  setItem(k, v) { this._m[k] = String(v); }, removeItem(k) { delete this._m[k]; } };
global.window = global;
global.matchMedia = () => ({ matches: false, addEventListener: () => {} });
global.AbortController = class { constructor() { this.signal = {}; } abort() {} };
let vnow = Date.now();
Date.now = () => vnow;
const realSetTimeout = setTimeout;
global.__tick = null;
global.setTimeout = (fn) => { vnow += 2600; global.__tick = fn; return 0; };
global.clearTimeout = () => {};
const SECTIONS = [
  { section_id: "frame-a", plugin_id: "plg", render_hint: "fetch-frame", source_face: "/face-a" },
  { section_id: "frame-b", plugin_id: "plg", render_hint: "fetch-frame", source_face: "/face-b" },
  { section_id: "frame-c", plugin_id: "plg", render_hint: "fetch-frame", source_face: "/face-c" },
  { section_id: "frame-d", plugin_id: "plg", render_hint: "fetch-frame", source_face: "/face-d" },
  { section_id: "meta-x", plugin_id: "plg", render_hint: "metric-card", flag: true, txt: "hello" },
];
global.fetch = async (url) => {
  const u = String(url);
  if (u === "/face-a") return { ok: true, status: 200, json: async () => ({
    ports: [{ p: 1 }, { p: 2 }, { p: 3 }], in_flight: { x: 2 },
    role: "local-split", active: true, server_time: "2026-12-15T05:00:00Z" }) };
  if (u === "/face-b") return { ok: true, status: 200, json: async () => ({
    ok: true, queue: 42, role: "local-split", series: [1, 2] }) };
  if (u === "/face-c") return { ok: true, status: 200, json: async () => ({
    role: "x", ports: [1, 2, 3] }) };
  if (u === "/face-d") throw new Error("source down");
  if (u.includes("/metrics")) {
    return { ok: true, status: 200, json: async () => ({
      engine: { state: "idle", expert_slots: 2, expert_cache_mib: 512, max_context: 131072 },
      live: { state: "idle", prompt_tokens: 0, max_context: 131072 },
      hardware: {}, hardware_static: {}, history: {}, requests: [], requests_kept: 0,
      totals: {}, conversation_cache: { enabled: false } }) };
  }
  if (u.includes("/ext.json")) {
    return { ok: true, status: 200, json: async () => ({
      ok: true, ts: vnow / 1000, gpus: [], ram: { used: 8e9, total: 32e9 },
      swap: { used: 0, total: 0 }, disks: [], net: [], plugin_sections: SECTIONS }) };
  }
  return { ok: true, status: 200, json: async () => ({}) };
};
const plugOut = () => {
  const out = {};
  for (const id of Object.keys(els)) {
    if (!/^plug-[0-9a-z]+$/.test(id)) continue;
    out[id] = { v: els[id + "-v"] ? els[id + "-v"].innerHTML : null,
                s: els[id + "-s"] ? els[id + "-s"].innerHTML : null };
  }
  return out;
};
const nanHits = () => Object.keys(els).filter((id) =>
  id.startsWith("plug-") && (id.endsWith("-v") || id.endsWith("-s"))
  && (els[id].innerHTML || "").includes("NaN"));
try {
  const fm = /const fmt = \(n, d = 0\) => \{[\s\S]*?\n  \};/.exec(src);
  if (!fm) { console.error("FMTARMS EXTRACT FAIL"); process.exit(1); }
  const fmtBody = fm[0].replace("const fmt = ", "").replace(/;$/, "");
  const fmtFn = eval("(" + fmtBody + ")");
  console.log("FMTARMS " + JSON.stringify({
    s: fmtFn("local-split"), b: fmtFn(true), n: fmtFn(null),
    u: fmtFn(undefined), nan: fmtFn(NaN), pos: fmtFn(1234.5) }));
  (0, eval)(src);
  process.on("uncaughtException", (e) => { console.error("FRAMENAN SMOKE FAIL (async):", (e && e.stack) || e); process.exit(1); });
  process.on("unhandledRejection", (e) => { console.error("FRAMENAN SMOKE FAIL (rejection):", (e && e.stack) || e); process.exit(1); });
  const settle = () => new Promise((res) => realSetTimeout(res, 80));
  (async () => {
    await settle();
    for (let i = 0; i < 4 && Object.keys(plugOut()).length < 5; i++) {
      if (global.__tick) await global.__tick();
      await settle();
    }
    console.log("PLUGS " + JSON.stringify(plugOut()));
    console.log("NANHITS " + JSON.stringify(nanHits()));
    console.log("FRAMENAN SMOKE DONE");
    process.exit(0);
  })().catch((e) => { console.error("FRAMENAN SMOKE FAIL:", (e && e.stack) || e); process.exit(1); });
} catch (e) {
  console.error("FRAMENAN SMOKE FAIL:", (e && e.stack) || e);
  process.exit(1);
}
"""
        with _tf.NamedTemporaryFile("w", suffix=".js", delete=False, encoding="utf-8") as _t:
            _t.write(_FRAMENAN_SMOKE)
            _fp = _t.name
        try:
            _fr = _sp.run([_node, _fp, os.path.join(HERE, "monitor", "monitor.js")],
                          capture_output=True, text=True, timeout=30)
            _fout = _fr.stdout or ""

            def _fget(tag):
                for _ln in _fout.splitlines():
                    if _ln.startswith(tag + " "):
                        try:
                            return json.loads(_ln[len(tag) + 1:])
                        except Exception:
                            return None
                return None

            def _fn36(n):
                digs = "0123456789abcdefghijklmnopqrstuvwxyz"
                if n == 0:
                    return "0"
                out = ""
                while n:
                    n, r = divmod(n, 36)
                    out = digs[r] + out
                return out

            def _fdomid(prefix, sid):
                h = 0
                for ch in sid:
                    h = (h * 31 + ord(ch)) & 0xFFFFFFFF
                return prefix + "-" + _fn36(h)

            _plugs = _fget("PLUGS") or {}
            _arms = _fget("FMTARMS") or {}
            _nanhits = _fget("NANHITS")
            _EN = "\u2013"

            def _pv(sid, suf="v"):
                return (_plugs.get(_fdomid("plug", sid)) or {}).get(suf) or ""

            rec("rev-FRAMENAN G-N2 fmt guard five arms -> en-dash (string/bool/null/undef/NaN)",
                _fr.returncode == 0
                and _arms.get("s") == _EN and _arms.get("b") == _EN
                and _arms.get("n") == _EN and _arms.get("u") == _EN
                and _arms.get("nan") == _EN and _EN != (_arms.get("pos") or _EN),
                "arms=%r (%s)" % (_arms, (_fr.stderr or _fout or "").strip()[-120:]))
            rec("rev-FRAMENAN G-N1 value order: num scalar wins (42) / num array counts (3) / "
                "no-scalar no-array en-dash / metadata bool card no longer shows 1",
                _pv("frame-b").startswith("42") and _pv("frame-c") == "3"
                and _pv("frame-a") == _EN and _pv("meta-x") == _EN,
                "a=%r b=%r c=%r meta=%r" % (_pv("frame-a"), _pv("frame-b"),
                                            _pv("frame-c"), _pv("meta-x")))
            rec("rev-FRAMENAN G-N3 sub scalar lines intact (role/active/server_time rendered as before)",
                "role local-split" in _pv("frame-a", "s")
                and "active true" in _pv("frame-a", "s")
                and "server_time 2026-12-15T05:00:00Z" in _pv("frame-a", "s")
                and "role local-split" in _pv("frame-b", "s"),
                "s_a=%r s_b=%r" % (_pv("frame-a", "s")[:80], _pv("frame-b", "s")[:80]))
            rec("rev-FRAMENAN G-N5 fail-soft kept: down source = one unavailable line, "
                "other cards unaffected",
                "unavailable" in _pv("frame-d", "s") and _pv("frame-b").startswith("42"),
                "d=%r" % _pv("frame-d", "s")[:80])
            rec("rev-FRAMENAN G-N2 DOM grep NaN == 0 across all plug cards",
                _nanhits == [], "hits=%r" % _nanhits)
        finally:
            try:
                os.unlink(_fp)
            except OSError:
                pass
    else:
        rec("rev-FRAMENAN G-N2 fmt guard five arms -> en-dash (string/bool/null/undef/NaN)",
            False, "node not installed")
        rec("rev-FRAMENAN G-N1 value order: num scalar wins (42) / num array counts (3) / "
            "no-scalar no-array en-dash / metadata bool card no longer shows 1",
            False, "node not installed")
        rec("rev-FRAMENAN G-N3 sub scalar lines intact (role/active/server_time rendered as before)",
            False, "node not installed")
        rec("rev-FRAMENAN G-N5 fail-soft kept: down source = one unavailable line, "
            "other cards unaffected", False, "node not installed")
        rec("rev-FRAMENAN G-N2 DOM grep NaN == 0 across all plug cards", False, "node not installed")

    # ---- 7g. rev-PLUGSEM（TK-MON-PLUGSEM-20261222-1）：插件卡「语义误读」直修 ----
    # 病灶＝fetch-frame 通用腿把响应 JSON 的首个有限数值标量无条件当速率渲染
    # （rateParts＝MB/s 语义）：/comfy/ports 的 server_time（Unix 秒级时间戳）
    # →「1755777.27 GB/s」、/comfy/status 的 instances_total（计数）→「3.0 MB/s」。
    # 修法＝声明驱动（甲案）：段可选键 value_key 指名主数值取哪个键、value_unit
    # 指名单位语义；零声明＝现势序逐字不变。本节四格：
    #   ①静态钉＝PLUGIN_META 随滚两枚声明键（与容器 SECTION_META_KEYS 同势）；
    #   ②行为钉＝现势形制（server_time 大整数在前）不再出 GB/s，声明臂按面值出；
    #   ③缺位律＝value_key 指名不存在的键→en-dash（禁降级嗅探首数值）；
    #   ④兼容钉＝零声明卡逐字节仍是旧序（速率/数组计数两臂）。
    # 桩名零域字面（frame-e…frame-h／face-e…face-h）＝键名面值走申报面词汇。
    # rev-PLUGCARD 随修钉（TK-MON-PLUGCARD-20261222-1＝PLUGIN_META 静态钉面值
    # 随滚＝meta 数组滚至 value_key/value_unit 收尾＝三元组声明键 sub_rows/
    # sub_port_byp/sub_port_key 不入 PLUGIN_META＝走容器业务字段透传天然携带
    # ＝渲染腿 sec 可见＝零 META 扩＝与容器 SECTION_META_KEYS 同势零扩同律）。
    rec("rev-PLUGSEM PLUGIN_META rolls value_key/value_unit (kernel meta parity)",
        js is not None and b'"value_key", "value_unit"]' in js[0],
        "meta=%s" % (js is not None and b'"value_key", "value_unit"]' in js[0]))
    if _node:
        _PLUGSEM_SMOKE = r"""
"use strict";
const fs = require("fs");
const src = fs.readFileSync(process.argv[2], "utf-8");
const els = {};
function registerIds(id) { els[id] = makeEl(id); return els[id]; }
function makeEl(id) {
  const _s = new Set();
  const el = {
    id, hidden: false, _html: "", textContent: "", className: "",
    dataset: {}, children: [], style: {}, _removed: false,
    classList: {
      toggle(c, force) {
        if (force === true) _s.add(c);
        else if (force === false) _s.delete(c);
        else if (_s.has(c)) _s.delete(c); else _s.add(c);
      },
      add(c) { _s.add(c); }, remove(c) { _s.delete(c); },
      contains(c) { return _s.has(c); },
    },
    set innerHTML(v) { this._html = String(v); },
    get innerHTML() { return this._html; },
    querySelector(sel) { return makeEl(id + sel); },
    querySelectorAll(sel) { return [makeEl(id + sel + "0"), makeEl(id + sel + "1")]; },
    setAttribute() {}, getAttribute() { return null; },
    insertAdjacentHTML(pos, html) {
      this._html += html;
      const re = /id="([^"]+)"/g; let m;
      while ((m = re.exec(html))) if (!document.getElementById(m[1])) registerIds(m[1]);
    },
    remove() { this._removed = true; },
  };
  return el;
}
const IDS = ["api-key", "apikey-note", "apikey-row", "apikey-row-inner",
  "cc-bars", "cc-card", "cc-facts", "cc-mem-bar", "cc-mem-text", "cc-note",
  "cc-slots-bar", "cc-slots-text", "cc-sum", "ctx-fill", "ctx-pct", "ctx-sub",
  "metrics", "mx-status", "ram-bar", "ram-progress", "ram-text", "req-all", "req-more", "req-rej",
  "req-body", "req-totals", "req-wrap", "slots-bar", "slots-text",
  "state-badges", "state-bar", "state-detail", "state-gate",
  "state-label", "state-progress",
  "temp-bar", "temp-text", "theme-btn", "theme-icon"];
for (const id of IDS) els[id] = makeEl(id);
global.document = {
  readyState: "complete",
  visibilityState: "visible",
  getElementById: (id) => (els[id] && !els[id]._removed) ? els[id] : null,
  querySelector: () => null,
  querySelectorAll: () => [],
  addEventListener: () => {},
  documentElement: { dataset: {}, setAttribute() {}, getAttribute() { return null; } },
  matchMedia: () => ({ matches: false, addEventListener: () => {} }),
};
global.localStorage = { _m: {}, getItem(k) { return k in this._m ? this._m[k] : null; },
  setItem(k, v) { this._m[k] = String(v); }, removeItem(k) { delete this._m[k]; } };
global.window = global;
global.matchMedia = () => ({ matches: false, addEventListener: () => {} });
global.AbortController = class { constructor() { this.signal = {}; } abort() {} };
let vnow = Date.now();
Date.now = () => vnow;
const realSetTimeout = setTimeout;
global.__tick = null;
global.setTimeout = (fn) => { vnow += 2600; global.__tick = fn; return 0; };
global.clearTimeout = () => {};
// 现势形制复刻：/face-e ＝ 混合结构（首数值标量＝Unix 秒级时间戳）；
// /face-f ＝ 聚合标量在前（首数值标量＝计数）；/face-g ＝ 声明键指名不存在的键；
// /face-h ＝ 零声明兼容臂（速率语义数值＋纯数值数组）。
const SECTIONS = [
  { section_id: "frame-e", plugin_id: "plg", render_hint: "fetch-frame", source_face: "/face-e",
    value_key: "routable", value_unit: "none" },
  { section_id: "frame-f", plugin_id: "plg", render_hint: "fetch-frame", source_face: "/face-f",
    value_key: "in_flight_total", value_unit: "count" },
  { section_id: "frame-g", plugin_id: "plg", render_hint: "fetch-frame", source_face: "/face-g",
    value_key: "no_such_key", value_unit: "count" },
  { section_id: "frame-h", plugin_id: "plg", render_hint: "fetch-frame", source_face: "/face-h" },
];
global.fetch = async (url) => {
  const u = String(url);
  if (u === "/face-e") return { ok: true, status: 200, json: async () => ({
    ok: true, gateway: { port: 8188 }, dit_ports: [{ up: true }, { up: false }],
    routable: false, server_time: 1797915929 }) };
  if (u === "/face-f") return { ok: true, status: 200, json: async () => ({
    segments: [{ role: "D", instances: 2 }], ports: [{ name: "a" }],
    instances_total: 3, instances_up: 3, in_flight_total: 7 }) };
  if (u === "/face-g") return { ok: true, status: 200, json: async () => ({
    instances_total: 3, instances_up: 2 }) };
  if (u === "/face-h") return { ok: true, status: 200, json: async () => ({
    queue: 42, role: "local-split", series: [1, 2] }) };
  if (u.includes("/metrics")) {
    return { ok: true, status: 200, json: async () => ({
      engine: { state: "idle", expert_slots: 2, expert_cache_mib: 512, max_context: 131072 },
      live: { state: "idle", prompt_tokens: 0, max_context: 131072 },
      hardware: {}, hardware_static: {}, history: {}, requests: [], requests_kept: 0,
      totals: {}, conversation_cache: { enabled: false } }) };
  }
  if (u.includes("/ext.json")) {
    return { ok: true, status: 200, json: async () => ({
      ok: true, ts: vnow / 1000, gpus: [], ram: { used: 8e9, total: 32e9 },
      swap: { used: 0, total: 0 }, disks: [], net: [], plugin_sections: SECTIONS }) };
  }
  return { ok: true, status: 200, json: async () => ({}) };
};
const plugOut = () => {
  const out = {};
  for (const id of Object.keys(els)) {
    if (!/^plug-[0-9a-z]+$/.test(id)) continue;
    out[id] = { v: els[id + "-v"] ? els[id + "-v"].innerHTML : null,
                s: els[id + "-s"] ? els[id + "-s"].innerHTML : null };
  }
  return out;
};
try {
  (0, eval)(src);
  process.on("uncaughtException", (e) => { console.error("PLUGSEM SMOKE FAIL (async):", (e && e.stack) || e); process.exit(1); });
  process.on("unhandledRejection", (e) => { console.error("PLUGSEM SMOKE FAIL (rejection):", (e && e.stack) || e); process.exit(1); });
  const settle = () => new Promise((res) => realSetTimeout(res, 80));
  (async () => {
    await settle();
    for (let i = 0; i < 4 && Object.keys(plugOut()).length < 4; i++) {
      if (global.__tick) await global.__tick();
      await settle();
    }
    console.log("PLUGSEM PLUGS " + JSON.stringify(plugOut()));
    console.log("PLUGSEM SMOKE DONE");
    process.exit(0);
  })().catch((e) => { console.error("PLUGSEM SMOKE FAIL:", (e && e.stack) || e); process.exit(1); });
} catch (e) {
  console.error("PLUGSEM SMOKE FAIL:", (e && e.stack) || e);
  process.exit(1);
}
"""
        with _tf.NamedTemporaryFile("w", suffix=".js", delete=False, encoding="utf-8") as _t:
            _t.write(_PLUGSEM_SMOKE)
            _psfp = _t.name
        try:
            _psr = _sp.run([_node, _psfp, os.path.join(HERE, "monitor", "monitor.js")],
                           capture_output=True, text=True, timeout=30)
            _psout = _psr.stdout or ""

            def _psget(tag):
                for _ln in _psout.splitlines():
                    if _ln.startswith(tag + " "):
                        try:
                            return json.loads(_ln[len(tag) + 1:])
                        except Exception:
                            return None
                return None

            def _psfn36(n):
                digs = "0123456789abcdefghijklmnopqrstuvwxyz"
                if n == 0:
                    return "0"
                out = ""
                while n:
                    n, r = divmod(n, 36)
                    out = digs[r] + out
                return out

            def _psdomid(prefix, sid):
                h = 0
                for ch in sid:
                    h = (h * 31 + ord(ch)) & 0xFFFFFFFF
                return prefix + "-" + _psfn36(h)

            _psplugs = _psget("PLUGSEM PLUGS") or {}
            _psEN = "\u2013"

            def _pspv(sid, suf="v"):
                return (_psplugs.get(_psdomid("plug", sid)) or {}).get(suf) or ""

            def _psdetail():
                return "rc=%s e=%r f=%r g=%r h=%r err=%s" % (
                    _psr.returncode, _pspv("frame-e"), _pspv("frame-f"),
                    _pspv("frame-g"), _pspv("frame-h"),
                    (_psr.stderr or _psout or "").strip()[-100:])

            rec("rev-PLUGSEM G-P1 declared value_key wins: boolean key rendered as bare value, "
                "timestamp no longer rendered as GB/s (routable -> false, not 1755777.27 GB/s)",
                _psr.returncode == 0 and _pspv("frame-e") == "false",
                _psdetail())
            rec("rev-PLUGSEM G-P2 count unit: in_flight_total -> 7 个 (no MB/s unit)",
                _pspv("frame-f") == "7<small>个</small>", _psdetail())
            rec("rev-PLUGSEM G-P3 declared key absent -> en-dash, no fallback sniffing "
                "(instances_total must NOT leak into the main value)",
                _pspv("frame-g") == _psEN, _psdetail())
            rec("rev-PLUGSEM G-P4 zero declaration keeps today's order (rate 42 MB/s + array arm)",
                _pspv("frame-h").startswith("42") and "MB/s" in _pspv("frame-h"),
                _psdetail())
        finally:
            try:
                os.unlink(_psfp)
            except OSError:
                pass
    else:
        rec("rev-PLUGSEM G-P1 declared value_key wins: boolean key rendered as bare value, "
            "timestamp no longer rendered as GB/s (routable -> false, not 1755777.27 GB/s)",
            False, "node not installed")
        rec("rev-PLUGSEM G-P2 count unit: in_flight_total -> 7 个 (no MB/s unit)",
            False, "node not installed")
        rec("rev-PLUGSEM G-P3 declared key absent -> en-dash, no fallback sniffing "
            "(instances_total must NOT leak into the main value)", False, "node not installed")
        rec("rev-PLUGSEM G-P4 zero declaration keeps today's order (rate 42 MB/s + array arm)",
            False, "node not installed")

    # ---- 7h. rev-PLUGCARD（TK-MON-PLUGCARD-20261222-1）：副行「三元组键序臂」----
    # 票面 B3/B4/B7/B9：副行只按申报写死键序渲三元组行（零混入通用腿＝/ext.json
    # 混装面 ram/gpu 硬件键零混入）；静态声明如实标（上限行恒标非读数）；
    # port 行三臂（box 点路径直读／sub_port_key 跨面旁路／value 静态声明）
    # ＋读数键缺位如实标缺（禁编造端口数字）。
    # rev-SYMCARDS 再随滚（TK-MON-PLUGCARD-SYMCARDS-20261223-1＝两卡对称
    # 三段形制落卡：卡1 副行五行（label 直出＋value_kind estimate 臂丙案
    # 缺位如实）＋卡2 副行九行（逐对象三端口三 flight 三静态上限））。本节五格：
    #   ①键序钉＝status-llm 副行恰五行（port label "prefill + decode"/
    #     prefill_running 缺位/prefill_limit 1/decode inflight 3/decode
    #     limit 10）且零硬件键；
    #   ②键序钉＝status-mmd 副行恰九行（DiT/TE/VAE 三端口三 flight 三静态
    #     上限 1·label 直出）；
    #   ③端口位钉＝status-mmd 段② 三端口行逐对象直读 1101/2001/3001 各带
    #     角色标签（用户裁 2026-12-23＝不显网关门面 8080）；
    #   ④缺位钉＝键缺位（逐对象六键/inflight 全缺臂）＝六读数行如实标缺
    #     ＋主数值位 en-dash（禁编造禁降级嗅探）；
    #   ⑤box 点路径臂＝status-llm port/inflight/limit 从 /ext.json gate 子对象
    #     内直读＋label 前置直出（declaredValue 同源面顶层读不到＝box 臂闭合）。
    rec("rev-PLUGCARD PLUGIN_META stays 8-key (sub_rows keys ride business-field passthrough)",
        js is not None and b'"value_key", "value_unit"]' in js[0]
        and b'"sub_rows"' not in js[0],
        "meta=%s" % (js is not None and b'"value_key", "value_unit"]' in js[0]))
    if _node:
        _PLUGCARD_SMOKE = r"""
"use strict";
const fs = require("fs");
const src = fs.readFileSync(process.argv[2], "utf-8");
const els = {};
function registerIds(id) { els[id] = makeEl(id); return els[id]; }
function makeEl(id) {
  const _s = new Set();
  const el = {
    id, hidden: false, _html: "", textContent: "", className: "",
    dataset: {}, children: [], style: {}, _removed: false,
    classList: {
      toggle(c, force) {
        if (force === true) _s.add(c);
        else if (force === false) _s.delete(c);
        else if (_s.has(c)) _s.delete(c); else _s.add(c);
      },
      add(c) { _s.add(c); }, remove(c) { _s.delete(c); },
      contains(c) { return _s.has(c); },
    },
    set innerHTML(v) { this._html = String(v); },
    get innerHTML() { return this._html; },
    querySelector(sel) { return makeEl(id + sel); },
    querySelectorAll(sel) { return [makeEl(id + sel + "0"), makeEl(id + sel + "1")]; },
    setAttribute() {}, getAttribute() { return null; },
    insertAdjacentHTML(pos, html) {
      this._html += html;
      const re = /id="([^"]+)"/g; let m;
      while ((m = re.exec(html))) if (!document.getElementById(m[1])) registerIds(m[1]);
    },
    remove() { this._removed = true; },
  };
  return el;
}
const IDS = ["api-key", "apikey-note", "apikey-row", "apikey-row-inner",
  "cc-bars", "cc-card", "cc-facts", "cc-mem-bar", "cc-mem-text", "cc-note",
  "cc-slots-bar", "cc-slots-text", "cc-sum", "ctx-fill", "ctx-pct", "ctx-sub",
  "metrics", "mx-status", "ram-bar", "ram-progress", "ram-text", "req-all", "req-more", "req-rej",
  "req-body", "req-totals", "req-wrap", "slots-bar", "slots-text",
  "state-badges", "state-bar", "state-detail", "state-gate",
  "state-label", "state-progress",
  "temp-bar", "temp-text", "theme-btn", "theme-icon"];
for (const id of IDS) els[id] = makeEl(id);
global.document = {
  readyState: "complete",
  visibilityState: "visible",
  getElementById: (id) => (els[id] && !els[id]._removed) ? els[id] : null,
  querySelector: () => null,
  querySelectorAll: () => [],
  addEventListener: () => {},
  documentElement: { dataset: {}, setAttribute() {}, getAttribute() { return null; } },
  matchMedia: () => ({ matches: false, addEventListener: () => {} }),
};
global.localStorage = { _m: {}, getItem(k) { return k in this._m ? this._m[k] : null; },
  setItem(k, v) { this._m[k] = String(v); }, removeItem(k) { delete this._m[k]; } };
global.window = global;
global.matchMedia = () => ({ matches: false, addEventListener: () => {} });
global.AbortController = class { constructor() { this.signal = {}; } abort() {} };
let vnow = Date.now();
Date.now = () => vnow;
const realSetTimeout = setTimeout;
global.__tick = null;
global.setTimeout = (fn) => { vnow += 2600; global.__tick = fn; return 0; };
global.clearTimeout = () => {};
// 现势形制复刻：/face-p ＝ /ext.json 混装面（gate 子对象＋硬件键 ram/gpu 混入
// 风险面）；/face-q ＝ /comfy/status 标量面（rev-MON-PLUGCARD-PORTWORD 随滚：
// inflight 别名键与 in_flight_total 同值 7＝两卡主数值词汇统一＋port_display
// 字符串键＝MMD 实例端口 "1101/2001/3001"＝卡2 port 位不显网关 8080；
// rev-SYMCARDS 再随滚＝逐对象六键 dit/te/vae_port＋dit/te/vae_flight 在场
// ＝卡2 段②③对称落卡面值源）；
// /face-u ＝ /comfy/status 缺位臂（逐对象六键/inflight 全缺＝端口行/flight 行
// 与主数值位如实标缺 en-dash＝禁编造禁降级嗅探＝缺位不猜律）。
// rev-SYMCARDS（TK-MON-PLUGCARD-SYMCARDS-20261223-1 §②-2/②-3）＝两卡副行
// 形制随申报件滚更：卡1 五行（port label/prefill_running estimate 臂/
// prefill_limit 静态/inflight label/limit label）＋卡2 九行（三端口三 flight
// 三静态上限·label 逐行）。
const SECTIONS = [
  { section_id: "card-llm", plugin_id: "plg", render_hint: "fetch-frame", source_face: "/face-p",
    value_key: "inflight", value_unit: "count", backend: "Basalt",
    sub_rows: [
      { key: "port", box: "gate", label: "prefill + decode" },
      { key: "prefill_running", value_kind: "estimate", label: "prefill" },
      { key: "prefill_limit", value: 1 },
      { key: "inflight", box: "gate", label: "decode" },
      { key: "limit", box: "gate", label: "decode" } ] },
  { section_id: "card-mmd", plugin_id: "plg", render_hint: "fetch-frame", source_face: "/face-q",
    value_key: "inflight", value_unit: "count", backend: "ComfyUI 分段插件",
    sub_rows: [
      { key: "dit_port", label: "DiT" },
      { key: "te_port", label: "TE" },
      { key: "vae_port", label: "VAE" },
      { key: "dit_flight", label: "DiT" },
      { key: "te_flight", label: "TE" },
      { key: "vae_flight", label: "VAE" },
      { key: "dit_limit", value: 1 },
      { key: "te_limit", value: 1 },
      { key: "vae_limit", value: 1 } ] },
  { section_id: "card-mmd-fail", plugin_id: "plg", render_hint: "fetch-frame", source_face: "/face-u",
    value_key: "inflight", value_unit: "count", backend: "ComfyUI 分段插件",
    sub_rows: [
      { key: "dit_port", label: "DiT" },
      { key: "te_port", label: "TE" },
      { key: "vae_port", label: "VAE" },
      { key: "dit_flight", label: "DiT" },
      { key: "te_flight", label: "TE" },
      { key: "vae_flight", label: "VAE" },
      { key: "dit_limit", value: 1 },
      { key: "te_limit", value: 1 },
      { key: "vae_limit", value: 1 } ] },
];
global.fetch = async (url) => {
  const u = String(url);
  if (u === "/face-p") return { ok: true, status: 200, json: async () => ({
    ok: true, ts: 1797915929, ram: { used: 8e9, total: 32e9 },
    gpu: 42, inflight: 3,
    gate: { inflight: 3, queued: 1, limit: 10, port: 8787 },
    plugin_sections: [] }) };
  if (u === "/face-q") return { ok: true, status: 200, json: async () => ({
    ok: true, instances_total: 3, instances_up: 3,
    in_flight_total: 7, inflight: 7, port_display: "1101/2001/3001",
    dit_port: "1101", te_port: "2001", vae_port: "3001",
    dit_flight: 7, te_flight: 0, vae_flight: 0,
    server_time: 1797915929 }) };
  if (u === "/face-u") return { ok: true, status: 200, json: async () => ({
    ok: true, instances_total: 3, instances_up: 3, in_flight_total: 7,
    server_time: 1797915929 }) };
  if (u.includes("/metrics")) {
    return { ok: true, status: 200, json: async () => ({
      engine: { state: "idle", expert_slots: 2, expert_cache_mib: 512, max_context: 131072 },
      live: { state: "idle", prompt_tokens: 0, max_context: 131072 },
      hardware: {}, hardware_static: {}, history: {}, requests: [], requests_kept: 0,
      totals: {}, conversation_cache: { enabled: false } }) };
  }
  if (u.includes("/ext.json")) {
    return { ok: true, status: 200, json: async () => ({
      ok: true, ts: vnow / 1000, gpus: [], ram: { used: 8e9, total: 32e9 },
      swap: { used: 0, total: 0 }, disks: [], net: [], plugin_sections: SECTIONS }) };
  }
  return { ok: true, status: 200, json: async () => ({}) };
};
const plugOut = () => {
  const out = {};
  for (const id of Object.keys(els)) {
    if (!/^plug-[0-9a-z]+$/.test(id)) continue;
    out[id] = { v: els[id + "-v"] ? els[id + "-v"].innerHTML : null,
                s: els[id + "-s"] ? els[id + "-s"].innerHTML : null };
  }
  return out;
};
try {
  (0, eval)(src);
  process.on("uncaughtException", (e) => { console.error("PLUGCARD SMOKE FAIL (async):", (e && e.stack) || e); process.exit(1); });
  process.on("unhandledRejection", (e) => { console.error("PLUGCARD SMOKE FAIL (rejection):", (e && e.stack) || e); process.exit(1); });
  const settle = () => new Promise((res) => realSetTimeout(res, 80));
  (async () => {
    await settle();
    for (let i = 0; i < 4 && Object.keys(plugOut()).length < 3; i++) {
      if (global.__tick) await global.__tick();
      await settle();
    }
    console.log("PLUGCARD PLUGS " + JSON.stringify(plugOut()));
    console.log("PLUGCARD SMOKE DONE");
    process.exit(0);
  })().catch((e) => { console.error("PLUGCARD SMOKE FAIL:", (e && e.stack) || e); process.exit(1); });
} catch (e) {
  console.error("PLUGCARD SMOKE FAIL:", (e && e.stack) || e);
  process.exit(1);
}
"""
        with _tf.NamedTemporaryFile("w", suffix=".js", delete=False, encoding="utf-8") as _t:
            _t.write(_PLUGCARD_SMOKE)
            _pcfp = _t.name
        try:
            _pcr = _sp.run([_node, _pcfp, os.path.join(HERE, "monitor", "monitor.js")],
                           capture_output=True, text=True, timeout=30)
            _pcout = _pcr.stdout or ""

            def _pcget(tag):
                for _ln in _pcout.splitlines():
                    if _ln.startswith(tag + " "):
                        try:
                            return json.loads(_ln[len(tag) + 1:])
                        except Exception:
                            return None
                return None

            def _pcfn36(n):
                digs = "0123456789abcdefghijklmnopqrstuvwxyz"
                if n == 0:
                    return "0"
                out = ""
                while n:
                    n, r = divmod(n, 36)
                    out = digs[r] + out
                return out

            def _pcdomid(prefix, sid):
                h = 0
                for ch in sid:
                    h = (h * 31 + ord(ch)) & 0xFFFFFFFF
                return prefix + "-" + _pcfn36(h)

            _pcplugs = _pcget("PLUGCARD PLUGS") or {}

            def _pcpv(sid, suf="v"):
                return (_pcplugs.get(_pcdomid("plug", sid)) or {}).get(suf) or ""

            def _pcdetail():
                return "rc=%s llm=%r mmd=%r err=%s" % (
                    _pcr.returncode, _pcpv("card-llm"), _pcpv("card-mmd"),
                    (_pcr.stderr or _pcout or "").strip()[-100:])

            # ①键序钉（rev-SYMCARDS 随滚＝卡1 副行恰五行如申报件序
            # port/prefill_running/prefill_limit/inflight/limit＋label 直出
            # ＋零硬件键）：
            #   行1 port（label "prefill + decode" 前置＋8787 面值）；
            #   行2 prefill_running（value_kind estimate 臂＝键在面值缺
            #     ＝丙案诚实降格如实标缺·C-2 裁）；
            #   行3 prefill_limit（静态 value 1 恒标）；
            #   行4 inflight（label decode＋3 面值）；行5 limit（label
            #     decode＋10 面值＝C-6 读数键真源闸声明防 config 漂移）。
            _llm_s = _pcpv("card-llm", "s")
            _llm_lines = [ln for ln in _llm_s.split("<br>") if ln.strip()]
            rec("rev-SYMCARDS G-C1 status-llm sub rows exactly 5 rows "
                "(prefill + decode)/prefill_running(missing)/prefill_limit 1/"
                "decode inflight 3/decode limit 10, labels inline, zero hw keys",
                _pcr.returncode == 0
                and len(_llm_lines) == 5
                and _llm_lines[0].startswith("prefill + decode port ")
                and "8787" in _llm_lines[0]
                and _llm_lines[1].startswith("prefill prefill_running ")
                and "缺" in _llm_lines[1]
                and _llm_lines[2].startswith("prefill_limit 1")
                and _llm_lines[3].startswith("decode inflight ")
                and " 3" in _llm_lines[3]
                and _llm_lines[4].startswith("decode limit ")
                and " 10" in _llm_lines[4]
                and "ram" not in _llm_s and "gpu" not in _llm_s,
                _pcdetail())
            # ②键序钉（rev-SYMCARDS 随滚＝卡2 副行恰九行如申报件序
            # dit_port/te_port/vae_port/dit_flight/te_flight/vae_flight/
            # dit_limit/te_limit/vae_limit＋label 直出＋三静态上限恒标 1）：
            #   段② 三端口行＝字符串面值直读臂（DiT 1101/TE 2001/VAE 3001）；
            #   段③ 三 flight 行＝数字直读（DiT 7/TE 0/VAE 0）＋三 limit
            #     行静态 1 恒标（非读数＝用户裁 n/1）。
            _mmd_s = _pcpv("card-mmd", "s")
            _mmd_lines = [ln for ln in _mmd_s.split("<br>") if ln.strip()]
            rec("rev-SYMCARDS G-C2 status-mmd sub rows exactly 9 rows "
                "(DiT/TE/VAE ports + flights + static limits 1/1/1, labels inline)",
                len(_mmd_lines) == 9
                and _mmd_lines[0].startswith("DiT dit_port ") and "1101" in _mmd_lines[0]
                and _mmd_lines[1].startswith("TE te_port ") and "2001" in _mmd_lines[1]
                and _mmd_lines[2].startswith("VAE vae_port ") and "3001" in _mmd_lines[2]
                and _mmd_lines[3].startswith("DiT dit_flight ") and " 7" in _mmd_lines[3]
                and _mmd_lines[4].startswith("TE te_flight ") and " 0" in _mmd_lines[4]
                and _mmd_lines[5].startswith("VAE vae_flight ") and " 0" in _mmd_lines[5]
                and _mmd_lines[6].startswith("dit_limit 1")
                and _mmd_lines[7].startswith("te_limit 1")
                and _mmd_lines[8].startswith("vae_limit 1")
                and " 10" not in _mmd_s,
                _pcdetail())
            # ③端口位钉（rev-SYMCARDS 随滚＝卡2 段② 三端口行逐对象直读
            # ＝1101/2001/3001 各带角色标签；用户裁 2026-12-23＝不显网关
            # 8080；主数值位仍纯 /comfy/status 单面）。
            rec("rev-SYMCARDS G-C3 status-mmd per-object port rows read dit/te/vae "
                "ports 1101/2001/3001 with role labels (gateway face 8080 never "
                "shown; main value stays pure /comfy/status)",
                _pcpv("card-mmd").startswith("7")
                and "1101" in _mmd_lines[0] and "2001" in _mmd_lines[1]
                and "3001" in _mmd_lines[2]
                and "8080" not in _mmd_s,
                _pcdetail())
            # ④缺位钉（rev-SYMCARDS 随滚＝/face-u 缺位臂＝逐对象六键/
            # inflight 全缺＝六读数行如实标缺＋主数值位 en-dash＝禁编造
            # 端口数字禁降级嗅探＝缺位不猜律；三静态 limit 行恒标不受染）。
            _fail_s = _pcpv("card-mmd-fail", "s")
            _fail_lines = [ln for ln in _fail_s.split("<br>") if ln.strip()]
            rec("rev-SYMCARDS G-C4 absent keys -> 6 read rows labeled missing, "
                "static limits intact, main slot en-dash, no fabricated ports",
                all("缺" in ln for ln in _fail_lines[:6])
                and _fail_lines[6].startswith("dit_limit 1")
                and _fail_lines[7].startswith("te_limit 1")
                and _fail_lines[8].startswith("vae_limit 1")
                and "1101" not in _fail_s and "8080" not in _fail_s
                and "8787" not in _fail_s
                and len(_fail_lines) == 9
                and _pcpv("card-mmd-fail") == "\u2013",
                _pcdetail())
            # ⑤box 点路径臂（rev-SYMCARDS 随滚＝status-llm 副行 port/
            # inflight/limit 三行从 gate 子对象内直读＋label 前置直出＝
            # box 臂闭合票面开放项＝副行形制；主数值位＝顶层键 inflight
            # 直读（票面 §2.1 锁定形制＝pluginMainValue 声明臂零动））。
            rec("rev-SYMCARDS G-C5 box dotted-path arm keeps working with labels: "
                "gate port 8787 / inflight 3 / limit 10 read via box, main value "
                "top-level inflight -> 3 个",
                "8787" in _llm_lines[0] and "3" in _llm_lines[3]
                and "10" in _llm_lines[4]
                and _pcpv("card-llm").startswith("3"),
                _pcdetail())
        finally:
            try:
                os.unlink(_pcfp)
            except OSError:
                pass
    else:
        rec("rev-SYMCARDS G-C1 status-llm sub rows exactly 5 rows "
            "(prefill + decode)/prefill_running(missing)/prefill_limit 1/"
            "decode inflight 3/decode limit 10, labels inline, zero hw keys",
            False, "node not installed")
        rec("rev-SYMCARDS G-C2 status-mmd sub rows exactly 9 rows "
            "(DiT/TE/VAE ports + flights + static limits 1/1/1, labels inline)",
            False, "node not installed")
        rec("rev-SYMCARDS G-C3 status-mmd per-object port rows read dit/te/vae "
            "ports 1101/2001/3001 with role labels (gateway face 8080 never "
            "shown; main value stays pure /comfy/status)",
            False, "node not installed")
        rec("rev-SYMCARDS G-C4 absent keys -> 6 read rows labeled missing, "
            "static limits intact, main slot en-dash, no fabricated ports",
            False, "node not installed")
        rec("rev-SYMCARDS G-C5 box dotted-path arm keeps working with labels: "
            "gate port 8787 / inflight 3 / limit 10 read via box, main value "
            "en-dash-free",
            False, "node not installed")

    rec("unknown path falls through to upstream", m.answer("/v1/models") is None)
    rec('"/" is NOT claimed (console belongs to upstream)', m.answer("/") is None)

    # ---- 8. integration: minimal server on temporary port 19091 with fake data ----
    class MiniHandler(BaseHTTPRequestHandler):
        protocol_version = "HTTP/1.1"

        def log_message(self, *a):
            pass

        def do_GET(self):
            got = m.answer(self.path.split("?", 1)[0])
            if got is None:
                self.send_response(404)
                self.send_header("Content-Length", "0")
                self.end_headers()
                return
            body, ctype = got
            self.send_response(200)
            self.send_header("Content-Type", ctype)
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

    # Feed fake data directly; do NOT start the sampler thread (no real GPU calls).
    fake_gpus = m.parse_gpu_csv(CSV_T0)
    for g in fake_gpus:  # what the sampler pairs in on the GPU tick
        g["pcie_rx_mb"] = 1168.0 if g["index"] == 0 else 0.0
        g["pcie_tx_mb"] = 1.0 if g["index"] == 0 else 0.0
    m.SAMPLER.data = {"ok": True, "ts": time.time(), "gpus": fake_gpus,
                      "pcie_txrx_supported": True,
                      "ram": {"used": 8 * 1024 ** 3, "total": 32 * 1024 ** 3},
                      "disks": [{"number": 0, "read_mb": 1.0, "write_mb": 2.0,
                                 "model": "TestDisk", "bus": "NVMe SSD", "size": 10 ** 12,
                                 "drives": "c"}],
                      "net": [{"name": "Ethernet", "kind": "wired", "connected": True,
                               "down_mb": 10.0, "up_mb": 1.0}]}
    srv = ThreadingHTTPServer(("127.0.0.1", PORT), MiniHandler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    for _ in range(60):
        try:
            s = socket.create_connection(("127.0.0.1", PORT), timeout=0.4)
            s.close()
            break
        except OSError:
            time.sleep(0.1)

    def get(path):
        c = http.client.HTTPConnection("127.0.0.1", PORT, timeout=10)
        c.request("GET", path)
        r = c.getresponse()
        data = r.read()
        c.close()
        return r, data

    r, body = get("/ext.json")
    snap = json.loads(body)
    rec("/ext.json over HTTP: 2 fake GPUs with uuid + 18-field extras",
        r.status == 200 and len(snap.get("gpus", [])) == 2
        and all("uuid" in g and "mem_util" in g and "enc_util" in g and "dec_util" in g
                and "pcie_gen" in g and "pcie_width" in g
                and "pcie_gen_max" in g and "pcie_width_max" in g
                for g in snap["gpus"]))
    r, body = get("/monitor")
    rec("/monitor over HTTP: page has the fused layout blocks (metrics grid, state, ctx, table, cc)",
        r.status == 200
        and all(x in body for x in (b'id="metrics"', b'id="state-badges"', b'id="ctx-fill"',
                                    b'id="req-body"', b'id="cc-card"')))
    r, body = get("/monitor.js")
    rec("/monitor.js over HTTP: served with javascript content-type",
        r.status == 200 and "javascript" in (r.getheader("Content-Type") or ""))
    r, body = get("/monitor.css")
    rec("/monitor.css over HTTP: text/css content-type",
        r.status == 200 and "text/css" in (r.getheader("Content-Type") or ""))
    r, body = get("/monitor-sprite.svg")
    rec("/monitor-sprite.svg over HTTP: svg content-type + non-empty body",
        r.status == 200 and "svg" in (r.getheader("Content-Type") or "") and len(body) > 1000)
    r, body = get("/health")
    rec("/health over HTTP ok", r.status == 200 and json.loads(body).get("ok") is True)
    r, _ = get("/v1/models")
    rec("fall-through returns 404 in the mini server (route not claimed)", r.status == 404)

    # swap indices in the live snapshot, uuids stay: consumer (page) keys by uuid
    for g in m.SAMPLER.data["gpus"]:
        g["index"] = 1 - g["index"]
    r, body = get("/ext.json")
    snap2 = json.loads(body)
    uuids2 = sorted(g["uuid"] for g in snap2["gpus"])
    rec("live snapshot index swap: uuid list unchanged",
        uuids2 == sorted(g["uuid"] for g in fake_gpus))

    # ---- 9. OPS-1206-MONFE S-7 后两项：gate_at 经真实 push_gate -> _sample() ->
    # /ext.json 路径（QA 黄项 Y-1：不以 fixture 直喂 SAMPLER.data 造 gate_at）；
    # 以及 S-6 发布快照逐行拷贝隔离（竞态一行修）。_gpu_at=time.time() 强制走
    # 非 GPU 拍分支，不触真 nvidia-smi。
    with m._GATE_LOCK:
        m._GATE_STATE = None
    # INTK-0082：disk 键＝_sample() 两拍状态机第二拍产物（首拍只种 prev 族不出键，
    # 次拍 dt>0 才出速率键＝契约合法行为·生产态 SAMPLER 常跑 disk 恒在）。本夹具
    # 不启动线程直调 _sample() 做键集差断言，首拍/次拍不对称＝psutil 在岗机必红。
    # 修向（QA E2 已验证）：测量前插一拍弃样暖机；并把 _prev_at 钉后退 1 秒＝
    # 被测拍 dt>0 确定性成立（在岗 disk 恒出／缺位该键恒不现＝两向机械不变）。
    m.SAMPLER._gpu_at = time.time()
    m.SAMPLER._sample()                                    # 弃样暖机拍（种 prev 族）
    m.SAMPLER._prev_at = (m.SAMPLER._prev_at or 0.0) - 1.0  # dt>0 确定性钉
    m.SAMPLER._gpu_at = time.time()
    m.SAMPLER._sample()
    keysA = set(m.SAMPLER.snapshot().keys())
    m.push_gate({"inflight": 1, "queued": 2, "limit": 7,
                 "waited_total": 1500, "beat_total": 3})
    m.SAMPLER._gpu_at = time.time()
    m.SAMPLER._prev_at = (m.SAMPLER._prev_at or 0.0) - 1.0
    m.SAMPLER._sample()
    r, body = get("/ext.json")
    snapG = json.loads(body)
    keysB = set(snapG.keys())
    gate_keys = set(snapG.get("gate", {}).keys())
    # rev-PLUGCARD 随修钉（TK-MON-PLUGCARD-20261222-1＝gate 段白名单扩 port 键
    # ＝只读增键向后兼容超集）：本夹具 push 的 state 未携 port（_last_port 缺位
    # 臂＝键不写入）＝出包恰集仍是旧五键＝恰集断言面值零变＝B10 超集直证面
    # （携 port 臂的出包形制钉归 selftest_proxy F 族＝push 携带面三态钉）。
    # 开放项②裁后随修（主理人 L2 裁 2026-12-22＝顶层 inflight＝gate.inflight
    # 同源出包键）：B-A 恰集滚三枚 {gate, gate_at, inflight}＝B1 主数值位顶层
    # 直读前提现跑可答判据（push 新鲜臂）＋无推送拍同缺自洽判据（缺位不猜律）。
    rec("ext.json optional keys gate_at/inflight (gate.inflight same-source top-level key)",
        keysA.issubset(keysB) and (keysB - keysA) == {"gate", "gate_at", "inflight"}
        and gate_keys == {"inflight", "queued", "limit", "waited_total", "beat_total"}
        and snapG.get("inflight") == 1
        and isinstance(snapG.get("gate_at"), float)
        and abs(snapG["gate_at"] - time.time()) < 30,
        "A=%s B-A=%s gate=%s inflight=%s" % (len(keysA), sorted(keysB - keysA),
                                             sorted(gate_keys), snapG.get("inflight")))
    with m._GATE_LOCK:
        m._GATE_STATE = None               # 推送从未发生：gate 与 gate_at 一并缺席
    m.SAMPLER._gpu_at = time.time()
    m.SAMPLER._prev_at = (m.SAMPLER._prev_at or 0.0) - 1.0  # INTK-0082：同拍 dt>0 钉（disk 两向现势与 keysA 对称）
    m.SAMPLER._sample()
    r, body = get("/ext.json")
    snapN = json.loads(body)
    # 开放项②裁后随修＝无推送拍顶层 inflight 同缺（与 gate 段同生同灭＝主数值位
    # en-dash 缺位律自洽＝缺位不猜律沿册）。
    rec("ext.json without a fresh push carries neither gate nor gate_at nor top-level inflight",
        set(snapN.keys()) == keysA and "gate" not in snapN and "gate_at" not in snapN
        and "inflight" not in snapN,
        "extra=%s" % sorted(set(snapN.keys()) - keysA))

    # P-8 published snapshot rows isolated（S-6 竞态一行修的行为锁）
    m.SAMPLER._gpus = [{"uuid": "GPU-iso", "index": 0, "util": 1.0}]
    m.SAMPLER._gpu_at = time.time()
    m.SAMPLER._sample()
    s1 = m.SAMPLER.snapshot()
    s1_rows = json.loads(json.dumps(s1["gpus"]))
    m.SAMPLER._gpu_at = time.time()
    m.SAMPLER._sample()
    m.SAMPLER._gpu_at = time.time()
    m.SAMPLER._sample()
    s2 = m.SAMPLER.snapshot()
    rec("P-8 published snapshot rows isolated",
        s1["gpus"] is not s2["gpus"]
        and all(a is not b for a, b in zip(s1["gpus"], s2["gpus"]))
        and s1["gpus"] == s1_rows
        and s2["gpus"][0]["uuid"] == "GPU-iso",
        "same-list=%s row-content-drift=%s" % (
            s1["gpus"] is s2["gpus"], s1["gpus"] != s1_rows))

    # INTK-0079 行为锁：GPU 拍唯一 append 点＝每读数一次入缓冲（非每 ext 拍双推）；
    # 三新键发布＝gpu_hist/pcie_hist/gpu_hist_step；发布＝新 list 拷贝（deque 不外泄）。
    _gs, _ts = m.gpu_sample, m.gpu_txrx_sample
    try:
        _n = [0]

        def _fake_gpu():
            _n[0] += 1
            return [{"uuid": "GPU-hist", "index": 0, "name": "T", "util": 10.0 * _n[0],
                     "mem_used_mib": 1, "mem_total_mib": 2}]

        def _fake_txrx():
            return {0: (5.0 * _n[0], 1.0)}

        m.gpu_sample, m.gpu_txrx_sample = _fake_gpu, _fake_txrx
        m.SAMPLER._gpus, m.SAMPLER._txrx = [], {}
        m.SAMPLER._gpu_hist, m.SAMPLER._pcie_hist = {}, {}
        m.SAMPLER._gpu_at = 0.0                     # force the GPU tick branch
        m.SAMPLER._sample()
        h1 = m.SAMPLER.snapshot()
        m.SAMPLER._gpu_at = 0.0
        m.SAMPLER._sample()
        h2 = m.SAMPLER.snapshot()
        rec("INTK-0079 gpu_hist/pcie_hist: one append per GPU tick (2 ticks -> len 2), "
            "gpu_hist_step published, snapshots are fresh list copies",
            h1["gpu_hist"] == {"GPU-hist": [10.0]}
            and h2["gpu_hist"] == {"GPU-hist": [10.0, 20.0]}
            and h2["pcie_hist"] == {"GPU-hist": [5.0, 10.0]}
            and h1["gpu_hist_step"] == m.GPU_INTERVAL == 2.0
            and m.GPU_HIST_LEN == 180
            and h1["gpu_hist"] is not h2["gpu_hist"]
            and h1["gpu_hist"]["GPU-hist"] == [10.0],   # published copy never mutates
            "h1=%s h2=%s step=%s" % (h1.get("gpu_hist"), h2.get("gpu_hist"),
                                      h1.get("gpu_hist_step")))
        # 消失卡历史随拍清退（新枚举不含该 uuid）
        m.gpu_sample = lambda: []
        m.gpu_txrx_sample = lambda: {}
        m.SAMPLER._gpu_at = 0.0
        m.SAMPLER._sample()
        h3 = m.SAMPLER.snapshot()
        rec("INTK-0079 stale uuid history pruned with the GPU tick",
            h3["gpu_hist"] == {} and h3["pcie_hist"] == {},
            "gpu_hist=%s pcie_hist=%s" % (h3.get("gpu_hist"), h3.get("pcie_hist")))
    finally:
        m.gpu_sample, m.gpu_txrx_sample = _gs, _ts

    srv.shutdown()

    bad = [n for n, ok, _ in RESULTS if not ok]
    print("\n%d/%d PASS" % (len(RESULTS) - len(bad), len(RESULTS)))
    if bad:
        print("FAILED:", ", ".join(bad))
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
