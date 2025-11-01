"""
Puerto para la publicación de eventos.
"""
from abc import ABC, abstractmethod
from ports.domain_event import DomainEvent

class EventPublisher(ABC):
    """
    Interfaz para publicar eventos del dominio.
    
    Permite que otros servicios reaccionen a cambios.
    """
    @abstractmethod
    def publish(self, event: DomainEvent) -> None:
        """
        Publica un evento en el sistema.
        
        Args:
            event (DomainEvent): Evento a publicar.
        """
        pass
