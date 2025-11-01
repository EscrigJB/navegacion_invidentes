"""
Servicio que maneja comandos de navegación.
Implementa la lógica de CQRS (Command).
"""

from dataclasses import dataclass
from application.commands.start_navigation_command import StartNavigationCommand
from events.route_created_event import RouteCreatedEvent
from ports.event_publisher import EventPublisher

@dataclass
class NavigationCommandService:
    """
    Servicio principal para procesar comandos de navegación.
    
    Responsabilidades:
        - Validar comandos.
        - Crear rutas.
        - Publicar eventos.
    """
    event_publisher: EventPublisher

    def handle(self, command: StartNavigationCommand) -> None:
        """
        Procesa un comando de navegación.
        
        Args:
            command (StartNavigationCommand): Comando recibido.
        """
        print(f"📍 Iniciando navegación hacia: {command.destination}")
        
        # Aquí iría la lógica real de creación de ruta
        # Por ahora, solo publicamos un evento
        event = RouteCreatedEvent(
            route=None,  # En producción, se crearía la ruta
            user_id=command.user_id
        )
        self.event_publisher.publish(event)
        print("✅ Comando de navegación procesado")
