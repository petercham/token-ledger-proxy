# -*- coding: utf-8 -*-
"""weights.py - weight extraction / shape face (G-9 second cut).

Three pure functions moved verbatim from the gateway body:
weights_shape_ok(doc) - family ledger shape check;
internal_artifact_name(v, cache_dir) - per-job artifact naming law
(cache_dir injected by the caller; this module never reads a module
constant for it);
weights_extract(graph, cache_dir) - intake extraction, wide suffix face
over every node string input, internal-face exclusion by naming law.

MODEL_SUFFIXES is the closed suffix tuple, same value as the original.
Dependency closure: os only (os.path). One-way dependency only: no
import of the gateway module (anti cycle import).
"""

import os


MODEL_SUFFIXES = (".safetensors", ".ckpt", ".pt", ".pth", ".gguf")


def weights_shape_ok(doc):
    """Shape check for the family ledger; None = accepted."""
    if not isinstance(doc, dict):
        return "top level is not a mapping"
    entries = doc.get("weights")
    if not isinstance(entries, list):
        return "weights section missing or not a list"
    seen = set()
    for e in entries:
        if not isinstance(e, dict):
            return "weights[] has a non-mapping entry"
        f = e.get("file")
        if not isinstance(f, str) or not f:
            return "weights[] entry lacks a non-empty file key"
        if f in seen:
            return "duplicate file key in weights[]: %s" % f
        if not isinstance(e.get("family"), str) or not e.get("family"):
            return "weights[%s] lacks a non-empty family key" % f
        for k in ("kind", "model_id", "dest", "arch"):
            if k in e and not isinstance(e[k], str):
                return "weights[%s].%s is not a string" % (f, k)
    return None


def internal_artifact_name(v, cache_dir):
    """Gateway per-job artifact face (the _hot_register `internal` exclusion
    precedent, 勘正注④ default): the naming law of everything THIS gateway
    synthesizes per job — the facade_* filings (embeddings/conditioning/ab
    bridge prefixes) and the facade_cache bridge artifacts (absolute paths
    under CACHE_DIR = the empty/av cache family). A registered naming law,
    not a guess: such literals are per-job artifacts, not resident weights."""
    return (os.path.basename(v).startswith("facade_")
            or os.path.normcase(v).startswith(
                os.path.normcase(cache_dir) + os.sep))


def weights_extract(graph, cache_dir):
    """Intake extraction (双口径并集·修订注B 薄加宽定形): wide face = the
    _MODEL_SUFFIXES closed set over every node's string inputs, list-valued
    inputs scanned element-wise (LoraLoader-family loras lists); narrow
    face = the seven _MODEL_KIND class_type keys (kind attribution only —
    a literal's name comes from the wide face, its kind may stay absent).
    internal-face exclusion per the naming law; registration order = node
    iteration order, zero sorting (禁引入新语义)."""
    names = []
    for node in graph.values():
        if not isinstance(node, dict):
            continue
        for v in (node.get("inputs") or {}).values():
            vals = v if isinstance(v, list) else [v]
            for s in vals:
                if (isinstance(s, str) and s.endswith(MODEL_SUFFIXES)
                        and not internal_artifact_name(s, cache_dir)
                        and s not in names):
                    names.append(s)
    return names
