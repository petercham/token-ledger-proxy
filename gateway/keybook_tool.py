#!/usr/bin/env python3
r"""keybook_tool.py — 装载窗凭据工序脚本（TK-OPS-KEYSEED-20261220-1）.

三动作闭集＝种 seed／检 check／焚 burn（裁面-SAFELOAD-立项-20261220 §二-2
KEYSEED-1 形制）：

- 种＝stdin 或 env KEYBOOK_RAW_KEY 收一枚裸 key → 经 keyauth.fp_of 单源算
  fp8（fp 律零复写＝本文件零摘要函数字面，指纹面只 import keyauth）→
  原子合入指定册（temp 文件＋os.replace）→ stdout 只回 fp+label，
  零回显裸 key。
- 检＝按 keyauth.load_keybook 同款行判据预演＝脏行具名归因
  （reason=key-not-8-hex-fp / label-not-nonempty-string；具名行只报 reason＋
  行号＋键长，零回显键内容面＝脏键可能是裸 key 形制行）；册缺失/JSON 破/
  顶层非映射＝具名 fail-closed 行。退出码闭集＝0 干净／2 具名不满足。
- 焚＝按 label 删条目（同 label 多枚全删＝label 零残留）；未知 label＝
  具名败＋册面零扰动。

两册路径参数化零硬编＝只从 config 读键（config.json 只读不写）：
- auth 面＝config 键 auth_key_files[0]（fp 册形制＝load_keybook 真形制
  {"_usage":…, "<fp8>": "<label>"}＝裸 key 零落盘）；
- agg 供件面＝config 键 plugin_agg_key_file（法定单行裸 key 供件形制＝
  collector_proxy._agg_credentials readline 消费先例＝该面裸 key 居供件是
  既有法定形制，工具面对它的约束＝stdout/stderr 零回显＋焚＝整件摘除）。
册热读 mtime 生效沿制＝本工具纯文件面，不改任何进程、零重启语义。

硬约束＝裸 key 零落盘零入 stdout/日志：种/检/焚三路输出面只出现 fp8、label、
具名归因行；temp 文件只在合入瞬间存在且失败即清（零残留）；本工具零日志面。
退出码闭集＝0 成／2 具名败（含用法错）。

零既有消费者＝新工具面＝旧面零扰动（先验红族不适用＝如实登记）。
钉册＝tests/selftest_keybook_tool.py（G-KS1..4）。
"""
import json
import os
import sys

import keyauth

HERE = os.path.dirname(os.path.abspath(__file__))
PKG_ROOT = os.path.dirname(HERE)
DEFAULT_CONFIG = os.path.join(PKG_ROOT, "config.json")
HEX8 = "0123456789abcdef"
CARRIER_NOTE = ("fingerprint key book maintained by gateway/keybook_tool.py "
                "(fp8 -> label; raw keys never land on disk)")


# ---------------------------------------------------------------- config/paths

def resolve_book_path(config_path, which):
    """Book path from config keys only（零硬编路径）＝None＝键缺位具名败由调用侧出.

    auth 面＝auth_key_files[0]；agg 面＝plugin_agg_key_file。相对/@here 形制
    按 config 文件所在目录展开（沿 paths.expand_path 制）。config 只读。
    """
    import paths
    try:
        with open(config_path, encoding="utf-8") as f:
            cfg = json.load(f)
    except (OSError, ValueError):
        return None
    if not isinstance(cfg, dict):
        return None
    cdir = os.path.dirname(os.path.abspath(config_path))
    if which == "auth":
        files = cfg.get("auth_key_files")
        if not isinstance(files, list) or not files:
            return None
        return paths.expand_path(str(files[0]), cdir)
    single = cfg.get("plugin_agg_key_file")
    if not isinstance(single, str) or not single.strip():
        return None
    return paths.expand_path(single.strip(), cdir)


# ---------------------------------------------------------------- file legs

def read_doc(path):
    """JSON 册读面三态＝dict（含顶层映射）／None（文件缺）／False（不可读或 JSON 破）."""
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return None
    except (OSError, ValueError):
        return False


