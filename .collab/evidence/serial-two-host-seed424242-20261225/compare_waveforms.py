"""SERIAL-TWO-HOST-COMPARE 波形对比：2001 vs 1101 串行 seed 424242。

口径（与既有 13:47 调查一致）：
- 1 秒窗口逐窗归一化互相关（Pearson，单声道均值）+ 相对差 mean(|a-b|) / mean(|a|,|b|)
- 整体相关系数、全曲 RMS/峰值（公共前缀）
- 时长不同：按公共前缀对齐；超出部分单独报告（1101 尾段 RMS/峰值/能量占比）
工具链：宿主解释器 C:/Work/ComfyUI-cu130/python/python.exe（numpy 2.3.5）+ ffmpeg 解码 PCM。
"""
import json, subprocess, sys
import numpy as np

FFMPEG = r"C:/Work/AI-Service/ffmpeg/bin/ffmpeg.exe"
A = ".scratch/SERIAL-TWO-HOST-COMPARE-SEED424242-20261225/audio_2001_seed424242.flac"
B = ".scratch/SERIAL-TWO-HOST-COMPARE-SEED424242-20261225/audio_1101_seed424242.flac"
SR = 44100


def decode(path):
    raw = subprocess.run(
        [FFMPEG, "-v", "error", "-i", path, "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"],
        capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32).astype(np.float64)


def corr(x, y):
    x = x - x.mean(); y = y - y.mean()
    d = np.sqrt((x * x).sum() * (y * y).sum())
    return float((x * y).sum() / d) if d > 0 else 0.0


def stats(x):
    return {"rms": float(np.sqrt((x * x).mean())), "peak": float(np.abs(x).max()),
            "mean_abs": float(np.abs(x).mean())}


a, b = decode(A), decode(B)
n_common = min(len(a), len(b))
print(f"2001 samples={len(a)} dur={len(a)/SR:.3f}s | 1101 samples={len(b)} dur={len(b)/SR:.3f}s | common={n_common/SR:.3f}s")

windows = []
win = SR
for start in range(0, n_common, win):
    m = min(win, n_common - start)
    x = a[start:start + m]; y = b[start:start + m]
    rel = float(np.abs(x - y).mean() / ((np.abs(x).mean() + np.abs(y).mean()) / 2)) if (np.abs(x).mean() + np.abs(y).mean()) > 0 else 0.0
    windows.append({"start_s": start / SR, "end_s": (start + win) / SR,
                    "corr": round(corr(x, y), 6), "rel_diff": round(rel, 6),
                    "rms_2001": round(stats(x)["rms"], 6), "rms_1101": round(stats(y)["rms"], 6)})

overall_corr = corr(a[:n_common], b[:n_common])
rel_all = float(np.abs(a[:n_common] - b[:n_common]).mean() / ((np.abs(a[:n_common]).mean() + np.abs(b[:n_common]).mean()) / 2))
res = {
    "tool": "host python C:/Work/ComfyUI-cu130/python/python.exe numpy 2.3.5 + ffmpeg f32le decode mono 44100",
    "a_2001": {"path": A, "samples": int(len(a)), "duration_s": len(a) / SR, **stats(a)},
    "b_1101": {"path": B, "samples": int(len(b)), "duration_s": len(b) / SR, **stats(b)},
    "common_prefix_s": n_common / SR,
    "overall_corr_common": round(overall_corr, 6),
    "overall_rel_diff_common": round(rel_all, 6),
    "common_stats": {"2001": stats(a[:n_common]), "1101": stats(b[:n_common])},
    "windows_1s": windows,
    "excess": ({"host": "1101", "start_s": n_common / SR, "end_s": len(b) / SR,
                "duration_s": (len(b) - n_common) / SR, **stats(b[n_common:])}
               if len(b) > n_common else None),
}
print(f"overall corr (common {n_common/SR:.3f}s) = {overall_corr:.6f}  rel_diff = {rel_all:.6f}")
print(f"2001 full RMS={stats(a)['rms']:.6f} peak={stats(a)['peak']:.6f} | 1101 full RMS={stats(b)['rms']:.6f} peak={stats(b)['peak']:.6f}")
for w in windows:
    print(f"  {w['start_s']:5.1f}-{w['end_s']:5.1f}s corr={w['corr']: .6f} rel_diff={w['rel_diff']:.6f} rms2001={w['rms_2001']:.4f} rms1101={w['rms_1101']:.4f}")
if res["excess"]:
    print(f"excess 1101 tail {res['excess']['duration_s']:.3f}s RMS={res['excess']['rms']:.6f} peak={res['excess']['peak']:.6f}")
json.dump(res, open(".scratch/SERIAL-TWO-HOST-COMPARE-SEED424242-20261225/compare_result.json", "w"),
          indent=1, ensure_ascii=False)
print("written compare_result.json")
