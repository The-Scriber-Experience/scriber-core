# Packaging Guide — Digest

> Condensed reference to the archived original; use the HTML when exact wording or examples matter.

- **Original:** “Packaging guide,” COOP Blog, 22 November 2018.
- **Source:** `Packaging guide · The COOP Blog.html`.
- **Purpose:** introduce the structure and distribution of an installable Python library.
- **Caution:** examples predate PEP 621 and modern build backends; do not copy old `setup.py` instructions verbatim.

## Recommended project contents

- Start from a known-good package example and adapt it to the actual library.
- Keep the importable source in a directory named for the package.
- Put tests in a dedicated `tests/` directory, separate from runtime modules.
- Include a README that describes the library and tells users how to install it.
- Include an explicit license so reuse terms are clear.
- Keep documentation in a `docs/` directory rather than mixing it with runtime source.
- Track dependencies in package configuration so the installer can reproduce requirements.
- Include package data only when the installed library needs it.
- The archived example also shows a manifest for selecting files that belong in distributions.

## Installability and verification

- A package configuration declares its name, version, metadata, source packages, and requirements.
- Build configuration must identify which source tree contains the import package.
- Entry points can install command names that invoke functions in the package.
- A local installation is a useful first test that metadata and package discovery are coherent.
- Build and install from the repository root in an isolated environment to detect packaging errors.
- The source illustrates uninstalling and reinstalling after changing setup metadata; prefer disposable environments over destructive cleanup.
- Test both the source checkout and the built wheel so editable-path success does not mask missing files.
- Verify that the distribution contains the intended package, metadata, and console entry point.

## Structure and responsibilities

- Keep library code under the package directory; do not require callers to import repository-only files.
- Keep tests importable and runnable without placing test-only dependencies in runtime requirements.
- Store stable documentation separately from generated artifacts.
- Separate runtime dependencies from optional workflows such as development and documentation.
- Use repository metadata to describe project purpose, license, and installation expectations.
- Ensure the README and installed metadata agree about package identity and supported usage.
- A minimal test module in the example demonstrates that tests are part of the deliverable engineering process.

## Modern adaptation

- Prefer `pyproject.toml` metadata and a PEP 517 build backend such as `hatchling` for new projects.
- Use `src/<package>/` and explicit package inclusion to avoid accidental imports from the checkout root.
- Use `uv build` or the project's documented frontend to produce wheel and source archive artifacts.
- Install the wheel into a clean environment and import the installed package, not just the working tree.
- Declare runtime dependencies as small as possible; make optional groups clear and independently selectable.
- Test command-line entry points after wheel installation, not only via `python -m` from the repository.
- Check the source distribution separately when users may build from source.
- Keep generated `build/`, `dist/`, and metadata directories out of commits unless release policy says otherwise.

## Practical review checklist

- Does the package name match the import path and distribution metadata?
- Can users install it without needing repository-specific paths?
- Are tests and documentation included in the repository but excluded from unnecessary runtime imports?
- Is the license present and referenced consistently?
- Do dependencies reflect actual imports and are optional components modeled as extras?
- Does a clean environment successfully install and import the built artifact?
- Are the README install instructions, package metadata, and entry points synchronized?
- Are retained files and data assets intentionally included in wheel/sdist outputs?

## Applying this in scriber-core

- Keep `scriber-core` as the distribution and `eigenscribe` as the import namespace.
- Treat the source HTML as an archive; use current `pyproject.toml` and `uv` configuration as authoritative.
- Verify the light install without visualization extras as well as the all-extras test environment.
- Build before release, inspect wheel metadata, and defer publishing until the matching tag is explicitly approved.