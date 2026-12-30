# -*- coding: utf-8 -*-
"""split_rules.py — 运行面拆分规则自洽件（TK-F-20261126-3 S2·新建）.

依据＝STRUCTURE.md 结构纪律 §一「运行面代码实体在仓根 gateway/，不依赖技能包」
——编译面件（skills/split-strategy/scripts/derive_probe.py / split_cache.py）
本体零改动（技能票射程），本件是其在运行面的自含子集：结构签名（与编译面
split_cache.structure_signature 同算法·参数值零入签名）＋配方缓存读写（JSON
形制与 RECIPE_VERSION=1 同源互操作·.work/split_recipes/ 单一落点）＋通用判定
＋规则推导＋A/B apply 回放（derive_probe 在册语义运行面子集自含）。

红线三条（票面 §三 S2）：结构签名零含参数值；配方文件零入对外报文；
.work 单一落点零第二变体（env.work_dir() 统一解析）。

FR-01 三段式链（federation §五 在册链·本件承载运行面腿）：
  ①结构签名命中配方缓存 → 已登记拆法回放（零推导常态路径）；
  ②未命中 → 结构判定＋规则推导（切点＝执行采样器输出·EXEC_SAMPLERS 同族口径；
     桥家族查找＝已登记缓存类对 av/img；家族不可表达＝规则不可表达）；
  ③推导产出配方 → 零悬空静态校验门（split_graphs.validate 语义镜像）→
     固化入 .work/split_recipes/；
  ④任何环节 miss／校验不过 → None（调用方＝提交态 passthrough 中性兜底腿：
     识别失败不升级错误、不申报「不认识」、不向消费方索取补充信息——
     会签件 §一 兜底条款逐字）。

D-2 两态分离（rev2 定形）：classify()＝判定态（提交时刻 h_prompt 消费·
结构命中＝执行采样器在场＋切点推导可达 ⇒ kind="split"）；resolve_recipe()
＝提交态（执行面·任何 miss＝整图 passthrough 兜底·kind 标签不撤销）。

识别面边界约束四条（会签件 §一 逐字入落笔注释面）：
①不解析节点类名/参数取值的业务语义、不据图内容推断或申报模型需求；
②不管理模型位置/型号/权重与依赖（模型环境归实例侧自有事项·沿 13:0x）；
③不向任何输入对象索取依赖清单/就绪度/合同面（沿 13:09）；
④识别读到的内容零上报——切点/配方只落网关内部路由账，禁入一切对外报文
（沿 11:4x 措辞律）。
缺依赖报错维持原生式红＝实例侧环境自有事项，识别面零新增依赖校验/就绪度
询问/申报面。
"""
import copy
import hashlib
import importlib
import json
import os
import re

import env
import media_profile  # TK-FEAT-MEDIAPROFILE-20261224-1：介质剖面登记表（纯静态判定面）

RECIPE_VERSION = 2   # TK-UNIGW-TSPLIT-20261216-1：配方增 cond 侧桥面＝换代
                     # （旧 v1 配方查版本不命中＝作废重推，零迁移零清理面）

# H3 签名快速通道别名（facade L156 SPLIT_MARKERS 退位承接·不再是闸）：
# 已登记拆法的 H3 模板锚字面·仅参与「H3 旧账三段腿」分派查找，
# 出界图一律走上面的通用链。
H3_MARKER_ANCHORS = ("125", "136", "138", "92")

# 过盘桥家族（在册两枚·derive_probe CACHE_CLASSES 同源·载荷型声明换代
# TK-F-20261126-4 §一.1）：每家族声明 save 输入载荷型字面——
# img＝核心 Save/LoadLatent（原生 SaveLatent 吃 LATENT·nodes.py 现读）；
# av＝Spark H3 专属定制节点（H3 专属缓存载荷·实例侧定制类型字面·
# 「av＝Spark H3 专属定制节点」自注自此参与选型否决＝补 -5 归因 2
# 「注释只声明不否决」缺口）。
# 音频专用桥补齐＝实例侧自有事项（13:09 先例）；注释勘正（票 §一.5）＝
# 原「本家族表不因此新增字段」语义换代为「字段闭集＝save/load/save_payload
# 三键固定，家族行按注册增补」——未来实例侧注册 LATENT 兼容的 AV 形桥＝
# 家族表增行＋载荷型声明，闸自动放行（扩展位登记·零新增候裁）。
CACHE_CLASSES = {
    "av": {"save": "SaveMiniMaxH3AVLatentCache",
           "load": "LoadMiniMaxH3AVLatentCache",
           "save_payload": "MINIMAX_H3_AV_LATENT"},
    "img": {"save": "SaveLatent", "load": "LoadLatent",
            "save_payload": "LATENT"},
}

# 切点载荷型＝单流缺省值（TK-D-20261201-5 §二 语义换代注记）：原「通用链
# 切点恒＝LATENT」改「缺省＝LATENT，双流由 detect_cut_payload 推导」——
# 通用链切点恒＝执行采样器（is_sampler 自注在册）不变；推导值只入配方内部
# 面，零上报（红线：识别读到的内容零上报沿册·边界约束④）。
CUT_PAYLOAD = "LATENT"
AV_CUT_PAYLOAD = "MINIMAX_H3_AV_LATENT"   # 双流推导值＝与 av 家族声明同名对拍

# 在册双流 latent 面值闭集三表（TK-D-20261201-5 票 §二＋AMEND 修订注①
# 三信号面·探测器真源）：类面值匹配沿 find_by_class/H3_MARKER_ANCHORS
# 先例，零读参数值（边界约束①不破）。
# ①上游源侧：采样器 latent_image 入边上游类∈此表＝双流产出器在场；
# ②采样器侧：采样器类∈此表＝类即宣告双流产出；
# ③切点下游消费者侧（AMEND 注①新增）：切点 slot0 直接输出消费者类∈此表。
# 消费者侧不收 VAEDecodeAudio（票修订注①域裁＝现册音频三枚负控采样器
# slot0 消费者＝VAEDecodeAudio、现桥 img——收之＝纯音频链误进 H3 专属
# av 桥＝违零位移律；守卫 g) 钉死该裁）。
NESTED_AV_LATENT_SOURCES = frozenset({
    "MiniMaxH3UnifiedToVideo", "MiniMaxH3ImageToVideo",
    "MiniMaxH3ReferenceToVideo", "EmptyMiniMaxH3LatentAV",
    "LoadMiniMaxH3AVLatentCache", "LTXVConcatAVLatent",
})
NESTED_AV_SAMPLER_CLASSES = frozenset({"SelfLiftH3Sampler"})
NESTED_AV_CUT_CONSUMERS = frozenset({"LTXVSeparateAVLatent"})

EXEC_SAMPLERS = {"KSampler", "KSamplerAdvanced", "SamplerCustom",
                 "SamplerCustomAdvanced", "SamplerDPM", "RARS", "DDIM"}

# conditioning 侧桥（TK-UNIGW-TSPLIT-20261216-1·三段腿通用化）：不是切点桥
# （find_bridge 按 cut_payload 对拍永不会选中它——CONDITIONING≠LATENT），
# 是 A 段内 TE 子树的外拆桥。save/load 类面值＝核心在册节点
# （nodes_cond.py·三实例 object_info 活体点验过）；推定名律沿 h3 旧账三段腿
# （SaveConditioning filename_prefix conditioning/facade_<tag>[_neg] →
# output/conditioning/facade_<tag>[_neg]_00001_.safetensors → 搬
# models/embeddings/facade_<tag>[_neg].safetensors → ConditioningLoader
# conditioning_name 按名回填·禁扫盘）。
COND_BRIDGE = {"save": "SaveConditioning", "load": "ConditioningLoader",
               "save_input": "conditioning", "save_path_input": "filename_prefix",
               "load_input": "conditioning_name"}
COND_INPUT_KEYS = ("positive", "negative")   # 采样器 cond 入边键面值（原生律）

# conditioning 不可存盘选项族（TK-DEF-CONDENSEG-20261218-1 裁定一·第四族判据
# 常量册①）：类名 →（不可存选项名，widget 闸门键）——producer 类在该闸门真值
# 位时给 conditioning 挂上「四可存形态闭集全不入」的选项，SaveConditioning 必
# ValueError（可存闭集真源＝ComfyUI 核心 comfy_extras/nodes_cond.py 现读，只作
# 判据参照＝语义复刻非回填＝核心与上游插件仓零写·票 §④ 同源引用纪律）。
# 在册族＝ACE1.5：TextEncodeAceStepAudio1.5 在 generate_audio_codes 真值位产出
# audio_codes＝list-of-list[int]（comfy/text_encoders/ace15.py 直证）＝四闭集全
# 不入。白名单语义（保守面）＝表外类推定干净＝上游新增不可存盘选项节点＝同型红
# 再现时另票（票 §④ 残留风险如实登记·T12d 自钉）＝只紧不松。
UNSAVABLE_OPTION_PRODUCERS = {
    "TextEncodeAceStepAudio1.5": ("audio_codes", "generate_audio_codes"),
}
# 常量册②＝核心 nodes.py ConditioningZeroOut 清选项语义镜像（现读锚 :274-282）：
# 扫描沿入边上溯到此即截断不再上溯＝该臂 conditioning 干净（干净路径两型之一，
# 另一型＝producer 闸门 widget False＝T12c/T12b 各钉）。
COND_WASH_BARRIER_CLASSES = frozenset({"ConditioningZeroOut"})

# AR_TE_CLASSES（TK-FEAT-TE-SM-ADAPT-20261225-1 v3 §二-1）：AR 自回归采样型
# TE 类闭集——closure 内任一节点 class_type ∈ 本集 ⇒ 配方 ar_te=True ⇒ T 段
# 产物跨宿主轨迹分叉（离散抽样·非确定性前向），DiT 消费入口须按 te_sm 声明
# 与 D 宿主 sm 全等比对、不等适配重跑（设计 v3 §〇/§二）。白名单语义
# （表外类推定干净＝上游新增采样节点同型再现时另票扩集）＝与
# UNSAVABLE_OPTION_PRODUCERS / COND_WASH_BARRIER_CLASSES 同族闭集形制。
AR_TE_CLASSES = frozenset({
    "MiniMaxMusic3TextEncode", "TextEncodeAceStepAudio1.5",
    "YuE2GenerateABC", "YuE2GenerateMusic",
    "TextGenerateV2", "TextGenerate",
})

# ===========================================================================
# 跨会话输入 hash 缓存命中机制 · 载体一（ComfyUI cond 桥）指纹腿
# （TK-FEAT-CONDCACHE-20261218-1 裁定一＋rev-1 裁定二两层结构＋S-4 钉态乙）
# ---------------------------------------------------------------------------
# 内核面语义（后端无关·规格真源＝data-defs/cond-cache-kernel-spec.md Part A）：
#   指纹＝输入面内容摘要＝三要素（被输入面引用的文件类对象字节摘要＋生成图文本
#   面值＋编码段（TE）权重/参数面值）＋结构半面自证；纯函数、逐行 sorted＝
#   确定性；任一输入面不确定 → None＝该发不可缓存（只紧不松律）。
#   canonical 行制与 sha256(全行)[:24] 截断口径＝内核定义（§2.2）。
# ComfyUI 适配层语义（载体实例面＝Part B §9）：
#   生成图描述＝原图 g、编码段子图描述＝cond_split_info 产出（refs/closure）、
#   素材引用节点类名白名单与路径解析（绝对原样／相对 join env.comfy_input() 根）
#   ＝适配层名册（该常量规格归属＝规格件 §9.2，物理落位随件＝随件律）。
# 口径独立律（§2.3）＝本指纹与 structure_signature **互不复用互不替代**：
#   配方签名＝参数值零入（红线沿册），指纹＝面值全入＋素材字节摘要；两口径
#   独立演出＝G-K1 F-h 自钉。fp 不入配方＝cond 面 recipe 零新增字段。
# ===========================================================================

