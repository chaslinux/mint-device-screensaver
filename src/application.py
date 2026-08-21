"""
application.py

Main application controller.
"""

import logging

from giimports import Gio
from giimports import GLib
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
        # Cinnamon screensaver inhibition.
        #
        # The D-Bus connection must remain alive while the
        # inhibition is active. Cinnamon automatically removes
        # the inhibition if this connection disappears.
        #

        self.screensaver_bus = None

        self.screensaver_proxy = None

        self.screensaver_inhibit_cookie = None



    def inhibit_cinnamon_screensaver(self):

        logging.debug(
            "Connecting to Cinnamon session manager."
        )


        self.screensaver_bus = (
            Gio.bus_get_sync(
                Gio.BusType.SESSION,
                None
            )
        )


        self.screensaver_proxy = (
            Gio.DBusProxy.new_sync(
                self.screensaver_bus,
                Gio.DBusProxyFlags.NONE,
                None,
                "org.gnome.SessionManager",
                "/org/gnome/SessionManager",
                "org.gnome.SessionManager",
                None
            )
        )


        logging.debug(
            "Requesting Cinnamon screensaver inhibition."
        )


        result = self.screensaver_proxy.call_sync(
            "Inhibit",
            GLib.Variant(
                "(susu)",
                (
                    "mint-device-screensaver",
                    0,
                    "Mint Device Screensaver is running",
                    8,
                ),
            ),
            Gio.DBusCallFlags.NONE,
            -1,
            None
        )


        self.screensaver_inhibit_cookie = (
            result.unpack()[0]
        )


        logging.debug(
            "Cinnamon screensaver inhibited. Cookie: %s",
            self.screensaver_inhibit_cookie
        )



    def release_cinnamon_screensaver_inhibition(self):

        if self.screensaver_inhibit_cookie is None:

            return


        logging.debug(
            "Releasing Cinnamon screensaver inhibition. "
            "Cookie: %s",
            self.screensaver_inhibit_cookie
        )


        try:

            self.screensaver_proxy.call_sync(
                "Uninhibit",
                GLib.Variant(
                    "(u)",
                    (
                        self.screensaver_inhibit_cookie,
                    ),
                ),
                Gio.DBusCallFlags.NONE,
                -1,
                None
            )


            logging.debug(
                "Cinnamon screensaver inhibition released."
            )

        except Exception:

            logging.exception(
                "Failed to release Cinnamon screensaver inhibition."
            )

        finally:

            self.screensaver_inhibit_cookie = None

            self.screensaver_proxy = None

            self.screensaver_bus = None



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

            self.release_cinnamon_screensaver_inhibition()

