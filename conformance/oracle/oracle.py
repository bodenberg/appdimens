#!/usr/bin/env python3
"""Second implementation of SPEC.md, written from the formulas in double precision.

It shares no code with the reference (Kotlin, single precision) or with any port, so an error
in the reference shows up as a disagreement instead of being copied into the vectors.
Standard library only. It is also a complete example of an adapter:

    python3 conformance/run.py -- python3 conformance/oracle/oracle.py
"""
import json
import math
import re
import sys

BASE_W, BASE_H = 300.0, 533.0
BASE_DIAGONAL, BASE_PERIMETER = 611.6305, 833.0
REFERENCE_AR = 1.78
ADJUSTMENT = 0.10 / 30
SENSITIVITY = 0.08 / 30


# ── 1. Built-in strategies ─────────────────────────────────────────────────
INVERTERS = {  # name: (axis it starts on, orientation in which it acts, axis it reads then)
    "PH_TO_LW": ("HEIGHT", "landscape", "WIDTH"), "PW_TO_LH": ("WIDTH", "landscape", "HEIGHT"),
    "LH_TO_PW": ("HEIGHT", "portrait", "WIDTH"), "LW_TO_PH": ("WIDTH", "portrait", "HEIGHT"),
    "SW_TO_LH": ("SMALL_WIDTH", "landscape", "HEIGHT"), "SW_TO_LW": ("SMALL_WIDTH", "landscape", "WIDTH"),
    "SW_TO_PH": ("SMALL_WIDTH", "portrait", "HEIGHT"), "SW_TO_PW": ("SMALL_WIDTH", "portrait", "WIDTH"),
}


def axis_dp(s, axis):
    return float({"SMALL_WIDTH": s["smallestWidth"], "WIDTH": s["width"], "HEIGHT": s["height"]}[axis])


def log_ar(s):
    lo, hi = sorted((s["width"], s["height"]))
    return math.log(hi / lo / REFERENCE_AR) if lo > 0 else 0.0


def curve(strategy, d, s):
    lo, hi = sorted((s["width"], s["height"]))
    r = d / BASE_W
    if strategy in ("scaled", "percent"):
        return r
    if strategy == "auto":
        return r if d <= 480 else 480 / BASE_W + 0.4 * math.log(1 + (d - 480) / BASE_W)
    if strategy == "power":
        return r ** 0.75
    if strategy == "fluid":
        return 0.8 + 0.4 * min(1.0, max(0.0, (d - 320) / (768 - 320)))
    if strategy == "interpolated":
        return 1 + (r - 1) * 0.5
    if strategy == "logarithmic":
        return 1 + 0.4 * math.log(r)
    if strategy == "diagonal":
        return math.hypot(lo, hi) / BASE_DIAGONAL
    if strategy == "perimeter":
        return (lo + hi) / BASE_PERIMETER
    if strategy == "fit":
        return min(lo / BASE_W, hi / BASE_H)
    if strategy == "fill":
        return max(lo / BASE_W, hi / BASE_H)
    return float(s["density"])


def factor(strategy, s, axis="SMALL_WIDTH", inverter="DEFAULT", ar=False, ignore_multi=False, k=None):
    if ignore_multi and s["multiWindow"]:
        return 1.0
    if inverter != "DEFAULT":
        start, orientation, target = INVERTERS[inverter]
        if axis == start and s["landscape"] == (orientation == "landscape"):
            axis = target
    d = axis_dp(s, axis)
    k = SENSITIVITY if k is None else k
    if strategy in ("scaled", "percent"):
        return 1 + (d - BASE_W) * (ADJUSTMENT + k * log_ar(s)) if ar else d / BASE_W
    return curve(strategy, d, s) * (1 + k * log_ar(s) if ar else 1)


# ── 2. Resize ──────────────────────────────────────────────────────────────
def resize_steps(lo, hi, step):
    lo, hi = min(lo, hi), max(lo, hi)
    if step <= 0:
        return [lo]
    whole = int(math.floor((hi - lo) / step + 1e-4))
    steps = [min(lo + i * step, hi) for i in range(whole + 1)]
    if steps[-1] < hi - step * 1e-4:
        steps.append(hi)
    return steps[:4096]


