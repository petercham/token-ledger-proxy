# -*- coding: utf-8 -*-
"""media_profile.py — 介质剖面静态登记表（TK-FEAT-MEDIAPROFILE-20261224-1 R1）.

真源＝设计件 .collab/architect/设计-介质剖面-20261224.md §2.4（类闭集复核表）
＋§4.1 判据（schema 字段·零读参数值）＋§4.2 剖面登记表（介质分组视图）。

三机制分层（设计件 §三）：剖面只做静态判定（类→medium/shape_params/时间轴
单位）——桥（CACHE_CLASSES/detect_cut_payload）与标量回传各自独立，剖面
判 medium 不反向改写 cut_payload、cut_payload 判 av 不反向推断 medium。

判据律（§4.1 / 票 R2·P1）：判定只看键集（入参 schema 字段名），类名只作
登记键、不参与判定；profile_for_class 查表后委托 profile_for_keys，禁用类
名字符串后缀判据。本模块零读参数值、零 mutation、零 IO。

类闭集（§2.4 / P11）：21 类入剖面登记 medium（image 8 + video 6 + audio 6
+ av 1）+ 2 类表外登记 None（EmptyLatentHunyuan3Dv2 / EmptyTrellis2LatentStructure）
+ 4 类自产自洽（MiniMaxH3ImageToVideo / MiniMaxH3ReferenceToVideo /
MiniMaxH3UnifiedToVideo → av；LTXVImgToVideo → video；self_contained=True）。
未登记一切类（含 LTXVImgToVideoInplace、未来新类）→ 判定返回 None。

每条登记字段钉死：
  medium        ∈ {"image","video","audio","av"}；表外两类为 None
  shape_params  空间轴 / 时间轴字段名元组（不含 batch_size——批轴由调用侧
                按设计件 §6.6 统一并入 shape_params ∪ {batch_size} 遍历）
  time_unit     时间轴单位字面（image 类为 None）
  self_contained 自产自洽类为 True（shape 与 cond 同节点，不进跨腿判定）；
                空 latent 类缺省 False
附加轴（非介质、不进判据）：QwenImageLayered 的 layers、StableCascade 的
compression、LTXVEmptyLatentAudio 的 audio_vae——登记于注释面，不入
shape_params。
"""
# 空间轴字段（§4.1 判据①②：width 与 height 同时在 schema 方构成空间轴）
SPATIAL_KEYS = ("width", "height")
# 时间轴字段（§4.1 判据①③：任一在 schema 即构成时间轴；保留 duration 与
# 单 length 判 audio 分支＝前瞻字段 §6.4 已定案）
TEMPORAL_KEYS = ("length", "seconds", "duration", "frames_number")
# 批轴字段（§6.6：批轴而非介质物理属性；连线形态同样存在跨腿风险，判定遍历
# 按 shape_params ∪ {batch_size} 统一并入——本模块只登记键名，不参与介质判定）
BATCH_KEY = "batch_size"
# TE 侧声明型时长入参键（§5.3 判据 C2/C3：TE 节点有 duration/max_duration
# 入参（非输出）与空 latent shape 字面量的对照面）
TE_DURATION_KEYS = ("duration", "max_duration")

