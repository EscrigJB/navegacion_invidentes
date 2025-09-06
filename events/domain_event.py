"""
Evento base del dominio.

Todos los eventos del sistema heredan de esta clase.
"""
from abc import ABC

class DomainEvent(ABC):
    """
    Interfaz base para todos los eventos del dominio.
    
    No contiene datos, solo sirve como marcador de tipo.
    """
    pass
