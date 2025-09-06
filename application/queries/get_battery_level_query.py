"""
Consulta para obtener el nivel de batería del dispositivo.
"""

from dataclasses import dataclass

@dataclass
class GetBatteryLevelQuery:
    """
    Consulta que devuelve el estado de la batería.
    
    Atributos:
        device_id (str): Identificador del dispositivo principal.
    """
    device_id: str

    def __str__(self) -> str:
        return f"Consulta: Nivel de batería de {self.device_id}"
