# tests/test_frontend_styling.py
"""
test_frontend_styling.py

Test suite verifying Scriber Core frontend design tokens, palettes,
and ANSI TrueColor gradient engine.
"""

from __future__ import annotations

import re
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

import pytest

from eigenscribe.cli.messaging import cli_banner, cli_info, cli_success
from eigenscribe import frontend as frontend_module
from eigenscribe.frontend import colors as colors_module
from eigenscribe.frontend import the_scriber_experience as tse_module
from eigenscribe.frontend.the_scriber_experience import plots as plots_module
from eigenscribe.frontend.the_scriber_experience.plots import get_eigenscribe_rcparams
from eigenscribe.frontend.the_scriber_experience.plots import theme as plot_theme

from eigenscribe.frontend import (
    COLOR_PALETTE,
    GOLDEN_RATIO,
    GOLDEN_RATIO_INVERSE,
    GRADIENT_PRESETS,
    PHI,
    get_eigenscribe_rcparams as frontend_get_eigenscribe_rcparams,
    compute_golden_ratio_stop_positions,
    generate_golden_ratio_gradient,
    hex_to_rgb,
    interpolate_rgb,
    multi_gradient,
    render_golden_ratio_gradient,
    run_colors_smoke_test,
)


def test_color_palette_validity() -> None:
    """Verify canonical tokens are valid, unique hex colors used by gradients."""
    assert len(COLOR_PALETTE) > 0
    assert len(set(COLOR_PALETTE.values())) == len(COLOR_PALETTE)
    for name, hex_val in COLOR_PALETTE.items():
        rgb = hex_to_rgb(hex_val)
        assert len(rgb) == 3
        assert all(0 <= ch <= 255 for ch in rgb)
    palette_values = set(COLOR_PALETTE.values())
    assert all(
        stop in palette_values
        for stops in GRADIENT_PRESETS.values()
        for stop in stops
    )