# ── 3. Text formulas: translated to tokens, then precedence climbing ───────
TOKEN = re.compile(r"\s*(?:(\d+\.?\d*(?:[eE][+-]?\d+)?|\.\d+(?:[eE][+-]?\d+)?)|([A-Za-z_]\w*)|(&&|\|\||[=!<>]=|[-+*/%^<>!?:(),]))")
FUNCTIONS = {
    "min": (1, 99, lambda *x: min(x)), "max": (1, 99, lambda *x: max(x)),
    "clamp": (3, 3, lambda x, lo, hi: max(lo, min(hi, x))), "pow": (2, 2, lambda x, y: power(x, y)),
    "sqrt": (1, 1, lambda x: math.sqrt(x) if x >= 0 else math.nan), "exp": (1, 1, math.exp), "abs": (1, 1, abs),
    "ln": (1, 1, lambda x: logarithm(x)), "log": (1, 1, lambda x: logarithm(x)),
    "log10": (1, 1, lambda x: logarithm(x, math.log10)), "log2": (1, 1, lambda x: logarithm(x, math.log2)),
    "sign": (1, 1, lambda x: float((x > 0) - (x < 0))), "floor": (1, 1, math.floor), "ceil": (1, 1, math.ceil),
    "round": (1, 1, lambda x: math.floor(x + 0.5)), "lerp": (3, 3, lambda a, b, t: a + (b - a) * t),
    "step": (2, 2, lambda edge, x: 0.0 if x < edge else 1.0),
    "smoothstep": (3, 3, lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(min(1.0, max(0.0, (x - a) / (b - a))))),
}
SCREEN_NAMES = set("sw width height shortSide longSide diagonal perimeter aspectRatio density fontScale landscape portrait "
                   "multiWindow phone tablet desktop tv watch car vr pi e".split())
CURVE_NAMES = SCREEN_NAMES | {"ratio", "axis", "ref", "refWidth", "refHeight"}
FORMULA_NAMES = CURVE_NAMES | {"base", "scaled", "factor"}
LEVELS = [["||"], ["&&"], ["==", "!=", "<=", ">=", "<", ">"], ["+", "-"], ["*", "/", "%"]]


def power(x, y):
    try:
        return math.pow(x, y)
    except ValueError:
        return math.nan
    except OverflowError:
        return math.inf


def logarithm(x, fn=math.log):
    return fn(x) if x > 0 else (-math.inf if x == 0 else math.nan)


def divide(x, y):
    if y:
        return x / y
    return math.nan if x == 0 or x != x else math.copysign(math.inf, x) * math.copysign(1, y)


OPERATORS = {
    "||": lambda a, b: float(a != 0 or b != 0), "&&": lambda a, b: float(a != 0 and b != 0),
    "==": lambda a, b: float(a == b), "!=": lambda a, b: float(a != b), "<=": lambda a, b: float(a <= b),
    ">=": lambda a, b: float(a >= b), "<": lambda a, b: float(a < b), ">": lambda a, b: float(a > b),
    "+": lambda a, b: a + b, "-": lambda a, b: a - b, "*": lambda a, b: a * b, "/": divide,
    "%": lambda a, b: math.fmod(a, b) if b else math.nan, "^": power,
}


