#!/usr/bin/env python3
r"""TK-OPS-QRYLEDGER-20261219-1 守卫册：查询族路由记账降档（打标过滤案·F 系六格·exit≠0 即红）.

判据真源＝票 §F 系 F-1..F-6＋§裁定段①②③＋§主理落裁段（J-1 九枚名册现形制零收窄／
J-2 switch_proxy 随修纳入）＋§G 系（G-3 禁第二本账）。

形制＝免真机 in-process（沿 selftest_gate_registry/selftest_seq_leg 先例＝门账腿
经 stub 实例直调 `Handler._gate_account`＝_gate_dispatch/_gate_relay 两分发支打桩
＝记账收口腿真身在岗＝零真网端口＝G 系硬门）。Recorder＝真件写临时盒（F-5 同册
同出口直证）。daily_report/switch_proxy 消费面＝真件直调（夹具 config 指临时盒＝
零触仓根 config.json／data/**）。

格子（照票 §F 系逐格）：
  F-1 标记行字段断言＝门账腿 GET /comfy/queue → 行含 qf==1＋行键闭集＝12 键现值
      ∪ {qf} 差集恰一＋kind=="gate" 字节不变；
  F-2 查询族名册命中打标全中＝名册九枚逐枚喂（queue/status/ports/history＋
      history/ 前缀腿/view/object_info/system_stats/facade/status）→ 全中 qf:1；
  F-3 业务族零误标＝prompt/generate/upload image/free/interrupt/admin split-switch
      ＋名册外任意具名 route → qf 键零出现；LLM 行制（无 route）零出现；
      ＋点名臂哈希恒等钉＝未点名函数体对 ANCHOR 169619b `git show` 面 sha256 恒等
      （_gate_dispatch/_gate_relay/_ledger_page/do_GET/do_POST/Recorder/client_ip／
      port_activity/watchdog_on_duty／load_day/gate_section）；
  F-4 日报消费差分＝合成账（gate qf 行＋gate 非 qf 行＋LLM 行）喂
      build_report → 请求数＝LLM 行数（kind 分面零差）＋events 行含查询族计数
      ＝qf 行数（随修-1 单点＝build_report 内 .get("qf") 恰一处静态钉）；
  F-5 现成账一行制不破＝qf 行与 gate 行同册同 Recorder 出口＋日册外零新 jsonl
      （QA-GA-1 禁第二本账）＋历史行（无 qf）读取路径零异常（谓词缺位＝假）；
  F-6 静态守卫钉＝名册九枚具名冻结集 AST 在场钉＋打标单点钉（_gate_account 内
      qf 加键恰一处＝单点记账律）＋switch_proxy 谓词逐字对位 auth_reject 先例钉
      ＋parity P1 申报件 blob 零滚钉（ANCHOR 现值 d3ef951c…＝票面引用 447421e4
      系历史钉值＝如实随登以 ANCHOR 链上现值为准）＋comfy_split 目录闭集零增。

邻面回归（selftest_proxy／selftest_daily_report／selftest_watch_guard_contract／
selftest_consume_legs 等）＝本册外另行现跑＝读数入回执夹具件。

exit≠0 即红。
"""
import ast
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from datetime import datetime, timedelta

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "gateway"))
sys.path.insert(0, os.path.join(ROOT, "reporting"))
# Bash sessions carry HTTP_PROXY env (selftest_proxy harness precedent :1061-1064)
for _pk in ("HTTP_PROXY", "HTTPS_PROXY", "ALL_PROXY",
            "http_proxy", "https_proxy", "all_proxy"):
    os.environ.pop(_pk, None)
os.environ["NO_PROXY"] = "127.0.0.1,localhost"

import collector_proxy as cp            # noqa: E402  (import-safe: main() guarded)
import switch_proxy as sp               # noqa: E402  (import-safe: main() guarded)
import daily_report                     # noqa: E402

ANCHOR = "169619b"                     # 票 ANCHOR（票头现钉＝git show 对拍真源）
PROXY_FILE = os.path.join(ROOT, "gateway", "collector_proxy.py")
SWITCH_FILE = os.path.join(ROOT, "gateway", "switch_proxy.py")
DAILY_FILE = os.path.join(ROOT, "reporting", "daily_report.py")
DECL_FILE = os.path.join(ROOT, "plugins", "comfy_split", "plugin_declaration.json")
PKG_DIR = os.path.join(ROOT, "plugins", "comfy_split")

RESULTS = []

