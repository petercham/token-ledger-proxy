# -*- coding: utf-8 -*-
"""TK-DEF-PREVIEW-20261221-1 G-G5 扩格 C10 取证窗件草案（随修＝录流器统计腿
补 opcode 2 计数字段＝取证窗件不入生产码＝票 §② 载荷⑨在册）.

形制＝现成件 `.scratch/G5REC_WS.py` 最小差分版（本票租约不含 .scratch 径＝
草案落 .collab/evidence/ 具名文件＝装载与复跑归主理装载窗＝主理落位时以本
差分覆盖 .scratch/G5REC_WS.py 或另名跑＝OUT/SUMMARY 覆盖沿册＝主理定名）.

差分清单（对现成件恰四处＝统计腿面＝判定 C1-C9 腿零扰动）＝
  ① recorder 腿＝opcode 2 帧不再 utf-8 replace 混入 raw 文本面＝具名
    __binary_preview__ 行入帧＋随体计数件（bytes/head_hex/jpeg_soi）；
  ② 统计腿＝binary_previews 计数与 JPEG SOI 点验（帧内前 16 字节寻 FFD8
    ＝直投基线 G5BASE 二进制帧现读形制＝8 字节头＋SOI＝诚实限制在册＝
    C10 判在场性＋字节面合法 JPEG 形制，非与直投基线逐字节相等＝票面
    诚实限制登记沿裁决件 §四）；
  ③ checks 增 C10_binary_preview_frames_present＝计数≥1＋逐帧 jpeg_soi；
  ④ verdict 增 binary_preview_frames／binary_preview_count 两字段.

复跑工序（归主理装载窗＝本席禁面不起停服务不跑生成任务）＝凭据工序沿
KEYSEED 脚本化（label 双册种→跑→burn→复验 401→裸 key 零残留）→H3 i2v
拆分链真任务→verdict 判据 C1-C9 沿绿＋C10＝录流面 opcode 2 帧计数 ≥1＋
all_green=true→读数入 .collab/evidence/.
"""
import base64
import hashlib
import json
import os
import socket
import struct
import sys
import threading
import time

ROOT = r"C:\Work\Projects\token-ledger-proxy"
RAW = open(os.path.join(ROOT, ".scratch", "G5REC.key"), encoding="utf-8").read().strip()
HOST, PORT = "127.0.0.1", 8080
CLIENT_ID = "g5-rec-20261220-c1"
OUT = os.path.join(ROOT, ".collab", "evidence", "G5REC-wsframes-20261220.jsonl")
SUMMARY = os.path.join(ROOT, ".collab", "evidence", "G5REC-verdict-20261220.json")
HANDSHAKE_OBS = os.path.join(ROOT, ".collab", "evidence",
                             "G5REC-ws-handshake-20261220.txt")
DEADLINE_S = 1200


def fp8(raw):
    return hashlib.sha256(raw.encode("utf-8", "surrogateescape")).hexdigest()[:8]


# ---------------------------------------------------------------- RFC6455 client legs
def ws_connect(client_id):
    s = socket.create_connection((HOST, PORT), timeout=15)
    # 握手窗后摘掉套接字超时＝长任务录流窗＝recv 阻塞至会话真收口
    # （首跑 t+15.4s "EOF"＝本超时被误记＝夹具侧归因＝非网关断腿）
    s.settimeout(None)
    key = base64.b64encode(os.urandom(16)).decode()
    req = ("GET /comfy/ws?clientId=%s HTTP/1.1\r\n"
           "Host: %s:%d\r\n"
           "Upgrade: websocket\r\n"
           "Connection: Upgrade\r\n"
           "Sec-WebSocket-Key: %s\r\n"
           "Sec-WebSocket-Version: 13\r\n"
           "x-api-key: %s\r\n\r\n" % (client_id, HOST, PORT, key, RAW))
    s.sendall(req.encode())
    # 读响应头（至 \r\n\r\n）
    buf = b""
    while b"\r\n\r\n" not in buf:
        chunk = s.recv(4096)
        if not chunk:
            raise RuntimeError("handshake closed early")
        buf += chunk
    head, rest = buf.split(b"\r\n\r\n", 1)
    lines = head.decode("latin-1").split("\r\n")
    with open(HANDSHAKE_OBS, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines) + "\n")
    status_line = lines[0]
    hdrs = "\r\n".join(lines[1:])
    assert status_line.startswith("HTTP/1.1 101"), "bad handshake: " + status_line
    accept_exp = base64.b64encode(hashlib.sha1(
        (key + "258EAFA5-E914-47DA-95CA-C5AB0DC85B11").encode()).digest()).decode()
    got_accept = ""
    for ln in lines[1:]:
        if ln.lower().startswith("sec-websocket-accept:"):
            got_accept = ln.split(":", 1)[1].strip()
    assert got_accept == accept_exp, \
        "bad accept token: got %r want %r" % (got_accept, accept_exp)
    return s, rest


