# -*- coding: utf-8 -*-
"""keys_pull.py — C1 订阅腿独立进程小件（TK-UNIGW-SUBLEG-20261213-1 S-1）.

形制真源＝票 §②S-1（写集 exact 三枚之一）＋C2 同名模块只读参照
（comfy-split-gateway/gateway/keys_pull.py blob 5e15e378…/252 行·其仓 HEAD
进位 0f0e704 blob 未漂＝票面随修注③在册）。**零跨仓 import＝形制对称非代码
共享**（Q3 甲红线·MATRIX-C2-ACK R-3 甲枝基线＝C1 内嵌段搬家采 keys_pull 形制）。

字段名五键基准＝§〇之一照登（DEC-HOST-20261213-KERNEL4-ADJ SUBLEG① 终裁甲＝
按照登五键定基准·零迁移；键名真源载体＝config.json.example :18-22，本件零改键名）：
    key_snapshot_url            供给侧快照端点 URL·缺省空＝整腿停用
    key_snapshot_file           落点文件·缺省 .keys/key-snapshot.json＝本机件不入 git
    key_snapshot_token          订阅 token 直存值·零入 git/日志/报错回显（md5 锚人递纪律沿册）
    key_snapshot_pull_interval_s 节拍秒·缺省 3600·<=0/非数值按 3600
    key_snapshot_source_ips     间接面判定合取 IP 表（消费面字段＝本腿不消费·现网 A6 码面零动在册）
订阅校验头名 = `X-Subscribe-Token`（订阅面与 bearer key 闸两制分立禁混用＝在册律；
本件零触碰 key 闸面，token 只在请求头消费、永不进归因行）。

载体律＝Q5 甲（已裁沿册）：`--config <path>` 读 config.json（paths.load_config
复用允许＝票面点名）五键基准为主；env 族 `KEYS_PULL_*`＝兼容回落层（config 键
缺位时回落 env，形制对位 C2）。**缺省律＝config 键优先——与 C2 仓 env 优先方向
相反**（两仓方向相反＝白纸防混，防混面注记真源＝docs/keys-pull-note.md）。

机理＝C1 现腿语义对等（引用不回放＝只指不搬 collector_proxy.py :2088-2147）：
- 成功＝GET＋X-Subscribe-Token 头＋超时 10s＋顶层映射按行制过滤＋原子写
  （同目录 tmp＋os.replace）；行制过滤采 C2 同制＝自有闭集预检函数
  `filter_face_doc`（语义与 keyauth.load_keybook :186-218 行制律同向——脏行跳过、
  `_usage` 载体行原样保留落盘＝S-4 沿现腿；防两进程隐式耦合沿 C2 docstring :14 律）。
- 失败闭集（非 200／HTTPError／OSError·超时／JSON 坏／顶层非映射）＝旧落点字节
  不动＋stdout 恰一行归因（路径＋状态码/原因码；零 token 零 payload 明文）。
- 落点遮蔽负锁＝落点 ∈ auth_key_files → 拒读拒拉一行归因（沿 :2073 制·状态变化
  只报一次＝:2071 先例）。
- 节拍＝key_snapshot_pull_interval_s（缺省 3600）＋连续失败退避枝
  （interval*2^(n-1) 封顶 600＝对位 C2；实现自由度面不作判据）。
- `--once` 单拍夹具腿（成功 exit 0／失败 exit 1＝C2 先例真锚 :39·随修注②改锚在册）
  ＝守卫与运维手动补拉共用面。
- 无单实例锁（订阅腿幂等原子写＝双跑最坏＝同内容重写 mtime 抖动）；「禁与在岗
  线程腿同窗双跑」＝换窗纪律注记真源＝docs/keys-pull-note.md（非码闸）。

在岗线程腿 collector_proxy.py :2065-2171＋main 挂载 :2200-2201＝本票零触碰
（候裁②终裁甲＝换轨另立薄票＋用户口令窗）；本腿独立运行才生效（启动载体归运维窗笔）。

用法（仓根）：
    python gateway/keys_pull.py --config <path>/config.json            # 守护循环
    python gateway/keys_pull.py --config <path>/config.json --once     # 单拍 0/1
供给侧端点未建成＝任何模式皆以「不可达一行归因」安全空转（fail-safe 沿 C2 先例）。
"""
import argparse
import json
import os
import socket
import sys
import time
import urllib.error
import urllib.request

if os.path.dirname(os.path.abspath(__file__)) not in sys.path:
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from paths import expand_path, load_config  # noqa: E402  (票面点名复用＝paths.load_config)

DEFAULT_INTERVAL_S = 3600       # 五键基准缺省（§〇之一照登＝现腿 :2157 同值）
DEFAULT_TIMEOUT_S = 10          # 现腿 :2113 同制（C2 KEYS_PULL_TIMEOUT_S 缺省同值）
DEFAULT_BACKOFF_MAX_S = 600     # 对位 C2（实现自由度面＝不作判据）
MAX_PAYLOAD_BYTES = 1 << 20     # 防御面（C2 同制＝超限＝坏 payload 格＝零落点一行归因）

