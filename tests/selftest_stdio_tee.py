#!/usr/bin/env python3
"""TK-OPS-SEATLIVE-20261219-1 守卫册：stdio_tee 载体自证（G-S1 六格·零开火）.

判据真源＝票 §②-3 六项＝①utf-8 中文/emoji 行落册（文件字节 UTF-8 解码等值）
②stdout 透传（父侧读数与子侧写行对等）③退出码透传（0/非零两式）
④跨次 append 续写 ⑤非法字节流 replace 解码不崩 ⑥子进程秒死路径具名归因非零退出。

零开火＝夹具自足：被测腿＝gateway/stdio_tee.py 经 sys.executable 子进程真跑
（两解释器恒等复跑＝anaconda 3.11.5＋GPY 面值 python 现读版本现记＝本册随
解释器身份自变）；子进程＝`python -c` 写 stdin/stdout 字节可控夹具；册＝
临时目录下夹具册（零触 C:\\Work\\ComfyUI-cu130\\c{1101,2001,3001}-console.log）。

临时件＝仓根 .scratch/TK-OPS-SEATLIVE-20261219-1/guard/（SCRATCH 制先例
＝selftest_seq_leg），跑毕自清；票面预演件 *.post 居上级目录＝本册不触。

exit≠0 即红。
"""
import os
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
TEE = os.path.join(ROOT, "gateway", "stdio_tee.py")
SCRATCH = os.path.join(ROOT, ".scratch", "TK-OPS-SEATLIVE-20261219-1", "guard")
RESULTS = []


def rec(name, ok, detail=""):
    RESULTS.append((name, bool(ok), detail))
    print(("PASS  " if ok else "FAIL  ") + name + ("" if ok else "  :: " + detail))


def run_tee(logfile, child_code):
    """夹具＝tee 真子进程跑·child 代码经 -c·返回 CompletedProcess（bytes 面）."""
    return subprocess.run(
        [sys.executable, TEE, logfile, sys.executable, "-c", child_code],
        capture_output=True)


def main():
    if os.path.isdir(SCRATCH):
        shutil.rmtree(SCRATCH)
    os.makedirs(SCRATCH)

    # ① utf-8 中文/emoji 行落册＝册文件字节 UTF-8 解码等值（编码格）
    line1 = "加载模型 ℹ 中文🎯 T2V-Audio 行\n"
    log1 = os.path.join(SCRATCH, "tee_enc.log")
    code1 = ("import sys; sys.stdout.buffer.write(%r.encode('utf-8')); "
             "sys.stdout.buffer.flush()" % line1)
    r = run_tee(log1, code1)
    book = open(log1, "rb").read()
    ok1 = (r.returncode == 0 and book.decode("utf-8") == line1
           and book == line1.encode("utf-8"))
    rec("T1-utf8-中文emoji落册解码等值", ok1,
        "rc=%d book=%r" % (r.returncode, book[:80]))

    # ② stdout 透传＝父侧捕获字节流与子侧写行逐字节对等（双面格·窗面腿）
    lines2 = b"alpha line\n\xce\xb2 \xe4\xb8\xad\xe6\x96\x87 emoji-pair\n"
    log2 = os.path.join(SCRATCH, "tee_pass.log")
    code2 = ("import sys; sys.stdout.buffer.write(%r); "
             "sys.stdout.buffer.flush()" % lines2)
    r = run_tee(log2, code2)
    ok2 = r.returncode == 0 and r.stdout == lines2
    rec("T2-stdout字节逐字节透传", ok2,
        "rc=%d want=%r got=%r" % (r.returncode, lines2, r.stdout[:120]))

    # ③ 退出码透传＝0/非零两式（rc=7 直证 bat `set "PRC=%errorlevel%"` 语义）
    log3 = os.path.join(SCRATCH, "tee_rc.log")
    r0 = run_tee(log3, "import sys; sys.exit(0)")
    r7 = run_tee(log3, "import sys; sys.exit(7)")
    ok3 = r0.returncode == 0 and r7.returncode == 7
    rec("T3-退出码透传0/7两式", ok3,
        "rc0=%d rc7=%d" % (r0.returncode, r7.returncode))

    # ④ 跨次 append 续写＝同册两次独立 tee 跑＝两行并列在册（续写格）
    log4 = os.path.join(SCRATCH, "tee_app.log")
    ra = run_tee(log4, "import sys; sys.stdout.buffer.write(b'[A]\\n')")
    rb = run_tee(log4, "import sys; sys.stdout.buffer.write(b'[B]\\n')")
    book4 = open(log4, "rb").read()
    ok4 = ra.returncode == 0 and rb.returncode == 0 and book4 == b"[A]\n[B]\n"
    rec("T4-跨次append续写两行并列", ok4, "book=%r" % book4)

    # ⑤ 非法字节流 replace 解码不崩＝窗面原字节透传＋册面 U+FFFD 落位（异常臂）
    raw5 = b"\xff\xfeA bad\xff stream\n"
    log5 = os.path.join(SCRATCH, "tee_bad.log")
    code5 = ("import sys; sys.stdout.buffer.write(%r); "
             "sys.stdout.buffer.flush()" % raw5)
    r = run_tee(log5, code5)
    book5 = open(log5, "rb").read()
    decoded5 = book5.decode("utf-8")  # 册面必 strict 可解（replace 已消非法位）
    ok5 = (r.returncode == 0 and r.stdout == raw5
           and "\ufffd" in decoded5 and "A bad" in decoded5
           and r.stderr == b"")
    rec("T5-非法字节流replace不崩双面落位", ok5,
        "rc=%d win=%r book=%r stderr=%r"
        % (r.returncode, r.stdout[:60], book5[:60], r.stderr[:120]))

    # ⑥ 秒死/起不来路径＝具名归因＋非零退出（归因格·两变体）
    log6 = os.path.join(SCRATCH, "tee_dead.log")
    # 变体 a＝子进程命令不存在（起不来）＝非零＋stderr 具名归因行
    r_dead = subprocess.run(
        [sys.executable, TEE, log6, "this_exe_does_not_exist_zz.exe"],
        capture_output=True)
    ok6a = (r_dead.returncode != 0
            and b"cannot spawn" in r_dead.stderr
            and b"this_exe_does_not_exist_zz.exe" in r_dead.stderr)
    # 变体 b＝子进程秒死非零退出＝rc 透传＋stderr 具名归因行
    r_fast = run_tee(log6, "import sys; sys.exit(3)")
    ok6b = (r_fast.returncode == 3
            and b"exited rc=3" in r_fast.stderr)
    rec("T6-秒死起不来具名归因非零退出", ok6a and ok6b,
        "dead rc=%d err=%r | fast rc=%d err=%r"
        % (r_dead.returncode, r_dead.stderr[:100],
           r_fast.returncode, r_fast.stderr[:100]))

    # 用法臂补注＝参数不足具名 usage＋非零（腿自护面）
    r_usage = subprocess.run([sys.executable, TEE], capture_output=True)
    rec("T7-参数不足usage具名非零", r_usage.returncode == 2
        and b"usage" in r_usage.stderr,
        "rc=%d" % r_usage.returncode)

    shutil.rmtree(SCRATCH, ignore_errors=True)

    reds = [n for n, ok, _ in RESULTS if not ok]
    print("-" * 60)
    print("stdio_tee 守卫册＝%d/%d 绿 interpreter=%s"
          % (len(RESULTS) - len(reds), len(RESULTS), sys.version.split()[0]))
    if reds:
        print("RED: " + ", ".join(reds))
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
