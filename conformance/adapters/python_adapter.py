#!/usr/bin/env python3
"""appdimens-py. Usage: python3 conformance/run.py -- python3 conformance/adapters/python_adapter.py <appdimens-py>"""
import json
import math
import os
import sys

sys.path.insert(0, os.path.join(sys.argv[1], "src"))
from appdimens import STRATEGIES, DimenMetrics, Dimens, DpQualifier, Inverter, Orientation, UnitType, compute_factor  # noqa: E402
from appdimens import custom, resize, units  # noqa: E402

PREFIX = dict(zip(STRATEGIES, ("", "a", "p", "pw", "f", "i", "log", "dg", "pr", "ft", "fl", "d")))
documents = {}


def metrics(s, dpi=None):
    return DimenMetrics(s["width"], s["height"], s["density"], s["fontScale"], smallest_width=s["smallestWidth"],
                        orientation=Orientation.LANDSCAPE if s["landscape"] else Orientation.PORTRAIT,
                        multi_window=s["multiWindow"], dpi=dpi)


def snapshot(s):
    return custom.ScreenSnapshot(s["width"], s["height"], s["smallestWidth"], s["density"], s["fontScale"],
                                 s["landscape"], s["multiWindow"], s["device"])


def answer(op, c):
    if op == "factor":
        return {"value": compute_factor(STRATEGIES.index(c["strategy"]), metrics(c["screen"]), getattr(DpQualifier, c["qualifier"]),
                                        getattr(Inverter, c["inverter"]), c["ignoreMultiWindow"], c["aspectRatio"], c["sensitivity"])}
    if op == "name":
        return {"value": getattr(Dimens(metrics(c["screen"])), c["name"])(c["base"])}
    if op == "size":
        name = PREFIX[c["strategy"]] + {"dp": "sdp", "sp": "ssp", "em": "sem"}[c["kind"]] + ("Px" if c["px"] else "")
        return {"value": getattr(Dimens(metrics(c["screen"])), name)(c["base"])}
    if op == "space":
        d = Dimens(metrics(c["screen"]))
        return {"value": {"SMALL_WIDTH": d.space_sw, "WIDTH": d.space_w, "HEIGHT": d.space_h}[c["axis"]](c["percent"])}
    if op in ("unit", "radius"):
        m = DimenMetrics(density=c["density"], font_scale=c["fontScale"], dpi=c["ppi"])
        if op == "unit":
            return {"value": getattr(units, c["unit"] + {"dp": "", "px": "_px", "sp": "_sp"}[c["to"]])(c["value"], m)}
        read = units.radius if c["from"] == "diameter" else units.radius_from_circumference
        return {"value": read(c["value"], getattr(UnitType, c["unit"].upper()), m)}
    if op == "resize":
        steps = resize.build_steps(c["min"], c["max"], c["step"])
        return {"value": resize.find_largest_fitting(steps, lambda x: x <= c["limit"])}
    if op == "resizeSteps":
        steps = resize.build_steps(c["min"], c["max"], c["step"])
        return {"count": len(steps), "first": steps[0], "last": steps[-1]}
    if op == "expression":
        try:
            v = custom.scaling_formula(c["formula"]).resolve(snapshot(c["screen"])).scale(c["base"])
        except ValueError:
            return {"error": True}
        return {"value": v} if math.isfinite(v) else {"nonFinite": True}
    if op == "document":
        custom.reset_for_test()
        try:
            custom.load_scaling_strategies(c["document"])
            return {"accepted": True}
        except ValueError:
            return {"accepted": False}
    if op == "custom":
        if c["document"] not in documents:
            documents[c["document"]] = custom.decode_strategies(c["document"])[0]
        r = documents[c["document"]][c["strategy"]].resolve(snapshot(c["screen"]))
        return {"factor": r.factor, "dp": r.scale(c["base"]), "spDp": r.scale_sp_dp(c["base"]), "rules": list(r.applied_rules)}
    return {"unsupported": op}


with open(sys.argv[2], encoding="utf8") as requests, open(sys.argv[3], "w", encoding="utf8") as out:
    for line in requests:
        request = json.loads(line)
        out.write(json.dumps(dict(answer(request["op"], request["in"]), id=request["id"])) + "\n")
