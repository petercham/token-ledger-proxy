#!/usr/bin/env python3
"""TK-UNIGW-SEQLEG-20261213-1 守卫册：账本容器 seq 腿（补号＋续号·T1–T7＋G7 静态钉）.

判据真源＝票 §②S-2 T1-T7＋§三 G1/G7；终裁在册＝H-1 甲（last-seq 载体＝
out_dir/ledger-seq.json sidecar·{prefix:int} 单文件多流·temp＋os.replace 原子
重绑）／H-2 甲（per-流 prefix 粒度跨日单调）／H-3 甲（已有键零覆盖＝gate-events
队列 seq 保持原实·admitted 行注容器 seq＝撞名债白纸在册不在本册断言面）／
H-4 甲（分离锁演化腿落 selftest_proxy 非本册）。

节拍口径＝每次注入标脏＋惰性守护重绑腿（成本实测白纸＝码面 _seq_file_lock 注）；
本册用 Recorder.flush_seq() 确定性收干 sidecar 重绑＝断言面不受节拍影响；
装载面＝max(sidecar, 最新日册尾行推导)＝续号正确性不依赖重绑时机。

免真机 in-process 形制（票 §②S-2 白纸＝Recorder 直实例化夹具＋临时 out_dir）：
零端口、零代理实例——唯一例外＝T3 重启续号第二变体用 `python -c` 无网络子进程
（真重启语义＝fresh import 装载链＝只读夹具目录，零真机面）。临时件＝仓根
.scratch/TK-UNIGW-SEQLEG-20261213-1/guard/（先例＝selftest_meter_exit SCRATCH
制），跑毕自清。

T1 补号正格＝同 Recorder 连写三行跨日册→seq 1,2,3 单调跨日不清零（H-2 甲断言）
   ＋多流同目录 sidecar 并存互不踩（gate-events 独立计数＋requests 计数不腐）。
T2 零覆盖钉＝行自带 seq（int／str／None 变体）→写出行键值原样＋零重排＝自带键行
   不消耗计数器（后续注入值不被挤号）。
T3 续号钉＝写 N 行→重实例化同 prefix→首行 seq=N+1（载体落位两变体＝in-process
   重实例化＋`python -c` 子进程真重启各跑一遍＝H-1 甲 sidecar 装载直证）。
T4 历史行豁免钉＝预置无 seq 旧日册→新行带 seq、旧册文件逐字节差分＝空
   （append-only 不改史直证·历史行豁免枝）。
T5 fail-soft 钉＝sidecar 不可重绑（目录占位夹具＝replace 必败＝跨平台确定失败）
   →写行不 raise＋归因行在场＋内存序号连续 1,2,3＋日册照常落行（记账永不阻塞）。
T6 恢复链钉＝sidecar 缺位→最新日册尾行推导正确；撕裂尾行不可见（同出口读腿
   cut 制）；尾行无 seq→从 1＋归因行；无册→从 1＋归因行（缺位不猜＝起点面）。
T7 出口正交钉＝带 seq 行经 _metering_exit_payload 读腿＝行键等集（meter_exit G2
   制滚用）＋游标 offset 语义零受影响（cursor_next＝册末字节＋续拉空）。
G7 静态钉＝ast 扫 Recorder 族＋_seq_rebind 腿 open() 模式闭集＝日册写口唯一 "a"；
   "w" 只居 sidecar temp 名；零 "r+b"/"a+"/"w+"（旧册零写形制＝append-only 码面直证）。

exit≠0 即红。
"""
import ast
import io
import json
import os
import shutil
import subprocess
import sys
from contextlib import redirect_stdout

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "gateway"))
import collector_proxy as cp  # noqa: E402

SCRATCH = os.path.join(ROOT, ".scratch", "TK-UNIGW-SEQLEG-20261213-1", "guard")
RESULTS = []


def rec(name, ok, detail=""):
    RESULTS.append((name, bool(ok), detail))
    print(("PASS  " if ok else "FAIL  ") + name + ("" if ok else "  :: " + detail))


def fresh(tag):
    d = os.path.join(SCRATCH, tag)
    if os.path.isdir(d):
        shutil.rmtree(d, ignore_errors=True)
    os.makedirs(d)
    return d


