"""Inputs of the conformance suites. Expected values are never written here by hand:
`generate.py` gets them from the reference implementation."""

STRATEGIES = ["scaled", "auto", "percent", "power", "fluid", "interpolated",
              "logarithmic", "diagonal", "perimeter", "fit", "fill", "density"]
AXES = ["SMALL_WIDTH", "WIDTH", "HEIGHT"]
VALID_INVERTERS = {
    "SMALL_WIDTH": ["SW_TO_PH", "SW_TO_LH", "SW_TO_PW", "SW_TO_LW"],
    "HEIGHT": ["PH_TO_LW", "LH_TO_PW"],
    "WIDTH": ["PW_TO_LH", "LW_TO_PH"],
}


def screen(w, h, sw=None, density=1.0, font=1.0, multi=False, device=None, landscape=None):
    sw = min(w, h) if sw is None else sw
    return {"width": w, "height": h, "smallestWidth": sw, "density": density, "fontScale": font,
            "landscape": (w > h) if landscape is None else landscape, "multiWindow": multi,
            "device": device or ("tablet" if sw >= 600 else "phone")}


# Just below, at and just above every threshold in the formulas (300, 320, 480, 768).
THRESHOLDS = [screen(d, 1000) for d in (299, 300, 301, 319, 320, 321, 479, 480, 481, 767, 768, 769)]
# The window is smaller than the device: `sw` is not min(width, height).
SPLIT = [screen(400, 800, sw=600, density=2.0, multi=True), screen(800, 400, sw=800, density=1.5, multi=True),
         screen(360, 380, sw=411, density=2.625, multi=True), screen(700, 1200, sw=800, density=2.0)]
EXTREME = [screen(100, 100), screen(48, 480), screen(7680, 4320, density=2.0), screen(10000, 500)]


def factor_edge():
    out = []

    def add(s, q, i, a, m, k, scr):
        out.append({"strategy": s, "qualifier": q, "inverter": i, "aspectRatio": a,
                    "ignoreMultiWindow": m, "sensitivity": k, "screen": scr})
    for s in STRATEGIES:
        axes = AXES if STRATEGIES.index(s) < 7 else AXES[:1]
        for scr in THRESHOLDS:
            for a in (False, True):
                add(s, "SMALL_WIDTH", "DEFAULT", a, False, None, scr)
        for scr in SPLIT + EXTREME:
            for q in axes:
                for a in (False, True):
                    add(s, q, "DEFAULT", a, False, None, scr)
        for scr in SPLIT[:2]:
            for q in axes:
                for i in VALID_INVERTERS[q]:
                    add(s, q, i, False, False, None, scr)
            add(s, "SMALL_WIDTH", "DEFAULT", True, True, None, scr)
        for k in (0.0, 0.01, -0.01):
            for q in axes:
                for scr in (screen(411, 891, density=2.625), screen(1280, 800, density=2.0)):
                    add(s, q, "DEFAULT", True, False, k, scr)
    # An inverter that does not start on the chosen axis changes nothing.
    add("scaled", "HEIGHT", "SW_TO_LW", False, False, None, screen(800, 400))
    add("auto", "WIDTH", "PH_TO_LW", False, False, None, screen(800, 400))
    return out


# Windows whose size in dp is not whole, as desktop windows and most phones outside Android have. Rounding or cutting the
# size moves these factors by up to 1 / 300.
FRACTIONS = [screen(411.43, 867.43, density=2.625), screen(1280.5, 719.75, density=1.5), screen(300.4, 533.3),
             screen(299.6, 480.4), screen(480.3, 1040.6), screen(767.6, 1024.5), screen(600.25, 600.75), screen(600.75, 600.25),
             screen(360.5, 380.75, sw=411.43, density=2.625, multi=True)]


