# AppDimens — Beginner's Guide

**What is this page for?** It explains AppDimens in plain words: what problem it solves, which library to install, which "strategy" to choose, and the few rules you need to know. No math required. (If you like math, see [THEORY.md](THEORY.md).)

> Current version: **3.2.0** (Web **3.2.1**, .NET **3.6.1**; Games, PHP, Rust and HarmonyOS **3.3.0**). The [platform table](../README.md#-pick-your-platform) says which ones are already in a package registry.

---

## 1. The problem in 30 seconds

Apps describe sizes with units like `dp` (Android), `pt` (Apple) or `px` (web). These units make a button the **same physical size** on every screen. That sounds good — until you open the app on a tablet or a TV:

- On a **phone**, a 48 button fills a comfortable part of the screen.
- On a **tablet**, the same 48 looks small and the screen feels empty.
- On a **TV**, it is almost lost.

**AppDimens** adjusts each size to the screen it is on. You write the size you designed (`16`), add a short suffix (`16.sdp`), and the library does the rest — also when the device rotates, splits the screen or folds.

---

## 2. Your first 5 minutes

1. **Find your platform** in the [table in section 3](#3-which-library-do-i-install) and install the library.
2. **Replace sizes:**
   - spacing, widths, heights, corners: `16.dp` → **`16.sdp`**
   - text: `16.sp` → **`16.ssp`**
3. **Run the app** on a phone and on a tablet (or an emulator). That's it.

The design is based on a reference phone **300 units wide**. On that phone `16.sdp` is exactly 16; on a 360-wide phone it is 19.2; on a 720-wide tablet it is 38.4.

Copy-paste code for every platform: **[EXAMPLES.md](EXAMPLES.md)**.

---

## 3. Which library do I install?

| I'm building with… | Library | Install |
|--------------------|---------|---------|
| Android — Jetpack Compose, Kotlin, Java | [appdimens-dynamic](https://github.com/bodenberg/appdimens-dynamic) | `implementation("io.github.bodenberg:appdimens-dynamic:3.2.0")` |
| Android — XML layouts | [appdimens-sdps](https://github.com/bodenberg/appdimens-sdps) | `implementation("io.github.bodenberg:appdimens-sdps:3.2.0")` |
| Android — XML text sizes | [appdimens-ssps](https://github.com/bodenberg/appdimens-ssps) | `implementation("io.github.bodenberg:appdimens-ssps:3.2.0")` |
| Kotlin Multiplatform | [appdimens-kmp](https://github.com/bodenberg/appdimens-kmp) | `implementation("io.github.bodenberg:appdimens-kmp:3.2.0")` |
| iOS, iPadOS, macOS, tvOS, watchOS, visionOS | [appdimens-ios](https://github.com/bodenberg/appdimens-ios) | Swift Package Manager → `https://github.com/bodenberg/appdimens-ios`, branch `main` (no version tag yet) |
| Flutter | [appdimens-flutter](https://github.com/bodenberg/appdimens-flutter) | `flutter pub add appdimens_flutter` |
| React Native | [appdimens-react-native](https://github.com/bodenberg/appdimens-react-native) | `npm install appdimens-react-native` |
| Web (HTML/CSS, React, Vue, Svelte, Angular) | [appdimens-web](https://github.com/bodenberg/appdimens-web) | `npm install webdimens` |
| .NET MAUI, WPF, WinForms, WinUI 3, .NET for Android | [appdimens-net-binding](https://github.com/bodenberg/appdimens-net-binding) | `dotnet add package Bodenberg.AppDimens.Maui.Sdps` (MAUI — see its docs for others) |
| Qt 5 / 6 (Widgets, QML) | [appdimens-qt](https://github.com/bodenberg/appdimens-qt) | CMake or qmake, from the repository |
| GTK 3 / 4, or any C/C++ toolkit | [appdimens-gtk](https://github.com/bodenberg/appdimens-gtk) | Meson or CMake, from the repository |
| LVGL 8.3 / 9 (microcontrollers, embedded Linux) | [appdimens-lvgl](https://github.com/bodenberg/appdimens-lvgl) | from the repository |
| Roku | [appdimens-roku](https://github.com/bodenberg/appdimens-roku) | copy `source/AppDimens*.brs` |
| Python (Tkinter, PySide, Kivy, pygame…) and Blender | [appdimens-py](https://github.com/bodenberg/appdimens-py) | `pip install git+https://github.com/bodenberg/appdimens-py` (not on PyPI yet) |
| PHP (Laravel, Symfony, WordPress) | [appdimens-php](https://github.com/bodenberg/appdimens-php) | from the repository (not on Packagist yet) |
| Rust (egui, iced, Slint, Bevy, `no_std`) | [appdimens-rust](https://github.com/bodenberg/appdimens-rust) | from the repository (not on crates.io yet) |
| HarmonyOS (ArkTS, ArkUI) | [appdimens-harmonyos](https://github.com/bodenberg/appdimens-harmonyos) | from the repository (not on ohpm yet) |
| Go (Fyne, Gio, Ebitengine) | [appdimens-go](https://github.com/bodenberg/appdimens-go) | `go get github.com/bodenberg/appdimens-go@main` |
| Games — Unity, Unreal, Godot, C/C++, .NET, Android | [appdimens-games](https://github.com/bodenberg/appdimens-games) | Unity UPM, UE5 plugin, Godot addon, CMake; Android: `implementation("io.github.bodenberg:appdimens-games:3.2.0")` |

**Android: XML or Compose?** If your screens are XML layouts, use `appdimens-sdps` + `appdimens-ssps` (ready-made `@dimen/_16sdp` resources). If you use Jetpack Compose or set sizes in code, use `appdimens-dynamic`. Using both in the same app is fine.

Each library has its own beginner guide: [Android](https://github.com/bodenberg/appdimens-dynamic/blob/main/GUIDE-FOR-BEGINNERS.md) · [KMP](https://github.com/bodenberg/appdimens-kmp/blob/main/GUIDE-FOR-BEGINNERS.md) · [iOS](https://github.com/bodenberg/appdimens-ios/blob/main/GUIDE-FOR-BEGINNERS.md) · [Flutter](https://github.com/bodenberg/appdimens-flutter/blob/main/GUIDE-FOR-BEGINNERS.md) · [Games](https://github.com/bodenberg/appdimens-games/blob/main/DOCUMENTATION/GUIDE-FOR-BEGINNERS.md) · [React Native docs](https://github.com/bodenberg/appdimens-react-native/blob/main/docs/README.md) · [Web getting started](https://github.com/bodenberg/appdimens-web/blob/main/docs/getting-started.md) · [.NET docs](https://github.com/bodenberg/appdimens-net-binding/blob/main/docs/README.md). The others start in their README.

---

## 4. The names, explained

Every name is built from small pieces. Once you know them, you can read any AppDimens token.

### Which side of the screen to follow

| Name | Follows | Use it for |
|------|---------|-----------|
| `sdp` | the **smallest side** of the screen | almost everything: padding, margins, icons, corners |
| `wdp` | the screen **width** | things that should grow with the width (columns, cards) |
| `hdp` | the screen **height** | things that should grow with the height (rows, headers) |

### Text

| Name | Meaning |
|------|---------|
| `ssp` | text that **respects** the user's font-size setting (accessibility). Use this by default. |
| `sem` | text that **ignores** the user's font-size setting. Only for text that must fit a fixed space (badges, tiny labels). |
| `hsp`, `wsp` / `hem`, `wem` | same, but following height or width |

### Optional endings

| Ending | Meaning | Example |
|--------|---------|---------|
| `a` | also correct for the screen **shape** (very long or very wide screens) | `16.sdpa` |
| `i` | in **split screen** / multi-window, use the plain number (16), without scaling | `16.sdpi` |
| `ia` | both of the above | `16.sdpia` |
| `Px` | return **pixels** instead of dp/points | `16.sdpPx` |
| `Ph`, `Pw`, `Lh`, `Lw` | change which side is measured when the device **rotates** (see [ORIENTATION.md](ORIENTATION.md)) | `32.sdpPh` |

### How it looks on each platform

| Compose · KMP · iOS · Flutter | React Native | Web | Android XML | .NET MAUI |
|-------------------------------|--------------|-----|-------------|-----------|
| `16.sdp` | `sdp(16)` | `16sdp` (e.g. `class="p:16sdp"`) | `@dimen/_16sdp` | `{sdp:16}` |

---

## 5. Which strategy should I choose?

A **strategy** is the rule used to grow a size on bigger screens. You choose it with a short **prefix** before the name (`a` + `sdp` = `asdp`).

### The quick answer

```text
Is your app only for phones?            → scaled   (sdp, ssp)        ← start here
Does it also run on tablets or TVs?     → auto     (asdp, assp)  ⭐
Still too big on huge TVs?              → logarithmic (logsdp, logssp)
Text that must stay between a min/max?  → fluid    (fsdp, fssp)
A game or a canvas?                     → fit / fill (ftsdp / flsdp)
```

### See the difference (a size of 16)

| Screen width | scaled `16.sdp` | auto `16.asdp` |
|--------------|-----------------|----------------|
| 300 (reference phone) | 16 | 16 |
| 360 (common phone) | 19.2 | 19.2 |
| 720 (tablet) | 38.4 | 29.4 |
| 1080 (TV) | 57.6 | 32.6 |

`auto` grows exactly like `scaled` up to 480 wide, then slows down — so tablets and TVs don't get giant buttons.

### All 14 strategies in plain words

| Strategy | Prefix (example) | In plain words | Good for |
|----------|------------------|----------------|----------|
| **scaled** | `sdp`, `ssp` | Grows in proportion to the screen. | Phone apps, most UIs |
| **auto** ⭐ | `asdp`, `assp` | Proportional up to 480, then grows slowly. | Phone + tablet + TV in one app |
| **percent** | `spaceW`, `spaceH`, `psdp` | `10.spaceW` is a true percentage (10%) of the screen. `16.psdp` is a design size that grows like `sdp`. | Grids, full-width layouts |
| **power** | `pwsdp`, `pwssp` | Grows, but a bit less than proportional. | Softer growth on big screens |
| **fluid** | `fsdp`, `fssp` | Grows only between a minimum and a maximum (like CSS `clamp()`). | Typography |
| **interpolated** | `isdp`, `issp` | Halfway between "fixed" and "proportional". | Moderate growth |
| **logarithmic** | `logsdp`, `logssp` | Grows very slowly. | Very large TVs |
| **diagonal** | `dgsdp`, `dgssp` | Follows the screen diagonal. | Sizes that should "feel" physical |
| **perimeter** | `prsdp`, `prssp` | Follows width + height together. | Balanced growth on odd shapes |
| **fit** | `ftsdp`, `ftssp` | Like a letterbox: content always fits, never crops. | Game boards, canvases |
| **fill** | `flsdp`, `flssp` | Like "cover": content always fills the screen. | Backgrounds |
| **density** | `dsdp`, `dssp` | Follows the pixel density of the screen. | Matching platform DPI buckets |
| **resize** | `autoResizeTextSp(…)`, `AutoResizeText` | Picks the biggest size that still fits a box. | Titles that must fit one line |
| **units** | `10.mm`, `2.cm`, `1.inch` | Real-world sizes. | Kiosks, printing, touch targets |

The **scaled** strategy is always included. The others are **optional modules** — install only the ones you use (e.g. Android `appdimens-dynamic-auto`, Flutter `appdimens_auto`, React Native `appdimens-react-native/auto`). On the Web you don't install anything extra: strategies load automatically when you use their tokens. The per-platform names of every strategy are listed in [PLATFORMS.md](PLATFORMS.md).

> **Tip:** don't mix many strategies on one screen. Pick one for layout (usually `scaled` or `auto`) and keep it consistent.

### None of them fits? Write your own

The **custom** module (new, on the `main` branch of every code library and in the registries with the next release; not in the Android XML resource libraries) lets you write the rule yourself, in one line, with autocomplete:

```kotlin
val Product = CustomScaleStrategy { (width / 360f).coerceIn(0.85f, 1.80f) }   // a factor
val Hud = scalingFormula { base * pow(sw / 360f, 0.8f) }                      // the final value
Modifier.padding(16.cdp(Product))
```

You can also keep the formula as text in a JSON file shared by all your apps, and add rules per device (tablet, TV, watch). Same names and same numbers on every platform. Everything is explained in **[CUSTOM.md](CUSTOM.md)**.

---

## 6. Good habits

- **Use `ssp` for text** so users who need bigger fonts still get them.
- **Keep the same strategy** across a screen; switch only when you have a reason.
- **Test on at least two sizes**: a phone and a tablet (or a resizable emulator/browser window).
- **Fixed things stay fixed:** hairline dividers (`1.dp`) or system-mandated sizes don't need AppDimens.
- **The screen is detected for you.** Where the library has a window, it reads the size and the density by itself and follows every change: rotation, split screen, folding, resizing, another monitor. The font size of the user comes along where the system tells it to the app (phones, the web, GTK); in Python, Go, Rust and C/C++ you can pass it as the font scale. You only pass a size where there is no window: images, PDFs, servers, tests and microcontrollers without a display driver. [How it starts on each platform](../skills/SKILL.md#step-2--one-time-setup).
- **Split screen:** values update automatically. If something must not follow the smaller window, add `i`: in split screen `48.sdpi` is exactly 48. (In `appdimens-games` for Android and Unity, `i` keeps the last full-screen size, for HUDs.)
- **Rotation:** the smallest side does not change when you rotate, so `sdp` stays stable. If you want a value to follow the long side in landscape, use the inverters in [ORIENTATION.md](ORIENTATION.md).
- **Need a different value on TV or large tablets?** Every platform has *facilitators* such as `sdpMode(…)`, `sdpQualifier(…)` and `sdpScreen(…)`, and a builder `scaledDp(16).screen(…)`. See your library's README.

---

## 7. Performance

You don't need to worry about it. Values are cached; one lookup costs a few **nanoseconds** (a nanosecond is a billionth of a second). Android numbers measured on a real device: [PERFORMANCE.md](https://github.com/bodenberg/appdimens-dynamic/blob/main/PERFORMANCE.md).

On Android, the libraries already include their R8/ProGuard rules — nothing to add ([R8-PROGUARD.md](https://github.com/bodenberg/appdimens-dynamic/blob/main/R8-PROGUARD.md)).

---

## 8. Using an AI coding assistant?

A **skill** is a set of instructions for AI assistants (Claude Code, Codex, Gemini CLI, Cursor, Copilot, Windsurf…). The easiest way to get them all is one command:

```bash
npx appdimens-skills
```

It installs [appdimens-skills](https://github.com/bodenberg/appdimens-skills) for the AI tools it finds on your computer. Your assistant will then ask (or detect) **which screen your design was made for**, understand **what each element should do**, pick the right library and values, and **check its own edits**. It works from Figma, Claude Design, existing screens or brand-new screens.

You can also point your assistant to:

- the hub skill — [`skills/SKILL.md`](../skills/SKILL.md) — which routes to the right library, or
- the skill inside the library you use (listed in the [README](../README.md#-ai-coding-assistants-skills)).

---

## 9. Common questions

**My app looks too big on tablets.** Switch from `sdp`/`ssp` to `asdp`/`assp` (auto), or try `pwsdp` (power).

**My text is too small on TVs.** Use `ssp`/`assp` instead of plain `sp`, or set a TV-specific value with `sspMode(…)`.

**My layout breaks in split screen.** That's usually expected (the window is smaller). Use the `i` ending on values that must stay at their plain number there.

**Can designers use these names?** Yes. "16 sdp" means the same on every platform, so it works as a design-system token.

**I'm upgrading from an old version.** See [MIGRATION.md](MIGRATION.md).

---

**Next:** [Examples](EXAMPLES.md) · [Platforms](PLATFORMS.md) · [Orientation](ORIENTATION.md) · [Migration](MIGRATION.md) · [Theory](THEORY.md) · [Back to the hub](../README.md)