def book_path(d, prefix, day):
    return os.path.join(d, "%s-%s.jsonl" % (prefix, day))


def read_book(d, prefix, day):
    p = book_path(d, prefix, day)
    if not os.path.isfile(p):
        return None
    with open(p, encoding="utf-8") as f:
        return [json.loads(x) for x in f if x.strip()]


def sidecar_path(d):
    return os.path.join(d, cp._SEQ_FILE)


def drain(*recs, timeout=3.0):
    """收干给定 Recorder 族实例的 sidecar 重绑（断言面前置＝节拍无关）。"""
    return all(r.flush_seq(timeout=timeout) for r in recs)


# ---------------------------------------------------------------------------
# T1 补号正格（跨日不清零＝H-2 甲）＋多流 sidecar 并存
# ---------------------------------------------------------------------------
def t1():
    fails = []
    d = fresh("t1")
    r = cp.Recorder(d, "requests")
    for i, day in enumerate(("2031-01-01", "2031-01-01", "2031-01-02")):
        r.write({"ts": "%s 10:00:0%d" % (day, i), "model": "m"})
    rows_a = read_book(d, "requests", "2031-01-01") or []
    rows_b = read_book(d, "requests", "2031-01-02") or []
    seqs = [row.get("seq") for row in rows_a + rows_b]
    if seqs != [1, 2, 3]:
        fails.append("T1: 跨日三行 seq 应 [1,2,3]（跨日册不清零），得 %r" % (seqs,))
    if [len(rows_a), len(rows_b)] != [2, 1]:
        fails.append("T1: 日册行分布应 [2,1]，得 %r" % ([len(rows_a), len(rows_b)],))
    # 多流同目录＝{prefix:int} 单文件多流互不踩（H-1 甲载体面）
    g = cp.Recorder(d, "gate-events")
    g.write({"ts": "2031-01-02 11:00:00", "event": "admitted"})
    g.write({"ts": "2031-01-02 11:00:01", "event": "queued"})
    r2 = cp.Recorder(d, "requests")   # 新实例装载 sidecar＝requests 计数不腐
    r2.write({"ts": "2031-01-02 12:00:00", "model": "m"})
    if not drain(r, g, r2):
        fails.append("T1: flush_seq 未在预算内收干（重绑腿失能）")
    try:
        doc = json.load(open(sidecar_path(d), encoding="utf-8"))
    except Exception as exc:
        doc = None
        fails.append("T1: sidecar 读失败 %r" % (exc,))
    if isinstance(doc, dict) and doc.get("requests") != 4:
        fails.append("T1: sidecar[requests] 应 4（gate-events 两行零踩），得 %r" % (doc,))
    if isinstance(doc, dict) and doc.get("gate-events") != 2:
        fails.append("T1: sidecar[gate-events] 应 2，得 %r" % (doc,))
    rows_c = read_book(d, "requests", "2031-01-02") or []
    if [row.get("seq") for row in rows_c] != [3, 4]:
        fails.append("T1: 重实例化后续号应 [3,4]，得 %r" % ([row.get("seq") for row in rows_c],))
    ge = read_book(d, "gate-events", "2031-01-02") or []
    if [row.get("seq") for row in ge] != [1, 2]:
        fails.append("T1: gate-events 流独立计数应 [1,2]，得 %r" % ([row.get("seq") for row in ge],))
    return fails


# ---------------------------------------------------------------------------
# T2 零覆盖钉（已有键零覆盖零重排＝H-3 甲载体·自带键不消耗计数器）
# ---------------------------------------------------------------------------
def t2():
    fails = []
    d = fresh("t2")
    r = cp.Recorder(d, "requests")
    variants = [(42, "int 变体"), ("queued-7", "str 变体"), (None, "None 变体")]
    for i, (v, _tag) in enumerate(variants):
        r.write({"ts": "2031-02-01 09:00:0%d" % i, "seq": v})
    rows = read_book(d, "requests", "2031-02-01") or []
    if len(rows) != 3:
        fails.append("T2: 应三行，得 %d" % len(rows))
    for i, (v, tag) in enumerate(variants):
        if len(rows) > i:
            got = rows[i].get("seq", "<缺键>")
            if json.dumps(got) != json.dumps(v):
                fails.append("T2: %s 写出行 seq 应原样 %r，得 %r" % (tag, v, got))
    r.write({"ts": "2031-02-01 09:00:09"})     # 零重排＝自带键行不挤号
    rows2 = read_book(d, "requests", "2031-02-01") or []
    if len(rows2) == 4 and rows2[3].get("seq") != 1:
        fails.append("T2: 自带键行不消耗计数器→后续注入应 1，得 %r" % (rows2[3].get("seq"),))
    if not drain(r):
        fails.append("T2: flush_seq 未收干")
    try:
        doc = json.load(open(sidecar_path(d), encoding="utf-8"))
    except Exception:
        doc = None
    if isinstance(doc, dict) and doc.get("requests") != 1:
        fails.append("T2: sidecar[requests] 应 1（三枚自带键零计数），得 %r" % (doc,))
    return fails