def window_fraction():
    out = []
    for s in STRATEGIES:
        for scr in FRACTIONS:
            for q in (AXES if STRATEGIES.index(s) < 7 else AXES[:1]):
                for a in (False, True):
                    out.append({"strategy": s, "qualifier": q, "inverter": "DEFAULT", "aspectRatio": a,
                                "ignoreMultiWindow": False, "sensitivity": None, "screen": scr})
    for s in STRATEGIES[:7]:
        for scr in FRACTIONS[:2]:
            for q in AXES:
                for i in VALID_INVERTERS[q]:
                    out.append({"strategy": s, "qualifier": q, "inverter": i, "aspectRatio": False,
                                "ignoreMultiWindow": False, "sensitivity": None, "screen": scr})
    return out


PREFIX = dict(zip(STRATEGIES, ["", "a", "p", "pw", "f", "i", "log", "dg", "pr", "ft", "fl", "d"]))
TOKENS = {"s": ["", "Ph", "Lh", "Pw", "Lw"], "h": ["", "Lw", "Pw"], "w": ["", "Lh", "Ph"]}


def names():
    """Every public dp short name: <prefix><axis>dp<token><flags>, for example pwhdpLwia."""
    screens = [screen(411, 891, density=2.625, multi=True), screen(1280, 800, density=2.0), screen(700, 1200, sw=800, density=2.0)]
    return [{"name": PREFIX[s] + axis + "dp" + token + flags, "strategy": s, "axis": axis, "token": token,
             "aspectRatio": "a" in flags, "ignoreMultiWindow": "i" in flags, "base": 16.0, "screen": sc}
            for s in STRATEGIES for axis in "shw" for token in TOKENS[axis] for flags in ("", "a", "i", "ia") for sc in screens]


def size():
    out = []
    scr = [screen(411, 891, density=2.625, font=1.3), screen(1280, 800, density=1.5, font=2.0),
           screen(1920, 1080, density=1.0, font=0.85)]
    for s in STRATEGIES:
        for base in (16.0, 0.0, -8.0, 0.5, 1000.0):
            for sc in scr:
                for kind in ("dp", "sp", "em"):
                    for px in (False, True):
                        if base != 16.0 and (px or sc is not scr[0]):
                            continue
                        out.append({"strategy": s, "base": base, "kind": kind, "px": px, "screen": sc})
    return out


def space():
    return [{"percent": p, "axis": q, "screen": sc}
            for p in (0.0, 10.0, 33.3, 100.0, 150.0, -5.0) for q in AXES
            for sc in (screen(411, 891, density=2.625), screen(800, 400, sw=800, multi=True), FRACTIONS[0], FRACTIONS[1])]


def units():
    out = []
    for unit, values in (("mm", (1.0, 10.0, 25.4, -3.0, 0.0)), ("cm", (1.0, 2.54)), ("inch", (1.0, 0.25, -0.5))):
        for v in values:
            for ppi, density, font in ((160.0, 1.0, 1.0), (440.0, 2.75, 1.3), (326.0, 2.0, 1.0), (96.0, 1.0, 0.85)):
                out += [{"value": v, "unit": unit, "to": to, "ppi": ppi, "density": density, "fontScale": font} for to in ("dp", "px", "sp")]
    return out


def radius():
    return [{"value": v, "unit": unit, "from": of, "ppi": ppi, "density": density, "fontScale": font}
            for of in ("diameter", "circumference") for unit, v in (("dp", 100.0), ("mm", 10.0), ("cm", 2.0), ("inch", 1.0))
            for ppi, density, font in ((160.0, 1.0, 1.0), (440.0, 2.75, 1.3))]


def resize():
    ranges = [(12.0, 20.0, 1.0), (12.0, 20.0, 3.0), (20.0, 12.0, 2.0), (12.0, 20.0, 0.0), (12.0, 20.0, -1.0),
              (16.0, 16.0, 1.0), (8.0, 96.0, 0.5), (10.0, 11.0, 0.1), (0.0, 100.0, 7.0), (5.0, 6.0, 10.0),
              (0.0, 6000.0, 1.0)]  # more candidates than the limit of 4096
    out = []
    for lo, hi, step in ranges:
        a, b = min(lo, hi), max(lo, hi)
        for limit in (a - 1.0, a, (a + b) / 2 + 0.05, b, b + 1.0):
            out.append({"min": lo, "max": hi, "step": step, "limit": limit})
    return out


