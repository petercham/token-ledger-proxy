# -*- coding: utf-8 -*-
"""B-UNIGW-8188-HANDLER-20261215 S-3 先行验证件（spike＝不入产码路径）.

署名＝工程席。本版＝从零重写：旧主理人草拟件已按用户裁定整体作废删除，
本文件非其改写衍生物（结构改笔＝loop-owned pump 在册表＋当票 Task 经
call_soon_threadsafe 取消＋chunked 增量性判据）。

三要件＝票面白纸（判据不放宽）：
  W1 跨线程流：ThreadingHTTPServer 工作线程 ⇄ 常驻 asyncio 环线程
     （run_coroutine_threadsafe＋环内 asyncio.Queue），chunked 逐片
     写回——判据含增量性：首片到岸时刻与全流到岸时刻差 ≥ 片间隔
     结构和（证明不是一口气攒完再写）；
  W2 中途断开：客户端 SO_LINGER(1,0) 真发 RST → 服务端写腿必撞
     ConnectionResetError(10054)（断开证据＝当场快照 branch_dc，
     静默正常收尾＝该格红）→ 环侧 pump task cancel 零泄漏 →
     后续连接全流恢复；
  W3 WebSocket：do_GET 见 Upgrade → RFC6455 握手 101＋
     Sec-WebSocket-Accept（按 GUID 现算比对）→ 裸套接字交环线程
     （loop.connect_accepted_socket）→ 帧编解码：掩码文本帧
     （200B 载荷＝走 126 扩展长度腿）echo 往返＋close 帧往返绿。

自包含：一个 spike 宿主（口 8388）＋一个 spike 环线程，
不碰生产端口（8080/8081/8188/8189/8787/1101/2001/3001/43176）与生产码。

── 上一轮实跑钉死的技术教训（本版按硬约束写法落码）──
L1 真断开（Windows）：detach 后 os.close 不可用——detach 返回的是
   SOCKET 内核句柄不是 CRT fd，os.close 直接 Errno 9（EBADF）.
   真断开＝固定顺序：SO_LINGER(1,0) → resp.close()（放掉 http.client
   的 makefile 引用链：resp.fp → ChunkedIO → BufferedReader → SocketIO
   逐级 decref）→ raw.close()（此时 _io_refs==0 才真关句柄发 RST）.
   顺序颠倒或漏 resp.close＝连接其实没断、服务端写腿静默全绿＝假绿.
L2 断开腿证据要终态快照：恢复连会覆写共享状态（last_branch）＝
   不快照则读到 normal-complete＝误导性读数. branch_dc 在断开
   工作线程 except 腿内当场写入，判据只读 branch_dc.
"""
import asyncio
import base64
import hashlib
import http.client
import socket
import struct
import threading
import time
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler

HOST = "127.0.0.1"
PORT = 8388                      # spike 专属口＝不撞在场服务段
WS_GUID = "258EAFA5-E914-47DA-95CA-C5AB0DC85B11"   # RFC6455 §1.3
FAST_CHUNKS, FAST_GAP = 5, 0.15  # W1/恢复连流参数
SLOW_CHUNKS, SLOW_GAP = 12, 0.25  # W2 慢流＝断开后服务端仍有足够片可写

# ---- 常驻环线程（对位内核 S-2 的 runtime 环）----
LOOP = asyncio.new_event_loop()


def _loop_boot():
    asyncio.set_event_loop(LOOP)
    LOOP.run_forever()


threading.Thread(target=_loop_boot, daemon=True).start()

# 环内在册 pump 表＝只有环线程增删；零泄漏判据＝测试线程读 len()
ACTIVE_PUMPS = set()

RESULTS = {}


def record(name, ok, note=""):
    RESULTS[name] = (bool(ok), note)
    print("[spike] %-28s %s %s" % (name, "PASS" if ok else "FAIL", note),
          flush=True)


# ---- 环侧异步生成器＝对位 aiohttp 流语义源 ----
async def agen_source(n=FAST_CHUNKS, gap=FAST_GAP):
    for i in range(n):
        yield b"chunk-%d\n" % i
        await asyncio.sleep(gap)


async def _pump(agen, q):
    """环内生成器泵：agen → 环内 Queue；末哨 None＝正常收尾."""
    try:
        async for part in agen:
            await q.put(part)
        await q.put(None)
    finally:
        ACTIVE_PUMPS.discard(asyncio.current_task())


async def _spawn_pump(agen, q):
    """环内 spawn pump task 并登记在册（本协程无 await＝登记原子完成）."""
    task = LOOP.create_task(_pump(agen, q))
    ACTIVE_PUMPS.add(task)
    return task


