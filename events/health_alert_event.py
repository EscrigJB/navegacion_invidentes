"""
Evento emitido cuando se detecta un problema de salud.
"""
from dataclasses import dataclass
from datetime import datetime

@dataclass(frozen=True)
class HealthAlertEvent:
    """
    Alerta médica por signos vitales anómalos.
    
    Atributos:
        user_id (str): Identificador del usuario.
        type (str): Tipo de alerta ("HIGH_HEART_RATE", "LOW_SPO2").
        value (float): Valor medido.
        timestamp (datetime): Momento de la detección.
    """
    user_id: str
    type: str
    value: float
    timestamp: datetime = datetime.now()

    def __str__(self) -> str:
        return f"[Salud] {self.type} para {self.user_id}: {self.value}"
