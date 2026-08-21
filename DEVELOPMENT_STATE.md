# Development state - August 21 2026

## Current Development

Version: 0.10.7

Focus:
Animation intensity and release preparation.

Current v0.10.7 goals:

- Complete release preparation for animation intensity.
- Verify animation intensity in the settings application.
- Verify animation intensity persists after saving and reopening settings.
- Verify particle and icon animations respond correctly to intensity changes.
- Verify higher intensity values do not cause rendering errors.
- Build and install the Debian package.
- Complete final release verification.
- Tag the v0.10.7 release.

Current features:

- Configurable mouse exit behaviour.
- Configurable background colour.
- Animated background colour transition.
- Floating SVG device icons.
- Particle background effects.
- Configurable animation speed.
- Configurable animation intensity.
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
- Persistent animation settings.
- Persistent icon set configuration.
- D-Bus inhibition of the Cinnamon screensaver.
- Proper unlock return to the Cinnamon session.
- Cinnamon retains responsibility for authentication.

Package:

- Target release:

  mint-device-screensaver_0.10.7_all.deb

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

- All Papirus Energy icons load successfully.
- All Papirus Cool icons load successfully.
- All Papirus Eclectic icons load successfully.
- Icon set selection works in the GTK settings application.
- Source compiles successfully.
- git diff --check passes.
- Animation intensity defaults to 1.0.
- Animation intensity can be adjusted from 0.25 to 2.0.
- Animation intensity persists after saving and reopening settings.
- Particle animation responds correctly to intensity changes.
- Icon animation responds correctly to intensity changes.
- Higher intensity values do not produce particle opacity errors.
- Debian package builds successfully.
- Debian package installs successfully.
- Installed settings application launches successfully.
- Installed screensaver launches successfully.
- Papirus icon theme is declared as a package dependency.
- Icon set selection persists after saving and reopening settings.
- Papirus icons display correctly in the installed screensaver.

Next tasks:

- Build the 0.10.7 Debian package.
- Install and test the package.
- Complete final release verification.
- Commit the release preparation changes.
- Tag the v0.10.7 release.
- Push the release commit and tag.

## Previous Release

Version: 0.10.5

Highlights:

- Added selectable Adwaita and GNOME Colors icon sets.
- Added icon set selection to the GTK settings application.
- Added icon scaling adjustments for different icon sets.
- Added GNOME Colors icon theme as a package dependency.
