"""Tests for the generated theme definitions."""

from __future__ import annotations

import yaml

from saison_themes.const import SEASON_STANDARD, THEME_NAMES
from saison_themes.themes import (
    CARD_BORDER_DARK,
    CARD_BORDER_LIGHT,
    build_themes,
    render_themes_yaml,
)


def test_seasonal_themes_set_card_border_color_per_mode() -> None:
    """Every seasonal theme sets the card border explicitly in both modes."""
    themes = build_themes({})
    seasonal = {
        name: theme
        for name, theme in themes.items()
        if name != THEME_NAMES[SEASON_STANDARD]
    }
    assert seasonal
    for theme in seasonal.values():
        assert theme["modes"]["light"]["ha-card-border-color"] == CARD_BORDER_LIGHT
        assert theme["modes"]["dark"]["ha-card-border-color"] == CARD_BORDER_DARK


def test_rendered_yaml_round_trips() -> None:
    """The rendered file is valid YAML with the same content."""
    assert yaml.safe_load(render_themes_yaml({})) == build_themes({})
