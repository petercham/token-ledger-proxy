"""Build pure text-to-image API graphs for flux2-klein-9b and flux3-klein.

Derived from the registered edit templates, with reference-image branches
removed (no LoadImage / VAEEncode / ReferenceLatent). Both graphs run
single-host on 1101 (DiT-only, 4090) — TE/VAE stay on the same host here,
which is intentional: this bench measures the weights, not the split.
"""
import json
import os

ROOT = os.path.dirname(os.path.abspath(__file__))
ROUNDABOUT = r"C:/Work/ComfyUI-cu130/ComfyUI/custom_nodes/ComfyUI-Roundabout"


def _load(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def flux2_t2i(prompt, seed=42, width=1024, height=1024):
    d = _load(os.path.join(ROUNDABOUT, "workflows",
                           "image_flux2_klein_image_edit_turbo.json"))
    # Drop reference-image chains entirely (prefixes IMG/SC/ENC/RL and
    # the image-size/scale/encode nodes that fed them). Keep 92:11x
    # (CLIPLoader/encodes) and 92:10x (sampler chain).
    drop = {k for k in d if k.startswith(("IMG", "SC", "ENC", "RL"))}
    drop |= {"92:108", "92:110", "92:125", "92:126", "92:127"}
    for k in list(drop):
        d.pop(k, None)
    # Positive/negative encodes: keep only clip link, set text.
    d["92:113"]["inputs"] = {"text": prompt, "clip": ["92:111", 0]}
    d["92:87"]["inputs"] = {"text": "", "clip": ["92:111", 0]}
    # Guider was wired to the last reference chain; point at the encodes.
    d["92:114"]["inputs"] = {"cfg": 1, "model": ["92:106", 0],
                             "positive": ["92:113", 0], "negative": ["92:87", 0]}
    d.pop("76", None)
    # Fixed latent size instead of GetImageSize.
    d["92:109"] = {"class_type": "EmptyFlux2LatentImage",
                   "inputs": {"width": width, "height": height, "batch_size": 1}}
    d["92:115"]["inputs"] = {"steps": 6, "width": width, "height": height}
    d["92:105"]["inputs"] = {"noise_seed": seed}
    d["94"]["inputs"] = {"images": ["92:104", 0],
                         "filename_prefix": "bench-flux2"}
    return d


def flux3_t2i(prompt, seed=42, width=1024, height=1024):
    d = _load(os.path.join(ROUNDABOUT, "workflows.local",
                           "image_flux3_klein_image_edit.json"))
    drop = {k for k in d if k in ("76", "IMG2", "IMG3", "IMG4", "RML", "GS")}
    for k in drop:
        d.pop(k, None)
    d["POS"]["inputs"] = {"clip": ["TC", 0], "text": prompt}
    d["NEG"]["inputs"] = {"clip": ["TC", 0], "text": ""}
    d["EL"]["inputs"] = {"width": width, "height": height, "batch_size": 1}
    d["MS"]["inputs"] = {"model": ["UP", 0], "max_shift": ["MX", 0],
                         "base_shift": ["MX", 0], "width": width,
                         "height": height}
    # No-reference variant: KSampler takes POS/NEG directly.
    d["KS"]["inputs"] = {"model": ["MS", 0], "positive": ["POS", 0],
                         "negative": ["NEG", 0], "latent_image": ["EL", 0],
                         "seed": seed, "steps": 16, "cfg": 1.0,
                         "sampler_name": "euler", "scheduler": "simple",
                         "denoise": 1.0}
    d["94"]["inputs"] = {"images": ["DEC", 0],
                         "filename_prefix": "bench-flux3"}
    return d


BUILDERS = {"flux2": flux2_t2i, "flux3": flux3_t2i}


if __name__ == "__main__":
    for name, b in BUILDERS.items():
        g = b("a red cube on a blue table")
        print(name, len(g), "nodes:",
              sorted(set(v["class_type"] for v in g.values() if isinstance(v, dict))))