def test_plot_theme_uses_canonical_palette_without_alias_layers() -> None:
    """Keep plotting spectra canonical and remove redundant palette aliases."""
    boilerplate_path = (
        Path(__file__).resolve().parents[2] / "boilerplates" / "python" / "__init__.py"
    )
    boilerplate_spec = spec_from_file_location(
        "visualization_boilerplate", boilerplate_path
    )
    assert boilerplate_spec is not None and boilerplate_spec.loader is not None
    visualization_boilerplate = module_from_spec(boilerplate_spec)
    boilerplate_spec.loader.exec_module(visualization_boilerplate)

    spectrum_start = tuple(
        round(channel * 255) for channel in plot_theme.HEATMAP_COSMIC_SPECTRUM(0.0)[:3]
    )
    assert spectrum_start == hex_to_rgb(COLOR_PALETTE["node-9"])

    deleted_aliases = (
        "EIGEN_NODES",
        "EIGEN_COLORS",
        "EIGEN_CYAN",
        "EIGEN_SKY",
        "EIGEN_BLUE",
        "EIGEN_PURPLE",
        "EIGEN_NODE_NAMES",
        "SEPHIRAH_CYCLE",
        "COLOR_TEXT_SEPHIRAH",
        "SEPHIRAH_NODES",
        "SEPHIRAH_NODE_COLORS",
        "SEPHIRAH_LABEL_COLORS",
        "SEPHIRAH_NAMES",
        "COLOR_SEPHIRAH_CYAN",
        "COLOR_SEPHIRAH_BG",
        "COLOR_SEPHIRAH_GLOW",
        "COLOR_SEPHIRAH_BORDER",
        "EIGENSCRIBE_GRADIENTS",
        "GRADIENT_0_CYANS",
        "GRADIENT_1_CYAN_SKY",
        "GRADIENT_2_CYAN_BLUE",
        "GRADIENT_3_TEAL_BLUE",
        "GRADIENT_4_CYAN_PURPLE",
        "GRADIENT_5_CYAN_DEEP_PURPLE",
        "GRADIENT_6_CYAN_PINK",
        "GRADIENT_7_FULL_FLOW",
        "GRADIENT_8_SYNTHWAVE",
        "GRADIENT_8_SYNTHWAVE_REV",
        "RAMP_GREEN",
        "RAMP_BLUE",
        "RAMP_PURPLE",
        "RAMP_MAGENTA",
        "RAMP_DEEP_PURPLE",
        "RAMP_DEEP_VIOLET",
        "RAMP_SKY_BLUE",
        "PALETTE_PINK_AMBER",
        "PALETTE_NEON_GREEN",
        "PALETTE_CYAN_BLUE",
        "PALETTE_BLUE_VIOLET",
        "PALETTE_INDIGO_MAGENTA",
        "PALETTE_PINK_AMBER_MAP",
        "PALETTE_NEON_GREEN_MAP",
        "PALETTE_CYAN_BLUE_MAP",
        "PALETTE_BLUE_VIOLET_MAP",
        "PALETTE_INDIGO_MAGENTA_MAP",
        "RAMP_GREEN_MAP",
        "RAMP_BLUE_MAP",
        "RAMP_PURPLE_MAP",
        "RAMP_MAGENTA_MAP",
        "COMPARISON_PALETTES",
        "STYLE_1_PALETTE",
        "STYLE_3_PALETTE",
        "STYLE_4_PALETTE",
        "NETWORKX_GRAPHS_PALETTE",
        "FOUR_COLOR_ACCENT",
        "HEATMAP_COSMIC_SEPHIRAH",
        "HEATMAP_SEPHIRAH_SPECTRUM",
        "HEATMAP_RAMP_BLUE",
        "HEATMAP_RAMP_PURPLE",
        "HEATMAP_RAMP_MAGENTA",
        "HEATMAP_RAMP_GREEN",
    )
    assert all(not hasattr(plot_theme, name) for name in deleted_aliases)
    assert all(not hasattr(plots_module, name) for name in deleted_aliases)
    assert all(not hasattr(visualization_boilerplate, name) for name in deleted_aliases)
    assert {
        "cosmic_sephirah",
        "sephirah_spectrum",
        "ramp_green",
        "ramp_blue",
        "ramp_purple",
        "ramp_magenta",
    }.isdisjoint(plot_theme.EIGENSCRIBE_COLORMAPS)
    assert "green_gradient" in plot_theme.EIGENSCRIBE_COLORMAPS
    assert not hasattr(colors_module, "EIGEN_NODE_COLORS")
    assert not hasattr(colors_module, "EIGEN_LABEL_COLORS")
    assert not hasattr(frontend_module, "EIGEN_NODE_COLORS")
    assert not hasattr(frontend_module, "EIGEN_LABEL_COLORS")
    assert not hasattr(tse_module, "EIGEN_NODE_COLORS")
    assert not hasattr(tse_module, "EIGEN_LABEL_COLORS")


def test_semantic_pink_tokens_use_quinary_spelling() -> None:
    """Use the corrected quinary spelling for the pink semantic role."""
    assert plot_theme.COLOR_QUINARY == COLOR_PALETTE["vivid_pink"]
    assert plot_theme.COLOR_QUINARY_LIGHT == COLOR_PALETTE["pale_orchid_pink"]
    assert plot_theme.COLOR_QUINARY_DARK == COLOR_PALETTE["dark_berry"]
    assert plot_theme.THEME_TOKENS["quinary"] == plot_theme.COLOR_QUINARY
    assert plot_theme.THEME_TOKENS["quinary_light"] == plot_theme.COLOR_QUINARY_LIGHT
    assert plot_theme.THEME_TOKENS["quinary_dark"] == plot_theme.COLOR_QUINARY_DARK
    assert not any("pernary" in key for key in plot_theme.THEME_TOKENS)
    assert not hasattr(plot_theme, "COLOR_PERNARY")


