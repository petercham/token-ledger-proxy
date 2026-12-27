/* Token 账本工具 · 自持监控页脚本（/monitor 专用）——官方融合视图完整复刻
 *
 * 完全自持：只依赖本页面自带的 DOM（monitor.html）、本包自有样式
 * （/monitor.css）与图标（/monitor-sprite.svg）。不加载官方页面任何资源，
 * 不依赖官方 DOM / sprite / CSS，零第三方库。
 *
 * 数据两源，各自独立容错（任何一路挂了不影响另一路渲染）：
 *   /ext.json —— 本反代自己的硬件采样（每 GPU/RAM/硬盘/网卡），秒回；
 *   /metrics  —— 反代原样转发引擎的官方指标（live/hardware/history/
 *                requests/totals/conversation_cache/engine），带 Bearer key。
 * 引擎 key 沿用官方页 localStorage 键 "strata.apikey"（官方 app.js 口径，
 * JSON 字符串），团队在官方页配过 key 后本页面免填；401/403 或缺 key 时
 * 页面顶部出现输入框，保存回同一个键。
 *
 * 关键契约（2026-11-16 重构起因，不得回归）：显卡卡片与波形历史一律按 GPU
 * 的 uuid 绑定；nvidia-smi 槽位号 index 会漂，只显示、绝不做身份键。
 *
 * 卡片增删纪律：网格里的每张卡都带 data-mx-section（gpu/disk/net/cpu）；
 * 每个区只清理自己区的卡，绝不跨区误删。固定卡（speed/ram）常驻。
 */
