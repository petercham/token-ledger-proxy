#!/usr/bin/env python3
r"""TK-UNIGW-TERMDOM-20261215-1 刀一行为钉册拆分件（declaration_face 册）：申报面值＋刀二术语面。

来源＝tests/selftest_termdom_rename.py 按域拆分（STRUCT-GOV-BATCH1-20270102
事项一）；收纳格：t8_declaration_face（T-8 申报面值随滚）、t9_blade2_term_face
（T-9a~T-9h 刀二申报面值/门键身份/死注册清算/G-7 随修/history 标签/print 前缀
族/死腿清算/monitor 徽标）。
判据、rec 格名与断言值逐字不变；前导 :97-147 完整誊录（FIX_PROFILE/FIX_DECL
env 在 import split_gateway 前全局生效，禁按直接引用裁剪）。
形制＝in-process 免真机；解释器口径＝基座 anaconda；exit≠0 即红。
"""
import ast
import hashlib
import io
import json
import os
import sys
import threading
import time
import contextlib
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
PKG = os.path.join(ROOT, "plugins", "comfy_split")

for _pk in ("HTTP_PROXY", "HTTPS_PROXY", "ALL_PROXY",
            "http_proxy", "https_proxy", "all_proxy"):
    os.environ.pop(_pk, None)
os.environ["NO_PROXY"] = "127.0.0.1,localhost"

import tempfile  # noqa: E402

TMP = tempfile.mkdtemp(prefix="termdom_rename_")

# 夹具档案＝三枚带 watch 段宿主（_managed_hosts 三行面）＝GATEWAY_PROFILE 指此
FIX_PROFILE = os.path.join(TMP, "gateway_profile.json")
with open(FIX_PROFILE, "w", encoding="utf-8") as f:
    json.dump({
        "hosts": [
            {"name": "A", "url": "http://127.0.0.1:1101", "services": ["D"],
             "slots": 1, "watch": {"script": "start_comfyui.bat",
                                   "cwd": "C://fixture"}},
            {"name": "B", "url": "http://127.0.0.1:2001",
             "services": ["T", "V"], "slots": 1,
             "watch": {"script": "start_comfyui_tv.bat", "cwd": "C://fixture"}},
            {"name": "V6", "url": "http://127.0.0.1:3001",
             "services": ["V"], "slots": 1,
             "watch": {"script": "start_comfyui_vae.bat", "cwd": "C://fixture"}},
        ],
        "gpus": [], "ram_total_gb": 1, "comfyui_version": None,
        "built_at": "fixture", "machine_id": "fixture",
    }, f)

# rev-EXPWLIST-20261216-1 夹具隔离钉＝缺省态申报夹具＝真件副本去 status_exposure
# 附挂节（运行申报件已按 A 申领挂白名单＝活体在岗态；本册 T3d/T3g 缺省态钉
# 判定面对象＝「申报缺位/无附挂节」态＝夹具自造指 GATEWAY_DECLARATION＝
# 随 cg import 前设值＝装载器单源读 env）。外露臂钉另自造 decl_exp（下臂）。
FIX_DECL = os.path.join(TMP, "gateway_declaration.json")
_decl_live = json.load(open(os.path.join(PKG, "plugin_declaration.json"),
                            encoding="utf-8"))
_decl_live.pop("status_exposure", None)
with open(FIX_DECL, "w", encoding="utf-8") as f:
    json.dump(_decl_live, f, ensure_ascii=False)
os.environ["GATEWAY_DECLARATION"] = FIX_DECL
os.environ["COMFY_SPLIT_GUARD"] = "1"
os.environ["GATEWAY_WORK"] = TMP
os.environ["GATEWAY_PROFILE"] = FIX_PROFILE
os.environ["COMFY_ROOT"] = TMP

sys.path.insert(0, os.path.join(ROOT, "gateway"))
sys.path.insert(0, PKG)   # PKG 居首＝插件自持 keyauth 单源（沿 parity/consume_legs 口径）
import split_gateway as cg  # noqa: E402

RESULTS = []


def rec(name, ok, detail=""):
    RESULTS.append((name, bool(ok), detail))
    print(("PASS  " if ok else "FAIL  ") + name + ("" if ok else "  :: " + detail))



