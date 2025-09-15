from typing import Dict, Any
from rest_framework import viewsets, status
from rest_framework.decorators import action, api_view
from rest_framework.response import Response

from .models import Prism
from .serializers import PrismSerializer
from .plugin_interface import RectangularPrismPlugin, CylinderPrismPlugin
from .plugin_loader import load_plugins, pip_install


# Built-in registry now includes cylinder by default to ensure it's always
# available. Dynamic loading will override this if a plugin is installed.
PLUGIN_REGISTRY: Dict[str, object] = {
    "rectangular": RectangularPrismPlugin(),
    "cylinder": CylinderPrismPlugin(),
}


def refresh_dynamic_plugins() -> None:
    dynamic = load_plugins()
    PLUGIN_REGISTRY.update(dynamic)


class PrismViewSet(viewsets.ModelViewSet):
    queryset = Prism.objects.all().order_by("-updated_at")
    serializer_class = PrismSerializer

    @action(detail=True, methods=["get"], url_path="compute")
    def compute(self, request, pk=None):
        prism = self.get_object()
        refresh_dynamic_plugins()
        plugin = PLUGIN_REGISTRY.get(prism.shape)
        if not plugin:
            return Response({"detail": "Plugin not found"}, status=status.HTTP_404_NOT_FOUND)
        params = {
            "length": prism.length,
            "width": prism.width,
            "height": prism.height,
            "radius": prism.radius,
        }
        data = {
            "volume": plugin.calculate_volume(**params),
            "surface_area": plugin.calculate_surface_area(**params),
        }
        return Response(data)

    @action(detail=True, methods=["get"], url_path="cad")
    def cad(self, request, pk=None):
        prism = self.get_object()
        refresh_dynamic_plugins()
        plugin = PLUGIN_REGISTRY.get(prism.shape)
        if not plugin:
            return Response({"detail": "Plugin not found"}, status=status.HTTP_404_NOT_FOUND)
        params = {
            "length": prism.length,
            "width": prism.width,
            "height": prism.height,
            "radius": prism.radius,
        }
        return Response(plugin.generate_cad_data(**params))

    @action(detail=False, methods=["get"], url_path="plugins")
    def plugins(self, request):
        refresh_dynamic_plugins()
        available: Dict[str, Dict[str, Any]] = {}
        for name, plugin in PLUGIN_REGISTRY.items():
            try:
                params = plugin.get_parameters()
            except Exception:
                params = {}
            available[name] = {"name": name, "parameters": params}
        return Response({"plugins": available})

    @action(detail=False, methods=["post"], url_path="plugins/install")
    def install_plugin(self, request):
        source = request.data.get("source")
        repo_url = request.data.get("repo_url")
        if not source and not repo_url:
            return Response({"detail": "'source' or 'repo_url' is required"}, status=400)
        if not source and repo_url:
            normalized = repo_url.strip()
            if not (normalized.startswith("git+") or normalized.endswith(".git")):
                normalized = "git+" + normalized
            source = normalized
        try:
            pip_install([source])
            refresh_dynamic_plugins()
            return Response({"detail": "installed", "source": source})
        except Exception as exc:
            return Response({"detail": str(exc)}, status=500)



@api_view(["GET"])
def compute_on_the_fly(request):
    shape = request.query_params.get("shape", "rectangular")
    refresh_dynamic_plugins()
    plugin = PLUGIN_REGISTRY.get(shape)
    if not plugin:
        return Response({"detail": "Plugin not found"}, status=404)
    # Extract numbers
    def num(key):
        try:
            return float(request.query_params.get(key, 0))
        except Exception:
            return 0.0

    params = {
        "length": num("length"),
        "width": num("width"),
        "height": num("height"),
        "radius": num("radius"),
    }
    return Response({
        "volume": plugin.calculate_volume(**params),
        "surface_area": plugin.calculate_surface_area(**params),
    })


