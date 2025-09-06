"""
Evento emitido cuando se graba una ruta manual.
"""
from dataclasses import dataclass
from datetime import datetime

@dataclass(frozen=True)
class TrainingRouteRecordedEvent:
    """
    Confirma que una ruta ha sido grabada por el usuario.
    
    Atributos:
        route_name (str): Nombre de la ruta.
        duration (float): Duración en segundos.
        waypoints_count (int): Número de puntos grabados.
        timestamp (datetime): Momento de grabación.
    """
    route_name: str
    duration: float
    waypoints_count: int
    timestamp: datetime = datetime.now()

    def __str__(self) -> str:
        return f"[Entrenamiento] Ruta grabada: {self.route_name} ({self.waypoints_count} puntos)"
