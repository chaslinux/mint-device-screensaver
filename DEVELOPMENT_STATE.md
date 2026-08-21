# Development state - August 21 2026

## Current Development

Version: 0.10.6

Focus:
Papirus icon sets and release preparation.

Current v0.10.6 goals:

- Complete release preparation for Papirus icon sets.
- Verify Debian package dependencies.
- Verify installed settings application and icon set selection.
- Tag the v0.10.6 release.

Current features:

- Configurable mouse exit behaviour.
- Configurable background colour.
- Animated background colour transition.
- Floating SVG device icons.
- Particle background effects.
- Configurable particle count.
- Configurable particle style.
- Icon fade-in animation.
- Icon depth variation.
- Device-specific icon behaviours.
- Selectable Adwaita icon set.
- Selectable GNOME Colors icon set.
- Selectable Papirus Energy icon set.
- Selectable Papirus Cool icon set.
- Selectable Papirus Eclectic icon set.
- Persistent icon set configuration.
- D-Bus inhibition of the Cinnamon screensaver.
- Proper unlock return to the Cinnamon session.
- Cinnamon retains responsibility for authentication.

Package:

- Latest release:

  mint-device-screensaver_0.10.6_all.deb

- Build command:

  debian/build-deb.sh

Configuration:

- User configuration:

  ~/.config/mint-device-screensaver/config.ini

Logs:

- ~/.local/state/mint-device-screensaver/mint-device-screensaver.log

Dependencies:

- Python 3
- GTK 3
- Clutter
- Cogl
- Cairo
- librsvg
- Adwaita icon theme
- GNOME Colors icon theme
- Papirus icon theme

Icon sets:

- Adwaita
- GNOME Colors
- Papirus Energy
- Papirus Cool
- Papirus Eclectic

Release verification:

- Debian package builds successfully.
- Debian package installs successfully.
- Papirus icon theme is declared as a package dependency.
- All Papirus Energy icons load successfully.
- All Papirus Cool icons load successfully.
- All Papirus Eclectic icons load successfully.
- Icon set selection works in the GTK settings application.
- Icon set selection persists after saving and reopening settings.
- Papirus icons display correctly in the installed screensaver.

Next tasks:

- Tag the v0.10.6 release.
- Push the release commit and tag.

## Previous Release

Version: 0.10.5

Highlights:

- Added selectable Adwaita and GNOME Colors icon sets.
- Added icon set selection to the GTK settings application.
- Added icon scaling adjustments for different icon sets.
- Added GNOME Colors icon theme as a package dependency.
