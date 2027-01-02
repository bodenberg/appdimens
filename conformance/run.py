#!/usr/bin/env python3
"""Runs the AppDimens conformance vectors against one implementation. Standard library only.

    python3 conformance/run.py -- <adapter command>             run an adapter and check it
    python3 conformance/run.py --write requests.jsonl           only write the requests
    python3 conformance/run.py --check answers.jsonl            only check answers

The adapter is any program. It gets two extra arguments, the requests file and the answers file
(also in APPDIMENS_REQUESTS and APPDIMENS_ANSWERS), reads one JSON object per line
{"id", "op", "in"} and writes one per line {"id", ...result}. See README.md.
"""
import argparse
import json
import math
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
SUITES = ["factors", "factors-edge", "window-fraction", "names", "size", "space", "units", "radius", "resize", "resize-steps", "expressions", "documents", "custom", "custom-edge"]
KERNEL = {"relative": 3e-6, "absolute": 1e-6}


def load(name):
    with open(os.path.join(HERE, "vectors", name + ".json"), encoding="utf8") as f:
        return json.load(f)


def factor_cases():
    table = load("factors")
    for n, c in enumerate(table["cases"]):
        w, h = c["w"], c["h"]
        screen = {"width": w, "height": h, "smallestWidth": min(w, h), "density": c["density"], "fontScale": c["fontScale"],
                  "landscape": w > h, "multiWindow": c["multiWindow"], "device": "tablet" if min(w, h) >= 600 else "phone"}
        for strategy, values in c["factors"].items():
            for i, expected in enumerate(values):
                v = table["variants"][i // 4]
                yield ("factors-%02d-%s-%s%s%s" % (n, strategy, v["axis"] + v["token"], "i" * (i >> 1 & 1), "a" * (i & 1)), "factor",
                       {"strategy": strategy, "qualifier": v["qualifier"], "inverter": v["inverter"], "aspectRatio": bool(i & 1),
                        "ignoreMultiWindow": bool(i & 2), "sensitivity": None, "screen": screen}, {"value": expected}, KERNEL)
        for strategy, expected in c["customK001"].items():
            yield ("factors-%02d-%s-k001" % (n, strategy), "factor",
                   {"strategy": strategy, "qualifier": "SMALL_WIDTH", "inverter": "DEFAULT", "aspectRatio": True,
                    "ignoreMultiWindow": False, "sensitivity": 0.01, "screen": screen}, {"value": expected}, KERNEL)


def custom_cases():
    table = load("custom-strategies")
    document = json.dumps(table["document"])
    tolerance = {"relative": 1e-5, "absolute": 1e-5}
    for n, c in enumerate(table["cases"]):
        yield ("custom-%04d" % n, "custom",
               {"document": document, "strategy": c["strategy"], "base": c["base"], "screen": table["screens"][c["screen"]]},
               {"factor": c["factor"], "dp": c["dp"], "spDp": c["spDp"], "rules": c["rules"]}, tolerance)


def cases(suites):
    for name in suites:
        if name == "factors":
            yield from ((name,) + c for c in factor_cases())
        elif name == "custom":
            yield from ((name,) + c for c in custom_cases())
        else:
            table = load(name)
            shared = {"document": table["document"]} if "document" in table else {}
            for c in table["cases"]:
                yield name, c["id"], table["op"], dict(c["in"], **shared), c["out"], table["tolerance"]


def same(expected, got, tol):
    if isinstance(expected, bool) or not isinstance(expected, (int, float)):
        return type(expected) is type(got) and expected == got
    if isinstance(got, bool) or not isinstance(got, (int, float)) or not math.isfinite(got):
        return False
    return abs(got - expected) <= max(tol["absolute"], tol["relative"] * abs(expected))


def matches(expected, got, tol):
    return set(got) - {"id"} == set(expected) and all(same(expected[k], got[k], tol) for k in expected)


def read_answers(path):
    answers = {}
    with open(path, encoding="utf8") as f:
        for number, line in enumerate(f, 1):
            if line.strip():
                a = json.loads(line)
                if a["id"] in answers:
                    raise SystemExit("line %d: %s answered twice" % (number, a["id"]))
                answers[a["id"]] = a
    return answers


def check(suites, answers, show, tolerated=()):
    """Prints one line per suite and returns (failed, unsupported, total)."""
    failed = unsupported = total = 0
    known, passed_now = set(), []
    for name in suites:
        bad, gaps, count = [], {}, 0
        for _, cid, op, given, expected, tol in cases([name]):
            count += 1
            known.add(cid)
            got = answers.get(cid)
            if got is None:
                bad.append((cid, given, expected, "no answer"))
            elif "unsupported" in got:
                gaps[got["unsupported"]] = gaps.get(got["unsupported"], 0) + 1
            elif cid in tolerated:
                if matches(expected, got, tol):
                    passed_now.append(cid)
                else:
                    gaps["known failure " + cid] = 1
            elif not matches(expected, got, tol):
                bad.append((cid, given, expected, {k: v for k, v in got.items() if k != "id"}))
        gap = sum(gaps.values())
        print("%-13s %6d cases  %6d passed  %5d failed  %5d not supported" % (name, count, count - len(bad) - gap, len(bad), gap))
        for reason, n in gaps.items():
            print("    not supported (%d): %s" % (n, reason))
        for cid, given, expected, got in bad[:show]:
            given = {k: v for k, v in given.items() if k != "document" or op == "document"}
            print("    %s %s\n        expected %s\n        got      %s" % (cid, json.dumps(given), json.dumps(expected), json.dumps(got)))
        if len(bad) > show:
            print("    ... and %d more" % (len(bad) - show))
        failed, unsupported, total = failed + len(bad), unsupported + gap, total + count
    for cid in passed_now:
        print("%s passes now: remove its --known-failure" % cid)
    failed += len(passed_now)
    strangers = [cid for cid in answers if cid not in known]
    if strangers:
        print("%d answers for ids that were not asked, for example %s" % (len(strangers), strangers[0]))
        failed += len(strangers)
    return failed, unsupported, total


def write_requests(suites, path):
    with open(path, "w", encoding="utf8") as f:
        for _, cid, op, given, _, _ in cases(suites):
            f.write(json.dumps({"id": cid, "op": op, "in": given}) + "\n")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--suite", action="append", choices=SUITES, help="only this suite (repeatable)")
    p.add_argument("--show", type=int, default=3, help="failures to print per suite")
    p.add_argument("--allow-unsupported", action="store_true", help="exit 0 even if some cases are not supported")
    p.add_argument("--known-failure", action="append", default=[], metavar="ID", help="report this case as not supported; it is an error once it passes")
    p.add_argument("--write", metavar="FILE")
    p.add_argument("--check", metavar="FILE")
    p.add_argument("command", nargs="*")
    a = p.parse_args()
    suites = a.suite or SUITES
    if sum(map(bool, (a.write, a.check, a.command))) != 1:
        p.error("give exactly one of --write, --check or an adapter command after --")
    if a.write:
        return write_requests(suites, a.write)
    if a.check:
        result = check(suites, read_answers(a.check), a.show, a.known_failure)
    else:
        with tempfile.TemporaryDirectory() as tmp:
            requests, out = os.path.join(tmp, "requests.jsonl"), os.path.join(tmp, "answers.jsonl")
            write_requests(suites, requests)
            env = dict(os.environ, APPDIMENS_REQUESTS=requests, APPDIMENS_ANSWERS=out)
            code = subprocess.run(a.command + [requests, out], env=env).returncode
            if code:
                raise SystemExit("the adapter exited with %d" % code)
            result = check(suites, read_answers(out), a.show, a.known_failure)
    failed, unsupported, total = result
    print("%d cases, %d failed, %d not supported" % (total, failed, unsupported))
    if failed or (unsupported and not a.allow_unsupported):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
