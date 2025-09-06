"""
Servicio para grabar y reproducir rutas manuales.
Ideal para entornos sin GPS o mapas.
"""

from dataclasses import dataclass
from ...domain.entity.location import Location
from ...ports.event_publisher import EventPublisher

@dataclass
class RouteLearningService:
    """
    Permite al usuario grabar rutas paso a paso.
    
    Útil para:
        - Entornos rurales.
        - Rutas no cartografiadas.
        - Usuarios que prefieren aprender por repetición.
    """
    event_publisher: EventPublisher
    recording: bool = False
    current_route: list = None

    def __post_init__(self):
        if self.current_route is None:
            self.current_route = []

    def start_recording(self) -> None:
        """Inicia la grabación de una nueva ruta."""
        self.recording = True
        self.current_route = []
        print("📹 Grabación de ruta iniciada")

    def add_waypoint(self, location: Location) -> None:
        """Añade un punto intermedio a la ruta en grabación."""
        if self.recording:
            self.current_route.append(location)
            print(f"📍 Punto añadido: {location}")

    def stop_recording(self, name: str) -> None:
        """Finaliza la grabación y guarda la ruta."""
        self.recording = False
        print(f"✅ Ruta '{name}' guardada con {len(self.current_route)} puntos")

    def guide_by_recorded_route(self, route_name: str) -> None:
        """Guía al usuario por una ruta previamente grabada."""
        print(f"🔊 Reproduciendo ruta: {route_name}")
        # Lógica de guía aquí
