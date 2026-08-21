"""
icon_system.py

Manages all animated device icons.
"""

import logging

from icon_loader import IconLoader
from icon_actor import IconActor

from constants import (
    ICON_SCALE_MULTIPLIERS,
)


class IconSystem:

    def __init__(self, layer, config, intensity):

        logging.debug(
            "Initializing icon system."
        )

        self.layer = layer
        self.config = config
        self.intensity = intensity

        self.icons = []

        self.width = 1920
        self.height = 1080

        loader = IconLoader(
            self.config.icon_set
        )

        icon_paths = loader.load_icons()

        logging.debug(
            "Creating %s icon actors.",
            len(icon_paths)
        )

        scale_multiplier = (
            ICON_SCALE_MULTIPLIERS.get(
                self.config.icon_set,
                1.0
            )
        )

        logging.debug(
            "Icon set: %s, scale multiplier: %s",
            self.config.icon_set,
            scale_multiplier
        )

        for path in icon_paths:

            icon = IconActor(
                path,
                layer,
                self.width,
                self.height,
                scale_multiplier
            )

            self.icons.append(
                icon
            )

        logging.info(
            "Icon system ready with %s icons.",
            len(self.icons)
        )


    def resize(
        self,
        width,
        height
    ):

        logging.debug(
            "Resizing icons: %sx%s",
            width,
            height
        )

        self.width = width
        self.height = height


    def update(
        self,
        delta
    ):

        for icon in self.icons:

            icon.update(
                delta,
                self.width,
                self.height,
                self.intensity
            )
