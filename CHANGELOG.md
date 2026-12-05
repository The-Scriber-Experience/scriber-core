# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [3.1.2] - 2026-12-05

### Added
- Added a `golden_ratio_direction` option to `multi_gradient()` for increasing or decreasing Golden Ratio segment lengths from left to right.

### Changed
- Moved `ipykernel` out of the base requirements and kept it in the `full` extra for notebook workflows.
- Updated the README with the Eigenscribe logo and canonical shared image assets for The Scriber Experience and Scriber Labs interfaces.
- Synchronized release, setup, color-catalog, and repository guidance with the current package layout and release workflow.
- Bumped the distribution and runtime package versions to `3.1.2`.

## [3.1.1] - 2026-12-05

### Changed
- Updated the README with current installation extras, the 3.0 migration notes, and PyPI-compatible documentation links.
- Bumped the distribution and runtime package versions to `3.1.1`.

## [3.1.0] - 2026-12-05

### Changed
- Bumped the distribution and runtime package versions to `3.1.0`.
- Made the `full` extra reuse `viz` and add notebook support, avoiding duplicated visualization requirements.

## [3.0.0] - 2026-12-05

### Changed
- Bumped the distribution and runtime package versions to `3.0.0`.
- Renamed `COLOR_PERNARY`, `COLOR_PERNARY_LIGHT`, and `COLOR_PERNARY_DARK` to `COLOR_QUINARY`, `COLOR_QUINARY_LIGHT`, and `COLOR_QUINARY_DARK`; renamed the `THEME_TOKENS` keys `pernary`, `pernary_light`, and `pernary_dark` to `quinary`, `quinary_light`, and `quinary_dark`.
- Rebuilt theme colormaps directly from `COLOR_PALETTE` and `GRADIENT_PRESETS`, and renamed the unique green colormap `HEATMAP_RAMP_GREEN` to `HEATMAP_GREEN_GRADIENT`.
- Consolidated the theme around the canonical color and gradient containers: colors and gradients are the product; the other theme layers were convenience aliases from a time when the canonical dictionaries were not trusted. This removes palette archaeology and gives future colors one lookup path.

