#!/usr/bin/env python3
"""Generates the conformance vectors from the reference implementation (appdimens-dynamic).

    python3 conformance/reference/generate.py --source ../appdimens-dynamic
    python3 conformance/reference/generate.py --source ../appdimens-dynamic --check

The Kotlin sources are compiled on a plain JVM; only `android.*` is stubbed (needs JDK 17+ and Gradle, no Android SDK).
One thing is changed: the window sizes, whole numbers on Android, become Float, so that the same formulas also answer for the
windows with a fraction that other platforms have. Whole sizes give the same bits either way. `--check` fails when the committed vectors
differ from what the reference produces.
"""
import argparse
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
VECTORS = os.path.join(os.path.dirname(HERE), "vectors")
sys.path.insert(0, HERE)
import cases  # noqa: E402

SPEC_VERSION = "1.0"
PKG = "com/appdimens/dynamic"

# suite file -> (operation, description, tolerance)
SUITES = {
    "factors-edge": ("factor", "Thresholds, windows smaller than the device, extreme sizes and custom sensitivity.",
                     {"relative": 3e-6, "absolute": 1e-6}),
    "window-fraction": ("factor", "Windows whose size in dp has a fraction. It must be kept.", {"relative": 3e-6, "absolute": 1e-6}),
    "names": ("name", "What each public short name computes (base 16, dp).", {"relative": 3e-6, "absolute": 1e-6}),
    "size": ("size", "Values in dp, text (sp) and text without font scale (em), logical and in pixels.",
             {"relative": 3e-6, "absolute": 1e-6}),
    "space": ("space", "Literal percentage of the window.", {"relative": 1e-6, "absolute": 1e-6}),
    "units": ("unit", "Millimetres, centimetres and inches for a given pixel density.", {"relative": 1e-6, "absolute": 1e-6}),
    "radius": ("radius", "Radius in dp from a diameter or a circumference.", {"relative": 1e-6, "absolute": 1e-6}),
    "resize": ("resize", "Largest step in a range that fits a limit.", {"relative": 1e-6, "absolute": 2e-5}),
    "resize-steps": ("resizeSteps", "The candidates of a range: how many, the first and the last.", {"relative": 1e-6, "absolute": 2e-5}),
    "expressions": ("expression", "Text formulas of the custom strategy.", {"relative": 1e-5, "absolute": 1e-6}),
    "custom-edge": ("custom", "Custom strategies: built-ins, presets, rule boundaries, inheritance, bounds and font scale policies.",
                    {"relative": 1e-5, "absolute": 1e-5}),
    "documents": ("document", "Which strategy documents must be accepted or rejected.", {"relative": 0, "absolute": 0}),
}


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf8") as f:
        f.write(text)


def fractional_windows(src):
    """Makes the window sizes Float in the copied sources."""
    path = os.path.join(src, "android/content/res/Configuration.kt")
    text = open(path, encoding="utf8").read()
    text, n = re.subn(r"(var (?:screenWidthDp|screenHeightDp|smallestScreenWidthDp)) = 0\b", r"\1 = 0f", text)
    write(path, text)
    path = os.path.join(src, "dyn/DimenMetrics.kt")
    text = open(path, encoding="utf8").read()
    text, m = re.subn(r"(val (?:screenWidthDp|screenHeightDp|smallestScreenWidthDp)): Int\b", r"\1: Float", text)
    text = re.sub(r"((?:screenWidthDp|screenHeightDp|smallestScreenWidthDp) = \d+)\b", r"\1f", text)
    text = text.replace(".coerceAtLeast(0)", ".coerceAtLeast(0f)")
    write(path, text)
    if (n, m) != (3, 3):
        sys.exit("the window sizes of the reference changed: update fractional_windows")


