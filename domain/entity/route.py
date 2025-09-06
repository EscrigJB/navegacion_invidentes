"""
Representa una ruta de navegación entre dos puntos.
Puede ser generada por GPS, beacons, Navilens o grabada manualmente.
"""

from dataclasses import dataclass
from typing import List
from ..valueobject.location import Location
from ..valueobject.distance import Distance


@dataclass(frozen=True)
class Route:
    """
    Entidad que representa una ruta de navegación.
    
    Atributos:
        id (str): Identificador único de la ruta.
        start (Location): Punto de inicio.
        end (Location): Punto de destino.
        waypoints (List[Location]): Puntos intermedios.
        distance (Distance): Distancia total de la ruta.
        estimated_time (float): Tiempo estimado en segundos.
        accessible (bool): Indica si la ruta es accesible (sin escaleras, con bordillos).
        name (str | None): Nombre personalizado (ej: "Casa a Hospital").
    """
    id: str
    start: Location
    end: Location
    waypoints: List[Location]
    distance: Distance
    estimated_time: float
    accessible: bool = True
    name: str = None

    def total_waypoints(self) -> int:
        """Devuelve el número de puntos intermedios en la ruta."""
        return len(self.waypoints)

    def is_indoor(self) -> bool:
        """Indica si la ruta es principalmente en interiores."""
        return self.name and ("interior" in self.name.lower() or "indoor" in self.name.lower())

    def __str__(self) -> str:
        minutos = self.estimated_time / 60
        return f"Ruta '{self.name or self.id}': {self.start} → {self.end}, {self.distance.meters:.0f}m, {minutos:.1f} min"
