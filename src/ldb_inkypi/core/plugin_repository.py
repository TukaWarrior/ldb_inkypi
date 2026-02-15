# src/core/plugin_repository.py
from pathlib import Path
from .plugin_manager import PluginManager
from src.ldb_inkypi.core.plugin_base import BasePlugin

class PluginRepository:
    """Repository to access plugin instances and their data."""

    def __init__(self, plugins_dir: Path):
        self.manager = PluginManager(plugins_dir)
        self.manager.discover_plugins()  # Loads all plugins

    def get_all_plugins(self) -> dict[str, BasePlugin]:
        """Return all loaded plugin instances."""
        return self.manager.plugins

    def get_plugin(self, name: str) -> BasePlugin | None:
        """Return a single plugin instance by name."""
        return self.manager.plugins.get(name)
