"""
Definición base del evento de dominio.
"""

from abc import ABC
from datetime import datetime
from uuid import uuid4

class DomainEvent(ABC):
    """Clase base para eventos de dominio."""
    
    def __init__(self):
        self.event_id = str(uuid4())
        self.occurred_at = datetime.now()
        self.event_type = self.__class__.__name__
