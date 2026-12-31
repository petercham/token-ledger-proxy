"""seed424242 补算：较长一曲（2001）超出公共前缀的尾段 RMS/峰值。
口径与 compare_waveforms.py 相同：宿主 python numpy + ffmpeg 单声道 f32le@44100 解码。
公共前缀 = 1101 全长（19.51637188208617 s，n_common=860672 samples，取自 compare_result.json）。
本脚本不改 compare_result.json（原脚本 excess 分支只处理 1101 较长情形，本轮长短反转故为 null）。
"""
import json, subprocess
import numpy as np

FFMPEG = r"C:/Work/AI-Service/ffmpeg/bin/ffmpeg.exe"
A = ".scratch/SERIAL-TWO-HOST-COMPARE-SEED424242-20261225/audio_2001_seed424242.flac"
SR = 44100
N_COMMON = 860672  # = 1101 samples，取自 compare_result.json

def decode(path):
    raw = subprocess.run([FFMPEG, "-v", "error", "-i", path, "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32).astype(np.float64)

a = decode(A)
tail = a[N_COMMON:]
res = {"host": "2001", "start_s": N_COMMON / SR, "end_s": len(a) / SR,
       "duration_s": (len(a) - N_COMMON) / SR,
       "rms": float(np.sqrt((tail * tail).mean())), "peak": float(np.abs(tail).max()),
       "mean_abs": float(np.abs(tail).mean())}
print(res)
json.dump(res, open(".scratch/SERIAL-TWO-HOST-COMPARE-SEED424242-20261225/tail_stats_2001.json", "w"), indent=1, ensure_ascii=False)
