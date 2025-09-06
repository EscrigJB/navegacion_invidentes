"""
Adaptador para dispositivos de salud (pulseras, anillos).
"""
from ..ports.sensor_input_port import SensorInputPort
from typing import Dict, Any

class HealthSensorAdapter(SensorInputPort):
    """
    Conecta con pulseras como Apple Watch, Fitbit, Oura Ring.
    
    Mide:
        - Frecuencia cardíaca
        - Saturación de oxígeno (SpO₂)
        - Temperatura
    """
    def __init__(self, device_address: str):
        self.device_address = device_address
        self.heart_rate = 75
        self.spo2 = 98
        self.temperature = 36.5

    def on_data_received(self, data: Dict[str, Any]) -> None:
        # Simulación
        import random
        self.heart_rate = random.randint(60, 130)
        self.spo2 = random.randint(85, 100)
        self.temperature = 36.0 + random.random() * 2

    def read_heart_rate(self) -> float:
        return self.heart_rate

    def read_spo2(self) -> float:
        return self.spo2

    def get_sensor_type(self) -> str:
        return "health_sensor"
