"""
Consulta para obtener la ruta actual del usuario.
"""

from dataclasses import dataclass

@dataclass
class GetCurrentRouteQuery:
    """
    Consulta que solicita información sobre la ruta en curso.
    
    Atributos:
        user_id (str): Identificador del usuario.
        include_waypoints (bool): Si se incluyen puntos intermedios.
    """
    user_id: str
    include_waypoints: bool = True

    def __str__(self) -> str:
        return f"Consulta: Ruta actual para {self.user_id}"