### Removed
- Removed EIGEN and Sephirah theme exports: `EIGEN_NODES`, `EIGEN_COLORS`, `EIGEN_CYAN`, `EIGEN_SKY`, `EIGEN_BLUE`, `EIGEN_PURPLE`, `EIGEN_NODE_NAMES`, `SEPHIRAH_NODES`, `SEPHIRAH_NODE_COLORS`, `SEPHIRAH_LABEL_COLORS`, `SEPHIRAH_NAMES`, `SEPHIRAH_CYCLE`, `COLOR_TEXT_SEPHIRAH`, `COLOR_SEPHIRAH_CYAN`, `COLOR_SEPHIRAH_BG`, `COLOR_SEPHIRAH_GLOW`, and `COLOR_SEPHIRAH_BORDER`.
- Removed gradient aliases `GRADIENT_0_CYANS`, `GRADIENT_1_CYAN_SKY`, `GRADIENT_2_CYAN_BLUE`, `GRADIENT_3_TEAL_BLUE`, `GRADIENT_4_CYAN_PURPLE`, `GRADIENT_5_CYAN_DEEP_PURPLE`, `GRADIENT_6_CYAN_PINK`, `GRADIENT_7_FULL_FLOW`, `GRADIENT_8_SYNTHWAVE`, `GRADIENT_8_SYNTHWAVE_REV`, and `EIGENSCRIBE_GRADIENTS`.
- Removed ramp and palette lists `RAMP_GREEN`, `RAMP_BLUE`, `RAMP_PURPLE`, `RAMP_MAGENTA`, `RAMP_DEEP_PURPLE`, `RAMP_DEEP_VIOLET`, `RAMP_SKY_BLUE`, `PALETTE_PINK_AMBER`, `PALETTE_NEON_GREEN`, `PALETTE_CYAN_BLUE`, `PALETTE_BLUE_VIOLET`, and `PALETTE_INDIGO_MAGENTA`; generated maps `PALETTE_PINK_AMBER_MAP`, `PALETTE_NEON_GREEN_MAP`, `PALETTE_CYAN_BLUE_MAP`, `PALETTE_BLUE_VIOLET_MAP`, `PALETTE_INDIGO_MAGENTA_MAP`, `RAMP_GREEN_MAP`, `RAMP_BLUE_MAP`, `RAMP_PURPLE_MAP`, and `RAMP_MAGENTA_MAP`; and `COMPARISON_PALETTES`.
- Removed `STYLE_1_PALETTE`, `STYLE_3_PALETTE`, `STYLE_4_PALETTE`, `NETWORKX_GRAPHS_PALETTE`, and `FOUR_COLOR_ACCENT`.
- Removed the heatmap aliases `HEATMAP_COSMIC_SEPHIRAH`, `HEATMAP_SEPHIRAH_SPECTRUM`, `HEATMAP_RAMP_BLUE`, `HEATMAP_RAMP_PURPLE`, and `HEATMAP_RAMP_MAGENTA`; renamed `HEATMAP_RAMP_GREEN` to `HEATMAP_GREEN_GRADIENT`. Removed the colormap keys `cosmic_sephirah`, `sephirah_spectrum`, `ramp_green`, `ramp_blue`, `ramp_purple`, and `ramp_magenta` (the green gradient is now `green_gradient`).
- Removed redundant `THEME_TOKENS` keys `math`, `text_sephirah`, `sephirah_cyan`, `sephirah_bg`, `sephirah_glow`, `sephirah_border`, `sephirah_keter`, `sephirah_chokhmah`, `sephirah_binah`, `sephirah_chesed`, `sephirah_gevurah`, `sephirah_tiferet`, `sephirah_netzach`, `sephirah_hod`, `sephirah_yesod`, `sephirah_malkuth`, `eigen_cyan`, `eigen_sky`, `eigen_blue`, `eigen_purple`, `eigen_node_0`, `eigen_node_1`, `eigen_node_2`, `eigen_node_3`, `eigen_node_4`, `eigen_node_5`, `eigen_node_6`, `eigen_node_7`, `eigen_node_8`, `eigen_node_9`, `cyan_pure`, `blue_vibrant`, `blue_azure`, `blue_sky_light`, `purple_soft`, `indigo_accent`, `violet_deep`, `pink_hot`, `orange_bright`, `orange_coral`, `amber_warm`, `accent_green`, `accent_blue`, `accent_magenta`, and `accent_amber`.
- Removed legacy CLI color aliases `eigen_sephirah_cyan`, `sephirah_keter`, `sephirah_chokhmah`, `sephirah_binah`, `sephirah_chesed`, `sephirah_gevurah`, `sephirah_tiferet`, `sephirah_netzach`, `sephirah_hod`, `sephirah_yesod`, and `sephirah_malkuth` from the ANSI palette and token lookup.

## [2.1.0] - 2026-12-05

### Added
- Added `viz` and `full` optional dependency extras for plotting and notebook workflows, plus a cross-platform CI matrix with base-install import checks.
- Added concise Markdown digests for the archived COOP engineering references.

### Changed
- Reduced required runtime dependencies to Click and pyfiglet; moved `ipykernel` into the `full` extra and made plotting imports lazy so base installs can use the palette, Mermaid helpers, and core CLI.
- Bumped the package version to `2.1.0` and documented how to install visualization support.

### Removed
- Removed the stale Read the Docs project URL because hosted documentation is not configured.

## [2.0.2] - 2026-11-24

### Added
- Added the `aurora_green`, `green_pond`, and `sleeping_beauty` palette tokens and the `aurora` multi-stop gradient preset.

### Changed
- Added `python -m eigenscribe` as a root module launcher and retained `python -m eigenscribe.cli` as an alternative CLI launcher.

