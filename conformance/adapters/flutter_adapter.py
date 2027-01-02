#!/usr/bin/env python3
"""appdimens-flutter. Needs `flutter` on the PATH and `flutter pub get` done in the library.

    python3 conformance/run.py --allow-unsupported -- python3 conformance/adapters/flutter_adapter.py <appdimens-flutter>

Dart has no reflection under `flutter test`, so this writes a test that lists every short name the
packages declare, runs it in packages/appdimens_bom (which depends on all of them) and removes it.
"""
import os
import re
import subprocess
import sys

STRATEGIES = ["scaled", "auto", "percent", "power", "fluid", "interpolated", "logarithmic", "diagonal", "perimeter", "fit", "fill", "density"]

DART = r"""
import 'dart:convert';
import 'dart:io';

import 'package:appdimens_bom/appdimens_bom.dart';
import 'package:flutter_test/flutter_test.dart';

final names = <String, double Function(num)>{
%(names)s
};
final formulas = <String, StrategyFormula>{
%(formulas)s
};
const prefixes = {
  'scaled': '', 'auto': 'a', 'percent': 'p', 'power': 'pw', 'fluid': 'f', 'interpolated': 'i', 'logarithmic': 'log',
  'diagonal': 'dg', 'perimeter': 'pr', 'fit': 'ft', 'fill': 'fl', 'density': 'd',
};
const qualifiers = {'SMALL_WIDTH': DpQualifier.smallWidth, 'WIDTH': DpQualifier.width, 'HEIGHT': DpQualifier.height};
const inverters = {
  'DEFAULT': Inverter.standard, 'PH_TO_LW': Inverter.phToLw, 'PW_TO_LH': Inverter.pwToLh, 'LH_TO_PW': Inverter.lhToPw,
  'LW_TO_PH': Inverter.lwToPh, 'SW_TO_LH': Inverter.swToLh, 'SW_TO_LW': Inverter.swToLw, 'SW_TO_PH': Inverter.swToPh,
  'SW_TO_PW': Inverter.swToPw,
};
final documents = <String, Map<String, ScalingStrategy>>{};

double number(Object? v) => (v as num).toDouble();

ScreenConfiguration configuration(Map s) => ScreenConfiguration(
      screenWidthDp: (s['width'] as num).toInt(),
      screenHeightDp: (s['height'] as num).toInt(),
      smallestScreenWidthDp: (s['smallestWidth'] as num).toInt(),
      exactWidthDp: number(s['width']),
      exactHeightDp: number(s['height']),
      exactSmallestWidthDp: number(s['smallestWidth']),
      densityDpi: (number(s['density']) * 160).round(),
      fontScale: number(s['fontScale']),
      orientation: s['landscape'] as bool ? ScreenConfiguration.orientationLandscape : ScreenConfiguration.orientationPortrait,
    );

ScreenSnapshot snapshot(Map s) => ScreenSnapshot(
      widthDp: number(s['width']),
      heightDp: number(s['height']),
      smallestWidthDp: number(s['smallestWidth']),
      density: number(s['density']),
      fontScale: number(s['fontScale']),
      isLandscape: s['landscape'] as bool,
      isMultiWindow: s['multiWindow'] as bool,
      device: DeviceClass.fromJson(s['device'] as String),
    );

Map<String, Object?> value(double v) => v.isFinite ? {'value': v} : {'nonFinite': true};
Map<String, Object?> unsupported(String why) => {'unsupported': why};

double factor(Map c) {
  final s = c['screen'] as Map;
  final q = qualifiers[c['qualifier']]!, inverter = inverters[c['inverter']]!;
  final ignore = c['ignoreMultiWindow'] as bool, ar = c['aspectRatio'] as bool;
  final k = (c['sensitivity'] as num?)?.toDouble();
  if (c['strategy'] == 'scaled') {
    return DimenScaledEngine.calculateScaledDp(1, configuration(s), q, inverter, ignore, ar, k, knownInMultiWindow: s['multiWindow'] as bool);
  }
  return StrategyResolution.value(1, formulas[c['strategy']]!, q, inverter,
      ignoreMultiWindows: ignore, applyAspectRatio: ar, customSensitivityK: k);
}

Map<String, Object?> size(Map c) {
  final kind = c['kind'] as String, px = c['px'] as bool;
  final name = '${prefixes[c['strategy']]}${{'dp': 'sdp', 'sp': 'ssp', 'em': 'sem'}[kind]}${px ? 'Px' : ''}';
  final read = names[name];
  if (read == null) return unsupported('no $kind${px ? ' pixel' : ''} name for some strategies');
  final v = read(c['base'] as num);
  // `ssp` / `sem` feed `fontSize`, and Flutter's TextScaler multiplies that by the font scale when it draws.
  return value(px || kind == 'dp' ? v : v * number((c['screen'] as Map)['fontScale']));
}

Map<String, Object?> physical(String op, Map c) {
  final scope = FakeAppDimensContext(
      configuration: ScreenConfiguration(densityDpi: (number(c['density']) * 160).round(), fontScale: number(c['fontScale'])));
  final v = number(c['value']), ppi = number(c['ppi']);
  if ((op == 'radius' && c['unit'] != 'dp' || c['to'] == 'sp') && ppi != number(c['density']) * 160) {
    return unsupported('radius helpers and toSpFromMm do not take the real ppi');
  }
  if (op == 'radius') {
    final unit = UnitType.values.byName(c['unit'] as String);
    return value(c['from'] == 'diameter' ? DimenPhysicalUnits.radiusFromDiameter(v, unit, scope: scope)
        : DimenPhysicalUnits.radiusFromCircumference(v, unit, scope: scope));
  }
  if (c['to'] == 'sp') {
    return c['unit'] == 'mm' ? value(DimenPhysicalUnits.toSpFromMm(v, scope: scope)) : unsupported('sp exists only for millimetres');
  }
  final read = {
    'dpmm': DimenPhysicalUnits.toDpFromMm, 'dpcm': DimenPhysicalUnits.toDpFromCm, 'dpinch': DimenPhysicalUnits.toDpFromInch,
    'pxmm': DimenPhysicalUnits.toPxFromMm, 'pxcm': DimenPhysicalUnits.toPxFromCm, 'pxinch': DimenPhysicalUnits.toPxFromInch,
  }['${c['to']}${c['unit']}']!;
  return value(read(v, scope: scope, xdpi: ppi));
}

Map<String, Object?> answer(String op, Map c) {
  switch (op) {
    case 'factor':
      return value(factor(c));
    case 'name':
      final read = names[c['name']];
      return read == null ? unsupported('the name is not declared') : value(read(c['base'] as num));
    case 'size':
      return size(c);
    case 'space':
      final read = {'SMALL_WIDTH': DimenPercent.spaceSw, 'WIDTH': DimenPercent.spaceW, 'HEIGHT': DimenPercent.spaceH}[c['axis']]!;
      return value(read(number(c['percent'])));
    case 'unit':
    case 'radius':
      return physical(op, c);
    case 'resize':
      final steps = ResizeMath.buildResizeStepsPx(number(c['min']), number(c['max']), number(c['step']));
      return value(ResizeMath.findLargestFittingResizePx(steps, (x) => x <= number(c['limit'])));
    case 'resizeSteps':
      final steps = ResizeMath.buildResizeStepsPx(number(c['min']), number(c['max']), number(c['step']));
      return {'count': steps.length, 'first': steps.first, 'last': steps.last};
    case 'expression':
      final ScalingStrategy strategy;
      try {
        strategy = ScalingStrategies.formula(c['formula'] as String);
      } on FormatException {
        return {'error': true};
      } on ArgumentError {
        return {'error': true};
      }
      return value(strategy.resolveScreen(snapshot(c['screen'] as Map)).scale(number(c['base'])));
    case 'document':
      ScalingStrategies.resetForTest();
      try {
        ScalingStrategies.loadJson(c['document'] as String);
        return {'accepted': true};
      } on FormatException {
        return {'accepted': false};
      } on ArgumentError {
        return {'accepted': false};
      }
    case 'custom':
      final loaded = documents.putIfAbsent(c['document'] as String, () {
        ScalingStrategies.resetForTest();
        return ScalingStrategies.loadJson(c['document'] as String);
      });
      final r = loaded[c['strategy']]!.resolveScreen(snapshot(c['screen'] as Map));
      final base = number(c['base']);
      return {'factor': r.factor, 'dp': r.scale(base), 'spDp': r.scaleSpDp(base), 'rules': r.appliedRules};
    default:
      return unsupported(op);
  }
}

void main() {
  test('answers the conformance requests', () {
    final out = StringBuffer();
    for (final line in File(Platform.environment['APPDIMENS_REQUESTS']!).readAsLinesSync()) {
      final r = jsonDecode(line) as Map<String, dynamic>;
      final given = r['in'] as Map<String, dynamic>, s = given['screen'] as Map<String, dynamic>?;
      final metrics = s == null ? DimenMetrics.from(ScreenConfiguration.baseline)
          : DimenMetrics.from(configuration(s), isInMultiWindowMode: s['multiWindow'] as bool);
      Map<String, Object?> got;
      try {
        got = AppDimensScope.withMetrics(metrics, () => answer(r['op'] as String, given));
      } on TypeError catch (e) {
        got = {'crash': '$e'};
      }
      out.writeln(jsonEncode({...got, 'id': r['id']}));
    }
    File(Platform.environment['APPDIMENS_ANSWERS']!).writeAsStringSync(out.toString());
  });
}
"""


