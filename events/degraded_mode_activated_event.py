"""
Evento emitido cuando el sistema entra en modo degradado.
"""
from dataclasses import dataclass
from datetime import datetime

@dataclass(frozen=True)
class DegradedModeActivatedEvent:
    """
    Indica que el sistema ha reducido funcionalidades por fallos.
    
    Atributos:
        reason (str): Causa (ej: "Fallo LiDAR", "Batería baja").
        active_features (list): Funciones aún disponibles.
        timestamp (datetime): Momento de activación.
    """
    reason: str
    active_features: list
    timestamp: datetime = datetime.now()

    def __str__(self) -> str:
        return f"[Modo Degradado] Activado por: {self.reason}"
