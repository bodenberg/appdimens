#!/usr/bin/env python3
"""The shared C core (appdimens-gtk, -qt, -lvgl and the native part of -games).

    python3 conformance/run.py --allow-unsupported -- python3 conformance/adapters/c_adapter.py <folder with appdimens.h>

Needs a C compiler (CC, default cc). The core has no public step table, so resize-steps is not supported.
"""
import ctypes
import json
import math
import os
import subprocess
import sys
import tempfile

STRATEGIES = ["scaled", "auto", "percent", "power", "fluid", "interpolated", "logarithmic", "diagonal", "perimeter", "fit", "fill", "density"]
QUALIFIERS = ["SMALL_WIDTH", "HEIGHT", "WIDTH"]
INVERTERS = ["DEFAULT", "PH_TO_LW", "PW_TO_LH", "LH_TO_PW", "LW_TO_PH", "SW_TO_LH", "SW_TO_LW", "SW_TO_PH", "SW_TO_PW"]
DEVICES = ["phone", "tablet", "desktop", "tv", "watch", "car", "vr"]
D = ctypes.c_double
loaded = None


def build(include, folder):
    lib = os.path.join(folder, "core.so")
    here = os.path.dirname(os.path.abspath(__file__))
    subprocess.run([os.environ.get("CC", "cc"), "-O2", "-shared", "-fPIC", "-I", include, os.path.join(here, "c_adapter.c"), "-o", lib, "-lm"],
                   check=True)
    c = ctypes.CDLL(lib)
    for f in (c.cf_factor, c.cf_name, c.cf_size, c.cf_space, c.cf_unit, c.cf_resize):
        f.restype = D
    c.cf_custom.restype = ctypes.c_long
    c.cf_rule.restype = ctypes.c_char_p
    return c


def screen(s):
    return (D * 7)(s["width"], s["height"], s["smallestWidth"], s["density"], s["fontScale"], s["landscape"], s["multiWindow"])


def answer(lib, op, c):
    global loaded
    s = c.get("screen")
    if op == "factor":
        k = c["sensitivity"]
        return {"value": lib.cf_factor(screen(s), STRATEGIES.index(c["strategy"]), QUALIFIERS.index(c["qualifier"]),
                                       INVERTERS.index(c["inverter"]), c["ignoreMultiWindow"], c["aspectRatio"], k is not None, D(k or 0))}
    if op == "name":
        return {"value": lib.cf_name(screen(s), c["name"].encode(), D(c["base"]))}
    if op == "size":
        return {"value": lib.cf_size(screen(s), STRATEGIES.index(c["strategy"]), ["dp", "sp", "em"].index(c["kind"]), c["px"], D(c["base"]))}
    if op == "space":
        return {"value": lib.cf_space(screen(s), QUALIFIERS.index(c["axis"]), D(c["percent"]))}
    if op == "unit" and c["to"] != "sp":
        scr = (D * 7)(300, 533, 300, c["density"], c["fontScale"], 0, 0)
        dp = lib.cf_unit(scr, D(c["ppi"]), ["mm", "cm", "inch"].index(c["unit"]), D(c["value"]))
        return {"value": dp * (c["density"] if c["to"] == "px" else 1)}
    if op in ("unit", "radius"):
        return {"unsupported": "the C core has no text size from a physical unit and no radius helpers"}
    if op == "resize" and c["limit"] < min(c["min"], c["max"]):
        return {"unsupported": "ad_resize_fit is documented to return the smallest step when nothing fits, not 0"}
    if op == "resize":
        return {"value": lib.cf_resize(D(c["min"]), D(c["max"]), D(c["step"]), D(c["limit"]))}
    if op == "resizeSteps":
        return {"unsupported": "the C core returns only the fitted size, not the step table"}
    if op == "document":
        lib.cf_reset()
        loaded = None
        return {"accepted": bool(lib.cf_load(c["document"].encode()))}
    if op not in ("custom", "expression"):
        return {"unsupported": op}
    out = (D * 3)()
    if op == "expression":
        rules = lib.cf_custom(None, c["formula"].encode(), screen(s), DEVICES.index(s["device"]), D(c["base"]), out)
        return {"error": True} if rules < 0 else {"value": out[1]} if math.isfinite(out[1]) else {"nonFinite": True}
    if loaded != c["document"]:
        lib.cf_reset()
        if not lib.cf_load(c["document"].encode()):
            raise SystemExit("the document was rejected")
        loaded = c["document"]
    name = c["strategy"].encode()
    rules = lib.cf_custom(name, None, screen(s), DEVICES.index(s["device"]), D(c["base"]), out)
    return {"factor": out[0], "dp": out[1], "spDp": out[2],
            "rules": [lib.cf_rule(name, i).decode() for i in range(32) if rules >> i & 1]}


def main(include, requests, answers):
    with tempfile.TemporaryDirectory() as tmp:
        lib = build(include, tmp)
        with open(requests, encoding="utf8") as f, open(answers, "w", encoding="utf8") as out:
            for line in f:
                r = json.loads(line)
                out.write(json.dumps(dict(answer(lib, r["op"], r["in"]), id=r["id"])) + "\n")


if __name__ == "__main__":
    main(*sys.argv[1:4])
