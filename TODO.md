# Implementation backlog and completion record

> Checked items record completed work and may retain historical paths from that time. Keep open tasks aligned with the current `src/eigenscribe/` package layout.

- [x] Migrate messaging functionality from `the_scriber_experience/cli/` to `/src/cli/` and `/src/frontend/`.
  - [x] Fix circular and casing import errors for clean CLI execution.
  - [x] Create canonical `src/cli/messaging.py` and `src/frontend/messaging.py` with full ANSI 256-color palette, semantic messaging helpers, banner generators, and smoke tests.
  - [x] Re-export all messaging functionality in `src/cli/__init__.py` and `src/frontend/__init__.py`.
  - [x] Add comprehensive test coverage in `tests/test_cli_messaging.py`.
- [x] Remove `src/frontend/the_scriber_experience/cli/` folder from repo.
  - [x] Migrated all messaging functionality to `src/cli/` and `src/frontend/` before deletion.
  - [x] Deleted `src/frontend/the_scriber_experience/cli/` from the repository.
- [x] Review `src/cli/` files and @src/frontend/colors.py and @src/frontend/gradients.py .
  - [x] Consistency check.
      - [x] Update @docs/workspace-setup-guide.md so that it keeps `COLOR_PALETTE` in `@src/frontend/colors.py` as the
        source of truth for all color variables. 
        - [x] Things to include
          - **Constraint:** All color variables must be defined in a way that imports and uses the key names from 
            `COLOR_PALETTE` in `@src/frontend/colors.py` (and/or converted into canonical hex format).
  - [x] Create a markdown file that provides a table of all color variables and their corresponding values in 
    `@src/frontend/colors.py` and gradients defined in `@src/frontend/gradients.py` and/or any `src` files. 
  - [x] Provide an overview of the good, the bad, and the ugly.
- [x] Implement any changes based on consistency check.
---
- [x] Update @README.md to match the workspace setup guide.
  - [x] Documented the color-coded CLI suite (`src/cli/`), golden ratio gradient scaling, palette table renderer, and repo-wide hex color constraints.
- [x] Update @docs/workspace-setup-guide.md and all other relevant files (e.g., @.junie/AGENTS.md) so they exhaustively
  incorporate standards and constraints from COOP blog posts (see `docs/COOP_blog` .html files).
  - [x] @docs/COOP_blog/Python packages_ the COOP gold standard · The COOP Blog.html
    - [x] Cite COOP blog post and provenance across @docs/workspace-setup-guide.md, @README.md, and @.junie/AGENTS.md.
  - [x] @docs/COOP_blog/Using the json-SCHEMA standard for scientific applications_ · The COOP Blog.html
  - [x] @docs/COOP_blog/The Coop Cactus branching model · The COOP Blog.html
  - [x] @docs/COOP_blog/The COOP Click Command line interfaces · The COOP Blog.html
  - [x] @docs/COOP_blog/Packaging guide · The COOP Blog.html
---
- [x] Ensure repo follows COOP blog post standards and constraints. Use 
  @docs/COOP_blog/Packaging guide · The COOP Blog.html as you guide and make sure to put COOP blog post .html
  files somewhere according to COOP blog post standards. Update repo workspace documents after completing the task and
  update @TODO.md .
  - [x] Added `__version__` to `src/__init__.py` for runtime version access.
  - [x] Reorganized tests directory into `tests/unit/` and `tests/func/` subdirectories.
  - [x] Created `tests/conftest.py` for shared pytest fixtures.
  - [x] Verified COOP blog HTML files are properly located in `docs/COOP_blog/`.
- [x] Create pypi project named `scriber-core`.
- [ ] Decide whether `scriber-core` should be installed as an agent dependency; if so, document the install and update process in `.junie/AGENTS.md`.
- [ ] Diagnose and verify CLI ANSI/TrueColor rendering in Git Bash.
  - [ ] Reproduce with the installed `eigenscribe` command in an interactive Git Bash terminal.
  - [ ] Confirm help, gradients, and color swatches render correctly after any fix.
- [ ] Continue refining the portfolio-inspired TSE styling and layout in `boilerplates/css/tse-boilerplate.css` and `preview.html`.
  - [ ] Update the buttons.
  - [ ] Use Aclonica for all text.
  - [ ] Give the panels a glassmorphic effect.
  - [ ] Add a header and footer.
---
- [ ] Review whether the existing `eigenscribe` color-table, gradient-preview, and theme-export commands cover project-specific workflows; document any concrete gap before adding new CLI functionality.
- [ ] Audit `src/eigenscribe/cli/` for redundant modules.
- [ ] Add a CLI usage guide under `docs/` describing palette, gradient, and theme workflows.
- [ ] Repo-wide consistency check (regarding @docs/workspace-setup-guide.md standards/constraints). Provide a report of
  the good, the bad, and the ugly.
---
- [x] Install `scriber-core` in `kuramoto-benchmark-suite`
  - [ ] Test cactus-style packaging and cli 
    - [ ] Try using `scriber-core` to remove 'code noise' from problem 16 
      jupyter notebook.
    - [x] Update the `kuramoto-benchmark-suite` CLI to use the installed `scriber-core` distribution through `eigenscribe.cli`, `eigenscribe.frontend.colors`, and `eigenscribe.frontend.gradients`.
