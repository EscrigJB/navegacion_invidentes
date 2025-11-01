# navegacion_invidentes/domain/valueobject/location.py
"""
Value Object: Location

Representa una ubicación geográfica mediante coordenadas GPS (latitud y longitud).
Es inmutable y se usa en rutas, obstáculos, eventos y servicios de ubicación.
"""

from dataclasses import dataclass
from typing import Dict, Any
import math

@dataclass(frozen=True)
class Location:
    """
    Objeto de valor que representa una ubicación con coordenadas GPS.
    
    Atributos:
        latitude (float): Latitud en grados decimales (ej: 40.4168)
        longitude (float): Longitud en grados decimales (ej: -3.7038)
    
    Características:
        - Inmutable (frozen=True)
        - Comparación por valor
        - Compatible con Event Sourcing y serialización
    """
    latitude: float
    longitude: float

    def __post_init__(self):
        """Valida que las coordenadas estén en rango."""
        if not (-90.0 <= self.latitude <= 90.0):
            raise ValueError(f"Latitud inválida: {self.latitude}. Debe estar entre -90 y 90.")
        if not (-180.0 <= self.longitude <= 180.0):
            raise ValueError(f"Longitud inválida: {self.longitude}. Debe estar entre -180 y 180.")

    def to_dict(self) -> Dict[str, float]:
        """
        Convierte la ubicación a un diccionario.
        
        Útil para serialización (JSON, eventos, logs).
        
        Returns:
            Dict[str, float]: Diccionario con claves 'latitude' y 'longitude'.
        """
        return {
            "latitude": self.latitude,
            "longitude": self.longitude
        }

    @classmethod
    def from_dict(cls, data: Dict[str, float]) -> 'Location':
        """
        Crea una ubicación desde un diccionario.
        
        Args:
            data (Dict[str, float]): Diccionario con 'latitude' y 'longitude'.
        
        Returns:
            Location: Nueva instancia.
        
        Raises:
            KeyError: Si faltan claves.
            ValueError: Si los valores no son válidos.
        """
        return cls(
            latitude=data["latitude"],
            longitude=data["longitude"]
        )

    def distance_to(self, other: 'Location') -> float:
        """
        Calcula la distancia en metros entre dos ubicaciones usando la fórmula de Haversine.
        
        Args:
            other (Location): Otra ubicación.
        
        Returns:
            float: Distancia en metros.
        """
        # Radio de la Tierra en metros
        R = 6371000
        
        lat1_rad = math.radians(self.latitude)
        lon1_rad = math.radians(self.longitude)
        lat2_rad = math.radians(other.latitude)
        lon2_rad = math.radians(other.longitude)
        
        dlat = lat2_rad - lat1_rad
        dlon = lon2_rad - lon1_rad
        
        a = (
            math.sin(dlat / 2) ** 2 +
            math.cos(lat1_rad) * math.cos(lat2_rad) * math.sin(dlon / 2) ** 2
        )
        c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
        
        return R * c

    def __str__(self) -> str:
        """
        Representación legible de la ubicación.
        
        Returns:
            str: Coordenadas formateadas.
        """
        return f"({self.latitude:.6f}, {self.longitude:.6f})"

    def __repr__(self) -> str:
        return f"Location(latitude={self.latitude}, longitude={self.longitude})"

    def __eq__(self, other) -> bool:
        if not isinstance(other, Location):
            return False
        # Consideramos iguales si están a menos de 1 metro
        return self.distance_to(other) < 1.0