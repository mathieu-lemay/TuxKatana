import gi

gi.require_version("Gtk", "4.0")

import structlog
from gi.repository import GObject, Gtk
from structlog.stdlib import BoundLogger

from tuxkatana.widgets import BoxInner, ComboStore, Slider, Toggle

log: BoundLogger = structlog.get_logger()

from tuxkatana.lib import Effect, add_properties


@add_properties()
class Tmp(Effect, Gtk.Box):
    tmp_lvl = GObject.Property(type=int, default=0)
    tmp_lvl = GObject.Property(type=float, default=0.0)
    tmp_sw = GObject.Property(type=bool, default=False)
    pw_type = GObject.Property(type=str)
    pw_type_idx = GObject.Property(type=int, default=0)

    def __init__(self, ctrl, pprefx=""):
        super().__init__(ctrl, self.mapping, pprefx)
        self.set_orientation(Gtk.Orientation.VERTICAL)
        self.set_spacing(6)
        self.parent_prefix = pprefx

        box_ = BoxInner("")
        self.append(box_)

        self._lvl = Slider("", "normal", self, "_lvl")
        box_aw.append(self._lvl)

        self.filter_sw = Toggle("Low/Pass Band")
        self.bind_property(
            "tw_filt_sw",
            self.filter_sw,
            "active",
            GObject.BindingFlags.SYNC_CREATE | GObject.BindingFlags.BIDIRECTIONAL,
        )
        box_eff.append(self.filter_sw)

        self.types_list = ComboStore(self, self.types, self.prefix + "type_idx")
        box_sel.append(self.types_list)
