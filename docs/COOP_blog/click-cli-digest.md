# COOP Click Command-Line Interfaces — Digest

> Condensed reference to the archived original; use the HTML when exact wording or examples matter.

- **Original:** “The COOP Click Command line interfaces,” COOP Blog, 21 February 2022.
- **Source:** `The COOP Click Command line interfaces · The COOP Blog.html`.
- **Purpose:** describe a discoverable command-line entry point built with Click.
- **Caution:** the article's `setup.cfg` examples and sample scientific commands are illustrative, not current project configuration.

## User experience and entry point

- A package command should make available actions discoverable from the terminal.
- Click provides a command group with automatically generated help and option parsing.
- Register an installed command using the package's console-script entry point.
- The entry-point value names the importable module and callable to invoke.
- Keep the advertised command name stable and make its help text reflect the real package purpose.
- A top-level `--help` view should give users a first useful map of commands.
- Keep version metadata synchronized with the package's single version source.

## Keep imports light

- The article explicitly recommends a minimal CLI module header because imports happen on each invocation.
- Do not load every scientific or optional dependency merely to display help.
- Avoid wildcard imports from package initializers; use explicit relative imports so ownership is visible.
- Keep `__init__.py` small and avoid pulling core implementation modules into every import path.
- Import heavy components only in commands that need them.
- A help command should not require optional plotting, simulation, or notebook dependencies.
- Keep the CLI as orchestration and delegate substantive operations to focused package modules.

## Command construction

- Define a Click group as the user-facing root and attach individual commands to it.
- Use clear docstrings because Click presents them as help text.
- Apply argument types at the boundary, so invalid values are rejected before business logic runs.
- Give each positional argument a clear name, expected type, unit, and validation rule.
- For calculations, parse input once and pass typed values to a separate computation function.
- Keep output concise and label quantities and units in scientific workflows.
- Register each command with the group after defining it.
- Deprecated commands can remain briefly as redirects that explain the replacement command.

## Error handling and maintenance

- Validate user input at the CLI boundary and report actionable errors rather than internal tracebacks.
- Do not catch broad exceptions only to hide failures; preserve unexpected failures for diagnosis.
- If a feature depends on an optional extra, state how users can install that extra.
- Keep command modules importable without initializing expensive optional features.
- Split commands and helpers by responsibility as the command set grows.
- Test command behavior through Click's runner in the consuming project, including help, success, and invalid input paths.
- Treat command names, arguments, defaults, and output formats as public interface contracts.

## Applying this in scriber-core

- The `eigenscribe` entry point is defined in `pyproject.toml` and targets `eigenscribe.cli.main:main`.
- Keep palette, gradient, and Mermaid commands available from a base installation.
- Load plotting code only when the `theme --format rcparams` path or diagnostics actually needs it.
- Keep the CLI error for missing visualization dependencies explicit and recommend `scriber-core[viz]`.
- Verify the installed wheel's command as well as `python -m eigenscribe` launchers.