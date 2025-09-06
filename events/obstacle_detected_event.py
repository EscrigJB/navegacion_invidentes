"""
Evento emitido cuando se detecta un obstáculo en el entorno.
"""
from dataclasses import dataclass
from datetime import datetime
from ..domain.entity.obstacle import Obstacle

@dataclass(frozen=True)
class ObstacleDetectedEvent:
    """
    Se genera cuando un sensor detecta un obstáculo cercano.
    
    Atributos:
        obstacle (Obstacle): El obstáculo detectado.
        timestamp (datetime): Momento de la detección.
        sensor_source (str): Tipo de sensor (LiDAR, ToF, ultrasonido).
    """
    obstacle: Obstacle
    timestamp: datetime = datetime.now()
    sensor_source: str = "unknown"

    def __str__(self) -> str:
        return (f"[Obstáculo] {self.obstacle.type} a {self.obstacle.distance.meters:.1f}m "
                f"({self.obstacle.direction.value}) - {self.timestamp.strftime('%H:%M:%S')}")