def test_theme_tokens_keep_roles_and_omit_unconsumed_aliases() -> None:
    """Keep the supported token roles without duplicate alias entries."""
    expected_tokens = {
        "bg",
        "surface",
        "surface_elevated",
        "border",
        "grid",
        "text",
        "text_bright",
        "text_muted",
        "text_subtle",
        "text_accent",
        "cosmic_bg",
        "cosmic_glow",
        "cosmic_border",
        "tooltip_bg",
        "tooltip_border",
        "glass_indigo",
        "glass_purple",
        "glass_violet",
        "glass_cyan",
        "glass_cyan_glow",
        "glass_blue",
        "glass_sky",
        "primary",
        "secondary",
        "tertiary",
        "quaternary",
        "quinary",
    }
    deleted_tokens = {
        "math",
        "eigen_cyan",
        "eigen_sky",
        "eigen_blue",
        "eigen_purple",
        *(f"eigen_node_{node}" for node in range(10)),
        "cyan_pure",
        "blue_vibrant",
        "blue_azure",
        "blue_sky_light",
        "purple_soft",
        "indigo_accent",
        "violet_deep",
        "pink_hot",
        "orange_bright",
        "orange_coral",
        "amber_warm",
        "accent_green",
        "accent_blue",
        "accent_magenta",
        "accent_amber",
    }

    assert expected_tokens.issubset(plot_theme.THEME_TOKENS)
    assert deleted_tokens.isdisjoint(plot_theme.THEME_TOKENS)


def test_added_palette_tokens_and_aurora_preset_match_reference_doc() -> None:
    """Verify canonical cosmic/accent additions and gradient catalog are documented."""
    additions = {
        "cosmic_center": "#0a0f1f",
        "cosmic_void": "#050812",
        "pure_black": "#000000",
        "ice_cyan": "#c8f8ff",
        "text_primary": "#f0f6fc",
        "text_subtle": "#6e7681",
        "accent_green": "#38fe52",
        "accent_blue": "#3881fe",
        "accent_magenta": "#fe38e4",
        "accent_amber": "#feb538",
    }
    for name, hex_value in additions.items():
        assert COLOR_PALETTE[name] == hex_value

    assert GRADIENT_PRESETS["aurora"] == ("#06b6d4", "#10b981", "#84cc16")

    reference = (Path(__file__).resolve().parents[2] / "docs" / "colors-and-gradients.md").read_text(
        encoding="utf-8"
    )
    assert len(COLOR_PALETTE) == 119
    assert "Complete Primitive Palette Table (119 tokens)" in reference
    for name, hex_value in additions.items():
        assert f"| `{name}` | `{hex_value}` |" in reference
    aurora_stops = " → ".join(f"`{color}`" for color in GRADIENT_PRESETS["aurora"])
    assert f"**`aurora`** | {aurora_stops}" in reference


def test_gradient_engine() -> None:
    """Verify multi_gradient output formatting, presets, and golden ratio proportioning."""
    assert len(GRADIENT_PRESETS) >= 6

    # 1. Test golden ratio stop positions
    stops_4 = compute_golden_ratio_stop_positions(4)
    assert len(stops_4) == 4
    assert stops_4[0] == 0.0
    assert stops_4[-1] == 1.0
    # Verify segment proportions decrease from left to right (blue -> purple -> pink)
    seg1 = stops_4[1] - stops_4[0]
    seg2 = stops_4[2] - stops_4[1]
    seg3 = stops_4[3] - stops_4[2]
    assert seg1 > seg2 > seg3
    assert abs((seg2 / seg1) - GOLDEN_RATIO_INVERSE) < 1e-6
    assert abs((seg3 / seg2) - GOLDEN_RATIO_INVERSE) < 1e-6

    # 2. Test multi_gradient with golden ratio scaling
    out = multi_gradient("Test Hello", GRADIENT_PRESETS["electric"], golden_ratio_scale=True)
    assert "\033[0m" in out
    assert len(out) > len("Test Hello")

    # 3. Test multi_gradient without golden ratio scaling
    out_linear = multi_gradient("Test Hello", GRADIENT_PRESETS["electric"], golden_ratio_scale=False)
    assert "\033[0m" in out_linear

    # Empty string handling
    assert multi_gradient("") == ""


