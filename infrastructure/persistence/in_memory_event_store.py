"""
Almacén de eventos en memoria (Event Sourcing).
"""
from typing import List, Type, Any
from ..ports.event_publisher import EventPublisher
from ...events.domain_event import DomainEvent

class InMemoryEventStore:
    """
    Almacén simple de eventos en memoria.
    
    Ideal para prototipos, pruebas y dispositivos embebidos.
    
    Características:
        - Persistencia temporal
        - Acceso rápido
        - Fácil de probar
    """
    def __init__(self):
        self.events: List[DomainEvent] = []
        self.events_by_aggregate: dict = {}
        self.events_by_type: dict = {}

    def append(self, event: DomainEvent) -> None:
        """
        Añade un evento al almacén.
        
        Args:
            event (DomainEvent): Evento a almacenar.
        """
        self.events.append(event)
        
        # Agrupar por aggregate_id
        agg_id = getattr(event, "user_id", "unknown")
        if agg_id not in self.events_by_aggregate:
            self.events_by_aggregate[agg_id] = []
        self.events_by_aggregate[agg_id].append(event)
        
        # Agrupar por tipo
        event_type = type(event)
        if event_type not in self.events_by_type:
            self.events_by_type[event_type] = []
        self.events_by_type[event_type].append(event)

    def get_all(self) -> List[DomainEvent]:
        """Devuelve todos los eventos."""
        return self.events.copy()

    def load_events(self, user_id: str) -> List[DomainEvent]:
        """Carga eventos de un usuario específico."""
        return self.events_by_aggregate.get(user_id, [])

    def get_events_by_type(self, event_type: Type[DomainEvent]) -> List[DomainEvent]:
        """Filtra eventos por tipo."""
        return self.events_by_type.get(event_type, []).copy()

    def clear(self) -> None:
        """Limpia todos los eventos (útil en pruebas)."""
        self.events.clear()
        self.events_by_aggregate.clear()
        self.events_by_type.clear()
