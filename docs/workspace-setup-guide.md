# 🔰 Workspace Distribution, Packaging & Cross-Project Integration Guide

This guide defines how to establish `scriber-core` as the canonical source of truth across all **Eigenscribe Inc.** (**The Scriber Experience** and **Scriber Labs**) repositories. It integrates the **Centralized Submodule / Template Repository Architecture** with the **COOP Gold Standard for Python Packages**, adapted for modern PEP 517/518/621 declarative packaging and deterministic `uv` environment tooling.

---

## 🏛️ Architecture Overview

To eliminate drift across independent projects, all agents, engineers, and repositories link directly back to `scriber-core`:

```text
scriber-core (Canonical Single Source of Truth)
├── house-rules/
│   ├── python-rules.md                 # Mathematical typography, typing, RNG, script flow
│   └── css-rules.md                    # The Scriber Experience 4-layer design tokens & glassmorphism
├── boilerplates/
│   ├── README-boilerplate.md             # Adaptable project-specific README starter
│   ├── css/                            # Reference stylesheets (tse-boilerplate.css)
│   ├── notebooks/                      # Reference visualization notebooks (visuals-boilerplate.ipynb)
│   └── python/                         # Gold standard script & visualization templates
└── docs/
    └── workspace-setup-guide.md        # Comprehensive workspace, packaging & integration guide

       │
       ├──► [Workflow 1: Git Submodule]       ──► Existing Projects (.scriber-core/)
       │
       ├──► [Workflow 2: Template Repo]       ──► Green-field Repositories
       │
       ├──► [Workflow 3: Installable Package] ──► Python Libraries (src/ layout + uv)
       │
       └──► [Workflow 4: PyPI Consumer]       ──► Python Projects Using the Installed Distribution
```

---

## 📁 1. Canonical Repository Structure & Layout Standards

All Python repositories across Eigenscribe Inc. must adhere to the standardized `src/` layout for import parity, test isolation, and deterministic packaging:

> The tree below is a reusable template for consumer repositories, not a claim that every listed service or file is configured in `scriber-core`.

```text
my-package/
├── LICENSE                             # Mandatory license (MIT)
├── README.md                           # Mandatory onboarding, architecture, usage & badges
├── CHANGELOG.md                        # Mandatory version history (Keep a Changelog standard)
├── pyproject.toml                      # Single source of truth for build, dependencies & tools
├── .gitignore                          # Strict exclusion of build, cache & data artifacts
├── .readthedocs.yaml                   # Read the Docs v2 build configuration
├── Makefile                            # Standard automation targets (docs, test, lint, wheel, publish)
├── Dockerfile                          # Optional containerization for portability / C extensions
├── .scriber-core/                      # Linked canonical rules & templates (Submodule)
├── .junie/
│   └── AGENTS.md                       # Agent workspace guidelines & reference bridge
├── docs/                               # Diátaxis-structured Sphinx documentation
│   ├── source/
│   │   ├── conf.py                     # Sphinx configuration
│   │   ├── index.rst                   # Master table of contents
│   │   ├── readme_link.md              # MyST single-source include of root README.md
│   │   ├── changelog_link.md           # MyST single-source include of root CHANGELOG.md
│   │   ├── api/                        # API reference documentation
│   │   ├── tutorials/                  # Learning-oriented step-by-step guides (*.rst, *.md, *.ipynb)
│   │   ├── howto/                      # Task-oriented problem-solving guides (*.rst, *.md, *.ipynb)
│   │   └── explanations/               # Understanding-oriented conceptual derivations (*.rst, *.md)
│   ├── Makefile                        # Sphinx build automation
│   ├── make.bat                        # Windows Sphinx build script
│   └── _build/                         # Generated HTML output (NEVER committed to git)
├── src/
│   └── my_package/                     # Isolated source root (Import Parity)
│       ├── __init__.py                 # Contains __version__ and explicit __all__ exports
│       ├── cli.py                      # Click fast-start CLI entry point
│       └── core.py                     # Core logic / mathematical implementations
└── tests/
    ├── conftest.py                     # Shared pytest fixtures & deterministic seeds
    ├── unit/
    │   └── test_*.py                   # Fast, isolated unit tests
    └── func/
        └── test_*.py                   # End-to-end and functional integration tests
```

---

### 🚫 No Duplicate File Names (Case-Insensitive & Normalized)

**Mandatory Rule:** Never create two files or directories whose names collide when normalized. Two names are considered duplicates if they match after applying **both** of the following normalization:
1. **Case folding**: Convert to lowercase (e.g., `Colors.py` and `colors.py` are duplicates).
2. **Separator normalization**: Replace hyphens (`-`) with underscores (`_`) (e.g., `tse-colors.py` and `tse_colors.py` are duplicates).

**Standard name exceptions:** The following filenames may recur in distinct directories because they are structural conventions:
- `__init__.py` - one per package directory is expected and required.
- `main.py` - one per directory/module level is expected as an entry point.

These standard filenames are distinct from each other; occurrences in separate package directories are expected.

**Examples of prohibited duplicates:**
- `Color.py` and `color.py` - case-only difference.
- `tse-colors.py` and `tse_colors.py` - hyphen and underscore normalize to the same name.
- `python-rules.md` and `python_rules.md` - separator-normalized filename collision.
- `src/eigenscribe/cli/colors.py` and `src/eigenscribe/frontend/colors.py` - repeated basename, which this repository-wide naming rule disallows.