class Formula:
    """Parses once to a function of the variables. Raises ValueError on any syntax or name error."""

    def __init__(self, text, names=FORMULA_NAMES):
        self.names, self.tokens, i = names, [], 0
        text = text.rstrip()
        while i < len(text):
            m = TOKEN.match(text, i)
            if not m:
                raise ValueError("unexpected %r" % text[i])
            self.tokens.append((m.lastindex, m.group(m.lastindex)))
            i = m.end()
        self.tokens.append((0, ""))
        self.pos = self.depth = self.operators = 0
        self.run = self.ternary()
        if self.tokens[self.pos][0]:
            raise ValueError("unexpected %r" % self.tokens[self.pos][1])

    def take(self, *options):
        kind, text = self.tokens[self.pos]
        if kind == 3 and text in options:
            self.pos += 1
            return text
        return None

    def need(self, option):
        if not self.take(option):
            raise ValueError("expected %r" % option)

    def nested(self, rule):
        """At most 64 levels: a formula may come from the network, and must not overflow the stack."""
        self.depth += 1
        if self.depth > 64:
            raise ValueError("nested too deeply")
        result = rule()
        self.depth -= 1
        return result

    def ternary(self):
        test = self.level(0)
        if not self.take("?"):
            return test
        yes = self.nested(self.ternary)
        self.need(":")
        no = self.nested(self.ternary)
        return lambda v: yes(v) if test(v) != 0 else no(v)

    def level(self, n):
        if n == len(LEVELS):
            return self.unary()
        left = self.level(n + 1)
        while True:
            op = self.take(*LEVELS[n])
            if not op:
                return left
            self.operators += 1
            if self.operators > 300:
                raise ValueError("too many operators")
            left = (lambda f, a, b: lambda v: f(a(v), b(v)))(OPERATORS[op], left, self.level(n + 1))
            if n == 2:  # comparisons do not chain
                return left

    def unary(self):
        op = self.take("-", "+", "!")
        if op:
            a = self.nested(self.unary)
            return {"-": lambda v: -a(v), "+": a, "!": lambda v: float(a(v) == 0)}[op]
        a = self.primary()
        if self.take("^"):  # binds tighter than unary minus, right associative
            b = self.nested(self.unary)
            return lambda v: power(a(v), b(v))
        return a

    def primary(self):
        if self.take("("):
            inner = self.nested(self.ternary)
            self.need(")")
            return inner
        kind, text = self.tokens[self.pos]
        self.pos += 1
        if kind == 1:
            number = float(text)
            return lambda v: number
        if kind != 2:
            raise ValueError("unexpected %r" % text)
        if self.take("("):
            args = []
            if not self.take(")"):
                args.append(self.nested(self.ternary))
                while self.take(","):
                    args.append(self.nested(self.ternary))
                self.need(")")
            lo, hi, fn = FUNCTIONS.get(text) or (1, 0, None)
            if not lo <= len(args) <= hi:
                raise ValueError("bad call to %s" % text)
            return lambda v: float(fn(*[a(v) for a in args]))
        if text in ("true", "false"):
            return lambda v: float(text == "true")
        if text not in self.names:
            raise ValueError("unknown name %s" % text)
        return lambda v: v[text]


# ── 4. Custom strategies ───────────────────────────────────────────────────
AXES = {"smallestwidth": "smallestWidth", "smallest_width": "smallestWidth", "width": "width", "height": "height", "min": "min",
        "max": "max", "diagonal": "diagonal", "perimeter": "perimeter"}
DEVICES = ["phone", "tablet", "desktop", "tv", "watch", "car", "vr"]
CURVES = {"linear": {}, "power": {"exponent": 0.75}, "logarithmic": {"k": 0.4}, "interpolated": {"t": 0.5}, "constant": {"factor": 1.0}}
DEFAULTS = {"reference": (BASE_W, BASE_H), "axis": "smallestWidth", "curve": ("linear", {}), "multiplier": 1.0, "ar": False,
            "fontMax": math.inf, "ignoreMultiWindow": False, "rules": ()}
BUILT_IN = {
    "scaled": {}, "power": {"curve": "power"}, "logarithmic": {"curve": "logarithmic"}, "interpolated": {"curve": "interpolated"},
    "diagonal": {"axis": "diagonal"}, "perimeter": {"axis": "perimeter"}, "fixed": {"curve": "constant"},
    "tabletFriendly": {"clamp": {"max": 1.8}, "rules": [{"name": "large", "when": {"device": ["tablet", "desktop"]},
                                                          "set": {"curve": {"type": "power", "exponent": 0.5}}}]},
    "compactFirst": {"reference": {"width": 360, "height": 640}, "curve": "interpolated", "clamp": {"min": 0.9, "max": 1.4}},
    "tvSafe": {"rules": [{"name": "tv", "when": {"device": "tv"},
                          "set": {"axis": "height", "reference": {"width": 960, "height": 540}, "clamp": {"min": 1, "max": 2}}}]},
    "wearable": {"rules": [{"name": "watch", "when": {"device": "watch"},
                            "set": {"axis": "min", "reference": {"width": 192, "height": 192}, "clamp": {"min": 0.85, "max": 1.15}}}]},
    "gameHud": {"axis": "min", "curve": {"type": "power", "exponent": 0.85}, "aspectRatio": True,
                "clamp": {"min": 0.75, "max": 2.5}, "fontScale": "ignore"},
    "readableText": {"curve": {"type": "logarithmic", "k": 0.4}, "fontScale": {"max": 1.3}},
}


def check(ok, message):
    if not ok:
        raise ValueError(message)


def typed(v, kinds, name):
    """None passes; a boolean is never accepted as a number."""
    check(v is None or (isinstance(v, kinds) and (kinds is bool or not isinstance(v, bool))), "%s has the wrong type" % name)
    if kinds == (int, float) and v is not None:
        check(math.isfinite(v) and abs(v) < 3.5e38, "%s must be finite" % name)
    return v