def build_project(source, build):
    """Copies the reference sources into a JVM project."""
    spec = importlib.util.spec_from_file_location("parity_generate", os.path.join(source, "tools/parity/generate.py"))
    parity = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(parity)
    src = os.path.join(build, "src/main/kotlin")
    shutil.copytree(os.path.join(source, "tools/parity/stubs/android"), os.path.join(src, "android"))
    core = os.path.join(source, "library/src/main/java", PKG)
    os.makedirs(os.path.join(src, "dyn"))
    for f in ("core/DesignScaleConstants", "core/DimenMetrics", "core/DimenCalculationPlumbing", "core/AspectRatioLookup",
              "core/PercentSpaceMath", "core/ResizeMath", "common/DpQualifier", "common/Inverter", "common/Orientation"):
        shutil.copy(os.path.join(core, f + ".kt"), os.path.join(src, "dyn"))
    for s in ("power", "interpolated", "perimeter", "diagonal", "logarithmic"):
        shutil.copy(os.path.join(source, "library-%s/src/main/java" % s, PKG, s, s.capitalize() + "Factors.kt"),
                    os.path.join(src, "dyn"))
    custom = os.path.join(source, "library-custom/src/main/java", PKG, "custom")
    for f in os.listdir(custom):
        if f != "AndroidScreen.kt":
            shutil.copy(os.path.join(custom, f), os.path.join(src, "dyn"))
    fractional_windows(src)
    # DimenCache pulls in most of Android, so only its constants and calculateRawScaling are copied.
    cache = open(os.path.join(core, "core/DimenCache.kt"), encoding="utf8").read()
    consts = [line for line in cache.splitlines()
              if re.match(r"\s*const val (INV_BASE_RATIO|ADJUSTMENT_SCALE|SENSITIVITY_DEFAULT)\b", line)]
    i = cache.index("fun calculateRawScaling(")
    raw = cache[i:cache.index("\n    }\n", i) + 6]
    write(os.path.join(src, "dyn/DimenCache.kt"),
          "package com.appdimens.dynamic.core\nobject DimenCache {\n" + "\n".join(consts) +
          "\n    @Volatile var currentMetrics: DimenMetrics = DimenMetrics.DEFAULT\n"
          "    val currentLogNormalizedAr get() = currentMetrics.logNormalizedAspectRatio\n"
          "    val currentAspectRatioMul get() = currentMetrics.defaultAspectRatioMultiplier\n    " + raw + "\n}\n")
    kernels = ["library/src/main/java/%s/compose/scaled/DimenSdp.kt:Scaled" % PKG]
    kernels += ["library-%s/src/main/java/%s/compose/%s/Dimen%sDp.kt:%s" % (s, PKG, s, s.capitalize(), s.capitalize())
                for s in cases.STRATEGIES[1:]]
    body = []
    for k in kernels:
        path, name = k.rsplit(":", 1)
        body.append(parity.extract(os.path.join(source, path), "calculate%sDpCompose" % name))
    imports = ["android.content.res.Configuration", "com.appdimens.dynamic.common.DpQualifier",
               "com.appdimens.dynamic.common.Inverter", "com.appdimens.dynamic.core.*"]
    imports += ["com.appdimens.dynamic.%s.%sFactors" % (s, s.capitalize())
                for s in ("power", "interpolated", "perimeter", "diagonal", "logarithmic")]
    # Same package as the custom engine, so its internal JSON parser is visible.
    write(os.path.join(src, "harness/Kernels.kt"), "package com.appdimens.dynamic.custom\n" +
          "\n".join("import " + x for x in imports) + "\n\n" + "\n\n".join(body) + "\n")
    shutil.copy(os.path.join(HERE, "Harness.kt"), os.path.join(src, "harness"))
    write(os.path.join(build, "settings.gradle.kts"),
          'pluginManagement { repositories { gradlePluginPortal(); mavenCentral() } }\nrootProject.name = "conformance"\n')
    write(os.path.join(build, "build.gradle.kts"),
          'plugins { kotlin("jvm") version "2.0.21"; application }\nrepositories { mavenCentral() }\n'
          'application { mainClass.set("com.appdimens.dynamic.custom.HarnessKt") }\n')


def name_arguments(source):
    """short name -> the arguments its declaration in the reference passes, read from the source text."""
    out = {}
    declaration = re.compile(r"val Number\.(\w+): Dp get\(\) = this\.toDynamic\w+Dp\((.*)\)")
    for s in cases.STRATEGIES:
        folder = os.path.join(source, "library" if s == "scaled" else "library-" + s, "src/main/java", PKG, "compose", s)
        for f in sorted(os.listdir(folder)):
            for name, args in declaration.findall(open(os.path.join(folder, f), encoding="utf8").read()):
                inverter = re.search(r"Inverter\.(\w+)", args)
                out[name] = {"qualifier": re.search(r"DpQualifier\.(\w+)", args).group(1),
                             "inverter": inverter.group(1) if inverter else "DEFAULT",
                             "aspectRatio": "applyAspectRatio = true" in args, "ignoreMultiWindow": "ignoreMultiWindows = true" in args}
    return out


def parity_cases(source):
    screens = json.load(open(os.path.join(source, "tools/parity/screens.json"), encoding="utf8"))
    out = []
    for c in screens["cases"]:
        s = cases.screen(c["w"], c["h"], density=c["density"], font=c["fontScale"], multi=c["multiWindow"])
        for name in cases.STRATEGIES:
            for v in screens["variants"]:
                for flags in range(4):
                    out.append({"strategy": name, "qualifier": v["qualifier"], "inverter": v["inverter"],
                                "aspectRatio": bool(flags & 1), "ignoreMultiWindow": bool(flags & 2), "sensitivity": None, "screen": s})
        for name in ("scaled", "auto"):
            out.append({"strategy": name, "qualifier": "SMALL_WIDTH", "inverter": "DEFAULT", "aspectRatio": True,
                        "ignoreMultiWindow": False, "sensitivity": 0.01, "screen": s})
    return screens, out