def bridge_iter(agen, pump_box):
    """跨线程桥＝同步侧从环线程逐片取回.

    pump_box＝单元素 list＝[run_coroutine_threadsafe(_spawn_pump) 的
    同步 Future]；.result() 拿到环内 pump Task＝断开腿经
    LOOP.call_soon_threadsafe(task.cancel) 取消（不靠同步 Future 的
    cancel——spawn Future 先完成时那是空转）.
    """
    q = asyncio.Queue(maxsize=8)
    fut = asyncio.run_coroutine_threadsafe(_spawn_pump(agen, q), LOOP)
    pump_box.append(fut)
    while True:
        item = asyncio.run_coroutine_threadsafe(q.get(), LOOP).result(timeout=10)
        if item is None:
            break
        yield item


def cancel_pump_box(pump_box):
    """断开腿：经环线程取消在册 pump task＝零泄漏路径."""
    for fut in pump_box:
        try:
            task = fut.result(timeout=5)
        except Exception as e:
            print("[spike] pump handle unavailable: %r" % (e,), flush=True)
            continue
        try:
            LOOP.call_soon_threadsafe(task.cancel)
        except RuntimeError as e:
            print("[spike] loop down, pump uncancelable: %r" % (e,), flush=True)


# ---- spike 宿主（ThreadingHTTPServer＝对位内核宿主形态）----
class SpikeHandler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    # 观测面（类级）：恢复连会覆写 last_branch＝断开证据只认 branch_dc（L2）
    last_branch = "none"
    branch_dc = ""
    linger_ok = None

    def log_message(self, *a):
        pass

    def do_GET(self):
        if self.path.startswith("/stream"):
            self._stream(slow="slow" in self.path)
        elif self.path.startswith("/ws"):
            self._ws_upgrade()
        else:
            self.send_response(404)
            self.send_header("Content-Length", "0")
            self.end_headers()

    def _stream(self, slow=False):
        # 内核 _start_chunked 同款形状（对位 collector_proxy :1845）
        self.send_response(200)
        self.send_header("Content-Type", "text/event-stream")
        self.send_header("Transfer-Encoding", "chunked")
        self.end_headers()
        pump_box = []
        br = bridge_iter(
            agen_source(n=SLOW_CHUNKS if slow else FAST_CHUNKS,
                        gap=SLOW_GAP if slow else FAST_GAP),
            pump_box,
        )
        try:
            for part in br:
                self.wfile.write(b"%x\r\n" % len(part) + part + b"\r\n")
                self.wfile.flush()
            self.wfile.write(b"0\r\n\r\n")
            SpikeHandler.last_branch = "normal-complete"
        except (ConnectionResetError, BrokenPipeError, OSError) as e:
            # W2 断开腿：写腿撞 RST＝按形状退＋环侧 pump 取消
            # （连接已死＝阻断 keep-alive 续读，不给 socketserver 留
            # 第二次 readline 撞 RST 的 traceback 噪音）
            self.close_connection = True
            SpikeHandler.last_branch = "write-error:%r" % (e,)
            if slow:
                # L2：终态快照当场写入＝不受后续恢复连覆写
                SpikeHandler.branch_dc = SpikeHandler.last_branch
            cancel_pump_box(pump_box)
        finally:
            pump_box.clear()

    def _ws_upgrade(self):
        key = self.headers.get("Sec-WebSocket-Key")
        if not key or (self.headers.get("Upgrade") or "").lower() != "websocket":
            self.send_error(400, "missing ws upgrade headers")
            return
        accept = base64.b64encode(
            hashlib.sha1((key + WS_GUID).encode()).digest()).decode()
        self.send_response(101, "Switching Protocols")
        self.send_header("Upgrade", "websocket")
        self.send_header("Sec-WebSocket-Accept", accept)
        self.end_headers()
        self.wfile.flush()
        # 裸套接字交环线程（对位 S-2 handler 门的 ws 腿）.
        # 本工作线程同步等往返完成再返回＝防 socketserver finish()
        # 在环腿未完时关腿；close_connection＝阻断 keep-alive 续读.
        sock = self.connection
        self.close_connection = True
        fut = asyncio.run_coroutine_threadsafe(ws_echo(sock), LOOP)
        fut.result(timeout=10)


# ---- W3 环侧最小 RFC6455 帧编解码 ----
async def _read_ws_frame(reader):
    """解一帧：返回 (opcode, 解码后 payload)（掩码帧就地解掩码）."""
    b0, b1 = await reader.readexactly(2)
    opcode = b0 & 0x0F
    masked = bool(b1 & 0x80)
    ln = b1 & 0x7F
    if ln == 126:
        ln = struct.unpack("!H", await reader.readexactly(2))[0]
    elif ln == 127:
        ln = struct.unpack("!Q", await reader.readexactly(8))[0]
    mask = await reader.readexactly(4) if masked else b""
    data = await reader.readexactly(ln)
    if masked:
        data = bytes(b ^ mask[i % 4] for i, b in enumerate(data))
    return opcode, data