### Fixed
- Corrected CLI message and palette colors to use canonical TrueColor values, fixed gradient preview and banner options, and enabled Windows VT mode with pointer-sized console handles.
- Configured UTF-8 for Windows MSYS pipe output unless `PYTHONIOENCODING` is explicitly set, and warned when an MSYS terminal uses Click older than 8.5; documented UCRT64 activation and separate-environment guidance.

## [2.0.1] - 2026-11-24

### Changed
- Renamed the visual styling skill to `tse-visual-styling` and aligned its guidance with The Scriber Experience (TSE), Eigenscribe, and `scriber-core` terminology.

## [1.0.2] - 2026-11-23

### Added
- Comprehensive design tokens and gradient reference document in `docs/colors-and-gradients.md`.
- `theme`, `mermaid`, and `doctor` subcommands in `src/cli/main.py`.
- Re-exported `cli_group` in `src/cli/__init__.py` and `PRESETS` alias in `src/frontend/gradients.py`.
- New standard in `docs/workspace-setup-guide.md`: mandatory rule prohibiting duplicate file/folder names (case-insensitive and separator-normalized), with exceptions for `__init__.py` and `main.py`.
- AI-Generated Content Disclosure Standard in `docs/workspace-setup-guide.md` (section 4) — requiring disclosure notices, dedicated `docs/` placement, and README cross-references for AI-generated documentation.
- GitHub Actions release workflow (`.github/workflows/publish.yml`) that runs the test suite on Python 3.10–3.12, builds the sdist + wheel with `uv build` (with a wheel-import smoke test), and publishes to PyPI/TestPyPI via `uv publish` using Trusted Publishing (OIDC, no stored tokens); triggered by `vX.Y.Z` SemVer tag pushes or manual `workflow_dispatch`.
- `src/scriber_core/__init__.py` package root that exports `__version__` and re-exports the `frontend` and `cli` subpackages, establishing `scriber_core` as the single public import namespace.

### Changed
- Collapsed multi-path `try/except ImportError` fallback chains across `src/frontend/gradients.py`, `src/frontend/the_scriber_experience/style/gradient_presets.py`, `src/frontend/the_scriber_experience/style/semantic_roles.py`, `src/frontend/the_scriber_experience/mermaid/theme.py`, `src/cli/main.py`, `src/cli/messaging.py`, and `src/cli/__main__.py` into canonical absolute imports (`frontend.*` and `cli.*`).
- Refactored `src/frontend/the_scriber_experience/style/gradient_presets.py` to import and re-export gradient presets directly from `frontend.gradients`.
- Updated CLI package exports and repointed all `cli.colors` consumers to `cli.colors_table`.
- Renamed `src/frontend/THE_SCRIBER_EXPERIENCE/` to `src/frontend/the_scriber_experience/` (PEP 8 compliant package naming).
- Updated all imports across `src/`, `boilerplates/`, and `tests/` to use `the_scriber_experience` instead of `THE_SCRIBER_EXPERIENCE`.
- Removed `sys.modules` aliasing hacks in `src/frontend/__init__.py` that bridged uppercase and lowercase import names.
- Removed try/except import fallback in `src/cli/main.py` that attempted `THE_SCRIBER_EXPERIENCE` before `the_scriber_experience`.
- Updated `pyproject.toml` console script entry point to `cli.main:main`.
- Updated `docs/workspace-setup-guide.md` to explicitly state `COLOR_PALETTE` in `src/frontend/colors.py` as the canonical source of truth with the repo-wide hex constraint.
- Renamed `src/frontend/the_scriber_experience/style/tse_colors.py` to `semantic_roles.py` to eliminate naming collision with `colors.py` in the parent directory.
- Renamed `src/frontend/the_scriber_experience/style/tse_gradients.py` to `gradient_presets.py` to eliminate naming collision with `gradients.py` in the parent directory.
- Moved `src/frontend/messaging.py` to `src/cli/messaging.py` — all CLI-specific terminal styling now lives in `src/cli/`.
- Consolidated the TSE/semantic/CLI/EIGEN color palettes (`TSE_COLORS`, `SEMANTIC_COLORS`, `CLI_COLORS`, `EIGEN_COLORS`, `EIGEN_NODE_COLORS`, `EIGEN_LABEL_COLORS`) into `src/frontend/colors.py`, making `src/frontend/colors.py` and `src/frontend/gradients.py` the sole source of truth for colors and gradients; repointed `src/cli/main.py`, `src/frontend/__init__.py`, and `src/frontend/the_scriber_experience/__init__.py` to them.
- Consolidated the two top-level packages into a single `scriber_core` namespace: moved `src/frontend/` → `src/scriber_core/frontend/` and `src/cli/` → `src/scriber_core/cli/`, repointed every import to `scriber_core.frontend.*` / `scriber_core.cli.*`, updated the console entry point to `scriber_core.cli.main:main`, the wheel packages to `["src/scriber_core"]`, and the CI wheel smoke test to `import scriber_core` — so the distribution no longer installs generic top-level `frontend`/`cli` packages that could collide with consumer projects.

