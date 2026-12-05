# 🔬 Scriber Core — Repo-Specific Agent Overlay

> **Two-layer design:** This file supplements the universal Eigenscribe workspace guidelines (provided in the system prompt). It only contains repo-specific overrides, references, and constraints for `scriber-core`. For all general Python engineering, CSS design system, tooling, and COOP standards, consult the system prompt guidelines.

---

## 📌 Repository Identity

**Distribution:** `scriber-core` (v3.1.2)
**Purpose:** Canonical workspace baseline for Eigenscribe Inc. and Scriber Labs, providing deterministic CLI styling tools, TrueColor gradient engines, design tokens, visualization themes, and the Scriber Experience (TSE) subsystem. Distributed via Git submodules, template cloning, or installable Python packaging.

**Import package:** One installable package under `src/eigenscribe/`, with `frontend` and `cli` subpackages.

**Key Files:**
| File | Purpose |
| :--- | :--- |
| [`README.md`](README.md) | Master onboarding index, CLI usage, color standards, and cross-project distribution guide. |
| [`CHANGELOG.md`](CHANGELOG.md) | Version history following Keep a Changelog 1.0.0. |
| [`TODO.md`](TODO.md) | Current task backlog, deferred work, and implementation roadmap. |
| [`pyproject.toml`](pyproject.toml) | PEP 621 metadata, `hatchling` build backend, `uv` tooling config, dependencies, and CLI entry points. |
| [`docs/colors-and-gradients.md`](docs/colors-and-gradients.md) | Human-readable token and preset catalog synchronized with canonical dictionaries. |
| [`docs/PYPI_UPLOAD.md`](docs/PYPI_UPLOAD.md) | Repository-specific Trusted Publishing and tagged release walkthrough. |
| [`assets/images/`](assets/images/) | Canonical Eigenscribe logo, favicon, and background artwork shared across TSE and Scriber Labs interfaces. |

---

## 📁 Workspace Reference Files

All paths are relative to the project root. Agents must consult these before any code generation.

| Directory | File | Purpose & Contents |
| :--- | :--- | :--- |
| `house-rules` | `house-rules/python-rules.md` | Core rules for Python development: mathematical typography, modern RNG, typing, package hygiene, docstrings, and script flow. |
| `house-rules` | `house-rules/css-rules.md` | The Scriber Experience design system: 4-layer token hierarchy, glassmorphism baseline, ADHD semantic color coding, and golden ratio spacing. |
| `docs` | `docs/workspace-setup-guide.md` | Canonical workspace distribution, packaging, Markdown documentation, testing, and PyPI release guide. |
| `docs/COOP_blog` | `docs/COOP_blog/python-packages-digest.md` | COOP packaging, versioning, testing, documentation, CI, and CLI standard; summarizes the adjacent archival HTML. |
| `docs/COOP_blog` | `docs/COOP_blog/packaging-guide-digest.md` | Package structure, installability, distribution contents, and modern packaging adaptation; summarizes the adjacent archival HTML. |
| `docs/COOP_blog` | `docs/COOP_blog/click-cli-digest.md` | Click entry points, lightweight imports, command construction, and CLI error/testing practices; summarizes the adjacent archival HTML. |
| `docs/COOP_blog` | `docs/COOP_blog/cactus-branching-digest.md` | One-trunk Cactus workflow, changelog discipline, hotfixes, and release versioning; summarizes the adjacent archival HTML. |
| `docs/COOP_blog` | `docs/COOP_blog/json-schema-digest.md` | JSON Schema validation, scientific input documentation, error reporting, completion, and structured data; summarizes the adjacent archival HTML. |
| `src/eigenscribe/frontend` | `src/eigenscribe/frontend/gradients.py` | ANSI TrueColor multi-stop linear RGB gradient engine and color-stop presets. |
| `src/eigenscribe/frontend` | `src/eigenscribe/frontend/colors.py` | Canonical named palette, semantic roles, and deterministic hex/RGB helpers. |
| `boilerplates` | `boilerplates/python/cli_boilerplate.py` | Gold standard reference script template implementing mathematical simulation, explicit type annotations, shape assertions, deterministic RNG, and smoke testing. |
| `src/eigenscribe/frontend` | `src/eigenscribe/frontend/the_scriber_experience/plots/theme.py` | TSE visualization theme utilities for Matplotlib, Pyplot, and Seaborn, including high-contrast curves, palette-based heatmaps, and the currently named cosmic theme styles. |
| `boilerplates` | `boilerplates/css/tse-boilerplate.css` | TSE reference stylesheet implementing the 4-layer taxonomy, Eigenscribe design tokens, wisp-backed page background, glassmorphism components, and responsive layouts. |
| `assets/images` | `assets/images/logo.png`, `assets/images/favicon.png`, and `assets/images/backgrounds/space.png` | Canonical Eigenscribe PNG assets for shared project and user-interface branding. |
| `boilerplates` | `boilerplates/notebooks/visuals-boilerplate.ipynb` | Gold standard reference notebook template for scientific visualization, NetworkX graph topologies, dashboards, and design token / colormap palettes. |
| `.junie/skills` | `.junie/skills/tse-visual-styling/SKILL.md` | Workspace skill for applying The Scriber Experience (TSE) visual system, Eigenscribe tokens, and reusable styling guidance. |