# ---------------------------------------------------------------------------
# T3 续号钉（载体落位两变体＝in-process 重实例化＋子进程真重启）
# ---------------------------------------------------------------------------
def t3():
    fails = []
    d = fresh("t3")
    r = cp.Recorder(d, "requests")
    for i in range(3):
        r.write({"ts": "2031-03-01 08:00:0%d" % i, "model": "m"})
    if not drain(r):
        fails.append("T3: 首轮 flush 未收干（sidecar 装载面无从直证）")
    # 变体一＝in-process 重实例化（fresh 状态·sidecar 装载）
    r2 = cp.Recorder(d, "requests")
    if r2._seq != 3:
        fails.append("T3a: 重实例化装载 last-seq 应 3，得 %r" % (r2._seq,))
    r2.write({"ts": "2031-03-01 08:00:09", "probe": "inproc"})
    rows = read_book(d, "requests", "2031-03-01") or []
    if not rows or rows[-1].get("seq") != 4:
        fails.append("T3a: 重实例化首行 seq 应 4，得 %r" % (rows[-1].get("seq") if rows else None,))
    # 变体二＝子进程真重启（fresh import＝装载链完整·退出前 flush 收干）
    script = (
        "import sys, os\n"
        "sys.path.insert(0, %r)\n"
        "import collector_proxy as cp\n"
        "r = cp.Recorder(%r, 'requests')\n"
        "assert r._seq == 4, 'loaded last-seq = %%r' %% r._seq\n"
        "r.write({'ts': '2031-03-01 08:00:10', 'probe': 'restart'})\n"
        "assert r.flush_seq(timeout=3.0), 'flush failed'\n"
        % (os.path.join(ROOT, "gateway"), d)
    )
    proc = subprocess.run([sys.executable, "-c", script],
                          capture_output=True, timeout=30)
    if proc.returncode != 0:
        fails.append("T3b: 重启子进程续号装载失败 rc=%s stderr=%r"
                     % (proc.returncode, proc.stderr[-240:]))
    rows = read_book(d, "requests", "2031-03-01") or []
    restart_row = next((x for x in rows if x.get("probe") == "restart"), None)
    if restart_row is None or restart_row.get("seq") != 5:
        fails.append("T3b: 重启后首行 seq 应 5，得 %r" % (restart_row,))
    return fails


# ---------------------------------------------------------------------------
# T4 历史行豁免钉（旧册逐字节差分＝空·append-only 不改史）
# ---------------------------------------------------------------------------
def t4():
    fails = []
    d = fresh("t4")
    old = book_path(d, "requests", "2031-04-01")
    legacy = (json.dumps({"ts": "2031-04-01 10:00:00", "model": "m", "prompt": 5},
                         ensure_ascii=False) + "\n"
              + json.dumps({"ts": "2031-04-01 10:00:01", "model": "m", "prompt": 6},
                           ensure_ascii=False) + "\n").encode("utf-8")
    with open(old, "wb") as f:
        f.write(legacy)
    with open(sidecar_path(d), "w", encoding="utf-8") as f:
        json.dump({"requests": 5}, f)     # sidecar 在位＝不触尾行推导
    before = open(old, "rb").read()
    r = cp.Recorder(d, "requests")
    r.write({"ts": "2031-04-02 10:00:00", "model": "m"})
    after = open(old, "rb").read()
    if before != after:
        fails.append("T4: 旧日册差分非空＝append-only 击穿")
    new_rows = read_book(d, "requests", "2031-04-02") or []
    if not new_rows or new_rows[0].get("seq") != 6:
        fails.append("T4: 新行 seq 应续 6，得 %r" % (new_rows[0].get("seq") if new_rows else None,))
    legacy_rows = read_book(d, "requests", "2031-04-01") or []
    if any("seq" in row for row in legacy_rows):
        fails.append("T4: 历史行被补号＝违历史行豁免（不改史）")
    return fails


