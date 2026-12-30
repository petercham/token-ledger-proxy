#!/usr/bin/env python3
r"""TK-OPS-KEYSEED-20261220-1 新钉册（G-KS1..4）：keybook_tool 种/检/焚三动作闭集.

判据真源＝票面 §F＋裁面-SAFELOAD-立项-20261220 §五 G-KS 系：
  G-KS1 fp 律单源＝工具源码零摘要函数名字面（grep 机判＝指纹只经
      keyauth.fp_of 单源）＋seed fp／check 回读 fp 与 keyauth --fp 工具腿
      对等钉；两册路径参数化零硬编＝工具源码零册路径字面（机判）。
  G-KS2 形制恒等＝种后 load_keybook 读回恰等预期（既有行＋"_usage" 载体行
      零扰动）；脏行夹具具名归因＋脏行零入门面（load_keybook 判据侧零入）；
      缺册创建带载体行；同 fp 换 label 拒种＋同 label 重种幂等。
  G-KS3 裸 key 三路（stdout/stderr/册面）零字面机判＋零 temp/日志残留＋
      焚后 label 零残留（含 CJK label 面）＋未知 label 焚＝具名败零扰动。
  G-KS4 原子性＝合入中断夹具两型（os.replace 失败注入＋序列化失败注入）
      ＝旧册逐字节不破＋零 .tmp 残留。

agg 供件面形制白纸＝plugin_agg_key_file 指向件＝法定单行裸 key 供件
（collector_proxy._agg_credentials readline 消费形制＝MANIFEST 2.79 运维供件
先例），非 fp JSON 册＝本册对该面只机判 stdout/stderr 零回显＋line1 内容
恒等＋焚后件缺，夹具居系统 temp 零落仓。

先验红不适用＝新工具零既有消费者＝无先验红族（票面 §四 口径）。本册施工前
首跑＝工具文件缺位＝整册红＝缺位直证＝非旧面先验红（对旧面零扰动）。

夹具＝系统 temp 树内 fixture config＋fixture 册（真册 .keys/auth-keys.json
与 .work/comfy-split-leg/.agg_key 零触＝本册从不传真 config 路径）；夹具 key
全为合成测试串（GKSFIXTURE 族＋合成 40-hex 脏行键）。

Run:  python tests/selftest_keybook_tool.py
"""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # tests/ -> 仓根
TOOL = os.path.join(ROOT, "gateway", "keybook_tool.py")
KEYAUTH = os.path.join(ROOT, "gateway", "keyauth.py")
GW_DIR = os.path.join(ROOT, "gateway")

# 合成夹具 key（零真实凭据面）
RAW_A = "sk-GKSFIXTUREA-1111111111111111111111"
RAW_B = "sk-GKSFIXTUREB-2222222222222222222222"
RAW_HEX40 = "0f1e2d3c4b5a69788796a5b4c3d2e1f0a9b8c7d6"  # 脏行夹具：40-hex 键形制
LBL_A = "gks-alpha"
LBL_B = "gks-beta"
LBL_CJK = "测试席位-丙"

PASS, FAIL = [], []


def rec(name, ok, detail=""):
    (PASS if ok else FAIL).append(name)
    print("  %-4s %-58s %s" % ("PASS" if ok else "FAIL", name, detail))


