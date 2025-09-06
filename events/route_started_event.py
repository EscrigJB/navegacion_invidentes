"""
Evento emitido cuando el usuario comienza a seguir una ruta.
"""
from dataclasses import dataclass
from datetime import datetime

@dataclass(frozen=True)
class RouteStartedEvent:
    """
    Indica que el usuario ha iniciado una ruta.
    
    Atributos:
        route_id (str): Identificador de la ruta.
        user_id (str): Identificador del usuario.
        start_location (dict): Coordenadas de inicio.
        timestamp (datetime): Momento de inicio.
    """
    route_id: str
    user_id: str
    start_location: dict
    timestamp: datetime = datetime.now()

    def __str__(self) -> str:
        return f"[Inicio] Usuario {self.user_id} inició ruta {self.route_id}"