SHADOW_STATE = [None]           # shadowed refusal reports once per state (precedent :2071)


def _one_line(msg):
    """stdout 恰一行归因：路径＋状态码/原因码级——零 token 值、零 payload 明文."""
    print("[keys_pull] %s" % msg, flush=True)


def snapshot_cfg(config_path=None):
    """载体律 Q5 甲＝config 五键为主、env 族 KEYS_PULL_* 兼容回落（config 键缺位才回落）.

    返回 (cfg, err)。config 在场＝paths.load_config 复用（auth_key_files 已按其
    真源展开到 config 目录面＝遮蔽负锁两侧同面可比）＋key_snapshot_file 随
    config 目录解析（现腿 main :2195-2196 同款一次性展开＝LIST_PATH_FIELDS 不扩
    沿其注记）。config 缺位/JSON 坏＝纯 env 回落层（C2 形制对位）。
    """
    if config_path:
        try:
            cfg = load_config(config_path)
        except (OSError, ValueError):
            return None, "config_unreadable"
        out = {
            "url": str(cfg.get("key_snapshot_url") or ""),
            "token": str(cfg.get("key_snapshot_token") or ""),
            "dest": expand_path(cfg.get("key_snapshot_file"),
                                cfg.get("config_dir") or os.path.dirname(config_path)),
            "auth_key_files": [str(p) for p in (cfg.get("auth_key_files") or [])
                               if isinstance(p, str) and p],
        }
        if not out["url"]:
            out["url"] = (os.environ.get("KEYS_PULL_URL") or "").strip()
        if not out["token"]:
            out["token"] = (os.environ.get("KEYS_PULL_TOKEN") or "").strip()
        if not cfg.get("key_snapshot_file"):
            env_dest = (os.environ.get("KEYS_PULL_DEST") or "").strip()
            out["dest"] = expand_path(env_dest, cfg.get("config_dir")) if env_dest else ""
        ival = cfg.get("key_snapshot_pull_interval_s")
        if ival is None:
            ival = os.environ.get("KEYS_PULL_INTERVAL_S")   # 兼容回落层＝对位 C2
        out["interval_s"] = _pos_int(ival, DEFAULT_INTERVAL_S)
        out["timeout_s"] = _env_int("KEYS_PULL_TIMEOUT_S", DEFAULT_TIMEOUT_S)
        out["backoff_max_s"] = _env_int("KEYS_PULL_BACKOFF_MAX_S", DEFAULT_BACKOFF_MAX_S)
        return out, None
    cfg = {
        "url": (os.environ.get("KEYS_PULL_URL") or "").strip(),
        "token": (os.environ.get("KEYS_PULL_TOKEN") or "").strip(),
        "dest": (os.environ.get("KEYS_PULL_DEST") or "").strip(),
        "interval_s": _env_int("KEYS_PULL_INTERVAL_S", DEFAULT_INTERVAL_S),
        "timeout_s": _env_int("KEYS_PULL_TIMEOUT_S", DEFAULT_TIMEOUT_S),
        "backoff_max_s": _env_int("KEYS_PULL_BACKOFF_MAX_S", DEFAULT_BACKOFF_MAX_S),
        "auth_key_files": [],
    }
    return cfg, None


def _env_int(name, default):
    """纯 env  knob（五键无对应 config 键＝超时/退避只有兼容层＝对位 C2 六枚形制）."""
    return _pos_int(os.environ.get(name), default)


def _pos_int(value, default):
    try:
        v = int(value)
    except (TypeError, ValueError):
        return default
    return v if v > 0 else default


def dest_shadowed(dest, auth_key_files):
    """落点遮蔽负锁（沿现腿 :2073 制）：落点也列在 auth_key_files＝一径一用＝拒读拒拉.

    两侧皆已 config 目录展开（auth_key_files 经 paths.load_config、
    key_snapshot_file 经 snapshot_cfg），normcase/normpath 只折分隔符与大小写.
    """
    if not dest:
        return False
    d = os.path.normcase(os.path.normpath(dest))
    for p in auth_key_files:
        if os.path.normcase(os.path.normpath(p)) == d:
            return True
    return False


