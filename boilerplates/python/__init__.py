# boilerplates/python/__init__.py
"""
boilerplates.python

Re-exports the full Eigenscribe visualization theme API from the canonical
source (eigenscribe.frontend.the_scriber_experience.plots.theme) so that notebooks and
scripts can import via the shorter `boilerplates.python` path.
"""

from __future__ import annotations

from eigenscribe.frontend.the_scriber_experience.plots.theme import (
    COLOR_BG,
    COLOR_BG_COSMIC,
    COLOR_BG_COSMIC_CENTER,
    COLOR_BG_COSMIC_VOID,
    COLOR_GRAPH_BG,
    COLOR_LUMINOUS_CYAN,
    COLOR_SURFACE,
    COLOR_SURFACE_ELEVATED,
    COLOR_TEXT,
    COLOR_TEXT_ACCENT,
    COLOR_TEXT_BRIGHT,
    COLOR_TEXT_MUTED,
    EIGENSCRIBE_COLORMAPS,
    HIGH_CONTRAST_CYCLE,
    SEMANTIC_COLORMAPS,
    THEME_TOKENS,
    apply_cosmic_theme,
    apply_theme,
    create_plotly_base_figure,
    plot_eigenscribe_heatmap,
)

__all__: list[str] = [
    # Color constants
    "COLOR_BG",
    "COLOR_BG_COSMIC",
    "COLOR_BG_COSMIC_CENTER",
    "COLOR_BG_COSMIC_VOID",
    "COLOR_GRAPH_BG",
    "COLOR_LUMINOUS_CYAN",
    "COLOR_SURFACE",
    "COLOR_SURFACE_ELEVATED",
    "COLOR_TEXT",
    "COLOR_TEXT_ACCENT",
    "COLOR_TEXT_BRIGHT",
    "COLOR_TEXT_MUTED",
    "HIGH_CONTRAST_CYCLE",
    # Colormaps
    "EIGENSCRIBE_COLORMAPS",
    "SEMANTIC_COLORMAPS",
    # Theme tokens
    "THEME_TOKENS",
    # Functions
    "apply_theme",
    "apply_cosmic_theme",
    "plot_eigenscribe_heatmap",
    "create_plotly_base_figure",
]