def resize_steps():
    seen = []
    for c in resize():
        c = {k: c[k] for k in ("min", "max", "step")}
        if c not in seen:
            seen.append(c)
    return seen


PHONE = screen(411, 891, density=2.625, font=1.3)
TABLET = screen(1280, 800, density=2.0)
TV = screen(960, 540, density=2.0, device="tv")
WATCH = screen(192, 192, density=2.0, device="watch")
SPLIT_PHONE = screen(411, 420, density=2.625, multi=True)

VALID_EXPRESSIONS = [
    # precedence and associativity
    "2 + 3 * 4", "(2 + 3) * 4", "10 - 4 - 3", "100 / 10 / 5", "2 ^ 3 ^ 2", "-2 ^ 2", "2 ^ -1", "-base", "+base", "- -base",
    "1 + 2 == 3", "1 < 2 && 2 < 1 || 1", "1 || 0 && 0", "!0 == 1", "!!sw", "!sw", "1 - -1",
    # numbers
    "1e3", "1.5E-2", ".5", "5.", "base*1e0", "0.1 + 0.2",
    # remainder keeps the sign of the dividend
    "7 % 3", "-7 % 3", "7 % -3", "5.5 % 2",
    # comparisons and booleans are 1 / 0
    "3 > 2", "3 >= 3", "2 != 2", "true", "false", "true + true", "tablet ? 10 : 20", "0 ? 1 : 0 ? 2 : 3",
    "sw > 1000 ? 3 : sw > 600 ? 2 : 1", "(phone || watch) && !landscape",
    # functions
    "min(3)", "min(3, 1, 2)", "max(3, 9, 2, 4)", "clamp(5, 0, 3)", "clamp(-5, 0, 3)", "clamp(5, 10, 1)", "pow(2, 0.5)",
    "sqrt(2)", "ln(10)", "log(10)", "log10(1000)", "log2(8)", "exp(1)", "abs(-4.2)", "sign(-3)", "sign(0)", "sign(9)",
    "floor(-1.5)", "ceil(-1.5)", "ceil(1.2)", "round(2.5)", "round(-2.5)", "round(-2.6)", "round(0.49)", "lerp(10, 20, 0.25)",
    "lerp(10, 20, 1.5)", "step(5, 5)", "step(5, 4.9)", "smoothstep(0, 10, 5)", "smoothstep(0, 10, 2)", "smoothstep(0, 10, -1)",
    "smoothstep(0, 10, 11)", "smoothstep(10, 0, 2)", "pow(-8, 2)",
    # variables
    "sw", "width", "height", "shortSide", "longSide", "diagonal", "perimeter", "aspectRatio", "density", "fontScale",
    "landscape", "portrait", "multiWindow", "phone", "tablet", "desktop", "tv", "watch", "car", "vr", "pi", "e",
    "ratio", "axis", "ref", "refWidth", "refHeight", "base", "scaled", "factor",
    # the shapes people write
    "base * pow(sw / 360, 0.8)", "pow(sw / 360, 0.8) * base", "base * clamp(width / 360, 0.85, 1.8)", "max(scaled, base)",
    "base * ratio", "scaled * 2 - base", "base * (tablet || desktop ? 1.1 : 1) + (tv ? 4 : 0)", "  base\n * \t2 ",
    "base * lerp(1, 1.4, smoothstep(320, 1200, width))", "base + base * 0.1", "base * factor",
]
INVALID_EXPRESSIONS = [
    "", "   ", "base *", "base * (", "(base", "base)", "* 2", "1 2", "2base", "unknown", "Base", "foo(1)", "pow(2)", "pow(1, 2, 3)",
    "min()", "clamp(1, 2)", "1 ? 2", "1 ? 2 :", "1 < 2 < 3", "1.2.3", "a = 1", "base; 1", "sw()", "sin(1)", "1 & 1", "1 | 1",
    "base ** 2", "'x'", "min(1,)", "min(,1)", "2e", "$base", "#",
]


