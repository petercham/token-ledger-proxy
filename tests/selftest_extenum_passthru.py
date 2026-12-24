#!/usr/bin/env python3
r"""TK-OPS-EXTENUM-20261220-1 先验红随码钉册：产出物透传律（job.outputs 整包
透传·枚举腿整机退场）.

判据真源＝票 §二 载荷五写段＋§三 §F 测项（G-F1..F6 照 ADR-EXTENUM-产出物
透传律裁定-20261220 §四-3 机判钉设计＋§五 验收格）。律源面值＝作者裁
2026-12-20 18:17「产出什么就是什么，为什么要枚举」＋前帖「对于后端来说，
所有产出物无论什么类型都是同一套逻辑」。

被检面＝gateway/plugins/comfy_split/comfy_gateway.py 三族 outputs 面：
  ① 注册收集臂 `_ab_face`（枚举序七枚闭集＋单对象收窄腿＋abspath 合成键）
  ② V 段收腿（`.mp4` 单枚硬编＋`{"92":{"videos"}}` 重打包＋subfolder 反斜杠改写）
  ③ `_pick_output`／`_newest` 枚举腿本体。

先验红口径（收口随勘＝与回执 §〇/QA 判词对表）＝开工轮对未施工码直跑
32 格＝13 passed／18 failed，其中设计内先验红十七枚＝F1a/F1b/F1c（陌生扩展
名混排入面被收窄腿吞）＋F2a..F2f（四枚字面＋`_newest` 清算面＋"no video"
旧文案＝枚举族在场六枚）＋F4a/F4a2（V 段整包被重打包＋subfolder 反斜杠被
改写）＋F4b2（旧枚举行文案在场）＋F5a/F5b（出包面被收窄）＋F9a/F9b/F9c
（构造面具名键缺位）；另 1 枚＝夹具侧误断（F6b 出包键断言过严＝开工窗内
自纠为「三键 ⊆ 出包键集」＋补 F6c）＝红读数全册入
.scratch/TK-OPS-EXTENUM-20261220-1/；F1d/F1e/F3/F8 两窗恒绿＝既有整包形／
passthrough 族／桥面零触的净面直证。

格子：
  F1a flac 陌生扩展名混排（ACE 实产形）经 `_ab_face` → job.outputs 与 entry
      outputs 深恒等（现码收窄腿吞 flac＝先验红①）；
  F1b webm＋mp4 同 face 混排 → 深恒等（现码只留 mp4＝先验红②）；
  F1c 未知扩展名 qqq 多 node 多 face 混排 → 深恒等（先验红③）；
  F1d str 列表成员原形保真＝整包 verbatim＋合成键零在场（两窗恒绿＝
      现码 abspath 形走整包兜底路＝登记如实）；
  F1e 空面＝空面不 raise 不补闸（换源律沿册）；
  F2a..F2d 文本级四枚字面生产码面恰零命中＝ext 元组字面／`_pick_output` 名／
      `"92": {"videos"` 重打包字面／`"abspath"` 键字面（先验红④⑤⑥⑦）；
  F2e `_newest` 定义与调用零在场（零消费者清算退场直证＝先验红⑧）；
  F3 passthrough 族零回归＝run_passthrough 函数体 sha256 逐字恒等（开工轮
      现算值沿册）＋`h.get("outputs", {})` 整包腿在位（两窗恒绿）；
  F4a V 段「92 面在场」臂＝整包 verbatim 出门（含 subfolder 反斜杠宿主原值
      不被改写＋音频族坐标在场）＝先验红⑨；
  F4b V 段「92 面缺位」臂＝任务级具名 RuntimeError＋文案中性化（旧 "no video"
      枚举族措辞退场）＝先验红⑩；
  F5 出包面超集律＝history_entry() outputs 键面三层不变＋str 成员 JSON 合法
      序列化零障碍＋值集只增不减（同 entry 二读幂等）；
  F6 私有键零出现＝出包面 `abspath`／`"type": "cache"` 合成对象零在场；
  F8 射程边界零触＝`_ab_save_face` 函数体 sha256 恒等（type=="output" 点验
      桥面）＋9003 str 对拍腿源码在位＋cond 推定名 isfile 腿在位；
  F9 合法最小选择器＝链内选择输入只从网关构造面具名键取（H3_SAVE_VIDEO_NODE
      在位＝面值 "92"＝build_b keep 集构造事实同源 CACHE_NODE=9001 形制）＋
      V 段区段零 `.mp4` 字面。

G-F7（现网端到端＝flac 坐标回面＋/comfy/view 真 status 同帧互证）＝生产级
格候装载窗补直证（票 §三），本册不设格。

形制＝in-process 免真机免网络（沿 selftest_viewstat_passthru/_rl_install_stubs
先例＝GATEWAY_WORK/GATEWAY_PROFILE/COMFY_ROOT 全指系统 temp＝零仓内落盘）＝
夹具段构图腿 monkeypatch 具名化（build_t/build_dv/build_b 恒等返回＝本册射程
＝收腿语义非段构字节）＋_aux_pick/_submit/_wait 三臂桩。

exit≠0 即红。
"""
import copy
import hashlib
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
PKG = os.path.join(ROOT, "gateway", "plugins", "comfy_split")