(() => {
  "use strict";
  if (window.__strataLedgerMonitor) return;
  window.__strataLedgerMonitor = true;

  const HISTORY = 180;                 // waveform ring buffer（本地 push 拍：ext 1s，engine 2.5s）
  const TICK_EXT_MS = 1000;            // 主循环节拍：/ext.json 每拍必拉（OPS-1206-MONFE S-2）
  const TICK_ENGINE_MS = 2500;         // /metrics 与 /slots 共同下限间隔（引擎 GPU 段 2s 才出新值）
  const TICK_HIDDEN_MS = 10000;        // 标签页隐藏：空拍节奏，不发 fetch、不动渲染（S-1·A-4）
  const SPRITE = "/monitor-sprite.svg";
  const GIB = 1024 ** 3;
  // INTK-0079：gpus/pcie 两桶降级为**仅回退面**——后端 /ext.json 有 gpu_hist/
  // pcie_hist（GPU 拍 2s 节拍、跨页共享、隐藏不断档）时波形直吃后端环形缓冲；
  // 旧版后端无该键才走本地 push。其余桶（ram/disks/net/speed/cpu）语义零动。
  const hist = { ram: [], gpus: {}, disks: {}, diskW: {}, net: {}, netUp: {}, speed: [], prefill: [], cpu: [],
    pcie: {} };

  const $ = (id) => document.getElementById(id);
  const icon = (name, cls = "st-icon") =>
    `<svg class="${cls}" aria-hidden="true"><use href="${SPRITE}#i-${name}"/></svg>`;
  const esc = (s) => String(s).replace(/[&<>"']/g,
    (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  // 图例短线：走 CSS 类随主题取色（速度卡两线用），带内联色的用 sw()
  const swc = (cls) => `<i class="mx-sw ${cls}"></i>`;
  // rev-FRAMENAN（TK-UNIGW-FRAMENAN-20261215-1 判词2）＝卫臂封顶：nullish/布尔直接 en-dash；
  // 其余转数值后非有限（字符串/NaN/Infinity）也 en-dash＝字面 NaN 在格式化器层封顶＝
  // 两主数值位调用点同护（Number.isNaN 严格判只对 number 型 NaN 生效＝不拦非数值＝旧链病灶）。
  const fmt = (n, d = 0) => {
    if (n == null || typeof n === "boolean") return "\u2013";
    const x = Number(n);
    return Number.isFinite(x)
      ? x.toLocaleString(undefined, { maximumFractionDigits: d, minimumFractionDigits: d })
      : "\u2013";
  };
  const kfmt = (n) => (n == null ? "\u2013" : n >= 1000 ? `${fmt(n / 1000, n >= 10000 ? 0 : 1)}k` : fmt(n));
  const ctxfmt = (n) => (n && n % 1024 === 0 ? `${fmt(n / 1024)}K` : kfmt(n));
  const gb = (b, d = 1) => (b == null ? "\u2013" : fmt(b / GIB, d));
  function rateParts(mb) {
    if (mb == null) return ["\u2013", ""];
    if (mb >= 1024) return [(mb / 1024).toFixed(2), "GB/s"];
    return [mb < 10 ? mb.toFixed(1) : String(Math.round(mb)), "MB/s"];
  }
  function gibText(bytes) {
    if (!bytes) return "";
    const gib = bytes / GIB;
    return gib >= 1024 ? (gib / 1024).toFixed(1) + " TB" : Math.round(gib) + " GB";
  }
  function push(arr, v) {
    arr.push(v == null ? 0 : v);
    if (arr.length > HISTORY) arr.shift();
    return arr;
  }
  function since(t) {
    if (!t) return "";
    const s = Math.max(0, Date.now() / 1000 - t);
    return s < 60 ? "刚刚" : s < 3600 ? `${fmt(s / 60)} 分钟前` : `${fmt(s / 3600, 1)} 小时前`;
  }

  // ---------- theme（系统深浅色起步；手动切换存官方页同一个键 strata.theme） ----------
  function themeSet(t, save) {
    document.documentElement.dataset.theme = t;
    const u = $("theme-icon");
    if (u) u.setAttribute("href", `${SPRITE}#i-${t === "dark" ? "sun" : "moon"}`);
    if (save) { try { localStorage.setItem("strata.theme", JSON.stringify(t)); } catch (e) { /* ignore */ } }
  }
  function themeInit() {
    let saved = null;
    try { saved = JSON.parse(localStorage.getItem("strata.theme")); } catch (e) { /* ignore */ }
    if (saved === "dark" || saved === "light") return themeSet(saved, false);
    return themeSet(matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light", false);
  }
  themeInit();
  const themeBtn = $("theme-btn");
  if (themeBtn) themeBtn.onclick = () =>
    themeSet(document.documentElement.dataset.theme === "dark" ? "light" : "dark", true);

  // ---------- API key（与官方页同一个 localStorage 键：strata.apikey） ----------
  let apiKey = "";
  try { const v = localStorage.getItem("strata.apikey"); apiKey = v === null ? "" : JSON.parse(v); } catch (e) { apiKey = ""; }
  let metricsNeedKey = false;
  let ledgerNeedKey = false;   // 台账/拒绝 401 专属旗标：引擎节拍（fetchMetrics 成功）不得清它
  function keyUi(show, note) {
    const row = $("apikey-row");
    if (!row) return;
    row.hidden = !show;
    if (show) {
      const inp = $("api-key");
      if (inp && document.activeElement !== inp) inp.value = apiKey;
      const n = $("apikey-note");
      if (n) n.textContent = note || "";
    }
  }
  const keyInput = $("api-key");
  if (keyInput) {
    const saveKey = () => {
      apiKey = keyInput.value.trim();
      try { localStorage.setItem("strata.apikey", JSON.stringify(apiKey)); } catch (e) { /* 内存内可用 */ }
    };
    keyInput.oninput = saveKey;
    keyInput.onchange = () => {
      saveKey();
      // 保存后复位两旗标：有 key 时下次 401 会重新置位；无 key 时输入行仍留（下方重拉不改旗标）
      metricsNeedKey = false;
      ledgerNeedKey = false;
      keyUi(true, apiKey ? "已保存，只存在这台浏览器里" : "留空则读不到引擎指标（硬件卡不受影响）");
      // 保存后按当前视图自动重拉（reqShowAll/rejView 在 :1035/:1041 声明，回调触发时已初始化）
      if (reqShowAll) { if (rejView) fetchRejectsPage(null); else fetchLedgerPage(null); }
      else fetchMetrics();
    };
  }

  // ---------- metric card skeleton（官方 st-metric 结构逐字复刻） ----------
  function cardHtml(id, section, labelHtml, opts) {
    const o = opts || {};
    const twoCol = o.speed || o.splitValue;
    // splitSub:false（显卡卡·用户裁定 2026-12-06）：大数字行仍两列（-v／-pv），但其下明细小字
    // ＝卡级通栏单行（-s 提到 .speed-values 之外），两列不挂 sub、无 -ps 槽；
    // 速度/CPU 卡（speed:true）两列各挂「解码／预填充」小字的形制零动。
    const fullSub = twoCol && o.splitSub === false;
    const speed = twoCol
      ? `<div class="speed-values">
           <div><span class="st-metric__value" id="${id}-v">\u2013</span>${fullSub ? "" : `<span class="st-metric__sub" id="${id}-s">${o.speed ? "解码" : ""}</span>`}</div>
           <div class="speed-prefill"><span class="st-metric__value" id="${id}-pv">\u2013</span>${fullSub ? "" : `<span class="st-metric__sub" id="${id}-ps">${o.speed ? "预填充" : esc(o.splitLabel || "")}</span>`}</div>
         </div>` + (fullSub ? `\n         <span class="st-metric__sub" id="${id}-s"></span>` : "")
      : `<span class="st-metric__value" id="${id}-v">\u2013</span><span class="st-metric__sub" id="${id}-s"></span>`;
    const legend = o.legend ? `<div class="mx-legend" id="${id}-lg"></div>` : "";
    return `<div class="st-card metric-card" id="${id}" data-mx-section="${section}"><div class="st-metric">` +
      `<span class="st-metric__label">${icon(o.icon || "activity", "st-icon st-icon--sm")}<span class="mx-label-t">${labelHtml}</span></span>` +
      speed + legend +
      `<svg class="st-metric__spark" id="${id}-sp" viewBox="0 0 100 32" preserveAspectRatio="none"` +
      (o.tone ? ` data-tone="${o.tone}"` : "") + `>` +
      `<path class="area" fill="currentColor" opacity=".12"/><path class="line" fill="none" stroke="currentColor"` +
      ` stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round" vector-effect="non-scaling-stroke"/>` +
      (o.speed ? `<g id="${id}-sp2" class="speed-prefill"><path class="area" fill="currentColor" opacity=".12"/>` +
        `<path class="line" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"` +
        ` stroke-linecap="round" vector-effect="non-scaling-stroke"/></g>` : "") +
      `</svg></div></div>`;
  }

  // Stable ids get hashed into CSS-safe DOM ids; history lives under the stable id.
  function domId(prefix, stableId) {
    let h = 0;
    for (let i = 0; i < stableId.length; i++) h = (h * 31 + stableId.charCodeAt(i)) >>> 0;
    return prefix + "-" + h.toString(36);
  }

  function sparkPaths(values, max) {
    const v = values.slice(-HISTORY);
    if (v.length < 2) return null;
    const top = Math.max(max || 0, ...v, 1);
    const pts = v.map((x, i) => [(i / (v.length - 1)) * 100, 30 - (x / top) * 26]);
    const d = pts.map((p, i) => (i ? "L" : "M") + p[0].toFixed(2) + "," + p[1].toFixed(2)).join("");
    return { line: d, area: d + "L100,32L0,32Z" };
  }
  function drawSpark(el, values, max) {
    if (!el) return;
    const line = el.querySelector(".line");
    const area = el.querySelector(".area");
    if (!line || !area) return;
    const p = sparkPaths(values, max);
    if (!p) { line.setAttribute("d", ""); area.setAttribute("d", ""); return; }
    line.setAttribute("d", p.line);
    area.setAttribute("d", p.area);
  }

  // Multi-series sparkline for the PCIe card: one coloured line per GPU.
  // The fixed palette is readable on both themes (mid-saturation hues).
  const SERIES_COLORS = ["#10b981", "#f59e0b", "#3b82f6", "#e0283f", "#8b5cf6", "#06b6d4"];
  function drawMultiSpark(el, series, built) {
    if (!el) return;
    if (!built) {
      // rebuild inner paths (series count changes when cards appear/disappear)
      let svg = `<path class="area" fill="currentColor" opacity=".08"/>`;
      series.forEach((s, i) => {
        svg += `<path class="mline" data-i="${i}" fill="none" stroke="${s.color}" stroke-width="1.6"` +
          ` stroke-linejoin="round" stroke-linecap="round" vector-effect="non-scaling-stroke"/>`;
      });
      el.innerHTML = svg;
    }
    const area = el.querySelector(".area");
    const lines = el.querySelectorAll(".mline");
    const allMax = Math.max(1, ...series.flatMap((s) => s.values.slice(-HISTORY)));
    series.forEach((s, i) => {
      const p = sparkPaths(s.values, allMax);
      const ln = lines[i];
      if (ln) ln.setAttribute("d", p ? p.line : "");
      if (i === 0 && area) area.setAttribute("d", "");
    });
  }

  // Cards persist across ticks. Sections own their cards via data-mx-section;
  // ensure() adds one, pruneSection() removes only THIS section's stale cards.
  function ensure(host, id, html) {
    let el = document.getElementById(id);
    if (!el) {
      host.insertAdjacentHTML("beforeend", html);
      el = document.getElementById(id);
    }
    return el;
  }
  function pruneSection(host, section, seen) {
    for (const el of Array.from(host.children)) {
      if (el.dataset && el.dataset.mxSection === section && !seen.has(el.id)) el.remove();
    }
  }
  function setSub(id, text) {
    const el = $(id);
    if (el) el.textContent = text;
  }
  function noteOnce(host, noteId, html) {
    if (!$(noteId)) host.insertAdjacentHTML("beforeend", html);
  }

  // ================= model state card（/metrics live，口径照官方 renderMonitor） =================
  // RTN-MONITOR-GATE-LIM-20261221：第 4 参 ext ＝ 本拍 /ext.json 载荷（只用于取
  // gate 段做「最大并发」兜底）。此前本函数只被 `if (met)` 块调用，引擎侧
  // /metrics 缺席（需 key／未加载／挂起）即整行不画、冻在 HTML 初始文案＝网关自有
  // 配置被误显「观测过期」。现把状态行从 /metrics 解耦：ext 到位即画，metrics 迟到
  // 只补 live 细节。gate 段优先（网关自有真源），其次 caps 快照，永不自称「观测过期」。
  function renderState(m, gate, slots, ext) {
    const live = (m && m.live) || {};
    const requests = (m && m.requests) || [];
    const last = requests[0];
    // 两条队列语义不同：engine queued（/metrics live）＝引擎侧排队的请求；
    // gate queued（/ext.json gate 段）＝被网关闸扣在队列里的入栈请求。
    // 排队徽标两队列任一 >0 就亮并带数字；标签行按来源区分口径。
    const engQ = live.queued || 0;
    const gwQ = (gate && gate.queued) || 0;
    const qTotal = engQ + gwQ;
    const on = qTotal > 0 ? "queued" : (live.state || "idle");
    for (const b of document.querySelectorAll("#state-badges .st-badge")) {
      b.classList.toggle("on", b.dataset.s === on || b.dataset.s === live.state);
      if (b.dataset.s === "queued") b.textContent = qTotal > 0 ? `排队 ${fmt(qTotal)}` : "排队";
    }
    const prog = $("state-progress");
    let label = "等待请求", detail = "", pct = 0;
    if (live.state === "reading") {
      label = "读取输入";
      prog.dataset.tone = "info";
      if (live.prompt_total) {
        pct = (100 * live.prompt_read) / live.prompt_total;
        detail = `${fmt(live.prompt_read)} / ${fmt(live.prompt_total)} tokens · ${fmt(pct)}%`;
      } else detail = `${fmt(live.prompt_tokens)} tokens`;
    } else if (live.state === "generating") {
      label = "生成中";
      delete prog.dataset.tone;
      // 进度两口径（2026-11-19 rev13）：引擎报了 max_tokens → 完成度（Strata 路）；
      // 没报（basalt live.max_tokens=None 实测在案）→ 绿条退为速度表：
      // 基线 227 tok/s ＝ 本机 basalt 单流满载实测锚点 226.9（压测报告
      // N=1 在册，2026-11-19），条长＝当前 tok_s/基线，随每秒刷新实时动。
      if (live.max_tokens) {
        pct = Math.min(100, (100 * live.generated) / live.max_tokens);
      } else if (live.tok_s != null) {
        pct = Math.min(100, (100 * live.tok_s) / 227);
      }
      detail = `${fmt(live.generated)} tokens · ${fmt(live.tok_s, 1)} tok/s`;
    } else if (live.state === "unloaded") {
      label = "未加载";
      delete prog.dataset.tone;
      detail = "加载会把它拉回来，发条消息也会。";
    } else {
      delete prog.dataset.tone;
      if (last) detail = `上一次：${fmt(last.output_tokens)} tokens${last.decode_tok_s ? ` · ${fmt(last.decode_tok_s, 1)} tok/s` : ""}`;
      if (gwQ > 0 && engQ > 0) label = `排队 ${fmt(qTotal)}（网关 ${fmt(gwQ)} · 引擎 ${fmt(engQ)}）`;
      else if (gwQ > 0) label = `网关队列 ${fmt(gwQ)} 个在等闸`;
      else if (engQ > 0) label = `引擎队列 ${fmt(engQ)} 个在排队`;
    }
    // 闸态固定行＝一行左侧常驻（2026-11-19 human call）：最大允许并发、
    // 各状态实际进程数（按 /slots 逐槽聚合）、闸排队、引擎排队。
    // basalt 每槽有 state（idle/prefill/decoding）；Strata 每槽只有
    // is_processing（bool）→ 退为"运行 n"不拆态。数据源 /slots 经网关透传。
    const gateEl = $("state-gate");
    if (gateEl) {
      // 「最大并发」真源＝网关自有 /ext.json 的 gate 段（gate.limit＝启动时从
      // config.json 读定的策略值 max_inflight）。用户裁定 2026-12-21：网关自有配置
      // 永不可失读——连自己的配置都不知道是形制缺陷。故限值的读取次序为：
      //   ① gate 段在（每拍新鲜）且 gate.limit 是有效正整数 → 显 gate.limit；
      //      仅当 gate.limit === 0（严格数值 0）才是网关自有语义「未开闸」，显「未开启」
      //      （网关自己声明的 0，不是「读不到」）；limit 为 null/undefined/非整数/负数
      //      ＝异形「网关没报 limit」，绝不当作 0（Number(null)=0/Number(undefined)=NaN
      //      的误报陷阱），退 ② 链；
      //   ② 一次性 capabilities 快照（S-4）兜底：报闸未开启显「未开启」、报闸开启显
      //      max_concurrency；
      //   ③ 两者皆无 → 诚实标「闸状态未知」，绝不显「观测过期」——网关自己的闸态不该
      //      被说成「观测过期/不知道」。
      // H-1（QA 验收黄项·主理裁补 2026-12-21）：限值链不再把「网关没报 limit」误报成
      // 「未开启」——有效限值判定收进 hasLimit()，异形值一律走退链而非谎报 0。
      const capGate = (capsSnap && capsSnap.capacity && capsSnap.capacity.admission_gate) || null;
      const hasLimit = (v) => typeof v === "number" && Number.isInteger(v) && v > 0;
      let lim;
      if (gate && gate.limit === 0) {
        lim = "未开启";                       // 严格数值 0＝网关自 decl「未开闸」
      } else if (gate && hasLimit(gate.limit)) {
        lim = fmt(gate.limit);                // 有效正整数＝显真值
      } else if (capGate && capGate.enabled === false) {
        lim = "未开启";                       // gate 异形/缺席 → caps 快照兜底
      } else if (capGate && hasLimit(capGate.max_concurrency)) {
        lim = fmt(capGate.max_concurrency);
      } else {
        lim = "闸状态未知";                    // 异形「没报 limit」≠「未开启」≠「观测过期」
      }
      let busySeg = "在跑 —";
      if (Array.isArray(slots) && slots.length) {
        const hasState = slots.some((s) => typeof s.state === "string");
        if (hasState) {
          const pre = slots.filter((s) => s.state === "prefill").length;
          const dec = slots.filter((s) => s.state === "decoding").length;
          busySeg = `读取 ${fmt(pre)} · 生成 ${fmt(dec)}`;
        } else {
          busySeg = `运行 ${fmt(slots.filter((s) => s.is_processing).length)}`;
        }
      } else if (m && m.live && m.live.state) {
        // /slots 不可得时退聚合口径：live 汇总（单跑语义，不谎报多槽）
        const st = m.live.state;
        busySeg = (st === "reading" || st === "generating") ? "运行 1" : "运行 0";
      }
      gateEl.textContent = `最大并发 ${lim} · ${busySeg} · 闸排队 ${gate ? fmt(gwQ) : "—"} · 引擎排队 ${fmt(engQ)}`;
    }
    $("state-label").textContent = label;
    $("state-detail").textContent = detail;
    $("state-bar").style.width = `${pct}%`;
  }

  // ================= Speed card（/metrics；固定卡，常驻） =================
  function renderSpeed(m) {
    const host = $("metrics");
    if (!host) return;
    const live = (m && m.live) || {}, totals = (m && m.totals) || null;
    const requests = (m && m.requests) || [];
    const last = requests[0];
    const id = "card-speed";
    ensure(host, id, cardHtml(id, "fixed", "速度", { icon: "gauge", speed: true }));
    const avgDecode = totals && totals.decode_ms > 0 && totals.output_tokens > 0
      ? totals.output_tokens / (totals.decode_ms / 1000) : null;
    const readTokens = totals ? (totals.prompt_tokens || 0) - (totals.reused || 0) : 0;
    const avgPrefill = totals && totals.prompt_ms > 0 && readTokens > 0
      ? readTokens / (totals.prompt_ms / 1000) : null;
    const speed = live.state === "generating" ? live.tok_s
      : avgDecode != null ? avgDecode : last ? last.decode_tok_s : null;
    const prefill = live.state !== "idle" ? live.prefill_tok_s_mean
      : avgPrefill != null ? avgPrefill
      : last && last.prompt_ms > 0 ? Math.max(0, (last.prompt_tokens || 0) - (last.reused || 0)) / (last.prompt_ms / 1000) : null;
    const v = $(id + "-v");
    if (v) v.innerHTML = speed == null ? "\u2013" : `${fmt(speed, 1)}<small>t/s</small>`;
    // 波形两线颜色：主线=accent，预填充线=accent 混黑 65%（见 .speed-prefill）——图例走 CSS 类，随主题取色
    const subD = $(id + "-s");
    if (subD) subD.innerHTML = swc("mx-sw--decode") + (live.state === "generating" ? "解码 · 当前" : avgDecode != null ? "解码 · 本次运行均值" : last ? "解码 · 上一次请求" : "解码");
    const pv = $(id + "-pv");
    if (pv) pv.innerHTML = prefill == null ? "\u2013" : `${fmt(prefill)}<small>t/s</small>`;
    const subP = $(id + "-ps");
    if (subP) subP.innerHTML = swc("mx-sw--prefill") + (live.state === "reading" ? "预填充 · 当前" : live.state === "generating" ? "预填充 · 本次请求" : avgPrefill != null ? "预填充 · 本次运行均值" : last ? "预填充 · 上一次请求" : "预填充");
    // 波形优先用引擎侧 history（与官方页同源同曲线），没有就本地攒
    const h = (m && m.history) || {};
    const sp = $(id + "-sp");
    if (sp) {
      const speedSeries = Array.isArray(h.tok_s) && h.tok_s.length ? h.tok_s : push(hist.speed, speed);
      drawSpark(sp, speedSeries);
      const g2 = $(id + "-sp2");
      if (g2) drawSpark(g2, Array.isArray(h.prefill_tok_s_mean) && h.prefill_tok_s_mean.length ? h.prefill_tok_s_mean : push(hist.prefill, prefill));
    }
  }

  // CPU 卡：/metrics hardware.cpu 有就画、没有就移除（ext.json 采不到 CPU）。
  // 多插槽 CPU（hardware.cpu_sockets 为 >1 的数组时）：同一张卡、版式同速度卡——
  // 左右各一组贴边读数（左=第一插槽，右=末插槽），波形两线一插槽一条，不开第二张卡。
  function renderCpu(m, ext) {
    const host = $("metrics");
    if (!host) return;
    const hw = (m && m.hardware) || {};
    const st = (m && m.hardware_static) || {};
    const seen = new Set();
    const socks = Array.isArray(hw.cpu_sockets) && hw.cpu_sockets.length > 1 ? hw.cpu_sockets : null;
    // 标题 = CPU · 型号（/ext.json cpu_name，静态读一次；采不到就保持光 "CPU"，不编名字）。
    // ensure 只在卡片首建时写标题，ext.json 可能晚于 /metrics 到——label 节点每拍幂等刷新。
    const cpuLabel = "CPU" + (ext && ext.cpu_name ? ` · ${esc(ext.cpu_name)}` : "");
    const setCpuTitle = (el) => {
      const lt = el && el.querySelector ? el.querySelector(".mx-label-t") : null;
      if (lt && lt.innerHTML !== cpuLabel) lt.innerHTML = cpuLabel;
    };
    if (socks) {
      const id = "card-cpu";
      seen.add(id);
      setCpuTitle(ensure(host, id, cardHtml(id, "cpu", cpuLabel, { icon: "cpu", tone: "info", speed: true })));
      const n = socks.length - 1;
      const v1 = $(id + "-v"), v2 = $(id + "-pv");
      if (v1) v1.innerHTML = `${fmt(socks[0])}<small>%</small>`;
      if (v2) v2.innerHTML = `${fmt(socks[n])}<small>%</small>`;
      const sstats = Array.isArray(st.cpu_socket_stats) ? st.cpu_socket_stats : [];
      const subOf = (i) => {
        const s = sstats[i] || {};
        return `CPU ${i + 1}` + (s.cores ? ` · ${s.cores} 核${s.threads ? " / " + s.threads + " 线程" : ""}` : "");
      };
      // 图例短线与左右两条波形同色：左线=accent 主色，右线=accent 加深（.speed-prefill）
      const sd1 = $(id + "-s"), sd2 = $(id + "-ps");
      if (sd1) sd1.innerHTML = swc("mx-sw--cpu1") + subOf(0);
      if (sd2) sd2.innerHTML = swc("mx-sw--cpu2") + subOf(n) + (socks.length > 2 ? ` （共 ${socks.length} 插槽，显示首末）` : "");
      // 波形：历史按插槽分桶（引擎 history 若给 cpu_sockets 数组的数组则优先）
      const h = (m && m.history) || {};
      const hs = Array.isArray(h.cpu_sockets) ? h.cpu_sockets : null;
      if (!hist.cpuSock) hist.cpuSock = {};
      const sp = $(id + "-sp");
      if (sp) {
        drawSpark(sp, hs && hs[0] && hs[0].length ? hs[0] : push(hist.cpuSock[0] || (hist.cpuSock[0] = []), socks[0]), 100);
        const g2 = $(id + "-sp2");
        if (g2) drawSpark(g2, hs && hs[n] && hs[n].length ? hs[n] : push(hist.cpuSock[n] || (hist.cpuSock[n] = []), socks[n]), 100);
      }
    } else if (hw.cpu != null) {
      const id = "card-cpu";
      seen.add(id);
      setCpuTitle(ensure(host, id, cardHtml(id, "cpu", cpuLabel, { icon: "cpu", tone: "info" })));
      const v = $(id + "-v");
      // 大数字后跟实时主频（/ext.json cpu_mhz＝PDH % Processor Performance × 基准频率，
      // 与任务管理器"速度"同源；注册表 ~MHz 在 Win11 钉死基准，已废，2026-11-17）
      if (v) {
        const mhz = ext && ext.cpu_mhz;
        v.innerHTML = `${fmt(hw.cpu)}<small>%</small>` +
          (mhz ? ` <small>${fmt(mhz / 1000, 2)}<small> GHz</small></small>` : "");
      }
      // 单插槽也要图例：短线=波形主色，后跟规格文字
      const sub1 = $(id + "-s");
      if (sub1) sub1.innerHTML = swc("mx-sw--cpu1") + (st.threads ? `${st.cores ? st.cores + " 核 · " : ""}${st.threads} 线程` : "整机");
      const h = (m && m.history) || {};
      const sp = $(id + "-sp");
      if (sp) drawSpark(sp, Array.isArray(h.cpu) && h.cpu.length ? h.cpu : push(hist.cpu, hw.cpu), 100);
    }
    pruneSection(host, "cpu", seen);
  }

  // ================= PCIe 卡：每卡一条实时线路波形（11-16 四稿修订） =================
  // 数据主源 /ext.json：每卡 pcie_rx_mb/pcie_tx_mb（nvidia-smi dmon -s t，
  // 与 gpu_sample 同 tick 按枚举序配对 uuid）；链路 Gen/宽度进图例，
  // 纯文字、不告警——本机 ×8 是稳态正常值（7950X 平台双卡各 8 lane）。
  // 引擎 /metrics 的 gpu_pcie_rx_mb 只描述引擎所用那张卡，作为额外的
  // 「引擎侧实测」一条并入同一张图，与每卡线互补。
  function renderPcie(ext, m) {
    const host = $("metrics");
    if (!host) return;
    const hw = (m && m.hardware) || {};
    const id = "card-pcie";
    ensure(host, id, cardHtml(id, "fixed", "PCIe 线路", { icon: "link", tone: "info" }));
    const gpus = (ext && ext.gpus) || [];
    const supported = ext ? ext.pcie_txrx_supported : null;

    // 历史按 uuid 每卡分桶（身份契约不变）；INTK-0078：图上同时画出全部卡
    // 的线条（每卡一条、按枚举序取色，缺数补 0 = 平线常驻），不随读数有无动态增删。
    // INTK-0079：数据源优先后端 pcie_hist（GPU 拍 2s 节拍，与 util 历史同族）；
    // 后端旧版无该键才回退本地 hist.pcie push。常驻线语义零动，只换数据源。
    const bh = (ext && ext.pcie_hist) || null;
    if (!bh) {
      gpus.forEach((g) => {
        const uid = g.uuid || "name:" + (g.name || "gpu" + g.index);
        push(hist.pcie[uid] || (hist.pcie[uid] = []), g.pcie_rx_mb);
      });
    }
    const seen = new Set(gpus.map((g) => g.uuid || "name:" + (g.name || "gpu" + g.index)));
    for (const uid of Object.keys(hist.pcie)) {
      if (!seen.has(uid)) delete hist.pcie[uid];
    }

    // 领先者 = 本轮读速最大的卡（并列取序前）
    let lead = null;
    for (const g of gpus) {
      const rx = g.pcie_rx_mb || 0;
      if (!lead || rx > (lead.pcie_rx_mb || 0)) lead = g;
    }
    const leadColor = lead ? SERIES_COLORS[Math.max(0, gpus.indexOf(lead)) % SERIES_COLORS.length]
      : SERIES_COLORS[0];

    const v = $(id + "-v");
    if (v) {
      const rx = lead ? (lead.pcie_rx_mb || 0) : 0;
      // 大数字后跟该领先线路的实际链路：Gen几 ×几（nvidia-smi 每卡上报，
      // 实测链路而非额定上限；上限在图例小字里对照）
      const link = lead && lead.pcie_gen != null && lead.pcie_width != null
        ? ` <small>Gen${parseInt(lead.pcie_gen, 10)} ×${parseInt(lead.pcie_width, 10)}</small>` : "";
      v.innerHTML = supported === false || !lead ? "\u2013"
        : `${fmt(rx, rx < 10 ? 1 : 0)}<small> MB/s</small>` + link;
    }
    // 小字固定两行：第一行=固定文案"当前最高读速"；第二行=图例色块+显卡名。
    // 大数字本身就是该领先线路的即时速度，不再重复写数值/卡名。
    const sub = $(id + "-s");
    if (sub) {
      if (supported === false) sub.textContent = "这台机器的 nvidia-smi 不支持每卡 PCIe 吞吐采样（dmon -s t 无输出）";
      else if (!lead) sub.textContent = "暂无显卡数据";
      else sub.innerHTML = `当前最高读速<br>${sw(leadColor)}${esc(String(lead.name || "").replace(/^NVIDIA\s+/i, ""))}`;
    }

    // 全插槽线条常驻：每张在页 GPU 各画一条历史波形，颜色按枚举序固定取
    // SERIES_COLORS（与图例/领先色块同一取色式），卡数变化时 built 判据自动重建。
    const sp = $(id + "-sp");
    const series = gpus.map((g, i) => {
      const uid = g.uuid || "name:" + (g.name || "gpu" + g.index);
      const hv = bh && Array.isArray(bh[uid]) ? bh[uid] : (hist.pcie[uid] || []);
      return { uid, color: SERIES_COLORS[i % SERIES_COLORS.length], values: hv };
    });
    const built = !!sp && sp.querySelectorAll(".mline").length === series.length;
    if (sp) sp.style.color = series.length ? series[0].color : "";
    drawMultiSpark(sp, series, built);

    // 图例区已并入小字第二行，卡片不再单独列图例
    const lg = $(id + "-lg");
    if (lg) lg.innerHTML = "";
  }
  // ================= GPU cards（/ext.json，按 uuid 绑定，index 仅展示） =================
  function renderGpus(data) {
    const host = $("metrics");
    if (!host) return;
    const gpus = data.gpus || [];
    const seen = new Set();
    for (const g of gpus) {
      const uid = g.uuid || "name:" + (g.name || "gpu" + g.index);
      const id = domId("gpu", uid);
      seen.add(id);
      const shortName = String(g.name || ("GPU " + g.index)).replace(/^NVIDIA\s+/i, "");
      // 序号在名称前（与磁盘卡 #N 同款）；编号从 1 起，槽位号会漂仅作对照、不作为身份
      const label = `<span class="muted" title="槽位号会漂，仅供对照，不作为身份">#${esc(g.index + 1)}</span> ${esc(shortName)}`;
      // 图标走 cardHtml 的 opts.icon（与其他卡同一路径）；label 里不再自带图标，
      // 否则骨架的默认图标 + 自带图标 = 双图标，视觉上显卡图标偏右
      // INTK-0075 追加直修（用户裁定 2026-12-06 二更）：显卡卡不走「两列各挂 sub」形制——
      // 大字行两列（-v／-pv，参考速度卡），明细小字＝卡级通栏单行（splitSub:false → -s 提出两列），
      // 右列下方无任何标签/占位（「显存」二字彻底不存在）。
      // 三更（用户裁定 2026-12-06 20:1x）：模式徽章回大字行原位（原始 GPUSPLIT 内联形制＝小字区
      // 版式零动）；1920 宽度冲突在小字区之外用徽章自身收字解决（css gpu 作用域一条，实测腾 ~18px）
      ensure(host, id, cardHtml(id, "gpu", label, { icon: "gpu", splitValue: true, splitSub: false }));
      // 大数字后缀：保留 % 单位，去掉 "SM"；运行模式徽章内联大数字之后（原始形制恢复）
      const v = $(id + "-v");
      if (v) v.innerHTML = `${fmt(g.util)}<small>%</small>` +
        (g.mode ? ` <span class="st-badge" style="height:20px">${esc(g.mode)}</span>` : "");
      const pv = $(id + "-pv");
      if (pv) pv.innerHTML = (g.mem_used_mib != null && g.mem_total_mib) ? `${(g.mem_used_mib / 1024).toFixed(1)}<small> / ${(g.mem_total_mib / 1024).toFixed(0)} GB</small>` : "\u2013";
      const parts = [];
      if (g.mem_util != null) parts.push("显存利用率 " + fmt(g.mem_util) + "%");
      if (g.enc_util != null) parts.push("编码 " + fmt(g.enc_util) + "%");
      if (g.dec_util != null) parts.push("解码 " + fmt(g.dec_util) + "%");
      if (g.temp != null) parts.push(fmt(g.temp) + "°C");
      if (g.power != null) parts.push(fmt(g.power) + (g.power_limit ? "/" + fmt(g.power_limit) : "") + " W");
      if (g.sm_clock != null) parts.push(fmt(g.sm_clock) + " MHz");
      // 每卡 PCIe 链路：中性信息（用户口径 11-16 四稿修订：本机 ×8 就是
      // 稳态正常值，不做任何告警标记）。空闲时链路自动降代显示 Gen1 也属正常。
      if (g.pcie_gen != null)
        parts.push(`PCIe Gen${g.pcie_gen} ×${fmt(g.pcie_width)}`);
      // 三更（用户裁定 2026-12-06 20:1x）：小字区＝纯通栏明细，任何元素不得挂入
      //（二更把徽章挪此＝把通栏变相改双栏＝违已裁边界）；徽章回大字行原位
      setSub(id + "-s", parts.join(" · "));
      // INTK-0079：波形优先吃后端 gpu_hist[uid]（与速度卡吃引擎 history 同族），
      // 后端旧版无该键才回退本地 hist.gpus push（回退面沿例补 0）
      const bh = (data.gpu_hist || {})[uid];
      drawSpark($(id + "-sp"), Array.isArray(bh) && bh.length ? bh
        : push(hist.gpus[uid] || (hist.gpus[uid] = []), g.util), 100);
    }
    pruneSection(host, "gpu", seen);
    // uuid 消失：一并清掉波形历史，重新插卡不串历史
    for (const uid of Object.keys(hist.gpus)) {
      if (!gpus.some((g) => (g.uuid || "name:" + (g.name || "gpu" + g.index)) === uid)) delete hist.gpus[uid];
    }
    if (!gpus.length) {
      noteOnce(host, "gpu-note", '<p class="muted" id="gpu-note" style="grid-column:1/-1">没有显卡数据（这台机器没有 nvidia-smi 或驱动未装；记账不受影响）</p>');
    } else if ($("gpu-note")) $("gpu-note").remove();
  }

  // ================= RAM card（/ext.json，含 swap；固定卡） =================
  function renderRam(data) {
    const host = $("metrics");
    if (!host) return;
    if (data.ram) {
      const id = "card-ram";
      ensure(host, id, cardHtml(id, "fixed", "系统内存", { icon: "memory" }));
      const v = $(id + "-v");
      if (v) v.innerHTML = `${(data.ram.used / GIB).toFixed(1)}<small>GB</small>`;
      const parts = ["共 " + (data.ram.total / GIB).toFixed(1) + " GB"];
      if (data.swap && data.swap.total)
        parts.push("交换 " + (data.swap.used / GIB).toFixed(1) + " / " + (data.swap.total / GIB).toFixed(1) + " GB");
      setSub(id + "-s", parts.join(" · "));
      drawSpark($(id + "-sp"), push(hist.ram, data.ram.used), data.ram.total);
      if ($("ram-note")) $("ram-note").remove();
    } else {
      const el = document.getElementById("card-ram");
      if (el) el.remove();
      noteOnce(host, "ram-note", '<p class="muted" id="ram-note" style="grid-column:1/-1">没有内存数据（这台机器的 Python 没装 psutil；记账不受影响）</p>');
    }
  }

  // ================= 网关排队闸：已并入顶部模型状态卡（2026-11-19 人类口径） =================
  // 独立「等待中」卡信息量过低，撤销。两条队列（网关闸 gate.queued / 引擎
  // live.queued）的计数与来源区分都在 renderState 的排队徽标＋标签行承载。
  // 旧版在岗页缓存里的 card-gate 残留由下面 prune 清除；OPS-1206-MONFE S-5
  // 的会话差分曲线卡未经人类界面裁定，2026-12-07 人类裁定撤销——gate 区零豁免，
  // 在岗页缓存里的任何 gate 区残留均由 prune 清除。
  function pruneStaleGateCard() {
    pruneSection($("metrics"), "gate", new Set());
  }

  // ================= 每物理硬盘卡（/ext.json；读=绿 写=橙，波形双色） =================
  const RW_DOWN = "#10b981";   // 读 / 下行
  const RW_UP = "#f59e0b";     // 写 / 上行
  const sw = (c) => `<i class="mx-sw" style="background:${c}"></i>`;
  function drawDualSpark(el, aVals, bVals, ca, cb) {
    const built = !!el && el.querySelectorAll(".mline").length === 2;
    drawMultiSpark(el, [
      { uid: "a", color: ca, values: aVals },
      { uid: "b", color: cb, values: bVals },
    ], built);
  }
  function renderDisks(data) {
    const host = $("metrics");
    if (!host) return;
    const disks = data.disks || [];
    const seen = new Set();
    for (const d of disks) {
      const id = domId("disk", "disk" + d.number);
      seen.add(id);
      // 标题行 = 编号 + 盘符 + 型号 + 容量（如 #1 C: HS-SSD-CC700 2048G · 1.9 TB）
      const head = [`#${d.number + 1}`];
      if (d.drives) head.push(String(d.drives).split(",").map((x) => x.trim().toUpperCase()).join(" "));
      if (d.model) head.push(d.model.length > 24 ? d.model.slice(0, 23) + "…" : d.model);
      const size = gibText(d.size);
      const title = head.join(" ") + (size ? " · " + size : "");
      ensure(host, id, cardHtml(id, "disk", esc(title), { icon: "disk", tone: "info" }));
      // 大数字后跟规格徽章（NVMe SSD 等），代码样式包装，同显卡运行模式徽章
      const spec = d.bus ? String(d.bus).replace(/^Disk\s*\d+\s*·\s*/, "") : "";
      const v = $(id + "-v");
      if (v) {
        const p = rateParts(d.read_mb);
        v.innerHTML = p[0] + `<small>${p[1]}</small>` +
          (spec ? ` <span class="st-badge" style="height:20px">${esc(spec)}</span>` : "");
      }
      // 读/写两行都放到大数字下面（各带短线图例）
      const sub = $(id + "-s");
      if (sub) sub.innerHTML = `${sw(RW_DOWN)}读 ${rateParts(d.read_mb).join(" ")}` +
        `<br>${sw(RW_UP)}写 ${rateParts(d.write_mb).join(" ")}`;
      const hr = hist.disks[d.number] || (hist.disks[d.number] = []);
      const hw_ = hist.diskW[d.number] || (hist.diskW[d.number] = []);
      drawDualSpark($(id + "-sp"), push(hr, d.read_mb), push(hw_, d.write_mb), RW_DOWN, RW_UP);
    }
    pruneSection(host, "disk", seen);
  }

  // ================= 每已连接网卡卡 + 底部合计行（/ext.json；下行=绿 上行=橙） =================
  function renderNet(data) {
    const host = $("metrics");
    if (!host) return;
    const adapters = (data.net || []).filter((a) => a.connected);
    const seen = new Set();
    for (const a of adapters) {
      const id = domId("net", a.name);
      seen.add(id);
      // 标题行：无线网卡就叫"无线网卡"；有线用适配器真名。规格徽章只保留"有线"，无线不出徽章
      const label = a.kind === "wifi" ? "无线网卡" : esc(a.name);
      ensure(host, id, cardHtml(id, "net", label, { icon: "link", tone: "info" }));
      const badge = a.kind === "wired" ? "有线" : "";
      const v = $(id + "-v");
      if (v) {
        const p = rateParts(a.down_mb);
        v.innerHTML = p[0] + `<small>${p[1]}</small>` +
          (badge ? ` <span class="st-badge" style="height:20px">${esc(badge)}</span>` : "");
      }
      // 下行/上行两行都放到大数字下面（各带短线图例）
      const subN = $(id + "-s");
      if (subN) subN.innerHTML = `${sw(RW_DOWN)}下行 ${a.down_mb != null ? rateParts(a.down_mb).join(" ") : "\u2013"}` +
        `<br>${sw(RW_UP)}上行 ${a.up_mb != null ? rateParts(a.up_mb).join(" ") : "\u2013"}`;
      const hd = hist.net[a.name] || (hist.net[a.name] = []);
      const hu = hist.netUp[a.name] || (hist.netUp[a.name] = []);
      drawDualSpark($(id + "-sp"), push(hd, a.down_mb), push(hu, a.up_mb), RW_DOWN, RW_UP);
    }
    pruneSection(host, "net", seen);
    // 「网卡合计」独立行撤销（2026-11-19 人类口径：独立低信息量块不留，
    // 每网卡卡已带下行/上行明细）；只在没有任何已连接网卡数据时留一条状态提示。
    const nx = $("mx-note");
    if (nx) nx.remove();
    if (!adapters.length) {
      host.insertAdjacentHTML("beforeend",
        '<div id="mx-note" data-mx-section="net" class="muted">网卡 · 没有已连接的网卡数据（psutil 缺失或都未连接）</div>');
    }
  }

  // ================= 插件申报段卡（/ext.json plugin_sections，TK-UNIGW-OBS S-3） =================
  // 声明驱动通用渲染腿：段来自内核观察容器（plugin_sections 数组），每段按
  // render_hint 走既有组件骨架——"metric-card" 用 cardHtml 单值骨架，
  // "multi-sparkline" 同样先落骨架（多序列数据面由段内声明字段通用展示）。
  // 值列＝段内除元数据（plugin_id/section_id/render_hint/source/
  // shape_policy_ref）外的字段逐行通用展示＝零解析语义＝本腿零域字段名硬编码
  // 分支（切缝④前端镜像钉）。空数组＝零渲染＝现势逐字节对等。
  // 节名 "plugin"＝pruneSection 节隔离天然覆盖（申报消失即整节清退）。
  // rev-OBSFACE（TK-UNIGW-OBSFACE-20261215-1 S-5）＝PLUGIN_META 随滚
  // source_face（契约 v3 段元数据键＝门内只读路路径面值＝渲染腿的取数指针
  // 不是业务字段＝入元数据族不当值列渲染＝与容器 SECTION_META_KEYS 同势）。
  const PLUGIN_META = ["plugin_id", "section_id", "render_hint", "source", "shape_policy_ref", "source_face",
    "value_key", "value_unit"];
  // rev-PLUGSEM（TK-MON-PLUGSEM-20261222-1）＝插件卡「语义误读」直修：fetch-frame
  // 通用腿原先无条件把响应 JSON 的**首个有限数值标量**塞进主数值位并套 rateParts()
  // （＝MB/s 速率语义格式化器）。该腿取数面是混合结构（布尔/字符串/Unix 秒级时间戳/
  // 实例计数），首数值标量恰为时间戳/计数时即被当速率渲染＝用户截图的荒谬面值
  // （server_time→「1755777.27 GB/s」、instances_total→「3.0 MB/s」）。
  // 修法＝声明驱动（甲案）：段可携两枚可选展示元数据键——
  //   value_key ＝ 指名主数值位取哪个键（键名面值＝申报面词汇＝内核零解释）；
  //   value_unit＝ 指名该值的单位语义（三枚内核词汇 rate／count／none，
  //                其余面值原样透出为小字；零声明＝现势序不变）。
  // 零值键声明＝现势行为逐字不变（向后兼容超集）；键在场但值缺位/非有限＝主数值位
  // en-dash 缺位律（**不**降级去嗅探别的键＝宁缺勿误读）。两腿同规则（禁语义分叉）。
  // 主数值位格式化＝声明在场所唯一入口（单位面值零语义解释＝K-6 镜像律：
  // rate（MB/s 速率·沿用 rateParts 千进位）／count（计数·小字「个」）／
  // none（原样数无单位）；其余面值＝原样透出的单位小字）。
  function mainValueHtml(x, unit) {
    if (unit === "rate") {
      const p = rateParts(x);
      return p[0] + (p[1] ? `<small>${p[1]}</small>` : "");
    }
    if (unit === "count") return `${fmt(x)}<small>个</small>`;
    return fmt(x) + (unit ? `<small>${esc(unit)}</small>` : "");
  }
  // 声明面取值＝按声明键直读，零嗅探零降级（缺位不猜律）。
  // 三值返回＝{kind:"num", value} | {kind:"len", length} | {kind:"none"}：
  //   声明键命中有限数值标量＝num；命中纯数值数组＝len（条目计数＝与零声明序
  //   的数组臂同义）；缺键/非有限/结构化对象＝none（主数值位 en-dash，禁降级）。
  // 布尔标量＝例外可渲（kind:"bool"）：布尔无速率量纲＝直出真面字面值，零误读
  //   风险；字符串标量仍永不入主数值位（沿 rev-FRAMENAN 判词1＝只入 sub 明细行）。
  function declaredValue(box, key) {
    // rev-PLUGCARD 随修：box 空值守卫（点路径臂缺段下钻＝dotRead 返
    // undefined 入参＝禁炸＝缺位不猜律同族＝宁缺勿误读）。
    if (box == null || typeof box !== "object") return { kind: "none" };
    if (typeof key !== "string" || !key.trim() || !(key in box)) return { kind: "none" };
    const val = box[key];
    if (Array.isArray(val)) {
      return val.length && val.every((x) => typeof x === "number")
        ? { kind: "len", length: val.length } : { kind: "none" };
    }
    if (val == null || typeof val === "object") return { kind: "none" };
    if (typeof val === "boolean") return { kind: "bool", value: val };
    const x = Number(val);
    return Number.isFinite(x) ? { kind: "num", value: x } : { kind: "none" };
  }
  // 取值序（单点＝fetch-frame 腿与元数据腿共用＝零语义分叉）：
  //   ①声明面（value_key 在场）＝按名直读，值不可用即 en-dash（禁降级嗅探）；
  //   ②零声明＝现势序：首个有限数值标量→数值数组降级计数→en-dash。
  function pluginMainValue(box, sec, scalars, arrays) {
    if (sec && typeof sec.value_key === "string" && sec.value_key.trim()) {
      const got = declaredValue(box, sec.value_key);
      if (got.kind === "num") return mainValueHtml(got.value, sec.value_unit);
      if (got.kind === "len") return fmt(got.length);
      if (got.kind === "bool") return String(got.value);
      return "\u2013";
    }
    const numPair = scalars.find(([, val]) => typeof val === "number" && Number.isFinite(val));
    if (numPair) {
      const p = rateParts(numPair[1]);
      return p[0] + (p[1] ? `<small>${p[1]}</small>` : "");
    }
    if (arrays.length) return fmt(arrays[0].length);
    return "\u2013";
  }
  // rev-PLUGCARD（TK-MON-PLUGCARD-20261222-1）＝点路径直读腿（申报面词汇
  // ＝内核零解释）：键含 "." 时逐段下钻（gateway.listen＝d.gateway.listen），
  // 缺段/坏形＝undefined＝调用方缺位律（禁降级嗅探）。顶层键零 "."＝原样直读。
  function dotRead(obj, key) {
    if (!obj || typeof obj !== "object") return undefined;
    if (typeof key !== "string" || !key) return undefined;
    if (key.indexOf(".") < 0) return obj[key];
    let cur = obj;
    for (const seg of key.split(".")) {
      if (cur == null || typeof cur !== "object") return undefined;
      cur = cur[seg];
    }
    return cur;
  }
  // rev-PLUGCARD（TK-MON-PLUGCARD-20261222-1）＝三元组端口位跨面旁路预取腿
  // （票 §2.3 白纸点名＝跨面取数只挂副行端口一位）：段携 sub_port_byp
  // （旁路面面值＝申报面词汇＝内核零解释）且三元组 port 行携
  // sub_port_key（键名面值＝申报面词汇＝点路径经 dotRead 逐段下钻）时，
  // 经同口旁路 GET 该面按该键直读，rpartition(":") 端口段直渲；旁路失败/
  // 键缺位/坏形＝null＝端口位如实标缺（缺位不猜律＝B4/B9）。主数值位仍纯
  // source_face 单面＝跨面取数零染主值。
  async function fetchPortByp(face, key, signal, headers) {
    try {
      const r = await fetch(face, { cache: "no-store", signal, headers });
      if (!r.ok) return null;
      const d = await r.json();
      const raw = dotRead(d, key);
      const listen = typeof raw === "string" ? raw : "";
      // 端口段＝最后一段 ":" 之后（rpartition(":") 同义＝IPv6/多冒号
      // hosts 稳＝票面 §2.2 端口段推导律的 JS 腿形制；无 ":"＝整串非端口
      // ＝坏形＝null＝缺位如实。
      const ci = listen.lastIndexOf(":");
      const seg = ci >= 0 ? listen.slice(ci + 1) : "";
      const p = Number(seg);
      return seg !== "" && Number.isFinite(p) ? p : null;
    } catch (e) {
      return null;                          // 旁路失败＝端口位标缺不猜（fail-soft 只坏本卡端口位）
    }
  }
  // fetch-frame 取数腿（通用组件＝声明驱动：段携 source_face＝门内只读路
  // 路径面值→本腿经同口（8080，凭据沿监视页现制 apiKey）自取 JSON→标量/
  // 数组通用渲染（复用 scalars/arrays 腿规则）＝零段名字面分支＝前端镜像钉
  // （本腿内零域字段名/零域段名字面值）。取数失败＝该卡一行 unavailable＝
  // fail-soft 不拖整页（异步回填只触本卡）。
  async function fillFrameCard(id, face, sec) {
    const controller = new AbortController();
    const timer = setTimeout(() => controller.abort(), 2500);
    try {
      const headers = {};
      if (apiKey) headers.Authorization = "Bearer " + apiKey;
      const r = await fetch(face, { cache: "no-store", signal: controller.signal, headers });
      if (!r.ok) throw new Error("HTTP " + r.status);
      const d = await r.json();
      const box = (d && typeof d === "object" && !Array.isArray(d)) ? d : {};
      const scalars = [];
      const arrays = [];
      for (const k of Object.keys(box)) {
        const val = box[k];
        if (Array.isArray(val)) {
          if (val.length && val.every((x) => typeof x === "number")) arrays.push(val);
        } else if (val != null && typeof val !== "object") {
          scalars.push([k, val]);
        }
      }
      const v = $(id + "-v");
      if (v) {
        // rev-FRAMENAN（判词1）取值序＋rev-PLUGSEM 声明臂＝单点 pluginMainValue
        // （①声明 value_key 在场→按名直读·值不可用即 en-dash 禁降级嗅探；
        // ②零声明＝现势序：首个有限数值标量→数值数组降级条目计数→en-dash）。
        // 字符串/布尔标量永不入主数值位＝只入下方 sub 明细行（现腿零改）。
        v.innerHTML = pluginMainValue(box, sec, scalars, arrays);
      }
      const sub = $(id + "-s");
      if (sub) {
        const lines = [];
        // rev-PLUGCARD（TK-MON-PLUGCARD-20261222-1）＝副行「三元组键序臂」：
        // 段携 sub_rows（三元组行序＝申报面词汇＝内核零解释只查形状）时副行
        // 只按写死行序渲三元组行（专注性钉＝零混入通用腿＝/ext.json 混装面
        // 的 ram/gpu 硬件键零混入＝B7）。每行＝{key, value}：
        //   value 在场＝静态声明如实标（面值取申报面＝禁嗅探禁编造：
        //   如 status-mmd 的 max_concurrency 1＝实例级串行静态上限恒标）；
        //   value 缺位＝按 key 直读 source_face 同源面（declaredValue 同族
        //   取值律＝缺位不猜：键缺位/非有限＝如实标缺＝B4）。
        // 跨面端口位（portByp）＝本腿内旁路自取（sec.sub_port_byp 旁路面
        // 面值）＋拍内幂等缓存 sec.__portByp（数字＝直渲／null＝如实标缺）
        // ＝主数值位仍纯 source_face 单面。零声明＝现势序逐字不变
        // （向后兼容超集＝PLUGSEM 同款纪律）。
        if (sec && Array.isArray(sec.sub_rows) && sec.sub_rows.length) {
          // 端口位跨面旁路＝本腿内自取（段携 sub_port_byp 旁路面面值＋port 行
          // 携 sub_port_key 键名面值＝皆申报面词汇）：拍内幂等缓存
          // sec.__portByp（数字＝直渲／null＝如实标缺＝缺位不猜＝B4）。
          let portByp = sec.__portByp;
          if (portByp === undefined
              && typeof sec.sub_port_byp === "string" && sec.sub_port_byp.trim()
              && sec.sub_rows.some((r) => r && r.key === "port"
                  && typeof r.sub_port_key === "string" && r.sub_port_key.trim())) {
            const pk = sec.sub_rows.find((r) => r && r.key === "port").sub_port_key.trim();
            portByp = await fetchPortByp(sec.sub_port_byp.trim(), pk,
                                         controller.signal, headers);
            sec.__portByp = portByp;        // 本拍已取＝重复渲染零再取（拍内幂等）
          }
          for (const row of sec.sub_rows) {
            if (!row || typeof row !== "object"
                || typeof row.key !== "string" || !row.key.trim()) continue;
            const k = row.key;
            // rev-SYMCARDS（TK-MON-PLUGCARD-SYMCARDS-20261223-1 §②-5）＝行级
            // label 直出（申报面词汇零解释）：对象标签面值随键行前置直出＝
            // 形制「label 键 值」；label 不改变任何既有取值分支（纯渲染色
            // 前缀修饰）。
            const lbl = (typeof row.label === "string" && row.label.trim())
              ? esc(row.label) + " " : "";
            if ("value" in row && row.value !== null && row.value !== undefined
                && typeof row.value !== "object") {
              // 静态声明如实标＝申报面值直渲（禁嗅探禁编造＝与 B4 端口读数
              // 缺位律不同族：并发是申报声明恒为面值，端口是读数键缺位须标缺）
              lines.push(`${lbl}${esc(k)} ${esc(String(row.value))}`);
              continue;
            }
            // port 行＝跨面旁路位（sub_port_key 已随上方预取）；其余键＝
            // source_face 同源面直读（declaredValue 同族律＝缺位不猜）；
            // box 在场＝点路径直读臂（/ext.json 的 gate 三键在子对象内＝
            // declaredValue 现腿只读顶层＝box 臂闭合票面开放项＝申报面
            // 词汇 gate＝内核零解释）。
            // rev-MON-PLUGCARD-PORTWORD（TK-MON-PLUGCARD-PORTWORD-20261223-1）
            // ＝字符串面值直读臂（申报面词汇零解释）：status-mmd port 位改显
            // MMD 实例端口＝出包腿 port_display 字符串键 "1101/2001/3001"
            // 直读（用户裁 2026-12-23＝不显网关门面端口）；非有限数字面值
            // ＝缺位如实标缺（与 declaredValue 数字臂同缺位律）。
            // rev-SYMCARDS 随滚＝value_kind 取值分支（live/estimate 二值
            // 语义声明）：与无 value_kind 行同走 declaredValue 直读臂＝
            // 取值律零分叉（estimate 与 live 渲染行为现段一致＝差异只在
            // 声明语义册登记）；value_kind 面值本身不入渲染（内核零解释）。
            let got;
            if (k === "port" && typeof row.sub_port_key === "string"
                && row.sub_port_key.trim()) {
              got = (typeof portByp === "number" && Number.isFinite(portByp))
                ? { kind: "num", value: portByp } : { kind: "none" };
            } else if (typeof box[k] === "string" && box[k].trim()
                       && !row.box) {
              got = { kind: "str", value: box[k] };
            } else if (typeof row.box === "string" && row.box.trim()) {
              got = declaredValue(dotRead(box, row.box.trim()), k);
            } else {
              got = declaredValue(box, k);
            }
            if (got.kind === "num" || got.kind === "bool" || got.kind === "str") {
              lines.push(`${lbl}${esc(k)} ${esc(String(got.value))}`);
            } else {
              lines.push(`${lbl}${esc(k)} <span class="muted">缺</span>`);
            }
          }
        } else {
          for (const [k, val] of scalars.slice(0, 4)) {
            lines.push(`${esc(k)} ${esc(String(val))}`);
          }
          for (const arr of arrays.slice(0, 2)) lines.push(`n=${arr.length}`);
        }
        sub.innerHTML = lines.join("<br>");
      }
      const sp = $(id + "-sp");
      if (sp && arrays.length) drawSpark(sp, arrays[0]);
    } catch (e) {
      const sub = $(id + "-s");
      if (sub) sub.innerHTML = '<span class="muted">unavailable</span>';   // fail-soft＝只坏本卡
    } finally {
      clearTimeout(timer);
    }
  }
  function renderPlugins(ext) {
    const host = $("metrics");
    if (!host) return;
    const sections = Array.isArray(ext.plugin_sections) ? ext.plugin_sections : [];
    const seen = new Set();
    for (const sec of sections) {
      if (!sec || typeof sec !== "object" || !sec.section_id) continue;
      const id = domId("plug", String(sec.section_id));
      seen.add(id);
      const label = esc(sec.section_id)
        + (sec.plugin_id ? ` <span class="st-badge" style="height:20px">${esc(sec.plugin_id)}</span>` : "");
      ensure(host, id, cardHtml(id, "plugin", label, { icon: "activity", tone: "info" }));
      // fetch-frame 臂＝组件声明在场且 source_face 非空＝自取 JSON 回填本卡
      // （缺 source_face＝退化为纯元数据卡＝走下面现腿＝契约 v3 缺位律）＝
      // 分支只按内核组件词汇（render_hint 值）＝零段名字面分支（G-O3 机检）。
      if (sec.render_hint === "fetch-frame"
          && typeof sec.source_face === "string" && sec.source_face.trim()) {
        fillFrameCard(id, sec.source_face.trim(), sec);
        continue;
      }
      // 值列＝段内元数据外字段逐行通用展示（标量入值位/明细行，数组只认数值列）。
      const scalars = [];
      const arrays = [];
      for (const k of Object.keys(sec)) {
        if (PLUGIN_META.indexOf(k) >= 0) continue;
        const val = sec[k];
        if (Array.isArray(val)) {
          if (val.length && val.every((x) => typeof x === "number")) arrays.push(val);
        } else if (val != null) {
          scalars.push([k, val]);
        }
      }
      const v = $(id + "-v");
      // rev-FRAMENAN（判词3）＝元数据腿与 fillFrameCard 主数值位同步同规则＝禁两腿语义分叉：
      // rev-PLUGSEM＝两腿同经单点 pluginMainValue（声明 value_key 臂＋零声明现势序），
      // 元数据腿的 box＝段自身（声明键直读＝段内标量字段名面值）。
      if (v) v.innerHTML = pluginMainValue(sec, sec, scalars, arrays);
      const sub = $(id + "-s");
      if (sub) {
        sub.innerHTML = scalars.slice(0, 4)
          .map(([k, val]) => `${esc(k)} ${esc(String(val))}`).join("<br>");
      }
      // 波形腿只随组件声明走（render_hint 值＝观察容器 COMPONENTS 枚举真源
      // 的对读面＝内核词汇面非域字段）：metric-card 取首条数值数组画单线，
      // multi-sparkline 把全部数值数组各画一条彩色线（SERIES_COLORS 现制）。
      const sp = $(id + "-sp");
      if (sp && arrays.length) {
        if (sec.render_hint === "multi-sparkline") {
          drawMultiSpark(sp, arrays.map((vals, i) => ({
            uid: "s" + i, color: SERIES_COLORS[i % SERIES_COLORS.length], values: vals,
          })), false);
        } else {
          drawSpark(sp, arrays[0]);
        }
      }
    }
    pruneSection(host, "plugin", seen);
  }

  // ================= Context fill 环表 + 三条进度（/metrics 与 /ext.json 混用） =================
  function renderCtx(m, ext) {
    const eng = (m && m.engine) || {}, live = (m && m.live) || {};
    const requests = (m && m.requests) || [];
    const last = requests[0];
    const ctx = eng.max_context || 0;
    let used = 0;
    if (live.state && live.state !== "idle") used = (live.prompt_tokens || 0) + (live.generated || 0);
    else if (last) used = (last.prompt_tokens || 0) + (last.output_tokens || 0);
    const frac = ctx ? Math.min(1, used / ctx) : 0;
    const fill = $("ctx-fill");
    if (fill) {
      fill.setAttribute("stroke-dasharray", `${(235.6 * frac).toFixed(1)} 314.2`);
      fill.style.opacity = 235.6 * frac >= 3 ? "1" : "0";   // 近零弧线只剩圆头，隐藏
    }
    $("ctx-pct").textContent = `${Math.round(frac * 100)}%`;
    $("ctx-sub").textContent = ctx ? `${kfmt(used)} / ${ctxfmt(ctx)}` : "\u2013";
    // Experts in VRAM：引擎侧口径（官方同源）
    const hw = (m && m.hardware) || {};
    const cacheBytes = (eng.expert_cache_mib || 0) * 1048576;
    $("slots-text").textContent = eng.expert_slots ? `${fmt(eng.expert_slots)} · ${gb(cacheBytes)} GB` : "\u2013";
    $("slots-bar").style.width = hw.gpu_mem_total ? `${Math.min(100, (100 * cacheBytes) / hw.gpu_mem_total)}%` : "0%";
    // System RAM：优先 /ext.json（本反代秒级采样），退 /metrics
    const ram = ext && ext.ram ? ext.ram : (hw.ram_total ? { used: hw.ram_used, total: hw.ram_total } : null);
    $("ram-text").textContent = ram && ram.total ? `${gb(ram.used)} / ${gb(ram.total, 0)} GB` : "\u2013";
    const ramPct = ram && ram.total ? (100 * ram.used) / ram.total : 0;
    $("ram-bar").style.width = `${ramPct}%`;
    const ramProg = $("ram-progress");
    if (ramPct > 92) ramProg.dataset.tone = "danger"; else delete ramProg.dataset.tone;
    // GPU temperature：/ext.json 最热一张卡，退 /metrics
    let temp = hw.gpu_temp == null ? null : hw.gpu_temp;
    if (ext && Array.isArray(ext.gpus) && ext.gpus.length) {
      const ts = ext.gpus.map((g) => g.temp).filter((x) => x != null);
      if (ts.length) temp = Math.max(...ts);
    }
    $("temp-text").textContent = temp == null ? "\u2013" : `${fmt(temp)} °C`;
    $("temp-bar").style.width = temp == null ? "0%" : `${Math.min(100, temp)}%`;
  }

  // ================= Recent requests 表 + totals =================
  // OPS-1208-LEDGERALL S-3: two data sources behind ONE table.
  //   engine mode (default, UNCHANGED behaviour): /metrics requests ring (12);
  //   ledger mode ("全部"): gateway GET /ledger-recent — the gateway's own
  //   day ledger (full volume, keyed), paged 100/call via a byte-offset cursor.
  let reqShowAll = false;              // false = engine view, true = ledger view
  const LEDGER_PAGE = 100;
  let ledgerRows = [], ledgerNext = null, ledgerTotal = 0, ledgerPages = 0;
  let ledgerDay = "", ledgerLoading = false, ledgerErr = "";
  let ledgerRejCount = null;           // INTK-0001: today's auth-reject count (null = not loaded)
  let qfHidden = true;                 // TK-OPS-QRYLEDGER display face: query-family rows hidden by default (audit toggle = 含查询族)
  let rejView = false, rejRows = [], rejNext = null, rejTotal = 0, rejPages = 0, rejDay = "";   // INTK-0001: /ledger-rejects view
  function renderRequests(m) {
    if (reqShowAll) { renderRequestsLedger(); return; }   // S-3: data-source switch
    const requests = (m && m.requests) || [];
    const kept = m && m.requests_kept != null ? m.requests_kept : requests.length;
    const body = $("req-body");
    if (!requests.length) {
      body.innerHTML = '<tr><td colspan="9" class="muted">还没有请求</td></tr>';
    } else {
      const badge = { stop: ["", "完成"], length: ["", "触顶"], cancel: ["st-badge--queued", "已停止"],
                      disconnect: ["st-badge--queued", "已断开"], error: ["st-badge--error", "错误"],
                      timeout: ["st-badge--queued", "超时"] };
      body.innerHTML = requests.slice(0, 12).map((r) => {
        const [cls, text] = badge[r.finish] || ["", r.finish || "\u2013"];
        const t = new Date(r.time * 1000).toLocaleTimeString([], { hour: "2-digit", minute: "2-digit", second: "2-digit" });
        const hit = r.hit_rate == null ? "\u2013" : `${(r.hit_rate * 100).toFixed(1)}%` +
          (r.pcie_share ? ` <span class="muted" title="经 PCIe 读取或别的卡算的专家占比">+${(r.pcie_share * 100).toFixed(1)}% PCIe</span>` : "");
        const fresh = r.prompt_tokens == null ? null : Math.max(0, r.prompt_tokens - (r.reused || 0));
        const prefillRate = fresh > 0 && r.prompt_ms > 0 ? fresh / (r.prompt_ms / 1000) : null;
        return `<tr><td>${esc(t)}</td><td><span class="st-badge ${cls}">${esc(text)}</span></td>` +
          `<td class="num">${fmt(r.prompt_tokens)}</td><td class="num">${fmt(r.reused)}</td>` +
          `<td class="num">${fmt(r.output_tokens)}</td><td class="num">${fmt(prefillRate)}</td>` +
          `<td class="num">${fmt(r.decode_tok_s, 1)}</td><td class="num">${hit}</td>` +
          `<td class="num">${fmt(r.duration_s, 1)} s</td></tr>`;
      }).join("");
    }
    const all = $("req-all");
    if (all) {
      all.hidden = false;                                   // the ledger is always available
      all.textContent = `全部（${kept}）`;
    }
    const more = $("req-more");
    if (more) more.hidden = true;
    $("req-wrap").classList.remove("all");
    const t = m && m.totals;
    if (t && t.requests) {
      const sd = new Date(t.since * 1000);
      const sinceStr = `${sd.getFullYear()}-${String(sd.getMonth() + 1).padStart(2, "0")}-${String(sd.getDate()).padStart(2, "0")} ${String(sd.getHours()).padStart(2, "0")}:${String(sd.getMinutes()).padStart(2, "0")}`;
      const read = (t.prompt_tokens || 0) - (t.reused || 0);
      const pSpeed = t.prompt_ms > 0 && read > 0 ? ` · ${fmt(read / (t.prompt_ms / 1000))} t/s` : "";
      const oSpeed = t.decode_ms > 0 && t.output_tokens > 0 ? ` · ${fmt(t.output_tokens / (t.decode_ms / 1000), 1)} t/s` : "";
      $("req-totals").textContent = `自 ${sinceStr}：${fmt(t.requests)} 个请求 · 读取输入 ${fmt(read)} tokens${pSpeed}（复用 ${fmt(t.reused)}）· 输出 ${fmt(t.output_tokens)} tokens${oSpeed}`;
    } else $("req-totals").textContent = "";
  }
  // ledger view: rows already fetched; re-render only (fetch updates state, then calls this)
  function renderRequestsLedger() {
    const body = $("req-body");
    if (ledgerErr) {
      body.innerHTML = `<tr><td colspan="9" class="muted">台账读数失败：${esc(ledgerErr)}</td></tr>`;
    } else if (!ledgerRows.length) {
      body.innerHTML = '<tr><td colspan="9" class="muted">当日台账为空</td></tr>';
    } else if (qfHidden && !ledgerRows.some((r) => !r.qf)) {
      body.innerHTML = '<tr><td colspan="9" class="muted">本页皆为查询族高频行（点「含查询族」查看）</td></tr>';
    } else {
      // TK-OPS-QRYLEDGER display face: qf rows stay IN the file and IN this
      // endpoint (audit truth unchanged); the viewing table hides them by
      // default and the 含查询族 button brings them back.
      const shown = qfHidden ? ledgerRows.filter((r) => !r.qf) : ledgerRows;
      body.innerHTML = shown.map((r) => {
        // row field mapping onto the existing 9 columns (missing values -> –);
        // the person label (key) rides in the time cell so the table shape is
        // untouched; S-4: auth_reject/401 rows are BADGED, never hidden.
        const t = String(r.ts || "").slice(11);
        const rej = r.auth_reject || r.error === 401 || r.status === 401;
        const [cls, text] = rej ? ["st-badge--error", "拒"]
                                 : (r.error || (r.status != null && r.status >= 400) ? ["st-badge--error", "错误"] : ["", "完成"]);
        const who = esc(r.key || r.fp || "\u2013");
        const route = r.route ? ` <span class="muted" title="${esc(r.route)}">${esc(r.route.replace(/^\/v1\//, ""))}</span>` : "";
        const fit = r.fit ? ` <span class="muted" title="网关 fit 重放 ${r.fit.from}→${r.fit.to}">fit</span>` : "";
        return `<tr><td>${esc(t)} <span class="muted">${who}</span>${route}</td>` +
          `<td><span class="st-badge ${cls}">${esc(text)}</span>${fit}</td>` +
          `<td class="num">${fmt(r.prompt)}</td><td class="num">${fmt(r.cached)}</td>` +
          `<td class="num">${fmt(r.gen)}</td><td class="num">\u2013</td>` +
          `<td class="num">${fmt(r.decode_tok_s, 1)}</td><td class="num">\u2013</td>` +
          `<td class="num">${r.gen_ms == null ? "\u2013" : fmt(r.gen_ms / 1000, 1) + " s"}</td></tr>`;
      }).join("");
    }
    if (rejView) { renderRejects(); return; }        // INTK-0001: rejects face shares this table
    const all = $("req-all");
    if (all) { all.hidden = false; all.textContent = "只看最近"; }
    const more = $("req-more");
    if (more) {
      more.hidden = ledgerNext == null;
      more.textContent = `台账（第 ${ledgerPages + 1} 页 · 共 ${fmt(ledgerTotal)} 条）`;
    }
    $("req-wrap").classList.add("all");
    $("req-totals").textContent = ledgerDay
      ? `网关台账 ${ledgerDay}（第 ${ledgerPages} 页 · 已载 ${fmt(ledgerRows.length)} / 共 ${fmt(ledgerTotal)} 条）` : "";
    const rejBtn = $("req-rej");                     // INTK-0001: counting face (top of the ledger view)
    if (rejBtn) { rejBtn.hidden = false; rejBtn.textContent = `今日鉴权拒绝 ${ledgerRejCount == null ? "\u2013" : fmt(ledgerRejCount)} 条`; }
    const qfBtn = $("req-qf");                       // QRYLEDGER display toggle
    const qfHiddenN = ledgerRows.reduce((n, r) => n + (r.qf ? 1 : 0), 0);
    if (qfBtn) {
      qfBtn.hidden = false;
      qfBtn.textContent = qfHidden
        ? `含查询族（隐 ${fmt(qfHiddenN)}）`
        : "隐查询族";
    }
  }
  // INTK-0001: the auth-reject viewing face — same table shell, rows from the
  // read-only /ledger-rejects endpoint; method (GET/POST) rides in the time
  // cell next to route so the two reject faces stay distinguishable.
  function renderRejects() {
    const body = $("req-body");
    if (ledgerErr) {
      body.innerHTML = `<tr><td colspan="9" class="muted">拒绝记录读数失败：${esc(ledgerErr)}</td></tr>`;
    } else if (!rejRows.length) {
      body.innerHTML = '<tr><td colspan="9" class="muted">当日无鉴权拒绝记录</td></tr>';
    } else {
      body.innerHTML = rejRows.map((r) => {
        const t = String(r.ts || "").slice(11);
        const who = esc(r.key || r.fp || "\u2013");
        const route = r.route ? ` <span class="muted" title="${esc(r.route)}">${esc(r.route.replace(/^\/v1\//, ""))}</span>` : "";
        const method = r.method ? ` <span class="muted">${esc(r.method)}</span>` : "";
        const ip = r.ip ? ` <span class="muted">${esc(r.ip)}</span>` : "";   // INTK-0008: source ip rides alongside
        return `<tr><td>${esc(t)} <span class="muted">${who}</span>${route}${method}${ip}</td>` +
          `<td><span class="st-badge st-badge--error">拒</span></td>` +
          `<td class="num">\u2013</td><td class="num">\u2013</td><td class="num">\u2013</td>` +
          `<td class="num">\u2013</td><td class="num">\u2013</td><td class="num">\u2013</td><td class="num">\u2013</td></tr>`;
      }).join("");
    }
    const all = $("req-all");
    if (all) { all.hidden = false; all.textContent = "只看最近"; }
    const more = $("req-more");
    if (more) {
      more.hidden = rejNext == null;
      more.textContent = `拒绝记录（第 ${rejPages + 1} 页 · 共 ${fmt(rejTotal)} 条）`;
    }
    const rejBtn = $("req-rej");
    if (rejBtn) { rejBtn.hidden = false; rejBtn.textContent = "返回台账"; }
    const qfBtnR = $("req-qf");                        // qf toggle rides the ledger face only
    if (qfBtnR) qfBtnR.hidden = true;
    $("req-wrap").classList.add("all");
    $("req-totals").textContent = `鉴权拒绝台账 ${rejDay || ledgerDay}（第 ${rejPages} 页 · 已载 ${fmt(rejRows.length)} / 共 ${fmt(rejTotal)} 条）`;
  }
  async function fetchRejectsPage(before) {
    if (ledgerLoading) return;
    ledgerLoading = true;
    const controller = new AbortController();
    const timer = setTimeout(() => controller.abort(), 6000);
    try {
      const headers = {};
      if (apiKey) headers.Authorization = "Bearer " + apiKey;
      const url = "/ledger-rejects?limit=" + LEDGER_PAGE + (before == null ? "" : "&before=" + before);
      const r = await fetch(url, { cache: "no-store", signal: controller.signal, headers });
      if (r.status === 401 || r.status === 403) {
        ledgerErr = "网关需要 API key 才能读拒绝记录"; ledgerNeedKey = true; keyUi(true, "网关需要 API key（与引擎同一把）");
        ledgerLoading = false; renderRequests(metCache); return;
      }
      if (!r.ok) throw new Error("HTTP " + r.status);
      const d = await r.json();
      rejDay = d.day || rejDay;
      rejTotal = d.total || 0;
      rejRows = rejRows.concat(d.rows || []);
      rejNext = d.next_before == null ? null : d.next_before;
      rejPages += 1;
      ledgerErr = "";
    } catch (e) {
      ledgerErr = String(e && e.message || e);
    } finally {
      ledgerLoading = false;
    }
    renderRequestsLedger();
  }
  function enterRejectView() {
    rejView = true;
    rejRows = []; rejNext = null; rejTotal = 0; rejPages = 0; rejDay = ""; ledgerErr = "";
    renderRequestsLedger();
    fetchRejectsPage(null);
  }
  async function fetchLedgerPage(before) {
    if (ledgerLoading) return;
    ledgerLoading = true;
    const controller = new AbortController();
    const timer = setTimeout(() => controller.abort(), 6000);
    try {
      const headers = {};
      if (apiKey) headers.Authorization = "Bearer " + apiKey;
      const url = "/ledger-recent?limit=" + LEDGER_PAGE + (before == null ? "" : "&before=" + before);
      const r = await fetch(url, { cache: "no-store", signal: controller.signal, headers });
      if (r.status === 401 || r.status === 403) {
        ledgerErr = "网关需要 API key 才能读台账"; ledgerNeedKey = true; keyUi(true, "网关需要 API key（与引擎同一把）");
        ledgerLoading = false; renderRequests(metCache); return;
      }
      if (!r.ok) throw new Error("HTTP " + r.status);
      const d = await r.json();
      ledgerDay = d.day || ledgerDay;
      ledgerTotal = d.total || 0;
      ledgerRows = ledgerRows.concat(d.rows || []);
      ledgerNext = d.next_before == null ? null : d.next_before;
      ledgerPages += 1;
      if (typeof d.auth_rejects === "number") ledgerRejCount = d.auth_rejects;   // INTK-0001: counting face
      ledgerErr = "";
    } catch (e) {
      ledgerErr = String(e && e.message || e);
    } finally {
      clearTimeout(timer);
      ledgerLoading = false;
    }
    renderRequestsLedger();
  }
  function enterLedgerView() {
    reqShowAll = true;
    rejView = false;                                   // INTK-0001: ledger face, not the rejects face
    ledgerRows = []; ledgerNext = null; ledgerTotal = 0; ledgerPages = 0; ledgerErr = "";
    renderRequestsLedger();
    fetchLedgerPage(null);
  }
  function exitLedgerView() {
    reqShowAll = false;
    rejView = false;
    const rejBtn = $("req-rej");
    if (rejBtn) rejBtn.hidden = true;                  // INTK-0001: counter rides the ledger view only
    const qfBtnE = $("req-qf");
    if (qfBtnE) qfBtnE.hidden = true;                  // QRYLEDGER: same face-scope rule
    renderRequests(metCache);            // repaint the engine view without waiting a tick
  }
  const reqAllBtn = $("req-all");
  if (reqAllBtn) reqAllBtn.onclick = () => { reqShowAll ? exitLedgerView() : enterLedgerView(); };
  const reqMoreBtn = $("req-more");
  if (reqMoreBtn) reqMoreBtn.onclick = () => {
    if (!reqShowAll) return;
    if (rejView) { if (rejNext != null) fetchRejectsPage(rejNext); return; }   // INTK-0001
    if (ledgerNext != null) fetchLedgerPage(ledgerNext);
  };
  const reqQfBtn = $("req-qf");                         // QRYLEDGER display toggle (view-only, no data face change)
  if (reqQfBtn) reqQfBtn.onclick = () => {
    if (!reqShowAll || rejView) return;
    qfHidden = !qfHidden;
    renderRequestsLedger();
  };
  const reqRejBtn = $("req-rej");                       // INTK-0001: toggle ledger <-> rejects face
  if (reqRejBtn) reqRejBtn.onclick = () => {
    if (!reqShowAll) return;
    if (rejView) {
      rejView = false;
      ledgerRows = []; ledgerNext = null; ledgerTotal = 0; ledgerPages = 0; ledgerErr = "";
      renderRequestsLedger();
      fetchLedgerPage(null);
    } else enterRejectView();
  };
  // S-3 scrolling face: hitting the bottom of the expanded table loads the next page
  const reqWrapEl = $("req-wrap");
  if (reqWrapEl && reqWrapEl.addEventListener) reqWrapEl.addEventListener("scroll", () => {
    if (!reqShowAll || ledgerLoading) return;
    if (reqWrapEl.scrollTop + reqWrapEl.clientHeight >= reqWrapEl.scrollHeight - 40) {
      // INTK-0001: bottom-scroll paging serves whichever face is on screen
      if (rejView) { if (rejNext != null) fetchRejectsPage(rejNext); }
      else if (ledgerNext != null) fetchLedgerPage(ledgerNext);
    }
  });

  // ================= Conversation cache（/metrics） =================
  function renderConvCache(c) {
    const card = $("cc-card");
    card.hidden = !c;
    if (!c) return;
    const pct = (a, b) => (b ? `${Math.min(100, (100 * a) / b)}%` : "0%");
    $("cc-bars").hidden = !c.enabled;
    if (c.enabled) {
      $("cc-slots-text").textContent = `${fmt(c.parked)} / ${fmt(c.slots)}`;
      $("cc-slots-bar").style.width = pct(c.parked, c.slots);
      const budget = (c.budget_mib || 0) * 1048576;
      $("cc-mem-text").textContent = `${gb(c.bytes)} / ${gb(budget)} GB`;
      $("cc-mem-bar").style.width = pct(c.bytes, budget);
    }
    $("cc-sum").textContent = c.requests ? `${fmt(c.requests_reused)} / ${fmt(c.requests)} 个请求复用了部分输入` : "";
    const share = c.prompt_tokens ? `（占全部输入 token 的 ${fmt((100 * c.reused_tokens) / c.prompt_tokens)}%）` : "";
    const event = c.last_event ? `${c.last_event === "parked" ? "驻留" : "恢复"} ${fmt(c.last_tokens)} tokens · ${since(c.last_at)}` : null;
    const rows = [
      ["上一次请求", c.last_prompt != null ? `复用 ${fmt(c.last_reused || 0)} / ${fmt(c.last_prompt)} 输入 tokens` : null],
      ["开服以来复用", c.requests ? `${fmt(c.reused_tokens)} tokens${share}` : null],
      ["驻留 / 恢复", c.enabled ? `${fmt(c.parks)} / ${fmt(c.restores)}${c.evictions ? ` · 逐出 ${fmt(c.evictions)}` : ""}` : null],
      ["最近切换", c.enabled ? event : null],
    ];
    $("cc-facts").innerHTML = rows.filter((r) => r[1] != null && r[1] !== "").map(
      ([k, v]) => `<dt>${esc(k)}</dt><dd>${esc(v)}</dd>`).join("");
    $("cc-note").textContent = c.enabled
      ? "接着驻留对话的请求直接取回状态而不是重读；槽位或内存满了先逐出最旧的。"
      : "引擎保留上一次对话的状态，追问只读新内容。要多对话并行，在运行配置里加 --conversation-cache-mib。";
  }

  // ================= main loop：两个源并发、各自容错 =================
  async function fetchExt() {
    const controller = new AbortController();
    const timer = setTimeout(() => controller.abort(), 2500);
    try {
      const r = await fetch("/ext.json", { cache: "no-store", signal: controller.signal });
      if (!r.ok) throw new Error("HTTP " + r.status);
      return await r.json();
    } finally { clearTimeout(timer); }
  }
  async function fetchSlots() {
    // 每槽状态：basalt GET /slots（带 state）、Strata GET /slots（只有
    // is_processing）。两引擎同路径不同形状，本函数只管取，形状归渲染端。
    const controller = new AbortController();
    const timer = setTimeout(() => controller.abort(), 2500);
    try {
      const headers = {};
      if (apiKey) headers.Authorization = "Bearer " + apiKey;
      const r = await fetch("/slots", { cache: "no-store", signal: controller.signal, headers });
      if (!r.ok) return null;
      const d = await r.json();
      return Array.isArray(d) ? d : null;
    } catch { return null; }
    finally { clearTimeout(timer); }
  }
  async function fetchMetrics() {    const controller = new AbortController();
    const timer = setTimeout(() => controller.abort(), 3500);
    try {
      const headers = {};
      if (apiKey) headers.Authorization = "Bearer " + apiKey;
      // OPS-1208-LEDGERALL S-3: the "全部" button no longer asks the engine for
      // a wider ring — the gateway ledger is that wider source. /metrics stays
      // exactly as the default view always had it (zero change to the 12-row face).
      const r = await fetch("/metrics",
                            { cache: "no-store", signal: controller.signal, headers });
      if (r.status === 401 || r.status === 403) {
        metricsNeedKey = true;
        keyUi(true, apiKey ? "key 不被引擎接受（401/403），请核对" : "引擎需要 API key 才能读 /metrics");
        return null;
      }
      if (!r.ok) throw new Error("HTTP " + r.status);
      metricsNeedKey = false;
      keyUi(metricsNeedKey || ledgerNeedKey, ledgerNeedKey ? "网关需要 API key（与引擎同一把）" : "");
      return await r.json();
    } finally { clearTimeout(timer); }
  }
  async function fetchCapabilities() {
    // OPS-1206-MONFE S-4（P-9）：页面打开时一次性拉既有本地路由 /v1/capabilities
    // （无鉴权），取 gateway.version 与闸开关。失败/超时整段省略、不重试不上红。
    const controller = new AbortController();
    const timer = setTimeout(() => controller.abort(), 2500);
    try {
      const r = await fetch("/v1/capabilities", { cache: "no-store", signal: controller.signal });
      if (!r.ok) return null;
      return await r.json();
    } catch { return null; }
    finally { clearTimeout(timer); }
  }

  // OPS-1206-MONFE S-4：一次性 capabilities 快照（版本＋闸开关文案共用，不周期刷新）
  let capsSnap = null;
  let capsVersionText = "";
  fetchCapabilities().then((d) => {
    if (d && d.gateway && d.gateway.version) capsVersionText = String(d.gateway.version);
    capsSnap = d || null;
  });

  let lastEngineAt = 0;                // 上次拉 /metrics 与 /slots 的时刻（S-2 时戳门控）
  let metCache = null, slotsCache = null;   // 复用上一拍的引擎侧缓存（跨拍只读）

  // 单一循环节拍（A-2）：armLoop 是唯一挂点，先清旧拍再挂新拍，隐藏/可见切换
  // 只换间隔不清链；visibilitychange 回可见时把隐藏的 10s 空拍即时缩回 1s 节奏
  // （S-1：可见性事件即时重置节奏，A-4 接受 ≤10s 兜底语义）。
  let loopTimer = 0, loopArmedMs = 0;
  function armLoop(ms) {
    loopArmedMs = ms;
    clearTimeout(loopTimer);
    loopTimer = setTimeout(tick, ms);
  }
  document.addEventListener("visibilitychange", () => {
    if (document.visibilityState !== "hidden" && loopArmedMs === TICK_HIDDEN_MS) {
      armLoop(TICK_EXT_MS);            // 回可见：立即恢复全速节拍（下一拍照常）
    }
  });

  async function tick() {
    if (document.visibilityState === "hidden") {
      // S-1 可见性门控：隐藏拍不发任何 fetch、不动渲染，只挂回循环（10s 空拍）
      armLoop(TICK_HIDDEN_MS);
      return;
    }
    if (!$("metrics")) { armLoop(TICK_EXT_MS); return; }
    let ext = null, met = metCache, slots = slotsCache, extErr = null, metErr = null, renderErr = null;
    const engineDue = !lastEngineAt || Date.now() - lastEngineAt >= TICK_ENGINE_MS;
    await Promise.all([
      fetchExt().then((d) => { ext = d; }, (e) => { extErr = e; }),
      engineDue ? fetchMetrics().then((d) => { met = d; }, (e) => { metErr = e; }) : Promise.resolve(),
      engineDue ? fetchSlots().then((d) => { slots = d; }) : Promise.resolve(),
    ]);
    if (engineDue) { lastEngineAt = Date.now(); metCache = met; slotsCache = slots; }

    // 卡片区顺序照旧融合视图：速度 → 每显卡 → PCIe → CPU → 系统内存 → 硬盘 → 网卡。
    // ensure() 在卡片第一次出现时按调用顺序插进网格，所以这里先渲染谁、谁就在前。
    // 渲染段整体 try/catch（2026-11-19）：任何一处 render 抛错只坏本拍并显式
    // 报状态行，绝不吞掉尾部 setTimeout——一处异形数据不再冻结全页图表。
    try {
    // RTN-MONITOR-GATE-LIM-20261221：状态行（含「最大并发」）与 /metrics 解耦——
    // 只要 /ext.json 到位即画，引擎侧 /metrics 缺席/迟到只补 live 细节，绝不冻结
    // 网关自有闸态。renderState 第 1 参 met 允许为 null（live 细节走空对象兜底）。
    if (ext || met) renderState(met, ext && ext.gate, slots, ext);
    if (met) {
      renderSpeed(met);
    }
    if (ext) {
      renderGpus(ext);
    } else {
      // /ext.json 断了：只清本区卡，引擎侧卡不受牵连
      const host = $("metrics");
      pruneSection(host, "gpu", new Set());
      pruneSection(host, "disk", new Set());
      pruneSection(host, "net", new Set());
      pruneSection(host, "gate", new Set());
      const ramEl = document.getElementById("card-ram");
      if (ramEl) ramEl.remove();
    }
    // PCIe 卡每 tick 必画：主源是 /ext.json 每卡吞吐，/metrics 只贡献
    // 「引擎侧实测」一条；两边任一在就有内容。
    if (met || ext) renderPcie(ext, met);
    if (met) {
      renderCpu(met, ext);
    }
    if (ext) {
      renderRam(ext);
      pruneStaleGateCard();
      renderDisks(ext);
      renderNet(ext);
      renderPlugins(ext);                 // OBS S-3：无申报＝零渲染（plugin_sections 缺省 []）
    }
    if (met) {
      renderCtx(met, ext);
      renderRequests(met);
      renderConvCache(met.conversation_cache);
    }
    } catch (e) {
      renderErr = e;                   // 状态行显式报渲染异常，不冒充连接断
      if (window.console && console.error) console.error("monitor render error:", e);
    }

    const st = $("mx-status");
    if (st) {
      if (renderErr) { st.textContent = "本拍渲染异常（图表可能缺一条）：" + (renderErr.message || renderErr); st.className = "bad"; }
      else if (extErr && metErr) { st.textContent = "连不上 /ext.json 与 /metrics（服务没在跑或网络断了）"; st.className = "bad"; }
      else if (extErr) { st.textContent = "硬件采样断了（/ext.json 连不上）；引擎指标正常"; st.className = "bad"; }
      else if (metricsNeedKey) { st.textContent = "引擎指标需要 API key（顶部输入框填入即可）；硬件卡正常"; st.className = "bad"; }
      else if (metErr) { st.textContent = "引擎 /metrics 连不上（引擎没起或反代没转发）；硬件卡正常"; st.className = "bad"; }
      else {
        const g = ext && ext.gpus ? ext.gpus.length : 0;
        // 新鲜度秒差（OPS-1206-MONFE S-3）：硬件＝ext.ts 秒差；闸＝gate_at（推送时刻）
        // 秒差，gate 段缺席时不显示。反代版本（S-4）＝一次性 capabilities 快照，
        // 拉不到整段省略（版本缺席时如实缺席）。
        let fresh = "";
        if (ext && typeof ext.ts === "number") fresh += ` · 硬件 ${Math.max(0, Math.round(Date.now() / 1000 - ext.ts))}s`;
        if (ext && typeof ext.gate_at === "number") fresh += ` · 闸 ${Math.max(0, Math.round(Date.now() / 1000 - ext.gate_at))}s`;
        if (capsVersionText) fresh += ` · 反代 ${capsVersionText}`;
        st.textContent = `正常 · 显卡 ${g} 张 · 每秒刷新${met ? "" : "（仅硬件）"}${fresh}`;
        st.className = "";
      }
    }
    setTimeout(tick, TICK_EXT_MS);
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", tick);
  else tick();
})();
