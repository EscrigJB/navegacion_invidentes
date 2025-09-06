"""
Representa una ubicación geográfica mediante coordenadas GPS.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Location:
    """
    Objeto de valor que representa una ubicación con coordenadas GPS.
    
    Atributos:
        latitude (float): Latitud en grados decimales.
        longitude (float): Longitud en grados decimales.
    """
    latitude: float
    longitude: float

    def __str__(self) -> str:
        return f"({self.latitude:.6f}, {self.longitude:.6f})"