# 适配层名册·文件类对象识别＋具名文件名键指针（内核要素①在该载体的落地·
# 规格件 §9.2·语义 rev-REFPARSE 扩注＝TK-OPS-REFPARSE-CONDCACHE-1 J-1 乙案）：
# 类名 → 具名文件名键名（类别面值恰＝该类的文件名键名＝双载「类别归因＋键名
# 点名」＝素材摘要腿只点该具名键入摘要；upload 等非具名键按普通 V 行不入摘要）。
CONDCACHE_FILE_REF_CLASSES = {"LoadImage": "image", "LoadAudio": "audio",
                              "LoadImageMask": "image"}
# 防漂移腿·素材扩展名面值闭集（适配层名册 §9.2）：白名单外未知类节点的面值
# 字符串以此族结尾＝未知类引外部文件＝不可摘要＝fp None（只紧不松）。
CONDCACHE_MEDIA_SUFFIXES = (".png", ".jpg", ".jpeg", ".webp", ".gif",
                            ".mp3", ".wav", ".flac")
# 适配层名册·具名文本键册（TK-MAINT-CONDCACHE-EMPTYTEXT-20261222-1＝closure
# 内提示词缺位族拒缓存判据键面值闭集）：首刀两枚＝MUSIC3 域现读实证键
# （caption/lyrics＝裁决件 §〇-8 e0d8 毒条目离线重算直证键名面值）。
# 不触 CONDCACHE_FILE_REF_CLASSES 素材名册＝文本键与素材键两族分立；
# 开集注释＝后续域扩键随票（键名册首刀两枚·扩键须另票另租另册）。
CONDCACHE_TEXT_KEYS = {"caption", "lyrics"}


def _condcache_file_digest(path):
    """适配层·素材字节摘要腿（内核要素①在该载体落地·规格件 §9.2）：
    逐文件 sha256(字节全量)＋字节数；缺位/不可读 → None＝该发不可缓存。
    单文件具名点读＝零目录列举零通配符（禁扫盘三族沿册）。"""
    try:
        h = hashlib.sha256()
        total = 0
        with open(path, "rb") as f:
            while True:
                chunk = f.read(1 << 20)
                if not chunk:
                    break
                total += len(chunk)
                h.update(chunk)
        return h.hexdigest(), total
    except OSError:
        return None


def cond_fingerprint(g, cond):
    """TE 输入面内容指纹（内核面＝具名纯函数·零 mutation·确定性重跑同值；
    适配层名＝载体一实例名 cond_fingerprint＝S-4 钉死三腿名之一）。

    入＝生成图描述（原图 g）＋编码段子图描述（cond_split_info 产出形制：
    sampler/refs/closure/carve）；出＝指纹串 或 None（＝该发不可缓存）。
    canonical 行三族（内核 §2.2·实例形制规格件 §9.3）：
      面值行  "V|nid|key|<json.dumps(v, ensure_ascii=False, sort_keys=True)>"
              ＝closure 内逐节点逐键**非连线入参面值**全入（要素② prompt 文本
                ＋要素③ TE 权重/参数面值＝clip_name/ckpt_name/lora 枚名/权重值
                /bpm/duration/widget 闸门等＝seed 等任何 widget 变即 miss）；
      素材摘要行 "F|<原面值>|<sha256全量hex>|<字节数>"（要素①＝适配层名册类
              白名单解析：绝对路径原样／相对 join env.comfy_input() 根；
              缺位/不可读 → None）；
      结构半面行 "S|nid|class_type|<edges>"（structure_signature 同算法**限
              closure 内**＝「TE 计算图同构」自证；与配方级签名口径独立）。
    指纹值＝sha256("\\n".join(sorted(全部行))).hexdigest()[:24]（96-bit 截断＝
    容量 ≤64 条目规模下碰撞概率面登记不追）。
    None 出口清单（只紧不松＝缺位不猜律六型·rev-CONDCACHE-EMPTYTEXT 扩第六型）：
      ① cond 缺位/无 closure 键（cond=None 族＝cond 不可存判定族＝天然面外）；
      ② 素材引用节点面值非字符串/不可解析；③ 素材文件缺位或不可读；
      ④ 白名单外未知类节点面值以素材扩展名结尾（防漂移腿）；
      ⑤ 素材摘要腿 IO 异常；
      ⑥ closure 内具名文本键（CONDCACHE_TEXT_KEYS）值为空串/纯空白＝提示词
         缺位族＝该发不可缓存（只紧不松）。
    返回值只入网关内部寻址面（边界约束④零上报）；本函数零触配方面＝
    cond_split_info/apply_cond_t/apply_cond_d/derive/resolve_recipe 本体零改。"""
    if not isinstance(cond, dict):
        return None                             # ① cond=None 族＝不适用
    closure = cond.get("closure")
    if not closure:
        return None                             # ① 闭包缺位＝不适用
    seen = set(map(str, closure))
    lines = []
    for nid in sorted(seen, key=lambda x: (len(x), x)):
        node = g.get(str(nid)) or {}
        ct = node.get("class_type", "")
        ins = node.get("inputs") or {}
        # 结构半面行（S 族）＝同算法限 closure 内（edges 只记连线入参）
        edges = []
        for k, v in sorted(ins.items()):
            if isinstance(v, list) and len(v) >= 2:
                edges.append("%s<-%s:%s" % (k, v[0], v[1]))
        lines.append("S|%s|%s|%s" % (nid, ct, ",".join(edges)))
        # 面值行（V 族）＋素材摘要行（F 族）＝具名文件名键点名读取（rev-REFPARSE
        # 改判＝J-1 乙案·名册面值恰＝键名指针＝upload 等非具名键按普通 V 行不入
        # 摘要＝O-2 假阴闭合；载体二 REFLATENT_FILE_KEY_FACES 点名形制同族）
        keyface = CONDCACHE_FILE_REF_CLASSES.get(ct)
        for k, v in sorted(ins.items()):
            if isinstance(v, list) and len(v) >= 2:
                continue                        # 连线入参不入面值行（S 族承载）
            blob = json.dumps(v, ensure_ascii=False, sort_keys=True)
            lines.append("V|%s|%s|%s" % (nid, k, blob))
            if k in CONDCACHE_TEXT_KEYS and isinstance(v, str) and not v.strip():
                return None                     # ⑥ 具名文本键空串/纯空白
            if keyface is not None and k == keyface:
                if not isinstance(v, str):
                    return None                 # ② 素材引用节点具名键面值非字符串
                path = v if os.path.isabs(v) \
                    else os.path.join(env.comfy_input(), v)
                dig = _condcache_file_digest(path)
                if dig is None:
                    return None                 # ③ 素材缺位/不可读（⑤ IO 异常同臂）
                lines.append("F|%s|%s|%d" % (v, dig[0], dig[1]))
            elif (keyface is None and isinstance(v, str)
                    and v.lower().endswith(CONDCACHE_MEDIA_SUFFIXES)):
                return None                     # ④ 未知类引文件＝不可摘要
    return hashlib.sha256("\n".join(sorted(lines)).encode(
        "utf-8")).hexdigest()[:24]


# ===========================================================================
# 介质剖面 / shape 一致性判据（TK-FEAT-MEDIAPROFILE-20261224-1 R2–R4·设计件
# .collab/architect/设计-介质剖面-20261224.md §五）：剖面登记面在
# media_profile.py（静态表·纯判定）；本节为图消费侧判定纯函数——
#   ShapeHardFail  具名硬失败异常（code 闭集四枚·§5.2 形制定谳）：derive
#     侧 raise、resolve_recipe 不捕获（(None, reason)→passthrough 折叠路径
#     对本类失效）、冒泡至网关入口 run_split→worker 既有 except Exception
#     →job.state="error" 硬失败出口（不走 run_passthrough / run_generic_ab）。
#   shape_cross_leg  跨腿边判定（shape_params ∪ {batch_size} 遍历·源 ∈
#     cond 闭包＝跨腿边）；cond=None 退化 closure 空集不判跨腿，源不可定位
#     →hard_fail；表外类连线键源在 cond 闭包 →hard_fail 触发。
#   wiring_defect    接线缺陷判据 C1–C4（识别 only·只入 _diag·不改图）。
# 炸穿律边界（设计件 §5.2）：仅针对 shape 数据管线异常，不触既有
# run_generic_ab / run_passthrough 执行腿兜底面（T 宿主缺位 / 桥件缺失等）。
# ===========================================================================

class ShapeHardFail(Exception):
    """shape 数据管线不可表达 → 硬失败（设计件 §5.2 形制定谳·异常形制）。

    携带 code（闭集四枚：shape_unreachable / shape_scalar_read_miss /
    shape_scalar_return_unavailable / shape_table_outside_cross_leg）与
    edges（不可表达边清单·derive 侧落 _diag 的归因面）。derive raise 后
    resolve_recipe 零捕获——冒泡至网关入口 run_split→worker 既有
    except Exception→job.state="error"（任务级拒绝、零提交、不 passthrough、
    不 run_generic_ab）。"""
    def __init__(self, code, edges=None, message=None):
        self.code = code
        self.edges = list(edges or [])
        super().__init__(message or "shape hard fail: %s" % code)


