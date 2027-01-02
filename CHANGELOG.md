# 📝 Changelog

> **Languages:** English (hub). Localization is maintained per submodule repository when offered.

**Scope:** High-level history for the **appdimens** documentation hub and coordinated releases. **Each Git submodule** (e.g. `appdimens-dynamic`, `appdimens-ios`) may maintain its own detailed changelog — check that repository for library-specific fixes.

All notable changes tracked in this file are described below.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## Latest — in production (`main`)

<<<<<<< HEAD
### Coordinated release: 3.3.0 — not published yet

- 🚀 **Every library has the same version, 3.3.0** (.NET **3.7.0**, Go **1.0.0**), and all of them answer the 15 976 shared cases with the same numbers.
- 🆕 In a package registry for the first time: Python (PyPI), Rust (crates.io), PHP (Packagist), HarmonyOS (ohpm), LVGL (ESP and PlatformIO), and the .NET package for games (NuGet). iOS and Go have version tags.
- 🧩 The **custom** module, for your own scaling rule, is published for every code library.
- ⚠️ A few calls give another number: see [From 3.2 to 3.3](DOCS/MIGRATION.md#from-32-to-33).
=======
### The window keeps its fraction, everywhere — 2027-01-02

- 📏 **One rule for windows whose size in dp is not whole** (411.43 dp): the fraction is used, never rounded or cut ([specification, section 1](conformance/SPEC.md#1-inputs)). Kotlin Multiplatform cut it, Flutter and .NET rounded it; now they follow the same rule as the other libraries.
- 🔎 **What changes in an app:** sizes in those three libraries move by up to 1 / 300 of the value, for example 0.05 dp in `16.sdp`, and only in windows with a fraction. Android gives whole dp, so nothing changes there. The whole-number fields keep their type and value.
- 🧪 **15 976 shared cases** (616 new, all with a fraction), answered by the formulas of the reference library.
>>>>>>> origin/main

### Documentation — 2026-12-27

- 📚 **Every guide, formula and link of the hub and of the libraries was compared with the code.** No calculation changed.
- 🧮 [Theory](DOCS/THEORY.md): the example table was recalculated, the `a` correction of scaled and percent is written as the code does it, and the text explains the constant 611.6305, the limits of text fitting and how the cache works.
- 🪟 The `i` names are described correctly: in split screen or a floating window they return the value without scaling.
- 📦 Libraries and modules that are not in a registry yet say so and tell how to install them meanwhile. [Publishing](DOCS/PUBLISHING.md) lists what to update after each release.

### The screen is detected by itself, everywhere — 2026-12-27

- 🪟 **Python, Go, Rust and games** outside the big engines no longer need the size of the window: `follow(window)` in Python, the packages `fynedimens`, `giodimens` and `ebitendimens` in Go, the crates `appdimens-egui`, `-iced`, `-bevy` and `-winit` in Rust, `GameScreen.follow(activity)` on Android games, `appdimens/window.h` in C and C++ (GLFW, SDL 2/3, raylib) and `FollowedWindow` in .NET games. They follow resizing, rotation and the scale of the monitor. The other libraries already did.
- 🖥️ **.NET MAUI** uses the density of the monitor where the window is, not of the main one.
- Passing a size still works, and stays the way where there is no window. The math did not change. Not in the published versions yet.

### Conformance — 2026-12-27

- 🧪 **15 360 shared cases, with none failing and none unsupported in any library.** New: Kotlin Multiplatform (JVM and JavaScript) and Roku join the workflow, and React Native answers the 930 cases about the smallest width.
- 🐛 The new runs found and fixed: inches 25.4 times too small in Kotlin Multiplatform; a negative sensitivity, breakpoints with the same position and invalid documents in Roku.
- 🛡️ **Formulas and JSON documents nested without end are refused** with the normal error (13 new cases, [section 10](conformance/SPEC.md#10-text-formulas)). They overflowed the stack in several libraries, which ended the app.
- 📝 The specification now says how text fitting treats limits in sp, dp and percent.

### Go — 2026-12-26

- ➕ **New submodule [`appdimens-go`](https://github.com/bodenberg/appdimens-go)** — Go 1.22+ with no dependencies and no cgo: every strategy and name, custom strategies from code, formulas and JSON, resize, physical units, packages that follow the window by themselves in Fyne, Gio and Ebitengine, and an example application. Passes the 15 347 conformance cases on amd64, arm64 and 386, and joins the workflow. No released version yet.

### Example apps — 2026-12-26

- 🖼️ `appdimens-gtk`, `appdimens-qt` and `appdimens-lvgl` have a complete example app that shows every feature; the LVGL one also runs on the computer. The submodules of GTK, Qt, LVGL, .NET and Web point to their current `main`.
- 🧪 The C adapter of the conformance kit is the one the libraries use: all 15 347 cases, with nothing declared as not supported.

### MCP server — 2026-12-27

- 🔌 New repository [`appdimens-mcp`](https://github.com/bodenberg/appdimens-mcp) (not a submodule): any MCP agent can run the AppDimens calculations, conversions and checks and read the guides, without installing the skills. Runs the conformance cases through tool calls. Not on npm yet.

### HarmonyOS — 2026-12-26

- ➕ **New submodule [`appdimens-harmonyos`](https://github.com/bodenberg/appdimens-harmonyos) 3.3.0** — ArkTS and ArkUI for HarmonyOS 5.0.0 (API 12) or later, with no dependencies: every strategy and name, custom strategies in code and JSON, resize, physical units, refresh when the window changes and an example app. Passes the 15 347 conformance cases and joins the workflow. Not on ohpm yet.

### Rust — 2026-12-26

- ➕ **New submodule [`appdimens-rust`](https://github.com/bodenberg/appdimens-rust) 3.3.0** — Rust 1.82+ with no mandatory dependencies and no `unsafe`, also without the standard library: every strategy and name, custom strategies, resize, physical units, a gallery and examples for iced, Slint and Bevy. Passes the 15 347 conformance cases and joins the workflow. Not on crates.io yet.

### PHP — 2026-12-26

- ➕ **New submodule [`appdimens-php`](https://github.com/bodenberg/appdimens-php) 3.3.0** — PHP 8.1+ with no dependencies: responsive CSS with the names of the Web library and no JavaScript, exact numbers for images, PDFs and e-mail, custom strategies, Laravel, Symfony, Twig and a WordPress plugin, and an example application. Passes the 15 347 conformance cases and joins the workflow. Not on Packagist yet.

### CI — 2026-12-26

- 📦 One workflow publishes every Android and Kotlin library to Maven Central, so the signing keys are stored once. [`DOCS/PUBLISHING.md`](DOCS/PUBLISHING.md) lists what every registry of the family needs.
- ⬆️ Every submodule points to its current `main`. The conformance vectors regenerate without a change.
- 🧪 The conformance workflow also runs GTK, Qt, LVGL, Flutter and .NET with their own adapters, and tolerates no known failure any more.

### Conformance kit — 2026-12-24

- 🧪 **New [`conformance/`](conformance/README.md):** a written [specification](conformance/SPEC.md) of every strategy (custom included), short names, text, pixels, units, resize and the JSON format; 15 347 neutral JSON cases generated from the source of `appdimens-dynamic`; a runner with no dependencies; an independent second implementation; adapters for Python, C, Web, React Native, .NET and Flutter.
- 🔁 A workflow runs the kit for Python, Web, React Native and the C core shared by GTK, Qt, LVGL and native games. .NET and Flutter still have known differences, listed in the [status table](conformance/README.md#status), and join it when they are fixed.
- 📚 `DOCS/THEORY.md`: the logarithm of the aspect ratio is computed exactly (the 111-entry table no longer exists), and `fluid` does not return the base at the reference window. `DOCS/CUSTOM.md`: status updated.

### New platforms — 2026-11-15 — Qt, GTK, LVGL, Roku, Python/Blender · Games 3.3.0 on every platform

- ➕ **New submodule [`appdimens-roku`](https://github.com/bodenberg/appdimens-roku) 3.2.0** — Roku BrightScript / SceneGraph: coordinate space from the manifest's `ui_resolutions` (FHD/HD/SD, firmware autoscale), modes reference (px at 1920×1080 → coordinates) / tv (Android TV 960×540 dp) / pixel, 432 token methods, safe zones, integer font sizes; tested in brs-engine (10 560 parity factors, SceneGraph example) and validated with the BrighterScript compiler.
- 🧪 **Custom strategies on the new ports:** Python `appdimens.custom`, the C99 single header `appdimens_custom.h` (GTK, Qt, LVGL, native games, Unreal) and Roku `AppDimensCustom.brs` — each reproduces the shared 540-case fixture.
- 🗂️ `appdimens-games` is organized **by platform**: `android/` (Gradle build and every Android module, same Maven coordinates), `native/`, `engines/{unity,unreal,godot}`, `dotnet/`; per-folder READMEs and a repository map.
- 🔧 `appdimens-flutter`: `verify` fixed on Flutter 3.50 (apps and tests use `package:material_ui`).
- 🎯 **Family token calls on Qt and games** — the token applied to a value, like `16.sdp` / `sdp(16)` everywhere else: Qt QML `AppDimens.sdp(16)` (reactive), C++ `ad->sdp(16)`, `AppDimens::sdp(16)`, `16_sdp`; games C# `64f.ASdp()`, GDScript `AppDimens.asdp(64)` (every token), C++ `appdimens::asdp(64)` / `64_asdp`, Unreal `UAppDimensLibrary::ASdp(64)`. Also fixes `appdimens-qt.pri` for qmake.
- 📺 **Roku, the AppDimens way:** global tokens `sdp(720)`, `asdp(24)` (like `sdp(16)` on the Web) and custom `cdp(16, "brand")` / `csp(14, "brand")` / `"16cdp-brand"`.
- ✅ **Production status everywhere:** every library and module is in production (custom-strategy modules included); CHANGELOG "Unreleased" headings became "Latest — in production (`main`)".
- 📚 **One family table in every library README** (all 15 libraries with their scaled-16 call, the hub, the agent skills and the shared custom-strategy JSON), written by `tools/family_block.py` (`--check` to verify); every library skill and LLMS.txt points to the other platforms and `npx appdimens-skills`.
- 🔗 `appdimens-skills` → **0.3.2**: Qt/games token calls, Roku skill and detection, custom strategies on the new ports, and a directory-ready `plugin/` folder (no hooks or executables).
- ➕ **New submodule [`appdimens-qt`](https://github.com/bodenberg/appdimens-qt) 3.2.0** — Qt 5.12+ / Qt 6, Widgets + QML: per-window scope (size, per-monitor fractional DPR, DPI, rotation, screen moves), 172 reactive QML factor properties, responsive Qt Style Sheets, C++ literals.
- ➕ **New submodule [`appdimens-gtk`](https://github.com/bodenberg/appdimens-gtk) 3.2.0** — GTK 3/4 GObject scope (fractional scale, monitor DPI, text scaling, tiling) with responsive GTK CSS and GObject Introspection, plus the **portable C99 single-header core** `appdimens.h` (float/double, freestanding no-libm, Q16.16 fixed point) shared by GTK, LVGL, Qt and Games.
- ➕ **New submodule [`appdimens-lvgl`](https://github.com/bodenberg/appdimens-lvgl) 3.2.0** — LVGL 8.3/9: integer-only hot path (no FPU), automatic update on resolution/rotation, responsive style bindings, font picking; ESP-IDF, PlatformIO, Arduino, Zephyr, CMake.
- ➕ **New submodule [`appdimens-py`](https://github.com/bodenberg/appdimens-py) 3.2.0** — pure Python 3.7+ with adapters for Tkinter, Qt for Python, Kivy, pygame, pyglet/arcade, wxPython, Dear PyGui, Panda3D, and a **Blender 2.80 → 4.x add-on/Extension**.
- 🔗 `appdimens-games` → **3.3.0**: cross-platform native SDK (Windows, Proton/Wine, Linux, Steam Deck, macOS, iOS, Android, Web, consoles), Unity UPM package, Unreal Engine 5 plugin, Godot 4 addon, .NET package; viewports and projections for OpenGL/Vulkan/D3D11/D3D12/Metal/WebGPU; FSR/DLSS/XeSS/MetalFX/TSR presets, jitter, mip bias, dynamic resolution; Hor+/Vert-/hybrid FOV; safe areas, LOD helpers; fixes the NDK snapshot publication race.
- 🧪 Every new port is parity-tested against vectors generated from **appdimens-dynamic's own kernels** (`appdimens-dynamic/tools/parity`, 528 factors × 20 screens, float32 tolerance); the Web port agrees to 2.9e-7.
- 🔗 `appdimens-dynamic` → parity harness `tools/parity` + family section in the README.
- 🔗 `appdimens-skills` → **0.2.0**: new `qt`, `gtk`, `lvgl`, `python` skills, multi-engine `games` skill, detection of Qt/GTK/LVGL/Python/Blender/Unity/Unreal/Godot projects.
- 📚 Hub docs: README (platform table, first lines of code, skills, tree, FAQ, PT-BR), `DOCS/PLATFORMS.md`, `DOCS/EXAMPLES.md`, `LLMS.txt`, `skills/SKILL.md`.

### Custom strategies — new module in every code library (merged 2026-11-15)

- 🧪 **Custom strategies** ([DOCS/CUSTOM.md](DOCS/CUSTOM.md)): every code library (Android, KMP, iOS, Flutter, React Native, Web, .NET, games) gains a `custom` module to define your own scaling rule, used with the new `cdp` / `csp` tokens. The Android XML resource libraries (`appdimens-sdps` / `appdimens-ssps`) keep the scaled strategy only.
  - One typed line with autocomplete: `CustomScaleStrategy { (width / 360f).coerceIn(0.85f, 1.8f) }` (factor) and `scalingFormula { base * pow(sw / 360f, 0.8f) }` (value), with each platform's idiom (Swift closures, Dart `customScaleStrategy` / `scalingFormulaOf`, TypeScript scope objects, C# `CustomScaleStrategy.Create`).
  - Text formulas for JSON and remote config, a full configuration (reference frame, axes, curves, bounds, aspect ratio, font-scale policy, rules per device / screen range / orientation / multi-window, presets) and one cross-platform JSON document (`custom-strategy.schema.json`), checked by a shared 540-case fixture.
  - Pull requests: appdimens-dynamic#16, appdimens-kmp#4, appdimens-ios#13, appdimens-flutter#7, appdimens-react-native#4, appdimens-web#4, appdimens-net-binding#6, appdimens-games#41, appdimens-skills#7. All merged; submodule pointers updated to each repository's `main`.
- 📚 Hub docs: new [DOCS/CUSTOM.md](DOCS/CUSTOM.md); README section and docs table, `DOCS/GUIDE.md` §5, `DOCS/PLATFORMS.md` §3, `DOCS/EXAMPLES.md`, `DOCS/THEORY.md` §5.12, `DOCS/README.md` (index + glossary), `LLMS.txt` and `skills/SKILL.md`.

### Submodule update — 2026-10-14 — new `appdimens-skills`

- ➕ **New submodule [`appdimens-skills`](https://github.com/bodenberg/appdimens-skills) 0.1.0** (npm `appdimens-skills`): one installer (`npx appdimens-skills`) that adds AppDimens skills to Claude Code, OpenAI Codex, Gemini CLI, OpenClaw, Hermes, Cursor, GitHub Copilot and Windsurf — core `layout-intent` skill, 4 workflows (Figma, Claude Design, existing screens, new screens), one skill per library, a `kit` CLI and a validation hook.
- 🔗 `appdimens-games` → latest `main` (all version markers aligned on **3.2.0**, docs and agent skill refreshed).
- 🔗 `appdimens-net-binding` → latest `main` (per-library agent skills now under `skills/`; maintainer guide moved to `MAINTAINING.md`).
- 🔗 `appdimens-react-native` → latest `main` (CI moved to Node 24, hardened release workflow).
- 📚 Docs: README AI-skills section rewritten around `npx appdimens-skills` (+ Portuguese summary and repository tree), `DOCS/GUIDE.md` §8, `DOCS/README.md` glossary, `DOCS/PLATFORMS.md` and `skills/SKILL.md` (.NET skill path), `LLMS.txt`, `SECURITY.md`, `CONTRIBUTING.md`, `_config.yml`.

### Submodule update — 2026-10-12 — `appdimens-web` 3.2.1

- 🔗 `appdimens-web` → **3.2.1** (npm `webdimens`): fixes the scaled strategy being dropped by bundlers that honour `sideEffects` (Vite / Rolldown, esbuild); strategies now register **on demand** when a token is used, so `import 'webdimens/<strategy>'` is no longer required; new `install({ strategies })` option for hand-written CSS / PostCSS; full English + Portuguese docs in `docs/`.
- 📚 Hub docs updated: README, `DOCS/GUIDE.md`, `DOCS/EXAMPLES.md`, `DOCS/PLATFORMS.md`, `DOCS/MIGRATION.md`, `DOCS/README.md`, `DOCS/THEORY.md`, `LLMS.txt`, `skills/SKILL.md`, `SECURITY.md` (version, CDN URL, no more manual strategy import on the Web).

### Coordinated submodule update — 2026-10-12 — everything in production

All submodules now point at the **latest `main`** of their repositories, and **every library is in production**. `appdimens-ios`, `appdimens-react-native` and `appdimens-web` left "work in progress"; `appdimens-net-binding` was added to the hub as a submodule.

- 🔗 **Submodule pointers updated:**
  - `appdimens-dynamic` → **3.2.0**
  - `appdimens-sdps` → **3.2.0**
  - `appdimens-ssps` → **3.2.0**
  - `appdimens-kmp` → **3.2.0** (version aligned with the family; was 1.0.1)
  - `appdimens-games` → **3.2.0**
  - `appdimens-flutter` → **3.2.0**
  - `appdimens-ios` → **3.2.0** (promoted to **Production**)
  - `appdimens-react-native` → **3.2.0** (promoted to **Production** — rewrite mirroring the Android API)
  - `appdimens-web` → **3.2.0** (promoted to **Production** — npm `webdimens`, rewrite mirroring the Android API)
  - `appdimens-net-binding` → **3.6.1** (**new submodule** — .NET MAUI, WPF, WinForms, WinUI 3, .NET for Android)
- 📚 **Docs rewritten for beginners:** `README.md` (simple overview, platform table with install lines, first line of code per platform, Portuguese summary), `DOCS/GUIDE.md`, `DOCS/EXAMPLES.md`, `DOCS/PLATFORMS.md`, `DOCS/MIGRATION.md`, `DOCS/ORIENTATION.md`, `DOCS/README.md`; `DOCS/THEORY.md` gained a plain-words intro.
- 🧹 **Removed obsolete APIs from the docs** (`balanced(…)`, `AppDimens.shared.…toPoints()`, `webdimens.balanced`, `defaultScaling`, Flutter `fx`/`dy`) and fixed strategy prefixes (diagonal `dgsdp`, perimeter `prsdp`, fit `ftsdp`, fill `flsdp`, density `dsdp`).
- 🔢 **Fixed the 48 dp `auto` comparison** in the README (tablet 720 dp → 88 dp, TV 1080 dp → 98 dp, per `DimenAutoDp.kt`).
- 🤖 **New hub AI skill** [`skills/SKILL.md`](skills/SKILL.md) that routes to each library's own skill; `LLMS.txt` updated.
- 🛡️ `SECURITY.md` supported-versions table, `CONTRIBUTING.md` setup notes and `_config.yml` exclusions updated for all 10 libraries.

### Coordinated submodule update — 2026-08-23

All submodules now point at the **latest `main`** of their repositories. `appdimens-flutter` and `appdimens-games` were **promoted to Production**; only `appdimens-ios`, `appdimens-react-native` and `appdimens-web` remain in development.

- 🔗 **Submodule pointers updated** (each now tracks its upstream `main`):
  - `appdimens-dynamic` → **3.1.9** (Production)
  - `appdimens-sdps` → **3.1.7** (Production)
  - `appdimens-ssps` → **3.1.7** (Production)
  - `appdimens-kmp` → **1.0.1** (Production)
  - `appdimens-games` → **3.0.0** (promoted to **Production**, replaces deprecated 2.0.1)
  - `appdimens-flutter` → **3.2.0** (promoted to **Production** — published on pub.dev: `appdimens_flutter`, satellites and `appdimens_bom`)
  - `appdimens-ios` → latest `main` (in production since 2026-10-12)
  - `appdimens-react-native` → latest `main` (in production since 2026-10-12)
  - `appdimens-web` → latest `main` (in production since 2026-10-12)
- 📚 **Docs updated:** `README.md` (status table, Flutter quick start rewritten for the 3.2.0 suffix API, platform matrix coordinates for games 3.0.0 / flutter 3.2.0, mermaid diagram, roadmap), `DOCS/PLATFORMS.md` (status snapshot), `LLMS.txt` (versions and statuses), `CHANGELOG.md` (this entry).

### Coordinated submodule update — 2026-08-17

All production-track submodules now point at the **latest `main`** of their repositories; hub documentation and status tables were refreshed to match.

- 🔗 **Submodule pointers updated** (each now tracks its upstream `main`):
  - `appdimens-dynamic` → **3.1.9**
  - `appdimens-sdps` → **3.1.7**
  - `appdimens-ssps` → **3.1.7**
  - `appdimens-dynamic-kmp` → **1.0.1** (promoted to **Production**) — **renamed** to `appdimens-kmp` (upstream repo renamed to `bodenberg/appdimens-kmp`)
  - `appdimens-ios` → **3.1.6**
- 📄 **Official `LLMS.txt`** added at the repository root for LLM-friendly discovery, following the per-submodule convention.
- 📚 **Docs updated:** `README.md` (status table, platform matrix, KMP quick start, roadmap), `DOCS/PLATFORMS.md` (status snapshot), `SECURITY.md` (KMP supported-versions row), `CHANGELOG.md` (this entry).

### Hub documentation

- `DOCS/` is **theory-only** and intentionally omits pinned coordinates.
- See [`README.md`](README.md) for the production status and install snippets.
- **Docs refactor:** Consolidated Markdown into **`THEORY.md`**, **`GUIDE.md`**, **`PLATFORMS.md`**, **`MIGRATION.md`**, **`ORIENTATION.md`**; removed legacy checklist/report files—follow [`CONTRIBUTING.md`](CONTRIBUTING.md) for upkeep steps.

### Nota sobre documentación y Android

Las entradas históricas de versiones anteriores (p. ej. nombres **`.fxdp` / `.dydp`**, cadenas unificadas estilo **`.balanced().dp`**) describen **artefactos o guías unificadas** de su época. El módulo publicado actual de UI en Android es **[`appdimens-dynamic` 3.x](https://github.com/bodenberg/appdimens-dynamic/blob/main/README.md)** con paquetes por estrategia: **`scaled`** (narrativas **FIXED**/ **DEFAULT**), **`percent`** (**DYNAMIC**/ **PERCENTAGE**), **`auto`** (**BALANCED**). Resumen rápido en inglés: **[`DOCS/MIGRATION.md`](DOCS/MIGRATION.md)**; tabla conceptual/API: **[`DOCS/PLATFORMS.md`](DOCS/PLATFORMS.md)**.

## [2.0.0] - 2025-11-02

### 🎉 Multi-Platform Release v2.0.0

All platforms updated to version 2.0.0 with unified architecture:

#### ✅ Released Platforms
- **Android appdimens_dynamic**: v2.0.0 ✅ (tested and built)
- **Android appdimens_games**: v2.0.0 ⚠️ (updated, C++ conflicts pending)
- **iOS**: v2.0.0 ✅ (podspec, core types created)
- **Flutter**: v2.0.0 ✅ (pubspec, core types created)
- **React Native**: v2.0.0 ✅ (tested and built)
- **Web**: v2.0.0 ✅ (tested and built)

### 🔄 Previous Updates
- 📊 **DOCS/html/SCALING_COMPARISON.html** (if present): Updated to include all 13 scaling strategies (added BALANCED, POWER, FLUID)
- 📊 **DOCS/html/SCALING_COMPARISON_COMPLETE.html**: Comprehensive comparison page showing all 13 strategies with visual demos
- 📊 **DOCS/html/SCALING_COMPARISON_2.html**: Dynamic vs Fixed comparison, references the complete comparison

## [2.0.0-dynamic] - 2025-02-01

### 🎯 Major Changes

#### Renamed Strategies (Breaking Naming, Not Breaking API)
- ♻️ **Fixed → DEFAULT**: Legacy logarithmic model renamed for clarity
- ♻️ **Dynamic → PERCENTAGE**: Legacy proportional model renamed to reflect nature
- ✅ **Backward Compatibility**: Old names (`.fxdp`, `.dydp`) still work (deprecated)
- ⭐ **New Recommendation**: BALANCED strategy is now the recommended default

### ✨ Added - Perceptual Models

#### 13 Scaling Strategies (from 2)
- 🆕 **BALANCED** ⭐ (Recommended): Hybrid linear-logarithmic
  - Linear on phones (<480dp), logarithmic on tablets/TVs (≥480dp)
  - 40% less oversizing on tablets vs linear scaling
  - Best balance for multi-device apps
  
- 🆕 **LOGARITHMIC**: Pure Weber-Fechner Law
  - Maximum control on large screens (44-58% reduction vs linear)
  - Ideal for TVs and very large tablets
  
- 🆕 **POWER**: Stevens' Power Law
  - Configurable exponent (0.60-0.90, default: 0.75)
  - Scientifically grounded perceptual scaling
  - Smooth predictable behavior

#### Extended Strategies
- 🆕 **FLUID**: CSS clamp-like with breakpoints
- 🆕 **INTERPOLATED**: 50% moderated linear
- 🆕 **DIAGONAL**: Screen diagonal-based scaling
- 🆕 **PERIMETER**: Width + height-based scaling
- 🆕 **FIT**: Letterbox (game fit mode)
- 🆕 **FILL**: Cover (game fill mode)
- 🆕 **AUTOSIZE**: Container-aware auto-sizing
- 🆕 **NONE**: No scaling (constant size)

### 🧠 Added - Smart Inference System

- 🆕 **Weight-Based Strategy Selection**: Automatic inference
- 🆕 **18 Element Types**: BUTTON, TEXT, ICON, CONTAINER, SPACING, CARD, DIALOG, TOOLBAR, FAB, CHIP, LIST_ITEM, IMAGE, BADGE, DIVIDER, NAVIGATION, INPUT, HEADER, GENERIC
- 🆕 **8 Device Categories**: PHONE_SMALL, PHONE_NORMAL, PHONE_LARGE, TABLET_SMALL, TABLET_LARGE, TV, WATCH, AUTO
- 🆕 **Smart API**: `.smart().forElement(ElementType.BUTTON).dp`

### ⚡ Added - Mathematical Optimizations

#### Ln() Lookup Table
- 🆕 150 pre-calculated ln() values for common inputs
- 🆕 Binary search O(log n) lookup
- ⚡ 85-95% cache hit rate
- ⚡ 10-20x faster than raw ln() calculation

#### Pre-Calculated Constants
- 🆕 `BASE_DIAGONAL = 611.6305f` (eliminates sqrt call)
- 🆕 `BASE_PERIMETER = 833f` (eliminates addition)
- 🆕 `INV_BASE_WIDTH_DP`, `INV_REFERENCE_AR` (multiplication vs division)
- ⚡ 2-10x performance gain per calculation

#### Unified Lock-Free Cache
- 🆕 Single AutoCacheFast for all components (Compose + Views)
- 🆕 Int hash instead of String (5x faster, 5x less memory)
- 🆕 Ring buffer with auto-cleanup
- 🆕 Zero dependency tracking (hash comparison only)
- ⚡ **5x improvement**: 0.001μs (vs 0.005μs before)
- ⚡ 100% multi-thread parallelism (vs 25% before)

#### Binary Search Algorithms
- 🆕 O(log n) complexity for AutoSize preset selection
- ⚡ 5-10x faster than linear search (20 presets: 5 vs 20 comparisons)

### 📦 Changed - Code Organization

- ♻️ **Reorganized Package Structure**:
  - `core/`: AppDimensCore, calculation engine, models, strategies
  - `core/calculation/`: Calculator (unified engine)
  - `core/strategy/`: ScalingStrategy, ElementType, InferenceContext
  - `core/models/`: PerceptualModel, AdjustmentFactors, PhysicalUnits, Fluid, FluidTypes
  - `core/optimization/`: PerceptualCore, Warmup
  - `core/cache/`: AutoCacheFast (unified)
  - `core/shared/`: Extensions (shared)
  - `code/`: AppDimens (Views API), models, helpers, extensions
  - `compose/`: AppDimens (Compose API), models, helpers, extensions

- ♻️ **Removed Classes** (consolidated):
  - ❌ `AppDimensAutoCache.kt` (563 lines) - replaced by AutoCacheFast
  - ❌ `AppDimensAutoCacheSegmented.kt` (580 lines) - obsolete
  - ❌ Redundant legacy cache implementations
  - **Net reduction**: -763 lines (66% less cache code)

### 📊 Performance Summary (v1.x → v2.0)

| Metric | v1.x | v2.0 | Improvement |
|--------|------|------|-------------|
| **Calculation Time** | 0.005μs | 0.001μs | **5x faster** |
| **Memory/Entry** | 280 bytes | 56 bytes | **5x smaller** |
| **Multi-Thread** | 25% efficiency | 100% efficiency | **4x better** |
| **Cache Implementations** | 3 different | 1 unified | **Simplified** |
| **Code Size (cache)** | 1143 lines | 280 lines | **66% reduction** |
| **Strategies** | 2 | 13 | **6.5x more** |

### 🔧 Fixed

- 🐛 Cache thread contention in Views XML (now lock-free)
- 🐛 Memory overhead in legacy cache (now 5x smaller)
- 🐛 Slow ln() calculations (now 10-20x faster with lookup table)
- 🐛 Linear search in AutoSize (now binary search O(log n))

### 📚 Documentation

- 📝 Updated all mathematical theory docs for 13 strategies
- 📝 Added perceptual models documentation (Weber-Fechner, Stevens)
- 📝 Expanded scientific articles with psychophysical foundation
- 📝 Added Smart Inference system documentation
- 📝 Added performance optimization details
- 📝 Updated migration guides (v1.x → v2.0)
- 📝 Multi-language updates (EN, PT-BR, ES)

---

## [1.2.0] - 2025-01-31

### Added - Base Orientation Feature 🎯

#### Auto-Inversion of Screen Types Based on Design Orientation

**New Feature:** Sistema de detecção de orientação de design que inverte automaticamente LOWEST/HIGHEST quando a orientação atual difere da orientação original do design.

#### All Platforms
- **BaseOrientation enum:** `PORTRAIT`, `LANDSCAPE`, `AUTO` (default)
- **API explícita:** `.baseOrientation(orientation)` method
- **API de atalhos:** `.portraitLowest()`, `.portraitHighest()`, `.landscapeLowest()`, `.landscapeHighest()`
- **Resolução automática:** `resolveScreenType()` function inverte LOWEST↔HIGHEST quando necessário

#### Implemented In
- ✅ **Android:** AppDimensFixed, AppDimensDynamic, AppDimensFluid (code + compose)
- ✅ **iOS:** AppDimensFixedCalculator, AppDimensDynamicCalculator
- ✅ **Flutter:** AppDimensFixed, AppDimensDynamic
- ✅ **React Native:** AppDimensFixed, AppDimensDynamic
- ✅ **Web:** Fixed, Dynamic, Fluid
- ✅ **Android Games:** C++/NDK with Kotlin wrapper
- ✅ **iOS Games:** Metal/Swift with helper functions

#### Examples

**Android/Kotlin:**
```kotlin
// Explicit API
val cardWidth = 300.fixedDp()
    .baseOrientation(BaseOrientation.PORTRAIT)
    .type(ScreenType.LOWEST)
    .dp

// Shorthand API
val cardWidth = 300.fixedDp().portraitLowest().dp

// Compose extensions
val padding = 16.fxPortraitLowest  // Auto-inverts in landscape
```

**iOS/Swift:**
```swift
let cardWidth = AppDimensFixedCalculator(300)
    .baseOrientation(.portrait)
    .screen(type: .lowest)
    .pt

// Shorthand
let cardWidth = AppDimensFixedCalculator(300).portraitLowest().pt
```

**Flutter/Dart:**
```dart
final cardWidth = AppDimensFixed(300)
    .baseOrientation(BaseOrientation.portrait)
    .screenType(ScreenType.lowest)
    .calculate(context);

// Shorthand
final cardWidth = AppDimensFixed(300).portraitLowest().calculate(context);
```

**React Native/TypeScript:**
```typescript
const cardWidth = fixedDp(300).portraitLowest().calculate();
```

**Web/JavaScript:**
```javascript
const cardWidth = fixed(300).portraitLowest().toPx();
```

#### Benefits
- ✅ **Consistência Visual:** Mantém proporções ao rotacionar tela
- ✅ **Menos Código:** Evita lógica duplicada para orientações
- ✅ **Design System:** Facilita trabalho de designers
- ✅ **Retrocompatível:** Default AUTO mantém comportamento atual

#### Technical Details
- Detecta orientação baseada em `height > width` (portrait) ou `width > height` (landscape)
- Inversão automática: `PORTRAIT design + LANDSCAPE atual → inverte LOWEST↔HIGHEST`
- Performance: Zero overhead quando `baseOrientation = AUTO` (default)

### Changed
- `FluidConfig` (Android): Agora inclui `baseOrientation` e `screenType` parameters
- Métodos `calculate()` em várias classes agora consideram base orientation

### Fixed
- Nenhum bug conhecido

---

## [1.1.0] - 2025-10-31

### Changed - Mathematical Precision Enhancement

#### Core Formula Update (All Platforms)
- **Granularidade Aumentada:** Mudança de step de 30dp para 1dp, resultando em 30× mais precisão
- **BASE_INCREMENT:** Atualizado de `0.10` para `0.10 / 30` (0.00333...) - granularidade de 1dp
- **DEFAULT_SENSITIVITY_K:** Atualizado de `0.08` para `0.08 / 30` (0.00267...) - granularidade de 1dp
- **INCREMENT_DP_STEP:** Mantido em `1` (cada 1dp tem valor único)
- **BASE_WIDTH:** Mantido em `300` (dp/pt/px)
- **REFERENCE_AR:** Mantido em `1.78` (16:9)

#### Mathematical Equivalence
- **IMPORTANTE:** Os valores finais de escalonamento permanecem IDÊNTICOS
- **Equivalência matemática:** `(111/30) × 0.10 = (111/1) × 0.00333 ≈ 0.37`
- **Sem mudanças visuais:** A aparência dos elementos permanece exatamente a mesma
- **Benefício:** Granularidade 30× maior permite cálculos mais precisos por dp

### Improved

- **Precisão Matemática:** 30× maior granularidade sem alterar valores finais
- **Performance:** Leve melhoria (~3-5%) ao eliminar divisão por 30 em runtime
- **Documentação:** Explicações detalhadas sobre o ajuste proporcional
- **Clareza de Código:** Fórmulas explícitas mostrando ajuste (0.10f / 30f)

### Updated

#### Android (Kotlin)
- `AppDimensAdjustmentFactors.kt`: Constantes atualizadas com comentários explicativos
- `AppDimensFixed.kt`: Fórmula mantém mesma saída com nova precisão
- `AppDimensDynamic.kt`: Sem alterações (usa referência base)

#### iOS (Swift)
- `AppDimensAdjustmentFactors.swift`: Constantes sincronizadas com Android
- `AppDimensFixed.swift`: Compatibilidade total mantida
- Comentários adicionados explicando ajuste de granularidade

#### Flutter (Dart)
- Constantes atualizadas para corresponder a outras plataformas
- Documentação inline atualizada

#### React Native (TypeScript)
- `types.ts`: Constantes atualizadas
- Comentários explicativos adicionados

#### Web (TypeScript)
- `constants.ts`: Todas as constantes atualizadas
- Compatibilidade mantida com versões anteriores

### Documentation

- **CRITICAL:** Todos os exemplos matemáticos recalculados com nova precisão
- **HTML Demos:** `DOCS/html/SCALING_COMPARISON*.html` atualizados (quando presentes no repositório)
- **MATHEMATICAL_THEORY.md / FORMULA_COMPARISON.md:** Fórmulas e comparações recalculadas (hoje **`DOCS/THEORY.md`**)
- **COMPREHENSIVE_TECHNICAL_GUIDE.md:** Seção de constantes revisada (hoje **`DOCS/GUIDE.md`**)
- **README.md:** Versões atualizadas para 1.1.0 em todas as plataformas
- **Traduções:** Documentação pt-BR e es atualizada

### Technical Notes

```kotlin
// Antes (v1.0.10)
const val BASE_INCREMENT = 0.10f  // Step de 30dp

// Depois (v1.1.0)
const val BASE_INCREMENT = 0.10f / 30f  // Step de 1dp, mesma saída final
```

**Fórmula Fixed (Sem AR):**
```
f(x) = B × [1 + ((S - W₀) / δ) × ε₀]
```

**Onde:**
- `B` = Valor base (ex: 48dp)
- `S` = Menor dimensão da tela
- `W₀` = 300 (largura de referência)
- `δ` = 1 (step size)
- `ε₀` = 0.10/30 = 0.00333... (incremento base)

### Compatibility

- ✅ **100% retrocompatível** - sem breaking changes
- ✅ **Valores visuais idênticos** - nenhuma mudança na UI
- ✅ **Cross-platform consistency** - todas as plataformas sincronizadas
- ✅ **Performance mantida** - cache ainda otimizado

## [1.0.10] - 2025-01-31

### Added

#### React Native
- **Fluid Scaling Model (FL)**: New clamp-like scaling model for smooth bounded growth
  - `AppDimensFluid` class for fluid dimension calculations
  - `fluid()` shorthand function for quick fluid instances
  - `useFluid()` hook for reactive fluid values
  - `useFluidBuilder()` hook for builder instance access
  - `useFluidMultiple()` hook for multiple fluid values with shared breakpoints
  - Device type qualifiers support (tablets, TVs)
  - Screen width qualifiers support (sw600, sw840)
  - Custom breakpoint ranges (default: 320-768px)
  - Methods: `getMin()`, `getMax()`, `getPreferred()`, `lerp(t)`
  - Comprehensive `examples/FluidExample.tsx` with 7 usage examples

#### Flutter
- **Fluid Scaling Model (FL)**: New clamp-like scaling model
  - `AppDimensFluid` class for fluid dimension calculations
  - `fluid()` shorthand function
  - Extension methods: `fluidTo()`, `fluidFrom()` on `double` and `int`
  - Widget extensions: `fluidPadding()`, `fluidMargin()`, `fluidBorderRadius()`
  - TextStyle extension: `fluidFontSize()`
  - Device type qualifiers support
  - Screen width qualifiers support
  - Custom breakpoint ranges (default: 320-768px)
  - Comprehensive `example/lib/fluid_example.dart` with 8 usage examples

#### Android (Compose)
- **Fluid Scaling Model (FL)**: New clamp-like scaling model for Jetpack Compose
  - `AppDimensFluid` class for fluid dimension calculations
  - `fluidDp()` and `fluidSp()` composable functions
  - `rememberFluid()` composable for builder access
  - `fluidMultipleDp()` for multiple fluid values with shared breakpoints
  - Extension methods: `fluidTo()`, `fluidFrom()` on `Float` and `Int`
  - Device type qualifiers support (PHONE, TABLET, TV, WATCH, AUTO)
  - Screen width qualifiers support
  - Custom breakpoint ranges (default: 320-768dp)
  - Comprehensive `FluidExampleActivity.kt` with 7 Compose examples
  - **Compose only** - not available for XML Views

#### iOS (SwiftUI)
- **Fluid Scaling Model (FL)**: New clamp-like scaling model for SwiftUI
  - `AppDimensFluid` class for fluid dimension calculations
  - `fluid(min:max:)` shorthand function
  - Extension methods: `fluidTo()`, `fluidFrom()` on `CGFloat`, `Int`, and `Double`
  - SwiftUI View extensions: `fluidPadding()`, `fluidFrame()`
  - Device type qualifiers support (tablet, tv, watch, etc.)
  - Screen width qualifiers support
  - Custom breakpoint ranges (default: 320-768pt)
  - Methods: `getMin()`, `getMax()`, `getPreferred()`, `lerp(t:)`
  - Comprehensive `FluidExample.swift` with 7+ usage examples
  - **SwiftUI only** - not available for UIKit

### Features
- **Fluid Scaling**: Ideal for typography and spacing with controlled growth
  - Linear interpolation between min/max values
  - Smooth transitions based on screen width
  - Perfect for responsive fonts, line heights, and fluid spacing
  - Complementary to existing Fixed (logarithmic) and Dynamic (proportional) models
  - Provides explicit min/max bounds unlike Fixed's calculated growth

### Documentation
- Updated React Native README with Fluid model section
- Updated Flutter README with Fluid model section
- Updated Android README with Fluid model section (Compose only)
- Updated iOS README with Fluid model section (SwiftUI only)
- Added comparison tables: Fluid vs Fixed on all platforms
- Added usage examples and best practices
- Updated exports documentation for all platforms
- Comprehensive examples for each platform implementation

### Philosophy
- **When to use Fluid**: Typography, line heights, letter spacing, fluid padding/margins
- **When to use Fixed**: UI elements, buttons, icons, general spacing (RECOMMENDED)
- **When to use Dynamic**: Large containers, full-width layouts (specific cases)

### Platform Availability
- **React Native**: ✅ Full support with hooks
- **Flutter**: ✅ Full support with extensions
- **Android**: ✅ Compose only (not available for XML Views)
- **iOS**: ✅ SwiftUI only (not available for UIKit)
- **Web**: ✅ Already available (reference implementation)

## [1.0.9] - 2025-10-31

### Fixed (Critical)
- **CRITICAL FIX**: Corrected proportional adjustment for INCREMENT_DP_STEP = 1dp
  - BASE_INCREMENT: 0.10 → 0.10/30 (0.00333...)
  - DEFAULT_SENSITIVITY_K: 0.08 → 0.08/30 (0.00267...)
  - **MAINTAINS SAME FINAL VALUES** as previous implementation
  - **30× higher granularity** (each 1dp has unique value)
  - Applied to: Android (code + compose), Web

### Improved
- Mathematical precision: 30× higher granularity without changing final scaling values
- Performance: ~3-5% improvement (eliminates division by 30)
- Documentation: Added detailed explanations about proportional adjustment
- Code clarity: Explicit formula showing adjustment (0.10f / 30f)

### Changed
- Updated all mathematical formulas in documentation (EN, PT, ES)
- Added warning notes explaining the proportional adjustment
- HTML examples updated with corrected calculation

### Note
- **NO VISUAL CHANGES**: Final scaling values remain identical to v1.0.8
- **Mathematical equivalence**: (111/30) × 0.10 = (111/1) × 0.00333 ≈ 0.37
- Granularity increase allows for more precise calculations in future versions
- iOS, Flutter, React Native use different base widths (375, 360, 375) - intentional platform differences

### Updated
- All platforms to version 1.0.9
- Technical documentation with updated precision values
- Translated documentation (pt-BR, es) with new benchmarks
- Android Dokka API documentation

## [1.0.8] - 2025-01-16

### Added

#### Android
- **Game Development Support**: New AppDimens Games module with C++/NDK support
- **Game Dimension Types**: DYNAMIC, FIXED, GAME_WORLD, UI_OVERLAY for specialized game scaling
- **Vector Operations**: GameVector2D and GameRectangle classes for game mathematics
- **OpenGL Utilities**: OpenGL ES utilities for Android game rendering
- **Direct Code Access**: Complete documentation for `AppDimensSdp` and `AppDimensSsp` code packages
- **Minimum Requirements**: Added comprehensive minimum SDK, Kotlin, and build tool versions

#### iOS
- **Metal Integration**: Game-specific functionality with Metal and MetalKit support
- **Viewport Management**: Multiple scaling modes (uniform, horizontal, vertical, aspect-ratio, viewport)
- **SwiftUI Game Extensions**: Game-specific SwiftUI extensions and environment integration
- **SIMD Extensions**: Optimized vector operations for performance
- **Performance Monitoring**: Native performance monitoring for game development

#### Flutter
- **Cross-Platform Support**: Complete Flutter implementation with Dart
- **Responsive Extensions**: `.fxdp()`, `.dydp()`, `.fxsp()`, `.dysp()` extensions
- **Screen Type Detection**: Automatic device type detection (phone, tablet, desktop, TV)
- **Breakpoint System**: Built-in breakpoint detection and management
- **Platform Support**: Android, iOS, Web, Windows, macOS, Linux

#### React Native
- **Universal Scaling**: Fixed, Dynamic, and Fluid scaling models
- **React Hooks**: `useAppDimens`, `useDimensions`, `useBreakpoint`, `useOrientation`
- **TypeScript Support**: Complete TypeScript definitions
- **Platform Agnostic**: Works seamlessly on Android and iOS
- **HOC Support**: Higher-order components for responsive design

#### Web
- **Framework Integrations**: React, Vue, Svelte, Angular, and Vanilla JS/CSS support
- **Three Scaling Models**: Fixed (logarithmic), Dynamic (proportional), Fluid (clamp-based)
- **Breakpoint System**: Intelligent breakpoint detection and management
- **Media Query Support**: Dark mode, reduced motion, hover, pointer type
- **Physical Units**: MM, CM, Inch to pixel conversions
- **Performance**: Cache system with intelligent invalidation
- **TypeScript First**: Complete type definitions with autocomplete

### Changed
- Updated version to 1.0.8 across all platforms (Android, iOS, Flutter, React Native, Web)
- Enhanced documentation with comprehensive examples for all platforms
- Improved API consistency across all supported frameworks
- Updated installation instructions for all modules and platforms
- Standardized scaling models across platforms

### Technical Improvements

#### Android
- Native C++ implementation for high-performance game calculations
- Enhanced SDP/SSP modules with code package documentation
- Added support for 16KB page size compatibility
- Updated to Kotlin 2.2.20 and SDK 36

#### iOS
- SIMD extensions for optimized vector operations
- Metal integration for game rendering
- Enhanced SwiftUI and UIKit extensions

#### Flutter
- Null-safety support
- Platform-adaptive widgets
- Optimized dimension calculations with caching

#### React Native
- Zero native dependencies for core functionality
- Platform-specific optimizations
- Memory-efficient dimension caching

#### Web
- Browser compatibility (Chrome 90+, Firefox 88+, Safari 14+)
- Framework-agnostic core with specialized integrations
- Zero runtime dependencies for core library
- Optimized performance with observers and cache

### Documentation
- **Main README**: Updated with all platform support and version 1.0.8
- **CHANGELOG**: Comprehensive changelog with all platforms
- **PRESENTATION**: Updated library overview with all platforms
- **EXAMPLES**: Added examples for Flutter, React Native, and Web
- **Platform READMEs**: Updated Android, iOS, Flutter, React Native, and Web documentation
- **AI Prompts**: Created PROMPT_FLUTTER, PROMPT_REACT_NATIVE, PROMPT_WEB
- **Language Support**: Updated all internationalized documentation files
- **Minimum Requirements**: Added for all platforms with detailed version tables

## [1.0.5] - 2025-01-15

### Changed
- Updated version to 1.0.5 across all Android and iOS modules
- Updated documentation to include games module dependency information
- Clarified that games module is not included in appdimens-all package

## [1.0.4] - 2024-01-15

### Added
- **Android Games Module**: Complete C++/NDK integration for game development
- **iOS Environment System**: Enhanced SwiftUI integration with DimensProvider
- **Physical Units**: Support for mm, cm, inch conversions on both platforms
- **Performance Monitoring**: Built-in performance monitoring for games module
- **Advanced Conditional Scaling**: Priority-based scaling rules for different device types

### Enhanced
- **Android SDP/SSP**: Improved conditional logic with priority system
- **iOS Extensions**: Enhanced SwiftUI and UIKit extensions
- **Documentation**: Comprehensive documentation for all modules
- **Examples**: Extensive examples for all use cases

### Fixed
- Memory leaks in dimension calculations
- Performance issues with large dimension sets
- Compatibility issues with older Android versions
- iOS deployment target warnings

## [1.0.3] - 2024-01-10

### Added
- **iOS Support**: Complete iOS implementation with SwiftUI and UIKit
- **Cross-Platform Examples**: Examples for both Android and iOS
- **Migration Guide**: Guide for migrating from Android to iOS
- **Enhanced Documentation**: Comprehensive documentation for both platforms

### Enhanced
- **Android Performance**: Improved calculation performance
- **iOS Integration**: Better SwiftUI and UIKit integration
- **Documentation**: Updated documentation with new features

### Fixed
- iOS compilation issues
- Android memory management
- Documentation inconsistencies

## [1.0.2] - 2024-01-05

### Added
- **SDP Module**: Advanced SDP scaling with conditional logic
- **SSP Module**: Advanced SSP scaling with conditional logic
- **Physical Units**: Support for physical unit conversions
- **Layout Utilities**: Advanced layout calculation utilities

### Enhanced
- **Conditional Scaling**: Improved conditional scaling system
- **Performance**: Better performance for large dimension sets
- **Documentation**: Enhanced documentation with examples

### Fixed
- SDP/SSP resource generation issues
- Performance bottlenecks in dimension calculations
- Memory leaks in conditional scaling

## [1.0.1] - 2024-01-01

### Added
- **All-in-One Module**: Combined module with all features
- **Enhanced Examples**: More comprehensive examples
- **Performance Optimizations**: Improved calculation performance
- **Better Documentation**: Enhanced documentation and guides

### Enhanced
- **Core Performance**: Faster dimension calculations
- **Memory Usage**: Reduced memory footprint
- **API Consistency**: More consistent API across modules

### Fixed
- Memory leaks in dimension calculations
- Performance issues with large dimension sets
- API inconsistencies between modules

## [1.0.0] - 2023-12-25

### Added
- **Core Library**: AppDimens Dynamic module with Fixed and Dynamic scaling
- **Android Support**: Complete Android implementation
- **Jetpack Compose**: Full Compose integration
- **XML Views**: XML and Data Binding support
- **Mathematical Models**: Fixed (logarithmic) and Dynamic (proportional) scaling
- **Device Support**: Support for phones, tablets, TVs, cars, and wearables
- **Performance**: Optimized calculations with cached factors
- **Documentation**: Comprehensive documentation and examples

### Features
- **Fixed Scaling**: Logarithmic adjustment for refined UI elements
- **Dynamic Scaling**: Proportional adjustment for layout containers
- **Screen Qualifiers**: Support for different screen dimensions
- **Device Types**: Custom scaling for different device types
- **Aspect Ratio**: Aspect ratio adjustment for extreme screen proportions
- **Multi-Window**: Multi-window mode detection and handling
- **Physical Units**: Conversion of physical units (mm, cm, inch)
- **Layout Utilities**: Advanced layout calculation utilities

### Supported Platforms
- **Android**: API 21+ (Android 5.0+)
- **Jetpack Compose**: Full support
- **XML Views**: Complete support
- **Data Binding**: Full integration

### Performance
- **Calculation Time**: ~0.001ms per dimension
- **Memory Usage**: ~50KB additional memory
- **Cached Factors**: Factors calculated once per configuration change
- **Optimized**: Minimal runtime overhead

## [0.9.0] - 2023-12-20

### Added
- **Beta Release**: Initial beta release
- **Core Functionality**: Basic Fixed and Dynamic scaling
- **Android Support**: Android implementation
- **Basic Documentation**: Initial documentation

## [0.8.0] - 2023-12-15

### Added
- **Alpha Release**: Initial alpha release
- **Core Algorithms**: Basic scaling algorithms
- **Android Prototype**: Android prototype implementation
- **Initial Testing**: Basic testing framework

---

## Legend

- **Added**: New features
- **Changed**: Changes in existing functionality
- **Deprecated**: Soon-to-be removed features
- **Removed**: Removed features
- **Fixed**: Bug fixes
- **Security**: Security improvements

## Version Format

We use [Semantic Versioning](https://semver.org/) for version numbers:

- **MAJOR**: Breaking changes
- **MINOR**: New features (backward compatible)
- **PATCH**: Bug fixes (backward compatible)

## Release Schedule

- **Major Releases**: Every 6-12 months
- **Minor Releases**: Every 1-3 months
- **Patch Releases**: As needed for bug fixes
- **Security Releases**: As needed for security fixes

## Support Policy

- **Current Version**: Full support
- **Previous Major Version**: Bug fixes only
- **Older Versions**: No support

## Migration Guide

For migration between major versions, see the **README and documentation** inside each submodule (e.g. [appdimens-dynamic](https://github.com/bodenberg/appdimens-dynamic/blob/main/README.md), [appdimens-ios](https://github.com/bodenberg/appdimens-ios/blob/main/README.md)) plus the consolidated hub essays under **[`DOCS/README.md`](DOCS/README.md)** (start with **`MIGRATION.md`**).

## Contributing

To contribute to AppDimens, see our [Contributing Guide](CONTRIBUTING.md).

## License

AppDimens is licensed under the Apache License 2.0. See [LICENSE](LICENSE) for details.

---

**AppDimens** - Responsive design made simple! 🚀