def factor_table(screens, values):
    """The factor table keeps the layout that the ports already read as tests/golden.json."""
    it = iter(values)
    n = len(screens["variants"]) * 4
    out = []
    for c in screens["cases"]:
        case = {k: c[k] for k in ("w", "h", "density", "fontScale", "multiWindow")}
        case["factors"] = {s: [next(it)["value"] for _ in range(n)] for s in cases.STRATEGIES}
        case["customK001"] = {s: next(it)["value"] for s in ("scaled", "auto")}
        out.append(case)
    return {"source": "appdimens-dynamic", "layout": "factors[strategy][variant*4+flags]; flags bit0=a, bit1=i",
            "strategies": cases.STRATEGIES, "variants": screens["variants"], "cases": out}


def rows(items):
    return "[\n" + ",\n".join(json.dumps(x, ensure_ascii=False, separators=(",", ":")) for x in items) + "\n]"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--source", required=True, help="path of an appdimens-dynamic checkout")
    ap.add_argument("--check", action="store_true", help="compare with the committed vectors, write nothing")
    args = ap.parse_args()
    source = os.path.abspath(args.source)

    screens, table = parity_cases(source)
    inputs = {"factors-edge": cases.factor_edge(), "window-fraction": cases.window_fraction(),
              "names": cases.names(), "size": cases.size(), "space": cases.space(), "units": cases.units(), "radius": cases.radius(),
              "resize": cases.resize(), "resize-steps": cases.resize_steps(), "expressions": cases.expressions(), "custom-edge": cases.custom_edge(),
              "documents": cases.documents()}
    requests = [("factor", c) for c in table]
    declared = name_arguments(source)
    for name, items in inputs.items():
        requests += [(SUITES[name][0], dict(c, **declared[c["name"]]) if name == "names" else c) for c in items]

    build = tempfile.mkdtemp(prefix="appdimens-conformance-")
    try:
        build_project(source, build)
        write(os.path.join(build, "in.json"), json.dumps([{"op": op, "in": c} for op, c in requests]))
        run = subprocess.run(["gradle", "-q", "--no-daemon", "run", "--args=in.json out.jsonl"], cwd=build,
                             capture_output=True, text=True)
        if run.returncode:
            sys.exit(run.stdout + run.stderr)
        with open(os.path.join(build, "out.jsonl"), encoding="utf8") as f:
            results = [json.loads(line) for line in f]
    finally:
        shutil.rmtree(build, ignore_errors=True)
    if len(results) != len(requests):
        sys.exit("the reference answered %d of %d cases" % (len(results), len(requests)))

    files = {}
    t = factor_table(screens, results[:len(table)])
    head = {k: v for k, v in t.items() if k != "cases"}
    files["factors.json"] = json.dumps(head)[:-1] + ', "cases": ' + rows(t["cases"]) + "}\n"
    pos = len(table)
    for name, items in inputs.items():
        op, about, tolerance = SUITES[name]
        out = []
        shared = {"document": items[0]["document"]} if op == "custom" else {}  # stored once, not in every case
        for n, c in enumerate(items):
            given = {k: v for k, v in c.items() if k not in shared}
            out.append({"id": (op == "document" and c["name"]) or "%s-%04d" % (name, n), "in": given, "out": results[pos + n]})
        pos += len(items)
        head = {"spec": SPEC_VERSION, "suite": name, "op": op, "description": about, "tolerance": tolerance, **shared}
        files[name + ".json"] = json.dumps(head)[:-1] + ', "cases": ' + rows(out) + "}\n"
    fixture = os.path.join(source, "library-custom/src/test/resources/custom-strategy-fixture.json")
    files["custom-strategies.json"] = open(fixture, encoding="utf8").read()

    stale = []
    for name, text in files.items():
        path = os.path.join(VECTORS, name)
        current = open(path, encoding="utf8").read() if os.path.exists(path) else None
        if current != text:
            stale.append(name)
            if not args.check:
                write(path, text)
    if args.check and stale:
        sys.exit("vectors differ from the reference: " + ", ".join(stale))
    print("%d cases, %s" % (len(requests), "vectors match the reference" if args.check else "written: " + (", ".join(stale) or "no change")))


if __name__ == "__main__":
    main()
