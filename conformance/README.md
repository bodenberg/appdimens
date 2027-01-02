# AppDimens conformance kit

One set of neutral test cases that any AppDimens library, in any language, can run to prove it computes the same numbers as
the others.

| Path | What it is |
|---|---|
| [`SPEC.md`](SPEC.md) | the rules in plain formulas |
| [`vectors/`](vectors) | the cases, as JSON |
| [`run.py`](run.py) | sends the cases to an implementation and checks the answers (Python 3, no packages) |
| [`oracle/oracle.py`](oracle/oracle.py) | independent second implementation, and the shortest complete adapter to copy |
| [`adapters/`](adapters) | adapters for the existing libraries |
| [`reference/`](reference) | generates the vectors from the source of `appdimens-dynamic` |

## Run it

```bash
python3 conformance/run.py -- python3 conformance/oracle/oracle.py
python3 conformance/run.py -- python3 conformance/adapters/python_adapter.py appdimens-py
python3 conformance/run.py -- python3 conformance/adapters/c_adapter.py appdimens-gtk/include/appdimens   # gtk, qt, lvgl and native games share this core
python3 conformance/run.py -- node conformance/adapters/js_adapter.cjs web appdimens-web                  # after npm ci in appdimens-web
python3 conformance/run.py -- node conformance/adapters/js_adapter.cjs react-native appdimens-react-native
python3 conformance/run.py -- python3 conformance/adapters/flutter_adapter.py appdimens-flutter           # after flutter pub get
python3 conformance/run.py -- dotnet run --project conformance/adapters/dotnet -p:AppDimens="$PWD/appdimens-net-binding/appdimens-net/src" --
python3 conformance/run.py -- php appdimens-php/conformance/adapter.php
python3 conformance/run.py -- cargo run -q --release --manifest-path appdimens-rust/conformance/Cargo.toml
python3 conformance/run.py -- node appdimens-harmonyos/conformance/adapter.cjs                             # after npm ci there
python3 conformance/run.py -- node appdimens-roku/tests/conformance.mjs                                    # after npm ci there
APPDIMENS_HUB=$PWD appdimens-kmp/conformance/run.sh                                                        # JDK 17 and Node
python3 conformance/run.py -- appdimens-go/bin/conformance   # after `go build -o bin/conformance ./conformance` there
```

`--suite names` runs one suite, `--show 20` prints more failures. The exit code is 0 only when every case passes;
`--allow-unsupported` tolerates cases the adapter declared as not supported, and still prints how many and why.
`--known-failure <id>` does the same for one failing case, and turns into an error once that case passes.

## Suites

| Suite | Cases | Checks | SPEC |
|---|---|---|---|
| `factors` | 10 600 | 12 strategies × 11 axis and inverter variants × 4 flags × 20 screens, plus custom sensitivity | 2, 3 |
| `factors-edge` | 1 038 | thresholds, extreme sizes, windows smaller than the device | 2, 3 |
| `window-fraction` | 580 | windows whose size in dp is not whole | 1, 3 |
| `names` | 1 584 | every public short name of the reference | 5 |
| `size` | 360 | dp, sp and em, logical and in pixels | 4 |
| `space` | 72 | percentage of the window | 6 |
| `units` | 120 | mm, cm and inches | 7 |
| `radius` | 16 | radius from diameter or circumference | 7 |
| `resize` | 55 | largest step that fits | 8 |
| `resize-steps` | 11 | the candidates of a range | 8 |
| `expressions` | 263 | text formulas | 10 |
| `documents` | 72 | which JSON documents are accepted | 9.1 |
| `custom` | 540 | the shared custom-strategy fixture | 9 |
| `custom-edge` | 665 | rule borders, inheritance, presets, bounds, font policies | 9 |
| **Total** | **15 976** | | |

## Write an adapter

The runner starts your command with two extra arguments: a file of requests and the file to write the answers to (also in
`APPDIMENS_REQUESTS` and `APPDIMENS_ANSWERS`). Both hold one JSON object per line.

```json
{"id": "names-0000", "op": "name", "in": {"name": "sdp", "strategy": "scaled", "axis": "s", "token": "", "aspectRatio": false, "ignoreMultiWindow": false, "base": 16.0, "screen": {"width": 411, "height": 891, "smallestWidth": 411, "density": 2.625, "fontScale": 1.0, "landscape": false, "multiWindow": true, "device": "phone"}}}
{"id": "names-0000", "value": 21.92}
```

| `op` | Answer |
|---|---|
| `factor`, `name`, `size`, `space`, `unit`, `radius`, `resize` | `{"value": number}` |
| `resizeSteps` | `{"count", "first", "last"}` |
| `expression` | `{"value"}`, `{"nonFinite": true}`, or `{"error": true}` when the text is refused |
| `document` | `{"accepted": true or false}` |
| `custom` | `{"factor", "dp", "spDp", "rules"}` |

If the library has no such feature, answer `{"id", "unsupported": "reason"}`. Never compute the answer in the adapter: call the
library's public function, or the check proves nothing. A target that cannot start a process (a device, a console) can use
`run.py --write requests.jsonl` and later `run.py --check answers.jsonl`.

## Status

Run on 2026-12-27.

| Implementation | Passed | Failed | Not supported |
|---|---|---|---|
| Independent oracle, `appdimens-py`, `appdimens-web`, `appdimens-react-native`, `appdimens-php`, `appdimens-rust`, `appdimens-harmonyos`, `appdimens-go`, `appdimens-flutter`, `appdimens-net-binding`, `appdimens-kmp` (JVM and JavaScript), `appdimens-roku`, C core (`appdimens-gtk`, `-qt`, `-lvgl`, native games) | 15 976 | 0 | 0 |

`appdimens-ios` and `appdimens-games` (.NET, Unity, Godot) run the cases in their own workflows. `appdimens-dynamic` is the
reference: the vectors come from its source.
[The workflow](../.github/workflows/conformance.yml) runs the implementations that pass today and must keep passing.

## Regenerate the vectors

Needs a JDK and Gradle. It compiles the real source files of the reference, so nothing is copied by hand:

```bash
python3 conformance/reference/generate.py --source ../appdimens-dynamic          # writes vectors/
python3 conformance/reference/generate.py --source ../appdimens-dynamic --check  # fails if they differ
```

`factors.json` has the layout the ports use as `tests/golden.json`, and `custom-strategies.json` is the shared fixture of the
custom modules, so those two can be copied into a port as they are.
