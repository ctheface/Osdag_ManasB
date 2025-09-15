from __future__ import annotations
from dataclasses import dataclass
from typing import Dict, Protocol, runtime_checkable


@runtime_checkable
class ShapePlugin(Protocol):
    @property
    def name(self) -> str: ...

    def calculate_volume(self, **parameters: float) -> float: ...

    def calculate_surface_area(self, **parameters: float) -> float: ...

    def generate_cad_data(self, **parameters: float) -> Dict:
        """Return a JSON-serializable dict describing geometry (simple for demo)."""

    def get_parameters(self) -> Dict[str, str]:
        """Return parameter schema mapping (key -> description)."""


@dataclass
class RectangularPrismPlugin:
    @property
    def name(self) -> str:
        return "rectangular"

    def calculate_volume(self, **p: float) -> float:
        return float(p.get("length", 0) * p.get("width", 0) * p.get("height", 0))

    def calculate_surface_area(self, **p: float) -> float:
        l, w, h = p.get("length", 0), p.get("width", 0), p.get("height", 0)
        return float(2 * (l*w + w*h + l*h))

    def generate_cad_data(self, **p: float) -> Dict:
        return {"type": "box", "length": p.get("length", 0), "width": p.get("width", 0), "height": p.get("height", 0)}

    def get_parameters(self) -> Dict[str, str]:
        return {"length": "Length", "width": "Width", "height": "Height"}


class CylinderPrismPlugin:
    @property
    def name(self) -> str:
        return "cylinder"

    def calculate_volume(self, **p: float) -> float:
        import math
        r = float(p.get("radius", 0))
        h = float(p.get("height", 0))
        return math.pi * r * r * h

    def calculate_surface_area(self, **p: float) -> float:
        import math
        r = float(p.get("radius", 0))
        h = float(p.get("height", 0))
        return 2 * math.pi * r * (r + h)

    def generate_cad_data(self, **p: float) -> Dict:
        return {"type": "cylinder", "radius": p.get("radius", 0), "height": p.get("height", 0)}

    def get_parameters(self) -> Dict[str, str]:
        return {"radius": "Radius", "height": "Height"}

