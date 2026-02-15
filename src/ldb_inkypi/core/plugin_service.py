# src/core/plugin_service.py
class PluginService:
    def __init__(self, repository):
        self.repo = repository

    def list_plugins(self) -> list[dict]:
        """Return a list of plugins with manifest + settings for API."""
        plugins_info = []
        for name, plugin in self.repo.get_all_plugins().items():
            manifest = plugin.load_manifest()
            settings = plugin.load_settings()
            plugins_info.append({
                "name": name,
                "manifest": manifest,
                "settings": settings
            })
        return plugins_info

    def get_plugin_settings(self, plugin_name: str) -> dict | None:
        plugin = self.repo.get_plugin(plugin_name)
        if plugin:
            return plugin.load_settings()
        return None

    def update_plugin_settings(self, plugin_name: str, new_settings: dict) -> bool:
        plugin = self.repo.get_plugin(plugin_name)
        if plugin:
            plugin.save_settings(new_settings)
            return True
        return False
