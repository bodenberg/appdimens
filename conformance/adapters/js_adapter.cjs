/**
 * appdimens-web (webdimens) and appdimens-react-native, from their TypeScript sources.
 *
 *   python3 conformance/run.py -- node conformance/adapters/js_adapter.cjs web <appdimens-web>
 *   python3 conformance/run.py -- node conformance/adapters/js_adapter.cjs react-native <appdimens-react-native>
 *   (React Native needs --allow-unsupported)
 *
 * Run `npm ci` in the library first: its own `typescript` compiles the sources, in memory.
 */
const fs = require('node:fs');
const path = require('node:path');
const Module = require('node:module');

const [kind, root, requestsFile, answersFile] = process.argv.slice(2);
const src = path.resolve(root, 'src');
const ts = require(path.resolve(root, 'node_modules/typescript'));

const compile = (module, file) =>
  module._compile(
    ts.transpileModule(fs.readFileSync(file, 'utf8'), {
      fileName: file,
      compilerOptions: { module: 'CommonJS', target: 'ES2022', jsx: 'react-jsx', esModuleInterop: true },
    }).outputText,
    file,
  );
Module._extensions['.ts'] = compile;
Module._extensions['.tsx'] = compile;
const load = Module._load;
const reactNative = {
  AppState: { addEventListener: () => ({ remove() {} }) },
  Dimensions: { get: () => ({ width: 300, height: 533, scale: 1, fontScale: 1 }), addEventListener: () => ({ remove() {} }) },
  PixelRatio: { get: () => 1, getFontScale: () => 1 },
  Platform: { OS: 'android', select: (o) => o.android ?? o.default },
};
Module._load = function (request, ...rest) {
  return request === 'react-native' ? reactNative : load.call(this, request, ...rest);
};
const from = (file) => require(path.join(src, file));

const PREFIX = {
  scaled: '', auto: 'a', percent: 'p', power: 'pw', fluid: 'f', interpolated: 'i', logarithmic: 'log', diagonal: 'dg',
  perimeter: 'pr', fit: 'ft', fill: 'fl', density: 'd',
};
const KIND = { dp: 'sdp', sp: 'ssp', em: 'sem' };
const UNIT = { mm: 'Mm', cm: 'Cm', inch: 'Inch', dp: 'Dp', px: 'Px', sp: 'Sp' };
const init = (s) => ({
  screenWidthDp: s.width, screenHeightDp: s.height, smallestScreenWidthDp: s.smallestWidth, density: s.density,
  fontScale: s.fontScale, orientation: s.landscape ? 'LANDSCAPE' : 'PORTRAIT', isInMultiWindowMode: s.multiWindow,
});

function web() {
  const runtime = from('core/runtime.ts');
  const { computeFactor } = from('core/strategy.ts');
  const { DimenMetrics } = from('core/metrics.ts');
  const { DpQualifier, Inverter, Orientation } = from('core/enums.ts');
  const defs = Object.fromEntries(from('core/defs.ts').STRATEGY_DEFS.map((d) => [d.id, d]));
  const resize = from('resize.ts');
  const custom = from('custom.ts');
  const units = from('units.ts');
  const space = from('core/space.ts');
  const metrics = (s) => new DimenMetrics({ ...init(s), orientation: Orientation[s.landscape ? 'LANDSCAPE' : 'PORTRAIT'] });
  return {
    factor: (c) => computeFactor(defs[c.strategy], metrics(c.screen), DpQualifier[c.qualifier], Inverter[c.inverter],
      c.ignoreMultiWindow, c.aspectRatio, c.sensitivity),
    name(c) {
      runtime.setMetrics(metrics(c.screen));
      return from(c.strategy === 'scaled' ? 'index.ts' : `${c.strategy}.ts`)[c.name](c.base);
    },
    size(c) {
      runtime.setMetrics(metrics(c.screen));
      const name = PREFIX[c.strategy] + KIND[c.kind] + (c.px ? 'Px' : '');
      return from(c.strategy === 'scaled' ? 'index.ts' : `${c.strategy}.ts`)[name](c.base);
    },
    space(c) {
      runtime.setMetrics(metrics(c.screen));
      return { SMALL_WIDTH: space.spaceSw, WIDTH: space.spaceW, HEIGHT: space.spaceH }[c.axis](c.percent);
    },
    physical(c) {
      runtime.setMetrics({ screenWidthDp: 300, screenHeightDp: 533, density: c.density, fontScale: c.fontScale });
      units.setPhysicalCalibration(c.ppi / c.density); // CSS px per inch
      return units;
    },
    steps: resize.buildResizeStepsPx,
    fit: resize.findLargestFittingResizePx,
    custom,
    formula: (text) => custom.scalingFormula(text),
    reset: custom.resetScalingStrategiesForTest,
    loadDocument: (text) => custom.loadScalingStrategies(text),
  };
}

