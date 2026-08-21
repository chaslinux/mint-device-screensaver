"""
Configuration loader.

Loads user configuration from:

    ~/.config/mint-device-screensaver/config.ini

If the file does not exist, a default configuration file is created.
"""

import configparser
import logging
from pathlib import Path

from constants import (
    EXIT_ON_MOUSE_MOVE,
    ANIMATION_SPEED,
    ANIMATION_INTENSITY,
    BACKGROUND_COLOR,
    PARTICLE_COUNT,
    PARTICLE_STYLE,
    DEFAULT_ICON_SET,
    ICON_SET_ADWAITA,
    ICON_SET_GNOME_COLORS,
    ICON_SET_PAPIRUS_ENERGY,
    ICON_SET_PAPIRUS_COOL,
    ICON_SET_PAPIRUS_ECLECTIC,
)


class Config:


    def __init__(self):

        logging.debug(
            "Initializing configuration."
        )


        self.exit_on_mouse_move = EXIT_ON_MOUSE_MOVE
        self.animation_speed = ANIMATION_SPEED
        self.animation_intensity = ANIMATION_INTENSITY
        self.background_color = BACKGROUND_COLOR
        self.particle_count = PARTICLE_COUNT
        self.particle_style = PARTICLE_STYLE
        self.icon_set = DEFAULT_ICON_SET


        self.create_default_config()

        self.load()



    def config_path(self):

        path = (
            Path.home()
            /
            ".config"
            /
            "mint-device-screensaver"
            /
            "config.ini"
        )


        logging.debug(
            "Config path: %s",
            path
        )


        return path



    def create_default_config(self):

        path = self.config_path()


        if path.exists():

            logging.debug(
                "Existing config found."
            )

            return


        logging.debug(
            "Creating default configuration."
        )


        path.parent.mkdir(
            parents=True,
            exist_ok=True
        )


        path.write_text(
            """# Mint Device Screensaver configuration

[general]
exit_on_mouse_move=true

[animation]
speed=1.0
intensity=1.0

[appearance]
background=#14141e
icon_set=adwaita

[particles]
count=180
style=circle
"""
        )


        logging.info(
            "Created default configuration: %s",
            path
        )



    def reset(self):

        path = self.config_path()


        logging.info(
            "Resetting configuration."
        )


        if path.exists():

            path.unlink()

            logging.debug(
                "Removed existing configuration."
            )


        self.create_default_config()

        self.load()



    def save(self):

        """
        Save current configuration values.
        """

        path = self.config_path()


        logging.info(
            "Saving configuration."
        )


        path.parent.mkdir(
            parents=True,
            exist_ok=True
        )


        parser = configparser.ConfigParser()


        parser["general"] = {
            "exit_on_mouse_move": str(
                self.exit_on_mouse_move
            )
        }


        parser["animation"] = {
            "speed": str(
                self.animation_speed
            ),
            "intensity": str(
                self.animation_intensity
            )
        }

        parser["appearance"] = {
            "background": "#{:02x}{:02x}{:02x}".format(
                *self.background_color
            ),
            "icon_set": self.icon_set,
        }


        parser["particles"] = {
            "count": str(
                self.particle_count
            ),
            "style": self.particle_style
        }


        with path.open("w") as file:

            parser.write(file)


        logging.info(
            "Configuration saved: %s",
            path
        )



    def load(self):

        path = self.config_path()


        if not path.exists():

            logging.warning(
                "Configuration file missing: %s",
                path
            )

            return


        logging.debug(
            "Loading configuration."
        )


        parser = configparser.ConfigParser()


        try:

            parser.read(path)

            if parser.has_option(
                "general",
                "exit_on_mouse_move"
            ):

                self.exit_on_mouse_move = (
                    parser.getboolean(
                        "general",
                        "exit_on_mouse_move"
                    )
                )

            if parser.has_option(
                "animation",
                "speed"
            ):

                self.animation_speed = (
                    parser.getfloat(
                        "animation",
                        "speed"
                    )
                )

            if parser.has_option(
                "animation",
                "intensity"
            ):

                self.animation_intensity = (
                    parser.getfloat(
                        "animation",
                        "intensity"
                    )
                )

            if parser.has_option(
                "particles",
                "count"
            ):

                self.particle_count = (
                    parser.getint(
                        "particles",
                        "count"
                    )
                )



            if parser.has_option(
                "particles",
                "style"
            ):

                self.particle_style = (
                    parser.get(
                        "particles",
                        "style"
                    )
                )



            if parser.has_option(
                "appearance",
                "background"
            ):

                self.background_color = (
                    self.parse_color(
                        parser.get(
                            "appearance",
                            "background"
                        )
                    )
                )



            if parser.has_option(
                "appearance",
                "icon_set"
            ):

                selected_icon_set = parser.get(
                    "appearance",
                    "icon_set"
                )


                if selected_icon_set in (
                    ICON_SET_ADWAITA,
                    ICON_SET_GNOME_COLORS,
                    ICON_SET_PAPIRUS_ENERGY,
                    ICON_SET_PAPIRUS_COOL,
                    ICON_SET_PAPIRUS_ECLECTIC
                ):

                    self.icon_set = selected_icon_set

                else:

                    logging.warning(
                        "Invalid icon set: %s. Using default.",
                        selected_icon_set
                    )

                    self.icon_set = DEFAULT_ICON_SET


            logging.debug(
                "Configuration loaded: exit_on_mouse_move=%s speed=%s background=%s particles=%s style=%s icon_set=%s",
                self.exit_on_mouse_move,
                self.animation_speed,
                self.background_color,
                self.particle_count,
                self.particle_style,
                self.icon_set
            )


        except (
            configparser.Error,
            ValueError
        ):

            logging.exception(
                "Invalid configuration. Using defaults."
            )



    def parse_color(self, value):

        """
        Convert #RRGGBB into RGB values.
        """

        value = (
            value
            .strip()
            .lstrip("#")
        )


        if len(value) != 6:

            logging.warning(
                "Invalid color value: %s",
                value
            )

            return BACKGROUND_COLOR


        try:

            return (
                int(value[0:2], 16),
                int(value[2:4], 16),
                int(value[4:6], 16),
            )


        except ValueError:

            logging.warning(
                "Invalid color value: %s",
                value
            )

            return BACKGROUND_COLOR

