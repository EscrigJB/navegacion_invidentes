"""
Evento emitido cuando se crea una nueva ruta de navegación.
"""
from dataclasses import dataclass
from datetime import datetime
from ..domain.entity.route import Route

@dataclass(frozen=True)
class RouteCreatedEvent:
    """
    Representa la creación de una ruta de navegación.
    
    Atributos:
        route (Route): La ruta creada.
        user_id (str): Identificador del usuario.
        timestamp (datetime): Momento de la creación.
    """
    route: Route
    user_id: str
    timestamp: datetime = datetime.now()

    def __str__(self) -> str:
        return f"[Ruta] Creada para {self.user_id}: {self.route.name or self.route.id}"