def num(o, key, default=None):
    v = typed(o.get(key), (int, float), key)
    return default if v is None else float(v)


def span(o, key):
    r = typed(o.get(key), dict, key) or {}
    return num(r, "min"), num(r, "max")


def read_curve(v):
    if isinstance(v, str):
        v = {"type": v}
    check(isinstance(v, dict) and isinstance(v.get("type"), str), "curve needs a type")
    kind = v["type"]
    if kind in CURVES:
        return kind, {k: num(v, k, d) for k, d in CURVES[kind].items()}
    if kind == "expression":
        check(isinstance(v.get("expression"), str), "expression is required")
        return kind, Formula(v["expression"], CURVE_NAMES)
    check(kind == "breakpoints" and isinstance(v.get("points"), list) and v["points"], "unknown curve or no points")
    points = []
    for p in v["points"]:
        check(isinstance(p, dict), "point must be an object")
        at, f = num(p, "at"), num(p, "factor")
        check(at is not None and at >= 0 and f is not None, "bad breakpoint")
        points.append((at, f))
    return kind, sorted(points, key=lambda p: p[0])


def read_patch(o):
    p = {}
    if isinstance(o.get("reference"), dict):
        r = num(o["reference"], "width", BASE_W), num(o["reference"], "height", BASE_H)
        check(min(r) > 0, "reference must be > 0")
        p["reference"] = r
    if isinstance(o.get("axis"), str):
        check(o["axis"].lower() in AXES, "unknown axis")
        p["axis"] = AXES[o["axis"].lower()]
    if o.get("curve") is not None:
        p["curve"] = read_curve(o["curve"])
    p["multiplier"] = num(o, "multiplier")
    p["minFactor"], p["maxFactor"] = span(o, "clamp")
    p["minValue"], p["maxValue"] = span(o, "valueClamp")
    ar = o.get("aspectRatio")
    check(ar is None or isinstance(ar, (bool, dict)), "aspectRatio must be a boolean or an object")
    if isinstance(ar, dict):
        enabled = typed(ar.get("enabled"), bool, "enabled")
        p["ar"] = True if enabled is None else enabled
        p["k"] = num(ar, "sensitivity")
    elif ar is not None:
        p["ar"] = ar
    if p.get("k") is None:
        p["k"] = num(o, "sensitivity")
    font = o.get("fontScale")
    if font is not None:
        if isinstance(font, dict):
            p["fontMax"] = num(font, "max")
            check(p["fontMax"] is not None and p["fontMax"] > 0, "fontScale.max must be > 0")
        else:
            check(font in ("follow", "ignore"), "bad fontScale")
            p["fontMax"] = math.inf if font == "follow" else None
            p["fontIgnore"] = font == "ignore"
    p["ignoreMultiWindow"] = typed(o.get("ignoreMultiWindow"), bool, "ignoreMultiWindow")
    formula = typed(o.get("formula"), str, "formula")
    p["formula"] = None if formula is None else Formula(formula)
    return {k: v for k, v in p.items() if v is not None}


def read_when(o):
    c = {k: span(o, k) for k in ("smallestWidth", "width", "height", "aspectRatio")}
    d = o.get("device")
    d = [d] if isinstance(d, str) else d
    check(d is None or isinstance(d, list), "device must be a string or an array")
    for x in d or []:
        check(isinstance(x, str) and x.lower() in DEVICES, "unknown device")
    orientation = o.get("orientation")
    check(not isinstance(orientation, str) or orientation in ("portrait", "landscape"), "unknown orientation")
    return c, d and [x.lower() for x in d], orientation, typed(o.get("multiWindow"), bool, "multiWindow")


def validate(c):
    for lo, hi in (("minFactor", "maxFactor"), ("minValue", "maxValue")):
        check(c.get(lo) is None or c.get(hi) is None or c[lo] <= c[hi], "min must be <= max")
    check(all(c.get(k) is None or c[k] >= 0 for k in ("minValue", "maxValue")), "value bounds must be >= 0")


def merge(c, patch):
    out = dict(c, **patch)
    if "fontMax" in patch and "fontIgnore" not in patch:
        out["fontIgnore"] = False
    return out


