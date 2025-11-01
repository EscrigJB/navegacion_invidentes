"""
Representa un obstáculo detectado en el entorno del usuario.
Es una entidad inmutable que contiene información sobre tipo, distancia y dirección.
"""

from dataclasses import dataclass
from domain.valueobject.distance import Distance
from domain.valueobject.direction import Direction


@dataclass(frozen=True)
class Obstacle:
    """
    Entidad que representa un obstáculo en el entorno del usuario.
    
    Atributos:
        id (str): Identificador único del obstáculo.
        type (str): Tipo de obstáculo (ej: "curb", "person", "vehicle").
        distance (Distance): Distancia al obstáculo.
        direction (Direction): Dirección relativa (izquierda, derecha, frente).
        is_moving (bool): Indica si el obstáculo está en movimiento.
        height (float | None): Altura en metros (útil para escalones).
    """
    id: str
    type: str
    distance: Distance
    direction: Direction
    is_moving: bool = False
    height: float = None

    def is_critical(self, threshold: float = 3.0) -> bool:
        """
        Determina si el obstáculo es crítico (demasiado cerca del usuario).
        
        Args:
            threshold (float): Distancia máxima para considerar un obstáculo crítico.
        
        Returns:
            bool: True si el obstáculo está dentro del umbral.
        """
        return self.distance.meters <= threshold

    def __str__(self) -> str:
        movimiento = "móvil" if self.is_moving else "estático"
        return f"Obstáculo {self.type} a {self.distance.meters:.1f}m ({self.direction.value}) - {movimiento}"
