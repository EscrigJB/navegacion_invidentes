"""
Adaptador para balizas BLE (Bluetooth Low Energy).
"""
from ports.location_service_port import LocationServicePort
from typing import Dict, Any

class BeaconAdapter(LocationServicePort):
    """
    Detecta balizas físicas en interiores para navegación precisa.
    
    Ideal para hospitales, aeropuertos, centros comerciales.
    """
    def __init__(self, region: str = "default"):
        self.region = region
        self.detected_beacons = []

    def get_current_location(self) -> Dict[str, float]:
        # Simulación
        return {"latitude": 40.4168, "longitude": -3.7038, "accuracy": 1.0}

    def is_indoor(self) -> bool:
        return True

    def on_beacon_detected(self, uuid: str, major: int, minor: int, rssi: int):
        beacon = {"uuid": uuid, "major": major, "minor": minor, "rssi": rssi}
        self.detected_beacons.append(beacon)
        print(f" Beacon detectado: {uuid} (RSSI: {rssi})")