def read_strategy(o, parent):
    c = merge(parent, read_patch(o))
    for key, fields in (("clamp", ("minFactor", "maxFactor")), ("valueClamp", ("minValue", "maxValue")), ("formula", ("formula",))):
        if key in o and o[key] is None:  # an explicit null drops the inherited value
            for f in fields:
                c[f] = None
    rules = o.get("rules")
    check(rules is None or isinstance(rules, list), "rules must be an array")
    own = []
    for r in rules or []:
        check(isinstance(r, dict) and isinstance(r.get("set"), dict), "a rule needs 'set'")
        own.append((r.get("name"), read_when(typed(r.get("when"), dict, "when") or {}), read_patch(r["set"])))
    c["rules"] = tuple(parent["rules"]) + tuple(own)
    validate(c)
    for _, _, patch in c["rules"]:
        validate(merge(c, patch))
    return c


def load(text):
    def refuse(name):
        raise ValueError(name)
    depth = 0
    for token in re.findall(r'"(?:[^"\\]|\\.)*"|[][{}]', text):
        depth += {"[": 1, "{": 1, "]": -1, "}": -1}.get(token, 0)
        check(depth <= 64, "nested too deeply")
    root = json.loads(text, parse_constant=refuse)
    items, default = root, None
    if isinstance(root, dict):
        items = [root]
        if "strategies" in root:
            check(not isinstance(root.get("version"), (int, float)) or root["version"] < 2, "unsupported version")
            items, default = root["strategies"], root.get("default")
    check(isinstance(items, list), "strategies must be an array")
    raw = {}
    for o in items:
        check(isinstance(o, dict) and isinstance(o.get("id"), str) and o["id"].strip() and o["id"] not in raw, "bad strategy or id")
        raw[o["id"]] = o
    known = {k.lower(): k for k in BUILT_IN}
    done = {}

    def build(sid, stack):
        if sid in done:
            return done[sid]
        check(sid not in stack, "cyclic extends")
        parent, up = DEFAULTS, raw[sid].get("extends")
        if isinstance(up, str):
            if up in raw:
                parent = build(up, stack + [sid])
            else:
                name = known.get(up.lower())
                check(name, "extends an unknown strategy")
                parent = read_strategy(BUILT_IN[name], DEFAULTS)
        done[sid] = read_strategy(raw[sid], parent)
        return done[sid]
    for sid in raw:
        build(sid, [])
    check(not isinstance(default, str) or default in done or default.lower() in known, "unknown default")
    return done


def read_axis(axis, w, h, sw):
    lo, hi = sorted((w, h))
    return float({"smallestWidth": sw, "width": w, "height": h, "min": lo, "max": hi,
                  "diagonal": math.hypot(lo, hi), "perimeter": lo + hi}[axis])


def matches(when, s, ar):
    ranges, devices, orientation, multi = when
    values = dict(s, aspectRatio=ar)
    return (all((lo is None or values[k] >= lo) and (hi is None or values[k] < hi) for k, (lo, hi) in ranges.items())
            and (devices is None or s["device"] in devices)
            and (orientation is None or s["landscape"] == (orientation == "landscape"))
            and (multi is None or s["multiWindow"] == multi))


def interpolate(points, x):
    if x <= points[0][0]:
        return points[0][1]
    for (x0, y0), (x1, y1) in zip(points, points[1:]):
        if x <= x1:
            return y1 if x1 <= x0 else y0 + (y1 - y0) * (x - x0) / (x1 - x0)
    return points[-1][1]