function native() {
  const { DimenMetrics, INVERTER_INDEX, QUALIFIER_INDEX } = from('core/DimenMetrics.ts');
  const { DimenCache } = from('core/DimenCache.ts');
  const types = from('core/types.ts');
  const resize = from('resize/ResizeMath.ts');
  const custom = from('custom/index.ts');
  const units = from('units/index.ts').DimenPhysicalUnits;
  const space = from('core/percentSpace.ts');
  const input = (s) => ({
    width: s.width, height: s.height, density: s.density, fontScale: s.fontScale, isInMultiWindowMode: s.multiWindow,
  });
  return {
    factor: (c) => new DimenMetrics(input(c.screen)).factor(types.ScalingStrategy[c.strategy.toUpperCase()],
      QUALIFIER_INDEX[c.qualifier], INVERTER_INDEX[c.inverter], (c.aspectRatio ? 1 : 0) | (c.ignoreMultiWindow ? 2 : 0), c.sensitivity),
    name(c) {
      DimenCache.setMetricsOverride(input(c.screen));
      return from(`strategies/${c.strategy}/index.ts`)[c.name](c.base);
    },
    size(c) {
      DimenCache.setMetricsOverride(input(c.screen));
      const v = from(`strategies/${c.strategy}/index.ts`)[PREFIX[c.strategy] + KIND[c.kind] + (c.px ? 'Px' : '')](c.base);
      // `ssp` / `sem` feed `fontSize`, and React Native multiplies that by the font scale when it draws.
      return c.px || c.kind === 'dp' ? v : v * c.screen.fontScale;
    },
    space(c) {
      DimenCache.setMetricsOverride(input(c.screen));
      return { SMALL_WIDTH: space.spaceSw, WIDTH: space.spaceW, HEIGHT: space.spaceH }[c.axis](c.percent);
    },
    physical(c) {
      DimenCache.setMetricsOverride({ width: 300, height: 533, density: c.density, fontScale: c.fontScale });
      units.setDpPerInch(c.ppi / c.density);
      return units;
    },
    steps: resize.buildResizeSteps,
    fit: resize.findLargestFitting,
    custom,
    formula: (text) => custom.scalingFormula(text),
    reset: custom.resetCustomStrategiesForTest,
    loadDocument: (text) => custom.loadCustomStrategies(text),
  };
}

const lib = kind === 'web' ? web() : native();
const snapshot = (s) =>
  lib.custom.screenSnapshot({
    widthDp: s.width, heightDp: s.height, smallestWidthDp: s.smallestWidth, density: s.density, fontScale: s.fontScale,
    isLandscape: s.landscape, isMultiWindow: s.multiWindow, device: s.device,
  });
const value = (v) => (Number.isFinite(v) ? { value: v } : { nonFinite: true });
/** Only an error raised inside the library is a rejection; a mistake in this file must stop the run. */
const rejected = (e) => {
  if (!e.stack.split('\n').find((line) => line.trim().startsWith('at ')).includes(src)) throw e;
};
const documents = new Map();

function answer(op, c) {
  const s = c.screen;
  if (kind === 'react-native' && ['factor', 'name', 'size', 'space'].includes(op) && s.smallestWidth !== Math.min(s.width, s.height)) {
    return { unsupported: 'React Native only knows the window: smallestWidth is always min(width, height)' };
  }
  switch (op) {
    case 'factor':
    case 'name':
    case 'size':
    case 'space':
      return value(lib[op](c));
    case 'unit':
      return value(lib.physical(c)[`to${UNIT[c.to]}From${UNIT[c.unit]}`](c.value));
    case 'radius':
      return value(lib.physical(c)[`radiusFrom${c.from === 'diameter' ? 'Diameter' : 'Circumference'}`](c.value, c.unit.toUpperCase()));
    case 'resize':
      return value(lib.fit(lib.steps(c.min, c.max, c.step), (x) => x <= c.limit));
    case 'resizeSteps': {
      const steps = lib.steps(c.min, c.max, c.step);
      return { count: steps.length, first: steps[0], last: steps[steps.length - 1] };
    }
    case 'expression': {
      let strategy;
      try {
        strategy = lib.formula(c.formula);
      } catch (e) {
        rejected(e);
        return { error: true };
      }
      return value(strategy.resolveScreen(snapshot(c.screen)).scale(c.base));
    }
    case 'document':
      lib.reset();
      try {
        lib.loadDocument(c.document);
        return { accepted: true };
      } catch (e) {
        rejected(e);
        return { accepted: false };
      }
    case 'custom': {
      if (!documents.has(c.document)) {
        lib.reset(); // loading registers the ids, and a registered id hides the built-in of the same name
        documents.set(c.document, lib.loadDocument(c.document));
      }
      const r = documents.get(c.document).get(c.strategy).resolveScreen(snapshot(c.screen));
      return { factor: r.factor, dp: r.scale(c.base), spDp: r.scaleSpDp(c.base), rules: [...r.appliedRules] };
    }
    default:
      return { unsupported: op };
  }
}

fs.writeFileSync(
  answersFile,
  fs.readFileSync(requestsFile, 'utf8').trim().split('\n').map((line) => {
    const { id, op, in: given } = JSON.parse(line);
    return `${JSON.stringify({ ...answer(op, given), id })}\n`;
  }).join(''),
);