def t8_declaration_face():
    decl_path = os.path.join(PKG, "plugin_declaration.json")
    decl = json.load(open(decl_path, encoding="utf-8"))
    rec("T8a route_prefixes == ['/comfy', '/facade/status'] (单前缀＋过渡别名枚)",
        decl["business_gate"]["route_prefixes"] == ["/comfy", "/facade/status"],
        "got=%s" % decl["business_gate"]["route_prefixes"])
    faces = [s.get("source_face") for s in decl["observability"]]
    # rev-INTK-0115 随滚（观测卡直修＝observability 段 7→2 节＝status-ports/
    # status-hosts/lanes-diag/report-tenants/ws-events 五节退场＝本腿旧钉
    # 七面值数组所钉对象面退场＝换代律随滚为现值两枚（status-capability
    # →/comfy/ports＋status-unified→/comfy/status）＝合法改码非弱化＝
    # 随修口径沿 T7c 面退场钉先例）
    # rev-PLUGCARD 再随修（TK-MON-PLUGCARD-20261222-1＝两旧段身份全部重排＝
    # status-unified→status-llm 源面 /ext.json（主数值位 gate.inflight 口径
    # ＝网关闸在途）＋status-capability→status-mmd 源面 /comfy/status（主数值位
    # in_flight_total＝MMD 实例在途）＝净结果仍 2 段＝faces 面值数组随滚
    # ["/ext.json", "/comfy/status"]＝合法改码非弱化＝随修口径同上）
    rec("T8b observability source_face rolled (PLUGCARD 2 cards = 1x /ext.json +1x /comfy/status)",
        faces == ["/ext.json", "/comfy/status"],
        "got=%s" % faces)
    rec("T8c method_scope wording rolled (旧文零残留)",
        "/comfy" in decl["business_gate"]["method_scope"]
        and "rev-TERMDOM" in decl["business_gate"]["method_scope"],
        "scope=%r" % decl["business_gate"]["method_scope"][:80])
    # 内核主钉装载绿（plugin_registry 校验器对该申报同 PASS＝三钉一致邻面）
    import plugin_registry as prg
    rec("T8d kernel validator accepts rolled declaration (shape intact)",
        prg.validate_plugin_declaration(decl) is not None, "")
    # door_hit 前缀语义机械覆盖断言（gate_registry.door_hit :615-616 同款判定式）
    def _prefix_hit(path, p):
        return path == p or path.startswith(p.rstrip("/") + "/")
    ok_prefix = (all(_prefix_hit(x, "/comfy") for x in
                     ("/comfy/status", "/comfy/view/anything", "/comfy/ws",
                      "/comfy/metering"))
                 and not _prefix_hit("/facade/stop", "/comfy")
                 and _prefix_hit("/facade/status", "/facade/status"))
    rec("T8e door_hit prefix semantics pin (/comfy covers /comfy/*, control face not covered)",
        ok_prefix, "")