for _pk in ("HTTP_PROXY", "HTTPS_PROXY", "ALL_PROXY",
            "http_proxy", "https_proxy", "all_proxy"):
    os.environ.pop(_pk, None)
os.environ["NO_PROXY"] = "127.0.0.1,localhost"

import tempfile  # noqa: E402

TMP = tempfile.mkdtemp(prefix="extenum_passthru_")
os.environ["COMFY_SPLIT_GUARD"] = "1"
os.environ["GATEWAY_WORK"] = TMP
os.environ["GATEWAY_PROFILE"] = os.path.join(TMP, "no_such_profile.json")
os.environ["COMFY_ROOT"] = TMP

sys.path.insert(0, PKG)
import comfy_gateway as cg  # noqa: E402  （import-safe＝main() 有闸）

RESULTS = []

SRC = open(os.path.join(PKG, "comfy_gateway.py"), encoding="utf-8-sig").read()
SRC_LINES = SRC.splitlines(True)

# 开工轮现算基线（.scratch/TK-OPS-EXTENUM-20261220-1/baseline-body-sha256.txt
# 同源＝两窗恒绿格＝passthrough 整包族／桥面点验腿零触反验）
# rev-WSEQUIV 随修（TK-OPS-WSEQUIV-20261220-1 载荷③＝本册 F3a 被检对象
# run_passthrough 补 _seg_register(fpid, job, "full")＋finally _seg_release
# 对称臂＝票面白纸点名写面（passthrough 桥面失明＝与直投不等价＝ADR §一-5
# 推论裁定）＝整包出包腿 h.get("outputs", {}) 逐字节零变＝F3b 恒绿直证＝
# 本票合法改码＝载荷后现值现算滚更＝e794ec52→0bc50665（一次改判一钉零二次
# 滚）；BASELINE_AB_SAVE_FACE 零触恒等＝桥面点验腿非 WSEQUIV 射程直证）
# rev-BRIDGECID 随修（TK-DEF-BRIDGECID-20261220-1 载荷①＝本册 F3a 被检对象
# run_passthrough 提交 cid 实参换 _submit_cid("A", A_URL) 构造＝票面白纸点名
# 写面（passthrough full 腿＝八提交点之一）＝整包出包腿 h.get("outputs", {})
# 逐字节零变＝F3b 恒绿直证＝本票合法改码＝载荷后现值现算滚更＝0bc50665→
# 11024315（一次改判一钉零二次滚）；BASELINE_AB_SAVE_FACE 零触恒等沿册）
# rev-HOST-NAME-TERMINOLOGY 随修（TK-MAINT-HOST-NAME-TERMINOLOGY-20261224-1
# ＝run_passthrough A_URL→D_URL／_submit_cid("A")→("D")／phase
# full@A→full@D＝本票合法改码＝载荷后现值现算滚更＝11024315→f3a6a7be
# （一次改判一钉零二次滚）；F3b 整包腿面值零变恒绿直证）
BASELINE_RUN_PASSTHROUGH = \
    "f3a6a7bebaf6933aad138c9ab6fccbbb0ae6bc9d838d36d0fb5cb1dd4fa85183"
