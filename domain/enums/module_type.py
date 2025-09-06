"""
Tipos de módulos opcionales que pueden conectarse al sistema.
"""

from enum import Enum


class ModuleType(Enum):
    """
    Tipos de paquetes modulares.
    
    Cada módulo añade funcionalidades específicas según el hardware disponible.
    """
    BASIC = "basico"
    ADVANCED = "avanzado"
    BRAILLE = "braille"
    HAPTIC = "haptico"
    GESTURE = "gesto"
    FOOT = "pie"
    EMERGENCY = "emergencia"
    HEALTH = "salud"

    def __str__(self) -> str:
        return self.value

    @classmethod
    def from_string(cls, value: str) -> 'ModuleType':
        """
        Convierte una cadena al tipo de módulo correspondiente.
        """
        value = value.lower().strip()
        for member in cls:
            if value == member.value:
                return member
        raise ValueError(f"Tipo de módulo desconocido: {value}")
