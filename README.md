<div align="center">
   <img src="IMAGES/image_sample_devices.png" alt="AppDimens — the same layout looking right on phones, foldables, tablets, TVs and the web" height="300"/>

# AppDimens — Sizes That Look Right on Every Screen

**Write `16` once. AppDimens makes it look the right size on phones, tablets, foldables, TVs, desktops, the web, embedded displays — and in games on every platform.**

[![Release](https://img.shields.io/badge/release-3.2.0-1d4ed8.svg)](#-pick-your-platform)
[![Status](https://img.shields.io/badge/status-in%20production-15803d.svg)](#-pick-your-platform)
[![License](https://img.shields.io/badge/license-Apache%202.0-15803d.svg)](LICENSE)
[![Platforms](https://img.shields.io/badge/platforms-Android%20%7C%20iOS%20%7C%20KMP%20%7C%20Flutter%20%7C%20React%20Native%20%7C%20Web%20%7C%20.NET%20%7C%20Qt%20%7C%20GTK%20%7C%20LVGL%20%7C%20Roku%20%7C%20Python%20%7C%20PHP%20%7C%20Rust%20%7C%20HarmonyOS%20%7C%20Go%20%7C%20Games-f59e0b.svg)](#-pick-your-platform)

[![Beginner guide](https://img.shields.io/badge/Start%20here-Beginner%20guide-7c3aed?style=for-the-badge&logo=gitbook&logoColor=white&labelColor=5b21b6)](DOCS/GUIDE.md)
[![Examples](https://img.shields.io/badge/Copy%20%26%20paste-Examples-15803d?style=for-the-badge&logo=markdown&logoColor=white&labelColor=14532d)](DOCS/EXAMPLES.md)
[![All docs](https://img.shields.io/badge/All%20docs-DOCS-1d4ed8?style=for-the-badge&logo=readthedocs&logoColor=white&labelColor=1e3a8a)](DOCS/README.md)

🇧🇷 [Resumo em português](#-resumo-em-português)

</div>

---

## 🤔 What is AppDimens? (1 minute)

When you build an app, you write sizes like *"padding 16"* or *"text 18"*. The problem: **16 looks fine on a phone, tiny on a tablet and almost invisible on a TV.**

AppDimens fixes that. Instead of `16.dp` you write **`16.sdp`** (or `sdp(16)`, or `16sdp`, depending on your platform). The library looks at the screen the app is running on and **adjusts the number for you** — automatically, every time the screen changes (rotation, split screen, folding).

```text
You write:   16.sdp
Phone   →    19 dp   ✅ comfortable
Tablet  →    38 dp   ✅ same proportion
TV      →    58 dp   ✅ still readable
```

- ✅ **Same names on every platform** — `sdp`, `ssp`, `asdp`… mean the same thing on Android, iOS, Flutter, React Native, Web, .NET, Qt, GTK, LVGL, Roku, Python, PHP, Rust, HarmonyOS, Go and in games.
- ✅ **Production-ready** — every library passes the same 15 360 calculation tests. The table below says how to install each one: most are in their package registry, and the newest ones install from the repository for now (HarmonyOS was not tested on a device yet).
- ✅ **Tiny and fast** — a calculation takes a few nanoseconds.
- ✅ **Free and open source** — Apache 2.0.

> [!TIP]
> **Too long, didn't read:** pick your platform in the table below, install one package, replace `16.dp` with `16.sdp` and `16.sp` with `16.ssp`. Done.

---

## 🖼️ The problem, in one picture

A **48 dp button** on different screens:

| Approach | Phone (360 dp) | Tablet (720 dp) | TV (1080 dp) | Result |
|----------|----------------|-----------------|--------------|--------|
| Plain `dp` / `sp` / `pt` / `px` | 48 (13% of the screen) ✅ | 48 (6.7%) ❌ tiny | 48 (4.4%) ❌ lost | Same number, shrinks visually |
| Simple proportional scaling | 58 (16%) ✅ | 115 (16%) ❌ huge | 173 (16%) ❌ giant | Grows too much |
| **AppDimens `auto`** | **58 (16%)** ✅ | **88 (12%)** ✅ | **98 (9%)** ✅ | Grows, but calmly — looks right everywhere |

<div align="center">
   <img src="IMAGES/button_comparison.png" alt="Button size comparison across devices" width="640"/>
</div>

---

## 📦 Pick your platform

Every platform has its **own repository** (linked below). This repository is the **hub**: it brings them all together and explains the shared ideas.

| I'm building with… | Library | Version | Install | Start here |
|--------------------|---------|:-------:|---------|------------|
| **Android** — Jetpack Compose, Kotlin, Java | [appdimens-dynamic](https://github.com/bodenberg/appdimens-dynamic) | **3.2.0** | `implementation("io.github.bodenberg:appdimens-dynamic:3.2.0")` | [Beginner guide](https://github.com/bodenberg/appdimens-dynamic/blob/main/GUIDE-FOR-BEGINNERS.md) |
| **Android** — XML layouts (`@dimen/_16sdp`) | [appdimens-sdps](https://github.com/bodenberg/appdimens-sdps) | **3.2.0** | `implementation("io.github.bodenberg:appdimens-sdps:3.2.0")` | [README](https://github.com/bodenberg/appdimens-sdps/blob/main/README.md) |
| **Android** — XML text sizes (`@dimen/_14ssp`) | [appdimens-ssps](https://github.com/bodenberg/appdimens-ssps) | **3.2.0** | `implementation("io.github.bodenberg:appdimens-ssps:3.2.0")` | [README](https://github.com/bodenberg/appdimens-ssps/blob/main/README.md) |
| **Kotlin Multiplatform** — Android, iOS, desktop, web | [appdimens-kmp](https://github.com/bodenberg/appdimens-kmp) | **3.2.0** | `implementation("io.github.bodenberg:appdimens-kmp:3.2.0")` | [Beginner guide](https://github.com/bodenberg/appdimens-kmp/blob/main/GUIDE-FOR-BEGINNERS.md) |
| **Apple** — iOS, iPadOS, macOS, tvOS, watchOS, visionOS (SwiftUI, UIKit) | [appdimens-ios](https://github.com/bodenberg/appdimens-ios) | **3.2.0** | Swift Package Manager: `https://github.com/bodenberg/appdimens-ios`, branch `main` (no version tag yet) | [Beginner guide](https://github.com/bodenberg/appdimens-ios/blob/main/GUIDE-FOR-BEGINNERS.md) |
| **Flutter** — Android, iOS, web, desktop | [appdimens-flutter](https://github.com/bodenberg/appdimens-flutter) | **3.2.0** | `flutter pub add appdimens_flutter` | [Beginner guide](https://github.com/bodenberg/appdimens-flutter/blob/main/GUIDE-FOR-BEGINNERS.md) |
| **React Native** — iOS & Android | [appdimens-react-native](https://github.com/bodenberg/appdimens-react-native) | **3.2.0** | `npm install appdimens-react-native` | [Docs](https://github.com/bodenberg/appdimens-react-native/blob/main/docs/README.md) |
| **Web** — HTML/CSS, React, Vue, Svelte, Angular | [appdimens-web](https://github.com/bodenberg/appdimens-web) (npm `webdimens`) | **3.2.1** | `npm install webdimens` | [Getting started](https://github.com/bodenberg/appdimens-web/blob/main/docs/getting-started.md) · [PT-BR](https://github.com/bodenberg/appdimens-web/blob/main/docs/pt-BR/getting-started.md) |
| **.NET** — MAUI, WPF, WinForms, WinUI 3, .NET for Android | [appdimens-net-binding](https://github.com/bodenberg/appdimens-net-binding) | **3.6.1** | `dotnet add package Bodenberg.AppDimens.Maui.Sdps` | [Docs](https://github.com/bodenberg/appdimens-net-binding/blob/main/docs/README.md) |
| **Qt** — Widgets & QML, Qt 5.12+ / Qt 6 (Windows, macOS, Linux, Android, iOS, embedded) | [appdimens-qt](https://github.com/bodenberg/appdimens-qt) | **3.2.0** | CMake `add_subdirectory(appdimens-qt)` → `AppDimens::Qt` · qmake `appdimens-qt.pri` | [README](https://github.com/bodenberg/appdimens-qt/blob/main/README.md) |
| **GTK** — GTK 3 / GTK 4 (C, PyGObject, GJS, Vala, Rust) + portable C99 core | [appdimens-gtk](https://github.com/bodenberg/appdimens-gtk) | **3.2.0** | `meson setup build -Dgtk=4` · pkg-config `appdimens-gtk4` | [README](https://github.com/bodenberg/appdimens-gtk/blob/main/README.md) |
| **LVGL** — v8.3 / v9 on MCUs and embedded Linux (ESP32, STM32, RP2040, Zephyr…) | [appdimens-lvgl](https://github.com/bodenberg/appdimens-lvgl) | **3.2.0** | from the repository: [ESP-IDF, PlatformIO, Arduino, Zephyr or CMake](https://github.com/bodenberg/appdimens-lvgl/blob/main/README.md) | [README](https://github.com/bodenberg/appdimens-lvgl/blob/main/README.md) |
| **Roku** — BrightScript / SceneGraph channels (FHD, HD, SD coordinate spaces, 10-foot UI) | [appdimens-roku](https://github.com/bodenberg/appdimens-roku) | **3.2.0** | copy `source/AppDimens*.brs` into the channel | [README](https://github.com/bodenberg/appdimens-roku/blob/main/README.md) |
| **Python** — Tkinter, PySide/PyQt, Kivy, pygame, pyglet, wx, Dear PyGui, Panda3D, **Blender** | [appdimens-py](https://github.com/bodenberg/appdimens-py) | **3.2.0** (not on PyPI yet) | `pip install git+https://github.com/bodenberg/appdimens-py` · Blender add-on zip | [README](https://github.com/bodenberg/appdimens-py/blob/main/README.md) |
| **PHP** — Laravel, Symfony, **WordPress**, plain PHP; responsive CSS for pages, numbers for images, PDFs and e-mail | [appdimens-php](https://github.com/bodenberg/appdimens-php) | **3.3.0** (not on Packagist yet) | [from the repository](https://github.com/bodenberg/appdimens-php/blob/main/docs/PUBLISHING.md#before-the-package-is-published) · WordPress plugin zip | [README](https://github.com/bodenberg/appdimens-php/blob/main/README.md) |
| **Rust** — egui, iced, Slint, Bevy, winit, **microcontrollers** (`no_std`) | [appdimens-rust](https://github.com/bodenberg/appdimens-rust) | **3.3.0** (not on crates.io yet) | `appdimens = { git = "https://github.com/bodenberg/appdimens-rust" }` | [README](https://github.com/bodenberg/appdimens-rust/blob/main/README.md) |
| **HarmonyOS** — ArkTS, ArkUI; phones, foldables, tablets, computers | [appdimens-harmonyos](https://github.com/bodenberg/appdimens-harmonyos) | **3.3.0** (not on ohpm yet, not tested on a device yet) | [from the repository](https://github.com/bodenberg/appdimens-harmonyos#install) | [README](https://github.com/bodenberg/appdimens-harmonyos/blob/main/README.md) |
| **Go** — Fyne, Gio, Ebitengine, servers that draw images or PDFs | [appdimens-go](https://github.com/bodenberg/appdimens-go) | no released version yet | `go get github.com/bodenberg/appdimens-go@main` | [README](https://github.com/bodenberg/appdimens-go/blob/main/README.md) |
| **Games** — Unity, Unreal Engine 5, Godot 4, custom C/C++ engines, .NET engines, Android; Windows, Linux, Steam Deck, Proton, macOS, iOS, Web, consoles; OpenGL, Vulkan, Direct3D 11/12, Metal, WebGPU; FSR, DLSS, XeSS | [appdimens-games](https://github.com/bodenberg/appdimens-games) | **3.3.0** | Unity UPM · UE5 plugin · Godot addon · CMake `native/` · Android `implementation("io.github.bodenberg:appdimens-games:3.2.0")` (3.3.0 is not on Maven Central yet) | [Engines](https://github.com/bodenberg/appdimens-games/blob/main/DOCUMENTATION/ENGINES.md) · [Beginner guide](https://github.com/bodenberg/appdimens-games/blob/main/DOCUMENTATION/GUIDE-FOR-BEGINNERS.md) |

> [!NOTE]
> In a registry today: Android, KMP and Games for Android (3.2.0) on **Maven Central**, Flutter on **pub.dev**, React Native and Web on **npm**, .NET on **NuGet**. From the repository for now: iOS (Swift Package Manager, branch `main`), Python, PHP, Rust, HarmonyOS, Go (`go get …@main`), LVGL and Games 3.3.0. Qt, GTK, Roku and the game-engine packages always build from source (CMake, Meson, Unity UPM, Unreal and Godot plugins). Each repository's README is the final word on its install line.

---

## 🚀 Your first line of code

The same idea — *16 of spacing, 18 of text* — on each platform:

**Android (Compose) · Kotlin Multiplatform**
```kotlin
import com.appdimens.dynamic.compose.*   // KMP: com.appdimens.kmp.compose.*

Text("Hello", fontSize = 18.ssp, modifier = Modifier.padding(16.sdp))
```

**Android (XML)** — with `appdimens-sdps` + `appdimens-ssps`
```xml
<TextView
    android:padding="@dimen/_16sdp"
    android:textSize="@dimen/_18ssp" />
```

**iOS (SwiftUI)**
```swift
import AppDimensDynamic

Text("Hello").font(.system(size: 18.ssp)).padding(16.sdp)
// Install once per window: ContentView().appDimens()
```

**Flutter**
```dart
import 'package:appdimens_flutter/appdimens.dart';

Padding(padding: EdgeInsets.all(16.sdp), child: Text('Hello', style: TextStyle(fontSize: 18.ssp)));
// Wrap your app once: AppDimensApp(child: MaterialApp(...))
```

**React Native**
```tsx
import { sdp, ssp } from 'appdimens-react-native';

<Text style={{ padding: sdp(16), fontSize: ssp(18) }}>Hello</Text>
```

**Web**
```html
<!-- No build step: the CDN script installs itself -->
<script src="https://cdn.jsdelivr.net/npm/webdimens@3.2.1/dist/webdimens.global.js"></script>
<p class="p:16sdp fs:18ssp">Hello</p>
<!-- With npm: import { install } from 'webdimens'; install(); -->
```

**.NET MAUI (XAML)**
```xml
<Label Text="Hello" Padding="{sdp:16}" FontSize="{ssp:18}" />
```

**Qt (QML)**
```qml
import AppDimens 1.0
Text { text: "Hello"; font.pixelSize: AppDimens.ssp(18); padding: AppDimens.sdp(16) }
```

**GTK (C)**
```c
AppDimensScope *ad = appdimens_scope_new_for_widget(window);
appdimens_scope_add_css(ad, "label { padding: 16sdp; font-size: 18ssp; }");
```

**LVGL**
```c
lv_appdimens_init(NULL);
lv_obj_set_style_pad_all(label, lv_ad_sdp(16), 0);
```

**Roku (BrightScript / SceneGraph)**
```brightscript
card.width = sdp(720)                 ' like sdp(16) on the Web; reads ui_resolutions (FHD, HD, SD)
font.size = AppDimens().fontSize(32) : pad = cdp(16, "brand")   ' custom strategy
```

**Python / Blender**
```python
import appdimens as ad
pad, text = ad.sdp(16), ad.ssp(18)          # Blender: appdimens_blender.region_dimens(context.region)
```

**PHP (Laravel · Symfony · WordPress)**
```php
echo (new AppDimens\Css\Page())->inject($html);                          // class="p:16sdp" → responsive CSS, no JavaScript
$pad = (new Dimens(DimenMetrics::fromPixels(1080, 1920, 3)))->sdpPx(16);  // numbers for an image or a PDF
```

**Rust (egui · iced · Slint · Bevy · embedded)**
```rust
let d = Dimens::new(Metrics::new(411.0, 914.0).with_density(2.625));   // one per window
let (pad, text) = (d.sdp(16.0), d.ssp(18.0));
```

**HarmonyOS (ArkTS · ArkUI)**
```ts
Text('Hello').fontSize(ssp(16)).padding(sdp(16))
```

**Go (Fyne · Gio · Ebitengine)**
```go
d := appdimens.New(appdimens.Metrics{Width: 411, Height: 914, Density: 2.625}) // one per window
pad, text := d.Sdp(16), d.Ssp(18)
```

**Games (Unity · Unreal · Godot · C/C++)**
```c
float hud = adg_ref_px(&m, AD_AUTO, 320);   // 320 px at 1080p → right size at 720p, 4K, 21:9, Steam Deck
```

More complete, copy-paste examples for every platform: **[DOCS/EXAMPLES.md](DOCS/EXAMPLES.md)**.

---

## 🧭 Which "strategy" should I use?

A **strategy** is just the rule used to grow a size. You choose it by the **name** you type. Most people only ever need the first two:

| If your app… | Use | Example | What it does |
|--------------|-----|---------|--------------|
| Runs mostly on phones (the normal case) | **scaled** | `16.sdp`, `16.ssp` | Grows in proportion to the screen. |
| Runs on phones **and** tablets/TVs | **auto** ⭐ | `16.asdp`, `16.assp` | Grows normally on phones, then slows down on big screens. |
| Needs a size that is a % of the screen | percent | `10.spaceW`, `20.spaceH` | Literal percentage of width/height. |
| Needs text between a minimum and a maximum | fluid | `16.fsdp`, `16.fssp` | Grows only inside a band (like CSS `clamp()`). |
| Targets very large TVs | logarithmic | `16.logsdp` | Grows very slowly. |
| Is a game or canvas | fit / fill | `16.ftsdp`, `16.flsdp` | Letterbox (never crop) or cover (always fill). |
| Needs real-world sizes | units | `10.mm`, `1.inch` | Physical millimetres, centimetres, inches. |

There are 14 strategies in total (also `power`, `interpolated`, `diagonal`, `perimeter`, `density`, `resize`). They are all explained in plain language in the **[Beginner guide](DOCS/GUIDE.md)**.

**Handy letters you can add at the end of any name:**

| Ending | Meaning | Example |
|--------|---------|---------|
| `a` | Also consider the screen shape (long/wide screens) | `16.sdpa` |
| `i` | In split-screen/multi-window, use the plain number, without scaling | `16.sdpi` |
| `Px` | Give me pixels instead of dp/points | `16.sdpPx` |
| `Ph`, `Lw`… | Switch the measured side when the device rotates | `32.sdpPh` |

`sdp` = scales with the **smallest side** of the screen · `wdp` = with the **width** · `hdp` = with the **height** · `ssp` = for **text** (respects the user's font size) · `sem` = for text that **ignores** the user's font size.

### 🧪 None of them fits? Write your own

Every code library has a new **custom** module (on each repository's `main`; it reaches the package registries with the next release): write the rule yourself, in one line, with autocomplete — or keep it as text in a JSON file shared by all your apps and platforms.

```kotlin
val Product = CustomScaleStrategy { (width / 360f).coerceIn(0.85f, 1.80f) }   // factor × every value
val Hud = scalingFormula { base * pow(sw / 360f, 0.8f) }                      // final value (base = 16)
Modifier.padding(16.cdp(Product))
```

Same names and same numbers on every platform. Not available in the Android XML resource libraries (`appdimens-sdps` / `appdimens-ssps`), which offer only the scaled strategy. **[DOCS/CUSTOM.md](DOCS/CUSTOM.md)** shows the syntax on each platform, the shared JSON format and links to every library's guides.

---

## 🤖 AI coding assistants (skills)

A **skill** is a set of instructions that teaches AI coding assistants (Claude Code, Codex, Gemini CLI, Cursor, Copilot, Windsurf…) how to use AppDimens correctly.

### ⭐ Easiest: install them all with one command — [appdimens-skills](https://github.com/bodenberg/appdimens-skills)

```bash
npx appdimens-skills
```

The installer finds the AI tools on your computer and the platforms in your project, and asks what to install. Your assistant then:

1. figures out **which screen the design was made for** (e.g. the Figma frame size),
2. understands **what each element should do** (list, grid, card, fixed line…),
3. picks the **right AppDimens library, strategy and value**, and
4. **checks its own work** after each edit (a built-in validator).

It covers every AppDimens library and four workflows: from **Figma**, from **Claude Design**, **converting existing screens**, and **creating new screens**. Claude Code users can also install it as a plugin: `/plugin marketplace add bodenberg/appdimens-skills`.

### 🔌 Prefer a server? — [appdimens-mcp](https://github.com/bodenberg/appdimens-mcp)

Any agent that speaks [MCP](https://modelcontextprotocol.io) can discover and use AppDimens without installing the skills: it calculates sizes on any screen, turns design sizes and token files into code, checks code and custom strategies, and reads the guides and skills. Not on npm yet; [how to connect it](https://github.com/bodenberg/appdimens-mcp#install).

### Per-library skills

Each library also ships its own skill with the detailed API:

| Where | Skill |
|-------|-------|
| All libraries, one installer | [appdimens-skills](https://github.com/bodenberg/appdimens-skills) (`npx appdimens-skills`) |
| This hub (routes to the right library) | [`skills/SKILL.md`](skills/SKILL.md) |
| Android Compose | [appdimens-dynamic/skills](https://github.com/bodenberg/appdimens-dynamic/tree/main/skills) |
| Kotlin Multiplatform | [appdimens-kmp/skills](https://github.com/bodenberg/appdimens-kmp/tree/main/skills) |
| iOS | [appdimens-ios/skills/appdimens-ios](https://github.com/bodenberg/appdimens-ios/tree/main/skills/appdimens-ios) |
| Flutter | [appdimens-flutter/skills](https://github.com/bodenberg/appdimens-flutter/tree/main/skills) |
| React Native | [appdimens-react-native/skills](https://github.com/bodenberg/appdimens-react-native/tree/main/skills) |
| Web | [appdimens-web/skills](https://github.com/bodenberg/appdimens-web/tree/main/skills) |
| .NET | [appdimens-net-binding/skills](https://github.com/bodenberg/appdimens-net-binding/tree/main/skills) (4 skills: SDPS, AppDimens.Net, Android XML, Android Dynamic) |
| Qt | [appdimens-qt/skills](https://github.com/bodenberg/appdimens-qt/tree/main/skills) |
| GTK | [appdimens-gtk/skills](https://github.com/bodenberg/appdimens-gtk/tree/main/skills) |
| LVGL | [appdimens-lvgl/skills](https://github.com/bodenberg/appdimens-lvgl/tree/main/skills) |
| Roku | [appdimens-roku/skills](https://github.com/bodenberg/appdimens-roku/tree/main/skills) |
| Python / Blender | [appdimens-py/skills](https://github.com/bodenberg/appdimens-py/tree/main/skills) |
| PHP | [appdimens-php/skills](https://github.com/bodenberg/appdimens-php/tree/main/skills) |
| Rust | [appdimens-rust/skills](https://github.com/bodenberg/appdimens-rust/tree/main/skills) |
| HarmonyOS | [appdimens-harmonyos/skills](https://github.com/bodenberg/appdimens-harmonyos/tree/main/skills) |
| Go | [appdimens-go/skills](https://github.com/bodenberg/appdimens-go/tree/main/skills) |
| Games | [appdimens-games/skills](https://github.com/bodenberg/appdimens-games/tree/main/skills) |

For AI tools that read a summary file, see [`LLMS.txt`](LLMS.txt).

---

## 📚 Documentation

| I want to… | Read |
|------------|------|
| Get started step by step | [DOCS/GUIDE.md](DOCS/GUIDE.md) |
| Copy working code | [DOCS/EXAMPLES.md](DOCS/EXAMPLES.md) |
| See the same feature on every platform | [DOCS/PLATFORMS.md](DOCS/PLATFORMS.md) |
| Upgrade from an older version | [DOCS/MIGRATION.md](DOCS/MIGRATION.md) |
| Handle rotation and foldables | [DOCS/ORIENTATION.md](DOCS/ORIENTATION.md) |
| Understand the math | [DOCS/THEORY.md](DOCS/THEORY.md) |
| Write my own scaling rule (custom strategies) | [DOCS/CUSTOM.md](DOCS/CUSTOM.md) |
| Check that a library computes the right numbers, or port AppDimens to a new language | [conformance/README.md](conformance/README.md) · [specification](conformance/SPEC.md) |
| See pictures and comparisons | [IMAGES/README.md](IMAGES/README.md) · [interactive comparison](DOCS/html/SCALING_COMPARISON_COMPLETE.html) |
| Read the papers (PDF) | [Precision scaling](DOCS/AppDimens_Precision_Scaling.pdf) · [Android](DOCS/AppDimens_Precision_Android_Scaling.pdf) · [UI](DOCS/AppDimens_Precision_UI_Scaling.pdf) · [Beyond DP](DOCS/Beyond_DP_Scaling.pdf) |

---

## ❓ FAQ

**Does it work for games outside Android?** Yes. `appdimens-games` 3.3 ships a Unity package, an Unreal Engine 5 plugin, a Godot 4 addon, a .NET package and a portable C/C++ SDK — Windows, Linux, Steam Deck, Proton, macOS, iOS, Web and consoles; OpenGL, Vulkan, Direct3D 11/12, Metal and WebGPU; FSR, DLSS, XeSS, MetalFX and TSR presets.

**Embedded displays and desktop toolkits?** Yes: LVGL (integer-only hot path for MCUs without FPU), Qt (Widgets/QML), GTK (3/4), Roku TV channels (BrightScript/SceneGraph) and Python (Tkinter, PySide, Kivy, pygame, Blender).

**Do I need to learn math to use it?** No. Replace `dp` with `sdp` and `sp` with `ssp`. The math is there if you are curious ([THEORY.md](DOCS/THEORY.md)).

**What is a "design base"?** Sizes are designed for a reference phone **300 units wide**. On that phone `16.sdp` is exactly 16. Wider screens get proportionally more.

**Does it respect the user's font-size accessibility setting?** Yes — `ssp` does. Use `sem` only when text must *not* follow it (e.g. inside a fixed badge).

**Will it slow my app down?** No. Values are cached; one lookup costs a few nanoseconds ([performance report](https://github.com/bodenberg/appdimens-dynamic/blob/main/PERFORMANCE.md)).

**Does it work with rotation, split screen and foldables?** Yes, values update automatically. Add `i` (`16.sdpi`) if a value must keep its plain number in split screen.

**XML or Compose on Android?** Both. `appdimens-sdps`/`appdimens-ssps` give ready-made `@dimen` resources for XML; `appdimens-dynamic` is for Compose and code. Many apps use both.

**Can I mix platforms in one design system?** Yes — that's the point. A designer's "16 sdp" means the same on every platform.

**Where do I report a bug?** In the repository of the library you use (e.g. [appdimens-flutter issues](https://github.com/bodenberg/appdimens-flutter/issues)). Problems with this hub's docs → [hub issues](https://github.com/bodenberg/appdimens/issues).

---

## 🗂️ How this repository is organised

This hub includes every library as a **Git submodule** (a link to another repository, pinned to a tested version).

```text
appdimens/                   ← you are here (the hub: docs + shared ideas)
├── DOCS/                    ← guides, examples, theory, migration
├── conformance/             ← the exact rules and 15 360 neutral test cases for every library
├── skills/                  ← hub AI skill (routes to the right library)
├── appdimens-dynamic/       ← Android Compose / Kotlin / Java
├── appdimens-sdps/          ← Android XML sizes
├── appdimens-ssps/          ← Android XML text sizes
├── appdimens-kmp/           ← Kotlin Multiplatform
├── appdimens-ios/           ← Apple platforms
├── appdimens-flutter/       ← Flutter
├── appdimens-react-native/  ← React Native
├── appdimens-web/           ← Web (npm: webdimens)
├── appdimens-net-binding/   ← .NET (MAUI, WPF, WinForms, WinUI, Android)
├── appdimens-qt/            ← Qt 5/6 — Widgets & QML
├── appdimens-gtk/           ← GTK 3/4 + portable C99 core
├── appdimens-lvgl/          ← LVGL v8/v9 (MCUs, embedded Linux)
├── appdimens-roku/          ← Roku BrightScript / SceneGraph
├── appdimens-py/            ← Python (Tk, Qt, Kivy, pygame…) + Blender add-on
├── appdimens-php/           ← PHP — Laravel, Symfony, WordPress; responsive CSS, images, PDFs
├── appdimens-rust/          ← Rust — egui, iced, Slint, Bevy, no_std
├── appdimens-harmonyos/     ← HarmonyOS — ArkTS, ArkUI
├── appdimens-go/            ← Go — Fyne, Gio, Ebitengine
├── appdimens-games/         ← Games: Unity, Unreal, Godot, C/C++, .NET, Android — every platform & graphics API
└── appdimens-skills/        ← AI assistant skills for every library (npx appdimens-skills)
```

Clone everything:

```bash
git clone --recurse-submodules https://github.com/bodenberg/appdimens.git
# already cloned? bring every library to its latest version:
git submodule update --init --remote
```

Only need one platform? Just use that library's repository directly.

---

## 🤝 Contributing, security, license

- **[CONTRIBUTING.md](CONTRIBUTING.md)** — how to help.
- **[SECURITY.md](SECURITY.md)** — how to report a vulnerability.
- **[CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)** — community rules.
- **[CHANGELOG.md](CHANGELOG.md)** — history of the hub and coordinated releases.
- **[LICENSE](LICENSE)** — Apache 2.0.

---

## 🇧🇷 Resumo em português

**AppDimens** é uma família de bibliotecas que faz os tamanhos da sua interface (espaçamentos, botões, textos) **ficarem do tamanho certo em qualquer tela** — celular, tablet, dobrável, TV, desktop e web.

- **Como usar:** troque `16.dp` por `16.sdp` e `16.sp` por `16.ssp`. A biblioteca ajusta o valor sozinha para a tela atual.
- **Celular + tablet/TV no mesmo app?** Use `16.asdp` / `16.assp` (estratégia *auto*): cresce normalmente no celular e desacelera em telas grandes.
- **Versões:** **3.2.0** na maioria (Web **3.2.1**, .NET **3.6.1**; Games, PHP, Rust e HarmonyOS **3.3.0**). Android, KMP, Flutter, React Native, Web e .NET já estão nos registros de pacotes. As demais instalam pelo repositório por enquanto; a tabela mostra como.
- **Novas plataformas:** **Qt** (Widgets/QML, Qt 5 e 6), **GTK** (3 e 4), **LVGL** (microcontroladores, sem FPU), **Roku** (BrightScript/SceneGraph), **Python** (Tkinter, PySide, Kivy, pygame e **Blender**; ainda fora do PyPI), **PHP** (Laravel, Symfony e WordPress; ainda fora do Packagist), **Rust** (egui, iced, Slint, Bevy e microcontroladores; ainda fora do crates.io), **HarmonyOS** (ArkTS e ArkUI; ainda fora do ohpm e sem teste em aparelho), **Go** (Fyne, Gio e Ebitengine; ainda sem versão publicada).
- **Jogos em todas as plataformas:** `appdimens-games` 3.3 atende Unity, Unreal Engine 5, Godot 4, engines próprias em C/C++ e .NET — Windows, Linux, Steam Deck, Proton, macOS, iOS, Android, Web e consoles; OpenGL, Vulkan, DirectX 11/12, Metal e WebGPU; presets de FSR, DLSS, XeSS, MetalFX e TSR; FOV para ultrawide; jogos 2D, pixel art, 3D, FPS, mundo aberto e AAA.
- **Escolha sua plataforma** na tabela [📦 Pick your platform](#-pick-your-platform) — cada uma tem guia para iniciantes.
- **Nenhuma estratégia serve?** O novo módulo *custom* deixa você escrever a sua própria regra em uma linha, com autocomplete (`CustomScaleStrategy { (width / 360f).coerceIn(0.85f, 1.8f) }`), ou em texto num JSON compartilhado entre apps e plataformas — veja [DOCS/CUSTOM.md](DOCS/CUSTOM.md).
- **Mesmos nomes em todas as plataformas:** `sdp`, `ssp`, `asdp`… significam a mesma coisa em todas.
- **Assistentes de IA:** rode `npx appdimens-skills` para instalar as skills de todas as bibliotecas no seu Claude Code, Codex, Cursor, Copilot etc. ([appdimens-skills](https://github.com/bodenberg/appdimens-skills)). Cada biblioteca também traz a sua *skill*; a skill do hub está em [`skills/SKILL.md`](skills/SKILL.md).
- **Servidor MCP:** o [appdimens-mcp](https://github.com/bodenberg/appdimens-mcp/blob/main/README.pt-BR.md) deixa qualquer agente compatível calcular tamanhos, converter designs e conferir código sem instalar as skills (ainda fora do npm).

---

## 👤 Author

**Jean Bodenberg** — [@bodenberg](https://github.com/bodenberg) · [appdimens-project.web.app](https://appdimens-project.web.app/)

If AppDimens helps you, please ⭐ this repository and the libraries you use.

<div align="center">

[📘 Guide](DOCS/GUIDE.md) · [💡 Examples](DOCS/EXAMPLES.md) · [🧭 Platforms](DOCS/PLATFORMS.md) · [♻️ Migration](DOCS/MIGRATION.md) · [🔄 Orientation](DOCS/ORIENTATION.md) · [📐 Theory](DOCS/THEORY.md)

</div>
