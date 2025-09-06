"""
Puerto para servicios de ubicación (GPS, beacons, Navilens).
"""
from abc import ABC, abstractmethod
from typing import Dict

class LocationServicePort(ABC):
    """
    Interfaz para obtener la ubicación del usuario.
    
    Puede provenir de GPS, beacons, IMU o fusión de sensores.
    """
    @abstractmethod
    def get_current_location(self) -> Dict[str, float]:
        """
        Devuelve la ubicación actual.
        
        Returns:
            Dict[str, float]: Con claves "latitude", "longitude", "accuracy".
        """
        pass
    
    @abstractmethod
    def is_indoor(self) -> bool:
        """
        Indica si el usuario está en interior.
        
        Returns:
            bool: True si está en un edificio.
        """
        pass