The original COOP HTML files remain unchanged in `docs/COOP_blog/` as archival sources; consult them for full examples and provenance.

---

## 🔧 Repo-Specific Overrides & Constraints

### Package Structure
- One installable package: `src/eigenscribe/`, with `frontend` and `cli` subpackages. Public package initializers maintain explicit `__all__` exports.
- The single runtime version source is `src/eigenscribe/__init__.py`; `frontend.__version__` and `cli.branding.CLI_VERSION` must derive from it.
- CLI entry point: `eigenscribe = "eigenscribe.cli.main:main"` in `pyproject.toml` under `[project.scripts]`.
- CLI launchers: `python -m eigenscribe` and `python -m eigenscribe.cli`.

### Color Palette Constraint
- **Single source of truth:** `COLOR_PALETTE` in `src/eigenscribe/frontend/colors.py` is the canonical mapping of authored token names to colors and the lookup for downstream consumers.
- All theme palettes and colormaps must derive directly from `COLOR_PALETTE` / `GRADIENT_PRESETS`. Do not create new top-level palette containers, alias dicts, or naming-regime shims.
- All color variables must reference valid key names from `COLOR_PALETTE` or be defined as canonical 6-digit hex (`#rrggbb`).
- Never hardcode raw or inconsistent RGB values in downstream modules without a canonical hex reference.
- Use `hex_to_rgb()` from `src/eigenscribe/frontend/colors.py` for deterministic hex-to-RGB conversion for ANSI escapes.

### Gradient Engine
- Multi-stop gradients in `src/eigenscribe/frontend/gradients.py` scale keyframe segments by the Golden Ratio ($\phi \approx 1.618$).
- Presets are defined in `GRADIENT_PRESETS` and should be extended rather than duplicated.

### Test Structure
- Unit tests: `tests/unit/test_*.py` (isolated module tests).
- Functional tests: `tests/func/test_*.py` (CLI end-to-end workflows and integration scenarios).
- Shared fixtures: `tests/conftest.py`.
- Target **70%+ coverage** on `src/eigenscribe/frontend` and `src/eigenscribe/cli`.

### Documentation (When Applicable)
- Sphinx + Read the Docs + Diátaxis documentation (`docs/source/`, `.readthedocs.yaml`) is **not yet set up** for this repository. When documentation infrastructure is added, follow the universal guidelines in the system prompt (Section 4.5).
- `README.md` and `CHANGELOG.md` serve as the primary documentation until Sphinx is configured.

### Sublime Text Theme
- The `sublime-theme/` directory contains a Sublime Text 4 package (theme, color scheme, PreTeXt syntax & snippets). Update its color scheme only when a palette token is intentionally mapped to an editor scope; do not copy every palette addition into it.

### Targeted Color & Gradient Update Matrix
- **Adding or changing a palette token:** edit `COLOR_PALETTE` in `src/eigenscribe/frontend/colors.py`; update the matching entry and count in `docs/colors-and-gradients.md`; add/update validity and reference-doc assertions in `tests/unit/test_frontend_styling.py`.
- **Adding or changing a gradient preset:** edit `GRADIENT_PRESETS` in `src/eigenscribe/frontend/gradients.py`; update its stop sequence in `docs/colors-and-gradients.md`; add/update preset and CLI-list assertions in `tests/unit/test_frontend_styling.py` and `tests/unit/test_cli.py`.
- **Only update additional files when directly affected:** change `sublime-theme/EigenScribe/color-schemes/EigenScribe.sublime-color-scheme` only for an intentional editor-scope mapping. The CLI palette table and gradient preset list are generated from the canonical dictionaries and normally need no manual edits.
- **After the focused edits:** run the targeted tests, then the broader suite when warranted; do not run a repository-wide color/gradient sweep by default.

---

## 🏛️ Standards & Provenance

Software architecture, packaging governance, testing standards, branching discipline, and scientific parameter validation across this workspace are adapted from the CERFACS COOP engineering standards. Local HTML archives reside in `docs/COOP_blog/`.

---

_🔬 Eigenscribe Inc. & Scriber Labs 2025–2026. Part of the Scriber Labs Research Framework._
