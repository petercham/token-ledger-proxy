# -*- coding: utf-8 -*-
"""gateway_profile.json 装载器 + 指纹校验（毫秒级）。

网关/流水脚本 import 本模块拿 A/B 的 URL 与水位线，不再硬编码。
校验三分层（TK-ARCH-20261202-2 设计 §1.1·修订后现势）：
- 形状/硬律层（JSON 可解析＋hosts/doors 形状＋环回律＋gpus/ram 键在位）
  ＝失配整拒语义不变（ProfileError）；
- 机型指纹层（GPU uuid 集／RAM 总量／ComfyUI 版本）＝漂移降格：
  load_full() 收进 drifts 列表返回（路由面照常服务＝事故不再等重编译），
  load() 兼容包装＝drifts 非空仍抛（脚本/矩阵面拒过期档合理）；
- 清单面 model_manifest：案 b 单真源（设计 §6.2）＝全面迁出档案指纹域
  （校验面不再比对；档案段＝probe 派生缓存只读展示＝其漂移不入 drifts）。
指纹/机型变化的人工换代通道＝重跑 probe_gateway.py（见 GATEWAY_POLICY.md 轴四）。
"""
import json
import os

import env

PROFILE = env.PROFILE_PATH


class ProfileError(RuntimeError):
    pass


def _check_host_loopback(h):
    """loopback check per federation sec.3: url must be 127.0.0.1-bound;
    listen (if present) must be 127.0.0.1; else rerun probe_gateway.py."""
    url = h.get("url", "")
    if not url.startswith("http://127.0.0.1"):
        raise ProfileError("宿主 %s 的 url 非环回（%s）——重跑 probe_gateway.py"
                           % (h.get("name"), url))
    listen = h.get("listen")
    if listen is not None and listen != "127.0.0.1":
        raise ProfileError("宿主 %s 的 listen=%s 非 127.0.0.1——重跑 probe_gateway.py"
                           % (h.get("name"), listen))


def _check_loopback_binding(prof):
    """hosts + layouts override dicts all pass the loopback check."""
    for h in list(prof.get("hosts", [])) + [
            it for items in prof.get("layouts", {}).values()
            for it in items if isinstance(it, dict)]:
        _check_host_loopback(h)


def _live_fingerprint_bits():
    """只采便宜部分：GPU UUID 列表 + RAM + ComfyUI 版本。
    模型清单用大小快速核对（整份摘要在 probe 里做，这里只比 size 集合，避免每次读 1MB×N）。"""
    import ctypes
    import subprocess
    out = subprocess.run(["nvidia-smi", "--query-gpu=uuid", "--format=csv,noheader"],
                         capture_output=True, text=True).stdout
    uuids = ",".join(sorted(l.strip() for l in out.strip().splitlines()))

    class X(ctypes.Structure):
        _fields_ = [("dwLength", ctypes.c_uint32),
                    ("dwMemoryLoad", ctypes.c_uint32),
                    ("ullTotalPhys", ctypes.c_uint64),
                    ("ullAvailPhys", ctypes.c_uint64),
                    ("ullTotalPageFile", ctypes.c_uint64),
                    ("ullAvailPageFile", ctypes.c_uint64),
                    ("ullTotalVirtual", ctypes.c_uint64),
                    ("ullAvailVirtual", ctypes.c_uint64),
                    ("ullAvailExtendedVirtual", ctypes.c_uint64)]
    x = X()
    x.dwLength = ctypes.sizeof(X)
    ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(x))
    ram = round(x.ullTotalPhys / 2**30, 1)

    try:
        ns = {}
        exec(open(os.path.join(env.comfy_root(), "comfyui_version.py"),
                  encoding="utf-8").read(), ns)
        ver = ns["__version__"]
    except Exception:
        ver = "unknown"
    return uuids, ram, ver