def custom(c, s, base):
    lo, hi = sorted((s["width"], s["height"]))
    ar = hi / lo if lo > 0 else 1.0
    applied = []
    for i, (name, when, patch) in enumerate(c["rules"]):
        if matches(when, s, ar):
            c = merge(c, patch)
            applied.append(name or "#%d" % i)
    rw, rh = c["reference"]
    axis = read_axis(c["axis"], s["width"], s["height"], s["smallestWidth"])
    ref = read_axis(c["axis"], rw, rh, min(rw, rh))
    ratio = axis / ref
    v = {"sw": s["smallestWidth"], "width": s["width"], "height": s["height"], "shortSide": lo, "longSide": hi,
         "diagonal": math.hypot(lo, hi), "perimeter": lo + hi, "aspectRatio": ar, "density": s["density"], "fontScale": s["fontScale"],
         "landscape": s["landscape"], "portrait": not s["landscape"], "multiWindow": s["multiWindow"], "pi": math.pi, "e": math.e,
         "ratio": ratio, "axis": axis, "ref": ref, "refWidth": rw, "refHeight": rh}
    v.update({d: d == s["device"] for d in DEVICES})
    v = {k: float(x) for k, x in v.items()}
    skip = c["ignoreMultiWindow"] and s["multiWindow"]
    f = 1.0
    if not skip:
        kind, p = c["curve"]
        f = {"linear": lambda: ratio, "power": lambda: ratio ** p["exponent"], "logarithmic": lambda: 1 + p["k"] * math.log(ratio),
             "interpolated": lambda: 1 + (ratio - 1) * p["t"], "constant": lambda: p["factor"], "breakpoints": lambda: interpolate(p, axis),
             "expression": lambda: p.run(v)}[kind]()
        f *= c["multiplier"]
        if c["ar"]:
            f *= 1 + c.get("k", SENSITIVITY) * math.log(ar / REFERENCE_AR)
        if c.get("minFactor") is not None:
            f = max(f, c["minFactor"])
        if c.get("maxFactor") is not None:
            f = min(f, c["maxFactor"])
    out = base * f
    if out:  # bounds act on the magnitude; zero stays zero
        size = abs(out)
        size = max(size, c["minValue"]) if c.get("minValue") is not None else size
        size = min(size, c["maxValue"]) if c.get("maxValue") is not None else size
        out = math.copysign(size, out)
    if c.get("formula") and not skip:
        out = c["formula"].run(dict(v, base=base, scaled=out, factor=f))
    font = 1.0 if c.get("fontIgnore") else min(s["fontScale"], c["fontMax"])
    return {"factor": f, "dp": out, "spDp": out * font, "rules": applied}


# ── 5. Adapter ─────────────────────────────────────────────────────────────
_documents = {}


def answer(op, c):
    s = c.get("screen")
    if op == "factor":
        return {"value": factor(c["strategy"], s, c["qualifier"], c["inverter"], c["aspectRatio"], c["ignoreMultiWindow"], c["sensitivity"])}
    if op == "name":
        axis = {"s": "SMALL_WIDTH", "h": "HEIGHT", "w": "WIDTH"}[c["axis"]]
        inverter = "DEFAULT"
        if c["token"]:  # <orientation in which it acts><axis it reads then>
            inverter = next(k for k, (start, o, target) in INVERTERS.items()
                            if start == axis and o[0] == c["token"][0].lower() and target[0] == c["token"][1].upper())
        return {"value": c["base"] * factor(c["strategy"], s, axis, inverter, c["aspectRatio"], c["ignoreMultiWindow"])}
    if op == "size":
        v = c["base"] * factor(c["strategy"], s)
        v *= s["fontScale"] if c["kind"] == "sp" else 1
        return {"value": v * s["density"] if c["px"] else v}
    if op == "space":
        return {"value": c["percent"] / 100 * axis_dp(s, c["axis"])}
    if op in ("unit", "radius"):
        dp = c["value"] if c["unit"] == "dp" else c["value"] / {"mm": 25.4, "cm": 2.54, "inch": 1}[c["unit"]] * c["ppi"] / c["density"]
        if op == "radius":
            return {"value": dp / (2 if c["from"] == "diameter" else 2 * math.pi)}
        return {"value": dp * {"dp": 1, "px": c["density"], "sp": 1 / c["fontScale"]}[c["to"]]}
    if op == "resize":
        return {"value": max([x for x in resize_steps(c["min"], c["max"], c["step"]) if x <= c["limit"]], default=0.0)}
    if op == "resizeSteps":
        steps = resize_steps(c["min"], c["max"], c["step"])
        return {"count": len(steps), "first": steps[0], "last": steps[-1]}
    if op == "expression":
        try:
            config = dict(DEFAULTS, formula=Formula(c["formula"]))
        except ValueError:
            return {"error": True}
        v = custom(config, s, c["base"])["dp"]
        return {"value": v} if math.isfinite(v) else {"nonFinite": True}
    if op == "document":
        try:
            load(c["document"])
            return {"accepted": True}
        except ValueError:
            return {"accepted": False}
    if op == "custom":
        if c["document"] not in _documents:
            _documents[c["document"]] = load(c["document"])
        return custom(_documents[c["document"]][c["strategy"]], s, c["base"])
    return {"unsupported": "unknown operation " + op}


def main(requests, answers):
    with open(requests, encoding="utf8") as f, open(answers, "w", encoding="utf8") as out:
        for line in f:
            r = json.loads(line)
            out.write(json.dumps(dict(answer(r["op"], r["in"]), id=r["id"])) + "\n")


if __name__ == "__main__":
    main(*sys.argv[1:3])