def main(root):
    packages = os.path.join(os.path.abspath(root), "packages")
    names = set()
    for s in STRATEGIES:
        folder = os.path.join(packages, "appdimens_flutter/lib/src/scaled" if s == "scaled" else "appdimens_%s/lib/src" % s)
        for f in os.listdir(folder):
            if f.endswith("_extensions.dart"):
                with open(os.path.join(folder, f), encoding="utf8") as source:
                    names |= set(re.findall(r"double get ([a-z]+(?:dp|sp|em)(?:Px|P[hw]|L[hw]|[ai])*)\b", source.read()))
    text = DART % {"names": "\n".join("  '%s': (v) => v.%s," % (n, n) for n in sorted(names)),
                   "formulas": "\n".join("  '%s': Dimen%s.dp," % (s, s.capitalize()) for s in STRATEGIES[1:])}
    package = os.path.join(packages, "appdimens_bom")
    path = os.path.join(package, "test", "conformance_adapter_test.dart")
    if os.path.exists(path):
        raise SystemExit(path + " already exists")
    with open(path, "w", encoding="utf8") as f:
        f.write(text)
    try:
        return subprocess.run(["flutter", "test", "--no-pub", os.path.relpath(path, package)], cwd=package).returncode
    finally:
        os.remove(path)


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1]))