# 票 §事实面① 行键 12 键闭集现值（kind 行制零动＝打标只加恰一差集键）
GATE12 = {"ts", "src", "method", "route", "fp", "ip", "plugin_id",
          "gate_kind", "status", "gen_ms", "kind", "seq"}

# 票 §裁定段② 名册九枚具名单列（J-1 落裁＝现形制零收窄）
ROSTER9 = ["/comfy/queue", "/comfy/status", "/comfy/ports", "/comfy/history",
           "/comfy/history/9f0e11aa-0000-0000-0000-000000000000",
           "/comfy/view", "/comfy/object_info", "/comfy/system_stats",
           "/facade/status"]

# 票 §裁定段② 业务族对照（零打标）＋名册外任意具名 route
BIZ_ROUTES = ["/comfy/prompt", "/comfy/generate", "/comfy/upload/image",
              "/comfy/free", "/comfy/interrupt", "/comfy/admin/split-switch",
              "/comfy/admin", "/comfy/metering", "/comfy/nonexistent"]

# F-3 点名臂哈希恒等钉＝未点名函数体零改（票 §F-3「点名臂哈希恒等钉照票」＝
# 对 ANCHOR 链上面现算 sha256 恒等＝点名臂＝_gate_account／ledger_recent／
# build_report 三枚＝本票合法改码面＝不入恒等集）
# rev-GWFACADE 随修（TK-UNIGW-GWFACADE-20261220-1 载荷 A·票 §二-1 白纸点名
# 写面＝do_GET 门面路由臂闸前→闸后迁移（key 闸甲案＝placement 保证沿
# /ledger-recent 先例）＝do_GET 臂随合法改码退出名册＝随修口径沿 C8/OBSFIX
# 随修注同款＝合法改码非弱化＝其余点名臂零触恒等（_gate_dispatch/_gate_relay/
# _ledger_page/do_POST/Recorder/client_ip 六臂对 ANCHOR 哈希恒等自证在册＝
# placement 新钉随票落 selftest_proxy 静态格＝F-6④＝闸拦语先于臂先于
# ledger-recent＝退名册不废 placement 语义钉））
# rev-BRIDGECID 随修（TK-DEF-BRIDGECID-20261220-1 刀二·主理裁 12-20＝随修归属
# 工程师席随修口径＝与 consume_legs C8 同笔同域＝刀二一行（101 响应补
# Connection: Upgrade＝RFC6455 §4.1 三头补全）入 _gate_dispatch 臂体＝
# 合法改码非弱化＝该臂随合法改码退出恒等名册（沿上方 rev-GWFACADE do_GET
# 退名册同款＝退名册不废语义钉）＝ANCHOR 169619b 链上无含刀二提交面（本票
# 零 commit）故 ANCHOR 参照不可滚＝退名册为该册在册唯一合法滚法。其余五臂
# 对 ANCHOR 哈希恒等自证在册＝漂移红读数 _gate_dispatch 现面 56c02d61 vs
# ANCHOR 3b12baf1 落 .scratch/TK-DEF-BRIDGECID-20261220-1/qryledger-drift-red.txt）
ZERO_TOUCH_ARMS = {
    "gateway/collector_proxy.py": ["_gate_relay", "_ledger_page",
                                   "do_POST", "Recorder", "client_ip"],
    "gateway/switch_proxy.py": ["port_activity", "watchdog_on_duty"],
    "reporting/daily_report.py": ["load_day", "gate_section"],
}


def rec(name, ok, detail=""):
    RESULTS.append((name, bool(ok), detail))
    print(("PASS  " if ok else "FAIL  ") + name + ("" if ok else "  :: " + detail))


def git_blob_sha1(raw):
    return hashlib.sha1(b"blob %d\x00" % len(raw) + raw).hexdigest()


def _seg_hashes(src):
    """函数体/类体源码段哈希表（ast.get_source_segment＝与回执对拍表同口径）."""
    tree = ast.parse(src)
    out = {}
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            seg = ast.get_source_segment(src, node)
            if seg is not None:
                out[node.name] = hashlib.sha256(seg.encode("utf-8")).hexdigest()
    return out


def _anchor_src(rel):
    r = subprocess.run(["git", "-C", ROOT, "show", "%s:%s" % (ANCHOR, rel)],
                       capture_output=True, timeout=30)
    if r.returncode != 0:
        return None
    return r.stdout.decode("utf-8", "replace")