BASELINE_AB_SAVE_FACE = \
    "c62ce39ebe86bf5ea85f78efc1bab7c1b22e34f5c54e2368bc89966151025f27"


def rec(name, ok, detail=""):
    RESULTS.append((name, bool(ok), detail))
    print(("PASS  " if ok else "FAIL  ") + name + ("" if ok else "  :: " + detail))


def _body(name, lines=None):
    lines = lines if lines is not None else SRC_LINES
    i = next(j for j, ln in enumerate(lines)
             if ln.startswith("def %s(" % name))
    j = i + 1
    while j < len(lines):
        l = lines[j]
        if l.strip() and not l.startswith((" ", "\t", "#")):
            break
        j += 1
    return "".join(lines[i:j])


def _deep_eq(a, b):
    return json.dumps(a, sort_keys=True) == json.dumps(b, sort_keys=True)


# ---------------------------------------------------------------------------
# F1 族＝注册收集臂 `_ab_face` 整包透传深恒等（F1a/F1b/F1c 先验红）
# ---------------------------------------------------------------------------
def f1_ab_face_whole_face():
    # F1a＝ACE 实产 flac（观察债行在册缺陷本体＝七枚闭集缺 .flac）
    face = {"95": {"audios": [{"filename": "ace_out.flac",
                               "subfolder": "audio", "type": "output"}]},
            "92": {"videos": [{"filename": "v_one.mp4",
                               "subfolder": "", "type": "output"}]}}
    job = cg.Job("f1a0000000000001", "split", {})
    job.ab_entry = {"outputs": copy.deepcopy(face)}
    cg._ab_face(job)
    rec("F1a flac 陌生扩展名混排入面 -> job.outputs 深恒等整包 (先验红①·收窄腿吞 flac)",
        _deep_eq(job.outputs, face), "got=%s" % json.dumps(job.outputs)[:220])

    # F1b＝同 face 内 webm＋mp4 并存（现码枚举首命中＝只留 mp4＝同 face 兄弟被吞）
    face_b = {"92": {"videos": [{"filename": "v_a.mp4", "subfolder": "",
                                 "type": "output"},
                                {"filename": "v_b.webm", "subfolder": "",
                                 "type": "output"}]}}
    job = cg.Job("f1b0000000000001", "split", {})
    job.ab_entry = {"outputs": copy.deepcopy(face_b)}
    cg._ab_face(job)
    rec("F1b webm+mp4 同 face 混排 -> 深恒等整包 (先验红②·同 face 兄弟坐标被吞)",
        _deep_eq(job.outputs, face_b), "got=%s" % json.dumps(job.outputs)[:220])

    # F1c＝未知扩展名 qqq＝多 node 多 face 混排形（G-F1 白纸形制）
    face_c = {"92": {"videos": [{"filename": "v.mp4", "subfolder": "",
                                 "type": "output"}]},
              "77": {"odd_face": [{"filename": "mystery.qqq",
                                   "subfolder": "sub\\dir", "type": "output"}]},
              "88": {"txt_face": [{"filename": "notes.txt",
                                   "subfolder": "", "type": "output"}]}}
    job = cg.Job("f1c0000000000001", "split", {})
    job.ab_entry = {"outputs": copy.deepcopy(face_c)}
    cg._ab_face(job)
    rec("F1c 未知 .qqq+多 node 多 face 混排 -> 深恒等整包 (先验红③)",
        _deep_eq(job.outputs, face_c), "got=%s" % json.dumps(job.outputs)[:260])

    # F1d＝str 列表成员原形保真（现码 abspath 归一形走整包兜底路＝两窗恒绿
    # ＝如实登记＝合成对象不外露面在改后由整包 verbatim 承继）
    face_d = {"9": {"ui": ["/fixture/abs/path/out.mp4",
                           "/fixture/abs/path/out.flac"]}}
    job = cg.Job("f1d0000000000001", "split", {})
    job.ab_entry = {"outputs": copy.deepcopy(face_d)}
    cg._ab_face(job)
    rec("F1d str 成员原形保真（整包 verbatim·两窗恒绿格如实登记）",
        _deep_eq(job.outputs, face_d) and "abspath" not in job.outputs,
        "got=%s" % json.dumps(job.outputs)[:200])

    # F1e＝空面＝空面（不 raise 不补闸不造第三态＝换源律沿册）
    for pid, ab in (("f1e0000000000001", None),
                    ("f1e0000000000002", {}),
                    ("f1e0000000000003", {"outputs": {}})):
        job = cg.Job(pid, "split", {})
        if ab is not None:
            job.ab_entry = ab
        try:
            cg._ab_face(job)
            ok = job.outputs == {}
            det = "outputs=%r" % (job.outputs,)
        except Exception as exc:                        # 空面 raise＝违律
            ok, det = False, "raised=%r" % (exc,)
        rec("F1e 空面＝空面不 raise（ab_entry=%r 态）" % (ab,), ok, det)