# ---------------------------------------------------------------------------
# T5 fail-soft 钉（sidecar 不可重绑＝目录占位夹具·跨平台确定失败）
# ---------------------------------------------------------------------------
def t5():
    fails = []
    d = fresh("t5")
    os.mkdir(sidecar_path(d))            # 目录占位＝temp 可写、replace 必败
    buf = io.StringIO()
    try:
        with redirect_stdout(buf):
            r = cp.Recorder(d, "requests")
            for i in range(3):
                r.write({"ts": "2031-05-01 07:00:0%d" % i, "model": "m"})
            drained = r.flush_seq(timeout=2.0)   # 预算内重绑必败＝归因应在场
    except Exception as exc:
        return ["T5: sidecar 不可重绑下 write() raise %r（fail-open 律破）" % (exc,)]
    out = buf.getvalue()
    if drained:
        fails.append("T5: 目录占位下 flush 不应成功收干（replace 必败）")
    if "last-seq persist failed" not in out:
        fails.append("T5: 归因行缺席（重绑失败须一行归因）out=%r" % (out[-200:],))
    rows = read_book(d, "requests", "2031-05-01") or []
    if [row.get("seq") for row in rows] != [1, 2, 3]:
        fails.append("T5: 内存序号应连续 [1,2,3]（记账永不阻塞），得 %r"
                     % ([row.get("seq") for row in rows],))
    return fails


# ---------------------------------------------------------------------------
# T6 恢复链钉（缺 sidecar→尾行推导／撕裂尾不可见／尾行无 seq→从1＋归因／无册→从1＋归因）
# ---------------------------------------------------------------------------
def t6():
    fails = []
    # (a) 尾行推导正确（sidecar 缺位）
    d = fresh("t6a")
    with open(book_path(d, "requests", "2031-06-01"), "w", encoding="utf-8") as f:
        f.write(json.dumps({"ts": "2031-06-01 01:00:00", "seq": 5}) + "\n")
        f.write(json.dumps({"ts": "2031-06-01 01:00:01", "seq": 7}) + "\n")
    r = cp.Recorder(d, "requests")
    if r._seq != 7:
        fails.append("T6a: 尾行推导应 7，得 %r" % (r._seq,))
    # (b) 撕裂尾行不可见（同出口读腿 cut 制）＝仍取末条完整行
    d = fresh("t6b")
    with open(book_path(d, "requests", "2031-06-02"), "w", encoding="utf-8") as f:
        f.write(json.dumps({"ts": "2031-06-02 01:00:00", "seq": 11}) + "\n")
        f.write('{"ts": "2031-06-02 01:00:01", "seq": 99')   # 撕裂尾＝无换行半行
    r = cp.Recorder(d, "requests")
    if r._seq != 11:
        fails.append("T6b: 撕裂尾应回落末完整行 11，得 %r" % (r._seq,))
    # (c) 尾行无 seq→从 1＋归因行
    d = fresh("t6c")
    with open(book_path(d, "requests", "2031-06-03"), "w", encoding="utf-8") as f:
        f.write(json.dumps({"ts": "2031-06-03 01:00:00", "model": "m"}) + "\n")
    buf = io.StringIO()
    with redirect_stdout(buf):
        r = cp.Recorder(d, "requests")
    if r._seq != 0:
        fails.append("T6c: 尾行无 seq 应从 1 起（起点面），_seq 应 0，得 %r" % (r._seq,))
    if "recovery starts from 1" not in buf.getvalue():
        fails.append("T6c: 一行归因缺席")
    r.write({"ts": "2031-06-03 01:00:02"})
    rows = read_book(d, "requests", "2031-06-03") or []
    if rows and rows[-1].get("seq") != 1:
        fails.append("T6c: 首注入应 1，得 %r" % (rows[-1].get("seq"),))
    # (d) 无册无 sidecar→从 1＋归因
    d = fresh("t6d")
    buf = io.StringIO()
    with redirect_stdout(buf):
        r = cp.Recorder(d, "requests")
    if r._seq != 0 or "recovery starts from 1" not in buf.getvalue():
        fails.append("T6d: 无册应从 1＋归因，得 _seq=%r out=%r" % (r._seq, buf.getvalue()[-160:]))
    # (e) sidecar 落后日册尾行＝装载取 max＝重绑滞后不影响续号正确性
    d = fresh("t6e")
    with open(book_path(d, "requests", "2031-06-04"), "w", encoding="utf-8") as f:
        f.write(json.dumps({"ts": "2031-06-04 01:00:00", "seq": 9}) + "\n")
    with open(sidecar_path(d), "w", encoding="utf-8") as f:
        json.dump({"requests": 7}, f)     # sidecar 落后（重绑滞后形制）
    r = cp.Recorder(d, "requests")
    if r._seq != 9:
        fails.append("T6e: 落后 sidecar 应被尾行 max 修正＝装载应 9，得 %r" % (r._seq,))
    return fails


