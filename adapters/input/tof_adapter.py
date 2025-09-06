"""
Adaptador para sensores ToF (Time of Flight).
"""
from ..ports.sensor_input_port import SensorInputPort
from typing import Dict, Any

class ToFAdapter(SensorInputPort):
    """
    Sensor de tiempo de vuelo para detección de obstáculos cercanos.
    
    Ideal para rango corto (0.1 - 2 m).
    """
    def __init__(self, max_range: float = 2.0):
        self.max_range = max_range
        self.is_active = False

    def on_data_received(self, data: Dict[str, Any]) -> None:
        """
        Procesa datos ToF.
        
        Args:
            data (Dict[str, Any]): Distancia, confianza, dirección.
        """
        distance = data.get("distance", 0)
        if distance <= self.max_range:
            print(f"👁️  ToF: obstáculo detectado a {distance:.2f} m")
        else:
            print("👁️  ToF: sin obstáculos cercanos")

    def get_sensor_type(self) -> str:
        return "tof"
