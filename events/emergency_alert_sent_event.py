"""
Evento emitido cuando se envía una alerta de emergencia.
"""
from dataclasses import dataclass
from datetime import datetime

@dataclass(frozen=True)
class EmergencyAlertSentEvent:
    """
    Confirma que se ha enviado una alerta de emergencia.
    
    Atributos:
        user_id (str): Identificador del usuario.
        location (dict): Ubicación en el momento del aviso.
        contacts (list): Lista de contactos notificados.
        timestamp (datetime): Momento del envío.
    """
    user_id: str
    location: dict
    contacts: list
    timestamp: datetime = datetime.now()

    def __str__(self) -> str:
        return f"[Emergencia] Alerta enviada para {self.user_id} en {self.location}"
