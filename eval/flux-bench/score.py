"""Scoring phase: VLM-judge assertions via 8787, OCR for text prompts.

- Dims with assertions (color/count/position/complex): send the image to
  the vision model with a strict yes/no rubric; score = fraction of
  assertions answered yes. Plus a 1-10 quality score (reference only).
- Dim text: OCR via rapidocr-onnxruntime if installed; otherwise fall back
  to VLM reading and mark method="vlm-read" in the report.
- Writes scores.jsonl next to the manifest, then prints a summary table.
"""
import argparse
import base64
import json
import os
import sys
import urllib.request

LLM = "http://127.0.0.1:8787"
MODEL = "muse-glimmer-1.5-30b"


def _chat(messages, timeout=240):
    body = json.dumps({"model": MODEL, "messages": messages,
                       "temperature": 0, "max_tokens": 512,
                       "reasoning_effort": "none"}).encode()
    r = urllib.request.Request(LLM + "/v1/chat/completions", data=body,
                               headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(r, timeout=timeout) as resp:
        msg = json.loads(resp.read().decode())["choices"][0]["message"]
    # Some builds return content only in reasoning_content when effort is
    # left at default; fall back to it.
    return msg.get("content") or msg.get("reasoning_content") or ""


def _b64(path):
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode()


def _judge_assertions(img_path, prompt, assertions):
    q = ("You are a strict image judge. For EACH statement below, answer ONLY "
         "YES or NO, one per line, in the exact format '1: YES' / '1: NO'. "
         "Do not add explanations. Judge only what is visible in the image.\n"
         f"Original prompt: {prompt}\nStatements:\n" +
         "\n".join(f"{i + 1}. {a}" for i, a in enumerate(assertions)))
    raw = _chat([{"role": "user", "content": [
        {"type": "text", "text": q},
        {"type": "image_url", "image_url": {"url": f"data:image/png;base64,{_b64(img_path)}"}},
    ]}])
    verdicts = []
    for i in range(len(assertions)):
        ok = False
        for line in raw.splitlines():
            if line.strip().startswith(f"{i + 1}:") and "YES" in line.upper():
                ok = True
            if line.strip().startswith(f"{i + 1}:") and "YES" not in line.upper() \
                    and "NO" in line.upper():
                ok = False
        verdicts.append(ok)
    return verdicts, raw


def _judge_quality(img_path, prompt):
    q = (f"Rate this image's overall visual quality (anatomy, lighting, "
         f"composition, artifacts) for the prompt '{prompt}'. "
         "Reply with ONLY a single integer 1-10.")
    try:
        raw = _chat([{"role": "user", "content": [
            {"type": "text", "text": q},
            {"type": "image_url", "image_url": {"url": f"data:image/png;base64,{_b64(img_path)}"}},
        ]}], timeout=120)
        for tok in raw.replace(",", " ").split():
            if tok.strip().isdigit():
                return int(tok.strip())
    except Exception:
        pass
    return None


def _ocr_text(img_path):
    try:
        from rapidocr_onnxruntime import RapidOCR  # type: ignore
    except Exception:
        return None
    try:
        out, _ = RapidOCR()(img_path)
        if not out:
            return ""
        return " ".join(t[1] for t in out)
    except Exception:
        return None


def _vlm_read_text(img_path):
    raw = _chat([{"role": "user", "content": [
        {"type": "text", "text": "Read all text visible in this image exactly. "
                                "Reply with ONLY the text, nothing else."},
        {"type": "image_url", "image_url": {"url": f"data:image/png;base64,{_b64(img_path)}"}},
    ]}], timeout=120)
    return raw.strip()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", required=True)
    args = ap.parse_args()
    rows = [json.loads(l) for l in open(os.path.join(args.run, "manifest.jsonl"),
                                        encoding="utf-8")]
    prompts = {p["id"]: p for p in
               json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                           "prompts", "prompts.json"), encoding="utf-8"))}
    out = open(os.path.join(args.run, "scores.jsonl"), "w", encoding="utf-8")
    for r in rows:
        if r["status"] != "success" or not r.get("files"):
            print(f"skip {r['model']} {r.get('id')} ({r['status']})")
            continue
        img = r["files"][0]
        p = prompts[r["id"]]
        if r["dim"] == "text":
            ocr = _ocr_text(img)
            method, found = ("ocr", ocr) if ocr is not None else ("vlm-read", _vlm_read_text(img))
            ok = p["target_text"].upper() in (found or "").upper()
            rec = {**r, "score": 1.0 if ok else 0.0, "method": method,
                   "found_text": found, "target_text": p["target_text"]}
        else:
            verdicts, raw = _judge_assertions(img, p["prompt"], p["assertions"])
            rec = {**r, "score": sum(verdicts) / len(verdicts) if verdicts else None,
                   "assertions": verdicts, "raw": raw,
                   "quality": _judge_quality(img, p["prompt"])}
        out.write(json.dumps(rec, ensure_ascii=False) + "\n")
        out.flush()
        print(f"{r['model']} {r['id']} -> {rec.get('score')}", flush=True)
    out.close()
    _summarize(args.run)


def _summarize(run):
    recs = [json.loads(l) for l in open(os.path.join(run, "scores.jsonl"),
                                        encoding="utf-8")]
    print("\n== summary (assertion accuracy) ==")
    for model in sorted({r["model"] for r in recs}):
        for dim in sorted({r["dim"] for r in recs if r["model"] == model}):
            sub = [r for r in recs if r["model"] == model and r["dim"] == dim]
            print(f"{model:6s} {dim:8s} n={len(sub)} acc={sum(r['score'] for r in sub)/len(sub):.3f}")
        sub = [r for r in recs if r["model"] == model and r["dim"] != "text"]
        print(f"{model:6s} {'OVERALL':8s} n={len(sub)} acc={sum(r['score'] for r in sub)/len(sub):.3f}")
        quals = [r["quality"] for r in recs if r["model"] == model and r.get("quality")]
        if quals:
            print(f"{model:6s} quality(1-10) mean={sum(quals)/len(quals):.2f} n={len(quals)}")
        secs = [r["seconds"] for r in recs if r["model"] == model and r.get("seconds")]
        if secs:
            print(f"{model:6s} latency mean={sum(secs)/len(secs):.2f}s min={min(secs):.2f} max={max(secs):.2f}")
        peaks = [r["peak_vram_mib"] for r in recs if r["model"] == model and r.get("peak_vram_mib")]
        if peaks:
            print(f"{model:6s} peak VRAM max={max(peaks)} MiB")


if __name__ == "__main__":
    main()
