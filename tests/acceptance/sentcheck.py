#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
sentcheck.py — 呈拍前置预检闸（五臂闸体）·缺装补装件

租约票号＝TK-OPS-SENTCHECK-20261218-1（写域租约 437247de＝tests/acceptance/**＋.collab/returns/engineer/）
判据真源＝dev-discipline §三十二（T-RULE-SENTCHECK-01）·票面 §②（本件只实装不复写判据正文）
数据件真源指针＝tests/acceptance/sentcheck-lexicon.md（同目录·词表节＋白名单节单源＝本件不内联复制词表）

五臂＝A 词表命中／B 射程自证字段在场性／C 查重面（未裁确认在场性＋号段级＋关键词级＋上位已裁指针四校验）
      ／D 三形制行在场性／E 入链预检读数行在场性（SENTCHECK-E·只挂路一）
两路入域＝路一 命名式呈拍族闭集（文件名含「呈拍」＝.collab/commitments/ 三枚命名面定形现读）
          路二 内容形制判域（正文含呈拍形制关键词）＝NOTE-only 结构档
档位＝路一：B／C号段级／C在场性／C四校验／D／E＝BLOCK 档；A＋C关键词级＝词表过渡档（NOTE）
      路二：四臂（A/B/C/D）NOTE-only；E 臂不挂（卷目10 末句白纸）
      同时命中两路取更严＝路一档（卷目9 rev-R20 合并口径）

运行态＝缺省扫描态（无参或 --root）／投递前态（--target <file>）／自夹具态（--selftest）
exit 码闭集＝0（绿或仅 NOTE）／1（BLOCK 在场）／2（用法错·数据件缺位或缺节＝字段缺）
闸体只读只输出＝零写盘（被拦件尾段 append＝出件席位义务＝不入本闸）
"""

import os
import re
import sys
import subprocess
import tempfile
from datetime import date, datetime

# ---------------------------------------------------------------- 生效日门
# EFFECTIVE＝存量豁免机械承载位（票面 §②-1 T-RULE 目5 时间效力腿）。
# 取值口径＝「放行落链笔 author date＋一日施工窗＝施工轮现跑取数＝禁誊起草值」
#   （沿 reconcile-daily.py :35 verbatim 口径·票面 §②-1 白纸）。
# 本常数系 2026-12-19 施工轮现跑 `date` 取数落值（＝施工轮当日＋一日窗内）＝禁誊他值。
EFFECTIVE = date(2026, 12, 19)  # 施工轮现跑取数（date +%Y-%m-%d ＝ 2026-12-19）

HERE = os.path.dirname(os.path.abspath(__file__))
LEXICON_PATH = os.path.join(HERE, "sentcheck-lexicon.md")

# 归因码闭集＝五臂各具名（卷目7①＝归因码＋拟呈题面＋时点；E 臂具名沿卷目10）
CODE_A = "SENTCHECK-A"
CODE_B = "SENTCHECK-B"
CODE_C = "SENTCHECK-C"
CODE_D = "SENTCHECK-D"
CODE_E = "SENTCHECK-E"

# 路一命名面（.collab/commitments/ 三枚现读定形＝呈拍简报-*／呈拍卡-*＝公共子串「呈拍」）
PATH1_NAME_KEYS = ("呈拍",)
# 路二内容形制关键词（三形制行名＋呈拍/候裁目锚＝卷目9 内容形制判域）
PATH2_KEYS = ("问题三句话", "选项一行话", "单一拍板点", "呈拍", "候裁")
# D 臂三形制行（卷目2 行 362 判据①机械臂＝逐行在场性）
FORM3 = ("问题三句话", "选项一行话", "单一拍板点")
# B 臂射程自证标记（目2②＝「射程自证」标记行／「人类射程内」自证行两形制）
RANGE_MARKS = ("射程自证", "人类射程内")
# C 臂未裁确认字段（目2③）
UNRULIED_MARK = "未裁确认"
# E 臂入链预检读数行标记（目10）
PREAD_MARK = "预检读数行"
# 上位已裁指针标记（目6 四校验入口）
POINTER_MARK = "上位已裁"
# 裁定行族（对账源一＝.collab/decisions/ 递归·节题与裁定行族）
RULING_LINE_RE = re.compile(r"(?:裁定|已裁|终裁|裁决)\s*[:：]")
# 号段抽取（票号／裁决号段＝闭集正则族＝机械粒度＝不判语义）
ID_RES = (
    re.compile(r"TK-[A-Z]+-\d{8}-\d+[A-Za-z0-9-]*"),
    re.compile(r"D-\d{8}-[A-Za-z0-9-]+"),
    re.compile(r"HR-\d{8}-[A-Za-z0-9-]+"),
    re.compile(r"EXT-\d{4}-\d{2}-\d{2}[A-Za-z0-9-]*"),
    re.compile(r"OPS-\d{4}-[A-Z0-9-]+"),
    re.compile(r"DEF-LIVE-\d+"),
    re.compile(r"RELEASE-[A-Z0-9-]+"),
)
# 上位已裁指针解析（径体:行号＋「节题」）
PTR_PATH_RE = re.compile(r"[A-Za-z0-9_./-]+\.(?:md|txt|py)")
PTR_LINENO_RE = re.compile(r"[:：](\d+)")
PTR_TITLE_RE = re.compile(r'[「"](.+?)[」"]')

SCAN_DIRS = (".collab/commitments", ".collab/decisions", ".collab/board")
RULING_SOURCE_DIR = ".collab/decisions"  # 对账源一具名


# ---------------------------------------------------------------- 数据件消费
def load_lexicon(path=LEXICON_PATH):
    """节题「## 词表节」下「- 」起行＝词表条目集；「## 白名单节」下同形制＝白名单集。
    节题缺位＝字段缺＝exit 2 路径。"""
    try:
        text = _read(path)
    except OSError:
        return None, None, "数据件缺位＝%s" % path
    lines = text.splitlines()

    def section(title_re):
        start = None
        for i, ln in enumerate(lines):
            if title_re.match(ln):
                start = i + 1
                break
        if start is None:
            return None
        items = []
        for ln in lines[start:]:
            if ln.startswith("## "):
                break
            if ln.startswith("- "):
                item = ln[2:].strip()
                # 词面白名单条目判据＝不含等号（数据件注记行形制＝「- X＝…」出处/说明行
                # ＝携等号不入条目集；词面本体不携等号＝数据件行级形制消费口径）
                if item and "＝" not in item and "=" not in item:
                    items.append(item)
        return items

    lex = section(re.compile(r"^##\s*词表节"))
    white = section(re.compile(r"^##\s*白名单节"))
    if lex is None:
        return None, None, "数据件缺节＝词表节"
    if white is None:
        return None, None, "数据件缺节＝白名单节"
    return lex, white, None


def _read(path):
    with open(path, "r", encoding="utf-8", errors="replace") as fh:
        return fh.read()


# ---------------------------------------------------------------- 时间效力门
def file_date(root, path):
    """件日期＝git 首次添加笔 author date（只读）；未跟踪／无 git＝回退 mtime。"""
    rel = os.path.relpath(path, root).replace(os.sep, "/")
    try:
        out = subprocess.run(
            ["git", "-C", root, "log", "--diff-filter=A", "--format=%ad",
             "--date=short", "-1", "--", rel],
            capture_output=True, text=True, timeout=10,
        )
        s = (out.stdout or "").strip().splitlines()
        if s and s[0]:
            return datetime.strptime(s[0], "%Y-%m-%d").date()
    except (OSError, ValueError, subprocess.SubprocessError):
        pass
    try:
        return date.fromtimestamp(os.path.getmtime(path))
    except OSError:
        return date.max


def within_effective(d):
    """生效日后（含生效日当日＝闸落盘当笔起）＝入判据域；之前＝存量豁免。"""
    return d >= EFFECTIVE


# ---------------------------------------------------------------- 判据面
def domain_of(path, lines_text):
    name = os.path.basename(path)
    p1 = any(k in name for k in PATH1_NAME_KEYS)
    p2 = (not p1) and any(k in lines_text for k in PATH2_KEYS)
    return p1, p2


def extract_ids(text):
    ids = set()
    for rx in ID_RES:
        ids.update(rx.findall(text))
    return ids


def ruling_lines(root):
    """对账源一＝.collab/decisions/ 递归节题与裁定行族（名目级在场＝不判内部名录）。"""
    out = []
    base = os.path.join(root, RULING_SOURCE_DIR)
    for dirpath, _dirs, files in os.walk(base):
        for fn in files:
            if not fn.endswith(".md"):
                continue
            try:
                for ln in _read(os.path.join(dirpath, fn)).splitlines():
                    if RULING_LINE_RE.search(ln):
                        out.append(ln)
            except OSError:
                continue
    return out


def extract_pointers(text):
    """上位已裁指针行＝携标记行＋径体＋行号＋「节题」四要素抽取。"""
    ptrs = []
    for ln in text.splitlines():
        if POINTER_MARK not in ln:
            continue
        pm = PTR_PATH_RE.search(ln)
        lm = PTR_LINENO_RE.search(ln)
        tm = PTR_TITLE_RE.search(ln)
        ptrs.append({
            "line": ln,
            "path": pm.group(0) if pm else None,
            "lineno": int(lm.group(1)) if lm else None,
            "title": tm.group(1) if tm else None,
        })
    return ptrs


def four_check(ptr, root):
    """上位已裁指针四校验＝径体在册 ∧ 行号界内 ∧ 节题存在词首界 ∧ 同处性
    （卷目6 行 366 verbatim 实装含 rev-R16 两处补）。返回失败清单（空＝四校全过）。"""
    fails = []
    if not ptr["path"]:
        fails.append("校验一径体在册＝指针行缺径体")
        return fails
    target = os.path.normpath(os.path.join(root, ptr["path"]))
    if not os.path.isfile(target):
        fails.append("校验一径体在册＝径体不在册＝%s" % ptr["path"])
        return fails
    try:
        lines = _read(target).splitlines()
    except OSError:
        fails.append("校验一径体在册＝径体不可读")
        return fails
    ln_ = ptr["lineno"]
    if ln_ is None:
        fails.append("校验二行号界内＝指针行缺行号")
    elif not (1 <= ln_ <= len(lines)):
        fails.append("校验二行号界内＝行号越界＝%s" % ln_)
    title = ptr["title"]
    if not title:
        fails.append("校验三节题存在词首界＝指针行缺「节题」")
        return fails
    rx = re.compile(r"^[ \t]*(?:#{1,6}[ \t]*)?" + re.escape(title))
    hits = [i + 1 for i, l in enumerate(lines) if rx.match(l)]
    if not hits:
        fails.append("校验三节题存在词首界＝所指册内无词首界节题＝%s" % title)
        return fails
    # 同处性＝节题命中与所指行号同册 ∧ 节题在所指行之上（同处一段）
    if ln_ is not None and not any(h <= ln_ for h in hits):
        fails.append("校验四同处性＝节题与所指行不同处（节题行号均晚于所指行）")
    return fails


def check_file(path, root, lex, white, rulings):
    """单件判据面＝返回 (域读数, findings[(code,sev,detail)], exempt)。"""
    d = file_date(root, path)
    if not within_effective(d):
        return ("豁免（件日期 %s＜生效日 %s）" % (d, EFFECTIVE), [], True)
    text = _read(path)
    lines = text.splitlines()
    p1, p2 = domain_of(path, text)
    if not (p1 or p2):
        return ("不入域", [], False)
    dom = "路一" if p1 else "路二"  # 同时命中取更严＝路一（p1 优先）
    block_sev = "BLOCK" if p1 else "NOTE"  # 路二四臂 NOTE-only 结构档
    f = []

    # A 臂＝词表命中（NOTE 过渡档＝两路同档＝目7 到期机制 owner 升档须显式登记）
    for w in lex:
        if w in text:
            f.append((CODE_A, "NOTE", "词表命中＝%s（词表过渡档）" % w))

    # B 臂＝射程自证字段在场性（反向命中臂不建＝目8 白纸；白名单闸在册＝空集退单侧）
    if not any(any(m in ln for m in RANGE_MARKS) for ln in lines):
        f.append((CODE_B, block_sev,
                  "射程自证字段缺位（白名单闸在册枚数＝%d＝空集退单侧＝判定权属决策者则）"
                  % len(white)))

    # C 臂①＝未裁确认字段在场性
    if not any(UNRULIED_MARK in ln for ln in lines):
        f.append((CODE_C, block_sev, "未裁确认字段缺位"))
    # C 臂②＝号段级查重（对账源一＝裁定行族）
    # 号段抽取面＝非指针行（上位已裁指针行内的号段系明示「已裁上位」引用＝走四校验＝不算复呈）
    ids = extract_ids("\n".join(ln for ln in lines if POINTER_MARK not in ln))
    rl = rulings
    for i in sorted(ids):
        if any(i in ln for ln in rl):
            f.append((CODE_C, block_sev, "号段级重复＝%s 现载裁定行族（已裁复呈案型）" % i))
    # C 臂③④＝上位已裁指针四校验／无指针＝登记级敞口具名一行
    ptrs = extract_pointers(text)
    if ptrs:
        for ptr in ptrs:
            for fail in four_check(ptr, root):
                f.append((CODE_C, block_sev, "上位已裁指针四校验失败＝%s" % fail))
    else:
        f.append((CODE_C, "NOTE",
                  "上位已裁指针缺位＝无二级节题面改指或人工兜底＝登记级敞口具名"))

    # D 臂＝三形制行逐行在场性
    for k in FORM3:
        if not any(k in ln for ln in lines):
            f.append((CODE_D, block_sev, "三形制行缺位＝%s" % k))

    # E 臂＝入链预检读数行在场性（只挂路一＝路二不挂）
    if p1 and not any(PREAD_MARK in ln for ln in lines):
        f.append((CODE_E, "BLOCK", "入链预检读数行缺位（SENTCHECK-E）"))

    return (dom, f, False)


def keyword_recurrence(items, lex, target_path=None):
    """C 臂关键词级＝词表词在查重窗内跨件复现（NOTE 过渡档）。
    items＝[(path, text_or_None)]（已过滤豁免/不入域）；查重窗＝生效日门内件集。
    跨件语义＝扫描态窗内含本体＝须≥2 枚件命中才算复现；投递前态窗排除本体＝≥1 枚即跨件。"""
    notes = []
    min_hits = 1 if target_path is not None else 2
    for w in lex:
        hits = []
        for path, text in items:
            if target_path is not None and os.path.abspath(path) == os.path.abspath(target_path):
                continue
            t = text if text is not None else _read(path)
            if w in t:
                hits.append(path)
        if len(hits) >= min_hits:
            notes.append((CODE_C, "NOTE",
                          "关键词级跨件复现＝%s 载于 %d 枚窗内件（词表过渡档）" % (w, len(hits))))
    return notes


# ---------------------------------------------------------------- 出态面
def attribution_lines(findings, path, now_iso):
    """归因行＝归因码＋拟呈题面＋时点（卷目7① 形制＝闸体只输出不写盘）。"""
    title = os.path.basename(path)
    try:
        for ln in _read(path).splitlines():
            if ln.startswith("# "):
                title = ln[2:].strip()
                break
    except OSError:
        pass
    out = []
    for code, sev, detail in findings:
        out.append("归因｜%s｜%s｜%s｜拟呈题面=%s｜时点=%s" % (code, sev, detail, title, now_iso))
    return out


def reading_line(command, exit_code, counts):
    """读数行形制＝命令 verbatim＋exit 码＋三判据计数（卷目1 行 361 verbatim 沿）。
    三判据＝①用词面 ②射程面 ③查重面（卷目2 行 362 映射）。"""
    return ("预检读数行｜%s｜exit=%d｜用词面命中=%d｜射程面在场=%s｜"
            "查重面(号段级重复=%d·关键词级复现=%d)"
            % (command, exit_code, counts["A"], counts["B"],
               counts["Cid"], counts["Ckw"]))


def count_for_summary(findings, kw_notes, range_ok):
    return {
        "A": sum(1 for c, s, d in findings if c == CODE_A),
        "B": "是" if range_ok else "否",
        "Cid": sum(1 for c, s, d in findings if c == CODE_C and "号段级" in d),
        "Ckw": len(kw_notes),
        "BLOCK": sum(1 for c, s, d in findings if s == "BLOCK"),
        "NOTE": sum(1 for c, s, d in findings if s == "NOTE") + len(kw_notes),
    }


# ---------------------------------------------------------------- 扫描态
def scan_md(root):
    out = []
    for d in SCAN_DIRS:
        base = os.path.join(root, d)
        if not os.path.isdir(base):
            continue
        for dirpath, _dirs, files in os.walk(base):
            for fn in sorted(files):
                if fn.endswith(".md"):
                    out.append(os.path.join(dirpath, fn))
    return sorted(out)


def run_scan(root, command, lex, white, out=None):
    w = out if out is not None else sys.stdout
    rulings = ruling_lines(root)
    files = scan_md(root)
    findings_total = 0
    blocked = 0
    noted = 0
    exempt = 0
    inbox_files = 0
    kw_items = []
    per_file = []
    for path in files:
        dom, f, ex = check_file(path, root, lex, white, rulings)
        if ex:
            exempt += 1
            print("%s｜%s" % (dom, os.path.relpath(path, root).replace(os.sep, "/")), file=w)
            continue
        if dom == "不入域":
            print("%s｜%s" % (dom, os.path.relpath(path, root).replace(os.sep, "/")), file=w)
            continue
        inbox_files += 1
        text = _read(path)
        kw_items.append((path, text))
        per_file.append((path, f))
    kw_findings = keyword_recurrence(kw_items, lex)
    now_iso = datetime.now().strftime("%Y-%m-%dT%H:%M:%S")
    for path, f in per_file:
        for line in attribution_lines(f + [], path, now_iso):
            print(line, file=w)
        findings_total += len(f)
        blocked += sum(1 for c, s, d in f if s == "BLOCK")
        noted += sum(1 for c, s, d in f if s == "NOTE")
    for code, sev, detail in kw_findings:
        print("归因｜%s｜%s｜%s｜拟呈题面=（跨件查重窗）｜时点=%s" % (code, sev, detail, now_iso), file=w)
    noted += len(kw_findings)
    findings_total += len(kw_findings)
    exit_code = 1 if blocked else 0
    counts = {
        "A": sum(1 for path, f in per_file for c, s, d in f if c == CODE_A),
        "B": "入域件射程在场=%d/%d" % (
            sum(1 for path, f in per_file
                if not any(c == CODE_B for c, s, d in f)), inbox_files),
        "Cid": sum(1 for path, f in per_file for c, s, d in f if c == CODE_C and "号段级" in d),
        "Ckw": len(kw_findings),
    }
    print("扫描面｜件=%d 入域=%d 豁免=%d 不入域=%d｜BLOCK=%d NOTE=%d｜生效日=%s｜白名单在册=%d"
          % (len(files), inbox_files, exempt, len(files) - inbox_files - exempt,
             blocked, noted, EFFECTIVE, len(white)), file=w)
    print(reading_line(command, exit_code, counts), file=w)
    return exit_code


def run_target(root, target, command, lex, white):
    path = os.path.abspath(target)
    if not os.path.isfile(path):
        print("字段缺｜目标件不存在＝%s" % target, file=sys.stderr)
        return 2
    rulings = ruling_lines(root)
    dom, f, ex = check_file(path, root, lex, white, rulings)
    if ex:
        print("豁免（件日期 %s＜生效日 %s）｜%s" % (file_date(root, path), EFFECTIVE, target))
        print(reading_line(command, 0, {"A": 0, "B": "豁免", "Cid": 0, "Ckw": 0}))
        return 0
    if dom == "不入域":
        print("不入域｜%s（命名面与内容形制两路皆不命中）" % target)
    # 关键词级查重＝对扫描面其余件
    others = [(p, None) for p in scan_md(root) if os.path.abspath(p) != path]
    kw_items = []
    for p, _ in others:
        if not within_effective(file_date(root, p)):
            continue
        pd, pf, pe = check_file(p, root, lex, white, rulings)
        if pe or pd == "不入域":
            continue
        kw_items.append((p, None))
    kw_findings = keyword_recurrence(kw_items, lex, target_path=path)
    now_iso = datetime.now().strftime("%Y-%m-%dT%H:%M:%S")
    for line in attribution_lines(f, path, now_iso):
        print(line)
    for code, sev, detail in kw_findings:
        print("归因｜%s｜%s｜%s｜拟呈题面=（跨件查重窗）｜时点=%s" % (code, sev, detail, now_iso))
    blocked = sum(1 for c, s, d in f if s == "BLOCK")
    # 投递前态＝字段缺即非零：路一 BLOCK 档在场＝exit 1
    exit_code = 1 if blocked else 0
    range_ok = not any(c == CODE_B for c, s, d in f)
    counts = {
        "A": sum(1 for c, s, d in f if c == CODE_A),
        "B": "是" if range_ok else "否",
        "Cid": sum(1 for c, s, d in f if c == CODE_C and "号段级" in d),
        "Ckw": len(kw_findings),
    }
    print("域=%s｜BLOCK=%d NOTE=%d｜白名单在册=%d"
          % (dom, blocked,
             sum(1 for c, s, d in f if s == "NOTE") + len(kw_findings), len(white)))
    print(reading_line(command, exit_code, counts))
    return exit_code


# ---------------------------------------------------------------- 自夹具态
def selftest(root, lex, white):
    """内置自夹具＝五臂正反各 ≥3＋C 臂四校验正反＋E 臂 BLOCK＋EFFECTIVE 两态各一。
    夹具临时件居仓根 .scratch/TK-OPS-SENTCHECK-20261218-1/＝跑毕自清。"""
    if len(lex) < 1:
        print("字段缺｜词表节空集＝自夹具不可跑", file=sys.stderr)
        return 2
    w0, w1, w2 = lex[0], lex[1 % len(lex)], lex[2 % len(lex)]
    scratch = os.path.join(root, ".scratch", "TK-OPS-SENTCHECK-20261218-1")
    # 夹具子目录＝本窗唯一名（fx-<pid>）＝不触旧窗残件；跑毕自清＝只清本窗子件
    fx = os.path.join(scratch, "fx-%d" % os.getpid())
    os.makedirs(os.path.join(fx, ".collab/commitments"), exist_ok=True)
    os.makedirs(os.path.join(fx, ".collab/decisions"), exist_ok=True)
    os.makedirs(os.path.join(fx, ".collab/board"), exist_ok=True)

    def purge_dir_tree(base):
        """跑毕自清＝逐文件 os.remove＋自底向上 rmdir＝单操作粒度＝尽力而为
        （宿主删除保护拦单枚时不改变判据读数＝清理失败不入 exit 语义）。"""
        removed = 0
        try:
            for dirpath, dirs, files in os.walk(base, topdown=False):
                for fn in files:
                    try:
                        os.remove(os.path.join(dirpath, fn))
                        removed += 1
                    except OSError:
                        pass
                try:
                    os.rmdir(dirpath)
                except OSError:
                    pass
        except OSError:
            pass
        return removed

    def put(rel, text, past=False):
        p = os.path.join(fx, rel)
        with open(p, "w", encoding="utf-8") as fh:
            fh.write(text)
        if past:
            os.utime(p, (datetime(2020, 1, 1).timestamp(),) * 2)
        return p

    def compliant(extra_lines=(), name="呈拍卡-20261219-DEMO.md", pread=True):
        body = [
            "# 呈拍卡 DEMO",
            "## 一、问题三句话",
            "## 二、选项一行话",
            "## 三、单一拍板点",
            "**人类射程内自证**＝判定权属决策者",
            "**未裁确认**＝对账三源现跑零命中",
            "**上位已裁**＝.collab/decisions/RULING.md:3 「关于 D-20261218-PARENT-DEMO 的裁定」",
        ]
        if pread:
            body.append("**预检读数行**＝sentcheck --target exit=0")
        body.extend(extra_lines)
        return put(os.path.join(".collab/commitments", name), "\n".join(body) + "\n")

    rulings_fixture = [
        "# 裁决册夹具",
        "## 关于 D-20261218-PARENT-DEMO 的裁定",
        "裁定：D-20261218-PARENT-DEMO 按甲通过。",
        "裁定：TK-DEMO-20261219-1 既往已裁。",
    ]
    put(os.path.join(".collab/decisions", "RULING.md"), "\n".join(rulings_fixture) + "\n")

    cases = []  # (名, 期望[(code,sev)计数], 实际)

    def findings_of(p):
        dom, f, ex = check_file(p, fx, lex, white, ruling_lines(fx))
        return dom, f

    def expect(name, p, want_pairs, want_dom=None):
        dom, f = findings_of(p)
        got = {}
        for c, s, d in f:
            got[(c, s)] = got.get((c, s), 0) + 1
        # n>0＝在场断言（≥n）；n==0＝缺席断言（恰 0＝反例应零归因）
        ok = (want_dom is None or dom == want_dom) and all(
            (got.get(k, 0) >= n) if n > 0 else (got.get(k, 0) == 0)
            for k, n in want_pairs)
        cases.append((name, ok, dom, sorted(got.items())))

    # ---- A 臂：正例（应 NOTE 命中）×3
    expect("A-P1 词表词0命中→NOTE", compliant(("正文含「%s」一行。" % w0,), "呈拍卡-A1.md"),
           [( (CODE_A, "NOTE"), 1)], "路一")
    expect("A-P2 词表词1命中→NOTE", compliant(("正文含「%s」一行。" % w1,), "呈拍卡-A2.md"),
           [((CODE_A, "NOTE"), 1)])
    expect("A-P3 词表词2命中→NOTE", compliant(("正文含「%s」一行。" % w2,), "呈拍卡-A3.md"),
           [((CODE_A, "NOTE"), 1)])
    # ---- A 臂：反例（应零命中＝无 A 归因）×3
    def noA(name, body_line, fname):
        p = put(os.path.join(".collab/commitments", fname), "\n".join([
            "# %s" % fname, "问题三句话", "选项一行话", "单一拍板点",
            "射程自证", "未裁确认", "预检读数行", body_line]) + "\n")
        expect(name, p, [((CODE_A, "NOTE"), 0)])
    noA("A-N1 词面插空格不命中", "%s＝拆写不命中" % (list(w0)[0] + " " + "".join(list(w0)[1:]) if len(w0) > 1 else w0 + " "), "呈拍卡-AN1.md")
    noA("A-N2 ASCII 正文零命中", "pure ascii text no lexicon", "呈拍卡-AN2.md")
    noA("A-N3 词面尾缀扩展不命中", "".join(list(w0)[::-1]) + " 反写不命中", "呈拍卡-AN3.md")

    # ---- B 臂：正例（在场应绿）×3
    expect("B-P1 射程自证标记行在场", put(os.path.join(".collab/commitments", "呈拍卡-B1.md"),
           "\n".join(["# B1", "射程自证", "问题三句话", "选项一行话", "单一拍板点", "未裁确认", "预检读数行"]) + "\n"),
           [((CODE_B, "BLOCK"), 0)], "路一")
    expect("B-P2 人类射程内形制在场", put(os.path.join(".collab/commitments", "呈拍卡-B2.md"),
           "\n".join(["# B2", "人类射程内", "问题三句话", "选项一行话", "单一拍板点", "未裁确认", "预检读数行"]) + "\n"),
           [((CODE_B, "BLOCK"), 0)])
    expect("B-P3 路二射程在场＝零B", put(os.path.join(".collab/board", "note-B3.md"),
           "\n".join(["# B3", "呈拍形制关键词", "射程自证", "问题三句话", "选项一行话", "单一拍板点", "未裁确认"]) + "\n"),
           [((CODE_B, "NOTE"), 0)], "路二")
    # ---- B 臂：反例 ×3（路一 BLOCK／路一仅「射程」无标记 BLOCK／路二 NOTE-only）
    expect("B-N1 路一缺射程自证→BLOCK", put(os.path.join(".collab/commitments", "呈拍卡-BN1.md"),
           "\n".join(["# BN1", "问题三句话", "选项一行话", "单一拍板点", "未裁确认", "预检读数行"]) + "\n"),
           [((CODE_B, "BLOCK"), 1)])
    expect("B-N2 路一「射程」无自证标记→BLOCK", put(os.path.join(".collab/commitments", "呈拍卡-BN2.md"),
           "\n".join(["# BN2", "本件在射程之内", "问题三句话", "选项一行话", "单一拍板点", "未裁确认", "预检读数行"]) + "\n"),
           [((CODE_B, "BLOCK"), 1)])
    expect("B-N3 路二缺射程→NOTE-only", put(os.path.join(".collab/board", "note-BN3.md"),
           "\n".join(["# BN3", "呈拍候裁内容件", "问题三句话", "选项一行话", "单一拍板点", "未裁确认"]) + "\n"),
           [((CODE_B, "NOTE"), 1), ((CODE_B, "BLOCK"), 0)], "路二")

    # ---- C 臂：正例 ×3（号段不重复／未裁确认在场／四校验全过）
    expect("C-P1 号段不在裁定行族→零号段级", compliant((), "呈拍卡-C1.md"),
           [((CODE_C, "BLOCK"), 0)])
    expect("C-P2 未裁确认在场→零在场性归因", compliant((), "呈拍卡-C2.md"),
           [(("SENTCHECK-C", "BLOCK"), 0)])
    expect("C-P3 上位已裁指针四校验全过", compliant((), "呈拍卡-C3.md"),
           [((CODE_C, "BLOCK"), 0)])
    # ---- C 臂：反例（号段级重复→BLOCK／未裁确认缺→BLOCK／四校验四失败各一→BLOCK／关键词级跨件→NOTE）
    expect("C-N1 号段级重复→BLOCK", compliant(
        ("候裁项 TK-DEMO-20261219-1 复呈。",), "呈拍卡-CN1.md"),
        [((CODE_C, "BLOCK"), 1)])
    def cmiss(name, drop):
        lines = ["# %s" % name, "问题三句话", "选项一行话", "单一拍板点",
                 "射程自证", "预检读数行"]
        if drop != "conf":
            lines.append("未裁确认")
        if drop == "ptr":
            lines.append("上位已裁＝径体缺位 无行号 无节题")
        elif drop == "lineno":
            lines.append("上位已裁＝.collab/decisions/RULING.md:999 「关于 D-20261218-PARENT-DEMO 的裁定」")
        elif drop == "title":
            lines.append("上位已裁＝.collab/decisions/RULING.md:3 「不存在的节题」")
        elif drop == "coexist":
            lines.append("上位已裁＝.collab/decisions/RULING.md:1 「关于 D-20261218-PARENT-DEMO 的裁定」")
        elif drop == "path":
            lines.append("上位已裁＝.collab/decisions/MISSING.md:3 「关于 D-20261218-PARENT-DEMO 的裁定」")
        p = put(os.path.join(".collab/commitments", "呈拍卡-%s.md" % name), "\n".join(lines) + "\n")
        expect(name, p, [((CODE_C, "BLOCK"), 1)])
    cmiss("C-N2-自证字段缺位", "conf")
    cmiss("C-N3-四校验径体缺", "path")
    cmiss("C-N4-四校验行号越界", "lineno")
    cmiss("C-N5-四校验节题词首界失败", "title")
    cmiss("C-N6-四校验同处性失败", "coexist")
    # 关键词级＝词表词跨件复现→NOTE（A1/A2/A3 各携不同词＝另立两枚同词夹具测跨件）
    expect("C-N7-指针缺位登记级敞口NOTE", put(os.path.join(".collab/commitments", "呈拍卡-CN7.md"),
           "\n".join(["# CN7", "问题三句话", "选项一行话", "单一拍板点",
                      "射程自证", "未裁确认", "预检读数行"]) + "\n"),
           [(("SENTCHECK-C", "NOTE"), 1)])
    put(os.path.join(".collab/commitments", "呈拍卡-KW1.md"),
        "\n".join(["# KW1 正文含「%s」" % w0, "问题三句话", "选项一行话", "单一拍板点",
                   "射程自证", "未裁确认", "预检读数行"]) + "\n")
    put(os.path.join(".collab/commitments", "呈拍卡-KW2.md"),
        "\n".join(["# KW2 正文含「%s」" % w0, "问题三句话", "选项一行话", "单一拍板点",
                   "射程自证", "未裁确认", "预检读数行"]) + "\n")
    kws = keyword_recurrence(
        [(os.path.join(fx, ".collab/commitments", "呈拍卡-KW1.md"), None),
         (os.path.join(fx, ".collab/commitments", "呈拍卡-KW2.md"), None)], lex)
    cases.append(("C-N8-关键词级跨件复现→NOTE",
                  any(s == "NOTE" and "关键词级" in d for c, s, d in kws),
                  "kw", sorted(set((c, s) for c, s, d in kws))))
    p_same = put(os.path.join(".collab/commitments", "呈拍卡-C9.md"),
                 "\n".join(["# C9 正文含「%s」与「%s」" % (w0, w0),
                            "问题三句话", "选项一行话", "单一拍板点",
                            "射程自证", "未裁确认", "预检读数行"]) + "\n")
    kw_single = keyword_recurrence([(p_same, None)], lex)
    cases.append(("C-P4-同件复现不算跨件", len(kw_single) == 0, "kw", []))

    # ---- D 臂：正例 ×3（三形制行齐三形制变体）
    expect("D-P1 三形制节题形制在场", compliant((), "呈拍卡-D1.md"),
           [((CODE_D, "BLOCK"), 0)])
    expect("D-P2 三形制加粗行形制在场", put(os.path.join(".collab/commitments", "呈拍卡-D2.md"),
           "\n".join(["# D2", "**问题三句话**", "**选项一行话**", "**单一拍板点**",
                      "射程自证", "未裁确认", "预检读数行"]) + "\n"),
           [((CODE_D, "BLOCK"), 0)])
    expect("D-P3 三形制行内嵌形制在场", put(os.path.join(".collab/commitments", "呈拍卡-D3.md"),
           "\n".join(["# D3", "问：问题三句话如下", "答：选项一行话如下", "拍：单一拍板点如下",
                      "射程自证", "未裁确认", "预检读数行"]) + "\n"),
           [((CODE_D, "BLOCK"), 0)])
    # ---- D 臂：反例 ×3
    expect("D-N1 缺选项一行话→BLOCK×1", put(os.path.join(".collab/commitments", "呈拍卡-DN1.md"),
           "\n".join(["# DN1", "问题三句话", "单一拍板点", "射程自证", "未裁确认", "预检读数行"]) + "\n"),
           [((CODE_D, "BLOCK"), 1)])
    expect("D-N2 缺单一拍板点→BLOCK×1", put(os.path.join(".collab/commitments", "呈拍卡-DN2.md"),
           "\n".join(["# DN2", "问题三句话", "选项一行话", "射程自证", "未裁确认", "预检读数行"]) + "\n"),
           [((CODE_D, "BLOCK"), 1)])
    expect("D-N3 三形制全缺→BLOCK×3", put(os.path.join(".collab/commitments", "呈拍卡-DN3.md"),
           "\n".join(["# DN3", "射程自证", "未裁确认", "预检读数行"]) + "\n"),
           [((CODE_D, "BLOCK"), 3)])

    # ---- E 臂：正例 ×3
    expect("E-P1 预检读数行在场→零E", compliant((), "呈拍卡-E1.md"),
           [((CODE_E, "BLOCK"), 0)])
    expect("E-P2 读数行命令形制在场→零E", compliant(
        ("预检读数行＝sentcheck --target 本件 exit=0 用词面命中=0",), "呈拍卡-E2.md"),
        [((CODE_E, "BLOCK"), 0)])
    expect("E-P3 路二不挂E臂", put(os.path.join(".collab/board", "note-EP3.md"),
           "\n".join(["# EP3", "呈拍内容形制", "问题三句话", "选项一行话", "单一拍板点",
                      "射程自证", "未裁确认"]) + "\n"),
           [((CODE_E, "BLOCK"), 0), (("SENTCHECK-E", "NOTE"), 0)], "路二")
    # ---- E 臂：反例 ×3（含 E 臂 BLOCK 格＝票面 G-S1 点名）
    expect("E-N1 路一缺读数行→BLOCK",
           put(os.path.join(".collab/commitments", "呈拍卡-EN1.md"),
               "\n".join(["# EN1", "问题三句话", "选项一行话", "单一拍板点",
                          "射程自证", "未裁确认"]) + "\n"),
           [((CODE_E, "BLOCK"), 1)])
    expect("E-N2 仅「预检」二字不成读数行→BLOCK", put(os.path.join(".collab/commitments", "呈拍卡-EN2.md"),
           "\n".join(["# EN2", "问题三句话", "选项一行话", "单一拍板点",
                      "射程自证", "未裁确认", "本件已过预检"]) + "\n"),
           [((CODE_E, "BLOCK"), 1)])
    expect("E-N3 全字段齐唯缺读数行→唯E BLOCK", put(os.path.join(".collab/commitments", "呈拍卡-EN3.md"),
           "\n".join(["# EN3", "问题三句话", "选项一行话", "单一拍板点",
                      "射程自证", "未裁确认", "上位已裁＝.collab/decisions/RULING.md:3 「关于 D-20261218-PARENT-DEMO 的裁定」"]) + "\n"),
           [((CODE_E, "BLOCK"), 1)])

    # ---- EFFECTIVE 两态各一（时间效力臂自证）
    p_hist = put(os.path.join(".collab/commitments", "呈拍卡-T1.md"),
                 "\n".join(["# T1 史件", "缺三形制", "缺射程", "缺未裁确认", "缺读数行"]) + "\n", past=True)
    dom_t1, f_t1, ex_t1 = check_file(p_hist, fx, lex, white, ruling_lines(fx))
    cases.append(("T-P1 生效日前史件→豁免零判", ex_t1 and not f_t1, dom_t1, []))
    p_new = put(os.path.join(".collab/commitments", "呈拍卡-T2.md"),
                "\n".join(["# T2 生效日后件"]) + "\n")
    dom_t2, f_t2 = findings_of(p_new)
    cases.append(("T-P2 生效日后件→入判BLOCK在场",
                  dom_t2 == "路一" and any(s == "BLOCK" for c, s, d in f_t2), dom_t2,
                  sorted(set((c, s) for c, s, d in f_t2))))

    # ---- 汇总
    failed = [c for c in cases if not c[1]]
    for name, ok, dom, got in cases:
        print("格｜%s｜%s｜域=%s｜归因=%s" % ("PASS" if ok else "FAIL", name, dom, got))
    print("自夹具汇总｜格数=%d｜PASS=%d｜FAIL=%d" % (len(cases), len(cases) - len(failed), len(failed)))
    cleared = purge_dir_tree(fx)  # 只清本窗夹具＝单窗粒度受宿主删除保护阈值内＝旧窗残件归清洁窗另腿
    print("自夹具清理｜本窗夹具件已清=%d" % cleared)
    return 0 if not failed and len(cases) >= 30 else 1


# ---------------------------------------------------------------- 入口
def find_root():
    try:
        out = subprocess.run(["git", "-C", HERE, "rev-parse", "--show-toplevel"],
                             capture_output=True, text=True, timeout=10)
        if out.returncode == 0 and out.stdout.strip():
            return out.stdout.strip()
    except (OSError, subprocess.SubprocessError):
        pass
    return os.path.abspath(os.path.join(HERE, "..", ".."))


def main(argv):
    command = " ".join(argv)
    root = find_root()
    args = argv[1:]
    target = None
    selftest_mode = False
    i = 0
    while i < len(args):
        a = args[i]
        if a == "--root":
            if i + 1 >= len(args):
                print("usage error｜--root 需目录参数", file=sys.stderr)
                return 2
            root = os.path.abspath(args[i + 1])
            i += 2
        elif a == "--target":
            if i + 1 >= len(args):
                print("usage error｜--target 需文件参数", file=sys.stderr)
                return 2
            target = args[i + 1]
            i += 2
        elif a == "--selftest":
            selftest_mode = True
            i += 1
        else:
            print("usage error｜未知参数：%s" % a, file=sys.stderr)
            return 2
    if not os.path.isdir(root):
        print("usage error｜仓根不存在＝%s" % root, file=sys.stderr)
        return 2
    lex, white, err = load_lexicon()
    if err:
        print("字段缺｜%s" % err, file=sys.stderr)
        return 2
    if selftest_mode:
        return selftest(root, lex, white)
    if target:
        return run_target(root, target, command, lex, white)
    return run_scan(root, command, lex, white)


if __name__ == "__main__":
    sys.exit(main(sys.argv))
