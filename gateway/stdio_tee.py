#!/usr/bin/env python3
"""stdio tee 腿（TK-OPS-SEATLIVE-20261219-1）：窗面＋册面双面中继（观测面续装）.

用法＝`stdio_tee.py <logfile> <cmd> [args...]`。Popen 子进程
stdout=PIPE／stderr=STDOUT（并流＝窗面与册面顺序同源），逐行读：

①字节原样回递自身 stdout＝窗面在岗（WINCONSOLE 不落＝用户 12-15 直令
  「拉起的 ComfyUI 就是真实的 ComfyUI 控制台」照兑现；写 sys.stdout.buffer
  ＝本腿自身 stdio 码页零参与＝gbk 窗下无 UnicodeEncodeError 崩链）；
②同步 append `<logfile>`＝utf-8 errors=replace 解码后以 UTF-8 字节落册、
  逐行 flush（行缓冲）、append-only 无轮转（沿 watchdog 律与其 `_child_env`
  编码定性承接：册面 UTF-8 字节、chcp 936 窗 type 显示非 ASCII 可乱、
  用 UTF-8 读正常）。册不可开＝stderr 具名归因后窗面单腿续跑＝观测腿
  不拉实例（观测面保守＝册面故障不夺窗面与实例）。

退出码＝子进程退出码透传（bat 尾 `set "PRC=%errorlevel%"` 语义保真）；
子进程起不来＝stderr 具名 print＋非零退出；子进程非零退出＝stderr 具名
归因行（秒死路径可归因＝A 侧终判复线取证面）。

stdin／env＝继承现势（bat 层 `CGW_CONSOLE_LOG`／`PYTHONUNBUFFERED` 两行
在岗零改直接复用；看护路 PYTHONIOENCODING 已由 `_child_env` 注入、手工
bat 路缺＝本腿 replace 解码兜底＝bat 改动面再窄一格的自决取窄）。

已知限制如实注＝Ctrl+C 群发沿用 bat/进程组现势行为＝本腿不做额外信号
工程（YAGNI）。stdlib only·零第三方依赖。
"""
import subprocess
import sys


def main(argv):
    if len(argv) < 3:
        print('[stdio_tee] usage: stdio_tee.py <logfile> <cmd> [args...]',
              file=sys.stderr)
        return 2
    logfile, cmd = argv[1], argv[2:]
    try:
        child = subprocess.Popen(cmd, stdout=subprocess.PIPE,
                                 stderr=subprocess.STDOUT)
    except OSError as exc:
        print('[stdio_tee] cannot spawn "%s": %s' % (' '.join(cmd), exc),
              file=sys.stderr)
        return 1
    try:
        logf = open(logfile, 'ab')  # append-only·无轮转（ops face 沿 watchdog 律）
    except OSError as exc:
        print('[stdio_tee] cannot open log "%s": %s (window-only fallback)'
              % (logfile, exc), file=sys.stderr)
        logf = None
    out = sys.stdout.buffer
    while True:
        line = child.stdout.readline()  # bytes·并流单通道＝窗册顺序同源
        if not line:
            break
        out.write(line)                 # ①窗面＝字节原样
        out.flush()                     # 行缓冲＝窗即时可读
        if logf is not None:
            logf.write(line.decode('utf-8', 'replace').encode('utf-8'))
            logf.flush()                # ②册面＝UTF-8 字节·非法位 replace 落册
    rc = child.wait()
    if logf is not None:
        logf.close()
    if rc != 0:
        print('[stdio_tee] child "%s" exited rc=%d' % (' '.join(cmd), rc),
              file=sys.stderr)
    return rc


if __name__ == '__main__':
    sys.exit(main(sys.argv))
