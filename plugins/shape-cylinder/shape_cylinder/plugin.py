from __future__ import annotations
from typing import Dict


class CylinderPlugin:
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