def main():
    tmp = tempfile.mkdtemp(prefix="keybook-selftest-")
    cfg = os.path.join(tmp, "config.json")
    book = os.path.join(tmp, "auth-keys.json")       # fixture 册（temp 树内＝非真册）
    agg = os.path.join(tmp, "agg_key.txt")           # fixture agg 供件

    with open(cfg, "w", encoding="utf-8") as f:
        json.dump({"auth_key_files": ["auth-keys.json"],
                   "plugin_agg_key_file": "agg_key.txt"}, f)

    def write_book(doc):
        with open(book, "w", encoding="utf-8") as f:
            json.dump(doc, f, ensure_ascii=False, indent=1)

    def read_bytes(p):
        try:
            with open(p, "rb") as f:
                return f.read()
        except OSError:
            return None

    def run_tool(args, input_text="", env_extra=None):
        env = dict(os.environ)
        env.pop("KEYBOOK_RAW_KEY", None)
        if env_extra:
            env.update(env_extra)
        return subprocess.run(
            [sys.executable, TOOL, "--config", cfg] + args,
            input=input_text, capture_output=True, text=True,
            encoding="utf-8", timeout=30, env=env, cwd=tmp)

    def run_fp(raw):
        r = subprocess.run([sys.executable, KEYAUTH, "--fp", raw],
                           capture_output=True, text=True,
                           encoding="utf-8", timeout=30)
        return r.stdout.strip()

    def out_of(r):
        return (r.stdout or "") + "\n" + (r.stderr or "")

    # in-process 面（G-KS4 中断注入＋load_keybook 读回）
    sys.path.insert(0, GW_DIR)
    import keyauth as ka
    kbt = None
    tool_present = os.path.isfile(TOOL)
    if tool_present:
        import keybook_tool as kbt  # noqa: F811

    # =================================================================
    # G-KS1 fp 律单源＋路径参数化零硬编（源码面机判）
    # =================================================================
    print("=== G-KS1 fp-law single source + zero hardcoded book paths ===")
    if not tool_present:
        for nm in ("G-KS1 tool source zero digest-fn literal (fp via keyauth only)",
                   "G-KS1 tool source zero hardcoded book path literals",
                   "G-KS1 seed fp parity with keyauth --fp leg (stdin face)",
                   "G-KS1 check readback fps parity with --fp leg (env face)"):
            rec(nm, False, "tool absent (not prior-red: new file, zero consumers)")
    else:
        src = read_bytes(TOOL).lower()
        rec("G-KS1 tool source zero digest-fn literal (fp via keyauth only)",
            src.count(b"sha256") == 0, "sha256-hits=%d" % src.count(b"sha256"))
        rec("G-KS1 tool source zero hardcoded book path literals",
            src.count(b"auth-keys.json") == 0 and src.count(b".agg_key") == 0
            and src.count(b"comfy-split-leg") == 0,
            "auth-keys=%d aggkey=%d splitleg=%d"
            % (src.count(b"auth-keys.json"), src.count(b".agg_key"),
               src.count(b"comfy-split-leg")))

        # 种两枚（stdin 面＋env 面）→ fp 对等钉
        write_book({"_usage": "carrier note fixture", "aabbccdd": "existing-one"})
        rA = run_tool(["seed", "--book", "auth", "--label", LBL_A], input_text=RAW_A)
        mA = re.search(r"fp=([0-9a-f]{8})", out_of(rA))
        fpA_expect = run_fp(RAW_A)
        rec("G-KS1 seed fp parity with keyauth --fp leg (stdin face)",
            rA.returncode == 0 and mA is not None and mA.group(1) == fpA_expect,
            "rc=%d tool=%s leg=%s" % (rA.returncode,
                                      mA.group(1) if mA else "-", fpA_expect))
        rB = run_tool(["seed", "--book", "auth", "--label", LBL_B],
                      env_extra={"KEYBOOK_RAW_KEY": RAW_B})
        mB = re.search(r"fp=([0-9a-f]{8})", out_of(rB))
        fpB_expect = run_fp(RAW_B)
        rec("G-KS1 check readback fps parity with --fp leg (env face)",
            rB.returncode == 0 and mB is not None and mB.group(1) == fpB_expect,
            "rc=%d tool=%s leg=%s" % (rB.returncode,
                                      mB.group(1) if mB else "-", fpB_expect))

    # =================================================================
    # G-KS2 形制恒等（load_keybook 读回＋脏行具名归因＋缺册＋fp 冲突）
    # =================================================================
    print("=== G-KS2 book-shape identity via load_keybook ===")
    if not tool_present:
        for nm in ("G-KS2 seed then load_keybook reads back exactly expected",
                   "G-KS2 check named dirty-row attribution (rc=2)",
                   "G-KS2 dirty rows zero entry into gate face",
                   "G-KS2 clean book check rc=0 zero DIRTY lines",
                   "G-KS2 missing book seeded -> created with carrier row",
                   "G-KS2 fp collision: diff label refused, same label no-op"):
            rec(nm, False, "tool absent")
    else:
        fpA, fpB = run_fp(RAW_A), run_fp(RAW_B)
        got = ka.load_keybook(book)
        rec("G-KS2 seed then load_keybook reads back exactly expected",
            got == {"aabbccdd": "existing-one", fpA: LBL_A, fpB: LBL_B}
            and b"carrier note fixture" in read_bytes(book),
            str(got))

        write_book({"_usage": "note", "aabbccdd": "existing-one",
                    RAW_HEX40: "dirty-key-shape-row",
                    "short": "another-dirty",
                    "ffee0011": ""})
        r = run_tool(["check", "--book", "auth"])
        out = out_of(r)
        rec("G-KS2 check named dirty-row attribution (rc=2)",
            r.returncode == 2
            and out.count("reason=key-not-8-hex-fp") == 2
            and out.count("reason=label-not-nonempty-string") == 1,
            "rc=%d" % r.returncode)
        rec("G-KS2 dirty rows zero entry into gate face",
            ka.load_keybook(book) == {"aabbccdd": "existing-one"}
            and RAW_HEX40 not in out,
            str(ka.load_keybook(book)))

        write_book({"_usage": "note", "aabbccdd": "existing-one", fpA: LBL_A})
        r = run_tool(["check", "--book", "auth"])
        rec("G-KS2 clean book check rc=0 zero DIRTY lines",
            r.returncode == 0 and "DIRTY" not in out_of(r), "rc=%d" % r.returncode)

        if os.path.isfile(book):
            os.unlink(book)
        r = run_tool(["seed", "--book", "auth", "--label", LBL_CJK], input_text=RAW_A)
        doc = json.loads(read_bytes(book).decode("utf-8")) if os.path.isfile(book) else {}
        rec("G-KS2 missing book seeded -> created with carrier row",
            r.returncode == 0 and doc.get("_usage") and doc.get(fpA) == LBL_CJK,
            str(sorted(doc.keys())))

        r1 = run_tool(["seed", "--book", "auth", "--label", "different-label"],
                      input_text=RAW_A)
        r2 = run_tool(["seed", "--book", "auth", "--label", LBL_CJK],
                      input_text=RAW_A)
        got = ka.load_keybook(book)
        rec("G-KS2 fp collision: diff label refused, same label no-op",
            r1.returncode == 2 and "fp-already-present" in out_of(r1)
            and r2.returncode == 0 and got == {fpA: LBL_CJK},
            "rc1=%d rc2=%d face=%s" % (r1.returncode, r2.returncode, got))

    # =================================================================
    # G-KS3 裸 key 三路零字面＋焚后 label 零残留
    # =================================================================
    print("=== G-KS3 raw key zero-literal three paths + burn zero residue ===")
    if not tool_present:
        for nm in ("G-KS3 seed stdout/stderr zero raw literal (stdin face)",
                   "G-KS3 book face bytes zero raw literal",
                   "G-KS3 zero temp/log residue in fixture dir after seed",
                   "G-KS3 burn by label -> zero label residue on book face",
                   "G-KS3 burn unknown label -> rc=2 named + book bytes unchanged",
                   "G-KS3 agg face seed/check/burn: stdout zero raw echo"):
            rec(nm, False, "tool absent")
    else:
        write_book({"_usage": "note", "aabbccdd": "existing-one"})
        rS = run_tool(["seed", "--book", "auth", "--label", LBL_A], input_text=RAW_A)
        face = read_bytes(book) or b""
        rec("G-KS3 seed stdout/stderr zero raw literal (stdin face)",
            RAW_A not in out_of(rS), "rc=%d" % rS.returncode)
        rec("G-KS3 book face bytes zero raw literal",
            RAW_A.encode("utf-8") not in face and fpA.encode() in face,
            "face-bytes=%d" % len(face))
        leftovers = sorted(f for f in os.listdir(tmp)
                           if f not in ("config.json", "auth-keys.json"))
        rec("G-KS3 zero temp/log residue in fixture dir after seed",
            leftovers == [], str(leftovers))

        write_book({"_usage": "note", fpA: LBL_A, "ffee0099": LBL_CJK})
        rB = run_tool(["burn", "--book", "auth", "--label", LBL_CJK])
        face2 = read_bytes(book) or b""
        got = ka.load_keybook(book)
        rec("G-KS3 burn by label -> zero label residue on book face",
            rB.returncode == 0 and LBL_CJK.encode("utf-8") not in face2
            and "ffee0099" not in face2.decode("utf-8") and got == {fpA: LBL_A},
            "rc=%d face=%s" % (rB.returncode, got))

        b0 = read_bytes(book)
        rU = run_tool(["burn", "--book", "auth", "--label", "no-such-label"])
        rec("G-KS3 burn unknown label -> rc=2 named + book bytes unchanged",
            rU.returncode == 2 and "label-not-found" in out_of(rU)
            and read_bytes(book) == b0, "rc=%d" % rU.returncode)

        # agg 供件面（法定单行裸 key 形制＝件内法定落 raw＝工具面三路只 stdout/stderr/新增残留）
        rAg = run_tool(["seed", "--book", "agg"], input_text=RAW_A)
        rAc = run_tool(["check", "--book", "agg"])
        faceAgg = read_bytes(agg) or b""
        rec("G-KS3 agg face seed/check/burn: stdout zero raw echo",
            RAW_A not in out_of(rAg) and RAW_A not in out_of(rAc)
            and re.search(r"fp=([0-9a-f]{8})", out_of(rAg)) is not None
            and run_fp(RAW_A) == re.search(r"fp=([0-9a-f]{8})",
                                           out_of(rAg)).group(1),
            "rcSeed=%d rcCheck=%d" % (rAg.returncode, rAc.returncode))
        rbAg = run_tool(["burn", "--book", "agg"])
        rec("G-KS2 agg face content parity + burn unlinks file",
            faceAgg == (RAW_A + "\n").encode("utf-8")
            and rAc.returncode == 0
            and rbAg.returncode == 0 and not os.path.exists(agg),
            "rcBurn=%d" % rbAg.returncode)

    # =================================================================
    # G-KS4 原子性＝合入中断夹具两型（in-process 注入＝确定性夹具）
    # =================================================================
    print("=== G-KS4 merge interruption fixtures keep old book intact ===")
    if not tool_present:
        for nm in ("G-KS4 os.replace failure: old book byte-identical + no temp residue",
                   "G-KS4 serialization failure: old book byte-identical + no temp residue"):
            rec(nm, False, "tool absent")
    else:
        write_book({"_usage": "note", "aabbccdd": "existing-one"})
        b0 = read_bytes(book)

        orig_replace = kbt.os.replace

        def boom(*a, **k):
            raise OSError("injected replace failure (fixture)")
        raised = False
        try:
            kbt.os.replace = boom
            try:
                kbt.merge_auth_book(book, "gks-atomic", RAW_A)
            except OSError:
                raised = True
        finally:
            kbt.os.replace = orig_replace
        residue = [f for f in os.listdir(tmp) if ".tmp-" in f]
        rec("G-KS4 os.replace failure: old book byte-identical + no temp residue",
            raised and read_bytes(book) == b0 and residue == [],
            "raised=%s residue=%s" % (raised, residue))

        raised2 = False
        try:
            kbt.atomic_write_json(book, {"x": {1, 2}})   # 不可序列化 doc＝合入中断型二
        except TypeError:
            raised2 = True
        residue2 = [f for f in os.listdir(tmp) if ".tmp-" in f]
        rec("G-KS4 serialization failure: old book byte-identical + no temp residue",
            raised2 and read_bytes(book) == b0 and residue2 == [],
            "raised=%s residue=%s" % (raised2, residue2))

    shutil.rmtree(tmp, ignore_errors=True)
    print("\nRESULT: %d passed, %d failed" % (len(PASS), len(FAIL)))
    if FAIL:
        for name in FAIL:
            print("  FAILED: %s" % name)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
