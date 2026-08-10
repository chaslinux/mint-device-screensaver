"""
icon_loader.py

Loads SVG icons from the selected icon set.

This module only handles locating icons.
Animation is handled elsewhere.
"""

import logging

from constants import (
    ICON_DIRECTORIES,
    ICON_SET_ADWAITA,
    ICON_SET_GNOME_COLORS,
)


ADWAITA_ICONS = [

    "audio-headphones.svg",
    "camera-web.svg",
    "computer.svg",
    "drive-harddisk.svg",
    "drive-removable-media.svg",
    "ebook-reader.svg",
    "input-gaming.svg",
    "input-keyboard.svg",
    "input-mouse.svg",
    "media-optical.svg",
    "microphone.svg",
    "video-display.svg",

]


GNOME_COLORS_ICONS = [

    "blender.svg",
    "bluetooth.svg",
    "geany.svg",
    "inkscape.svg",
    "internet-mail.svg",
    "python.svg",
    "scribus.svg",
    "seahorse.svg",
    "tomboy.svg",
    "utilities-system-monitor.svg",
    "vim.svg",
    "vlc.svg",

]


ICON_LISTS = {

    ICON_SET_ADWAITA: ADWAITA_ICONS,

    ICON_SET_GNOME_COLORS: GNOME_COLORS_ICONS,

}


class IconLoader:


    def __init__(self, icon_set=ICON_SET_ADWAITA):

        self.icon_set = icon_set

        self.icons = []


        logging.debug(
            "Icon loader initialized with icon set: %s",
            self.icon_set
        )



    def load_icons(self):

        """
        Finds all requested SVG files
        from the selected icon set.
        """

        if self.icon_set not in ICON_LISTS:

            logging.warning(
                "Unknown icon set: %s. Using Adwaita.",
                self.icon_set
            )

            self.icon_set = ICON_SET_ADWAITA


        icon_directory = ICON_DIRECTORIES[
            self.icon_set
        ]


        icon_list = ICON_LISTS[
            self.icon_set
        ]


        logging.debug(
            "Searching for icons in: %s",
            icon_directory
        )


        self.icons.clear()


        for filename in icon_list:

            path = icon_directory / filename


            if path.exists():

                logging.debug(
                    "Found icon: %s",
                    filename
                )


                self.icons.append(
                    path
                )


            else:

                logging.warning(
                    "Missing icon: %s",
                    path
                )


        logging.info(
            "Loaded %s icons from set '%s'.",
            len(self.icons),
            self.icon_set
        )


        return self.icons

