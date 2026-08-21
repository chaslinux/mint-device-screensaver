"""
Global constants used throughout the project.
"""

from pathlib import Path


#
# Icon sets.
#

ICON_SET_ADWAITA = "adwaita"
ICON_SET_GNOME_COLORS = "gnome-colors"
ICON_SET_PAPIRUS_ENERGY = "papirus-energy"
ICON_SET_PAPIRUS_COOL = "papirus-cool"
ICON_SET_PAPIRUS_ECLECTIC = "papirus-eclectic"

DEFAULT_ICON_SET = ICON_SET_ADWAITA


ICON_DIRECTORIES = {

    ICON_SET_ADWAITA: Path(
        "/usr/share/icons/Adwaita/scalable/devices"
    ),

    ICON_SET_GNOME_COLORS: Path(
        "/usr/share/icons/gnome-colors-common/scalable/apps"
    ),

    ICON_SET_PAPIRUS_ENERGY: Path(
        "/usr/share/icons/Papirus/128x128/apps"
    ),

    ICON_SET_PAPIRUS_COOL: Path(
        "/usr/share/icons/Papirus/128x128/apps"
    ),

    ICON_SET_PAPIRUS_ECLECTIC: Path(
        "/usr/share/icons/Papirus/128x128/apps"
    ),

}


#
# Visual scale for each icon set.
#
# GNOME Colors icons contain more internal whitespace than
# the Adwaita device icons, so they need to be rendered larger
# to appear at approximately the same visual size.
#

ICON_SCALE_MULTIPLIERS = {

    ICON_SET_ADWAITA: 1.0,
    ICON_SET_GNOME_COLORS: 1.0,
    ICON_SET_PAPIRUS_ENERGY: 1.0,
    ICON_SET_PAPIRUS_COOL: 1.0,
    ICON_SET_PAPIRUS_ECLECTIC: 1.0,

}


FRAME_RATE = 60

BACKGROUND_COLOUR = (
    20,
    20,
    30
)

BACKGROUND_TRANSITION_START = 5.0

BACKGROUND_TRANSITION_DURATION = 15.0


#
# Alias used by configuration system.
#

BACKGROUND_COLOR = BACKGROUND_COLOUR


ANIMATION_SPEED = 1.0
ANIMATION_INTENSITY = 1.0

PARTICLE_COUNT = 180

PARTICLE_STYLE = "circle"


LOG_DIRECTORY = (
    Path.home()
    /
    ".local"
    /
    "state"
    /
    "mint-device-screensaver"
)


LOG_FILENAME = (
    LOG_DIRECTORY
    /
    "mint-device-screensaver.log"
)


WINDOW_TITLE = "Mint Device Screensaver"

EXIT_ON_MOUSE_MOVE = True