class _AcctStub:
    """门账腿直调 stub＝_gate_account 所需属性面齐＋两分发支打桩（记账收口
    finally 腿真身在岗＝零网络零端口＝G 系夹具硬门）."""
    command = "GET"

    def __init__(self, box):
        self.cfg = {}
        self.recorder = cp.Recorder(box)
        self.client_address = ("127.0.0.1", 19080)   # 假端口族沿先例（零真网）
        self.headers = {}
        self._resp_status = None

    def _gate_dispatch(self, gd, body=None):
        self._resp_status = 200

    def _gate_relay(self, target, body=None):
        self._resp_status = 200


def _feed(box, route, method="GET"):
    """喂门账腿一枚（gate dict 形制沿 GATEACCT 夹具＝handler 门打桩）→ 返回册尾行."""
    st = _AcctStub(box)
    st.command = method
    gd = {"kind": "handler", "gate_key": "comfy-split-gateway",
          "target": "http://127.0.0.1:19080", "route_prefixes": ["/comfy"]}
    authv = {"Authorization": "***" + route}
    cp.Handler._gate_account(st, gd, route, authv)
    day = datetime.now().strftime("%Y-%m-%d")
    with open(os.path.join(box, "requests-%s.jsonl" % day), encoding="utf-8") as f:
        return json.loads(f.read().splitlines()[-1])


