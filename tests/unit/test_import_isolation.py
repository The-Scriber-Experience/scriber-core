from __future__ import annotations

import os
from pathlib import Path
import subprocess
import sys


PROJECT_ROOT = Path(__file__).resolve().parents[2]
BLOCK_OPTIONAL_IMPORTS = """
import builtins
import importlib.util

blocked_modules = {"matplotlib", "networkx", "numpy", "scipy", "seaborn"}
blocked_attempts = []
original_import = builtins.__import__
original_find_spec = importlib.util.find_spec

def import_without_visualization(name, globals=None, locals=None, fromlist=(), level=0):
    root_name = name.split(".", 1)[0]
    if root_name in blocked_modules:
        blocked_attempts.append(name)
        raise ModuleNotFoundError(f"{root_name} is blocked for this test", name=root_name)
    return original_import(name, globals, locals, fromlist, level)

def find_spec_without_visualization(name, *args, **kwargs):
    if name.split(".", 1)[0] in blocked_modules:
        return None
    return original_find_spec(name, *args, **kwargs)

builtins.__import__ = import_without_visualization
importlib.util.find_spec = find_spec_without_visualization
"""


def _run_isolated(code: str) -> subprocess.CompletedProcess[str]:
    env = os.environ.copy()
    source_path = str(PROJECT_ROOT / "src")
    env["PYTHONPATH"] = os.pathsep.join(
        path for path in (source_path, env.get("PYTHONPATH")) if path
    )
    return subprocess.run(
        [sys.executable, "-c", code],
        cwd=PROJECT_ROOT,
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )


def test_base_frontend_mermaid_and_cli_work_without_visualization_imports() -> None:
    result = _run_isolated(
        BLOCK_OPTIONAL_IMPORTS
        + """
import eigenscribe.frontend as frontend
assert frontend.COLOR_PALETTE["node-2"]
namespace = {}
exec("from eigenscribe.frontend import *", namespace)
assert namespace["COLOR_PALETTE"]["node-2"]
from eigenscribe.frontend.the_scriber_experience import mermaid
assert "flowchart TD" in mermaid.generate_mermaid_flowchart()

from click.testing import CliRunner
from eigenscribe.cli.main import cli_group
runner = CliRunner()
for arguments in (["--help"], ["mermaid", "--init"], ["theme", "--format", "css"]):
    command_result = runner.invoke(cli_group, arguments)
    assert command_result.exit_code == 0, (arguments, command_result.output)
assert not blocked_attempts, blocked_attempts
"""
    )

    assert result.returncode == 0, result.stderr


def test_theme_command_explains_visualization_extra_when_dependency_is_missing() -> None:
    result = _run_isolated(
        BLOCK_OPTIONAL_IMPORTS
        + """
from click.testing import CliRunner
from eigenscribe.cli.main import cli_group
result = CliRunner().invoke(cli_group, ["theme", "--format", "rcparams"])
assert result.exit_code != 0
assert "scriber-core[viz]" in result.output, result.output
assert "matplotlib" in result.output, result.output
"""
    )

    assert result.returncode == 0, result.stderr


def test_unrelated_plotting_import_failure_is_not_hidden() -> None:
    result = _run_isolated(
        """
import builtins
original_import = builtins.__import__

def fail_with_unrelated_dependency(name, globals=None, locals=None, fromlist=(), level=0):
    if name == "matplotlib":
        raise ModuleNotFoundError("simulated transitive failure", name="broken_transitive")
    return original_import(name, globals, locals, fromlist, level)

builtins.__import__ = fail_with_unrelated_dependency
import eigenscribe.frontend as frontend
try:
    frontend.get_eigenscribe_rcparams
except ModuleNotFoundError as error:
    assert error.name == "broken_transitive"
else:
    raise AssertionError("the plotting import failure was hidden")
"""
    )

    assert result.returncode == 0, result.stderr