import structlog
from gi.repository import GLib
from structlog.stdlib import BoundLogger

log: BoundLogger = structlog.get_logger()


class AntiFlood:
    def __init__(self, *args, delay_ms=100, **kwargs):
        super().__init__(*args, **kwargs)
        self._pending_value = None
        self._flush_id = None
        self._delay_ms = delay_ms

    def schedule_value(self, value):
        """Appelée quand la valeur change trop vite."""
        self._pending_value = value
        if self._flush_id is None:
            self._flush_id = GLib.timeout_add(self._delay_ms, self._flush)

    def _flush(self):
        if self._pending_value is not None:
            self.emit("delayed-value", self._pending_value)
            self._pending_value = None
        self._flush_id = None
        return False
