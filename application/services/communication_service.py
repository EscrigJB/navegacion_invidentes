"""
Servicio para gestionar comunicaciones con el smartphone.
"""

from dataclasses import dataclass
from ...adapters.external.smartphone_communication_adapter import SmartphoneCommunicationAdapter

@dataclass
class CommunicationService:
    """
    Maneja llamadas, mensajes y notificaciones.
    
    Integra con el smartphone del usuario.
    """
    adapter: SmartphoneCommunicationAdapter

    def handle_incoming_call(self) -> None:
        """Gestiona una llamada entrante."""
        print(" Llamada entrante")
        # Lógica de respuesta
        self.adapter.send_notification("Llamada de Ana")

    def send_voice_reply(self, message: str) -> None:
        """Envía una respuesta de voz por mensaje."""
        print(f" Enviando respuesta: {message}")
        self.adapter.send_message(message)