# ---------------------------------------------------------------------------
# F2 族＝枚举腿退场文本机判（先验红④⑤⑥⑦⑧）
# ---------------------------------------------------------------------------
def f2_enumeration_exit_text():
    hits = {
        "F2a ext 元组字面 (\".mp4\", \".png\", ...) 零命中":
            SRC.count('(".mp4", ".png", ".jpg", ".webp", ".gif", '
                      '".wav", ".mp3")'),
        "F2b _pick_output 名零命中（整机退场不留双形）":
            SRC.count("_pick_output"),
        "F2c \"92\": {\"videos\" 重打包字面零命中":
            SRC.count('"92": {"videos"'),
        "F2d \"abspath\" 键字面零命中（网关不合成宿主没报的对象）":
            SRC.count('"abspath"'),
    }
    for name, n in hits.items():
        rec(name, n == 0, "hits=%d" % n)
    defs = len(re.findall(r"def _newest\(", SRC))
    calls = len(re.findall(r"_newest\(", SRC))
    rec("F2e _newest 定义/调用零在场（零消费者清算退场）",
        defs == 0 and calls == 0, "defs=%d calls=%d" % (defs, calls))
    rec("F2f 旧枚举行文案退场（\"no video\" 族措辞零复引）",
        SRC.count("no video") == 0, "hits=%d" % SRC.count("no video"))


# ---------------------------------------------------------------------------
# F3 族＝passthrough 族零回归（两窗恒绿＝既有整包形为基线对拍）
# ---------------------------------------------------------------------------
def f3_passthrough_zero_regression():
    got = hashlib.sha256(_body("run_passthrough").encode("utf-8")).hexdigest()
    rec("F3a run_passthrough 函数体 sha256 逐字恒等（整包先例基线对拍）",
        got == BASELINE_RUN_PASSTHROUGH, "got=%s" % got[:16])
    rec("F3b passthrough 整包腿面值在位（h.get(\"outputs\", {})）",
        'job.outputs = h.get("outputs", {})' in SRC, "")


