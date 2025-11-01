# navegacion_invidentes/domain/valueobject/distance.py
from dataclasses import dataclass

@dataclass(frozen=True)
class Distance:
    meters: float

    def __str__(self) -> str:
        return f"{self.meters:.1f} m"