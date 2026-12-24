# Changelog

## 1.1.0

- All themes, including the standard theme: dashboards in the sections view get tighter gaps. The space between the columns and at the sides shrinks from 32 px to 8 px, the space between the rows and at the top from 24 px to 8 px, so the columns become wider. On phones the sides were 8 px already; there only the space between the sections changes.

## 1.0.4

- All themes, including the standard theme: divider, outline and shadow colors set as rgba(). Home Assistant ships these as 8-digit hex colors, whose transparency the WebView on Shelly Wall Displays (X2i, XL) ignores, so dividers and outlines showed up opaque. Values are Home Assistant's own defaults; other devices look the same as before.

## 1.0.3

- Seasonal themes: card border color set explicitly as rgba() for light and dark mode, so cards on Shelly Wall Displays no longer get a bright white frame; elsewhere nothing changes visually.

## 1.0.2

- Christmas background: dark hill instead of the large white snow field, which looked harsh on small wall displays; the trees now carry red and gold baubles and a small star.

## 1.0.1

- License: copyright holder written as full name.
- Integration icon: Home Assistant shows it under Devices & services instead of a placeholder.
- Repository: tests for the date logic (Easter, periods across the new year, 29 February, priorities) and ruff in CI.

## 1.0.0

- Initial release: seasonal themes for Halloween, Christmas, New Year's Eve, Easter and birthdays plus a standard theme, switched automatically by configurable periods.