def expressions():
    out = []
    for src in VALID_EXPRESSIONS:
        screens = [PHONE, TABLET] if not src[:1].isdigit() else [PHONE]
        if src in ("tv", "multiWindow", "watch", "aspectRatio", "(phone || watch) && !landscape"):
            screens = [PHONE, TABLET, TV, WATCH, SPLIT_PHONE]
        out += [{"formula": src, "base": 16.0, "screen": sc} for sc in screens]
    out += [{"formula": src, "base": 16.0, "screen": PHONE} for src in INVALID_EXPRESSIONS]
    # Within the limits of section 10, then far beyond them: an error, never a stack overflow.
    for levels in (50, 1000):
        out += [{"formula": src, "base": 16.0, "screen": PHONE} for src in (
            "(" * levels + "base" + ")" * levels, "-" * levels + "base", "abs(" * levels + "base" + ")" * levels,
            "1 ? " * levels + "base" + " : 0" * levels, "1 ^ " * levels + "base")]
    out.append({"formula": "base" + " + 1" * 200, "base": 16.0, "screen": PHONE})
    return out


def _doc(**strategy):
    return {"version": 1, "strategies": [dict({"id": "s"}, **strategy)]}


def documents():
    """(name, text) pairs. Loading is strict: the expected result is accept or reject."""
    import json
    rule = lambda when, set_: [{"when": when, "set": set_}]  # noqa: E731
    objs = [
        ("minimal", _doc()), ("curve-as-string", _doc(curve="power")), ("extends-built-in", _doc(extends="power")),
        ("extends-preset", _doc(extends="tabletFriendly")),
        ("extends-later-sibling", {"version": 1, "strategies": [{"id": "a", "extends": "b"}, {"id": "b"}]}),
        ("single-strategy", {"id": "s"}), ("array", [{"id": "a"}, {"id": "b"}]), ("empty-list", {"version": 1, "strategies": []}),
        ("null-clamp", _doc(clamp=None)), ("null-value-clamp", _doc(valueClamp=None)), ("null-formula", _doc(formula=None)),
        ("clamp-min-only", _doc(clamp={"min": 0.5})), ("clamp-equal", _doc(clamp={"min": 1, "max": 1})),
        ("aspect-ratio-object", _doc(aspectRatio={"sensitivity": 0.01})), ("rule-without-when", _doc(rules=[{"set": {"multiplier": 2}}])),
        ("unsorted-breakpoints", _doc(curve={"type": "breakpoints", "points": [{"at": 600, "factor": 2}, {"at": 300, "factor": 1}]})),
        ("version-missing", {"strategies": [{"id": "s"}]}),
        ("version-too-new", {"version": 2, "strategies": [{"id": "s"}]}), ("strategies-object", {"version": 1, "strategies": {}}),
        ("missing-id", {"version": 1, "strategies": [{}]}), ("blank-id", {"version": 1, "strategies": [{"id": " "}]}),
        ("number-id", {"version": 1, "strategies": [{"id": 1}]}), ("strategy-not-object", {"version": 1, "strategies": [1]}),
        ("duplicate-id", {"version": 1, "strategies": [{"id": "a"}, {"id": "a"}]}),
        ("extends-unknown", _doc(extends="nope")), ("extends-self", _doc(extends="s")),
        ("extends-cycle", {"version": 1, "strategies": [{"id": "a", "extends": "b"}, {"id": "b", "extends": "a"}]}),
        ("curve-unknown", _doc(curve="cubic")), ("curve-number", _doc(curve=3)), ("curve-without-type", _doc(curve={"k": 1})),
        ("curve-string-exponent", _doc(curve={"type": "power", "exponent": "0.8"})),
        ("expression-missing", _doc(curve={"type": "expression"})), ("expression-invalid", _doc(curve={"type": "expression", "expression": "sw *"})),
        ("curve-expression-reads-base", _doc(curve={"type": "expression", "expression": "base"})),
        ("breakpoints-empty", _doc(curve={"type": "breakpoints", "points": []})), ("breakpoints-missing", _doc(curve={"type": "breakpoints"})),
        ("breakpoint-without-factor", _doc(curve={"type": "breakpoints", "points": [{"at": 1}]})),
        ("breakpoint-negative", _doc(curve={"type": "breakpoints", "points": [{"at": -1, "factor": 1}]})),
        ("clamp-number", _doc(clamp=5)), ("clamp-reversed", _doc(clamp={"min": 2, "max": 1})), ("clamp-string", _doc(clamp={"min": "1"})),
        ("value-clamp-negative", _doc(valueClamp={"min": -1})), ("value-clamp-reversed", _doc(valueClamp={"min": 9, "max": 1})),
        ("multiplier-string", _doc(multiplier="2")), ("axis-unknown", _doc(axis="depth")),
        ("reference-zero", _doc(reference={"width": 0, "height": 10})), ("reference-negative", _doc(reference={"width": 10, "height": -1})),
        ("aspect-ratio-number", _doc(aspectRatio=1)), ("font-scale-unknown", _doc(fontScale="double")), ("font-scale-empty", _doc(fontScale={})),
        ("font-scale-zero", _doc(fontScale={"max": 0})), ("ignore-multi-window-number", _doc(ignoreMultiWindow=1)),
        ("formula-number", _doc(formula=2)), ("formula-invalid", _doc(formula="base * (")), ("formula-unknown-name", _doc(formula="base * swidth")),
        ("rules-object", _doc(rules={})), ("rule-without-set", _doc(rules=[{"when": {"device": "tv"}}])),
        ("rule-device-unknown", _doc(rules=rule({"device": "fridge"}, {"multiplier": 2}))),
        ("rule-orientation-unknown", _doc(rules=rule({"orientation": "square"}, {"multiplier": 2}))),
        ("rule-range-number", _doc(rules=rule({"smallestWidth": 600}, {"multiplier": 2}))),
        ("rule-clamp-reversed", _doc(clamp={"min": 1}, rules=rule({"device": "tv"}, {"clamp": {"max": 0.5}}))),
        ("default-unknown", {"version": 1, "default": "nope", "strategies": [{"id": "s"}]}),
        ("default-built-in", {"version": 1, "default": "power", "strategies": [{"id": "s"}]}),
    ]
    raw = [("not-json", "{"), ("trailing-comma", '{"version":1,"strategies":[{"id":"s"},]}'), ("trailing-text", '{"id":"s"} x'),
           ("number-root", "5"), ("nan-number", '{"id":"s","multiplier":NaN}'), ("overflow-number", '{"id":"s","multiplier":1e999}'),
           ("nested-40", '{"id":"s","notes":' + "[" * 40 + "]" * 40 + "}"), ("nested-1000", '{"id":"s","notes":' + "[" * 1000 + "]" * 1000 + "}"),
           ("escaped-id", '{"id":"\\u0073"}')]
    return [{"name": n, "document": json.dumps(o)} for n, o in objs] + [{"name": n, "document": t} for n, t in raw]