def shape_cross_leg(g, sampler, cond):
    """跨腿边判定（设计件 §5.1·具名纯函数·零 mutation·零读参数值）。

    采样器 latent_image 上游类 ∈ 剖面表（medium 非 None）时，遍历其
    shape_params ∪ {batch_size} 入参：连线且源 ∈ cond 闭包 → 跨腿边
    {"node", "input", "src", "src_index"}；源 ∉ 闭包或字面量 → 同腿。
    返回 (medium, cross_leg_edges, same_leg)：
      medium            剖面 medium 或 None（表外类 / 上游缺位 / 无连线）
      cross_leg_edges   跨腿边全集（配方 shape.edges 形制）
      same_leg          bool：无跨腿边（自产自洽 / 字面量 / 源 ∉ 闭包 /
                        cond=None 退化）——处置 same_leg
    cond=None（P7）：不判跨腿——退化 closure 空集，shape 随 D 图原样保留、
    两腿现状零扰动；若 cond=None 且 shape 连线源无法定位在任何可执行节点
    （源 id 不在图内）→ raise ShapeHardFail(code="shape_unreachable")。
    采样器 latent_image 源类表外（medium None）且其入参含连线键且源 ∈
    cond 闭包 → raise ShapeHardFail(code="shape_table_outside_cross_leg")
    （§6.3 例外）；源 ∉ 闭包或无连线 → 不标记（正当不判定）。
    latent_image 缺失 / 非连线 / 源节点缺位 → (None, [], True)（无 shape
    语义可判·现状零扰动）；自产自洽类（self_contained）→ medium 返登记值、
    无跨腿边（shape 与 cond 同节点自洽·不进跨腿判定）。"""
    node = g.get(str(sampler)) or {}
    li = (node.get("inputs") or {}).get("latent_image")
    if not (isinstance(li, list) and len(li) >= 2):
        return None, [], True
    src_id = str(li[0])
    src_node = g.get(src_id) or {}
    ct = src_node.get("class_type", "")
    entry = media_profile.profile_entry(ct)
    closure = set(map(str, (cond or {}).get("closure") or [])) \
        if isinstance(cond, dict) else set()
    ins = src_node.get("inputs") or {}
    medium = media_profile.profile_for_class(ct) if entry else None
    if entry is None or not medium:
        # 表外类（未登记 / medium=None 的登记类共走本臂）：入参含连线键且
        # 源 ∈ cond 闭包 → hard_fail 触发（§6.3 例外·无法证明无跨腿依赖时
        # 炸穿）；源 ∉ 闭包或无连线 → 不标记（正当不判定）
        bad = []
        for k, v in sorted(ins.items()):
            if isinstance(v, list) and len(v) >= 2 and str(v[0]) in closure:
                bad.append({"node": src_id, "input": k, "src": str(v[0]),
                            "src_index": v[1]})
        if bad:
            raise ShapeHardFail("shape_table_outside_cross_leg", edges=bad)
        return None, [], True
    if entry.get("self_contained"):
        # 自产自洽（H3 三类 av / LTXVImgToVideo video）：shape 入参与 cond
        # 同节点——无跨腿边可判（处置 0·same_leg），源不可定位不适用（源
        # 即供给节点本身在场）
        return medium, [], True
    if not medium:
        return None, [], True
    cross, same = [], True
    for k in list(entry.get("shape_params") or []) + [media_profile.BATCH_KEY]:
        v = ins.get(k)
        if not (isinstance(v, list) and len(v) >= 2):
            continue                        # 字面量 / 缺位 → 同腿
        if str(v[0]) not in g:
            # 连线源不可定位在任何可执行节点（cond=None 亦不掩盖·P7 边界）
            raise ShapeHardFail("shape_unreachable",
                                edges=[{"node": src_id, "input": k,
                                        "src": str(v[0]), "src_index": v[1]}])
        if str(v[0]) in closure:
            cross.append({"node": src_id, "input": k, "src": str(v[0]),
                          "src_index": v[1]})
            same = False
    return medium, cross, same


def wiring_defect(g, sampler):
    """接线缺陷判据 C1–C4（设计件 §5.3·具名纯函数·识别 only·零 mutation）。

    定位采样器 latent_image 上游空 latent 节点 + 其 shape_params 键面值
    （剖面表 shape_params ∪ {batch_size}），判据：
      C1 丢弃型：TE 标量输出（media_profile.TE_SCALAR_OUTPUTS 登记类 →
        输出索引）全图无消费者，且空 latent 对应 shape 参数为字面量
        （TE 标量对应 shape 键＝seconds 形制：TE 节点类在登记表内即判该
        类标量对应空 latent 的首个时间轴 shape 参数字面量态）
      C2 弱一致型：TE 节点有 duration/max_duration 入参（非输出），空
        latent shape 字面量数值恰等于 TE 入参
      C3 不一致型：同 C2 但数值不等
      C4 健康连线型：TE 标量输出被连线喂给空 latent shape 参数
    优先级（P8）：C1 优先判定；允许双报——同一图可同时报 C1 与 C2/C3；
    C1 与 C4 互斥（有消费者即非丢弃）。
    返回命中的判据码列表（如 ["C1", "C2"]）——只入 _diag 内部诊断面，
    不改图、不上报、不影响 derive 返回值；无剖面 / 无 TE 候选 → []。"""
    node = g.get(str(sampler)) or {}
    li = (node.get("inputs") or {}).get("latent_image")
    if not (isinstance(li, list) and len(li) >= 2):
        return []
    latent = g.get(str(li[0])) or {}
    entry = media_profile.profile_entry(latent.get("class_type", ""))
    if entry is None or not entry.get("medium") or entry.get("self_contained"):
        return []
    lins = latent.get("inputs") or {}
    shape_keys = list(entry.get("shape_params") or [])
    codes = []
    # C4 健康连线型：登记 TE 标量输出索引被连线喂给空 latent shape 参数
    c4 = False
    for k in shape_keys:
        v = lins.get(k)
        if not (isinstance(v, list) and len(v) >= 2):
            continue
        if media_profile.TE_SCALAR_OUTPUTS.get(
                (g.get(str(v[0])) or {}).get("class_type", "")) == v[1]:
            c4 = True
    if c4:
        codes.append("C4")
    # C1 丢弃型：登记 TE 标量输出全图无消费者 + 空 latent shape 参数字面量
    c1 = False
    for nid, nd in g.items():
        oi = media_profile.TE_SCALAR_OUTPUTS.get(nd.get("class_type", ""))
        if oi is None:
            continue
        if any(c_oi == oi for _d, _k, c_oi in consumers_of(g, nid)):
            continue                        # 标量输出有消费者 → 非丢弃（C1 与 C4 互斥）
        if any(k in lins and not isinstance(lins[k], list)
               for k in shape_keys):
            c1 = True
    if c1:
        codes.append("C1")
    # C2/C3：TE 节点 duration/max_duration 入参与空 latent shape 字面量对照。
    # TE 候选限定 cond 闭包内（采样器 positive/negative 入边祖先·含 TE 本体）：
    # 图内无关节点亦可有 duration 键（如 VHS_LoadAudio）——非 TE 侧声明，
    # 不入对照（ace 现读模板误报 C3 修正）；cond 不可表达（cond=None）→
    # 无闭包 → C2/C3 不判（只紧不松）。
    _cond = cond_split_info(g, sampler)
    _cond_closure = set(map(str, (_cond or {}).get("closure") or []))
    for nid in sorted(_cond_closure, key=lambda x: (len(x), x)):
        nd = g.get(nid) or {}
        # TE 族限定：class_type 含 "TextEncode"（conditioning 编码节点族，
        # 含 MiniMaxMusic3TextEncode / TextEncodeAceStepAudio1.5）；闭包内
        # 无关载入节点（VHS_LoadAudio 等）duration 键非 TE 声明，不入对照
        # （ace 现读模板误报 C3 修正）
        if "TextEncode" not in str(nd.get("class_type", "")):
            continue
        nins = nd.get("inputs") or {}
        for dk in media_profile.TE_DURATION_KEYS:
            dv = nins.get(dk)
            if isinstance(dv, list) or dv is None:
                continue                    # 连线 / 缺位 → 不对照
            for k in shape_keys:
                lv = lins.get(k)
                if isinstance(lv, list) or lv is None:
                    continue                # 空 latent 该键连线 / 缺位 → 不对照
                codes.append("C2" if lv == dv else "C3")
                break
    # 优先级：C1 优先（排首），C1 与 C4 互斥（C4 在场时 C1 不入）
    if "C4" in codes and "C1" in codes:
        codes.remove("C1")
    return sorted(codes, key=lambda c: ("C1", "C2", "C3", "C4").index(c))


def is_sampler(ct):
    """执行采样器（吃 latent 出 latent 的那一步）。
    KSamplerSelect / *SamplerSelect 是采样器工厂（只产 sampler 对象），
    不是切点（derive_probe is_sampler 现成口径逐字承接）。"""
    if ct.endswith("Select"):
        return False
    return ct in EXEC_SAMPLERS or ("Sampler" in ct and "Select" not in ct)


# ===========================================================================
# 跨会话输入 hash 缓存命中机制 · 载体二（参考素材输入面 VAE-encode latent）
# 识别腿＋指纹腿（TK-FEAT-REFLATENT-20261218-1 裁定二＝代码载体分立实例＝
# 内核规格层共用＝规格件 Part B §10 接口位兑现；载体一 cond_fingerprint
# 本体零改＝G-L6 恒等钉 d4d4b9cb）
# ---------------------------------------------------------------------------
# 内核面语义（后端无关·规格真源＝data-defs/cond-cache-kernel-spec.md Part A）：
#   对象类＝确定性编码段产物之二（§2.4 闭集内＝VAE encode＝seed 无关重跑同
#   值）；机械自证面＝段 closure 子图内采样器类与随机面值零在场（采样器判定
#   腿＝is_sampler 引用承继零改＝本腿只紧不松扩一枚具名随机面值键「seed」零
#   在场判＝如实注：随机 widget 面值居多居采样器节点＝采样器类零在场判据
#   闭合大半，seed 键名判据兜其余＝表外未知随机源再现另票）。
#   指纹＝三要素＋结构半面（§2.2 canonical 行制＝V/F|FV/S 三族 sorted 换行
#   连接 sha256[:24]）；任何输入面不确定 → None＝该发不可缓存（只紧不松）。
# ComfyUI 适配层语义（载体二实例面＝规格件 §10）：
#   段识别＝唯一执行采样器 latent_image 入边源类 ∈ LATENT_ENCODE_CLASSES
#   （适配层名册·面值闭集；wrapper 内化 H3 族／Empty 族／ReferenceLatent
#   注入型／VAEEncodeAudio＝表外＝None＝H3 现网族零命中白纸 §①-4）；
#   要素①＝图片走 F 行腿（复用 _condcache_file_digest 调用＝其函数体零改
#   ＝G-L6 恒等钉 c07037f1）＋视频走 FV 逐帧解码摘要腿（J-1 甲案＝PIL 原生
#   动图族 GIF/APNG/WebP；mp4/mov 等容器类＝解码失败→None＝零新外部依赖
#   ＝只紧不松＝SeedVR2 视频枚收益随解码载体另案 §④ 白纸）；素材引用键族＝
#   REFLATENT_FILE_KEY_FACES 具名点名读取（upload 键形制假阴在载体二面闭合
#   ＝裁定三/G-L8；载体一 cond_fingerprint 的 O-2 面零改＝白纸承接转登）；
#   要素③＝closure 内逐节点逐键非连线入参面值行全入（V 行承继＝§10 口径
#   「VAE loader 面值＋encode 节点全部非连线入参面值行」的 superset 承载＝
#   encode 连线 vae 入参时 loader 面值自然在 closure 内）。
# 口径独立律沿册（§2.3）＝本指纹与 structure_signature／cond_fingerprint
#   三口径互不复用互不替代＝G-L1 L-g 自钉；fp 不入配方＝配方面零新增字段。
# ===========================================================================

# 适配层名册·独立编码段节点类闭集（规格件 §10＝「候选段＝独立 VAEEncode*
# 族现读闭集」；VAEEncodeAudio 不收＝音频 latent 面本票白纸面外 §①；
# wrapper 内化族（MiniMaxH3*）不收＝encode 不可外摘＝H3 零命中白纸）。
LATENT_ENCODE_CLASSES = {"VAEEncode", "VAEEncodeTiled"}

# 适配层名册·素材引用节点具名键族（O-2 整改臂＝裁定二/裁定三·票面面值沿誊＝
# 类名 → 文件名键点名）：文件名键点名读取入摘要；upload/其余键按普通面值入
# V 行不入摘要（upload 键形制 LoadImage＝image＋upload 两键＝只点 image 键＝
# 「upload:"image"」标记串不再被误当路径摘要＝载体二面假阴闭合 G-L8）。
REFLATENT_FILE_KEY_FACES = {"LoadImage": ("image",),
                            "LoadImageMask": ("image",),
                            "LoadAudio": ("audio",),
                            "LoadVideo": ("file",)}

