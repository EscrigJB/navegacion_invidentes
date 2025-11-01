# navegacion_invidentes/domain/entity/route.py
"""
Entidad: Route

Representa una ruta de navegación entre dos puntos (inicio y destino).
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
        waypoints (List[Location]): Puntos intermedios (opcional).
        distance (Distance): Distancia total de la ruta.
        estimated_time (float): Tiempo estimado en segundos.
        accessible (bool): Indica si la ruta es accesible (sin escaleras, con bordillos).
        name (str | None): Nombre personalizado (ej: "Casa a Trabajo").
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
        """
        Indica si la ruta es principalmente en interiores.
        
        Criterio: si el nombre contiene "interior", "indoor" o "edificio".
        """
        if not self.name:
            return False
        name_lower = self.name.lower()
        return any(keyword in name_lower for keyword in ("interior", "indoor", "edificio", "hospital", "centro"))

    def get_midpoint(self) -> Location:
        """
        Calcula un punto medio aproximado entre inicio y fin.
        
        Útil para búsquedas o visualización.
        
        Returns:
            Location: Punto medio (promedio de coordenadas).
        """
        lat = (self.start.latitude + self.end.latitude) / 2.0
        lon = (self.start.longitude + self.end.longitude) / 2.0
        return Location(latitude=lat, longitude=lon)

    def __str__(self) -> str:
        """
        Representación legible de la ruta.
        
        Returns:
            str: Descripción de la ruta.
        """
        minutos = self.estimated_time / 60
        nombre = self.name or f"Ruta {self.id}"
        return f"Ruta '{nombre}': {self.start} → {self.end}, {self.distance.meters:.0f}m, {minutos:.1f} min"

    def __repr__(self) -> str:
        return (f"Route(id={self.id}, start={self.start}, end={self.end}, "
                f"distance={self.distance}, estimated_time={self.estimated_time}s)")