def t9_blade2_term_face():
    """rev-TERMDOM 刀二钉＝码内/台账面术语迁移（票 §裁定五刀二白纸）。"""
    decl_path = os.path.join(PKG, "plugin_declaration.json")
    decl = json.load(open(decl_path, encoding="utf-8"))
    rec("T9a plugin_id rolled to comfy-split-gateway (gate_key 身份源)",
        decl["plugin_id"] == "comfy-split-gateway",
        "got=%r" % decl["plugin_id"])
    fv = decl.get("face_values") or {}
    rec("T9b face_values.facade_kind == comfyui-split (键名沿册＝票白纸只滚面值)",
        fv.get("facade_kind") == "comfyui-split",
        "got=%r keys=%s" % (fv.get("facade_kind"), sorted(fv.keys())))

    # T-9b' 门键身份随滚＝装载腿派生腿 want[plugin_id] 直用作门键源面钉
    # （rev-HOTWIRE 随滚注＝注册原语调用收口移 gate_registry.ensure_gates 差分
    # 一条路＝门键＝plugin_id 直用语义不变＝身份源面从 register_gate(pid,…)
    # 滚为 want[pid]＝合法改码随修沿 OBSFIX/CTKEYS 形制）
    boot = open(os.path.join(ROOT, "gateway", "plugin_bootstrap.py"),
                encoding="utf-8-sig").read()
    rec("T9b' bootstrap leg derives gate_key from plugin_id verbatim (want[pid] keyed by plugin_id)",
        "want[pid] = entity" in boot and "for pid in sorted(decls):" in boot, "")

    # T-9d G-7 收敛步骤 2/3 随修（TK-STRUCT-PLUGINS-HOIST-20261230-1）＝
    # B 叶 keyauth.py 退役（keys_path 四函数零活消费者删除），cg._keyauth
    # 唯一解析到 A 叶 gateway/keyauth.py；原 keys_path() 册名钉退役，改指
    # A 叶 fp_of 律钉：fp_of("x") == sha256(x, surrogateescape)[:8] 与
    # A 叶 raw_key 提取同律（ASCII 域等值直证）。
    rec("T9d G-7 A-leaf fp_of law single source (B keyauth retired, cg._keyauth = gateway/keyauth.py)",
        cg._keyauth.__file__.endswith(os.path.join("gateway", "keyauth.py"))
        and cg._keyauth.fp_of("fixture-key-9") == hashlib.sha256(
            b"fixture-key-9").hexdigest()[:8],
        "file=%s fp=%s" % (getattr(cg._keyauth, "__file__", "?"),
                           cg._keyauth.fp_of("fixture-key-9")))

    # T-9e history 提交标签滚＝码面新标签在位＋旧标签零在位（史面不回改）
    src = open(os.path.join(PKG, "split_gateway.py"),
               encoding="utf-8-sig").read()
    rec("T9e history submit label rolled to gateway tag",
        '"prompt": [self.pid, "gateway", self.graph_frozen' in src
        and '"prompt": [self.pid, "facade", self.graph' not in src, "")

    # T-9f print 前缀族清算＝两件零 [facade]＋[gateway] 在位（G-7 步骤 3
    # 随修：B 叶 keyauth.py 退役出枚举，其 print 前缀清算随文件删除闭合；
    # A 叶 gateway/keyauth.py 打印面不在 PKG 枚举射程）
    for leaf in ("split_gateway.py", "safety_lines.py"):
        txt = open(os.path.join(PKG, leaf), encoding="utf-8-sig").read()
        rec("T9f print-prefix cleared %s ([facade] zero / [gateway] present)" % leaf,
            'print("[facade]' not in txt and 'print("[gateway]' in txt,
            'facade=%s gateway=%s' % (txt.count('print("[facade]'),
                                      txt.count('print("[gateway]')))

    # T-9g 死注册配套死腿清算＝watchlist_rows 退场＋S-6 活腿保留
    pdecl_src = open(os.path.join(PKG, "plugin_declaration.py"),
                     encoding="utf-8-sig").read()
    tree = ast.parse(pdecl_src)
    topnames = {n.name for n in tree.body
                if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))}
    rec("T9g watchlist_rows retired (sole consumer h_watchlist exited)",
        "watchlist_rows" not in topnames and "check_guard_face" in topnames,
        "defs=%s" % sorted(n for n in topnames if "watch" in n or "guard" in n))

    # T-9h monitor 徽标随滚零触面＝monitor 族零旧 plugin_id 字面
    mon = ""
    for mf in ("monitor.js", "monitor_ext.py", "ext.js", "monitor.html"):
        mp = os.path.join(ROOT, "monitor", mf)
        if os.path.isfile(mp):
            mon += open(mp, encoding="utf-8-sig").read()
    rec("T9h monitor badge carries sec.plugin_id (zero literal old pid)",
        "comfy-split-facade" not in mon and "sec.plugin_id" in mon, "")


def main():
    print("declaration_face guard (split of termdom rename guard TK-UNIGW-TERMDOM-20261215-1 blade-1, py=%s)" % sys.version.split()[0])
    t8_declaration_face()
    t9_blade2_term_face()
    fails = [r for r in RESULTS if not r[1]]
    print("\nRESULT: %d passed, %d failed" % (len(RESULTS) - len(fails),
                                              len(fails)))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
