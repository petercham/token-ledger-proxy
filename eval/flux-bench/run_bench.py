"""Generation phase: submit T2I graphs to ComfyUI 1101, time them, sample GPU.

Writes <run_dir>/manifest.jsonl (one row per prompt x model) and copies each
output into <run_dir>/<model>/<prompt_id>.png.
"""
import argparse
import json
import os
import subprocess
import sys
import time
import urllib.request
import urllib.error

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from templates import BUILDERS  # noqa: E402

HOST = "http://127.0.0.1:1101"


def _req(path, data=None, timeout=30):
    body = json.dumps(data).encode() if data is not None else None
    r = urllib.request.Request(HOST + path, data=body,
                               headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(r, timeout=timeout) as resp:
        return json.loads(resp.read().decode())


def _gpu_peak_sample(gpu_index, stop_flag, samples):
    """Poll nvidia-smi for used VRAM; record peak into samples list."""
    while not stop_flag[0]:
        try:
            out = subprocess.run(
                ["nvidia-smi", "--query-gpu=memory.used",
                 "--format=csv,noheader,nounits", "-i", str(gpu_index)],
                capture_output=True, text=True, timeout=10).stdout.strip()
            if out.isdigit():
                samples.append(int(out))
        except Exception:
            pass
        time.sleep(0.5)


def _run_one(builder, prompt, seed, out_dir, gpu_index):
    import threading
    graph = builder(prompt, seed=seed)
    t0 = time.time()
    pid = _req("/prompt", {"prompt": graph})["prompt_id"]
    stop = [False]
    samples = []
    th = threading.Thread(target=_gpu_peak_sample,
                          args=(gpu_index, stop, samples), daemon=True)
    th.start()
    status = "error"
    while True:
        h = _req(f"/history/{pid}", timeout=30)
        if pid in h:
            entry = h[pid]
            status = entry.get("status", {}).get("status_str", "?")
            break
        if time.time() - t0 > 600:
            break
        time.sleep(1.0)
    stop[0] = True
    th.join(timeout=2)
    dt = time.time() - t0
    saved = []
    if status == "success":
        for node in h.get(pid, {}).get("outputs", {}).values():
            for img in node.get("images", []):
                url = (f"{HOST}/view?filename={img['filename']}"
                       f"&subfolder={img.get('subfolder','')}"
                       f"&type={img.get('type','output')}")
                dst = os.path.join(out_dir, f"{pid}.png")
                with urllib.request.urlopen(url, timeout=60) as resp:
                    open(dst, "wb").write(resp.read())
                saved.append(dst)
    return {"prompt_id": pid, "status": status, "seconds": round(dt, 2),
            "peak_vram_mib": max(samples) if samples else None,
            "files": saved}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--models", default="flux2,flux3")
    ap.add_argument("--limit", type=int, default=20)
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--gpu", type=int, default=1, help="nvidia-smi index (1=RTX 4090)")
    ap.add_argument("--run-id", default=time.strftime("%Y%m%d-%H%M%S"))
    ap.add_argument("--prompts", default=os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "prompts", "prompts.json"))
    args = ap.parse_args()

    prompts = json.load(open(args.prompts, encoding="utf-8"))[:args.limit]
    run_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                           "runs", args.run_id)
    os.makedirs(run_dir, exist_ok=True)
    manifest = open(os.path.join(run_dir, "manifest.jsonl"), "w", encoding="utf-8")

    for model in args.models.split(","):
        out_dir = os.path.join(run_dir, model)
        os.makedirs(out_dir, exist_ok=True)
        for p in prompts:
            print(f"[{model}] {p['id']} ...", flush=True)
            # Unique per (model, prompt) so each run produces a fresh file.
            dst = os.path.join(out_dir, f"{p['id']}.png")
            if os.path.exists(dst):
                print(f"  skip existing {dst}", flush=True)
                continue
            try:
                r = _run_one(BUILDERS[model], p["prompt"], args.seed,
                             out_dir, args.gpu)
                if r.get("files"):
                    os.replace(r["files"][0], dst)
                    r["files"] = [dst]
            except Exception as e:  # noqa: BLE001
                r = {"status": "exception", "error": str(e),
                     "seconds": None, "peak_vram_mib": None, "files": []}
            row = {"model": model, "id": p["id"], "dim": p["dim"],
                   "prompt": p["prompt"], "seed": args.seed, **r}
            manifest.write(json.dumps(row, ensure_ascii=False))
            manifest.write("\n")
            manifest.flush()
            print(f"  -> {r.get('status')} {r.get('seconds')}s "
                  f"peak={r.get('peak_vram_mib')}MiB", flush=True)
    manifest.close()
    print("run dir:", run_dir)


if __name__ == "__main__":
    main()