# 防漂移腿·视频扩展名面值闭集（规格件 §10 票面面值 .mp4/.mov/.webm/.mkv/.avi）：
# 素材键值以此族结尾＝走 FV 逐帧解码摘要腿；未知类节点面值以「素材扩展名族」
# （CONDCACHE_MEDIA_SUFFIXES ∪ 本族）结尾＝不可摘要＝fp None（只紧不松沿册）。
REFLATENT_VIDEO_SUFFIXES = (".mp4", ".mov", ".webm", ".mkv", ".avi")

# 素材字节上界（载体二实例面常量＝规格件 §10 面值 2 GiB＝2147483648；
# 规格件 §10 现文名 CONDCACHE_MEDIA_MAX_B 属载体实例面命名漂移＝本票按
# 载体二前缀落码＝勘正候修票另笔另租另票＝不私改 data-defs 落位件）＝
# 超限＝该素材不可缓存（只紧不松）；tests 夹具面可 monkeypatch。
REFLATENT_MEDIA_MAX_B = 2147483648


def _reflatent_fv_line(value, path, fps_value):
    """FV 逐帧解码摘要腿（J-1 甲案＝PIL ImageSequence 原生动图族＝GIF/APNG/
    WebP＝零新外部依赖）：行形制照规格件 §10 逐字＝
      "FV|<原面值>|<帧数>|<帧宽>x<帧高>|<fps 面值>|<mode>|<逐帧sha256序串联hex>"
    缺省 mode＝全帧（保守解＝内容变必 miss 完全闭合；采样帧模式＝配置候裁
    不入缺省＝YAGNI）。mp4/mov 等容器类＝PIL 不可解＝None＝不可缓存（只紧
    不松＝如实呈 §④）；PIL 缺位（解释器无 Imaging）＝同 None＝缺位不猜。
    逐帧 tobytes 字节摘要＝帧内容/尺寸/帧数任一变化＝行变＝fp 变（G-L3 机械
    承继面；一帧改必 miss 的 GIF 直证格＝GL-b）。全帧解码耗时＝网关前置纯
    函数进程内成本 ≤ 重跑 encode 面＝登记不辩（规格件 §10 随注）。
    PIL 装载＝importlib 惰性软依赖（J-1 甲案＝宿主解释器既有 PIL 在册＝
    QA 票前复核 A-5 直证 9.4＝非新装权重＝丙案面外）＝转递 P2 import 闭包
    面零扩目（白纸闭集 {aiohttp,yaml} 零扩＝判定结构零变＝随修只 P1 沿票
    §②-6）；装载失败＝None＝不可缓存（缺位不猜＝只紧不松）。"""
    try:
        _pil = importlib.import_module("PIL")
        Image = importlib.import_module(".Image", _pil.__name__)
        ImageSequence = importlib.import_module(
            ".ImageSequence", _pil.__name__)
    except ImportError:
        return None
    try:
        with Image.open(path) as im:
            w, h = im.size
            parts = []
            for fr in ImageSequence.Iterator(im):
                parts.append(hashlib.sha256(fr.tobytes()).hexdigest())
    except Exception:
        return None
    if not parts:
        return None
    return "FV|%s|%d|%dx%d|%s|full|%s" % (
        value, len(parts), w, h,
        json.dumps(fps_value, ensure_ascii=False), "".join(parts))


def latent_segment_info(g, sampler):
    """确定性编码段识别（内核 §2.4 机械自证面在该载体的落地·裁定二·具名纯
    函数·零 mutation·旁路＝配方零新增字段）：切点采样器 latent_image 入边源
    节点类 ∈ LATENT_ENCODE_CLASSES＝段在位→
      {"encode": nid, "closure": ancestors(encode)∪{encode},
       "carve": closure − 共享装载（closure 外有消费者的装载类双留沿 cond
                面 carve 先例＝bridge 边＝encode 全消费者按 consumers 重接）,
       "consumers": consumers_of(encode) 全消费者重接面（多消费者不限＝
                SeedVR2 双消费者直证＝KSampler latent_image＋
                SeedVR2Conditioning vae_conditioning）}；
    缺位/源类表外（含 wrapper 内化 H3 族、Empty 族、ReferenceLatent 注入型、
    VAEEncodeAudio）＝None＝面外（缺位不猜＝只紧不松）；
    随机面值零在场判（§2.4 自证承继）＝closure 内含采样器类（is_sampler
    引用承继零改）或含具名随机面值键 "seed"＝None（理论不可达防御面＝随机
    源在 encode 上游＝确定性编码段不成立＝只紧不松）。"""
    node = g.get(str(sampler)) or {}
    li = (node.get("inputs") or {}).get("latent_image")
    if not (isinstance(li, list) and len(li) >= 2):
        return None
    enc = str(li[0])
    if (g.get(enc) or {}).get("class_type") not in LATENT_ENCODE_CLASSES:
        return None
    closure = ancestors(g, enc) | {enc}
    for nid in closure:
        ct = (g.get(nid) or {}).get("class_type", "")
        if is_sampler(ct):
            return None                    # §2.4 自证＝采样器类零在场
        if "seed" in (g[nid].get("inputs") or {}):
            return None                    # §2.4 自证＝具名随机面值零在场
    consumers = consumers_of(g, enc)
    if not consumers:
        return None                        # 无消费者＝段不喂切点＝面外
    shared = set()
    for nid in closure:
        for d, _k, _oi in consumers_of(g, nid):
            if d in closure or nid == enc:
                continue                   # closure 内消费／encode bridge 边
            shared.add(nid)
            break
    carve = closure - shared
    return {"encode": enc,
            "closure": sorted(closure, key=lambda x: (len(x), x)),
            "carve": sorted(carve, key=lambda x: (len(x), x)),
            "consumers": [[d, k, oi] for d, k, oi in consumers]}


def latent_fingerprint(g, lseg):
    """参考素材输入面内容指纹（内核面＝具名纯函数·零 mutation·确定性重跑
    同值；适配层名＝载体二实例名＝裁定二钉死）。入＝生成图描述（原图 g）＋
    编码段子图描述（latent_segment_info 产出形制）；出＝指纹串 或 None
    （＝该发不可缓存）。canonical 行三族（内核 §2.2·实例形制规格件 §10）：
      面值行 V＝closure 内逐节点逐键非连线入参面值全入（要素③＝VAE loader
        面值＋encode 节点全部非连线入参面值行＝tiled/width/height 等任何
        widget 变即 miss＝命中率不承诺 §④ 红线③的机制承继）；
      素材摘要行 F/FV（要素①）＝具名键族点名读取（REFLATENT_FILE_KEY_FACES）
        ＝图片＝F 行（复用 _condcache_file_digest 调用＝体零改）；视频扩展名
        族＝FV 逐帧行（_reflatent_fv_line＝J-1 甲案）；
      结构半面行 S＝同算法限 closure 内（「encode 计算图同构」自证）。
    None 出口清单（只紧不松＝缺位不猜律＝RG-1 四型在册 G-L7）：
      ① lseg 缺位/无 closure 键（段不可识别＝面外）；
      ② 素材键面值非字符串＝不可解析；
      ③ 素材文件缺位/不可读（getsize/摘要腿 OSError）；
      ④ 素材字节 > REFLATENT_MEDIA_MAX_B（2 GiB 上界超限）；
      ⑤ 视频解码失败（mp4/mov 等容器类 PIL 不解＝J-1 甲案白纸）／PIL 缺位；
      ⑥ 键族外未知类面值以素材扩展名族结尾（防漂移腿＝含视频族）。
    指纹值＝sha256("\\n".join(sorted(全部行))).hexdigest()[:24]（96-bit 截断
    沿制＝容量 ≤64 规模碰撞概率面登记不追）；返回值只入网关内部寻址面
    （边界约束④零上报）；本函数零触配方面＝derive/resolve_recipe/cond 族
    全部本体零改（G-L6 十五枚恒等钉反验）。"""
    if not isinstance(lseg, dict):
        return None                             # ① 段缺位＝不适用
    closure = lseg.get("closure")
    if not closure:
        return None                             # ① 闭包缺位＝不适用
    seen = set(map(str, closure))
    lines = []
    for nid in sorted(seen, key=lambda x: (len(x), x)):
        node = g.get(str(nid)) or {}
        ct = node.get("class_type", "")
        ins = node.get("inputs") or {}
        # 结构半面行（S 族）＝同算法限 closure 内（edges 只记连线入参）
        edges = []
        for k, v in sorted(ins.items()):
            if isinstance(v, list) and len(v) >= 2:
                edges.append("%s<-%s:%s" % (k, v[0], v[1]))
        lines.append("S|%s|%s|%s" % (nid, ct, ",".join(edges)))
        # 面值行（V 族）＋素材摘要行（F/FV 族）
        keyfaces = REFLATENT_FILE_KEY_FACES.get(ct)
        for k, v in sorted(ins.items()):
            if isinstance(v, list) and len(v) >= 2:
                continue                        # 连线入参不入面值行（S 族承载）
            blob = json.dumps(v, ensure_ascii=False, sort_keys=True)
            lines.append("V|%s|%s|%s" % (nid, k, blob))
            if keyfaces is not None and k in keyfaces:
                if not isinstance(v, str):
                    return None                 # ② 素材键非字符串＝不可解析
                path = v if os.path.isabs(v) \
                    else os.path.join(env.comfy_input(), v)
                try:
                    size = os.path.getsize(path)
                except OSError:
                    return None                 # ③ 素材缺位/不可读
                if size > REFLATENT_MEDIA_MAX_B:
                    return None                 # ④ 上界超限＝不可缓存
                if (ct == "LoadVideo"
                        or v.lower().endswith(REFLATENT_VIDEO_SUFFIXES)):
                    # FV 逐帧摘要腿（J-1 甲案＝PIL 动图族 GIF/APNG/WebP；
                    # mp4/mov 等容器类解码失败→None＝只紧不松＝SeedVR2 视频
                    # 枚收益随解码载体另案＝规格件 §10 验收两态）
                    fv = _reflatent_fv_line(v, path, ins.get("fps"))
                    if fv is None:
                        return None             # ⑤ 解码失败/PIL 缺位
                    lines.append(fv)
                else:
                    dig = _condcache_file_digest(path)
                    if dig is None:
                        return None             # ③ 摘要腿 IO 异常
                    lines.append("F|%s|%s|%d" % (v, dig[0], dig[1]))
            elif (keyfaces is None and isinstance(v, str)
                    and v.lower().endswith(CONDCACHE_MEDIA_SUFFIXES
                                           + REFLATENT_VIDEO_SUFFIXES)):
                return None                     # ⑥ 未知类引素材＝不可摘要
    return hashlib.sha256("\n".join(sorted(lines)).encode(
        "utf-8")).hexdigest()[:24]


