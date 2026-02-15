# src/ldb_inkypi/api/plugin_routes.py
from fastapi import APIRouter, HTTPException
from pathlib import Path
from src.ldb_inkypi.core.plugin_repository import PluginRepository
from src.ldb_inkypi.core.plugin_service import PluginService

router = APIRouter()

plugins_dir = Path(__file__).parent.parent.parent / "plugins"
repository = PluginRepository(plugins_dir)
service = PluginService(repository)

@router.get("/plugins")
def get_plugins():
    """Return all plugins with their manifest + settings"""
    return service.list_plugins()

@router.get("/plugins/{plugin_name}/settings")
def get_plugin_settings(plugin_name: str):
    settings = service.get_plugin_settings(plugin_name)
    if settings is None:
        raise HTTPException(status_code=404, detail="Plugin not found")
    return settings

@router.post("/plugins/{plugin_name}/settings")
def update_plugin_settings(plugin_name: str, new_settings: dict):
    success = service.update_plugin_settings(plugin_name, new_settings)
    if not success:
        raise HTTPException(status_code=404, detail="Plugin not found")
    return {"status": "ok"}