def test_multi_gradient_golden_ratio_direction() -> None:
    """Verify Golden Ratio scaling can increase segment lengths left to right."""
    colors = ((0, 0, 0), (100, 0, 0), (100, 100, 0), (100, 100, 100))
    text = "x" * 101

    def rendered_colors(output: str) -> list[tuple[int, int, int]]:
        return [
            tuple(map(int, channels))
            for channels in re.findall(
                r"\033\[(?:1;)?38;2;(\d+);(\d+);(\d+)m", output
            )
        ]

    decreasing = rendered_colors(multi_gradient(text, colors, bold=False))
    increasing = rendered_colors(
        multi_gradient(
            text,
            colors,
            bold=False,
            golden_ratio_direction="increasing",
        )
    )

    assert len(increasing) == len(text)
    assert increasing[30] == (100, 35, 0)
    assert increasing[70] == (100, 100, 40)
    assert decreasing[30] == (60, 0, 0)
    assert decreasing[70] == (100, 65, 0)

    unscaled_increasing = multi_gradient(
        text,
        colors,
        bold=False,
        golden_ratio_scale=False,
        golden_ratio_direction="increasing",
    )
    unscaled_decreasing = multi_gradient(
        text,
        colors,
        bold=False,
        golden_ratio_scale=False,
        golden_ratio_direction="decreasing",
    )
    assert unscaled_increasing == unscaled_decreasing

    two_stops_increasing = multi_gradient(
        text, colors[:2], golden_ratio_direction="increasing"
    )
    two_stops_decreasing = multi_gradient(
        text, colors[:2], golden_ratio_direction="decreasing"
    )
    assert two_stops_increasing == two_stops_decreasing
    assert multi_gradient("x", colors, golden_ratio_direction="increasing").startswith(
        "\033[1;38;2;0;0;0mx"
    )
    assert multi_gradient("", golden_ratio_direction="increasing") == ""

    with pytest.raises(ValueError, match="at least two colors"):
        multi_gradient("x", colors[:1], golden_ratio_direction="increasing")

    with pytest.raises(ValueError, match="golden_ratio_direction"):
        multi_gradient("x", colors, golden_ratio_direction="sideways")


def test_cli_messaging() -> None:
    """Verify CLI messaging helpers run without exception."""
    cli_info("Testing info message")
    cli_success("Testing success message")
    cli_banner("TEST APP", "Test subtitle")


def test_plot_theme_rcparams() -> None:
    """Verify Matplotlib rcParams dictionary generation."""
    assert frontend_get_eigenscribe_rcparams is get_eigenscribe_rcparams
    rc = get_eigenscribe_rcparams(cosmic=False)
    assert isinstance(rc, dict)
    assert "figure.facecolor" in rc
    assert rc["figure.facecolor"] == "#0d1117"


def test_golden_ratio_gradient_and_smoke_test() -> None:
    """Verify golden ratio constants, gradient generation, rendering, and smoke tests."""
    assert abs(GOLDEN_RATIO - 1.618033988749895) < 1e-9
    assert abs(PHI - GOLDEN_RATIO) < 1e-9
    assert abs(GOLDEN_RATIO_INVERSE - (1.0 / GOLDEN_RATIO)) < 1e-9

    all_colors = list(COLOR_PALETTE.values())
    expected_len = round(len(all_colors) * GOLDEN_RATIO)
    samples = generate_golden_ratio_gradient(all_colors)
    assert len(samples) == expected_len
    for rgb in samples:
        assert len(rgb) == 3
        assert all(0 <= ch <= 255 for ch in rgb)

    rendered = render_golden_ratio_gradient(all_colors)
    assert "\033[38;2;" in rendered
    assert "\033[0m" in rendered

    # Interpolate RGB helper check
    mid_rgb = interpolate_rgb("#000000", "#ffffff", 0.5)
    assert mid_rgb == (128, 128, 128)

    # Smoke test execution
    assert run_colors_smoke_test() is True
