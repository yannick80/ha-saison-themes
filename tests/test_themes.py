"""Tests for the generated theme definitions."""

from __future__ import annotations

import re

import yaml

from saison_themes.themes import RGBA_FIXES, build_themes, render_themes_yaml

HEX8 = re.compile(r"#[0-9a-fA-F]{8}\b|#[0-9a-fA-F]{4}\b")


def test_every_theme_sets_rgba_fixes_in_both_modes() -> None:
    """All themes, the standard one included, carry the rgba colors per mode."""
    themes = build_themes({})
    assert len(themes) > 1
    for name, theme in themes.items():
        for mode in ("light", "dark"):
            for key, value in RGBA_FIXES[mode].items():
                assert theme["modes"][mode][key] == value, (name, mode, key)


def test_fixes_cover_card_border_and_divider() -> None:
    """The colors seen opaque on the wall displays are all covered."""
    for mode in ("light", "dark"):
        assert {"ha-card-border-color", "divider-color", "outline-color"} <= set(
            RGBA_FIXES[mode]
        )


def test_no_hex_colors_with_alpha() -> None:
    """Transparent colors are never written as #RRGGBBAA or #RGBA."""
    assert not HEX8.search(render_themes_yaml({}))


def test_rendered_yaml_round_trips() -> None:
    """The rendered file is valid YAML with the same content."""
    assert yaml.safe_load(render_themes_yaml({})) == build_themes({})
