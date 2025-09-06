"""
Adaptador para códigos Navilens y Navilens GO.
"""
from ..ports.sensor_input_port import SensorInputPort
from typing import Dict, Any

class NavilensAdapter(SensorInputPort):
    """
    Lee códigos visuales Navilens para navegación indoor sin GPS.
    
    Ofrece precisión centimétrica en suelos o paredes.
    """
    def __init__(self, camera_adapter):
        self.camera = camera_adapter
        self.last_code = None

    def on_data_received(self, data: Dict[str, Any]) -> None:
        image = data.get("image")
        code = self._decode_navilens(image)
        if code and code != self.last_code:
            self.last_code = code
            print(f"🔗 Navilens: código detectado → {code}")
            # Aquí se publicaría un evento

    def _decode_navilens(self, image) -> str:
        # Simulación
        import random
        codes = ["RUTA-08", "BAÑO-ACCESIBLE", "CONSULTA-3B", "SALIDA"]
        return random.choice(codes) if random.random() > 0.1 else None

    def get_sensor_type(self) -> str:
        return "navilens"