# 类 → 剖面登记（键序＝设计件 §2.4 复核表序）
PROFILE = {
    # ---- image 8（§2.4 / §4.2）----
    "EmptyLatentImage": {
        "medium": "image", "shape_params": ("width", "height"),
        "time_unit": None, "self_contained": False},
    "EmptyFlux2LatentImage": {
        "medium": "image", "shape_params": ("width", "height"),
        "time_unit": None, "self_contained": False},
    "EmptySD3LatentImage": {
        "medium": "image", "shape_params": ("width", "height"),
        "time_unit": None, "self_contained": False},
    "EmptyHunyuanImageLatent": {
        "medium": "image", "shape_params": ("width", "height"),
        "time_unit": None, "self_contained": False},
    "EmptyChromaRadianceLatentImage": {
        "medium": "image", "shape_params": ("width", "height"),
        "time_unit": None, "self_contained": False},
    "EmptyHiDreamO1LatentImage": {
        "medium": "image", "shape_params": ("width", "height"),
        "time_unit": None, "self_contained": False},
    "EmptyQwenImageLayeredLatentImage": {  # layers 附加轴（介质外，不进判据）
        "medium": "image", "shape_params": ("width", "height"),
        "time_unit": None, "self_contained": False},
    "StableCascade_EmptyLatentImage": {  # compression 附加轴（介质外，不进判据）
        "medium": "image", "shape_params": ("width", "height"),
        "time_unit": None, "self_contained": False},
    # ---- video 6（§2.4 / §4.2：时间轴单位＝帧）----
    "EmptyLTXVLatentVideo": {
        "medium": "video", "shape_params": ("width", "height", "length"),
        "time_unit": "帧", "self_contained": False},
    "EmptyCosmosLatentVideo": {
        "medium": "video", "shape_params": ("width", "height", "length"),
        "time_unit": "帧", "self_contained": False},
    "EmptyHunyuanLatentVideo": {
        "medium": "video", "shape_params": ("width", "height", "length"),
        "time_unit": "帧", "self_contained": False},
    "EmptyHunyuanVideo15Latent": {
        "medium": "video", "shape_params": ("width", "height", "length"),
        "time_unit": "帧", "self_contained": False},
    "EmptyMochiLatentVideo": {
        "medium": "video", "shape_params": ("width", "height", "length"),
        "time_unit": "帧", "self_contained": False},
    "EmptyARVideoLatent": {
        "medium": "video", "shape_params": ("width", "height", "length"),
        "time_unit": "帧", "self_contained": False},
    # ---- audio 6（§2.4 / §4.2：时间轴单位＝秒，LTXV 例外＝帧＋帧率）----
    "EmptyMiniMaxMusic3LatentAudio": {
        "medium": "audio", "shape_params": ("seconds",),
        "time_unit": "秒", "self_contained": False},
    "EmptyLatentAudio": {
        "medium": "audio", "shape_params": ("seconds",),
        "time_unit": "秒", "self_contained": False},
    "EmptyAceStepLatentAudio": {
        "medium": "audio", "shape_params": ("seconds",),
        "time_unit": "秒", "self_contained": False},
    "EmptyAceStep1.5LatentAudio": {  # 宿主现读 nodes_ace.py:87 类名带点
        # （设计件 §2.4 表记 EmptyAceStep15LatentAudio·现读为准·回流件登记）
        "medium": "audio", "shape_params": ("seconds",),
        "time_unit": "秒", "self_contained": False},
    "EmptyYuE2LatentAudio": {
        "medium": "audio", "shape_params": ("seconds",),
        "time_unit": "秒", "self_contained": False},
    "LTXVEmptyLatentAudio": {  # 时间轴字段名为 frames_number/frame_rate（非
        # seconds/length）；audio_vae 为非标量配置（介质外，不进 shape_params）
        "medium": "audio", "shape_params": ("frames_number", "frame_rate"),
        "time_unit": "帧+帧率", "self_contained": False},
    # ---- av 1（§2.4 / §4.2：无 batch_size）----
    "EmptyMiniMaxH3LatentAV": {
        "medium": "av", "shape_params": ("width", "height", "length"),
        "time_unit": "帧（24 fps，17k+5 网格）", "self_contained": False},
    # ---- 表外 2（§2.4：无空间/时间轴字段 → medium None）----
    "EmptyLatentHunyuan3Dv2": {  # resolution 为 3D 结构分辨率，非介质物理属性
        "medium": None, "shape_params": (),
        "time_unit": None, "self_contained": False},
    "EmptyTrellis2LatentStructure": {  # 仅 batch_size，固定 (batch, 32, 16, 16, 16)
        "medium": None, "shape_params": (),
        "time_unit": None, "self_contained": False},
    # ---- 自产自洽 4（§2.4 末表 / §4.2：shape 与 cond 同节点）----
    "MiniMaxH3ImageToVideo": {
        "medium": "av", "shape_params": ("width", "height", "length"),
        "time_unit": "帧（24 fps，17k+5 网格）", "self_contained": True},
    "MiniMaxH3ReferenceToVideo": {
        "medium": "av", "shape_params": ("width", "height", "length"),
        "time_unit": "帧（24 fps，17k+5 网格）", "self_contained": True},
    "MiniMaxH3UnifiedToVideo": {
        "medium": "av", "shape_params": ("width", "height", "length"),
        "time_unit": "帧（24 fps，17k+5 网格）", "self_contained": True},
    "LTXVImgToVideo": {
        "medium": "video", "shape_params": ("width", "height", "length"),
        "time_unit": "帧", "self_contained": True},
}

# TE 标量输出登记表（设计件 §5.3 / 票 R4）：类 → 标量输出索引（声明式，
# 不以类名后缀猜）。首批登记：MiniMaxMusic3TextEncode 输出 1（seconds，
# nodes_minimax_music.py:41）；YuE2GenerateMusic 输出 1（seconds，
# nodes_yue2.py:63）。TextEncodeAceStepAudio15 仅单输出 conditioning、无
# 标量输出——不在表内（判据落 C2/C3）。
TE_SCALAR_OUTPUTS = {
    "MiniMaxMusic3TextEncode": 1,
    "YuE2GenerateMusic": 1,
}


def profile_for_keys(key_set):
    """键集 → medium 纯函数（设计件 §4.1·判定顺序自上而下命中即止）：

    1. width 与 height 同时在键集且任一时间轴字段亦在 → "av"（双轴）
    2. width 与 height 在键集、无时间轴字段 → "image"
    3. 时间轴字段在键集、无 width/height → "audio"
    4. 否则（仅 batch_size/resolution 等）→ None（表外）

    入参只看键集（字段名字面），零读参数值、零类名参与判定；batch_size 恒
    为批轴、不参与介质判定。"""
    keys = set(key_set)
    has_spatial = all(k in keys for k in SPATIAL_KEYS)
    has_temporal = any(k in keys for k in TEMPORAL_KEYS)
    if has_spatial and has_temporal:
        return "av"
    if has_spatial:
        return "image"
    if has_temporal:
        return "audio"
    return None


def profile_entry(class_type):
    """登记键查表：返回 PROFILE 条目（medium/shape_params/time_unit/
    self_contained）或未登记 → None。类名只作登记键，不参与判定。"""
    return PROFILE.get(class_type)


def profile_for_class(class_type):
    """类 → medium：登记键查表返回登记值（§2.4 逐类复核真源）。

    未登记类 → None。video 类键集（width/height/length）与 av 类键集
    相同——纯键集判据（profile_for_keys）无法分列 video/av（§4.1 规则①
    双轴 → av）；类级 medium 以 §2.4 登记为准（验收①逐项对 §2.4、验收②
    键集四例分别钉死两面）。类名只作登记键、不参与判定。"""
    entry = PROFILE.get(class_type)
    if entry is None:
        return None
    return entry.get("medium")