def ws_send_text(s, text):
    payload = text.encode("utf-8")
    mask = os.urandom(4)
    masked = bytes(b ^ mask[i % 4] for i, b in enumerate(payload))
    n = len(payload)
    hdr = bytearray([0x81])  # FIN + text
    if n < 126:
        hdr.append(0x80 | n)
    elif n < 65536:
        hdr.append(0x80 | 126)
        hdr += struct.pack(">H", n)
    else:
        hdr.append(0x80 | 127)
        hdr += struct.pack(">Q", n)
    s.sendall(bytes(hdr) + mask + masked)


class FrameReader:
    """流式 RFC6455 服务端帧解码（服务端→客户端帧不掩码）。"""

    def __init__(self, sock, prebuf=b""):
        self.s = sock
        self.buf = bytearray(prebuf)

    def _need(self, n):
        while len(self.buf) < n:
            chunk = self.s.recv(65536)
            if not chunk:
                raise EOFError
            self.buf += chunk

    def read_frame(self):
        self._need(2)
        b0, b1 = self.buf[0], self.buf[1]
        opcode = b0 & 0x0F
        masked = b1 & 0x80
        n = b1 & 0x7F
        off = 2
        if n == 126:
            self._need(4)
            n = struct.unpack(">H", bytes(self.buf[2:4]))[0]
            off = 4
        elif n == 127:
            self._need(10)
            n = struct.unpack(">Q", bytes(self.buf[2:10]))[0]
            off = 10
        if masked:  # 客户端→服务端才掩码；对向不应出现＝出现即协议违例具名
            self._need(off + 4)
            mask = bytes(self.buf[off:off + 4])
            off += 4
        self._need(off + n)
        data = bytes(self.buf[off:off + n])
        if masked:
            data = bytes(b ^ mask[i % 4] for i, b in enumerate(data))
        del self.buf[:off + n]
        return opcode, data


def http_request(path, body=None, method=None, timeout=60):
    import urllib.request
    import urllib.error
    req = urllib.request.Request("http://%s:%d%s" % (HOST, PORT, path),
                                 headers={"x-api-key": RAW,
                                          "Content-Type": "application/json"},
                                 method=method or ("POST" if body is not None else "GET"))
    data = json.dumps(body).encode() if body is not None else None
    try:
        with urllib.request.urlopen(req, data, timeout=timeout) as r:
            return r.status, r.read()
    except urllib.error.HTTPError as e:
        return e.code, e.read()


