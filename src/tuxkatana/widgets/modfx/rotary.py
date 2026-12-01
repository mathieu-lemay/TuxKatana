import gi

gi.require_version("Gtk", "4.0")

import structlog
from gi.repository import GObject, Gtk
from structlog.stdlib import BoundLogger

from tuxkatana.widgets.box_inner import BoxInner
from tuxkatana.widgets.slider import Slider

log: BoundLogger = structlog.get_logger()

from tuxkatana.lib.effect import Effect
from tuxkatana.lib.set_mapping import add_properties


@add_properties()
class Rotary(Effect, Gtk.Box):
    ro_rate_lvl = GObject.Property(type=int, default=0)
    ro_dept_lvl = GObject.Property(type=int, default=0)
    ro_levl_lvl = GObject.Property(type=int, default=0)

    def __init__(self, ctrl, pprefx=""):
        super().__init__(ctrl, self.mapping, pprefx)
        self.set_orientation(Gtk.Orientation.VERTICAL)
        self.set_spacing(6)
        self.parent_prefix = pprefx

        box = BoxInner("Rotary")
        self.append(box)

        self.ro_rate = Slider("Rate", "normal", self, "ro_rate_lvl")
        box.append(self.ro_rate)

        self.ro_dept = Slider("Depth", "normal", self, "ro_dept_lvl")
        box.append(self.ro_dept)

        box = BoxInner("Level")
        self.append(box)

        self.ro_levl = Slider("Level", "normal", self, "ro_levl_lvl")
        box.append(self.ro_levl)