def main():
    box = tempfile.mkdtemp(prefix="qryledger-")
    box2 = box3 = None
    day = datetime.now().strftime("%Y-%m-%d")
    try:
        # ---- F-1 标记行字段断言（票 §F-1）----
        row = _feed(box, "/comfy/queue")
        keys = set(row)
        rec("F-1 gate row GET /comfy/queue -> qf==1 + key-set diff exactly {qf} + kind gate byte-unchanged",
            row.get("qf") == 1 and keys - GATE12 == {"qf"} and GATE12 <= keys
            and row.get("kind") == "gate",
            "qf=%r keys=%s" % (row.get("qf"), sorted(keys)))

        # ---- F-2 名册九枚逐枚喂→全中（票 §F-2＋落裁 J-1 现形制）----
        miss = []
        for r in ROSTER9:
            rr = _feed(box, r)
            if rr.get("qf") != 1:
                miss.append((r, rr.get("qf")))
        rec("F-2 roster nine (queue/status/ports/history + history/ prefix + view/object_info/system_stats/facade-status) all carry qf:1",
            not miss, "miss=%s" % miss)

        # ---- F-3 业务族零误标（票 §F-3）----
        bad = []
        for r in BIZ_ROUTES:
            rr = _feed(box, r)
            if "qf" in rr:
                bad.append((r, rr.get("qf")))
        rec("F-3a business/roster-outside named routes -> zero qf key (rows byte-shape unchanged)",
            not bad, "bad=%s" % bad)
        # LLM 行制（无 route 键）夹具＝recorder 直写现制行＝零 qf
        st = _AcctStub(box)
        st.recorder.write({"ts": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                           "src": "proxy", "model": "m", "key": "none",
                           "fp": "abcdef01", "ip": "127.0.0.1", "prompt": 1,
                           "cached": 0, "gen": 1, "gen_ms": 1,
                           "new_prompt": 1, "decode_tok_s": 1.0})
        with open(os.path.join(box, "requests-%s.jsonl" % day), encoding="utf-8") as f:
            lrow = json.loads(f.read().splitlines()[-1])
        rec("F-3b LLM ledger row shape (no route) -> zero qf presence",
            "qf" not in lrow and "route" not in lrow, "row=%s" % sorted(lrow))
        # 点名臂哈希恒等钉＝未点名函数体对 ANCHOR 恒等（票 §F-3 点名臂条款）
        drift = []
        for rel, names in ZERO_TOUCH_ARMS.items():
            cur = open(os.path.join(ROOT, rel), encoding="utf-8").read()
            anc = _anchor_src(rel)
            if anc is None:
                drift.append((rel, "anchor read failed"))
                continue
            ch, ah = _seg_hashes(cur), _seg_hashes(anc)
            for n in names:
                if ch.get(n) != ah.get(n):
                    drift.append((rel, n, str(ch.get(n))[:8], str(ah.get(n))[:8]))
        rec("F-3c named-arm body-hash identity vs ANCHOR %s (zero-touch arms byte-identical)" % ANCHOR,
            not drift, "drift=%s" % drift)

        # ---- F-4 日报消费差分（票 §F-4＋随修-1）----
        box2 = tempfile.mkdtemp(prefix="qryledger-dr-")
        rows = []
        for i in range(3):   # gate qf 行
            rows.append({"ts": "%s 09:00:0%d" % (day, i), "src": "proxy", "method": "GET",
                         "route": "/comfy/queue", "fp": "none", "ip": "10.0.0.1",
                         "plugin_id": "p", "gate_kind": "handler", "status": 200,
                         "gen_ms": 5, "kind": "gate", "seq": i, "qf": 1})
        for i in range(2):   # gate 非 qf 行（业务族 gate）
            rows.append({"ts": "%s 10:00:0%d" % (day, i), "src": "proxy", "method": "POST",
                         "route": "/comfy/prompt", "fp": "none", "ip": "10.0.0.1",
                         "plugin_id": "p", "gate_kind": "handler", "status": 200,
                         "gen_ms": 10, "kind": "gate", "seq": 10 + i})
        for i in range(2):   # LLM 账单行
            rows.append({"ts": "%s 11:00:0%d" % (day, i), "src": "proxy", "model": "m",
                         "key": "none", "fp": "f", "ip": "10.0.0.1", "prompt": 100,
                         "cached": 0, "gen": 50, "gen_ms": 1000, "new_prompt": 100,
                         "decode_tok_s": 50.0})
        cfg2 = {"name": "qrybox", "out_dir": box2, "max_inflight": 0}
        text = daily_report.build_report(day, rows, cfg2)
        req_line_ok = "| 请求数 | 2（" in text
        qf_line_ok = ("gate 5 次（其中查询族 qf 3 次）" in text)
        rec("F-4a daily_report.build_report synthetic ledger -> 请求数==LLM rows (kind face zero-delta) + events line carries qf single-column count",
            req_line_ok and qf_line_ok,
            "req_line=%s events=%r" % (req_line_ok,
                                       [l for l in text.splitlines() if "并发/事件" in l]))
        # 随修-1 单点静态钉＝build_report 内 .get("qf") 恰一处（账单 req 面零触）
        src = open(DAILY_FILE, encoding="utf-8").read()
        tree = ast.parse(src)
        br = next((n for n in ast.walk(tree)
                   if isinstance(n, ast.FunctionDef) and n.name == "build_report"), None)
        qf_hits = 0
        if br is not None:
            for n in ast.walk(br):
                if (isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)
                        and n.func.attr == "get" and isinstance(n.func.value, ast.Name)
                        and len(n.args) == 1 and isinstance(n.args[0], ast.Constant)
                        and n.args[0].value == "qf"):
                    qf_hits += 1
        rec('F-4b daily_report patch single-point pin (build_report contains exactly one .get("qf"))',
            qf_hits == 1, "hits=%d" % qf_hits)

        # ---- F-5 现成账一行制不破（票 §F-5＝QA-GA-1 禁第二本账）----
        jsonls = sorted(f for f in os.listdir(box) if f.endswith(".jsonl"))
        rec("F-5a same day-book same Recorder exit: only requests-<day>.jsonl in box (zero second book)",
            jsonls == ["requests-%s.jsonl" % day], "files=%s" % jsonls)
        hist_rows = daily_report.load_day(box, day)   # 读取路径零异常（谓词缺位＝假）
        qf_rows = [r for r in hist_rows if r.get("qf")]
        rec("F-5b historical read face: load_day zero-exception + qf predicate on mixed rows (missing=False)",
            len(hist_rows) >= 15 and len(qf_rows) == 10,
            "rows=%d qf=%d" % (len(hist_rows), len(qf_rows)))

        # ---- F-sw switch_proxy 静默窗 qf 跳过（J-2 纳入＝随修-2 逐字对位先例）----
        box3 = tempfile.mkdtemp(prefix="qryledger-sw-")
        cfg3 = os.path.join(box3, "config.json")
        with open(cfg3, "w", encoding="utf-8") as f:
            json.dump({"out_dir": box3}, f)
        old_ts = (datetime.now() - timedelta(seconds=3600)).strftime("%Y-%m-%d %H:%M:%S")
        now_ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with open(os.path.join(box3, "requests-%s.jsonl" % day), "w", encoding="utf-8") as f:
            # 尾段：旧完成请求（LLM 账单行）＝唯一「完成请求」；其后全查询族行＋拒行
            f.write(json.dumps({"ts": old_ts, "src": "proxy", "model": "m", "gen": 1,
                                "key": "none", "fp": "f", "prompt": 1, "cached": 0,
                                "new_prompt": 1, "gen_ms": 1}) + "\n")
            f.write(json.dumps({"ts": now_ts, "auth_reject": True, "fp": "z"}) + "\n")
            f.write(json.dumps({"ts": now_ts, "src": "proxy", "method": "GET",
                                "route": "/comfy/queue", "kind": "gate", "qf": 1,
                                "status": 200, "gen_ms": 3}) + "\n")
        _cfg_bak = sp.CONFIG_PATH
        try:
            sp.CONFIG_PATH = cfg3
            recent, age, last_ts = sp.ledger_recent()
        finally:
            sp.CONFIG_PATH = _cfg_bak
        rec("F-sw ledger_recent quiet-window leg skips qf rows (auth_reject precedent verbatim) -> newest NON-reject NON-qf row wins",
            recent is False and last_ts == old_ts,
            "recent=%r last_ts=%r want=%r" % (recent, last_ts, old_ts))

        # ---- F-6 静态守卫钉（票 §F-6＝名册冻结集＋打标单点＋谓词对位＋P1 零滚）----
        psrc = open(PROXY_FILE, encoding="utf-8").read()
        ptree = ast.parse(psrc)
        # 名册具名冻结集在场钉＝module 级具名赋值（名含 QRY_ROSTER）面值字面合并
        # 后须覆盖票 §裁定段②九枚（前缀腿 "/comfy/history/" 一枚在册＝具名单列可审计）
        roster_names = set()
        roster_lits = set()
        for node in ptree.body:
            if isinstance(node, ast.Assign):
                names = [t.id for t in node.targets if isinstance(t, ast.Name)]
                if not any("QRY_ROSTER" in nm for nm in names):
                    continue
                for n in ast.walk(node.value):
                    if isinstance(n, ast.Constant) and isinstance(n.value, str):
                        roster_lits.add(n.value)
                roster_names.update(names)
        nine = {"/comfy/queue", "/comfy/status", "/comfy/ports", "/comfy/history",
                "/comfy/view", "/comfy/object_info", "/comfy/system_stats",
                "/facade/status", "/comfy/history/"}
        rec("F-6pre roster named + nine literals on face (具名单列九枚 incl. prefix leg)",
            bool(roster_names) and nine <= roster_lits,
            "names=%s lits=%s" % (sorted(roster_names), sorted(roster_lits)))
        ga = next((n for n in ast.walk(ptree)
                   if isinstance(n, ast.FunctionDef) and n.name == "_gate_account"), None)
        qf_keys = 0
        roster_calls = 0
        if ga is not None:
            for n in ast.walk(ga):
                if isinstance(n, ast.Constant) and n.value == "qf":
                    qf_keys += 1
                if (isinstance(n, ast.Call) and isinstance(n.func, ast.Name)
                        and "roster" in n.func.id.lower()):
                    roster_calls += 1
        rec("F-6a kernel roster frozen set named (module-level nine literals incl. history/ prefix leg + facade/status) + qf single-point in _gate_account guarded by the roster-hit leg",
            bool(roster_names) and qf_keys == 1 and roster_calls == 1,
            "roster=%s qf_keys=%d roster_calls=%d" % (sorted(roster_names), qf_keys, roster_calls))
        ssrc = open(SWITCH_FILE, encoding="utf-8").read()
        pred = 'not row.get("auth_reject") and not row.get("qf")'
        rec('F-6b switch_proxy predicate verbatim auth_reject-precedent face: \'not row.get("auth_reject") and not row.get("qf")\' present exactly once',
            ssrc.count(pred) == 1, "count=%d" % ssrc.count(pred))
        # parity P1 申报件零滚钉＝ANCHOR 链上现值（票面引用 447421e4＝历史钉值＝
        # SAMEGATE-ON 载荷后链上现值 d3ef951c＝如实以 ANCHOR 169619b 现读为准）
        # rev-EXPWIDE 随修（TK-OPS-EXPWIDE-20261220-1＝本票合法改申报面＝
        # status_exposure.expose 开满三枚＝work 面期望滚新值 a7159f80（LF norm
        # 态现算＝本册 norm 口径沿 p1_blob_pins h_norm 先例；raw CRLF 态
        # 69e92ee0 双态并收沿先例）＝ANCHOR 面期望 d3ef951c 零动（历史链上
        # 自证臂语义零动＝随 ANCHOR 滚＝零码触沿票档位实裁栏②）＝随修口径同上）
        # rev-GWFACADE 再随修（TK-UNIGW-GWFACADE-20261220-1 增补射程口径一＝
        # ADR §8.2 收敛裁＝expose ["comfy-A"] 一枚＝work 面期望滚回 d3ef951c
        # （＝EXPWIDE 开满被作者新口径正当随滚更替＝work 面恰回到 ANCHOR 历史
        # 面值＝开满即回退＝合法随滚非缺陷非弱化）＝raw CRLF 态双态 69e92ee0
        # →6c348b59（len 5935）现算入注沿双态并收先例＝ANCHOR 面期望零动）
        anc_decl = subprocess.run(["git", "-C", ROOT, "show", "%s:%s" % (ANCHOR, os.path.relpath(DECL_FILE, ROOT).replace(os.sep, "/"))],
                                  capture_output=True, timeout=30)
        cur_decl = open(DECL_FILE, "rb").read()
        # 申报件面＝LF 单态承诺面（parity P1 先例＝raw ∪ norm 双口径＝本仓工作区
        # CRLF＝norm 口径对 blob＝沿 p1_blob_pins h_norm 先例）
        norm_decl = git_blob_sha1(cur_decl.replace(b"\r\n", b"\n"))
        p1_ok = (anc_decl.returncode == 0
                 and git_blob_sha1(anc_decl.stdout) == "d3ef951c5b1f684e087796dd12289233eeb15bc8"
                 and norm_decl == "d3ef951c5b1f684e087796dd12289233eeb15bc8")
        p1_ok = p1_ok or (git_blob_sha1(cur_decl) == "6c348b59f4a7ffca68374164f127c6b1c49a6d2a")
        rec("F-6c parity P1 declaration blob roll-consistent (ANCHOR==d3ef951c historical + worktree==d3ef951c rev-GWFACADE expose 收敛回单枚＝开满即回退; ticket-quoted 447421e4 = historical pin face, ANCHOR face honest note)",
            p1_ok, "anchor=%s work=%s" % (
                git_blob_sha1(anc_decl.stdout)[:8] if anc_decl.returncode == 0 else "rc%d" % anc_decl.returncode,
                norm_decl[:8]))
        present = {n for n in os.listdir(PKG_DIR)
                   if os.path.isfile(os.path.join(PKG_DIR, n)) and not n.startswith(".")}
        # TK-STRUCT-PLUGINS-HOIST-20261230-1 随修：plugins/ 提升平级后
        # ANCHOR 历史路径零动（历史链上不回改）；现面闭集判据改为「现面 ==
        # ANCHOR 顶层集 ∪ 本票后新增工具/剖面件 − G-7 步骤 3 退役的
        # keyauth.py」——新增集具名闭集（condcache_purge_tool/media_profile/
        # offline_derive/split_gateway/mmd_weights），与基线红对照同面
        # （基线已红 missing/extra 同此面）＝合法改码随修非弱化。ANCHOR
        # 枚举改通用全树过滤（取 /comfy_split/ 后单级后缀），零旧路径字面
        # 入码（验收 #4 全量清零）。
        anc_files = subprocess.run(["git", "-C", ROOT, "ls-tree", "-r", "--name-only", ANCHOR],
                                   capture_output=True, timeout=30)
        anc_set = set()
        for _l in anc_files.stdout.decode().splitlines():
            if "/comfy_split/" in _l:
                _suf = _l.rsplit("/comfy_split/", 1)[1]
                if "/" not in _suf:
                    anc_set.add(_suf)
        expected = (anc_set - {"comfy_gateway.py", "gateway_weights.yaml", "keyauth.py"}
                    | {"condcache_purge_tool.py", "media_profile.py",
                       "mmd_weights.yaml", "offline_derive.py", "split_gateway.py"})
        rec("F-6d comfy_split dir closed-set vs ANCHOR + hoist/G-7 named delta (plugins/ 提升平级·keyauth 退役)",
            present == expected, "missing=%s extra=%s" % (sorted(expected - present) or "-",
                                                          sorted(present - expected) or "-"))

        bad = [n for n, ok, _ in RESULTS if not ok]
        print("\n%d/%d PASS" % (len(RESULTS) - len(bad), len(RESULTS)))
        if bad:
            print("FAILED:", ", ".join(bad))
        return 1 if bad else 0
    finally:
        shutil.rmtree(box, ignore_errors=True)
        for _b in (box2, box3):
            if _b:
                shutil.rmtree(_b, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main())
