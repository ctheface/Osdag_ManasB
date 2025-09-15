import importlib
import subprocess
import sys
from typing import Dict, List
import logging


def load_plugins() -> Dict[str, object]:
    """Discover installed plugins by looking for known entry points.

    For demo purposes we import a fixed set if available. In a real system,
    this could use Python entry points/namespace packages.
    """
    registry: Dict[str, object] = {}
    candidates = [
        ("shape_cylinder.plugin", "CylinderPlugin"),
    ]
    for module_path, cls_name in candidates:
        try:
            module = importlib.import_module(module_path)
            plugin_cls = getattr(module, cls_name)
            plugin = plugin_cls()
            registry[getattr(plugin, "name")] = plugin
        except Exception as e:
            # Log failure to help debug environment issues
            logging.warning(f"Failed to load plugin {module_path}: {e}")
            continue
    return registry


def pip_install(sources: List[str]) -> None:
    if not sources:
        return
    cmd = [sys.executable, "-m", "pip", "install", *sources]
    subprocess.check_call(cmd)


def pip_uninstall(packages: List[str]) -> None:
    if not packages:
        return
    cmd = [sys.executable, "-m", "pip", "uninstall", "-y", *packages]
    subprocess.check_call(cmd)



