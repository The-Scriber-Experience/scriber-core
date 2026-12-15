<p align="center">
  <img src="https://raw.githubusercontent.com/The-Scriber-Experience/scriber-core/main/assets/images/logo.png" alt="Eigenscribe logo" width="180">
</p>

# 🧿 Eigenscribe Inc. Agent Workspace

The canonical workspace baseline for autonomous development across Eigenscribe Inc. (Scriber Labs and The Scriber Experience) projects. It provides shared engineering rules, deterministic CLI styling tools, design tokens, visualization themes, and The Scriber Experience (TSE) guidance. Use it as an installable Python package, Git submodule, or repository template.

[![Publish to PyPI](https://github.com/The-Scriber-Experience/scriber-core/actions/workflows/publish.yml/badge.svg)](https://github.com/The-Scriber-Experience/scriber-core/actions/workflows/publish.yml)
[![PyPI version](https://img.shields.io/pypi/v/scriber-core.svg)](https://pypi.org/project/scriber-core/)
[![Python versions](https://img.shields.io/pypi/pyversions/scriber-core.svg)](https://pypi.org/project/scriber-core/)

## 🖼️ Canonical Eigenscribe Image Assets

The PNG files in [`assets/images/`](https://github.com/The-Scriber-Experience/scriber-core/tree/main/assets/images) are
the canonical Eigenscribe image assets shared across the Scriber Experience and Scriber Labs projects and user
interfaces. Reference these source files when building project sites, dashboards, and application interfaces so the
brand remains consistent rather than creating duplicate logo or icon files.

| Asset | Intended Use |
| :--- | :--- |
| [`logo.png`](https://github.com/The-Scriber-Experience/scriber-core/blob/main/assets/images/logo.png) | Primary Eigenscribe mark, also displayed above in this README. |
| [`favicon.png`](https://github.com/The-Scriber-Experience/scriber-core/blob/main/assets/images/favicon.png) | Compact brand mark for browser tabs and application chrome. |
| [`backgrounds/space.png`](https://github.com/The-Scriber-Experience/scriber-core/blob/main/assets/images/backgrounds/space.png) | Cosmic background artwork for the TSE and Scriber Labs interface surfaces. |

The shared background collection also includes [`backgrounds/wisp.jpg`](https://github.com/The-Scriber-Experience/scriber-core/blob/main/assets/images/backgrounds/wisp.jpg), referenced by the TSE CSS boilerplate.

## 🧭 System Onboarding Directory

```text
├── docs/
│   ├── colors-and-gradients.md          # Canonical palette tokens and gradient presets
│   ├── PYPI_UPLOAD.md                   # Trusted Publishing and tagged release guide
│   ├── workspace-setup-guide.md         # Multi-project distribution, packaging, and PyPI consumer setup
│   └── COOP_blog/                      # Reference archive of CERFACS COOP software standards
├── assets/
│   └── images/                         # Canonical Eigenscribe logo, icons, and UI backgrounds
├── house-rules/
│   ├── python-rules.md               # Mathematical typography, packaging hygiene & consistency rules
│   └── css-rules.md                  # Glassmorphic visual layout layering standards
├── boilerplates/
│   ├── README-boilerplate.md            # Adaptable project-specific README starter
│   ├── css/
│   │   └── tse-boilerplate.css         # Eigenscribe signature high-contrast layout blueprint
│   ├── mermaid/
│   │   └── boilerplate_diagram.mmd     # Dark-mode Mermaid diagram architecture template
│   ├── notebooks/
│   │   └── visuals-boilerplate.ipynb   # Visualizations, NetworkX topologies & color palettes template
│   └── python/
│       ├── cli_boilerplate.py           # TrueColor palette and gradient reference module
│       ├── gold-standard-boilerplate.py # Gold standard scientific computing template
│       └── visualization_boilerplate.py # Matplotlib, Seaborn & Plotly theme bootstrap template
├── src/
│   └── eigenscribe/                  # 📦 Single top-level package (frontend + cli subpackages)
│       ├── __init__.py               # Exports __version__; re-exports frontend & cli subpackages
│       ├── __main__.py                # Primary package launcher (`python -m eigenscribe`)
│       ├── cli/                      # 💻 Primary Scriber Core CLI suite & TrueColor tools
│       │   ├── __init__.py           # CLI package exports & public API
│       │   ├── __main__.py           # Package execution entry point (`python -m eigenscribe.cli`)
│       │   ├── branding.py           # CLI branding and banner rendering
│       │   ├── colors_table.py       # COLOR_PALETTE table renderer with TrueColor swatches
│       │   ├── command_catalog.py    # Structured command catalog
│       │   ├── main.py               # Command router and Click command definitions
│       │   ├── messaging.py          # Semantic status alerts and CLI messages
│       │   ├── smoke_tests.py        # Built-in CLI smoke tests
│       │   └── vt_mode.py            # Windows Virtual Terminal mode support
│       └── frontend/                 # 🎨 Frontend, design tokens & styling subsystem
│           ├── __init__.py
│           ├── colors.py             # Canonical COLOR_PALETTE tokens, RGB, and hex_to_rgb
│           ├── gradients.py          # Golden ratio TrueColor multi-stop gradient engine (GRADIENT_PRESETS)
│           └── the_scriber_experience/   # 🔱 The Scriber Experience (TSE) styling subsystems
│               ├── __init__.py
│               ├── plots/            # Scientific plotting themes & colormaps
│               │   ├── __init__.py
│               │   └── theme.py      # Theme engine for Matplotlib, Pyplot, Seaborn, Plotly
│               └── mermaid/          # Dark-mode Mermaid.js diagram theme engine & preview
│                   ├── __init__.py
│                   └── theme.py      # Class definitions, directives & HTML preview renderer
├── sublime-theme/
│   ├── EigenScribe/                  # Sublime Text 4 package (theme, color scheme, PreTeXt syntax & snippets)
│   ├── install.sh                    # Bash installer (macOS / Linux, copy or symlink mode)
│   ├── install.ps1                   # PowerShell installer (Windows)
│   └── README.md                     # Package documentation, installation, and configuration guide
├── .junie/
│   ├── AGENTS.md                     # Canonical agent guidelines & workspace directives
│   └── skills/
│       └── tse-visual-styling/       # Workspace skill for The Scriber Experience (TSE) visual system
├── pyproject.toml                    # PyPI packaging & uv dependency configuration (v3.1.2)
└── README.md                         # Master onboarding index (This file)
```

## 🛠️ Infrastructure & Tooling Lock-ins

- **Package & Environment Manager**: `uv` (Deterministic synchronization via `uv sync`).
- **Supported Python**: 3.10 or newer (`requires-python = ">=3.10"`; CI tests 3.10–3.12).
- **Primary IDE Workspace**: JetBrains PyCharm Professional / IntelliJ IDEA.

## 💻 Eigenscribe CLI Suite (`eigenscribe`)

`scriber-core` provides a unified, color-coded CLI suite in `src/eigenscribe/cli/` featuring signature TrueColor
gradient banners, golden ratio-proportioned gradient text, palette tables, and structured command catalogs. The
canonical palette includes the `aurora_green`, `green_pond`, and `sleeping_beauty` tokens with an `aurora` gradient
preset. The `eigenscribe` console command is the primary interface; the package can also be run with
`python -m eigenscribe` or `python -m eigenscribe.cli`:

```bash
# Sync dependencies and development tools
uv sync --extra dev

# Run default CLI entry point (PRIMARY_GRADIENT logo/title, SECONDARY_GRADIENT description, and catalog)
uv run eigenscribe

# Display the high-contrast ADHD-optimized command catalog
uv run eigenscribe commands

# Render the signature TrueColor block text banner (or custom text)
uv run eigenscribe banner "SCRIBER-CORE"

# Inspect the canonical COLOR_PALETTE with TrueColor swatches, hex, RGB, and ANSI escapes
uv run eigenscribe colors-table
uv run eigenscribe colors-table --block-width 6 --sort hue

# Render TrueColor multi-stop gradients with Golden Ratio keyframe scaling
uv run eigenscribe gradient "Deterministic Autonomous Agent Baseline" --preset eigenscribe
uv run eigenscribe gradient "Northern Lights" --preset aurora

# Display architecture telemetry, active token counts, and gradient presets
uv run eigenscribe info

# Run built-in self-diagnostics and CLI smoke tests
uv run eigenscribe smoke-test
```

CLI colors are emitted as ANSI 24-bit TrueColor RGB escape sequences. Use a modern terminal with ANSI/TrueColor support. On Windows, the
CLI enables virtual-terminal processing when it can access a console handle. Click 8.5 or newer is required to avoid
older Windows ANSI conversion corrupting RGB color sequences. In Git Bash/UCRT64, sync and activate this checkout before
using the bare `eigenscribe` command shown in the terminal:

Some Windows terminals still use legacy code pages that cannot encode the CLI's Unicode symbols. If output raises an
encoding error, set `PYTHONIOENCODING=utf-8` in that terminal; in PowerShell, use `$env:PYTHONIOENCODING = "utf-8"`,
and in Command Prompt use `set PYTHONIOENCODING=utf-8`. MSYS/UCRT64 uses UTF-8 for pipe output unless this variable is
explicitly set.

```bash
uv sync --extra dev
source .venv/Scripts/activate
eigenscribe
```

Alternatively, run `uv run eigenscribe` without activating the environment. If you installed an editable copy into a separate environment, activate
that same environment and run `uv pip install --editable .`; an `eigenscribe` executable elsewhere on `PATH` may still
use its older Click installation. The CLI warns when it detects Click older than 8.5 in an MSYS terminal. Redirected
output to ordinary files is left unchanged by Windows console setup. In PyCharm, enable terminal emulation for the Run
output console; other terminal emulators or IDE consoles that do not support TrueColor may show limited or no color.

### Installation extras

The base install provides the CLI, color palette, gradients, and Mermaid helpers using Click and pyfiglet. Choose an
extra based on the features you need:

| Install | `pip` | `uv` | Includes |
| --- | --- | --- | --- |
| Base | `pip install scriber-core` | `uv add scriber-core` | CLI, palette, gradients, and Mermaid helpers |
| Visualization | `pip install "scriber-core[viz]"` | `uv add "scriber-core[viz]"` | Base package plus NumPy, SciPy, Matplotlib, Seaborn, and NetworkX |
| Full / notebooks | `pip install "scriber-core[full]"` | `uv add "scriber-core[full]"` | Visualization dependencies plus `ipykernel` |

In a checkout of this repository, use `uv sync --extra dev` for development or `uv sync --extra viz` to work on
visualization features. Plot-specific commands such as `eigenscribe theme --format rcparams` require the `viz` extra and explain how to install it when it is missing.

### 🎯 Cognitive Load & ADHD Semantic Color Coding

The command directory and CLI outputs implement an ergonomic visual hierarchy to eliminate reading fatigue and
accelerate command scanning:
- **`PRIMARY_GRADIENT`**: The `eigenscribe` preset for section headers and diagnostic headings, interpolated with Golden
Ratio decay ($\phi \approx 1.618$).
- **`SECONDARY_GRADIENT`**: The branded header uses `purple_gradient` for its description; `colors-table` uses `tse-gradient-1` for its subtitle.
- **Palette tokens**: CLI names, syntax, descriptions, borders, and status badges reference `COLOR_PALETTE` keys such as
`node-2`, `pale_lilac`, `ice_blue`, and `success_emerald`.

---

## 🎨 Repo-Wide Hex Color Standard  & Design Token Architecture

To ensure strict visual fidelity across CLI TrueColor output, Matplotlib/Seaborn plotting themes, dark-mode Mermaid
diagrams, and CSS tokens, `scriber-core` enforces a mandatory repo-wide color standard:

1. **Single Source of Truth (`COLOR_PALETTE`)**:
   - `COLOR_PALETTE` in `src/eigenscribe/frontend/colors.py` owns all authored hex tokens. Gradients, CLI styling, and
plotting themes reference these canonical values instead of defining parallel hex dictionaries.
2. **Repo-Wide Hex Constraint**:
   - **Color variables reference valid `COLOR_PALETTE` token keys; direct hex values are reserved for canonical palette and
caller-supplied custom colors.**
   - Convert palette colors with `hex_to_rgb()` rather than repeating RGB constants in downstream modules.
3. **Deterministic RGB Normalization**:
   - The `hex_to_rgb(hex_code)` utility in `src/eigenscribe/frontend/colors.py` provides deterministic conversion from hex
     strings to `(R, G, B)` integer tuples for ANSI escape sequence generation (`\033[38;2;R;G;Bm`).
4. **Golden Ratio Multi-Stop Gradient Interpolation**:
   - Multi-stop gradients computed via `multi_gradient()` scale keyframe segment lengths according to the Golden Ratio
     ($\phi \approx 1.618$, $w_k = (1/\phi)^k$).
   - Segments taper smoothly from dominant blues and cyans on the left to violets, purples, and magentas on the right.
   - Pass `golden_ratio_direction="increasing"` to `multi_gradient()` to grow segment lengths from left to right; the
     default is `"decreasing"`.

---

## 🔱 Additional Eigenscribe CLI Commands (`eigenscribe`)

The `eigenscribe` console script also provides design-token inspection and diagnostics:

```bash
uv run eigenscribe doctor
uv run eigenscribe theme --format css
uv run eigenscribe mermaid --sample
```

## 📦 Cross-Project Distribution & Package Setup

`scriber-core` serves as the single source of truth across all **Eigenscribe Inc.** projects. There are three ways to
integrate this workspace into a repository; projects that only need the published Python distribution can use the separate PyPI consumer workflow linked below.

1. **Git Submodule (Existing Projects)**:
   - Link this workspace into target repositories:
   ```bash
   git submodule add <SCRIBER_CORE_REPO_URL> .scriber-core
   ```
   - Connect guidelines via `.junie/AGENTS.md` bridging to `.scriber-core/house-rules/...`.
   - Update anytime with: `git submodule update --remote --merge`.

2. **Template Repository (Green-field Projects)**:
   - Enable template mode in repository settings and click **"Use this template"**.
   - Cloned projects inherit the canonical directory structure (`house-rules/`, `boilerplates`, `.junie/AGENTS.md`).
   - Adapt the [README boilerplate](https://github.com/The-Scriber-Experience/scriber-core/blob/main/boilerplates/README-boilerplate.md) to the project's actual users, workflow, and verified commands; do not copy this package README wholesale.

3. **Installable Python Package Configuration (`src/` Layout)**:
   - To configure consumer projects as installable Python libraries using `uv`:
     - Adopt standard layout: `src/<package_name>/__init__.py` and `src/<package_name>/core.py`.
     - Configure `pyproject.toml` with `[build-system]` (`hatchling`) and `[tool.uv]` (`package = true`).
     - Install and sync in editable mode with `uv sync` or `uv pip install -e .`.

### 🚀 Automated PyPI Release & Configuration

Releases are published automatically by the [`.github/workflows/publish.yml`](https://github.com/The-Scriber-Experience/scriber-core/blob/main/.github/workflows/publish.yml) GitHub Actions workflow. It tests Python 3.10–3.12, builds with `uv build`, and uploads to PyPI via **Trusted Publishing (OIDC, with no stored tokens)** whenever a `vX.Y.Z` SemVer tag is pushed. Manual `workflow_dispatch` runs can target TestPyPI. See [Section 11 of the workspace setup guide](https://github.com/The-Scriber-Experience/scriber-core/blob/main/docs/workspace-setup-guide.md#11-distribution-pypi-publishing-protocol) for the release protocol and one-time PyPI Trusted Publisher setup. Existing Python projects that want to install the published package should follow the [PyPI consumer workflow](https://github.com/The-Scriber-Experience/scriber-core/blob/main/docs/workspace-setup-guide.md#workflow-4-pypi-consumer-setup), which includes a copyable consumer `.junie/AGENTS.md` example.

Once published, bootstrap any other project with the CLI and styling tokens:

```bash
# Add as a dependency (uv) or install directly (pip)
uv add scriber-core          # or: pip install scriber-core

# Use the bundled CLI...
eigenscribe --help

# ... and import the canonical design tokens from your own code
python -c "from eigenscribe.frontend import COLOR_PALETTE, GRADIENT_PRESETS; print(len(COLOR_PALETTE))"
```

### Migrating to 3.0+

The 3.0 release changed the Python import namespace and removed legacy palette, gradient, and theme aliases. The
installed distribution remains `scriber-core`, while imports use `eigenscribe` and the CLI command remains
`eigenscribe`:

```python
# Before
from scriber_core.frontend import COLOR_PALETTE

# After
from eigenscribe.frontend import COLOR_PALETTE
```

Rename `COLOR_PERNARY`, `COLOR_PERNARY_LIGHT`, and `COLOR_PERNARY_DARK` to their `COLOR_QUINARY` counterparts, and
update the matching `THEME_TOKENS` keys from `pernary` to `quinary`. Replace removed color and gradient aliases with
lookups in the canonical `COLOR_PALETTE` and `GRADIENT_PRESETS` dictionaries. The plotting name `HEATMAP_RAMP_GREEN` was
renamed to `HEATMAP_GREEN_GRADIENT`; consult the [3.0.0 changelog](https://github.com/The-Scriber-Experience/scriber-core/blob/main/CHANGELOG.md)
for the complete list of API removals and renames.

For detailed, step-by-step walkthroughs, see the [workspace setup guide](https://github.com/The-Scriber-Experience/scriber-core/blob/main/docs/workspace-setup-guide.md).

## 🏘️ Agent Execution House Rules & End-of-Run Consistency

Before executing any generation loop, training pass, or asset construction, agents must ingest and strictly conform to
the sub-system specifications:

1. **[Python Rules](https://github.com/The-Scriber-Experience/scriber-core/blob/main/house-rules/python-rules.md)**:
Forces explicit LaTeX/text derivations, checks array dimensionality boundaries to eliminate silent broadcasting traps,
binds modern `np.random.default_rng()` constraints and mandates explicit `__all__` exports.
2. **[CSS Rules](https://github.com/The-Scriber-Experience/scriber-core/blob/main/house-rules/css-rules.md)**: Dictates
strict, predictable flex/grid container scaffolds using the Eigenscribe high-contrast token spectrum.
3. **End-of-Run File Consistency & Hygiene**:
   - For palette or gradient changes, follow the targeted maintenance matrix in [`.junie/AGENTS.md`](https://github.com/The-Scriber-Experience/scriber-core/blob/main/.junie/AGENTS.md)
   and update direct consumers only; dynamic CLI views derive from the canonical dictionaries.
   - For other changes, verify the affected configuration, documentation, public exports, and tests rather than sweeping
   unrelated files.
   - No orphan, out-of-sync, or undocumented artifacts may remain at the end of a run.

For each repository, establish:

- What the project actually does.
- What has been implemented and tested.
- What the figures and results genuinely demonstrate.
- What remains speculative or unfinished.
- Where the relevant mathematical reasoning lives.

## 🔖 Standards & References

Packaging, versioning, branching, CLI architecture, and scientific parameter validation standards are synthesized from
modern PEP 517/518/621 declarative tooling (`uv`, `hatchling`) and the CERFACS COOP software engineering standards:

- **COOP Gold Standards**: Dauptain, Antoine. *"Python packages: the COOP gold standard"*, The COOP Blog, CERFACS
(Feb 21, 2022). [Web](https://cerfacs.fr/coop/coop-standard-on-python-pkges) | [Local archive files](https://github.com/The-Scriber-Experience/scriber-core/tree/main/docs/COOP_blog)
- **COOP Packaging Guides**: *"Packaging guide"*, The COOP Blog, CERFACS. [Web](https://cerfacs.fr/coop/packaging-guide) | [Local archive files](https://github.com/The-Scriber-Experience/scriber-core/tree/main/docs/COOP_blog)
- **COOP Click CLI Architecture**: *"The COOP Click Command line interfaces"*, The COOP Blog, CERFACS. [Web](https://cerfacs.fr/coop/the-coop-click-command-line-interfaces) | [Local archive files](https://github.com/The-Scriber-Experience/scriber-core/tree/main/docs/COOP_blog)
- **JSON Schema for Scientific Applications**: *"Using the json-SCHEMA standard for scientific applications"*, The COOP
Blog, CERFACS. [Web](https://cerfacs.fr/coop/using-the-json-schema-standard-for-scientific-applications) | [Local archive files](https://github.com/The-Scriber-Experience/scriber-core/tree/main/docs/COOP_blog)

For exhaustive architecture specifications and step-by-step guides, consult the [workspace setup guide](https://github.com/The-Scriber-Experience/scriber-core/blob/main/docs/workspace-setup-guide.md).

---

<p style="display: flex; align-items: center; gap: 8px">
  <img src="https://raw.githubusercontent.com/The-Scriber-Experience/scriber-core/main/assets/images/logo.png" alt="Eigenscribe logo" width="25">
  <em>Eigenscribe Inc. 2025-2026. Owner of the Scriber Labs Research Framework and The Scriber Experience.</em>
</p>
