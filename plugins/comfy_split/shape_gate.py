# -*- coding: utf-8 -*-
"""shape_gate.py - intake shape gate (G-9 second cut).

The single pure function shape_gate(graph): per-node class_type presence
pre-check returning None = pass, or a (400, body) refusal pair (type
shape_error / code missing_class_type). Verbatim move of the original
gateway body; zero behaviour change.

Dependency closure: none (zero import, graph dict only). One-way
dependency only: no import of the gateway module (anti cycle import).
"""


def shape_gate(graph):
    """Intake shape gate (TK-DEFECT-20261212-SENDGUARD S1, pure function,
    挂 _weights_gate 同族位): per-node class_type presence pre-check =
    the gateway running the host intake layer's FIRST validation early
    (mirrors ComfyUI execution.py `'class_type' not in prompt[x]` ⇒
    missing_node_type). 不新增校验强度，只把拒点从宿主搬回门面提交口.

    族入册（票 §S1-2 定名裁决）＝shape 族＝400 / type shape_error /
    code missing_class_type——与鉴权族（401 auth_error＝「你是谁」）、
    权重族（403＝准入在册问题）三族正交三门（401/403/400）。
    Node value not a dict, or class_type absent / non-string / empty
    string = that node key joins the named `nodes` enumeration (调用方
    自纠直证面); zero payload echo (只回节点键名＝不把载荷原样吐回).
    Returns None = pass, or a (400, body) refusal pair."""
    missing = []
    for nid, node in graph.items():
        if not isinstance(node, dict):
            missing.append(nid)
            continue
        ct = node.get("class_type")
        if not (isinstance(ct, str) and ct):
            missing.append(nid)
    if missing:
        return 400, {"error": {"message": "graph node(s) without class_type",
                               "type": "shape_error",
                               "code": "missing_class_type"},
                     "nodes": missing}
    return None