def _ws_frame(opcode, payload, masked=False):
    """编一个 FIN 帧（客户端→服务端腿必掩码；服务端腿不掩码）."""
    out = bytearray([0x80 | opcode])
    n = len(payload)
    if n < 126:
        out.append((0x80 if masked else 0) | n)
    elif n < 65536:
        out.append((0x80 if masked else 0) | 126)
        out += struct.pack("!H", n)
    else:
        out.append((0x80 if masked else 0) | 127)
        out += struct.pack("!Q", n)
    if masked:
        mask = b"\x24\x2b\x2f\x31"
        out += mask + bytes(b ^ mask[i % 4] for i, b in enumerate(payload))
    else:
        out += payload
    return bytes(out)


async def ws_echo(sock):
    """环侧：收一帧掩码文本→回文本 echo→收 close→回 close（status 1000）."""
    loop = asyncio.get_running_loop()
    reader = asyncio.StreamReader()
    protocol = asyncio.StreamReaderProtocol(reader)
    transport, _ = await loop.connect_accepted_socket(lambda: protocol, sock)
    try:
        opcode, payload = await _read_ws_frame(reader)
        if opcode != 0x1:
            raise RuntimeError("W3: expected text frame, got opcode=%d" % opcode)
        transport.write(_ws_frame(0x1, b"echo:" + payload))
        op2, _ = await _read_ws_frame(reader)
        if op2 != 0x8:
            raise RuntimeError("W3: expected close frame, got opcode=%d" % op2)
        transport.write(_ws_frame(0x8, struct.pack("!H", 1000)))
        return True
    finally:
        transport.close()


# ---- 测试客户端（主线程）----
def _sock_recv_exactly(s, n):
    buf = b""
    while len(buf) < n:
        b = s.recv(n - len(buf))
        if not b:
            raise ConnectionError("peer closed while expecting %d bytes" % n)
        buf += b
    return buf


def _read_ws_frame_sock(s):
    """同步侧解帧（与环侧对称的客户端腿编解码）."""
    b0, b1 = _sock_recv_exactly(s, 2)
    opcode = b0 & 0x0F
    ln = b1 & 0x7F
    if ln == 126:
        ln = struct.unpack("!H", _sock_recv_exactly(s, 2))[0]
    elif ln == 127:
        ln = struct.unpack("!Q", _sock_recv_exactly(s, 8))[0]
    return opcode, _sock_recv_exactly(s, ln)   # 服务端腿不掩码


def client_stream_full():
    """W1：五片全到＋chunked＋逐片增量（首片到岸早于全流一个片间隔和）."""
    conn = http.client.HTTPConnection(HOST, PORT, timeout=10)
    conn.connect()
    try:
        conn.sock.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
    except OSError:
        pass
    t0 = time.monotonic()
    conn.request("GET", "/stream")
    resp = conn.getresponse()
    first = resp.read(8)                 # 8＝恰一片载荷＝首片单独到岸
    t_first = time.monotonic() - t0
    body = first + resp.read()
    t_all = time.monotonic() - t0
    status, ctype = resp.status, resp.getheader("Content-Type", "")
    conn.close()
    ok_full = (status == 200 and "event-stream" in ctype
               and all(b"chunk-%d" % i in body for i in range(FAST_CHUNKS)))
    # 增量性下界＝(n-1)*gap 的 7 成（片间 sleep 在环线程＝同步侧拿不齐＝必红）
    min_spread = (FAST_CHUNKS - 1) * FAST_GAP * 0.7
    ok_incr = (t_all - t_first) >= min_spread
    record("W1 cross-thread-stream", ok_full and ok_incr,
           "status=%s ctype=%s first=%r t_first=%.2fs t_all=%.2fs "
           "spread>=%.2f ok_incr=%s"
           % (status, ctype, first, t_first, t_all, min_spread, ok_incr))


