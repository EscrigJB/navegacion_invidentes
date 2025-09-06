"""
Adaptador para sensores IMU (Inertial Measurement Unit).
"""
from ports.sensor_input_port import SensorInputPort
from typing import Dict, Any

class IMUAdapter(SensorInputPort):
    """
    Unidad de medición inercial: acelerómetro, giroscopio, brújula.
    
    Usado para:
        - Detección de caídas
        - Orientación
        - Dead reckoning
    """
    def __init__(self):
        self.orientation = {"pitch": 0, "yaw": 0, "roll": 0}
        self.acceleration = {"x": 0, "y": 0, "z": 0}

    def on_data_received(self, data: Dict[str, Any]) -> None:
        self.orientation = data.get("orientation", self.orientation)
        self.acceleration = data.get("acceleration", self.acceleration)
        
        # Detección de caída simple
        if abs(self.acceleration["z"]) < 2.0:
            print("⚠️  ADVERTENCIA: posible caída detectada")
        else:
            print(f"🧭 IMU: orientación {self.orientation}")

    def get_sensor_type(self) -> str:
        return "imu"