# ---------------------------------------------------------------------------
# F4 族＝V 段两臂夹具（完成语义保全＋整包 verbatim 出门）
# ---------------------------------------------------------------------------
def _h3_stubs(seen, v_face):
    """三段腿夹具＝段构腿具名恒等桩＋提交/回收三臂桩（本册射程＝V 收腿语义
    非段构字节＝沿 _rl_install_stubs 形制）。"""
    prev = {}
    names = ("_aux_pick", "_submit", "_wait", "_free",
             "_weight_admission_or_reject", "_ram_admission_or_reject",
             "_weight_gauge_register", "_gauge_pre",
             "build_t", "build_dv", "build_b", "resolve_split_anchors",
             "resolve_cut_sampler", "vae_backfill_closure", "_t_member_ids")
    for name in names:
        prev[name] = getattr(cg, name)
    # rev-BRIDGECID 随修＝_URLS 夹具行一枚（D→D_URL 对位）＝DiT 腿 lane
    # 缺位形制＝本册调用逐字零改（_run_h3_three_leg(job, None)＝(lane or
    # {}) 现腿）＝提交 cid 构造走票 §裁定一 具名兜底腿＝_URLS 反查
    # url→name 命中＝D 宿主身份由夹具档案面给定＝非猜测（缺位不猜语义沿
    # 册＝反查面在场＝G-B3b 同款路径）＝收口随 prev 复原
    # rev-HOST-NAME-TERMINOLOGY 随修（TK-MAINT-HOST-NAME-TERMINOLOGY-
    # 20261224-1＝夹具行随段别名面 A→D / A_URL→D_URL 滚更）
    prev["_URLS"] = cg._URLS
    cg._URLS = {"D": cg.D_URL}

    def _aux_pick(seg, preferred=None):
        return {"url": "http://127.0.0.1:9", "name": "ee-fixture"}

    # rev-BRIDGECID 随修（TK-DEF-BRIDGECID-20261220-1 载荷①＝旧段 cid 形制
    # facade-<tag>-<lane> 整机退场＝三腿 cid 现同值＝夹具 seg 推导腿随滚＝
    # 改按提交序构造事实分类（H3 三段腿固定序 T→D→V）＝零 cid 字面耦合＝
    # 判定语义零变＝沿随修口径）
    seq = iter(("T", "D", "V"))

    def _submit(base, graph, cid, front=False):
        pid = "ee-fake-%s" % next(seq)
        seen["graphs"][pid[-1]] = graph
        return pid

    def _wait(base, pid, timeout=3600):
        seg = pid[-1]
        face = v_face if seg == "V" else {}
        return {"prompt_id": pid, "status": {"status_str": "success"},
                "outputs": face}

    def _free(base):
        return None

    def _noop(*a, **k):
        return None

    def _ident(g, *a, **k):
        return copy.deepcopy(g)

    cg._aux_pick, cg._submit, cg._wait, cg._free = (_aux_pick, _submit,
                                                    _wait, _free)
    for name in ("_weight_admission_or_reject", "_ram_admission_or_reject",
                 "_weight_gauge_register", "_gauge_pre"):
        setattr(cg, name, _noop)
    cg.build_t = cg.build_dv = cg.build_b = _ident
    cg.resolve_split_anchors = lambda g: {"producer": "1"}
    cg.resolve_cut_sampler = lambda g: "7"
    cg.vae_backfill_closure = lambda g, ids: set()
    cg._t_member_ids = lambda g, p: set()
    return prev


def _h3_restore(prev):
    for name, v in prev.items():
        setattr(cg, name, v)


def _h3_graph():
    return {"1": {"class_type": "CLIPTextEncode", "inputs": {"text": "x"}},
            "7": {"class_type": "KSampler", "inputs": {}},
            "92": {"class_type": "SaveVideo", "inputs": {"samples": ["7", 0]}},
            "950": {"class_type": "SaveAudio", "inputs": {}}}


def _h3_prepare_cond(pid):
    """cond 推定名桥面夹具＝§三 d 推定名落盘件在位（isfile 点验过＝零触面
    自身沿册＝夹具面镜像原生落盘律）。"""
    tag = pid[:12]
    d = os.path.join(cg.COMFY_OUT, "conditioning")
    os.makedirs(d, exist_ok=True)
    os.makedirs(cg.EMBEDS, exist_ok=True)
    with open(os.path.join(d, "facade_" + tag + "_00001_.safetensors"),
              "wb") as f:
        f.write(b"cond-fixture")