# ---------------------------------------------------------------------------
# T7 出口正交钉（_metering_exit_payload 读腿·行键等集＋offset 游标语义零受影响）
# ---------------------------------------------------------------------------
class _StubHandler:
    cfg = {"machine_id": "seqleg-guard-box", "listen": "127.0.0.1:1"}
    recorder = None
    reject_rec = None


def t7():
    fails = []
    d = fresh("t7")
    stub = _StubHandler()
    stub.recorder = cp.Recorder(d, "requests")
    stub.reject_rec = cp.Recorder(d, "rejects")
    for i in range(3):
        stub.recorder.write({"ts": "2031-07-01 06:00:0%d" % i, "model": "m", "prompt": i})
    stub.reject_rec.write({"ts": "2031-07-01 06:00:09", "auth_reject": True, "method": "GET"})
    src = read_book(d, "requests", "2031-07-01") or []
    if [row.get("seq") for row in src] != [1, 2, 3]:
        fails.append("T7 前置: 册内 seq 应 [1,2,3]，得 %r" % ([row.get("seq") for row in src],))
    status, payload = cp._metering_exit_payload(stub, "requests", None, None, 2000, 1048576)
    if status != 200 or not isinstance(payload, dict):
        return fails + ["T7: 出口应答非 200 envelope（status=%s）" % (status,)]
    out_rows = payload.get("rows") or []
    if len(out_rows) != len(src):
        fails.append("T7: 出口行数 %d != 册行数 %d" % (len(out_rows), len(src)))
    for i, (o, s) in enumerate(zip(out_rows, src)):
        if set(o) != set(s):                       # meter_exit G2 行键等集制滚用
            fails.append("T7: 第%d行键集不等 out^src=%r" % (i, set(o) ^ set(s)))
        elif o != s:
            fails.append("T7: 第%d行 JSON 等值破 %r != %r" % (i, o, s))
    size = os.path.getsize(book_path(d, "requests", "2031-07-01"))
    if payload.get("cursor_next") != size:
        fails.append("T7: offset 游标 cursor_next 应册末 %d，得 %r" % (size, payload.get("cursor_next")))
    status2, payload2 = cp._metering_exit_payload(stub, "requests", None, str(size), 2000, 1048576)
    if status2 != 200 or (payload2.get("rows") or []) != []:
        fails.append("T7: since=册末续拉应空 rows（offset 语义零受影响），得 %r" % (payload2,))
    # 写面零触（读腿零写＝册字节恒等·沿 meter_exit G5 制）
    before = open(book_path(d, "requests", "2031-07-01"), "rb").read()
    cp._metering_exit_payload(stub, "requests", None, "0", 2000, 1048576)
    if open(book_path(d, "requests", "2031-07-01"), "rb").read() != before:
        fails.append("T7: 读腿调用后册字节变化＝出口零写破")
    return fails