def _atomic_write(path, writer):
    """temp+rename 原子写（G-KS4）＝temp 名含 .tmp- 供残留机判；
    任何失败＝清 temp 后原样 raise（旧册字节不破＝os.replace 未达＝中断只发生于 temp）."""
    tmp = "%s.tmp-%d" % (path, os.getpid())
    try:
        # newline="\n"＝字节面定态（LF）＝零平台换行漂移（合入重写不随 Windows
        # 文本模式把旧册 LF 换体成 CRLF＝形制恒等面）
        with open(tmp, "w", encoding="utf-8", newline="\n") as f:
            writer(f)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp, path)          # 运行期属性查找＝可注入＝中断夹具确定性
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


def atomic_write_json(path, doc):
    def _w(f):
        json.dump(doc, f, ensure_ascii=False, indent=1)
        f.write("\n")
    _atomic_write(path, _w)


def atomic_write_text(path, text):
    _atomic_write(path, lambda f: f.write(text))


# ---------------------------------------------------------------- unit legs

def merge_auth_book(path, label, raw):
    """种＝读旧册（缺册＝新建带载体行）＋合入 {fp: label}＋原子写回.

    返回 fp8。册不可读/顶层非映射＝ValueError（fail-closed＝不覆盖不破）。
    碰撞判定（同 fp 换 label 拒种）在 CLI 层；本函数＝纯合入单元。
    """
    fp = keyauth.fp_of(raw)
    doc = read_doc(path)
    if doc is False:
        raise ValueError("book-not-a-mapping-or-unreadable")
    base = doc if isinstance(doc, dict) else {"_usage": CARRIER_NOTE}
    base[fp] = label
    atomic_write_json(path, base)
    return fp


def read_raw_key():
    """裸 key 输入面＝env KEYBOOK_RAW_KEY 优先，次为 stdin（strip）。零回显."""
    v = (os.environ.get("KEYBOOK_RAW_KEY") or "").strip()
    if v:
        return v
    try:
        if sys.stdin is None or sys.stdin.isatty():
            return ""
        return sys.stdin.read().strip()
    except Exception:
        return ""


# ---------------------------------------------------------------- actions

def cmd_seed_auth(path, label):
    raw = read_raw_key()
    if not raw:
        print("SEED FAIL: no-raw-key-input (stdin/env KEYBOOK_RAW_KEY)")
        return 2
    if not label or not label.strip():
        print("SEED FAIL: label-required (--label)")
        return 2
    label = label.strip()
    doc = read_doc(path)
    if doc is False or (doc is not None and not isinstance(doc, dict)):
        print("SEED FAIL: book-not-a-mapping-or-unreadable (fail-closed, zero merge)")
        return 2
    fp = keyauth.fp_of(raw)
    if isinstance(doc, dict) and fp in doc:
        if doc[fp] == label:
            print("seeded fp=%s label=%s status=already-present" % (fp, label))
            return 0
        print("SEED FAIL: fp-already-present label-conflict zero-write")
        return 2
    try:
        merge_auth_book(path, label, raw)
    except ValueError:
        print("SEED FAIL: book-not-a-mapping-or-unreadable (fail-closed, zero merge)")
        return 2
    print("seeded fp=%s label=%s" % (fp, label))
    return 0


def cmd_seed_agg(path):
    raw = read_raw_key()
    if not raw:
        print("SEED FAIL: no-raw-key-input (stdin/env KEYBOOK_RAW_KEY)")
        return 2
    fp = keyauth.fp_of(raw)
    atomic_write_text(path, raw + "\n")   # 供件面法定形制＝件内单行裸 key（唯一法定落点）
    print("seeded fp=%s face=agg-supply linelen=%d" % (fp, len(raw)))
    return 0


