<!--
README template. Rules: ../STANDARD.md.
Replace every {{PLACEHOLDER}}. Delete any section that does not apply.
Target length: 80–150 lines. Depth goes in the wiki, not here.
Badge color: one hex for every badge ({{BADGE_HEX}}, default 2F6FEB, readable on light and dark).
-->

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/assets/logo-dark.png">
    <img src="docs/assets/logo.png" width="220" alt="{{PROJECT_NAME}}">
  </picture>
</p>

<h1 align="center">{{PROJECT_NAME}}</h1>

<p align="center"><em>{{ONE_LINE_TAGLINE}}</em></p>

<p align="center">
  <a href="https://github.com/{{OWNER}}/{{REPO}}/actions"><img src="https://img.shields.io/github/actions/workflow/status/{{OWNER}}/{{REPO}}/{{CI_WORKFLOW}}.yml?style=flat-square&color={{BADGE_HEX}}&label=CI" alt="CI"></a>
  <a href="https://github.com/{{OWNER}}/{{REPO}}/releases"><img src="https://img.shields.io/github/v/release/{{OWNER}}/{{REPO}}?style=flat-square&color={{BADGE_HEX}}&label=release" alt="Release"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-{{LICENSE_SHORT}}-{{BADGE_HEX}}?style=flat-square" alt="License"></a>
  <a href="PRIVACY.md"><img src="https://img.shields.io/badge/privacy-{{PRIVACY_SHORT}}-{{BADGE_HEX}}?style=flat-square" alt="Privacy"></a>
</p>

<p align="center">
  <img src="docs/assets/{{DEMO_FILE}}" width="760" alt="{{DEMO_ALT_TEXT}}">
</p>

{{TWO_SENTENCE_DESCRIPTION: what it is, who it is for.}}

**[Wiki](https://github.com/{{OWNER}}/{{REPO}}/wiki)** ·
[Install](https://github.com/{{OWNER}}/{{REPO}}/wiki/Install) ·
[Guide](https://github.com/{{OWNER}}/{{REPO}}/wiki/Guide) ·
[FAQ](https://github.com/{{OWNER}}/{{REPO}}/wiki/FAQ) ·
[Changelog](CHANGELOG.md)

## Features

- {{FEATURE_1}}
- {{FEATURE_2}}
- {{FEATURE_3}}

## Quick start

```bash
{{INSTALL_COMMAND}}
{{RUN_COMMAND}}
```

<!-- Optional: show the result. Before/after code (Prettier-style) or a second screenshot. -->

### Before

```{{LANG}}
{{BEFORE}}
```

### After

```{{LANG}}
{{AFTER}}
```

## How it works

<p align="center"><img src="docs/assets/how-it-works.svg" width="720" alt="{{DIAGRAM_ALT_TEXT}}"></p>

{{ONE_PARAGRAPH}}

## Your data

{{WHAT_LEAVES_THE_MACHINE_IN_ONE_PARAGRAPH}} Full details: [PRIVACY.md](PRIVACY.md).

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Security reports: [SECURITY.md](SECURITY.md).

## License

{{LICENSE_NAME}}. See [LICENSE](LICENSE).
