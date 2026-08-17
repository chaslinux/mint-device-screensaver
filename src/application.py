"""
application.py

Main application controller.
"""

import logging
import subprocess

from giimports import Gtk

from config import Config
from utils import setup_logging
from stage import ScreenSaverWindow


class Application:


    def __init__(self, debug=False):

        self.debug = debug


        setup_logging(
            self.debug
        )


        logging.debug(
            "Creating configuration."
        )


        self.config = Config()


        self.window = None


        #
        # Original Cinnamon idle-delay.
        #
        # This is saved when the screensaver starts and restored
        # when the screensaver exits.
        #

        self.original_idle_delay = None



    def get_idle_delay(self):

        result = subprocess.check_output(
            [
                "gsettings",
                "get",
                "org.cinnamon.desktop.session",
                "idle-delay"
            ],
            text=True
        ).strip()


        return int(
            result.split()[-1]
        )



    def set_idle_delay(self, value):

        subprocess.run(
            [
                "gsettings",
                "set",
                "org.cinnamon.desktop.session",
                "idle-delay",
                str(value)
            ],
            check=True
        )



    def inhibit_cinnamon_screensaver(self):

        logging.debug(
            "Reading Cinnamon idle-delay."
        )


        self.original_idle_delay = (
            self.get_idle_delay()
        )


        logging.debug(
            "Original Cinnamon idle-delay: %s",
            self.original_idle_delay
        )


        self.set_idle_delay(
            0
        )


        logging.debug(
            "Cinnamon idle-delay disabled."
        )



    def restore_cinnamon_screensaver(self):

        if self.original_idle_delay is None:

            return


        logging.debug(
            "Restoring Cinnamon idle-delay: %s",
            self.original_idle_delay
        )


        try:

            self.set_idle_delay(
                self.original_idle_delay
            )

            logging.debug(
                "Cinnamon idle-delay restored."
            )

        except Exception:

            logging.exception(
                "Failed to restore Cinnamon idle-delay."
            )

        finally:

            self.original_idle_delay = None



    def run(self):

        try:

            self.inhibit_cinnamon_screensaver()


            logging.debug(
                "Creating screensaver window."
            )


            self.window = ScreenSaverWindow(
                self
            )


            self.window.show_all()


            logging.debug(
                "Starting GTK main loop."
            )


            Gtk.main()


        finally:

            self.restore_cinnamon_screensaver()