# ===========================================================================
# 跨会话输入 hash 缓存命中机制 · 载体三（D→V 桥面扣押 DiT 采样段产出物
# 跨请求保温）指纹腿（TK-FEAT-DITOUT-20261219-1 裁定二＝代码载体分立实例＝
# 内核规格层共用＝规格件 data-defs/cond-cache-kernel-spec.md Part A 四要素＋
# 索引 schema 共用＝只指不搬·sha 76efb63b 零触；载体一 cond_fingerprint／
# 摘要腿 _condcache_file_digest／载体二 _reflatent_fv_line **调用复用＝体
# 零改**＝G-L6 恒等钉反验）
# ---------------------------------------------------------------------------
# 语义（票面 §① 用户裁面值照誊）：对象类＝DiT 采样段（切点）产出 latent＝
# 该段「同一次计算的复现请求」才命中——key＝段输入链全量（素材字节摘要＋
# 段工作流 canonical 结构/面值行含 seed＋TE 输入面指纹），**seed 在 key 内**
# ＝改 seed 一字＝key 变＝全量重算＝「重投重新摇」语义零违；与内核 §2.4
# 「DiT 采样＝语义拒绝」白纸所指（剔 seed 的等价复用）两回事白纸分述不混宣
# 分述不混宣（票面 §① 与内核关系节照誊）。
# 对谁算＝**对原图 g 的段闭包算，不对提交图算**（提交图含他载体桥叠注
# 9011/9012/910x＝对其算会让载体间开关态互相污染 key＝违「机制不认工作流
# 不认权重」抽象律＝票面裁定二白纸定形）。
# 段闭包＝ancestors(g, cut_node) ∪ {cut_node}（cut_node＝recipe.cut.cut_node
# ＝执行采样器＝切点现势不动沿册）；闭包外跨桥边不入行（桥边＝本机制自身面）。
# canonical 行三族（内核 §2.2·行形制沿载体一 §9.3 沿册）：
#   结构半面行 "S|nid|class_type|<edges>"＋面值行
#   "V|nid|key|<json.dumps(v, ensure_ascii=False, sort_keys=True)>"
#     ＝闭包内逐节点逐键全量非连线入参面值＝DiT 段工作流 canonical 结构＋
#       参数面值（权重装载节点 widget 名 ckpt_name/vae_name 与采样器全部
#       widget＝seed/steps/cfg/lora 强度…天然在内＝改 seed 一字＝V 行变）；
#   素材摘要行 F/FV＝名册类引用文件（复用 _condcache_file_digest／
#     _reflatent_fv_line 调用＝其函数体零改）；
#   TE 输入面行 "T|<cond_fingerprint 值>"（沿载体一口径＝同 TE 输入面＝同
#     cfp＝该腿等）；cond 缺位（两腿路）＝TE 链在闭包 V/S 行内已被全量覆盖
#     ＝行值 "T|NC" 固定占位（缺位不猜＝零第二语义）。
# 口径独立律沿册（§2.3）＝本指纹与 structure_signature／cond_fingerprint／
#   latent_fingerprint 四口径互不复用互不替代＝G-D1 自钉；fp 不入配方＝
#   配方面零新增字段；返回值只入网关内部寻址面（边界约束④零上报）。
# ===========================================================================

# 适配层名册·素材引用具名键族（票面裁定二＝两枚既有名册**共用＝本体零改**＝
# 新建合并点名册只作本载体消费面＝LoadImage/LoadImageMask/LoadAudio 沿用
# 载体二 REFLATENT_FILE_KEY_FACES 键形制＝upload 键不入摘要沿载体二 G-L8 口径）
# 现册核点＝REFLATENT_FILE_KEY_FACES（LoadImage/LoadImageMask/LoadAudio/
# LoadVideo 四枚键族）⊇ CONDCACHE_FILE_REF_CLASSES（LoadImage/LoadAudio/
# LoadImageMask 三枚）＝合并点名册＝两册现值逐字承接＝两枚既有名册本体零改
# （G-L6 恒等面＝只读引用不覆写）；再现素材类＝按票面裁定二另笔随件扩册。
DITOUT_FILE_KEY_FACES = dict(REFLATENT_FILE_KEY_FACES)

# TE 输入面行缺位占位面值（cond 缺位＝两腿路＝TE 链已被闭包 V/S 行全量覆盖）
DITOUT_NO_COND_LINE = "T|NC"


def ditout_fingerprint(g, recipe):
    """DiT 采样段输入面内容指纹（内核面＝具名纯函数·零 mutation·确定性重跑
    同值；适配层名＝载体三实例名＝票面裁定二钉死）。入＝生成图描述（原图 g）
    ＋配方（cut.cut_node 定位切点＝段闭包右端；cond 面定位 TE 输入面）；
    出＝指纹串 或 None（＝该发不可缓存）。

    canonical 行制与 None 出口见本节头注（内核 §2.2＋票面裁定二）。
    None 出口清单（只紧不松＝缺位不猜律五型·票面裁定二面值照落）：
      ① recipe 非对象／无 cut_node／该节点缺位＝段闭包不可解析；
      ② 素材引用面值非字符串＝不可解析；
      ③ 素材文件缺位/不可读（getsize/摘要腿 OSError）；
      ④ 素材字节 > REFLATENT_MEDIA_MAX_B（复用调用＝常量零改）；
      ⑤ 视频解码失败（容器类 PIL 不解＝载体二 J-1 甲案白纸）／PIL 缺位；
      ⑥ 键族外未知类面值以素材扩展名族结尾（防漂移腿）；
      ⑦ cond 面在位而 cond_fingerprint 返 None（TE 输入面不确定＝该发段
         整体不可缓存＝只紧不松＝缺位不猜承接）。
    指纹值＝sha256("\\n".join(sorted(全部行))).hexdigest()[:24]（96-bit 截断
    沿制＝容量 ≤64 规模碰撞概率面登记不追）。本函数零触配方面＝
    derive/resolve_recipe/cond_split_info/apply_* 本体零改＝旁路纯函数。"""
    if not isinstance(recipe, dict):
        return None                             # ① 配方缺位＝不适用
    cut_node = str(((recipe.get("cut") or {}).get("cut_node")) or "")
    if not cut_node or cut_node not in g:
        return None                             # ① 切点缺位＝闭包不可解析
    closure = ancestors(g, cut_node) | {cut_node}
    lines = []
    for nid in sorted(closure, key=lambda x: (len(x), x)):
        node = g.get(str(nid)) or {}
        ct = node.get("class_type", "")
        ins = node.get("inputs") or {}
        # 结构半面行（S 族）＝同算法限段闭包内（edges 只记连线入参）
        edges = []
        for k, v in sorted(ins.items()):
            if isinstance(v, list) and len(v) >= 2:
                edges.append("%s<-%s:%s" % (k, v[0], v[1]))
        lines.append("S|%s|%s|%s" % (nid, ct, ",".join(edges)))
        # 面值行（V 族）＋素材摘要行（F/FV 族）
        keyfaces = DITOUT_FILE_KEY_FACES.get(ct)
        for k, v in sorted(ins.items()):
            if isinstance(v, list) and len(v) >= 2:
                continue                        # 连线入参不入面值行（S 族承载）
            blob = json.dumps(v, ensure_ascii=False, sort_keys=True)
            lines.append("V|%s|%s|%s" % (nid, k, blob))
            if keyfaces is not None and k in keyfaces:
                if not isinstance(v, str):
                    return None                 # ② 素材键非字符串＝不可解析
                path = v if os.path.isabs(v) \
                    else os.path.join(env.comfy_input(), v)
                try:
                    size = os.path.getsize(path)
                except OSError:
                    return None                 # ③ 素材缺位/不可读
                if size > REFLATENT_MEDIA_MAX_B:
                    return None                 # ④ 上界超限＝不可缓存
                if (ct == "LoadVideo"
                        or v.lower().endswith(REFLATENT_VIDEO_SUFFIXES)):
                    # FV 逐帧摘要腿（载体二 J-1 甲案沿册＝PIL 动图族；
                    # 容器类解码失败→None＝只紧不松）
                    fv = _reflatent_fv_line(v, path, ins.get("fps"))
                    if fv is None:
                        return None             # ⑤ 解码失败/PIL 缺位
                    lines.append(fv)
                else:
                    dig = _condcache_file_digest(path)
                    if dig is None:
                        return None             # ③ 摘要腿 IO 异常
                    lines.append("F|%s|%s|%d" % (v, dig[0], dig[1]))
            elif (keyfaces is None and isinstance(v, str)
                    and v.lower().endswith(CONDCACHE_MEDIA_SUFFIXES
                                           + REFLATENT_VIDEO_SUFFIXES)):
                return None                     # ⑥ 未知类引素材＝不可摘要
    # TE 输入面行（T 族）＝沿载体一口径＝cond_fingerprint 调用复用＝体零改
    cond = recipe.get("cond")
    if cond:
        cfp = cond_fingerprint(g, cond)
        if cfp is None:
            return None                         # ⑦ TE 输入面不确定
        lines.append("T|%s" % cfp)
    else:
        lines.append(DITOUT_NO_COND_LINE)       # 两腿路＝固定占位（缺位不猜）
    return hashlib.sha256("\n".join(sorted(lines)).encode(
        "utf-8")).hexdigest()[:24]


def edges_of(g):
    """node -> [(src, out_index, input_key)]"""
    out = {}
    for nid, node in g.items():
        for k, v in (node.get("inputs") or {}).items():
            if isinstance(v, list) and len(v) >= 2:
                out.setdefault(nid, []).append((str(v[0]), v[1], k))
    return out


def consumers_of(g, nid):
    """谁吃 nid 的输出：[(dst, input_key, out_index)]"""
    res = []
    for d, node in g.items():
        for k, v in (node.get("inputs") or {}).items():
            if isinstance(v, list) and len(v) >= 2 and str(v[0]) == str(nid):
                res.append((str(d), k, v[1]))
    return res


def ancestors(g, seed, block=()):
    block = set(map(str, block))
    seen, stack = set(), [str(seed)]
    while stack:
        n = stack.pop()
        if n in seen or n not in g or n in block:
            continue
        seen.add(n)
        for src, _oi, _k in edges_of(g).get(n, []):
            stack.append(src)
    return seen


def descendants(g, seed):
    seen, stack = set(), [str(seed)]
    while stack:
        n = stack.pop()
        if n in seen:
            continue
        seen.add(n)
        for dst, _k, _oi in consumers_of(g, n):
            stack.append(dst)
    return seen


def find_samplers(g):
    return [nid for nid, node in g.items()
            if is_sampler(node.get("class_type", ""))]


def detect_cut_payload(g, sampler):
    """切点载荷型推导（TK-D-20261201-5 票 §二＋AMEND 修订注①·具名纯函数
    零 mutation）：三信号面任一命中＝AV_CUT_PAYLOAD——
    ①采样器 latent_image 入边上游类∈NESTED_AV_LATENT_SOURCES；
    ②采样器类∈NESTED_AV_SAMPLER_CLASSES；
    ③切点 slot0 直接输出消费者类∈NESTED_AV_CUT_CONSUMERS。
    三面全缺省/表外＝CUT_PAYLOAD（缺省保全律＝现状逐字·表外不猜）。
    类面值匹配沿 find_by_class 先例＝零读参数值（边界约束①）；结果只入
    配方内部面（边界约束④）。"""
    node = g.get(str(sampler)) or {}
    li = (node.get("inputs") or {}).get("latent_image")
    if isinstance(li, list) and len(li) >= 2:
        up = g.get(str(li[0])) or {}
        if up.get("class_type") in NESTED_AV_LATENT_SOURCES:
            return AV_CUT_PAYLOAD
    if node.get("class_type") in NESTED_AV_SAMPLER_CLASSES:
        return AV_CUT_PAYLOAD
    for d, _k, oi in consumers_of(g, sampler):
        if oi == 0 and (g.get(str(d)) or {}).get("class_type") \
                in NESTED_AV_CUT_CONSUMERS:
            return AV_CUT_PAYLOAD
    return CUT_PAYLOAD


