# Publishing

What each library needs to reach its registry. **Keys never go into a file, a chat or a log**: they are typed once into
the GitHub page linked below, and GitHub never shows them again. Where the registry can trust a GitHub workflow
directly (OIDC, "trusted publishing"), there is no key at all.

Publishing starts by hand or with a version tag, never with a merge. A published version cannot be replaced.

## Secrets

| Secret | Page to paste it in | What it is |
|---|---|---|
| `MAVEN_CENTRAL_USERNAME`, `MAVEN_CENTRAL_PASSWORD` | [`appdimens`](https://github.com/bodenberg/appdimens/settings/secrets/actions) | The two halves of a user token from [central.sonatype.com/usertoken](https://central.sonatype.com/usertoken), not the login. Choose a short expiration. |
| `MAVEN_SIGNING_KEY`, `MAVEN_SIGNING_PASSWORD` | [`appdimens`](https://github.com/bodenberg/appdimens/settings/secrets/actions) | The GPG key that signed the earlier versions: the output of `gpg --armor --export-secret-keys <key id>`, and its passphrase. |
| `PUB_CREDENTIALS` | [`appdimens-flutter`](https://github.com/bodenberg/appdimens-flutter/settings/secrets/actions) | The content of `pub-credentials.json` after `dart pub login`: `~/.config/dart/` on Linux, `~/Library/Application Support/dart/` on macOS, `%APPDATA%\dart\` on Windows. It gives access to every package of the account, so delete the secret after the release. |
| `PLATFORMIO_AUTH_TOKEN` | [`appdimens-lvgl`](https://github.com/bodenberg/appdimens-lvgl/settings/secrets/actions) | Printed by `pio account token`, after `pio account login`. |
| `CARGO_REGISTRY_TOKEN` | [`appdimens-rust`](https://github.com/bodenberg/appdimens-rust/settings/secrets/actions) and [`appdimens-upscaler`](https://github.com/bodenberg/appdimens-upscaler/settings/secrets/actions) | Only for the first version. One token for each repository, from [crates.io/settings/tokens](https://crates.io/settings/tokens), with the scope `publish-new` and a short expiration: crate pattern `appdimens*` for the first (it also covers `appdimens-egui`, `-iced`, `-bevy` and `-winit`), crate pattern `appdimens-upscaler*` for the second. The e-mail of the crates.io account must be confirmed. |

The Maven keys serve the five Android and Kotlin repositories, because all of them are published by
[`publish-maven.yml`](../.github/workflows/publish-maven.yml) in this repository.

## Trust without a key

| Registry | Where | What to fill in |
|---|---|---|
| npm: [`webdimens`](https://www.npmjs.com/package/webdimens/access), [`appdimens-react-native`](https://www.npmjs.com/package/appdimens-react-native/access), [`appdimens-skills`](https://www.npmjs.com/package/appdimens-skills/access) | Settings of each package, "Trusted publishing", GitHub Actions | User `bodenberg`; repository `appdimens-web`, `appdimens-react-native` or `appdimens-skills`; workflow `release.yml`; no environment; allow `npm publish`. npm drops a configuration that is not used within two days, so do it just before the release. |
| NuGet: every package of `appdimens-net-binding` | [nuget.org](https://www.nuget.org), user menu, "Trusted Publishing" | Owner `bodenberg`, repository `appdimens-net-binding`, workflow `release.yml`, no environment. |
| NuGet: `AppDimens.Games` and `AppDimens.Games.Custom` | The same page, a second policy | Owner `bodenberg`, repository `appdimens-games`, workflow `nuget.yml`, no environment. |
| PyPI: `appdimens` | [Publishing](https://pypi.org/manage/account/publishing/), "Add a new pending publisher" | Project `appdimens`, owner `bodenberg`, repository `appdimens-py`, workflow `publish.yml`, no environment. It does not reserve the name until the first release. |
| ESP Component Registry: `appdimens-lvgl` | [components.espressif.com](https://components.espressif.com), "Permissions" | Create the component, then add a trusted uploader: repository `bodenberg/appdimens-lvgl`, workflow `publish.yml`. |
| crates.io, after the first version: `appdimens`, `appdimens-egui`, `appdimens-iced`, `appdimens-bevy`, `appdimens-winit`, `appdimens-upscaler`, `appdimens-upscaler-codecs`, `appdimens-upscaler-cli` | Settings of each crate, "Trusted Publishing" | Owner `bodenberg`, no environment; repository `appdimens-rust` with workflow `release.yml`, or repository `appdimens-upscaler` with workflow `publish.yml`. Then delete the secret and revoke the token. |

## Only a tag

- **iOS** (Swift Package Manager) and **GTK**, **Qt**, **Roku**: the version tag is the release.
- **Go**: the version tag is the release. The first one is `v1.0.0`, and not 3.x ([why](https://github.com/bodenberg/appdimens-go/blob/main/docs/PUBLISHING.md#why-v1-and-not-v3)).
- **PHP**: submit the repository once at [packagist.org](https://packagist.org/packages/submit), then tags are enough.
- **LVGL in the Arduino IDE**: one request at [arduino/library-registry](https://github.com/arduino/library-registry), then tags are enough.

## From your own computer

**HarmonyOS** (ohpm, package `appdimens`): no GitHub secret and no workflow that publishes. The steps are in
[`docs/PUBLISHING.md`](https://github.com/bodenberg/appdimens-harmonyos/blob/main/docs/PUBLISHING.md) of
`appdimens-harmonyos`. They come from third-party guides and have not been tried.

1. Create an account at [ohpm.openharmony.cn](https://ohpm.openharmony.cn). Do this first: the site may ask for an
   identity check, and what it accepts from outside China is not known.
2. Create an RSA key in PEM format with a passphrase. Only the `.pub` half goes to the site; the private key stays on
   your computer. Treat it as valid for every package of the account.
3. Copy the publish id from the account page.
4. Build the package with Huawei's tools and test it on a device before publishing.

**MCP server** (npm, package `appdimens-mcp`): npm sets a trusted publisher only in an existing package, so the first
version goes from a checkout of `main`, with no secret: `npm ci`, `npm login`, `npm publish --access public`. Then the
tag `v0.1.0` starts its `release.yml`, which publishes to the MCP Registry through GitHub, also without a key. Before
the next version, add the trusted publisher: user `bodenberg`, repository `appdimens-mcp`, workflow `release.yml`, no
environment, allow `npm publish`. The steps are in
[`CONTRIBUTING.md`](https://github.com/bodenberg/appdimens-mcp/blob/main/CONTRIBUTING.md); the workflow has not run yet.

## After a release: documents that say "not published yet"

Until the first release, the documents say how to install from the repository. Once a version is really in its registry,
search for these texts in this hub, in the library and in `appdimens-skills`, and put the normal install line back:

```bash
grep -rnE "not on (PyPI|Packagist|crates\.io|ohpm|npm|Maven Central)|no version tag yet|next release|not published yet|3\.3\.0 (is )?not (on|there)|ainda não (está|foi|existe)" --include=*.md --include=*.txt .
```

The README is part of most packages, so in the library itself do it in the commit that raises the version.

## How to publish

1. Raise the version of the library and update its changelog; merge with the CI green; create the tag `v<version>`.
2. Start the workflow:

| Library | Workflow |
|---|---|
| dynamic, sdps, ssps, kmp, games (Android) | [`appdimens` › Publish to Maven Central](https://github.com/bodenberg/appdimens/actions/workflows/publish-maven.yml): first `check`, then `upload`, and press "Publish" at [central.sonatype.com](https://central.sonatype.com/publishing/deployments) |
| web, React Native, skills, Python, Flutter, Rust | starts with the tag |
| .NET | [`appdimens-net-binding` › Release](https://github.com/bodenberg/appdimens-net-binding/actions/workflows/release.yml) with `push_nuget` = `true` |
| Games for .NET | [`appdimens-games` › NuGet](https://github.com/bodenberg/appdimens-games/actions/workflows/nuget.yml) on `main`, with `push` = `true` |
| Upscaler | [`appdimens-upscaler` › publish](https://github.com/bodenberg/appdimens-upscaler/actions/workflows/publish.yml) on the tag, with "publish" on |
| LVGL | [`appdimens-lvgl` › publish](https://github.com/bodenberg/appdimens-lvgl/actions/workflows/publish.yml) on the tag, with "Publish" on |

## The 3.3.0 release

Everything is written: one draft pull request in each repository has the version, the changelog and the texts as they
must read once the package is public. **Merge each one only on the day**, because the documents then say that the package
exists.

In every library, in this order:

1. In the pull request, put the date in the changelog, where there is one:
   `grep -rl "— not published yet" --include=CHANGELOG.md . | xargs perl -pi -e "s/— not published yet/— $(date +%F)/"`
2. Merge it with the CI green, and wait for the CI of `main`.
3. Create the tag of the table on that commit. Where the workflow starts with the tag, the tag publishes.
4. Open the page of the package and look at the version before going to the next step.

| Step | Library | Pull request | Tag | What publishes |
|---|---|---|---|---|
| 1 | dynamic | [28](https://github.com/bodenberg/appdimens-dynamic/pull/28) | `3.3.0` | Publish to Maven Central, `ref` = the tag: `check`, `upload`, then "Publish" in the portal |
| 1 | sdps | [9](https://github.com/bodenberg/appdimens-sdps/pull/9) | `3.3.0` | the same |
| 1 | ssps | [10](https://github.com/bodenberg/appdimens-ssps/pull/10) | `3.3.0` | the same |
| 1 | kmp | [14](https://github.com/bodenberg/appdimens-kmp/pull/14) | `3.3.0` | the same |
| 1 | games | [73](https://github.com/bodenberg/appdimens-games/pull/73) | `3.3.0` | the same for Android; NuGet workflow with `push` = `true` for .NET |
| 2 | .NET | [19](https://github.com/bodenberg/appdimens-net-binding/pull/19) | `v3.7.0` | Release, `push_nuget` = `true`. See the note below. |
| 3 | web | [14](https://github.com/bodenberg/appdimens-web/pull/14) | `v3.3.0` | the tag |
| 3 | React Native | [14](https://github.com/bodenberg/appdimens-react-native/pull/14) | `v3.3.0` | the tag |
| 3 | Python | [10](https://github.com/bodenberg/appdimens-py/pull/10) | `v3.3.0` | the tag |
| 3 | Flutter | [17](https://github.com/bodenberg/appdimens-flutter/pull/17) | `3.3.0` | the tag. First press "Enable workflow" at [publish](https://github.com/bodenberg/appdimens-flutter/actions/workflows/publish.yml): it is switched off. |
| 3 | Rust | [7](https://github.com/bodenberg/appdimens-rust/pull/7) | `v3.3.0` | the tag |
| 3 | Upscaler, after Rust | [3](https://github.com/bodenberg/appdimens-upscaler/pull/3) | `v0.1.0` | the workflow `publish` on the tag |
| 4 | iOS | [21](https://github.com/bodenberg/appdimens-ios/pull/21) | `v3.3.0` | the tag is the release |
| 4 | GTK | [9](https://github.com/bodenberg/appdimens-gtk/pull/9) | `v3.3.0` | the tag is the release |
| 4 | Qt | [10](https://github.com/bodenberg/appdimens-qt/pull/10) | `v3.3.0` | the tag is the release |
| 4 | Roku | [10](https://github.com/bodenberg/appdimens-roku/pull/10) | `v3.3.0` | the tag is the release |
| 4 | LVGL | [10](https://github.com/bodenberg/appdimens-lvgl/pull/10) | `v3.3.0` | the workflow `publish` on the tag |
| 4 | Go | [6](https://github.com/bodenberg/appdimens-go/pull/6) | `v1.0.0` | the tag is the release. See the note below. |
| 4 | PHP | [5](https://github.com/bodenberg/appdimens-php/pull/5) | `v3.3.0` | submit the repository once at Packagist |
| 4 | HarmonyOS | [10](https://github.com/bodenberg/appdimens-harmonyos/pull/10) | `v3.3.0` | from your own computer |
| 5 | Skills | [23](https://github.com/bodenberg/appdimens-skills/pull/23) | `v0.6.0` | the tag. Merge it only when `node scripts/verify-registries.mjs` finds every package. |
| 6 | MCP server | [6](https://github.com/bodenberg/appdimens-mcp/pull/6) | `v0.1.0` | move the pins in `scripts/pins.mjs`, `npm run sync`, `npm run check`, `npm run conformance`; then as in the section above |

- **.NET** carries the Android libraries inside. After step 1 is public, in its pull request: run
  `scripts/sync-aar-from-maven.sh <sdps|ssps|dynamic> 3.3.0` for each one, then `scripts/generate-docs.sh`, and wait for
  the CI. Only then merge.
- **crates.io** accepts about five new crates at once and then one every ten minutes. If a run stops for that, run it
  again: it skips the crates that are already there.
- **Go**: `fynedimens`, `giodimens` and `ebitendimens` are modules of their own. After the tag `v1.0.0`, make them ask for
  that version of the core in a second commit, and tag it `fynedimens/v1.0.0`, `giodimens/v1.0.0` and
  `ebitendimens/v1.0.0`.
- **Games** needs its GitHub release from the same tag; its `release.yml` makes it.
- This hub comes with step 5: its own pull request, [52](https://github.com/bodenberg/appdimens/pull/52), changes the install lines, and moves the submodules to the tags.