def client_stream_disconnect():
    """W2：读一片后真发 RST→写腿撞 10054→pump 零泄漏→恢复连全流.

    断开写法＝教训 L1 固定顺序（SO_LINGER(1,0) → resp.close() 放
    _io_refs → raw.close() 真关发 RST）；detach/os.close 在 Windows
    不可用（SOCKET 句柄≠CRT fd）. 判据只读 branch_dc 快照＝教训 L2.
    """
    conn = http.client.HTTPConnection(HOST, PORT, timeout=8)
    conn.connect()
    raw = conn.sock
    conn.request("GET", "/stream?slow=1")
    resp = conn.getresponse()
    first = resp.read(8)
    ok_first = first == b"chunk-0\n"
    try:
        raw.setsockopt(socket.SOL_SOCKET, socket.SO_LINGER,
                       struct.pack("ii", 1, 0))
        SpikeHandler.linger_ok = True
    except OSError:
        SpikeHandler.linger_ok = False
    resp.close()                  # L1 步一：放 makefile 引用链
    raw.close()                   # L1 步二：_io_refs==0＝真关句柄发 RST
    # 等服务端写腿撞 RST 走 except 腿（当场快照 branch_dc）
    deadline = time.monotonic() + 6.0
    while time.monotonic() < deadline and not SpikeHandler.branch_dc:
        time.sleep(0.2)
    branch_dc = SpikeHandler.branch_dc   # L2：只读快照＝不读可被覆写的 last_branch
    # 再等 cancel 腿落定（pump 的 finally 从在册表除名）
    deadline2 = time.monotonic() + 4.0
    while time.monotonic() < deadline2 and ACTIVE_PUMPS:
        time.sleep(0.1)
    leak = len(ACTIVE_PUMPS)
    # 后续连接全流恢复＝宿主腿不死
    conn2 = http.client.HTTPConnection(HOST, PORT, timeout=10)
    conn2.request("GET", "/stream")
    body2 = conn2.getresponse().read()
    conn2.close()
    ok_resume = all(b"chunk-%d" % i in body2 for i in range(FAST_CHUNKS))
    ok_10054 = "ConnectionResetError(10054" in branch_dc
    record("W2 stream-disconnect",
           ok_first and ok_10054 and leak == 0 and ok_resume,
           "first=%r branch_dc=%s leak=%d resume=%s linger=%s"
           % (first, branch_dc or "<none>", leak, ok_resume,
              SpikeHandler.linger_ok))


def client_ws_roundtrip():
    """W3：自写最小 ws 客户端对环侧帧编解码往返（掩码腿双向核对）."""
    s = socket.create_connection((HOST, PORT), timeout=10)
    try:
        s.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
    except OSError:
        pass
    key = base64.b64encode(b"0123456789abcdef").decode()
    s.sendall((
        "GET /ws HTTP/1.1\r\nHost: %s:%d\r\nUpgrade: websocket\r\n"
        "Connection: Upgrade\r\nSec-WebSocket-Key: %s\r\n"
        "Sec-WebSocket-Version: 13\r\n\r\n" % (HOST, PORT, key)).encode())
    # 逐字节读到 header 结束（101 响应无 body 定界可依赖）
    buf = b""
    while b"\r\n\r\n" not in buf:
        b = s.recv(1)
        if not b:
            break
        buf += b
    lines = buf.decode("latin-1").split("\r\n")
    expect = base64.b64encode(
        hashlib.sha1((key + WS_GUID).encode()).digest()).decode()
    ok_hand = (len(lines) >= 2 and lines[0].split(" ")[1] == "101"
               and any(l.lower().startswith("sec-websocket-accept:")
                       and l.split(":", 1)[1].strip() == expect
                       for l in lines))
    # 发掩码文本帧（200B＞125＝走 126 扩展长度腿）
    payload = bytes((i * 7 + 3) % 256 for i in range(200))
    s.sendall(_ws_frame(0x1, payload, masked=True))
    # 收 echo 回帧（服务端腿不掩码）
    op1, data = _read_ws_frame_sock(s)
    ok_echo = op1 == 0x1 and data == b"echo:" + payload
    # 发掩码 close 帧（空载荷）→ 收 close 回帧（payload＝status 1000）
    s.sendall(_ws_frame(0x8, b"", masked=True))
    op2, cpay = _read_ws_frame_sock(s)
    ok_close = op2 == 0x8 and cpay == struct.pack("!H", 1000)
    s.close()
    record("W3 ws-handshake-echo-close", ok_hand and ok_echo and ok_close,
           "hand=%s echo=%s close=%s" % (ok_hand, ok_echo, ok_close))


if __name__ == "__main__":
    SERVER = ThreadingHTTPServer((HOST, PORT), SpikeHandler)
    SERVER.daemon_threads = True
    threading.Thread(target=SERVER.serve_forever, daemon=True).start()
    time.sleep(0.3)
    try:
        client_stream_full()
        client_stream_disconnect()
        client_ws_roundtrip()
    finally:
        SERVER.shutdown()
    allok = len(RESULTS) == 3 and all(ok for ok, _ in RESULTS.values())
    print("[spike] VERDICT:",
          "S-3 GATE PASS -> S-1 may proceed" if allok
          else "S-3 GATE FAIL -> fall back to A (8189 stays)", flush=True)
    raise SystemExit(0 if allok else 1)
