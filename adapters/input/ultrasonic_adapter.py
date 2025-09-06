"""
Adaptador para sensores ultrasónicos.
"""
from ..ports.sensor_input_port import SensorInputPort
from typing import Dict, Any

class UltrasonicAdapter(SensorInputPort):
    """
    Sensor ultrasónico para detección robusta en entornos adversos.
    
    Menor precisión que ToF, pero más resistente a polvo y humedad.
    """
    def __init__(self, frequency: int = 40000):
        self.frequency = frequency
        self.is_active = False

    def on_data_received(self, data: Dict[str, Any]) -> None:
        distance = data.get("distance", 0)
        print(f"🔊 Ultrasónico: objeto a {distance:.2f} m")

    def get_sensor_type(self) -> str:
        return "ultrasonic"
