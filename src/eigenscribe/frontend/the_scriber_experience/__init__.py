# src/eigenscribe/frontend/the_scriber_experience/__init__.py
"""
The Scriber Experience (TSE) - Frontend Design & Styling System.
Unifies style design tokens, terminal CLI utilities, and scientific plot themes.
"""

from __future__ import annotations

from importlib import import_module
from importlib.util import find_spec
from typing import Final

from . import mermaid
from .mermaid import (
    EIGENSCRIBE_MERMAID_CLASSES,
    EIGENSCRIBE_MERMAID_THEME_VARIABLES,
    generate_mermaid_flowchart,
    get_mermaid_class_defs,
    get_mermaid_init_directive,
    get_mermaid_theme_variables,
    render_html_preview,
    save_mermaid_diagram,
    wrap_mermaid_diagram,
)
from eigenscribe.frontend.colors import COLOR_PALETTE, Color, RGB, hex_to_rgb
from eigenscribe.frontend.gradients import GRADIENT_PRESETS, multi_gradient

_PLOT_EXPORTS: Final[tuple[str, ...]] = (
    "apply_theme",
    "apply_cosmic_theme",
    "create_eigenscribe_colormap",
    "create_plotly_base_figure",
    "get_eigenscribe_rcparams",
    "plot_eigenscribe_heatmap",
    "register_colormaps",
)
_PLOTTING_AVAILABLE: Final[bool] = all(
    find_spec(name) is not None for name in ("matplotlib", "numpy")
)

__all__: list[str] = [
    # Submodules
    "mermaid",
    # Style & Tokens
    "RGB",
    "Color",
    "COLOR_PALETTE",
    "GRADIENT_PRESETS",
    "hex_to_rgb",
    "multi_gradient",
]

if _PLOTTING_AVAILABLE:
    __all__.extend(("plots", *_PLOT_EXPORTS))


def __getattr__(name: str) -> object:
    if name == "plots":
        value = import_module(".plots", __name__)
    elif name in _PLOT_EXPORTS:
        value = getattr(import_module(".plots", __name__), name)
    else:
        raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
    globals()[name] = value
    return value


def __dir__() -> list[str]:
    return sorted(set(globals()) | set(_PLOT_EXPORTS) | {"plots"})
