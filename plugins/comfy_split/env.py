# -*- coding: utf-8 -*-
"""路径与环境解析的兼容回落源（portable 层·C1 内核未就位时的回落面）。

权威面指认＝环境/机器事实权威源＝C1 内核环境事实档案＋报文 envelope
（backend-plugin/v0 §一 env_profile_deps＋骨架 Q5 甲在册）；本件定性＝
「C1 内核未就位时的兼容回落源」＝冷读语义（进程起跑一次性解析＝模块级常量）
原样保留，热读律只辖 config 键侧不触本层（JQ5 沿册）。
硬编码禁止出现在其它脚本里（回落层仍禁第二源＝降级≠散化）。解析优先级：
  1. 环境变量 COMFY_ROOT / GATEWAY_WORK
  2. gateway_profile.json 里的 comfy_root / 脚本所在目录
所有脚本 import 本模块拿 comfy_root、comfy_out、embeds、workflow_template、输出目录。
仓根唯一运行工件目录 = .work/（运行时生成，不入版本库；点前缀=非代码杂物面）。
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))          # plugins/comfy_split/
ROOT = os.path.dirname(HERE)                                # plugins/
REPO_ROOT = os.path.dirname(ROOT)  # TK-STRUCT-PLUGINS-HOIST-20261230-1：
# plugins/ 提升平级后缺省落点自 HERE 一级上溯至仓根（HERE 实义
# plugins/comfy_split/，ROOT＝plugins/，dirname 一级＝仓根）——取代
# TK-MAINT-DATA-SEMANTIC-SPLIT-20261225-1 两级上溯口径（gateway/ 一级已
# 退役）；PROFILE_PATH/work_dir() 缺省改指 REPO_ROOT，注入面 setdefault
# 恒注入不受影响。PROFILE_PATH 缺省的 data/ 一级随 data/ 分流消亡删除
# （TK-STRUCT-DATA-DISSOLVE-20261230-1：本机档案落仓根，与 config.json 并列）。
PROFILE_PATH = os.environ.get(
    "GATEWAY_PROFILE", os.path.join(REPO_ROOT, "gateway_profile.json"))
# blade 4-C（TK-A-20261124-6 S3）：机器角色档位表（契约 §5.3 yaml 层）取档
# 语义照 PROFILE_PATH 先例逐字——GATEWAY_TIERS 环境变量优先→缺省
# gateway/gateway_tiers.yaml（HERE 现成件，禁仓根字面）。
TIERS_PATH = os.environ.get(
    "GATEWAY_TIERS", os.path.join(HERE, "gateway_tiers.yaml"))
# TK-RAM-20261201-32：资源安全线配置单（裁决面投影·git-tracked）取档
# 语义照 TIERS_PATH 先例逐字——GATEWAY_SAFETY_LINES 环境变量优先→缺省
# gateway/gateway_safety_lines.yaml（HERE 现成件，禁仓根字面）。
SAFETY_LINES_PATH = os.environ.get(
    "GATEWAY_SAFETY_LINES", os.path.join(HERE, "gateway_safety_lines.yaml"))
# TK-ARCH-20261202-2：权重族册（准入白名单真源·git-tracked）取档
# 语义照 TIERS_PATH 先例逐字——GATEWAY_WEIGHTS 环境变量优先→缺省
# plugins/comfy_split/mmd_weights.yaml（HERE 现成件，禁仓根字面；
# TK-MAINT-MMDWEIGHTS-RENAME-20261222-1 改名＋原注路径失准随刀勘正）。
WEIGHTS_PATH = os.environ.get(
    "GATEWAY_WEIGHTS", os.path.join(HERE, "mmd_weights.yaml"))


def _tier_window_s():
    """blade 4-C：switch 换代后的端口层观察窗（秒）。缺省 120＝票内定值；
    GATEWAY_TIER_WINDOW_S env 键＝自靶缩时口径（rev3 M-2 定形），语义不变：
    端口 TCP 起判据的等待上限，不是模型就绪判据（§三 d 项）。"""
    try:
        v = int(os.environ.get("GATEWAY_TIER_WINDOW_S") or 120)
    except (TypeError, ValueError):
        return 120
    return v if v > 0 else 120


TIER_WINDOW_S = _tier_window_s()


def _profile_raw():
    """只读档案原文（不做指纹校验——校验属 profile.load 的职责）。"""
    try:
        return json.load(open(PROFILE_PATH, encoding="utf-8"))
    except Exception:
        return {}


def comfy_root():
    """ComfyUI 安装根目录。probe 编译时写入档案；环境变量可覆盖。"""
    r = os.environ.get("COMFY_ROOT")
    if r:
        return r
    p = _profile_raw().get("comfy_root")
    if p:
        return p
    raise RuntimeError(
        "找不到 ComfyUI 根目录：设环境变量 COMFY_ROOT，"
        "或运行 python probe_gateway.py --comfy-root <ComfyUI安装目录>")


def workflow_template():
    """base 工作流模板 JSON（网关的真实提交图来源）。"""
    t = os.environ.get("GATEWAY_WF")
    if t:
        return t
    t = _profile_raw().get("workflow_template")
    if t:
        return t
    return os.path.join(comfy_root(), "custom_nodes", "ComfyUI-Roundabout",
                        "workflows.local", "video_minimax_h3.json")


def comfy_out():
    return os.path.join(comfy_root(), "output")


def comfy_input():
    """input 根目录（TK-F-20261126-4 §二.3 落点解析行·沿 comfy_out 形制）：
    LoadLatent 枚举面＝本目录一层 os.listdir 非递归（nodes.py INPUT_TYPES
    现读）；img 桥搬运落点＝本根平铺文件名（枚举面值直给）。"""
    return os.path.join(comfy_root(), "input")


def embeds():
    return os.path.join(comfy_root(), "models", "embeddings")


def work_dir():
    """运行工件目录（bench_out 基准输出、facade_cache 桥缓存、split_recipes 配方库）。"""
    d = os.environ.get("GATEWAY_WORK") or os.path.join(REPO_ROOT, ".work")
    os.makedirs(d, exist_ok=True)
    return d


def bin_dir():
    d = os.path.join(work_dir(), "bench_out")   # 标准化性能基准输出（流水/矩阵跑片与结果 JSON）
    os.makedirs(d, exist_ok=True)
    return d


def ffmpeg():
    return os.environ.get("FFMPEG", "ffmpeg")


def ffprobe():
    return os.environ.get("FFPROBE", "ffprobe")


# ---- TK-UNIGW-20261213-P3-ENV B2 具名交接缝（刀⑤内核接入腿在此接缝）----
# 回落语义三句真源＝票 §五-2：authority()=="c1-kernel" 且档案过 F-4 族形状
# 预检＋指纹校验（last-good 保旧沿册）才以 C1 档案/envelope 为权威源；内核面
# 缺位/指纹不合/闭集漂移＝fail-open 降格回落本层不阻塞服务。本刀＝只立缝
# 不接线（零消费者＝行为零变）；缝形制白纸裁定＝只准常量＋最小读腿＝缝内
# 禁 config 读／禁 IO／禁新 import（本件 import 面恒等 json/os 两枚）；C1 档案
# 消费形制＝候裁①（C1 侧口径，本层不预设）。
ENV_AUTHORITY = "env-fallback"


def authority():
    return ENV_AUTHORITY


if __name__ == "__main__":
    print("comfy_root      :", comfy_root())
    print("workflow_template:", workflow_template())
    print("comfy_out       :", comfy_out())
    print("embeds          :", embeds())
    print("work_dir        :", work_dir())
