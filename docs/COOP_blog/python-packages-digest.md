# Python Packages: the COOP Gold Standard — Digest

> Condensed reference to the archived original; use the HTML when exact wording or examples matter.

- **Original:** “Python packages: the COOP gold standard,” COOP Blog, 21 February 2022.
- **Source:** `Python packages_ the COOP gold standard · The COOP Blog.html`.
- **Purpose:** shared packaging, versioning, testing, documentation, CI, and CLI practices.
- **Scope:** practical COOP conventions for small and medium scientific Python packages.
- **Caution:** examples use historical GitLab, `setup.cfg`, and Sphinx/RTD arrangements; adapt them to current tooling.

## Versioning and change history

- Use semantic versioning: major, minor, and patch components communicate compatibility and fixes.
- Keep one development trunk for routine work; the article calls this the Cactus model.
- Maintain a changelog and follow Keep a Changelog conventions.
- Treat versions as package metadata exposed from the package root, not as scattered constants.
- Release branches are a stabilization mechanism, not the default place for feature development.
- A hotfix changes the released line, increments the patch version, and receives a matching tag.
- For a planned release, update changelog and version together and validate before tagging.

## Repository structure

- Keep source code in a `src/<package_name>/` directory.
- Put unit and functional tests in a visible `tests/` tree.
- Keep project-level README, changelog, license, CI configuration, and documentation easy to find.
- Prefer a layout that makes tests import the checked-out source rather than an accidental installed copy.
- Keep generated build products and generated documentation out of version control.
- Define package data deliberately; include only files needed by installed consumers.
- Make the README explain purpose, installation, a minimal usage example, authorship, and funding where relevant.
- Include an explicit license and keep its terms consistent with package metadata.

## Packaging configuration

- The article favors declarative metadata and demonstrates `setup.cfg`; the core principle is explicit configuration.
- It describes `MANIFEST.in` for source-distribution contents and package-data configuration for installed assets.
- The article avoids a separate requirements file when package metadata already owns runtime and extra requirements.
- Runtime requirements and development/documentation extras should be represented as distinct install choices.
- A `src/` layout reduces ambiguity between source imports and separately installed distributions.
- Expose a console command through package entry-point metadata instead of a repository-only script.
- Keep one authoritative package version and reference it where metadata tooling permits.

## Testing and quality

- Use pytest for both unit-level behavior and broader functional workflows.
- Treat tests as protection for refactoring, rather than maximizing coverage for its own sake.
- Establish focused unit tests before adding expensive end-to-end scenarios.
- Use linting and formatting as readability aids; do not make tool configuration obscure the public API.
- The archived CI example runs tests and linting and builds docs; its GitLab syntax is historical.
- Diagnose CI import failures by checking that the dependency and package being tested are installed in that job.

## Documentation and delivery

- Document code with useful docstrings and place maintained documentation in a dedicated docs tree.
- Avoid fragile internal links that do not resolve for users viewing a published README or package page.
- Sphinx can generate API and narrative pages; generated output should remain untracked.
- Read the Docs configuration in the source is an example only and requires a real service/project setup.
- For an open-source release: test locally, verify CI, update changelog and version, build artifacts, and then publish.
- The exact upload tooling and service commands in the archive predate modern Trusted Publishing workflows.

## Applying this in scriber-core

- Keep `src/eigenscribe/` as the one import package and maintain explicit package exports.
- Use `pyproject.toml`, `hatchling`, and `uv` rather than copying the article's legacy `setup.cfg` examples.
- Keep base dependencies minimal and put plotting, notebook, and test tools in named extras.
- Run the cross-platform CI matrix and verify a separately installed base wheel before release.
- Preserve the changelog and derive frontend/CLI version strings from `eigenscribe.__version__`.