def custom_edge():
    """The custom engine beyond the shared fixture: every built-in and preset, rule boundaries, inheritance, bounds."""
    import json
    built_in = ["scaled", "power", "logarithmic", "interpolated", "diagonal", "perimeter", "fixed",
                "tabletFriendly", "compactFirst", "tvSafe", "wearable", "gameHud", "readableText"]
    strategies = [{"id": "x-" + name, "extends": name} for name in built_in] + [
        {"id": "range", "rules": [{"when": {"smallestWidth": {"min": 600, "max": 800}}, "set": {"multiplier": 2}}]},
        {"id": "ranges-overlap", "rules": [{"name": "first", "when": {"width": {"min": 400}}, "set": {"multiplier": 2}},
                                           {"when": {"height": {"max": 900}}, "set": {"multiplier": 3, "clamp": {"max": 5}}},
                                           {"name": "ratio", "when": {"aspectRatio": {"min": 2}}, "set": {"axis": "max"}}]},
        {"id": "no-condition", "rules": [{"set": {"multiplier": 0.5}}]},
        {"id": "orientation", "rules": [{"when": {"orientation": "landscape", "multiWindow": False}, "set": {"axis": "height"}}]},
        {"id": "parent", "curve": "power", "clamp": {"min": 0.9, "max": 1.2}, "valueClamp": {"min": 10}, "formula": "scaled + 1",
         "rules": [{"name": "inherited", "when": {"device": "tablet"}, "set": {"clamp": {"max": 1.5}}}]},
        {"id": "child", "extends": "parent", "rules": [{"name": "own", "when": {"device": ["tablet", "tv"]}, "set": {"multiplier": 1.1}}]},
        {"id": "child-reset", "extends": "parent", "clamp": None, "valueClamp": None, "formula": None},
        {"id": "value-clamp", "valueClamp": {"min": 12, "max": 24}},
        {"id": "value-clamp-formula", "valueClamp": {"max": 20}, "formula": "scaled * factor + base"},
        {"id": "reference-landscape", "reference": {"width": 640, "height": 360}, "axis": "width"},
        {"id": "reference-diagonal", "reference": {"width": 640, "height": 360}, "axis": "diagonal"},
        {"id": "aspect-default", "aspectRatio": True}, {"id": "aspect-k", "aspectRatio": {"sensitivity": 0.05}},
        {"id": "aspect-off", "aspectRatio": {"enabled": False, "sensitivity": 0.05}}, {"id": "k-only", "sensitivity": 0.05},
        {"id": "breakpoints", "curve": {"type": "breakpoints", "points": [{"at": 800, "factor": 2}, {"at": 400, "factor": 1},
                                                                             {"at": 600, "factor": 1.25}, {"at": 600, "factor": 1.5}]}},
        {"id": "font-max", "fontScale": {"max": 1.2}}, {"id": "font-ignore", "fontScale": "ignore"},
        {"id": "font-back", "fontScale": "ignore", "rules": [{"when": {"device": "tablet"}, "set": {"fontScale": "follow"}}]},
        {"id": "multi", "ignoreMultiWindow": True, "multiplier": 3, "valueClamp": {"min": 20}, "formula": "base * 9"},
        {"id": "clamp-both", "multiplier": 10, "clamp": {"min": 1, "max": 1}}, {"id": "negative", "multiplier": -1},
    ]
    document = json.dumps({"version": 1, "strategies": strategies})
    screens = [screen(360, 800, density=3.0, font=1.3), screen(599, 900), screen(600, 900, font=2.0), screen(601, 900, font=0.85),
               screen(800, 1280, density=2.0), screen(1280, 800, density=2.0), screen(400, 899), screen(899, 400, multi=True),
               screen(411, 400, density=2.625, multi=True, font=1.3), screen(960, 540, density=2.0, device="tv"),
               screen(192, 192, density=2.0, device="watch"), screen(240, 240, device="watch"),
               screen(3440, 1440, device="desktop")]
    out = []
    for s in strategies:
        for sc in screens:
            for base in (16.0,) if sc is not screens[0] and sc is not screens[4] else (16.0, 0.0, -16.0, 4.0):
                out.append({"document": document, "strategy": s["id"], "base": base, "screen": sc})
    return out
