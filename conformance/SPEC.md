# AppDimens conformance specification 1.0

This page says what every AppDimens library must compute, independent of language and platform.
The words **must**, **should** and **may** are used in their usual normative sense.
The numbers come from the reference implementation,
[`appdimens-dynamic`](https://github.com/bodenberg/appdimens-dynamic); a second implementation written only from this
text ([`oracle/oracle.py`](oracle/oracle.py)) agrees with it on every vector. How to run the vectors is in the
[README](README.md); the reasoning behind the formulas is in [THEORY.md](../DOCS/THEORY.md).

1. [Inputs](#1-inputs) · 2. [Axis](#2-axis) · 3. [Built-in strategies](#3-built-in-strategies) ·
4. [Sizes, text and pixels](#4-sizes-text-and-pixels) · 5. [Short names](#5-short-names) ·
6. [Percentage of the window](#6-percentage-of-the-window) · 7. [Physical units](#7-physical-units) · 8. [Resize](#8-resize) ·
9. [Custom strategies](#9-custom-strategies) · 10. [Text formulas](#10-text-formulas) · 11. [Precision](#11-precision) ·
12. [Not covered](#12-not-covered)

## 1. Inputs

A result depends only on the value, the options of the call and this snapshot of the window ("screen"):

| Field | Meaning |
|---|---|
| `width`, `height` | current window, in dp (logical pixels) |
| `smallestWidth` | shorter side of the **device**; in split screen it can be larger than both sides of the window |
| `density` | pixels per dp (dpi / 160) |
| `fontScale` | text size the user chose in the system, 1 = normal |
| `landscape` | orientation. A platform that has no such flag uses `width > height`, so a square is portrait |
| `multiWindow` | the app shares the screen with another app |
| `device` | `phone`, `tablet`, `desktop`, `tv`, `watch`, `car` or `vr`. Without a better source: tablet from `smallestWidth` ≥ 600, otherwise phone |

**The window keeps its fraction.** `width`, `height` and `smallestWidth` are real numbers. When the platform gives a size that is
not a whole number of dp (1080 pixels at density 2.625 are 411.43 dp), a library must use it as it is: not rounded, not cut, in
every formula, percentage, comparison and cache key. A public field that has to stay a whole number may exist next to the exact one,
but no result may come from it. Android is the one exception: its `Configuration` already gives whole dp, and the
libraries that read it use what it gives. The same window then differs by less than 1 dp, which moves a factor by less than 1 / 300.

Constants:

| Name | Value |
|---|---|
| reference window | 300 × 533 dp |
| reference diagonal | 611.6305 |
| reference perimeter (width + height) | 833 |
| reference aspect ratio | 1.78 |
| `ADJ` | 0.10 / 30 = 1 / 300 |
| `K`, default aspect-ratio sensitivity | 0.08 / 30 |

Below, `short` and `long` are the smaller and larger of `width` and `height`, and `L = ln(long / short / 1.78)`.

## 2. Axis

A call reads one axis: `SMALL_WIDTH` (default), `WIDTH` or `HEIGHT`. An **inverter** replaces it in one orientation only.
If the call's axis is not the one in the first column, or the orientation does not match, the inverter does nothing.

| Inverter | On axis | Acts in | Reads |
|---|---|---|---|
| `PH_TO_LW` | `HEIGHT` | landscape | width |
| `PW_TO_LH` | `WIDTH` | landscape | height |
| `LH_TO_PW` | `HEIGHT` | portrait | width |
| `LW_TO_PH` | `WIDTH` | portrait | height |
| `SW_TO_LH` | `SMALL_WIDTH` | landscape | height |
| `SW_TO_LW` | `SMALL_WIDTH` | landscape | width |
| `SW_TO_PH` | `SMALL_WIDTH` | portrait | height |
| `SW_TO_PW` | `SMALL_WIDTH` | portrait | width |

`d` is the resulting axis in dp.

## 3. Built-in strategies

A strategy gives a **factor**; the result is `base × factor`. The factor never depends on `base`.

| Strategy | Factor | With aspect ratio (`a`) |
|---|---|---|
| `scaled` | d / 300 | 1 + (d − 300) × (ADJ + k × L) |
| `percent` | d / 300 | same as `scaled` |
| `auto` | d ≤ 480: d / 300; above: 1.6 + 0.4 × ln(1 + (d − 480) / 300) | factor × (1 + k × L) |
| `power` | (d / 300)^0.75 | factor × (1 + k × L) |
| `fluid` | 0.8 up to 320, 1.2 from 768, a straight line between | factor × (1 + k × L) |
| `interpolated` | 1 + (d / 300 − 1) × 0.5 | factor × (1 + k × L) |
| `logarithmic` | 1 + 0.4 × ln(d / 300) | factor × (1 + k × L) |
| `diagonal` | √(short² + long²) / 611.6305 | factor × (1 + k × L) |
| `perimeter` | (short + long) / 833 | factor × (1 + k × L) |
| `fit` | min(short / 300, long / 533) | factor × (1 + k × L) |
| `fill` | max(short / 300, long / 533) | factor × (1 + k × L) |
| `density` | density | factor × (1 + k × L) |

- `k` is `K` unless the call gives its own sensitivity.
- `scaled` and `percent` use the same additive law. Applying the multiplicative one to `percent` is an error.
- `diagonal`, `perimeter`, `fit`, `fill` and `density` ignore the axis and the inverter.
- **Ignore multi-window (`i`)**: when the flag is set and `multiWindow` is true, the factor is exactly 1, before anything else.
- `fluid` is the only size-driven strategy that is not 1 at a 300 dp axis: it is 0.8 there.
- `logarithmic` turns negative below about 24.6 dp. That is the defined result and must not be clamped.

**Detecting multi-window.** The vectors give `multiWindow` directly. On Android, when no Activity can answer, the reference
falls back to `smallestWidth − width ≥ 0.1 × smallestWidth`.

## 4. Sizes, text and pixels

| Kind | Logical value | In pixels |
|---|---|---|
| dp | base × factor | × density |
| sp (text) | base × factor × fontScale | × density |
| em (text that ignores the user's setting) | base × factor | × density |

The table describes the text **as drawn**. Where the toolkit multiplies by the font scale itself (Compose `sp`, React Native,
Flutter), the library must return the value without it, and em must be divided by it. Text must grow when the user's setting
grows, and the scale must be applied once.

Android 14 and later scale large text less than linearly. The operating system does that when drawing; the vectors describe
the linear case.

## 5. Short names

```
<strategy><axis>dp<orientation token><flags>
```

- Strategy: none `scaled`, `a` auto, `p` percent, `pw` power, `f` fluid, `i` interpolated, `log` logarithmic, `dg` diagonal,
  `pr` perimeter, `ft` fit, `fl` fill, `d` density.
- Axis: `s` smallest width, `h` height, `w` width. For text `sp` or `em` replaces `dp`. A final `Px` gives the value in pixels.
- Flags: `a` aspect ratio, `i` ignore multi-window, `ia` both.
- Orientation token: the first letter is the orientation in which it acts, the second the axis it then reads.

| On `s` | On `h` | On `w` |
|---|---|---|
| `Ph` = `SW_TO_PH`, `Lh` = `SW_TO_LH`, `Pw` = `SW_TO_PW`, `Lw` = `SW_TO_LW` | `Lw` = `PH_TO_LW`, `Pw` = `LH_TO_PW` | `Lh` = `PW_TO_LH`, `Ph` = `LW_TO_PH` |

A library may use the case its language expects (`Sdp`, `sdp_ph`) and may leave names out, but a name that exists must
compute what this section says. The vector's `name` is the Kotlin spelling; its other fields say what it means.

## 6. Percentage of the window

`space(percent, axis) = percent / 100 × d`, in dp, with no reference window, no aspect ratio and no inverter.

## 7. Physical units

`ppi` is the physical pixel density along the axis used and `density` the pixels per dp:

```
inches = mm / 25.4 = cm / 2.54
dp = inches × ppi / density      px = dp × density      sp = dp / fontScale
```

`sp` is divided so that the text keeps its physical size after the system scales it.
**Radius** in dp: from a diameter `dp / 2`, from a circumference `dp / (2π)`.

The source of `ppi` belongs to the platform (Android `xdpi`, 96 on the Web, a device table on iOS) and must be documented
by each library.

## 8. Resize

The candidates of a range `(min, max, step)` are `min, min + step, min + 2 × step, …`:

- a reversed range is swapped; `step ≤ 0` gives only `min`;
- `max` is always a candidate, even when the step does not land on it (unless the next rule drops it). A last step within `step × 0.0001` of `max` counts as `max`;
- at most 4096 candidates; what lies beyond them, `max` included, is dropped;
- a candidate should be computed as `min + i × step`. Adding `step` repeatedly in 32 bits, as `appdimens-dynamic` 3.2.0 does,
  drifts (up to 0.095 over 200 000 random ranges) and in rare ranges changes the number of candidates.

The search returns the largest candidate that is ≤ the limit, or 0 when none is. A public wrapper may return `min` instead
when nothing fits, if it documents that.

When the range is for **text**, a bound given in sp includes the font scale and a bound given in dp or as a percentage does
not: such a limit is a size on the screen, and the text must not be drawn beyond it when the user asks for larger text. Where
the toolkit multiplies by the font scale itself, the library divides the result by it once. No vector covers this, because it
depends on how each library takes its bounds.

## 9. Custom strategies

A custom strategy is data: defaults, then rules, then one calculation. The same JSON must load everywhere.
[CUSTOM.md](../DOCS/CUSTOM.md) is the user guide.

### 9.1 Document

One strategy object, an array of them, or `{"version": 1, "default": "<id>", "strategies": [ … ]}`.
Version 2 or higher is rejected.

| Field | Values | Default |
|---|---|---|
| `id` | text, not blank, unique | required |
| `extends` | id in the same document, built-in or preset | none |
| `reference` | `{width, height}`, both > 0 | 300 × 533 |
| `axis` | `smallestWidth`, `width`, `height`, `min`, `max`, `diagonal`, `perimeter` | `smallestWidth` |
| `curve` | a name, or `{type, …}` (9.3) | `linear` |
| `multiplier` | number | 1 |
| `aspectRatio` | boolean, or `{enabled, sensitivity}` | false |
| `clamp` | `{min, max}` of the factor | none |
| `valueClamp` | `{min, max}` of the result, both ≥ 0 | none |
| `fontScale` | `"follow"`, `"ignore"` or `{max}` with max > 0 | `follow` |
| `ignoreMultiWindow` | boolean | false |
| `formula` | text (section 10) | none |
| `rules` | array of `{name, when, set}` | none |

- `extends` starts from the parent. Parent rules come first and own rules after them. An explicit `null` in `clamp`,
  `valueClamp` or `formula` drops the inherited one.
- `axis`, device names and built-in ids ignore case. A cycle, an unknown parent or an unknown `default` is an error.
- A document must be rejected as a whole when a field has the wrong type, a number is not finite, a minimum is above its
  maximum (also after a rule is applied), or a formula does not parse. A boolean is not a number.
  Exception: when `reference`, `axis`, `extends`, `orientation`, `version`, `default` or a rule's `name` has the wrong JSON type,
  the reference ignores the field instead of rejecting the document. No vector covers those cases, and a library may reject them.
- The exact borders, including what is tolerated, are the 72 cases of [`documents.json`](vectors/documents.json).

### 9.2 Rules

`when` may hold `smallestWidth`, `width`, `height` and `aspectRatio` as `{min, max}` (minimum included, **maximum
excluded**), `device` (name or list), `orientation` and `multiWindow`. All conditions present must hold; an empty `when` always
matches. Every matching rule applies in order, and a later one wins field by field. `set` takes the fields of 9.1 from
`reference` to `formula`. A rule without a name is reported as `#<position>`, counted from 0 with the parent's rules included.

### 9.3 Calculation

```
ratio  = axis(window) / axis(reference)
factor = curve(ratio) × multiplier × (aspectRatio ? 1 + sensitivity × ln(long / short / 1.78) : 1)
factor = clamp(factor)
scaled = base × factor, with valueClamp applied to its magnitude (sign kept, 0 stays 0)
result = formula ? formula(base, scaled, factor, window) : scaled
text   = result × (follow: fontScale | ignore: 1 | {max}: min(fontScale, max))
```

With `ignoreMultiWindow` in multi-window the factor is 1 and the formula is skipped; `valueClamp` still applies.
The formula **replaces** `scaled`; no bound is applied after it. Aspect ratio is always multiplicative here, unlike
`scaled` with `a` in section 3.

| Curve | Value | Parameter default |
|---|---|---|
| `linear` | ratio | |
| `power` | ratio^exponent | 0.75 |
| `logarithmic` | 1 + k × ln(ratio) | 0.4 |
| `interpolated` | 1 + (ratio − 1) × t | 0.5 |
| `constant` | factor | 1 |
| `breakpoints` | straight lines between `{at, factor}` points over the axis in dp, flat outside them | required |
| `expression` | text formula without `base`, `scaled` and `factor` | required |

### 9.4 Built-in ids and presets

`scaled`, `power`, `logarithmic`, `interpolated`, `diagonal`, `perimeter` and `fixed` (constant 1) use the defaults above.

| Preset | Definition |
|---|---|
| `tabletFriendly` | factor at most 1.8; rule `large` on tablet and desktop: power 0.5 |
| `compactFirst` | reference 360 × 640, interpolated, factor 0.9 to 1.4 |
| `tvSafe` | rule `tv` on tv: axis height, reference 960 × 540, factor 1 to 2 |
| `wearable` | rule `watch` on watch: axis min, reference 192 × 192, factor 0.85 to 1.15 |
| `gameHud` | axis min, power 0.85, aspect ratio on, factor 0.75 to 2.5, font scale ignored |
| `readableText` | logarithmic 0.4, font scale at most 1.3 |

An id is looked up among the registered strategies, then the built-ins, then the presets.

## 10. Text formulas

Numbers are decimal, with an optional exponent. From loosest to tightest:

| Operators | Notes |
|---|---|
| `c ? a : b` | right associative; only the chosen side matters |
| `\|\|`, then `&&` | give 1 or 0; anything other than 0 is true |
| `==` `!=` `<` `<=` `>` `>=` | give 1 or 0; `a < b < c` is an error |
| `+` `-` | |
| `*` `/` `%` | `%` keeps the sign of the left side |
| unary `-` `+` `!` | |
| `^` | right associative and tighter than unary minus: `-2^2` is −4 |

Functions: `min` and `max` (one argument or more), `clamp(x, lo, hi)`, `pow(x, y)`, `sqrt`, `exp`, `abs`, `ln` = `log`
(natural), `log10`, `log2`, `sign`, `floor`, `ceil`, `round` = floor(x + 0.5), `lerp(a, b, t)`, `step(edge, x)`,
`smoothstep(a, b, x)`.

Names, case-sensitive: `sw` `width` `height` `shortSide` `longSide` `diagonal` `perimeter` `aspectRatio` `density` `fontScale`
`landscape` `portrait` `multiWindow` `phone` `tablet` `desktop` `tv` `watch` `car` `vr` `ratio` `axis` `ref` `refWidth`
`refHeight` `pi` `e` `true` `false`, and in a `formula` also `base` `scaled` `factor`.

An unknown name, a wrong number of arguments or bad syntax must be reported when the text is loaded. A division by zero or a
logarithm of a negative number is not an error in the formula: the result is not finite. The language has no loops,
assignments or access to the host, so a document from the network cannot run code.

**Limits.** A formula or a document may come from the network, so the recursion must be bounded: a stack overflow ends the
process on several platforms. A library accepts at least 50 nested levels (parentheses, function calls, signs, `^` and `? :`)
and 200 operators, and reports 1,000 levels as an error, like bad syntax. In between it is free; 64 levels and 300 operators
are the usual limits. A longer chain of operators may be refused or calculated. The same holds for JSON: 40 nested arrays or
objects load, even in an unknown field, and 1,000 are an error.

## 11. Precision

The reference works in 32-bit floats. A library may use 32 or 64 bits. Each vector file carries its own tolerance; a result
passes when `|got − expected| ≤ max(absolute, relative × |expected|)`. For built-in strategies that is 3 parts per million,
far below one pixel. Rounding to whole pixels belongs to the drawing step and must not be in the value.

## 12. Not covered

- **A window with a zero side.** The reference gives −∞ for `logarithmic` there and some ports give 1. Libraries should not
  compute before the first layout.
- How a platform reads its window, density, font scale and device type, and when it recomputes after a rotation, a resize or a
  font change. That needs tests on each platform.
- The Android XML libraries (`appdimens-sdps`, `appdimens-ssps`), whose values are generated files, not calls.
- Speed. Conformance says nothing about it.

## Changing this specification

A change of formula starts in `appdimens-dynamic`, then here (text, oracle and regenerated vectors in one pull request), then
in the ports. New cases that agree with this text do not change the version; a different expected value raises it.
