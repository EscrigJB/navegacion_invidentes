"""
Servicio que gestiona el consumo de energía del dispositivo.
"""

from dataclasses import dataclass
from ...ports.event_publisher import EventPublisher
from ...domain.enums.power_mode import PowerMode

@dataclass
class PowerManagerService:
    """
    Gestiona el modo de energía del sistema.
    
    Cambia entre:
        - Normal
        - Bajo consumo
        - Emergencia
    """
    event_publisher: EventPublisher
    battery_level: int = 100

    def is_low_battery(self) -> bool:
        """Indica si la batería está por debajo del 10%."""
        return self.battery_level < 10

    def activate_low_power_mode(self) -> None:
        """Activa el modo de supervivencia."""
        print("🔋 Modo de supervivencia activado")
        # Desactiva funciones no críticas
        # Mantiene solo alertas esenciales

    def get_power_mode(self) -> PowerMode:
        """Devuelve el modo actual de energía."""
        if self.battery_level < 10:
            return PowerMode.LOW_POWER
        return PowerMode.NORMAL