def find_bridge(cut_payload):
    """选过盘桥家族（TK-F-20261128-7 §一.1 选型换代＋TK-D-20261201-5
    AMEND 修订注⑤ 单参定形＝选型入参＝detect_cut_payload 推导值）。
    判据＝家族表声明面值与切点载荷面值字面等值对拍：候选集＝CACHE_CLASSES
    中 save_payload == cut_payload 的家族行；择一＝家族表登记序首个命中
    （dict 插入序确定性·零裁量）；无命中（无家族声明该载荷型）＝桥不可
    表达＝None→derive 落 None→passthrough 兜底（缺位不造·兜底中性沿册）。
    零读图内容（g/sampler 消费归 detect_cut_payload 本体＝选型函数不消费
    图·设计 §四注记③）——旧「Audio 字样启发」废于三枚（票 §一.2）维持。
    签名换代登记（-7 QA 签 M3→本票随动）＝零参→选型入参单参。"""
    for fam, spec in CACHE_CLASSES.items():
        if spec["save_payload"] == cut_payload:
            return fam
    return None


def _family(save_class):
    """家族表按 save_class 面值反查（机械面·存在性辨认零业务语义）。
    缺位（未知 save_class）→ None（票 §一.3 缓存命中路反查面）。"""
    for fam, spec in CACHE_CLASSES.items():
        if spec["save"] == save_class:
            return fam
    return None


def payload_gate(recipe):
    """载荷选型闸（票 §一.2/§一.3·resolve_recipe 两路共用·防「derive
    独闸」漏孔）＝任何来源配方回放前必过载荷选型闸。判定＝家族表面值反查
    ＋save_payload 与**配方所记 cut_payload** 字面等值对拍（机械面禁语义
    解析·边界约束①）。TK-D-20261201-5 §二 换代＝比对右值由常量 CUT_PAYLOAD
    改 `recipe.get("cut_payload", CUT_PAYLOAD)`＝旧配方（无字段）缺省
    LATENT＝对拍语义逐字节向后兼容（RECIPE_VERSION 不升·候裁项 1 (b) 案
    在册）；毒配方拦截语义只紧不松。家族缺位（未知 save_class）或载荷型
    不合＝不可表达＝返 False。
    derive 侧拒绝原因＝"bridge-payload-incompatible"（内部诊断面文本·
    零入对外报文·边界约束④）。"""
    r = recipe.get("cut") or {}
    fam = _family(r.get("save_class"))
    if fam is None:
        return False
    return CACHE_CLASSES[fam]["save_payload"] == \
        recipe.get("cut_payload", CUT_PAYLOAD)


def cut_payload_stale(g, rec):
    """在册旧配方失效腿（TK-D-20261201-5 AMEND 修订注②·设计 §四注记②
    具名纯函数·零 mutation）：resolve_recipe 缓存命中路前置比对＝现形图
    detect_cut_payload(g, 切点采样器) 与 rec.get("cut_payload",
    CUT_PAYLOAD) 字面不等＝该配方不回放→落既有 derive→store 同 sig 覆写
    腿（os.replace 原子形制在册·沿 -7 §一.3/§四-1 eb9af024… 自然替换
    非删除先例逐字·零第二清理面）。
    可达路径口径（QA 回签附注①）＝本件只在 resolve_recipe 命中路消费＝
    markers 命中族（h3 三段腿）与 SelfLift 系锚链模板运行期不经此路＝
    零位移声称按运行期可达面成立；禁全册离线 stale 扫描口径入判据。
    判定面：rec["cut"]["cut_node"] 面值定位切点节点（图现读）；切点节点
    缺位/采样器类不合形＝无法现形推导＝不判失效（照走现腿语义＝保守回放
    或既有闸处置，不猜律）。"""
    r = rec.get("cut") or {}
    nid = str(r.get("cut_node") or "")
    if nid not in g or not is_sampler(
            (g[nid] or {}).get("class_type", "")):
        return False
    return detect_cut_payload(g, nid) != \
        rec.get("cut_payload", CUT_PAYLOAD)


def cond_unsavable_options(g, refs):
    """conditioning 不可存盘形态适用性判定（TK-DEF-CONDENSEG-20261218-1
    裁定一·具名纯函数·零 mutation）：各 ref 源自身＋沿入边上溯祖先（每 ref
    独立）逐节点扫 producer 闭集（UNSAVABLE_OPTION_PRODUCERS·类面值匹配沿
    find_by_class 先例＝只读类名与闸门 widget 面值，其余参数值零读＝边界约束①
    不破）——命中 producer 类且闸门 widget 真值位＝True（该 conditioning 带不可
    存选项＝SaveConditioning 必 ValueError＝cond 面不落＝调用方落两腿现状路，
    沿 apply_cond_t 既有「recipe 无 cond 面＝None＝缺位不猜」语义承接）。
    闸门 widget 面值读取＝该节点 inputs 面值；缺位按上游 INPUT 默认真值位处理
    （nodes_ace.py generate_audio_codes default=True）＝缺位＝命中＝只紧不松。
    洗涤屏障（COND_WASH_BARRIER_CLASSES＝核心 zero_out 清选项语义镜像）：扫描
    到此即截断不再上溯＝该臂干净（在册干净两型＝ZeroOut 洗／widget False，
    两型同认＝复核注 N-4）。unknown 类＝推定干净＝白名单保守面（T12d 自钉）。
    上游不可存选项经传播类节点（如 ReferenceTimbreAudio 透传 conditioning）＝
    沿入边上溯自然捕获＝不需传播类册。"""
    edges = edges_of(g)
    for key, (src, _oi) in sorted(refs.items()):
        seen, stack = set(), [str(src)]
        while stack:
            n = stack.pop()
            if n in seen or n not in g:
                continue
            seen.add(n)
            node = g[n] or {}
            ct = node.get("class_type", "")
            if ct in COND_WASH_BARRIER_CLASSES:
                continue                        # 洗涤屏障＝此臂截断＝干净
            opt = UNSAVABLE_OPTION_PRODUCERS.get(ct)
            if opt is not None:
                _opt_name, gate_key = opt
                widget = (node.get("inputs") or {}).get(gate_key)
                if isinstance(widget, list):
                    return True             # 闸门被连线＝面值不可读＝只紧不松＝命中
                # 面值位＝读面值真值；缺位＝按上游 INPUT 默认真值位处理
                # （default=True）＝缺位＝命中＝只紧不松
                if widget is None or bool(widget):
                    return True
            for s, _oi2, _k in edges.get(n, []):
                stack.append(s)
    return False


def _is_scalar_shape_edge(g, src, dst, key, oi, d_side):
    """cond 共享扫描标量边豁免纯判定（TK-MAINT-MUSIC3-COND-SCALAR-EXEMPT-
    20261225-1·设计件 §2.2 三要素全命中才豁免，全部以剖面表 / 键集为真源，
    零类名后缀特判）：
    ①源侧：源节点 class_type 在 media_profile.TE_SCALAR_OUTPUTS 登记且登记
      标量输出索引恰 == 消费输出索引 oi（非标量输出喂 shape 键不豁免）；
    ②消费侧：消费节点 class_type 经 media_profile.profile_entry 登记且
      medium 非 None、self_contained 为 False，且 key ∈ shape_params ∪
      {batch_size}（非 shape 键 / 表外类 / 自产自洽类不豁免）；
    ③D 侧保留面：dst ∈ d_side（cond_split_info :1020 已算采样器祖先闭包
      直传形参，两扫描共用同一 d_side、禁重算）。
    三要素齐备 → 该边由标量回传链承接（T 腿探针读回 → D 腿改写字面量），
    不构成 TE 子树与 D 侧纠缠。纯判定：零 mutation、零读参数值、零 IO。"""
    if media_profile.TE_SCALAR_OUTPUTS.get(
            (g.get(str(src)) or {}).get("class_type")) != oi:
        return False
    entry = media_profile.profile_entry(
        (g.get(str(dst)) or {}).get("class_type"))
    if entry is None or entry.get("medium") is None \
            or entry.get("self_contained"):
        return False
    if key not in list(entry.get("shape_params") or []) + [media_profile.BATCH_KEY]:
        return False
    return str(dst) in d_side


def cond_split_info(g, sampler):
    """三段腿侧桥面推导（TK-UNIGW-TSPLIT-20261216-1·具名纯函数）：
    采样器 conditioning 入边（COND_INPUT_KEYS 面值）存在性＝拆的立项条件；
    闭包＝各入边源的全部祖先；不可表达判据（缺位不猜律三族＋第四族）——
    ①采样器无 conditioning 入边（纯 latent 链）＝None；
    ②闭包节点在闭包外、采样器外还有消费者＝TE 子树与 D 侧纠缠拆不干净
      ＝None（例：qwen 族 encode 第二出边喂 A 侧开关节点＝跨界边＝不拆）；
    ③闭包含采样器自身祖先＝理论不可达（闭包按 cond 入边展开），防御性归②；
    ④ref 链带不可存盘选项（cond_unsavable_options 命中＝ACE1.5 audio_codes
      型）＝None＝该配方走两腿现状路（用户 L0 裁「不可拆的就不拆，跟着主生成
      段即可」＝沿既有 None 语义承接＝零新语义面）＝TK-DEF-CONDENSEG-20261218-1
      裁定一＝判定居 derive 侧＝derive 腿与 cond_stale 对拍腿同一函数同一语义
      ＝缓存脏配方经既有失效腿自动替换（毒配方不落删＝自然替换沿册）。
      调用位＝缺位不猜律既有三族之后追加＝refs/closure 成形后、return 前
      （票面裁定一规格钉＝判定序面值入册；三族先判＝现状语义逐字零扰动）。
    返回值只入配方内部面（边界约束④零上报）；None＝该配方走两腿现状腿＝
    现语义零破坏。refs 面值＝[源节点, 输出索引]，供网关 T 腿 SaveConditioning
    注入与 D 腿 ConditioningLoader 回填的键面值定位。"""
    node = g.get(str(sampler)) or {}
    ins = node.get("inputs") or {}
    refs = {}
    for k in COND_INPUT_KEYS:
        v = ins.get(k)
        if isinstance(v, list) and len(v) >= 2:
            refs[k] = [str(v[0]), int(v[1] or 0)]
    if not refs:
        return None
    s = str(sampler)
    closure = set()
    for src, _oi in refs.values():
        closure |= ancestors(g, src)
        closure.add(str(src))
    if s in closure:
        return None
    # D 侧保留面＝采样器祖先闭包（apply_a 保留面同源口径）。closure 节点在
    # closure 外有消费者＝共享节点（装载类居多：checkpoint 喂 clip 也喂
    # model/vae）＝不裁出 D、T 腿重载（沿 A/B 共享装载双留先例）；closure
    # 按祖先展开闭合⇒T 图（closure 全量＋save）自含零悬空。
    # ref 源自身被共享＝桥接点在 D 侧还有别的消费面＝不可表达＝None。
    d_side = ancestors(g, s) | {s}
    src_set = {src for src, _oi in refs.values()}
    bridge_edges = {(s, k) for k in refs}
    shared = set()
    for nid in closure:
        for d, k, _oi in consumers_of(g, nid):
            if d in closure:
                continue
            if (d, k) in bridge_edges:
                continue               # 桥接边＝采样器 cond 入边＝非共享
            if _is_scalar_shape_edge(g, nid, d, k, _oi, d_side):
                continue               # 标量边＝标量回传链承接＝非共享
            if nid in src_set:
                return None            # ref 源被共享＝不可表达
            shared.add(nid)
    carve = closure - shared
    # 分叉纠缠判据（seedvr2 实弹直证＝预处理链＝cond 与 latent 共同祖先）：
    # carve 节点 X 的出边若喂到「closure 内且 D 保留面」的节点 Y（Y 不是
    # 采样器桥接），Y 居 D 图但入边被摘＝required input missing＝原生校验红。
    # 该形态＝TE 子树与 latent 链在 closure 内分叉＝不可表达＝两腿兜底。
    carve_set = set(carve)
    a_strip_look = (descendants(g, s) - {s}) - (ancestors(g, s) | {s})
    for nid in closure:
        if nid not in carve_set:
            continue
        for d, _k, _oi in consumers_of(g, nid):
            if d == s or d in carve_set or d in a_strip_look:
                continue               # 桥接／随 carve／随 B 侧摘除＝无残留
            if _is_scalar_shape_edge(g, nid, d, _k, _oi, d_side):
                continue               # 标量边＝标量回传链承接＝无断供
            return None                # D 保留节点断供＝不可表达
    # 第四族（TK-DEF-CONDENSEG-20261218-1·裁定一）＝ref 链带不可存盘选项＝
    # cond 面不落＝两腿现状路（TE 子树随主生成段执行＝用户 L0 裁语义承接）。
    if cond_unsavable_options(g, refs):
        return None
    # TE-SM-ADAPT v3 §二-2：ar_te 判定＝closure 内任一节点 class_type ∈
    # AR_TE_CLASSES（白名单·表外推定干净）。判定居本函数唯一口径——derive
    # 腿与 cond_stale 对拍腿同源（cond_stale 对拍含 ar_te·缺位按 False）。
    ar_te = any((g.get(nid) or {}).get("class_type") in AR_TE_CLASSES
                for nid in closure)
    return {"sampler": s, "refs": refs,
            "closure": sorted(closure, key=lambda x: (len(x), x)),
            "carve": sorted(carve, key=lambda x: (len(x), x)),
            "ar_te": bool(ar_te)}


