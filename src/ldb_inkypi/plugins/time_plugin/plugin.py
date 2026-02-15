# src/plugins/time_plugin/plugin.py
from core.plugin_base import BasePlugin
from datetime import datetime

class TimePlugin(BasePlugin):
    name = "Time Plugin"

    def update(self):
        """Called periodically by scheduler."""
        pass

    def get_display_data(self):
        now = datetime.now()
        fmt = "%I:%M:%S %p" if self.settings.get("hour_format") == "12h" else "%H:%M:%S"
        if not self.settings.get("show_seconds"):
            fmt = fmt.replace(":%S", "")
        return now.strftime(fmt)
