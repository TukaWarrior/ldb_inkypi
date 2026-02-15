# src/core/plugin_manager.py

import importlib.util
import json
from pathlib import Path
from src.ldb_inkypi.core.plugin_base import BasePlugin


class PluginManager:
    def __init__(self, plugins_dir: Path):
        """
        :param plugins_dir: Path to the folder containing plugin folders
        """
        self.plugins_dir = plugins_dir
        self.plugins: dict[str, BasePlugin] = {}

    def discover_plugins(self):
        """Scan plugins directory and load all plugins."""
        for plugin_path in self.plugins_dir.iterdir():
            if plugin_path.is_dir() and (plugin_path / "plugin.py").exists():
                self.register_plugin(plugin_path)

    def register_plugin(self, plugin_path: Path):
        """Load a single plugin with its settings and manifest."""
        module_name = plugin_path.name
        plugin_file = plugin_path / "plugin.py"
        manifest_file = plugin_path / "manifest.json"
        settings_file = plugin_path / "settings.json"

        # Load manifest.json
        manifest = {}
        if manifest_file.exists():
            with open(manifest_file, "r", encoding="utf-8") as f:
                manifest = json.load(f)

        # Load settings.json
        settings = {}
        if settings_file.exists():
            with open(settings_file, "r", encoding="utf-8") as f:
                settings = json.load(f)

        # Dynamically import plugin.py
        spec = importlib.util.spec_from_file_location(module_name, plugin_file)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)

        # Find subclass of BasePlugin
        plugin_class = None
        for attr_name in dir(module):
            attr = getattr(module, attr_name)
            if isinstance(attr, type) and issubclass(attr, BasePlugin) and attr is not BasePlugin:
                plugin_class = attr
                break

        if not plugin_class:
            print(f"[PluginManager] No plugin class found in {module_name}")
            return

        # Instantiate plugin
        instance = plugin_class(settings=settings)
        instance.plugin_path = plugin_path
        self.plugins[module_name] = instance
        print(f"[PluginManager] Registered plugin: {instance.name}")

    def get_all_plugins(self) -> dict[str, BasePlugin]:
        """Return all loaded plugin instances."""
        return self.plugins

    def get_plugin_instance(self, name: str):
        """Return the plugin instance by folder name, or None if not loaded."""
        return self.plugins.get(name)
