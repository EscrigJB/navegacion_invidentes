"""
Puerto para comunicación con infraestructura inteligente (V2I).
"""
from abc import ABC, abstractmethod
from typing import Dict

class TrafficServicePort(ABC):
    """
    Interfaz para conectarse con semáforos inteligentes y ciudades conectadas.
    """
    @abstractmethod
    def get_traffic_light_status(self) -> Dict[str, any]:
        """
        Obtiene el estado del semáforo más cercano.
        
        Returns:
            Dict[str, any]: Estado (verde, ámbar, rojo) y tiempo restante.
        """
        pass
    
    @abstractmethod
    def request_crossing_permission(self) -> bool:
        """
        Solicita permiso para cruzar (en cruces inteligentes).
        
        Returns:
            bool: True si se concede.
        """
        pass
