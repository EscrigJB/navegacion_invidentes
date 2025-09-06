"""
Representa una distancia en metros.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Distance:
    """
    Objeto de valor que representa una distancia.
    
    Atributos:
        meters (float): Distancia en metros.
    """
    meters: float

    def __str__(self) -> str:
        return f"{self.meters:.1f} m"
