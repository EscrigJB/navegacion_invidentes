"""
Adaptador para sensores LiDAR (Light Detection and Ranging).
"""
from ..ports.sensor_input_port import SensorInputPort
from typing import Dict, Any

class LidarAdapter(SensorInputPort):
    """
    Procesa datos de sensores LiDAR para detección de obstáculos 3D.
    
    Ofrece alta precisión en exteriores e interiores.
    """
    def __init__(self, resolution: str = "medium"):
        self.resolution = resolution
        self.is_active = False

    def on_data_received(self, data: Dict[str, Any]) -> None:
        """
        Procesa datos del LiDAR.
        
        Args:
            data (Dict[str, Any]): Puntos 3D, obstáculos detectados.
        """
        if not self.is_active:
            return
        print(f"🛰️  LiDAR: {len(data.get('points', []))} puntos 3D procesados")
        # Aquí iría la lógica de detección

    def get_sensor_type(self) -> str:
        return "lidar"

    def activate(self) -> None:
        """Activa el sensor LiDAR."""
        self.is_active = True
        print("✅ LiDAR activado")

    def deactivate(self) -> None:
        """Desactiva el sensor LiDAR."""
        self.is_active = False
        print("❌ LiDAR desactivado")