def cond_stale(g, rec):
    """cond 侧失效腿（TSPLIT 票·与 cut_payload_stale 同族形制）：现形
    cond_split_info 与配方所记 cond 面真值或 closure/carve 面值集不等＝
    该配方不回放→落 derive→store 同 sig 覆写（判据演出自愈＝实弹直证：
    纠缠判据收紧后旧 cond 配方若不放回，白跑一条 T 腿才落兜底）。
    判定＝纯图分析对拍（微秒级），零扫盘零语义。"""
    rc = rec.get("cond")
    s = (rc or {}).get("sampler") or (rec.get("_diag") or {}).get("sampler")
    if s is None or str(s) not in g:
        return False
    cur = cond_split_info(g, s)
    if bool(cur) != bool(rc):
        return True
    if cur and rc:
        # TE-SM-ADAPT v3 §二-2：对拍含 ar_te（缺位按 False＝存量配方
        # 无 ar_te 键时与现形 False 恒等防抖动；现形 True × 存量缺位 → True
        # 自愈覆写，AR 配方零误直通）。
        if (sorted(cur["closure"]) != sorted(rc.get("closure") or [])
                or sorted(cur["carve"]) != sorted(rc.get("carve") or [])
                or bool(cur.get("ar_te")) != bool(rc.get("ar_te"))):
            return True
    return False


def derive(g):
    """从任意图推导 Recipe（derive_probe.derive 在册语义运行面承接）；
    推导失败给出原因（原因＝内部诊断面文本·零入对外报文·边界约束④）。"""
    samplers = find_samplers(g)
    if not samplers:
        return None, "no-exec-sampler"
    if len(samplers) > 1:
        return None, "multi-sampler-cut-ambiguous"
    s = samplers[0]
    a_set = ancestors(g, s) | {s}
    b_core = descendants(g, s) - {s}          # 切点下游闭包（解码/封装）
    if not b_core:
        return None, "cut-has-no-downstream"
    # B 侧＝下游闭包＋其上游依赖（撞切点即止）。与 A 共享的装载节点两侧各自
    # 保留——等价于既有 split_graphs 的 {119,120,181,182} 双留＋DECODE_SIDE
    # 仅 B 的形态。
    b_keep = set(b_core)
    for n in b_core:
        b_keep |= ancestors(g, n, block={s})
    b_keep |= b_core
    # 选型＝推导值入参→纯家族表面值对拍（-7 §一.1 换代＋-5 AMEND 三信号面）
    cut_payload = detect_cut_payload(g, s)
    bridge = find_bridge(cut_payload)
    if bridge is None:
        # 无家族声明切点载荷型＝桥不可表达（票 §一.1）＝None＋内部诊断原因
        # （拒因面值 bridge-payload-incompatible 逐字零改·零入对外报文·
        # 约束④）→ resolve_recipe None→passthrough 兜底腿保全（现腿零动）。
        # 旧「derive 路点验闸」语义并入选型返回（票 §一.3 调用腿随动定形）。
        return None, "bridge-payload-incompatible"
    fam = CACHE_CLASSES[bridge]
    save_cls, load_cls = fam["save"], fam["load"]
    # A 图摘除清单＝仅 B 侧的节点（共享装载不摘）
    a_strip = sorted(b_keep - a_set, key=lambda x: (len(x), x))
    # 重接：所有吃切点输出的 B 侧输入线
    rewire = [{"node": d, "input": k, "index": oi}
              for d, k, oi in consumers_of(g, s) if str(d) in b_keep]
    cut_outputs = len(set(oi for _d, _k, oi in consumers_of(g, s)))
    cond = cond_split_info(g, s)
    # 介质剖面 / shape 一致性判定（TK-FEAT-MEDIAPROFILE-20261224-1 R2–R4）：
    # shape_cross_leg raise ShapeHardFail → 本函数不捕获，冒泡至 resolve_recipe
    # → 网关入口 run_split → worker 既有 except Exception 硬失败出口（不出
    # 配方、零提交、不走 passthrough / run_generic_ab·设计件 §5.2）。
    # medium None（表外类 / 无 shape 语义）→ 配方不写 shape 键（旧配方
    # 无 shape 键兼容语义逐字保全）；medium 非 None → 写 shape 字段
    # （disposition same_leg / scalar_return 闭集·hard_fail 不入配方）。
    medium, cross_edges, same_leg = shape_cross_leg(g, s, cond)
    shape = None
    if medium is not None:
        shape = {"medium": medium,
                 "disposition": "same_leg" if same_leg else "scalar_return",
                 "edges": cross_edges}
    # 接线缺陷判据 C1–C4（识别 only）：只入 _diag 内部诊断面，不改图、不
    # 影响 derive 返回值；与 shape 判定独立——hard_fail raise 前亦落盘前
    # 无机会记 diag（异常携带 edges 归因面，run_split 捕获后由 worker 入行）。
    defect_codes = wiring_defect(g, s)
    recipe = {
        "recipe_version": RECIPE_VERSION,
        "cond": cond,                  # 三段腿侧桥面（None＝两腿现状保全）
        **({"shape": shape} if shape is not None else {}),
        "cut_payload": cut_payload,      # 面值字段入册（-5 §二·gate 比对右值）
        "a_strip": a_strip,
        "b_keep": sorted(b_keep, key=lambda x: (len(x), x)),
        "device_nodes": [],
        "save_id": "9001",
        "load_id": "9002",
        "cut": {"cut_node": str(s), "cut_index": 0,
                "save_class": save_cls, "save_input": "samples",
                "load_class": load_cls,
                "load_input": "cache_path" if bridge == "av" else "latent",
                "save_path_input": "cache_path" if bridge == "av"
                else "filename_prefix"},
        "rewire": rewire,
        "_diag": {"sampler": s, "sampler_class": g[s]["class_type"],
                  "A": len(a_set), "B": len(b_keep),
                  "bridge": bridge, "cut_fanout": cut_outputs,
                  "wiring_defects": defect_codes},
    }
    return recipe, "ok"


# ---------- 结构签名（编译面 split_cache.structure_signature 同算法） ----------

def structure_signature(graph):
    """拓扑签名：节点 ID + class_type + 连线（源节点,输出索引）。
    参数值一律不入签名（红线：签名零含参数值）。"""
    items = []
    for nid in sorted(graph, key=str):
        node = graph[nid]
        edges = []
        for k, v in sorted((node.get("inputs") or {}).items()):
            if isinstance(v, list) and len(v) >= 2:
                edges.append("%s<-%s:%s" % (k, v[0], v[1]))
        items.append("%s|%s|%s" % (nid, node.get("class_type", ""),
                                   ",".join(edges)))
    blob = "\n".join(items)
    return hashlib.sha256(blob.encode("utf-8")).hexdigest()[:16]


# ---------- 配方存取（文件固化·.work/split_recipes/ 单一落点） ----------

def recipes_dir():
    d = os.path.join(env.work_dir(), "split_recipes")
    os.makedirs(d, exist_ok=True)
    return d


def lookup(sig):
    """签名 → 配方（命中返回 dict，未命中/版本不合返回 None）。"""
    p = os.path.join(recipes_dir(), "%s.json" % sig)
    if not os.path.exists(p):
        return None
    try:
        rec = json.load(open(p, encoding="utf-8"))
    except Exception:
        return None
    if rec.get("recipe_version") != RECIPE_VERSION:
        return None
    return rec


# ---------- 配方的确定性回放（split_cache apply_a/apply_b 语义承接） ----------

def _strip(graph, ids):
    g = copy.deepcopy(graph)
    gone = set(map(str, ids))
    for nid in ids:
        g.pop(str(nid), None)
    for node in g.values():
        ins = node.get("inputs") or {}
        for k, v in list(ins.items()):
            if isinstance(v, list) and v and str(v[0]) in gone:
                ins.pop(k, None)
    return g


# ---------- 架构分档节点类名按目标宿主架构改写（TK-F-20261128-6 §一） ----------

# 后缀族机械辨认＝票面字面正则族 `^.*SM\d{2,3}$`（前缀基名段含尾缀 SM 字面＋
# 2~3 位架构数字段）；改写＝纯后缀字面机械面（与 _family 面值反查同族·边界
# 约束①＝零业务语义解析·零存在性点验·零 object_info 对拍——存在性判定需读
# 目标实例面＝13:0x 明令禁域·有意不做＝票 §三 登记界）。改写只触段图提交体
# ＝网关内部面（零对外报文新增·11:4x-a 消费者面无感律）；落层＝DiT 腿提交前
# 每运行面动作，不落配方体（配方签名面零扰动·票 §一 红线沿册）。
_ARCH_SUFFIX_RE = re.compile(r"^(.*SM)(\d{2,3})$")


