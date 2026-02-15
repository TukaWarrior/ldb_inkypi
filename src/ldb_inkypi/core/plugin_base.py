# src/core/plugin_base.py

import json
from pathlib import Path

class BasePlugin:
    """
    Base class for all plugins.

    Plugins are responsible for providing display data and periodic updates.
    Settings are read from a JSON file in the plugin folder.
    Writing/updating settings is handled by the PluginService or web API.
    """

    name: str = "BasePlugin"
    settings_schema: list[dict] = []  # List of dicts describing plugin settings
    plugin_dir: Path = None
    settings_file: Path = None
    settings: dict = {}

    def __init__(self, plugin_dir: Path):
        self.plugin_dir = plugin_dir
        self.settings_file = plugin_dir / "settings.json"
        self.load_settings()

    def load_settings(self):
        """Load plugin settings from JSON, fallback to defaults from schema."""
        self.settings = {}
        if self.settings_file.exists():
            try:
                with open(self.settings_file, "r", encoding="utf-8") as f:
                    self.settings = json.load(f)
            except Exception:
                print(f"[{self.name}] Failed to read settings file, using defaults.")

        # Fill missing keys with defaults from schema
        for field in self.settings_schema:
            key = field["key"]
            if key not in self.settings:
                self.settings[key] = field.get("default")

    def get_setting(self, key, default=None):
        """Read a single setting value."""
        return self.settings.get(key, default)

    # Optional: keep these but mark as deprecated for plugins writing settings
    def set_setting(self, key, value):
        """Plugins should no longer write their own settings directly."""
        self.settings[key] = value
        self.save_settings()

    def save_settings(self):
        """Plugins should not call this directly; handled by PluginService."""
        self.settings_file.parent.mkdir(parents=True, exist_ok=True)
        with open(self.settings_file, "w", encoding="utf-8") as f:
            json.dump(self.settings, f, indent=4)

    # Abstract methods plugins must implement
    def update(self):
        """Update plugin state (called periodically)."""
        raise NotImplementedError()

    def get_display_data(self):
        """Return data to render on screen."""
        raise NotImplementedError()
