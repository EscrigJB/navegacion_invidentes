"""
Modos de energía del dispositivo.
"""

from enum import Enum


class PowerMode(Enum):
    """
    Modos de consumo de energía.
    
    - NORMAL: Todas las funciones activas.
    - LOW_POWER: Modo de supervivencia (solo funciones críticas).
    - EMERGENCY: Mínimo consumo, solo alertas médicas.
    """
    NORMAL = "normal"
    LOW_POWER = "bajo_consumo"
    EMERGENCY = "emergencia"

    def __str__(self) -> str:
        return self.value

    @classmethod
    def from_string(cls, value: str) -> 'PowerMode':
        """
        Convierte una cadena al modo de energía correspondiente.
        """
        value = value.lower().strip()
        if value == "normal":
            return cls.NORMAL
        elif value in ("bajo_consumo", "low_power"):
            return cls.LOW_POWER
        elif value in ("emergencia", "emergency"):
            return cls.EMERGENCY
        else:
            raise ValueError(f"Modo de energía desconocido: {value}")