def rewrite_arch_suffix(graph, sm):
    r"""架构分档节点 class_type 按目标 DiT 宿主声明架构改写家族后缀（具名纯
    函数·票 §一 建议名沿用）。sm＝probe 编译面小写 sm 前缀键值面值（形如
    sm89/sm120·bench_gateway.py L85 先例形制）；改写＝前缀基名＋"SM"+数字段
    ＝与包注册类名面值逐字对得上；后缀已等值＝该节点零触（恒等改写＝字节零
    变化）；sm 缺位/空/不合面值形制（非 ^sm\d{2,3}$）＝整图原样返回＝现状保全
    （缺位不造律）。输入图零突变（零触节点原对象引用·改写节点 deepcopy·
    无任何改写＝原图直返）。"""
    if not isinstance(sm, str):
        return graph
    m = re.match(r"^sm(\d{2,3})$", sm)
    if not m:
        return graph                        # 缺位/不合形＝不改写＝现状保全
    digits = m.group(1)
    out = {}
    changed = False
    for nid, node in graph.items():
        ct = node.get("class_type", "") if isinstance(node, dict) else ""
        mm = _ARCH_SUFFIX_RE.match(ct)
        if mm is not None and mm.group(2) != digits:
            n2 = copy.deepcopy(node)
            n2["class_type"] = mm.group(1) + digits
            out[nid] = n2
            changed = True
        else:
            out[nid] = node                 # 零触＝原对象引用（字节面零变化）
    return out if changed else graph


def apply_a(graph, recipe, cache_path):
    """A/采样图：摘解码侧＋注入 save-cache 节点吃切点。"""
    r = recipe["cut"]
    g = _strip(graph, recipe.get("a_strip") or [])
    g[recipe["save_id"]] = {
        "class_type": r["save_class"],
        "inputs": {r["save_input"]: [str(r["cut_node"]), r["cut_index"]],
                   r.get("save_path_input", "cache_path"): cache_path},
        "_meta": {"title": "A: save latent cache"},
    }
    return g


def apply_b(graph, recipe, cache_path):
    """B/解码图：保留白名单＋注入 load-cache 节点＋按 rewire 重接。"""
    keep = set(map(str, recipe.get("b_keep") or []))
    g = {k: copy.deepcopy(v) for k, v in graph.items() if str(k) in keep}
    for nid in recipe.get("device_nodes", []):
        if str(nid) in g:
            g[str(nid)]["inputs"]["device"] = "gpu:0"
    r = recipe["cut"]
    g[recipe["load_id"]] = {
        "class_type": r["load_class"],
        "inputs": {r.get("load_input", "cache_path"): cache_path},
        "_meta": {"title": "B: load latent cache"},
    }
    for e in recipe.get("rewire", []):
        nid = str(e["node"])
        if nid in g:
            g[nid]["inputs"][e["input"]] = [recipe["load_id"],
                                            e.get("index", 0)]
    return g


def apply_cond_t(graph, recipe, prefix_pos, prefix_neg):
    """T 腿图（三段腿·纯函数）＝cond 闭包子树（与 A 腿保留面逐字节同构，
    上游实例缓存热态跨腿复用）＋SaveConditioning 注入（每 ref 一枚，吃
    [源节点, 输出索引] 面值；filename_prefix＝推定名律恰一处自定名）。
    recipe 无 cond 面/闭包缺位＝None＝调用方落两腿现状腿（缺位不猜）。"""
    cond = recipe.get("cond")
    if not cond:
        return None
    closure = set(map(str, cond.get("closure") or []))
    g = {k: copy.deepcopy(v) for k, v in graph.items() if str(k) in closure}
    for i, (key, src) in enumerate(sorted((cond.get("refs") or {}).items())):
        nid = "910%d" % (i + 1)
        g[nid] = {"class_type": COND_BRIDGE["save"],
                  "inputs": {COND_BRIDGE["save_input"]: [str(src[0]), src[1]],
                             COND_BRIDGE["save_path_input"]:
                             prefix_neg if key == "negative" else prefix_pos},
                  "_meta": {"title": "T: save %s cond" % key}}
    return g


def apply_cond_d(graph, recipe, emb_names):
    """D 腿手术（三段腿·纯函数·在 apply_a 产物上叠）：摘 cond 闭包＋
    ConditioningLoader 按名回填＋采样器 ref 入边重接线。emb_names＝
    {键: embeddings 面值文件名}（推定名＝网关自定名镜像，禁扫盘）。
    重接线后任何残留吃闭包节点的入边由 _strip 语义自动摘除。"""
    cond = recipe.get("cond")
    if not cond:
        return None
    # 摘除集＝carve（closure 减去共享装载——共享装载居 D 保留面双留，沿
    # A/B 共享装载双留先例；旧配方无 carve 键＝缺省全裁＝保守语义）
    g = _strip(graph, cond.get("carve", cond.get("closure")) or [])
    s = str(cond.get("sampler"))
    for i, (key, _src) in enumerate(sorted((cond.get("refs") or {}).items())):
        nid = "911%d" % (i + 1)
        g[nid] = {"class_type": COND_BRIDGE["load"],
                  "inputs": {COND_BRIDGE["load_input"]:
                             str(emb_names.get(key, ""))},
                  "_meta": {"title": "D: load %s cond" % key}}
        if s in g:
            g[s]["inputs"][key] = [nid, 0]
    return g


def validate_quiet(g):
    """零悬空引用检查（split_graphs.validate 语义镜像·静默形：返回坏引用
    清单而非 SystemExit——校验拒＝兜底腿，不中断进程）。"""
    ids = set(g)
    bad = []
    for nid, node in g.items():
        for k, v in (node.get("inputs") or {}).items():
            if isinstance(v, list) and len(v) >= 2 and str(v[0]) not in ids:
                bad.append("%s.%s->%s" % (nid, k, v[0]))
    return bad


def cond_replayable(graph, recipe):
    """三段腿侧桥静态门（TSPLIT 票·只紧不松）：无 cond 面＝恒真（两腿
    现状语义逐字保全）；有 cond 面＝T/D 两图零悬空才允许该配方走三段。"""
    if not recipe.get("cond"):
        return True
    try:
        tg = apply_cond_t(graph, recipe, "<probe>", "<probe>")
        dg = apply_cond_d(apply_a(graph, recipe, "<probe>"), recipe,
                          {"positive": "p.safetensors",
                           "negative": "n.safetensors"})
    except Exception:
        return False
    return (tg is not None and dg is not None
            and not validate_quiet(tg) and not validate_quiet(dg))


def replayable(graph, recipe):
    """静态校验门（federation §五 ④：A/B 图零悬空引用才允许回放/入缓存）。
    门＝存在性机械证面：任何来源（缓存命中含手工固化、推导新产出）的配方
    都必须过门，不过＝该配方不回放＝调用方落提交态中性兜底。
    TSPLIT 换代＝门扩 cond 侧（cond_replayable·无 cond 面恒真＝零扰动）。"""
    if not isinstance(recipe, dict) or "cut" not in recipe:
        return False
    try:
        a = apply_a(graph, recipe, "<probe>")
        b = apply_b(graph, recipe, "<probe>")
    except Exception:
        return False
    return (not validate_quiet(a) and not validate_quiet(b)
            and cond_replayable(graph, recipe))


def store(sig, recipe, graph):
    """校验门后入缓存：先对原图回放 A/B 并零悬空校验，过门才落盘
    （tmp＋os.replace 原子形制·split_cache.store 同源）。"""
    if not replayable(graph, recipe):
        return False
    recipe = dict(recipe)
    recipe["source"] = recipe.get("source", "runtime:derive")
    recipe["sig"] = sig
    p = os.path.join(recipes_dir(), "%s.json" % sig)
    tmp = p + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(recipe, f, ensure_ascii=False, indent=1)
    os.replace(tmp, p)
    return True


# ---------- 判定态／提交态入口（D-2 两态分离） ----------

def classify(graph):
    """判定态（h_prompt 提交时刻消费·rev2 D-2）：结构判定命中＝执行采样器
    在场（EXEC_SAMPLERS 同族口径·采样器工厂除外）＋切点推导可达
    （采样器有下游消费段·切点唯一）⇒ "split"；出界族（无执行采样器＝结构
    判定不可表达）⇒ "passthrough"（两态同值）。kind 只落诊断面 jobs 现键内
    ＝消费者面无感律（11:4x-a）。"""
    if not isinstance(graph, dict) or not graph:
        return "passthrough"
    samplers = find_samplers(graph)
    if len(samplers) != 1:
        return "passthrough"
    cut = samplers[0]
    if not (descendants(graph, cut) - {cut}):
        return "passthrough"
    return "split"


def h3_markers_in(graph):
    """H3 签名快速通道别名查找（已登记拆法的 H3 模板锚字面·仅参与配方注册
    查找，不再是闸）。"""
    return all(k in graph for k in H3_MARKER_ANCHORS)


def resolve_recipe(graph):
    """提交态（执行面·FR-01 链 ①→③＋校验门）：
    ①签名命中缓存→过零悬空门→回放；②未命中→规则推导；
    ③推导产出→过门→固化入 .work/split_recipes/；
    ④任何环节 miss／校验不过→None＝调用方走整图 passthrough 兜底
    （识别失败不升级错误、不申报「不认识」、不向消费方索取补充信息）。"""
    sig = structure_signature(graph)
    rec = lookup(sig)
    if rec is not None:
        # 命中路前置失效腿（-5 AMEND 修订注②·判定居 payload_gate/replayable
        # 两现腿之前）：现形推导值 vs 配方所记 cut_payload 字面不等＝该配方
        # 不回放→落下方 derive→store 同 sig 覆写（沿 eb9af024 自然替换先例
        # 同款形制·os.replace 原子·零第二清理面）。三枚受影响签名
        # （i2v/i2v_continuation/t2i 现册 img 配方）经此路换代＝覆写后
        # cut_payload 面值入册＝结构性防同族再固化。受控偏离登记（沿 -7
        # §一.3 同款·回执随链）＝本分支触 resolve_recipe 本体，与票 §三
        # 「零触清单」措辞互斥＝设计 §四注记② 明示写面仍 split_rules＋tests。
        if cut_payload_stale(graph, rec) or cond_stale(graph, rec):
            pass                        # 失效腿＝不回放→落下方 derive 覆写
        # 缓存命中路前置点验（§一.3 两路共用闸·落点择一＝本处）：配方
        # cut.save_class 面值反查家族表——家族缺位或载荷型不合＝不回放。
        # 毒配方可经固化面/手工面在册（现势 eb9af024… bridge=av 活例）＝
        # 闸在回放前拦截＝不落删自失效（§一.4·零第二清理面）。
        elif not payload_gate(rec):
            # 载荷选型闸拒＝该配方不回放（内部诊断零外报）。毒配方处置＝
            # TK-F-20261128-7 §一.3/§四-1 定形：不落删、零清理面，落下方
            # derive 新选型腿→store 同 sig 覆写（os.replace 原子形制在册）
            # ＝合法新配方自然替换旧配方（非删除工序）。derive 路无候选时
            # 仍 None→passthrough 兜底（现腿零动·拒因面值零改）。
            # 受控偏离登记（回执随链）＝本分支触 resolve_recipe 本体，与
            # 票 §一.3「resolve_recipe 字节零触」条款互斥（票 §一.3/§三 F-9/
            # §四-1＋QA 签审点3-5 覆写预期同段并存＝候裁已呈主理·沿 (b) 落）。
            pass
        elif replayable(graph, rec):
            return rec
        else:
            return None                 # 缓存面手工/陈旧违例配方＝不回放·兜底
    rec, _why = derive(graph)
    if rec is None:
        return None
    if not store(sig, rec, graph):
        return None
    return rec
