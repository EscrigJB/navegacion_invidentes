"""
Comando para activar una alerta de emergencia.
"""

from dataclasses import dataclass
from datetime import datetime

@dataclass
class EmergencyAlertCommand:
    """
    Comando que activa un protocolo de emergencia.
    
    Atributos:
        user_id (str): Identificador del usuario.
        location (dict): Coordenadas actuales.
        message (str): Mensaje personalizado.
        timestamp (datetime): Momento del evento.
    """
    user_id: str
    location: dict
    message: str = "Ayuda requerida"
    timestamp: datetime = None

    def __post_init__(self):
        if self.timestamp is None:
            import datetime as dt
            self.timestamp = dt.datetime.now()

    def __str__(self) -> str:
        return f"🚨 Emergencia: {self.message} en {self.location}"
