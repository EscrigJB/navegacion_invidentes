"""
Servicio que maneja consultas sobre la navegación.
Implementa la lógica de CQRS (Query).
"""

from dataclasses import dataclass
from application.queries.get_current_route_query import GetCurrentRouteQuery
from domain.entity.route import Route

@dataclass
class NavigationQueryService:
    """
    Servicio para responder consultas de navegación.
    
    No modifica el estado, solo lo consulta.
    """
    def handle(self, query: GetCurrentRouteQuery) -> Route:
        """
        Devuelve la ruta actual del usuario.
        
        Args:
            query (GetCurrentRouteQuery): Consulta recibida.
        
        Returns:
            Route: Ruta actual (simulada).
        """
        from domain.entity.location import Location
        from domain.valueobject.distance import Distance

        # Simulación de ruta
        route = Route(
            id="R001",
            start=Location(40.4168, -3.7038),
            end=Location(40.4200, -3.7100),
            waypoints=[Location(40.4180, -3.7070)],
            distance=Distance(meters=850),
            estimated_time=900,
            name="Casa a Trabajo"
        )
        print(f"🔍 Ruta actual: {route}")
        return route
