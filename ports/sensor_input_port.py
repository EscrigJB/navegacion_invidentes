"""
Puerto para la entrada de sensores.

Cualquier sensor (LiDAR, ToF, IMU, etc.) debe implementar esta interfaz.
"""
from abc import ABC, abstractmethod
from typing import Dict, Any

class SensorInputPort(ABC):
    """
    Interfaz base para todos los sensores del sistema.
    
    Garantiza que cualquier sensor pueda integrarse sin modificar el núcleo.
    """
    @abstractmethod
    def on_data_received(self, data: Dict[str, Any]) -> None:
        """
        Método llamado cuando el sensor tiene nuevos datos.
        
        Args:
            data (Dict[str, Any]): Diccionario con los datos del sensor.
        """
        pass
    
    @abstractmethod
    def get_sensor_type(self) -> str:
        """
        Devuelve el tipo de sensor (ej: "lidar", "tof", "imu").
        
        Returns:
            str: Tipo de sensor.
        """
        pass