def main():
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    frames = []
    binary_previews = []      # 差分②＝opcode 2 计数件（取证窗件随修）
    lock = threading.Lock()
    t0 = time.time()
    done = threading.Event()

    sock, prebuf = ws_connect(CLIENT_ID)
    reader = FrameReader(sock, prebuf)

    def recorder():
        try:
            while not done.is_set():
                opcode, data = reader.read_frame()
                if opcode == 0x8:      # close
                    with lock:
                        frames.append({"t": round(time.time() - t0, 3),
                                       "raw": json.dumps({"type": "__ws_close__"})})
                    break
                if opcode == 0x9:      # ping → pong
                    continue
                if opcode == 0x1:      # 差分①＝TEXT 腿沿现成件 verbatim
                    with lock:
                        frames.append({"t": round(time.time() - t0, 3),
                                       "raw": data.decode("utf-8", "replace")})
                elif opcode == 0x2:    # 差分①＝二进制具名行入帧＝零混入文本面
                    soi = b"\xff\xd8" in data[:16]   # 差分②＝SOI 前 16 字节点验
                    with lock:
                        frames.append({"t": round(time.time() - t0, 3),
                                       "raw": json.dumps(
                                           {"type": "__binary_preview__"})})
                        binary_previews.append(
                            {"t": round(time.time() - t0, 3),
                             "bytes": len(data),
                             "head_hex": data[:16].hex(),
                             "jpeg_soi": bool(soi)})
        except (EOFError, OSError):
            with lock:
                frames.append({"t": round(time.time() - t0, 3),
                               "raw": json.dumps({"type": "__ws_eof__"})})

    th = threading.Thread(target=recorder, daemon=True)
    th.start()

    # 真实生成任务＝H3 i2v 整图（拆分链 T/D/V＝全帧族＝G5 现网形制本体）
    graph = json.load(open(
        r"C:\Users\AI-Space002\Downloads\video_minimax_h3_i2v.json",
        encoding="utf-8"))
    import random as _rnd
    for _nid, _n in graph.items():
        if isinstance(_n, dict) and "noise_seed" in _n.get("inputs", {}):
            _n["inputs"]["noise_seed"] = _rnd.randrange(1, 2**53)
    # 快照形制归一（API-DOC §2.1 随行在册＝归一义务在提交侧）
    for n in graph.values():
        for k, v in (n.get("inputs") or {}).items():
            if isinstance(v, list) and len(v) == 2 and isinstance(v[0], int):
                n["inputs"][k] = [str(v[0]), v[1]]
    body = {"prompt": graph, "client_id": CLIENT_ID}
    st, resp = http_request("/comfy/prompt", body)
    print("submit -> %s %s" % (st, resp[:240].decode("utf-8", "replace")), flush=True)
    if st != 200:
        done.set()
        sock.close()
        return 2
    gpid = json.loads(resp)["prompt_id"]

    end_types = ("execution_success", "execution_error")
    while time.time() - t0 < DEADLINE_S:
        time.sleep(2)
        with lock:
            types_now = []
            for fr in frames:
                try:
                    types_now.append(json.loads(fr["raw"]).get("type"))
                except Exception:
                    pass
        if any(t in end_types for t in types_now):
            time.sleep(5)   # 终帧后摄尾＝看有无多余越窗帧
            break

    done.set()
    try:
        ws_send_text(sock, json.dumps({"type": "__g5_bye__"}))
    except OSError:
        pass
    sock.close()
    th.join(timeout=5)

    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        for fr in frames:
            f.write(json.dumps(fr, ensure_ascii=False) + "\n")
    print("recorded frames=%d -> %s" % (len(frames), OUT), flush=True)

    parsed = []
    for fr in frames:
        try:
            parsed.append((fr["t"], json.loads(fr["raw"])))
        except Exception:
            parsed.append((fr["t"], None))
    counts = {}
    pid_mismatch = []
    progress_face_ok = True
    progress_with_node = 0
    progress_total = 0
    executing_with_node = 0
    executing_null = 0
    for t, d in parsed:
        if d is None or not isinstance(d, dict):
            continue
        ty = d.get("type")
        counts[ty] = counts.get(ty, 0) + 1
        if "prompt_id" in d and d["prompt_id"] != gpid:
            pid_mismatch.append({"t": t, "type": ty, "prompt_id": d["prompt_id"]})
        dd = d.get("data") if isinstance(d.get("data"), dict) else d
        if ty == "progress":
            progress_total += 1
            if dd.get("node") is not None:
                progress_with_node += 1
            v, m = dd.get("value"), dd.get("max")
            if not (isinstance(v, (int, float)) and isinstance(m, (int, float))
                    and m > 0):
                progress_face_ok = False
        if ty == "executing":
            if dd.get("node") is None:
                executing_null += 1
            else:
                executing_with_node += 1

    checks = {
        "C1_task_start_exactly_one": counts.get("execution_start", 0) == 1,
        "C2_task_success_exactly_one": counts.get("execution_success", 0) == 1,
        "C3_task_error_zero_this_run": counts.get("execution_error", 0) == 0,
        # 会话边界 status 帧＝连接初始一枚（与原生直投同款）；段级 status 全抑制
        "C4_status_only_session_boundary": counts.get("status", 0) == 1,
        "C5_executing_null_suppressed": executing_null == 0,
        "C6_forwarded_executing_carry_node": executing_with_node >= 1,
        "C7_progress_native_face": progress_total >= 1 and progress_face_ok,
        "C8_progress_carry_node": progress_with_node == progress_total,
        "C9_pid_single_value": len(pid_mismatch) == 0,
        # 差分③＝C10＝录流面 opcode 2 帧在场性（计数≥1＋逐帧 JPEG SOI 形制）
        # ＝诚实限制＝判在场性与字节面合法 JPEG 形制，非与直投基线逐字节相等
        # （preview 内容随采样步态不可复现＝裁决件 §四＝票面诚实限制登记沿册）
        "C10_binary_preview_frames_present": (
            len(binary_previews) >= 1
            and all(bp["jpeg_soi"] for bp in binary_previews)),
    }
    verdict = {
        "job_prompt_id": gpid,
        "fp8_of_key_used": fp8(RAW),
        "label": "g5-rec-20261220",
        "client_id": CLIENT_ID,
        "elapsed_s": round(time.time() - t0, 1),
        "frame_type_counts": counts,
        "progress_total": progress_total,
        "progress_with_node": progress_with_node,
        "executing_with_node": executing_with_node,
        "executing_null_suppressed_expected_zero": executing_null,
        "pid_mismatches": pid_mismatch,
        # 差分④＝binary 两字段入 verdict（取证窗件随修＝不入生产码）
        "binary_preview_frames": binary_previews,
        "binary_preview_count": len(binary_previews),
        "checks": checks,
        "all_green": all(checks.values()),
    }
    with open(SUMMARY, "w", encoding="utf-8", newline="\n") as f:
        json.dump(verdict, f, ensure_ascii=False, indent=1)
    print(json.dumps(verdict, ensure_ascii=False, indent=1))
    return 0 if verdict["all_green"] else 1


if __name__ == "__main__":
    sys.exit(main())
