import gi

gi.require_version("Gtk", "4.0")
from gi.repository import Gtk

import logging

import structlog
from structlog.stdlib import BoundLogger
log: BoundLogger = structlog.get_logger()


class BoxInner(Gtk.Box):
    def __init__(self, label="", h_box=False):
        orientation = Gtk.Orientation.VERTICAL
        super().__init__(orientation=orientation)

        self.get_style_context().add_class("inner")
        label = Gtk.Label(label=label)
        label.get_style_context().add_class("label-box")
        label.set_xalign(1.0)
        # label.set_margin_end(20)
        self.append(label)
        self.h_box = None

        if h_box:
            self.h_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL)
            self.append(self.h_box)