**How to avoid:**
- Before creating any new file or directory, scan the entire repository tree for existing names that would match after normalization.
- If a similar name already exists, choose a distinctly different name that describes the unique purpose (e.g., `semantic_roles.py` instead of `tse_colors.py` when `colors.py` already exists).
- If two files serve the same purpose, consolidate them into a single canonical file and update all imports.
- Forwarding modules that merely re-export from another module are structural duplicates and should be eliminated unless they provide additional transformation logic.

---

## 🔢 2. Versioning, Branching & Changelog Governance

### 1️⃣ Semantic Versioning (SemVer 2.0.0)
All packages adhere strictly to Semantic Versioning (`MAJOR.MINOR.PATCH`, e.g., `1.3.2`):
- **MAJOR**: Incompatible API modifications or breaking mathematical schema changes.
- **MINOR**: Backward-compatible functionality additions or new public API methods.
- **PATCH**: Backward-compatible bug fixes, numerical stability enhancements, or documentation updates.

### 2️⃣ The COOP Cactus Branching Model
Research software and scientific packages under active development adhere to the **COOP Cactus Branching Model** (CERFACS standard). Cactus standardizes a high-velocity, single-trunk workflow designed for continuous integration, eliminating the stale divergence and merge overhead of traditional multi-branch models like GitFlow.

```text
                    ┌── feature/solver-optimization ──┐ (PR merge)
                    │                                 ▼
───●────────●───────●────────●────────────────────────●────────●───────► main (trunk)
   │                         │                                 │
   │ (Release tag v1.0.0)    └──► release/v1.1.0 ──────────────┤ (Release tag v1.1.0)
   │                               │ (Version bump & fixes)    │
   │                               ▼                           │
   │                               ● ──────────────────────────┘
   │
   └──► hotfix/v1.0.1 ─────────────┐ (Tag v1.0.1 & backport to main)
             │                     ▼
             └─────────────────────● ──────────────────────────► (Merged to main)
```

#### Core Cactus Principles:
1. **Single Trunk Development (`main`)**:
   - The `main` branch is the continuous integration backbone. All new development originates from and merges back into `main`.
2. **Short-Lived Topic / Feature Branches**:
   - Feature additions (`feature/<name>`), bug fixes (`fix/<name>`), and maintenance (`chore/<name>`) occur in short-lived branches.
   - Merges into `main` require passing automated CI pipelines (testing, linting, docs) and human review.
3. **Release Branch Lifecycle (`release/vX.Y.Z` or `release/X.Y`)**:
   - When preparing a release, branch `release/vX.Y.Z` directly from `main`.
   - On the release branch, execute strictly release-specific stabilization: version bumps in `pyproject.toml` and `__init__.py`, `CHANGELOG.md` finalization, and minor documentation touch-ups.
   - Once validated, tag the release commit with an annotated git tag (`vX.Y.Z`) and publish distribution wheels.
   - Merge the release branch back into `main` to ensure any stabilization commits propagate to trunk.
4. **Hotfix Workflow**:
   - If a critical defect is identified in an existing release such as `v1.0.0`, create a branch such as `hotfix/v1.0.1` from that release tag.
   - Apply the minimal fix, update `CHANGELOG.md`, increment the patch component to `1.0.1`, tag the new release `v1.0.1`, and merge the hotfix branch back into `main`.
5. **Architectural Advantages over GitFlow**:
   - Eliminates the long-lived, divergent `develop` branch that frequently causes merge conflicts.
   - Retains simple branch graphs and transparent provenance for continuous integration and research software reproducibility.

### 3️⃣ In-Code Version Export
The package version must always be accessible in Python runtime via `package_name.__version__`:
```python
from typing import Final

__version__: Final[str] = "1.0.0"
__all__: Final[list[str]] = ["__version__"]
```