def filter_face_doc(doc):
    """行制过滤＝自有闭集（C2 同制防两进程隐式耦合；语义与 keyauth.load_keybook
    :186-218 行制律同向＝脏行跳过永不 raise；`_usage` 载体行原样保留落盘＝S-4
    沿现腿 :2125-2127——与 load_keybook 的分野仅在载体行是否落盘，消费读面不入闸
    沿 load_keybook :211 律）。返回 dict（可空）；顶层非映射由调用方先行拒落."""
    face = {}
    for fp, label in doc.items():
        if fp == "_usage":
            face[fp] = label                      # carrier row kept verbatim (S-4)
            continue
        if (not isinstance(fp, str) or len(fp) != 8
                or any(c not in "0123456789abcdef" for c in fp)):
            continue                              # dirty row: skipped, never written
        if not isinstance(label, str) or not label.strip():
            continue                              # 脏行判词与 load_keybook 同向（空 label 跳）
        face[fp] = label                          # 落盘保持现腿 :2133 逐字语义（不 strip）
    return face


def _fetch(url, token, timeout):
    """一次 GET：返回 (body_bytes|None, reason|None)。非 2xx／超时／拒连／其它
    传输异常皆归因码（零异常外逃＝守护循环不被单拍打断；C2 同制 :138-164 形制）."""
    req = urllib.request.Request(url, method="GET")
    if token:
        req.add_header("X-Subscribe-Token", token)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            status = getattr(resp, "status", None) or resp.getcode()
            if not (200 <= int(status) < 300):
                return None, "http_%s" % status
            body = resp.read(MAX_PAYLOAD_BYTES + 1)
    except urllib.error.HTTPError as exc:
        return None, "http_%s" % exc.code
    except socket.timeout:
        return None, "timeout"
    except OSError:
        return None, "connect"
    except Exception:
        return None, "transport_error"
    if body is None:
        return None, "http_read_failed"
    if len(body) > MAX_PAYLOAD_BYTES:
        return None, "payload_too_large"
    return body, None


def pull_once(cfg):
    """单拍：遮蔽负锁→GET→顶层映射判定→行制过滤→原子写（现腿语义对等）.

    任何失败＝旧落点字节不动＋stdout 恰一行归因（零 token 零 payload 明文）。
    返回 None＝成功；否则＝原因码."""
    dest, url = cfg.get("dest") or "", cfg.get("url") or ""
    if not url or not dest:
        _one_line("skip url_or_dest_unset dest=%s" % (dest or "<unset>"))
        return "url_or_dest_unset"
    if dest_shadowed(dest, cfg.get("auth_key_files") or ()):
        if SHADOW_STATE[0] != "shadowed":
            _one_line("refuse dest_shadowed dest=%s code=path_in_auth_key_files "
                      "-> pull refused (one path, one purpose)" % dest)
            SHADOW_STATE[0] = "shadowed"
        return "path_in_auth_key_files"
    body, reason = _fetch(url, cfg.get("token") or "",
                          cfg.get("timeout_s") or DEFAULT_TIMEOUT_S)
    if not reason:
        try:
            doc = json.loads(body.decode("utf-8"))
        except (ValueError, UnicodeDecodeError):
            reason = "non_json"
        else:
            if not isinstance(doc, dict):
                reason = "top_level_not_mapping"
    if reason:
        _one_line("fail dest=%s code=%s -> old snapshot kept" % (dest, reason))
        return reason
    face = filter_face_doc(doc)
    parent = os.path.dirname(dest)
    tmp = dest + ".tmp%d" % os.getpid()
    try:
        if parent:
            os.makedirs(parent, exist_ok=True)
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(face, f, ensure_ascii=False, indent=1)
        os.replace(tmp, dest)
    except Exception:
        try:
            os.remove(tmp)
        except OSError:
            pass
        _one_line("fail dest=%s code=write_failed -> old snapshot kept" % dest)
        return "write_failed"
    _one_line("ok wrote dest=%s ts=%d" % (dest, int(time.time())))
    return None


def main(argv=None):
    ap = argparse.ArgumentParser(
        description="C1 key-snapshot subscribe pull leg (TK-UNIGW-SUBLEG-20261213-1)")
    ap.add_argument("--config", default=None,
                    help="config.json path (five-key baseline = primary carrier, Q5 甲)")
    ap.add_argument("--once", action="store_true",
                    help="single beat then exit (0 ok / 1 failure)")
    ap.add_argument("--interval", type=int, default=None,
                    help="beat seconds override (default key_snapshot_pull_interval_s/3600)")
    args = ap.parse_args(argv)
    cfg, err = snapshot_cfg(args.config)
    if err:
        _one_line("fail code=%s" % err)
        return 1
    interval = args.interval if (args.interval and args.interval > 0) else cfg["interval_s"]
    if args.once:
        return 1 if pull_once(cfg) else 0
    fails = 0
    while True:
        try:
            if pull_once(cfg):
                fails += 1
                time.sleep(min(interval * (2 ** min(fails - 1, 10)),
                               cfg.get("backoff_max_s") or DEFAULT_BACKOFF_MAX_S))
            else:
                fails = 0
                time.sleep(interval)
        except KeyboardInterrupt:
            return 0


if __name__ == "__main__":
    sys.exit(main())