# ---------------------------------------------------------------------------
# G7 静态钉（ast：Recorder 族＋sidecar 腿 open() 模式闭集＝旧册零写·append 口唯一）
# ---------------------------------------------------------------------------
def g7_static():
    fails = []
    src = open(os.path.join(ROOT, "gateway", "collector_proxy.py"), encoding="utf-8")
    tree = ast.parse(src.read())
    cls = next((n for n in tree.body
                if isinstance(n, ast.ClassDef) and n.name == "Recorder"), None)
    if cls is None:
        return ["G7: 找不到 Recorder 类"]
    fn = next((n for n in tree.body
               if isinstance(n, ast.FunctionDef) and n.name == "_seq_rebind"), None)
    if fn is None:
        return ["G7: 找不到 _seq_rebind 腿（H-1 甲原子重绑体缺位）"]

    def modes_of(node):
        out = []
        for n in ast.walk(node):
            if isinstance(n, ast.Call) and getattr(n.func, "id", "") == "open":
                mode = None
                if len(n.args) >= 2 and isinstance(n.args[1], ast.Constant):
                    mode = n.args[1].value
                for kw in n.keywords:
                    if kw.arg == "mode" and isinstance(kw.value, ast.Constant):
                        mode = kw.value.value
                out.append((n, mode))
        return out

    rec_modes = modes_of(cls)
    # 现形制闭集＝Recorder 族＝日册 "a" 唯一写口＋装载读（None）一处
    # ＋尾行推导 "rb" 一处（sidecar "w" 居 _seq_rebind 腿＝类体零 "w"）
    got = sorted(str(m) for _c, m in rec_modes)
    if got != ["None", "a", "rb"]:
        fails.append("G7: Recorder 族 open 模式闭集应 {a, rb, None}，得 %r" % (got,))
    fn_modes = modes_of(fn)
    got2 = sorted(str(m) for _c, m in fn_modes)
    if got2 != ["None", "w"]:                       # sidecar 读一处＋temp "w" 一处
        fails.append("G7: _seq_rebind 腿 open 模式闭集应 {w, None}，得 %r" % (got2,))
    all_modes = [m for _c, m in rec_modes + fn_modes]
    mutating = [m for m in all_modes if m in ("r+b", "rb+", "a+", "w+")]
    if mutating:
        fails.append("G7: seq 族出现可变写模式 %r（旧册写形制）" % (mutating,))
    for call, m in rec_modes + fn_modes:            # "w" 只许 sidecar temp 名
        if m == "w":
            target = call.args[0] if call.args else None
            ok = isinstance(target, ast.Name) and target.id == "tmp"
            if not ok:
                fails.append("G7: \"w\" 写口非 sidecar temp（违 append 口唯一）")
    day_open = [c for c, m in rec_modes if m == "a"]
    if len(day_open) != 1:
        fails.append("G7: 日册 append 写口应唯一，得 %d 处" % (len(day_open),))
    return fails


# ---------------------------------------------------------------------------
def main():
    if os.path.isdir(SCRATCH):
        shutil.rmtree(SCRATCH, ignore_errors=True)
    os.makedirs(SCRATCH, exist_ok=True)

    t1_fails = t1()
    if t1_fails:
        for f in t1_fails:
            rec("T1 补号正格（跨日不清零＋多流 sidecar 并存）", False, f)
    else:
        rec("T1 补号正格（跨日不清零＋多流 sidecar 并存）", True)
    for label, fn in (("T2 零覆盖钉（已有键零覆盖零重排）", t2),
                      ("T3 续号钉（重实例化＋子进程真重启两变体）", t3),
                      ("T4 历史行豁免钉（旧册逐字节差分空）", t4),
                      ("T5 fail-soft 钉（sidecar 不可重绑不阻塞）", t5),
                      ("T6 恢复链钉（尾行推导/撕裂尾/从1＋归因/落后sidecar取max）", t6),
                      ("T7 出口正交钉（行键等集＋offset 游标）", t7),
                      ("G7 静态钉（Recorder 族＋重绑腿 open 模式闭集）", g7_static)):
        fails = fn()
        if fails:
            for f in fails:
                rec(label, False, f)
        else:
            rec(label, True)

    shutil.rmtree(SCRATCH, ignore_errors=True)
    red = [n for n, ok, _ in RESULTS if not ok]
    print("\n%d checks, %d green, %d red" % (len(RESULTS), len(RESULTS) - len(red), len(red)))
    return 1 if red else 0


if __name__ == "__main__":
    sys.exit(main())