def cmd_check_auth(path):
    doc = read_doc(path)
    if doc is None:
        print("CHECK FAIL: book-missing")
        return 2
    if doc is False or not isinstance(doc, dict):
        print("CHECK FAIL: book-not-a-mapping-or-unreadable")
        return 2
    dirty = 0
    rows = 0
    for i, (key, val) in enumerate(doc.items(), 1):
        if key == "_usage":
            continue                       # 载体行＝注释面，永不入门面判据
        if (not isinstance(key, str) or len(key) != 8
                or any(c not in HEX8 for c in key)):
            dirty += 1
            # 具名归因只报 reason＋行号＋键长＝零键内容回显（脏键可能即裸 key 形制）
            print("DIRTY row=%d reason=key-not-8-hex-fp keylen=%d"
                  % (i, len(str(key))))
            continue
        if not isinstance(val, str) or not val.strip():
            dirty += 1
            print("DIRTY row=%d reason=label-not-nonempty-string key=%s" % (i, key))
            continue
        rows += 1
    print("CHECK %s: rows=%d dirty=%d" % ("ok" if dirty == 0 else "FAIL", rows, dirty))
    return 0 if dirty == 0 else 2


def cmd_check_agg(path):
    try:
        with open(path, encoding="utf-8") as f:
            line = f.readline().strip()
    except OSError:
        print("CHECK FAIL: agg-file-missing")
        return 2
    if not line:
        print("CHECK FAIL: agg-file-empty")
        return 2
    print("CHECK ok: face=agg-supply linelen=%d fp=%s"
          % (len(line), keyauth.fp_of(line)))
    return 0


def cmd_burn_auth(path, label):
    if not label or not label.strip():
        print("BURN FAIL: label-required (--label)")
        return 2
    label = label.strip()
    doc = read_doc(path)
    if not isinstance(doc, dict):
        print("BURN FAIL: book-missing-or-not-a-mapping zero-write")
        return 2
    hits = [k for k, v in doc.items()
            if k != "_usage" and isinstance(v, str) and v.strip() == label]
    if not hits:
        print("BURN FAIL: label-not-found zero-write")
        return 2
    for k in hits:
        del doc[k]
    atomic_write_json(path, doc)
    print("burned label=%s fp=%s" % (label, hits[0]))
    return 0


def cmd_burn_agg(path):
    try:
        os.unlink(path)
    except OSError:
        print("BURN FAIL: agg-file-missing zero-op")
        return 2
    print("burned face=agg-supply file-removed")
    return 0


# ---------------------------------------------------------------- CLI

def main(argv):
    # 单遍解析＝动作位与选项序无关（动作 token 只认非选项值位＝--label 值
    # 恰为 seed/check/burn 时不误认）；usage 面仍按「动作在前」示例。
    action = ""
    config_path = DEFAULT_CONFIG
    which = "auth"
    label = ""
    rest = argv[1:]
    i = 0
    while i < len(rest):
        tok = rest[i]
        if tok == "--config" and i + 1 < len(rest):
            config_path = rest[i + 1]
            i += 2
        elif tok == "--book" and i + 1 < len(rest):
            which = rest[i + 1]
            i += 2
        elif tok == "--label" and i + 1 < len(rest):
            label = rest[i + 1]
            i += 2
        elif tok in ("seed", "check", "burn") and not action:
            action = tok
            i += 1
        else:
            print("usage: unknown argument %r" % tok)
            return 2
    if action not in ("seed", "check", "burn"):
        print("usage: keybook_tool.py {seed|check|burn} "
              "[--config PATH] [--book auth|agg] [--label LABEL]")
        return 2
    if which not in ("auth", "agg"):
        print("FAIL: unknown --book %r (closed set = auth|agg)" % which)
        return 2
    path = resolve_book_path(config_path, which)
    if path is None:
        print("FAIL: config book key absent/unreadable (which=%s)" % which)
        return 2
    if which == "auth":
        if action == "seed":
            return cmd_seed_auth(path, label)
        if action == "check":
            return cmd_check_auth(path)
        return cmd_burn_auth(path, label)
    if action == "seed":
        return cmd_seed_agg(path)
    if action == "check":
        return cmd_check_agg(path)
    return cmd_burn_agg(path)


if __name__ == "__main__":
    sys.exit(main(sys.argv))