def f4_v_leg_two_arms():
    # F4a＝92 面在场臂＝整包 verbatim（重打包／subfolder 分隔符改写／音频吞并
    # 三面退场直证）
    face = {"92": {"videos": [{"filename": "h3_out.mp4",
                               "subfolder": "season\\2026", "type": "output"}]},
            "950": {"audios": [{"filename": "h3_a.flac",
                                "subfolder": "", "type": "output"}]}}
    seen = {"graphs": {}}
    prev = _h3_stubs(seen, face)
    pid = "f4a0000000000001"
    _h3_prepare_cond(pid)
    try:
        job = cg.Job(pid, "split", _h3_graph())
        err = None
        try:
            cg._run_h3_three_leg(job, None)
        except Exception as exc:
            err = exc
        rec("F4a V 段 92 面在场 -> job.outputs 整包 verbatim 深恒等 (先验红⑨)",
            err is None and _deep_eq(job.outputs, face),
            "err=%r got=%s" % (err, json.dumps(job.outputs,
                                               ensure_ascii=False)[:260]))
        rec("F4a2 subfolder 宿主原值不被改写（反斜杠 verbatim·改写腿退场）",
            err is None
            and (((job.outputs.get("92") or {}).get("videos") or [{}])[0]
                 .get("subfolder") == "season\\2026"),
            "got=%s" % json.dumps(job.outputs, ensure_ascii=False)[:260])
    finally:
        _h3_restore(prev)

    # F4b＝92 面缺位臂＝任务级具名错＋文案中性化（禁 "no video" 枚举族复引）
    face2 = {"950": {"audios": [{"filename": "only_audio.flac",
                                 "subfolder": "", "type": "output"}]}}
    seen = {"graphs": {}}
    prev = _h3_stubs(seen, face2)
    pid = "f4b0000000000001"
    _h3_prepare_cond(pid)
    try:
        job = cg.Job(pid, "split", _h3_graph())
        msg = None
        try:
            cg._run_h3_three_leg(job, None)
        except RuntimeError as exc:
            msg = str(exc)
        rec("F4b V 段 92 面缺位 -> 任务级具名 RuntimeError（换源直取·禁回落扫盘）",
            msg is not None, "msg=%r" % (msg,))
        rec("F4b2 文案中性化＝构造锚点对位＋旧枚举族措辞退场 (先验红⑩)",
            msg is not None and "92" in msg and "video" not in msg.lower(),
            "msg=%r" % (msg,))
    finally:
        _h3_restore(prev)


# ---------------------------------------------------------------------------
# F5/F6 族＝超集律出包面＋私有键零出现
# ---------------------------------------------------------------------------
def f5_f6_history_face():
    face = {"92": {"videos": [{"filename": "v.mp4", "subfolder": "",
                               "type": "output"},
                              "str-member-verbatim"]},
            "95": {"audios": [{"filename": "a.flac", "subfolder": "",
                               "type": "output"}]}}
    job = cg.Job("f500000000000001", "split", {})
    job.ab_entry = {"outputs": copy.deepcopy(face)}
    cg._ab_face(job)
    job.state = "done"
    entry = job.history_entry()
    rec("F5a 出包面 outputs 深恒等整包（键面三层 entry->node_id->face_key->obj 不变）",
        _deep_eq(entry["outputs"], face), "got=%s" % json.dumps(
            entry["outputs"], ensure_ascii=False)[:260])
    rec("F5b 值集只增不减超集律＝被吞坐标回面（flac＋str 成员 JSON 合法在场）",
        "a.flac" in json.dumps(entry["outputs"])
        and "str-member-verbatim" in json.dumps(entry["outputs"]),
        "got=%s" % json.dumps(entry["outputs"], ensure_ascii=False)[:260])
    rec("F5c 出包 JSON 序列化零障碍（整包透传形制自证）",
        isinstance(json.loads(json.dumps(entry["outputs"])), dict), "")
    blob = json.dumps(entry, ensure_ascii=False)
    rec("F6 出包面私有合成键零出现（abspath／\"type\": \"cache\"）",
        "abspath" not in blob and '"type": "cache"' not in blob
        and '"type":"cache"' not in blob, "blob=%s" % blob[:260])
    rec("F6b 出包既有三键面零变（prompt/outputs/status 在场＝done 态 close 一键沿 VISQUERY 超集律在册）",
        {"prompt", "outputs", "status"} <= set(entry.keys()),
        "keys=%s" % sorted(entry.keys()))
    job_q = cg.Job("f500000000000002", "split", {})
    rec("F6c 未 close 态出包恰三键（close 缺位不猜＝键面三层不变直证）",
        set(job_q.history_entry().keys()) == {"prompt", "outputs", "status"},
        "keys=%s" % sorted(job_q.history_entry().keys()))


