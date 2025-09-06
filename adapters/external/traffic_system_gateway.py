"""
Gateway para comunicación con semáforos inteligentes (V2I).
"""
from typing import Dict, Any

class TrafficSystemGateway:
    """
    Integra con infraestructura urbana para:
        - Saber estado de semáforos
        - Solicitar cruce seguro
        - Recibir alertas de tráfico
    """
    def get_traffic_light_status(self) -> Dict[str, any]:
        return {"state": "GREEN", "time": 5}

    def request_crossing_permission(self) -> bool:
        print("📡 Solicitud de cruce enviada...")
        return True  # Simulación