### Removed
- Deleted duplicate `src/cli/colors.py` facade in favor of direct `cli.colors_table` imports, establishing `src/frontend/colors.py` as the single owner of the `colors` module name.
- Deleted stray package marker `src/__init__.py` to eliminate ambiguous `src.`-prefixed imports and maintain `packages = ["src/frontend", "src/cli"]` parity.
- Removed `src/frontend/messaging.py` (moved to `src/cli/messaging.py`) — all CLI-specific terminal styling now lives in `src/cli/`.
- Removed deprecated `src/frontend/the_scriber_experience/cli/` directory and its contents (`__init__.py`, `gradients.py`, `main.py`, `messaging.py`), consolidating all CLI utilities into `src/cli/`.
- Removed hyphenated alias files `src/frontend/the_scriber_experience/style/tse-colors.py` and `tse-gradients.py` (these simply forwarded to `tse_colors.py` and `tse_gradients.py`).
- Removed `THE_SCRIBER_EXPERIENCE` export alias from `src/__init__.py` and `src/frontend/__init__.py`.
- Removed `boilerplates/python/gold-standard-boilerplate.py` (identical duplicate of `gold-standard.py`).
- Removed `house-rules/python-rules_v1.md` (content duplicate of `python-rules.md`).
- Removed `src/frontend/the_scriber_experience/style/plots/` forwarding bridge directory (no external imports; re-exported from `plots/`).
- Removed the `src/frontend/the_scriber_experience/style/` directory and its modules (`__init__.py`, `semantic_roles.py`, `gradient_presets.py`); the `semantic_roles.py` palettes now live in `src/frontend/colors.py` and `gradient_presets.py` was a redundant re-export of `src/frontend/gradients.py`.

### Fixed
- Defined the previously missing `EIGEN_LABEL_COLORS` (referenced in imports and `__all__` but never defined) and corrected `src/cli/branding.py` to use `COLOR_PALETTE["node-2"]` instead of the non-existent `vivid_cyan` key — both defects had made the `frontend` and `cli` packages fail to import.
- Aligned `tests/unit/test_cli.py` and `tests/unit/test_cli_colors_table.py` with the actual public API (`run_cli_smoke_test`, `EIGENSCRIBE_BLOCK_TEXT`, `node-1`) and ANSI-stripped the `--version` assertions; the full suite passes (46 tests).

## [1.0.0] - 2026-11-17

### Added
- Core repository initialization with `src/frontend/` and `src/cli/` packages.
- 4-layer design token system with 67 primitive colors in `COLOR_PALETTE`.
- Multi-stop TrueColor gradient engine with Golden Ratio ($\phi \approx 1.618$) keyframe scaling.
- Comprehensive ANSI 256-color palette index, terminal swatches, and table formatter.
- Automated testing suite covering CLI commands, colors table, and messaging utilities.