# ---------------------------------------------------------------------------
# F8/F9 族＝射程边界零触＋合法最小选择器
# ---------------------------------------------------------------------------
def f8_boundary_zero_touch():
    got = hashlib.sha256(_body("_ab_save_face").encode("utf-8")).hexdigest()
    rec("F8a _ab_save_face 函数体 sha256 恒等（type==\"output\" 桥面点验零触）",
        got == BASELINE_AB_SAVE_FACE, "got=%s" % got[:16])
    rec("F8b T 段 9003 str 对拍腿源码在位（桥面读宿主原生字段＝合法在场）",
        'cp = th["outputs"]["9003"]["cache_path"]' in SRC
        and 'isinstance(cp[0], str)' in SRC, "")
    rec("F8c cond 推定名 isfile 点验腿在位（确定性来源校验非扫盘）",
        'if not os.path.isfile(cond_file):' in SRC
        and 'facade_" + tag + "_00001_.safetensors"' in SRC, "")
    scans = [tok for tok in ("os.walk", "os.listdir", "glob.glob", "fnmatch")
             if tok in _body("_run_h3_three_leg")]
    rec("F8d _run_h3_three_leg 零扫盘族（换源律沿册＝禁回落扫盘）",
        not scans, "hits=%s" % scans)


def f9_construction_face_selector():
    node = getattr(cg, "H3_SAVE_VIDEO_NODE", None)
    rec("F9a 链内选择输入只从网关构造面具名键取（H3_SAVE_VIDEO_NODE=\"92\"）",
        node == "92", "got=%r" % (node,))
    i0 = SRC.index('aux = _aux_pick("V", preferred=aux)')
    i1 = SRC.index("def run_passthrough(")
    leg = SRC[i0:i1]
    rec("F9b V 收腿区段零宿主类型面值字面（\".mp4\" 单枚硬编退场）",
        '".mp4"' not in leg and '"videos"' not in leg, "hits=%r" % (
            [t for t in ('".mp4"', '"videos"') if t in leg],))
    rec("F9c V 收腿构造锚点直取在位（锚点缺位＝任务级具名错）",
        "H3_SAVE_VIDEO_NODE" in leg, "leg=%r" % leg[-260:])


def main():
    print("extenum passthru guard (TK-OPS-EXTENUM-20261220-1, py=%s)"
          % sys.version.split()[0])
    f1_ab_face_whole_face()
    f2_enumeration_exit_text()
    f3_passthrough_zero_regression()
    f4_v_leg_two_arms()
    f5_f6_history_face()
    f8_boundary_zero_touch()
    f9_construction_face_selector()
    fails = [r for r in RESULTS if not r[1]]
    print("\nRESULT: %d passed, %d failed" % (len(RESULTS) - len(fails),
                                              len(fails)))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