def load_full(check=True):
    """TK-ARCH-20261202-2 分面装载：returns (prof, drifts).

    形状/硬律层（JSON 解析＋_check_loopback_binding 环回律现位逐字节沿册＋
    指纹计算前提键在位）＝失配照旧抛 ProfileError（整拒语义不变＝安全面不松）。
    机型指纹层（GPU uuid/RAM/版本）＝漂移不再抛：逐枚归因文案收进
    drifts: list[str] 随 prof 返回（路由拓扑面即时生效＝12-02 事故链退役）。
    清单面 model_manifest（案 b 单真源＝设计 §6.2）＝已迁出指纹域：校验面
    不再比对盘上 size 集合，档案段＝probe 派生缓存只读展示（存在即展示、
    不参与硬校验）＝其差异自此不入 drifts（drifts 只含机型指纹层）。
    check=False＝零校验原样返回（drifts 恒空）。
    """
    if not os.path.exists(PROFILE):
        raise ProfileError(
            f"缺环境档案 {PROFILE}。先人工运行: python probe_gateway.py")
    prof = json.load(open(PROFILE, encoding="utf-8"))
    if not check:
        return prof, []
    _check_loopback_binding(prof)      # 硬律层：现位沿册，失配整拒不降级
    drifts = []
    try:
        uuids, ram, ver = _live_fingerprint_bits()
    except Exception as exc:
        # 指纹采集本身失败（nvidia-smi 缺席等）＝机型面不可判＝降格读数
        # 归因入册（路由面照常服务；形状层已过关＝档案可用面成立）
        return prof, ["机型指纹采集失败: %s" % str(exc)[:200]]
    if prof["gpus"]:
        want = ",".join(sorted(g["uuid"] for g in prof["gpus"]))
        if want != uuids:
            drifts.append("GPU 清单与档案不符（加/换过卡？）——重跑 probe_gateway.py")
    if abs(prof["ram_total_gb"] - ram) > 0.5:
        drifts.append(f"RAM 总量变了（档案 {prof['ram_total_gb']} vs 当下 {ram}）——重跑 probe_gateway.py")
    if prof.get("comfyui_version") not in (None, ver):
        drifts.append(f"ComfyUI 版本变了（档案 {prof['comfyui_version']} vs 当下 {ver}）——重跑 probe_gateway.py（k 表可能失效）")
    return prof, drifts


def load(check=True):
    """返回 profile dict。兼容律（票 §二 API 兼容律·逐字节语义保持）：
    = load_full＋drifts 非空即抛（四消费脚本 pipe3/pipe3_matrix/cond_split/
    stage_timing 零随动＝脚本/矩阵面拒绝过期档合理，非路由面）。
    清单差异随案 b 不再入 drifts（清单已非档案指纹）＝仅机型指纹漂移触发。
    """
    prof, drifts = load_full(check)
    if drifts:
        raise ProfileError("; ".join(drifts) + "（load_full() 可分面取档）")
    return prof


def urls(prof=None):
    prof = prof or load()
    return {h["name"]: h["url"] for h in prof["hosts"]}


def layout(prof, name):
    """按布局名解析宿主全量定义（surge 里字符串项引用 hosts 表，dict 项为覆盖新增宿主）。"""
    by_name = {h["name"]: h for h in prof["hosts"]}
    out = []
    for item in prof.get("layouts", {}).get(name, []):
        out.append(by_name[item] if isinstance(item, str) else item)
    return out


def surge_ok(prof):
    """实时判据：目标卡显存占用低于档案 surge_gate 阈值 → 可选 surge 布局。"""
    import subprocess
    gate = prof.get("surge_gate")
    if not gate:
        return False
    out = subprocess.run(
        ["nvidia-smi", "--query-gpu=name,memory.used", "--format=csv,noheader,nounits"],
        capture_output=True, text=True).stdout
    for line in out.strip().splitlines():
        name, used = [x.strip() for x in line.split(",")]
        if gate["gpu_name_hint"] in name:
            return float(used) / 1024 < (
                next((g["vram_mib"] for g in prof["gpus"]
                      if gate["gpu_name_hint"] in g["name"]), 0) / 1024
                - gate["vram_free_above_gb"])
    return False


if __name__ == "__main__":
    p = load()
    print("profile ok:", p["fingerprint"], "built", p["built_at"])
    print("urls:", urls(p), " ram_free_th:", p["ram_free_th"])
    print("k_table:", p["k_table"])