### 4️⃣ Keep a Changelog Standard
Maintaining `CHANGELOG.md` is mandatory for all repositories following [Keep a Changelog 1.0.0](https://keepachangelog.com/en/1.0.0/):
- Group changes under: `Added`, `Changed`, `Deprecated`, `Removed`, `Fixed`, `Security`.
- Track unreleased modifications under `## [Unreleased]`.
- Provide explicit dated release sections (e.g., `## [1.0.0] - 2026-11-17`).

### 5️⃣ Release Tagging
Every version bump must be committed and accompanied by an exact annotated git tag:
```bash
git tag -a v1.0.0 -m "Release version 1.0.0"
git push origin main --tags
```

---

## 📦 3. Declarative Packaging & Modern `uv` Toolchain 

Eigenscribe repositories use modern PEP 517/518/621 declarative packaging via `pyproject.toml` with `hatchling` and the ultra-fast `uv` workspace toolchain. Standalone `requirements.txt` files are strictly eliminated; all dependencies reside in `pyproject.toml`.

### 1️⃣ Canonical `pyproject.toml` Specification
```toml
[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[project]
name = "my-package"
version = "1.0.0"
description = "Deterministic scientific module adhering to Scriber Labs standards."
readme = "README.md"
license = { text = "MIT" }
authors = [
    { name = "Scriber Labs & Eigenscribe Inc." }
]
requires-python = ">=3.10"
keywords = [
    "visualization",
    "cli",
    "scientific-computing",
]
classifiers = [
    "Programming Language :: Python :: 3",
    "Programming Language :: Python :: 3.10",
    "Programming Language :: Python :: 3.11",
    "Programming Language :: Python :: 3.12",
    "License :: OSI Approved :: MIT License",
    "Operating System :: OS Independent",
    "Topic :: Software Development :: Libraries :: Python Modules",
    "Topic :: Scientific/Engineering :: Visualization",
]
dependencies = [
    "numpy>=2.0.0",
    "scipy>=1.11.0",
    "matplotlib>=3.8.0",
    "click>=8.0.0",
]

# Template example only: replace or omit this URL unless the consumer project has active Read the Docs hosting.
[project.urls]
Homepage = "https://github.com/eigenscribe/my-package"
Documentation = "https://my-package.readthedocs.io/en/latest/"
"Bug Tracker" = "https://github.com/eigenscribe/my-package/issues"

[project.scripts]
my-cli = "my_package.cli:main"

[project.optional-dependencies]
dev = [
    "pytest>=8.0.0",
    "pytest-cov>=4.0.0",
    "ruff>=0.4.0",
]
docs = [
    "sphinx>=7.0.0",
    "sphinx-rtd-theme>=2.0.0",
    "myst-parser>=2.0.0",
]

[tool.pytest.ini_options]
testpaths = ["tests"]
pythonpath = ["src"]

[tool.uv]
managed = true
package = true

[tool.hatch.build.targets.wheel]
packages = ["src/my_package"]

[tool.uv.pip]
universal = true
```

### 2️⃣ Package Management & Sync Commands
- **Synchronize deterministic virtual environment**:
  ```bash
  uv sync --all-extras
  ```
- **Install in editable development mode**:
  ```bash
  uv pip install -e .[dev,docs]
  ```
- **Build distribution wheels and source archives**:
  ```bash
  uv build
  ```

---

## 🤖 4. AI-Generated Content Disclosure Standard

Any AI-generated markdown documentation files created by autonomous agents must follow these disclosure and placement standards:

1. **Placement in `docs/` Directory**:
   - All AI-generated markdown files (research notebooks, learning guides, CLI usage docs, architectural analysis, etc.) must be stored in a dedicated subdirectory under `docs/`, such as `docs/ai-generated-research-notebooks/`.
2. **Mandatory AI Disclosure Notice**:
   - Every AI-generated markdown file must begin with a prominent disclosure notice at the top of the file, immediately following the title. Use the standard format:
     ```markdown
     > ⚠️ **AI-GENERATED CONTENT NOTICE:** This [document type] was drafted with the assistance of AI ([agent name]). It is intended as a [purpose: educational resource, theoretical overview, research exploration, etc.].
     ```
   - The notice should clearly state the AI's role and the intended purpose of the document.
3. **README Cross-Reference**:
   - If a project contains AI-generated documentation, the root `README.md` or relevant navigation docs should include a cross-reference pointing users to the AI-generated content directory:
     ```markdown
     - 📂 AI-Generated Demos: For interactive research and new mesoscale models, please visit: 👉 `docs/ai-generated-research-notebooks/`
     - We store all evolving proof-of-concepts there to maintain a clean production CLI while allowing rapid research iteration.
     ```
4. **Content Quality & Review**:
   - AI-generated content should be reviewed for accuracy, mathematical rigor, and consistency with project standards before being committed.
   - Mathematical derivations, code examples, and theoretical claims must be verified against source code and established references.

---

## 🧪 5. Testing & Coverage Strategy ("In Medio Stat Virtus")

1. **Framework & Layout**:
   - Use `pytest` for all test execution.
   - Separate test files into `tests/unit/test_*.py` for isolated unit tests and `tests/func/test_*.py` for end-to-end integration workflows.
   - Centralize shared fixtures and deterministic RNG seeds in `tests/conftest.py`.
2. **"In Medio Stat Virtus" Coverage Philosophy**:
   - Target **70%+ test coverage** for all core logic and mathematical simulation modules.
   - Avoid rushing toward brittle 100% coverage with redundant, heavy functional tests that increase refactoring overhead.
   - Establish a solid foundational layer of unit tests before writing high-level functional tests.
3. **Execution with Coverage**:
   ```bash
   pytest --cov=my_package tests/
   ```

---

## 🔍 6. Linting, Formatting & Code Quality

1. **PEP 8 Compliance & Modern Linters**:
   - Enforce strict PEP 8 compliance using `ruff` (or `pylint` with scores $\ge 9.0/10$).
   - Code formatting is automated using standard 4-space indentation and 100-character line lengths.
2. **Pragmatic Linting Discipline ("In Medio Stat Virtus")**:
   - Maintain API ergonomics and conceptual story flow; never distort public signatures (e.g., creating unwieldy argument wrappers solely to stay below an arbitrary 5-argument linter threshold).
3. **Root Cause Resolution:**
   - Always resolve issues in the source code rather than masking problems by disabling rules in `.pylintrc` or `ruff.toml`.


---

## 📚 7. Documentation Architecture (Sphinx + Read the Docs + Diátaxis)

> Optional setup guidance for repositories that have chosen Sphinx/Read the Docs; this repository's docs overlay states that this infrastructure is not configured here.

1. **The Diátaxis Documentation Framework**:
   Organize `docs/source/` into four distinct cognitive quadrants:
   - **`tutorials/`**: Learning-oriented step-by-step onboarding walkthroughs.
   - **`howto/`**: Task-oriented recipes solving concrete operational problems.
   - **`explanations/`**: Understanding-oriented theoretical background, physics derivations, and architectural notes.
   - **`api/`**: Reference-oriented technical descriptions of classes, functions, and interfaces.
2. **Single-Sourced Content Reuse**:
   - Use `myst_parser` to include root files (`README.md`, `CHANGELOG.md`) in Sphinx docs via `readme_link.md` and `changelog_link.md` without duplicating files.
3. **External Link & Asset Hygiene**:
   - Do not use private intranet links or local image paths that will be inaccessible in the published documentation. Relative links are acceptable when they resolve correctly in each target renderer (PyPI, Read the Docs, or GitHub).
4. **Git Housekeeping for Docs**:
   - `docs/_build/` and auto-generated API directories (`docs/source/api/_generated/`) must be listed in `.gitignore` and **never committed**.
5. **Read the Docs Configuration (`.readthedocs.yaml`)**:
   The following file is an illustrative configuration for a separately configured documentation project, not a live `scriber-core` endpoint.
   ```yaml
   version: 2

   build:
     os: ubuntu-22.04
     tools:
       python: "3.11"
     apt_packages:
       - pandoc

   sphinx:
     configuration: docs/source/conf.py

   python:
     install:
       - method: pip
         path: .
         extra_requirements:
           - docs
   ```

---

## 💻 8. Command Line Interface (CLI) & Color-Coded Architecture

All repositories and packages in Eigenscribe Inc. projects provide ergonomic, self-discovering command line interfaces adhering to the **COOP Click Standard** enhanced with the **Eigenscribe TrueColor Cognitive Load Design System**:

### 1️⃣ The COOP Click Architecture ("Thin Wrapper" Philosophy)
1. **Thin Wrapper Principle**:
   - Command line callbacks must act strictly as thin entry-point wrappers. All mathematical operations, file I/O pipelines, and domain logic must live in core library modules (e.g., `core.py`, `solver.py`), never inside CLI command functions.
   - This ensures full testability, clean library imports, and API reusability in external scripts and Jupyter notebooks without spawning subprocesses.
2. **Command Grouping & Routing**:
   - Use `@click.group()` as the root coordinator, branching subcommands with `@cli.command()`.
   - Organize parameters using typed `@click.option()` and positional `@click.argument()` declarations with explicit help strings.
3. **Context Passing**
   - Share global runtime configuration (e.g., verbosity levels, deterministic RNG seeds, custom config file paths) across subcommands using `@click.pass_context` and `ctx.obj`.
4. **Self-Discovery & Universal `--help`**:
   - Executing the root command (e.g., `my-cli`, `python -m my_package.cli`, or `my-cli --help`) must immediately output the full catalog of available subcommands, arguments, defaults, and documentation.
5. **Testing with Click `CliRunner`**:
   - Every CLI command must be backed by automated unit and functional tests in `tests/unit/test_cli.py` or `tests/func/test_cli.py` using Click's isolated runner:
     ```python
     from click.testing import CliRunner
     from my_package.cli import main
     
     def test_cli_execution () -> None:
         runner = CliRunner()
         result = runner.invoke(main, ["--help"])
         assert result.exit_code == 0
         assert "Usage:" in result.output
     ```

### 2️⃣ ADHD High-Contrast Semantic Color Spectrum
CLI interfaces implement visual cognitive scaffolding to eliminate reading fatigue and accelerate operational command scanning:
- **`PRIMARY_GRADIENT` (`GRADIENT_PRESETS["eigenscribe"]`)**: Section headers, category titles, and diagnostic summaries.
- **`SECONDARY_GRADIENT`**: Branded headers use `GRADIENT_PRESETS["purple_gradient"]` for descriptions; the color table uses `GRADIENT_PRESETS["tse-gradient-1"]` for its subtitle.
- **Electric Cyan (`#00e8ff`) & Sky Blue (`#14b5ff`)**: Actionable command names and primary interactive focal points.
- **Pale Lilac (`#d8b4fe`)**: Syntax flags, options, and parameters.
- **Ice Blue (`#b8f6ff`)**: High-luminance, low-fatigue descriptive text and documentation.
- **Periwinkle Blue (`#5280ff`)**: Structural frame dividers and table borders.
- **Semantic Status Badges**: `success_emerald` (`#10b981`), `midwest_indigo` (`#6f78fa`), `vivid_pink` (`#f72585`), and `warning_amber` (`#f7c548`).

### 3️⃣ Golden Ratio Multi-Stop Gradient Scaling
Multi-stop TrueColor gradient text computed via `multi_gradient()` scales color segment proportions according to the Golden Ratio ($\phi \approx 1.618$, $w_k = (1/\phi)^k$). This weights dominant blue/cyan keyframes on the left while tapering smoothly into violet and magenta on the right.

### 4️⃣ Console Script Registration & Built-In Smoke Testing
- Bind entry points in `pyproject.toml` under `[project.scripts]`.
- Every CLI suite must provide a built-in smoke test subcommand (e.g., `python -m my_package.cli smoke-test`) verifying terminal ANSI rendering, return codes, and command registration.

---

## 🔬 9. Scientific Configuration & Parameter Validation with JSON Schema (COOP Standard)

Complex numerical simulations, parameter sweeps, and scientific pipelines require robust configuration management. Adhering to the **COOP JSON Schema Standard** (CERFACS), all scientific parameters and input decks (YAML or JSON) must be governed by formal, self-documenting JSON Schemas (Draft 7 / 2020-12).

### 1️⃣ Core Motivations for JSON Schema in Scientific Computing
1. **Fail-Fast Boundary Validation**: Validate all inputs prior to allocating heavy compute nodes, GPU memory, or numerical integration routines. Catch typo bugs and out-of-bounds parameters in milliseconds instead of hours into a simulation.
2. **Living Self-Documentation:** Explicit `title`, `description`, and physical units embedded directly in the schema eliminate parameter ambiguity.
3. **Editor Autocompletion & Hover Tooltips**: Modern IDEs (PyCharm, VS Code) bind JSON Schema to YAML/JSON input files, providing instantaneous linting and autocompletion for users.
4. **Automated GUI & CLI Form Generation**: Schemas can automatically synthesize GUI forms, Web interfaces, or Click CLI flag validation.

### 2️⃣ Canonical Scientific Schema Example
```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "$id": "https://eigenscribe.com/schemas/simulation_input.json",
  "title": "DynamicalSimulationConfig",
  "description": "Validated input deck for numerical integration and phase synchronization.",
  "type": "object",
  "required": ["mesh", "fluid", "numerics"],
  "additionalProperties": false,
  "properties": {
    "mesh": {
      "type": "object",
      "title": "Mesh & Geometry Parameters",
      "required": ["length", "width", "resolution"],
      "properties": {
        "length": { "type": "number", "minimum": 0.0, "exclusiveMinimum": true, "description": "Domain length in x-direction [m]" },
        "width": { "type": "number", "minimum": 0.0, "exclusiveMinimum": true, "description": "Domain width in y-direction [m]" },
        "resolution": { "type": "number", "minimum": 1e-6, "description": "Spatial grid discretization [m]" }
      }
    },
    "fluid": {
      "type": "object",
      "title": "Physical Fluid Properties",
      "required": ["density", "viscosity", "init_speed"],
      "properties": {
        "density": { "type": "number", "minimum": 0.0, "description": "Fluid mass density [kg/m³]", "default": 1.2 },
        "viscosity": { "type": "number", "minimum": 0.0, "description": "Dynamic viscosity [kg/(m·s)]", "default": 1.8e-5 },
        "init_speed": { "type": "number", "minimum": 0.0, "description": "Initial free-stream velocity [m/s]" }
      }
    },
    "numerics": {
      "type": "object",
      "title": "Numerical Solver Controls",
      "required": ["solver", "dt", "max_steps"],
      "properties": {
        "solver": { "type": "string", "enum": ["rk4", "adaptive_dopri5", "symplectic_verlet"], "description": "Time integration algorithm" },
        "dt": { "type": "number", "minimum": 1e-9, "description": "Time step increment [s]" },
        "max_steps": { "type": "integer", "minimum": 1, "description": "Maximum integration step count" }
      }
    }
  }
}
```

### 3️⃣ In-Code Schema Validation Pipeline
Incorporate `jsonschema` into numerical entry points or pre-flight checks:
```python
import json
import jsonschema
from pathlib import Path
from typing import Any

def validate_input_deck(config: dict[str, Any], schema_path: Path) -> None:
    """Validate user configuration against the canonical JSON Schema.
    
    Parameters
    ----------
    config : dict[str, Any]
    	Parsed YAML or JSON parameter dictionary.
    schema_path : Path
    	Filesystem path to the canonical schema file.
    
    Raises
    ------
    jsonschema.ValidationError
     If configuration violates type, boundary, or required constraints.
    """
    with open(schema_path, "r", encoding="utf-8") as f:
        schema = json.load(f)
    jsonschema.validate(instance=config, schema=schema)
```

---

## 🎨 10. Canonical Hex Color Standard & Design Token Architecture

To ensure strict visual fidelity across CLI TrueColor output, Matplotlib/Seaborn plotting themes, dark-mode Mermaid diagrams, and CSS tokens, `scriber-core` enforces a mandatory repo-wide color standard:

1. **Single Source of Truth (`COLOR_PALETTE`)**:
   - `COLOR_PALETTE` in `src/eigenscribe/frontend/colors.py` owns all authored hex tokens. Gradients, CLI styling, and plotting themes reference these canonical values instead of defining parallel hex dictionaries.
2. **Repo-Wide Hex Constraint**:
   - **Constraint:** Color variables must reference `COLOR_PALETTE` token keys; direct hex values are reserved for the canonical palette and caller-supplied custom colors.
   - Never define a raw or arbitrary RGB integer triplets across downstream modules without canonical hex reference.
3. **Deterministic RGB Normalization**:
   - The `hex_to_rgb(hex_code)` utility in `src/eigenscribe/frontend/colors.py` provides deterministic conversion from hex strings to `(R, G, B)` integer tuples for ANSI escape sequence generation (`\033[38;2;R;G;Bm`).
4. **Cross-Subsystem Alignment**:
   - Web / CSS design tokens: mapped directly from hex values to CSS custom properties (`--color-primary: #00e8ff`).
   - Scientific visualization: Matplotlib `rcParams` and Seaborn colormaps use hex strings directly (`axes.prop_cycle: ['#14b5ff', '#9b7dff', '#22f792', '#f78166']`).
   - Dark-mode Mermaid themes: hex codes map directly into diagram directives and node styling classes (`primaryColor: #14b5ff`).

For focused updates, follow the file-by-file matrix in [`.junie/AGENTS.md`](../.junie/AGENTS.md): palette tokens belong in `colors.py` and `docs/colors-and-gradients.md`; presets belong in `gradients.py` and the same catalog. Dynamic CLI tables/lists derive from these dictionaries, so they do not normally need manual changes.

---

## 🚀 11. Distribution & PyPI Publishing Protocol

For this repository, publishing uses GitHub Actions Trusted Publishing (OIDC), not a local API token upload. Review [`docs/PYPI_UPLOAD.md`](PYPI_UPLOAD.md) for the beginner-oriented release walkthrough and one-time PyPI/GitHub configuration. The short protocol is:

1. Update the changelog and make `pyproject.toml` version match `src/eigenscribe/__init__.py`; frontend and CLI versions derive from the package version.
2. Run `uv sync --extra viz --extra dev`, `uv run --extra viz --extra dev pytest tests`, and `uv build`; push the reviewed release commit to the default branch.
3. Push an annotated tag matching the version, for example `v3.1.2`. The workflow tests Python 3.10–3.12, validates the tag/version match, builds and smoke-tests artifacts, then publishes to PyPI.
4. Manual workflow runs publish to TestPyPI only. Production publication is tag-triggered and PyPI versions cannot be overwritten.

---

## 🏷️ 12. CI/CD Automation & Status Badges

The checklist below is general guidance for consumer repositories, not a description of this repository's current workflow. The `scriber-core` workflow is summarized in the COOP compliance checklist at the end of this guide.

Repositories must implement automated CI pipelines with three core verification stages:
1. **Testing**: Runs `pytest` across supported Python versions with coverage reporting.
2. **Linting**: Runs `ruff check` / formatting verification.
3. **Documentation**: Verifies Sphinx HTML build (`cd docs && make html`).

Display standard informative badges at the top of `README.md`:
The Docs badge below is a placeholder and should only be used after the target project has configured hosted documentation.
```markdown
[![Pipeline](https://github.com/eigenscribe/my-package/actions/workflows/ci.yml/badge.svg)](https://github.com/eigenscribe/my-package/actions)
[![Coverage](https://img.shields.io/badge/coverage-85%25-brightgreen)](https://github.com/eigenscribe/my-package)
[![Lint](https://img.shields.io/badge/lint-ruff-blue)](https://github.com/astral-sh/ruff)
[![Docs](https://readthedocs.org/projects/my-package/badge/?version=latest)](https://my-package.readthedocs.io/)
```

---

## 🔗 Workflow 1: Git Submodule Integration (Existing Projects)

For existing codebases or multi-repo ecosystems, include `scriber-core` as a git submodule to ensure seamless synchronization.

### 1️⃣ Step 1: Add Submodule to Target Repository
From the root of your target repository, run:
```bash
git submodule add <REPO_URL_TO_SCRIBER_CORE> .scriber-core
```

### 2️⃣ Step 2: Configure Agent Entry Point
Create or update `.junie/AGENTS.md` (and optionally a root `AGENTS.md`) in your target repository with standard reference bridges:

```markdown
# 🔬 Project Agent Guidelines

This project adheres to canonical Eigenscribe Inc. (Scriber Labs and The Scriber Experience) development standards.

## 📁 Canonical Workspace References
Agents must consult the linked rules and templates in `.scriber-core`:
- **Python Rules:** `.scriber-core/house-rules/python-rules.md`
- **CSS / UI System**: `.scriber-core/house-rules/css-rules.md`
- **Workspace & Packaging Guide**: `.scriber-core/docs/workspace-setup-guide.md`
- **Python Numeric Template**: `.scriber-core/boilerplates/python/gold-standard-boilerplate.py`
- **Visualization Bootstrap Template**: `.scriber-core/boilerplates/python/visualization_boilerplate.py`
- **CSS Design System Template**: `.scriber-core/boilerplates/css/tse-boilerplate.css`
- **Visuals & Graphs Template**: `.scriber-core/boilerplates/notebooks/visuals-boilerplate.ipynb`

## 🎯 Project-Specific Context & Overrides
- Target domain and operational requirements for this repository.
```

## 3️⃣ Step 3: Clone & Synchronization Commands
- **Cloning a project with the submodule**:
  ```bash
  git clone --recurse-submodules <TARGET_REPO_URL>
  ```
- **Updating to the latest rules across all repos**:
  ```bash
  git submodule update --remote --merge
  ```

---

## 📋 Workflow 2: Template Repository (New Projects)

For greenfield projects:

### 1️⃣ Step 1: Enable Template Repository
On GitHub, enable **"Template repository"** in the `scriber-core` repository settings. On GitLab, use its project-template workflow; the steps differ by platform.

### 2️⃣ Step 2: Initialize from Template
1. Create a new repository using `scriber-core` as the template base.
2. Clone locally and verify directory layout.
3. The newly generated project retains the canonical structure (`house-rules/`, `boilerplates/`, `.junie/AGENTS.md`).

### README boilerplate: adapt it to the project

Use [`boilerplates/README-boilerplate.md`](../boilerplates/README-boilerplate.md) as a starting point for the consumer repository's root `README.md`. It is a reusable outline, not a required section list or a replacement for project-specific documentation:

- Start with the project's purpose, intended users, status, and a minimal path to a useful result.
- Tailor the content to the project type: document supported imports for a library, verified commands for a CLI, or methods, inputs, outputs, and reproducibility details for research or benchmark software.
- Keep only sections that help the intended reader; remove placeholders, comments, and optional sections that do not apply.
- Verify every install/run command, version, badge, result, citation, license statement, and link against the repository. Do not invent benchmark claims, APIs, or scientific conclusions.
- Link to detailed guides rather than duplicating extensive documentation, and keep the README focused on the first-time user journey.

The README boilerplate is a file in the `scriber-core` source repository; installing the `scriber-core` PyPI distribution does not install this template or other repository-only materials. A consumer project should copy or reference the template separately and maintain its own README.

---

## 📦 Workflow 3: Setting Up as an Installable Python Package

When creating or transforming a consumer repository into an installable, distributable Python package:

1. **Establish `src/` layout**: Create `src/my_package/__init__.py` with `__version__` and `__all__`.
2. **Configure `pyproject.toml`**: Use the `hatchling` build backend and set `[tool.uv]` package management options.
3. **Add Click CLI**: Place command-line tools in `src/my_package/cli.py` and map the entry point in `[project.scripts]`.
4. **Establish Testing & Docs Scaffolding**: Create `tests/unit/`, `tests/func/`, `tests/conftest.py`, and `docs/source/`.
5. **Sync & Install**: For this repository, run `uv sync --all-extras` or `uv pip install -e ".[dev,viz]"`; in other projects, use extras declared by their own `pyproject.toml`.

---

## Workflow 4: PyPI Consumer Setup

Use this workflow when a Python project wants to depend on the published `scriber-core` distribution without adding this repository as a Git submodule or copying its source tree. The distribution is named `scriber-core`; Python code imports from `eigenscribe`, and the installed console command is `eigenscribe`.

### Install with the consuming project's environment manager

Use the package manager and lockfile already adopted by the consuming repository. For projects managed with `uv`, choose only one of these commands, selecting the smallest dependency set that provides the needed features:

```bash
# Core CLI, palette, gradients, and Mermaid helpers
uv add scriber-core

# Or, when using plotting / visualization integrations
uv add "scriber-core[viz]"

# Or, when notebook support (including ipykernel) is also needed
uv add "scriber-core[full]"
```

For projects using `pip`, install the equivalent requirement (`scriber-core`, `scriber-core[viz]`, or `scriber-core[full]`) using that project's normal dependency workflow, then update and commit its lockfile when applicable. Do not introduce a second environment manager just for this dependency. The `viz` and `full` extras add optional packages; avoid them when the project only needs the core CLI, colors, gradients, or Mermaid helpers.

The import namespace differs from the distribution name. For example, the stable frontend exports include:

```python
from eigenscribe.frontend import COLOR_PALETTE, GRADIENT_PRESETS, hex_to_rgb, multi_gradient
```

Use the documented public API instead of importing private implementation modules. `COLOR_PALETTE` and `GRADIENT_PRESETS` are the canonical sources for color tokens and gradient presets; do not make competing dictionaries or hardcoded copies. Visualization integrations require the `viz` extra. The CLI can be invoked as `eigenscribe` after installation.

Check what is actually installed before relying on a particular API or behavior:

```bash
python -c "from importlib.metadata import version; print(version('scriber-core'))"
```

Confirm the feature against the package's README, API documentation, and changelog, especially when supporting a version range. Do not assume the consuming repository contains `scriber-core` source files, `.junie/AGENTS.md`, `house-rules/`, or other repository-only materials: installing the wheel provides the Python package, not this repository's agent guidance. If agents in the consumer repository need shared instructions, commit and maintain that repository's own `.junie/AGENTS.md`.

### Consumer agent entry point example

Copy and adapt the following into the consuming repository's `.junie/AGENTS.md`. Replace the project-specific placeholders and remove optional guidance that does not apply:

```markdown
# Agent Guidelines

## Project context
- Project: <describe this repository and its domain>
- Python environment and dependency manager: <for example, uv>
- Follow this repository's existing dependency and lockfile workflow.

## Using `scriber-core`
- The installed distribution is named `scriber-core`; its Python import namespace and CLI command are `eigenscribe`.
- Use documented public APIs, such as `eigenscribe.frontend`, rather than private implementation paths.
- Import canonical styling data from `eigenscribe.frontend`, for example:
  `from eigenscribe.frontend import COLOR_PALETTE, GRADIENT_PRESETS`
- Treat `COLOR_PALETTE` and `GRADIENT_PRESETS` as the canonical token and preset sources; do not create competing dictionaries or hardcoded equivalents.
- Add only the smallest required extra. Use `viz` for plotting integrations and `full` only when notebook support is also needed; do not add visualization dependencies for core-only use.
- Before using a feature, check the installed `scriber-core` version and verify the feature against the current package documentation and changelog. Do not assume this repository contains the `scriber-core` source tree or its repository-only agent files.
- Manage `scriber-core` through this project's existing environment manager and update its lockfile according to project practice.

## Upstream references
- Package and installation details: https://pypi.org/project/scriber-core/
- Current usage, public imports, and extras: https://github.com/The-Scriber-Experience/scriber-core/blob/main/README.md
- Workspace and PyPI consumer workflow: https://github.com/The-Scriber-Experience/scriber-core/blob/main/docs/workspace-setup-guide.md#workflow-4-pypi-consumer-setup
- Palette and gradient catalog: https://github.com/The-Scriber-Experience/scriber-core/blob/main/docs/colors-and-gradients.md
- Release history: https://github.com/The-Scriber-Experience/scriber-core/blob/main/CHANGELOG.md

## Project-specific instructions
- <Add this repository's architecture, testing, security, and domain-specific rules.>
```

This example is consumer-owned guidance; publishing or installing `scriber-core` does not automatically install it into another repository.

---

## 🔁 End-of-Run File Consistency Protocol

Every autonomous agent run or development cycle must conclude with a mandatory consistency audit to ensure source code cleanliness and zero drift:

1. **Relative File Synchronization**:
   - Every file must be updated appropriately relative to new files created during a given run.
   - If a new module or script is created, ensure `README.md`, setup guides, `pyproject.toml` dependencies, and package `__all__` exports reflect it.
2. **Mutual Consistency Verification**:
   - `pyproject.toml` dependencies <-> imports in source code.
   - `README.md` examples <-> executable public API functions.
   - Tests <-> actual implementation behavior.
   - `CHANGELOG.md` <-> actual committed changes.
3. **No Orphan Artifacts**:
   - Remove temporary scratchpads, stale comments, broken imports, or outdated configurations before ending any session.
4. **Build Artifact Cleanliness**:
   - Confirm that `dist/`, `build/`, `*.egg-info`, `docs/_build/`, and auto-generated API directories remain strictly excluded from git tracking.

---

## 📚 References & Provenance

The repository layout, testing philosophy, versioning discipline, and packaging governance defined in this workspace synthesize modern PEP 517/518/621 tooling (`uv`, `hatchling`) with the software engineering standards established by the CERFACS COOP team:

- **Original Core Standard**: Dauptain, Antoine. *"Python packages: the COOP gold standard"*, The COOP blog, CERFACS (Feb 21, 2022).
  - **Web**: [https://cerfacs.fr/coop/coop-standard-on-python-pkges](https://cerfacs.fr/coop/coop-standard-on-python-pkges)
  - **Local Archive**: [`docs/COOP_blog/Python packages_ the COOP gold standard · The COOP Blog.html`](COOP_blog/Python%20packages_%20the%20COOP%20gold%C2%A0standard%20%C2%B7%20The%20COOP%20Blog.html)
- **Canonical COOP Engineering Standards:**
  - *"Packaging guide"* - [Web](https://cerfacs.fr/coop/packaging-guide) | Local: [`docs/COOP_blog/Packaging guide · The COOP Blog.html`](COOP_blog/Packaging%C2%A0guide%20%C2%B7%20The%20COOP%20Blog.html)
  - *"The COOP Click Command line interfaces"* - [Web](https://cerfacs.fr/coop/the-coop-click-command-line-interfaces) | Local: [`docs/COOP_blog/The COOP Click Command line interfaces · The COOP Blog.html`](COOP_blog/The%20COOP%20Click%20Command%20line%C2%A0interfaces%20%C2%B7%20The%20COOP%20Blog.html)
  - *"The COOP Cactus branching model"* - [Web](https://cerfacs.fr/coop/the-coop-cactus-branching-model) | Local: [`docs/COOP_blog/The Coop Cactus branching model · The COOP Blog.html`](COOP_blog/The%20Coop%20Cactus%20branching%C2%A0model%20%C2%B7%20The%20COOP%20Blog.html)
  - *"Using the json-SCHEMA standard for scientific applications"* - [Web](https://cerfacs.fr/coop/using-the-json-schema-standard-for-scientific-applications) | Local: [`docs/COOP_blog/Using the json-SCHEMA standard for scientific applications_ · The COOP Blog.html`](COOP_blog/Using%20the%20json-SCHEMA%20standard%20for%20scientific%C2%A0applications_%20%C2%B7%20The%20COOP%20Blog.html)

---

## ✅ COOP Standards Compliance Checklist

This repository adheres to the COOP blog post standards:

- [x] **Repository Structure**: `src/` layout with proper package organization
- [x] **Packaging**: `pyproject.toml` with `hatchling` backend and PEP 621 declarative metadata
- [x] **Versioning**: `__version__` in `src/eigenscribe/__init__.py` with semantic versioning
- [x] **Changelog**: `CHANGELOG.md` following Keep a Changelog 1.0.0 standard
- [x] **Testing**: `tests/unit/` and `tests/func/` subdirectories with `conftest.py`
- [x] **CLI**: Click-based CLI with thin wrapper pattern
- [x] **Documentation:** Maintained Markdown guides and reference catalog; Sphinx / Read the Docs is not configured in this repository.
- [x] **CI/CD**: Tag-triggered GitHub Actions test matrix and built-wheel smoke tests; linting and coverage reporting are not currently in workflow.
- [x] **COOP Blog Archives**: Local HTML copies in `docs/COOP_blog` for offline reference
