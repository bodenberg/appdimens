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
| `CARGO_REGISTRY_TOKEN` | [`appdimens-rust`](https://github.com/bodenberg/appdimens-rust/settings/secrets/actions) and [`appdimens-upscaler`](https://github.com/bodenberg/appdimens-upscaler/settings/secrets/actions) | Only for the first version. One token for each repository, from [crates.io/settings/tokens](https://crates.io/settings/tokens), with the scope `publish-new` and a short expiration: crate `appdimens` for the first, crate pattern `appdimens-upscaler*` for the second. The e-mail of the crates.io account must be confirmed. |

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
| crates.io, after the first version: `appdimens`, `appdimens-upscaler`, `appdimens-upscaler-codecs`, `appdimens-upscaler-cli` | Settings of each crate, "Trusted Publishing" | Owner `bodenberg`, no environment; repository `appdimens-rust` with workflow `release.yml`, or repository `appdimens-upscaler` with workflow `publish.yml`. Then delete the secret and revoke the token. |

## Only a tag

- **iOS** (Swift Package Manager) and **GTK**, **Qt**, **Roku**: the version tag is the release.
- **Go**: the version tag is the release. The first one is `v1.0.0`, and not 3.x ([why](https://github.com/bodenberg/appdimens-go/blob/main/docs/PUBLISHING.md#why-v1-and-not-v3)).
- **PHP**: submit the repository once at [packagist.org](https://packagist.org/packages/submit), then tags are enough.
- **LVGL in the Arduino IDE**: one request at [arduino/library-registry](https://github.com/arduino/library-registry), then tags are enough.

## From your own computer

**HarmonyOS** (ohpm, package `appdimens`): no GitHub secret and no workflow yet, because the CI does not build the
`.har`. The steps are in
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
grep -rnE "not on (PyPI|Packagist|crates\.io|ohpm|npm|Maven Central)|no version tag yet|next release|not published yet|3\.3\.0 (is )?not (on|there)" --include=*.md --include=*.txt .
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
