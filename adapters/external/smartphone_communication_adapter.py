"""
Adaptador para comunicación con smartphone.
"""
from typing import Dict, Any

class SmartphoneCommunicationAdapter:
    """
    Conecta con el teléfono del usuario para:
        - Llamadas
        - Mensajes
        - Notificaciones
    """
    def send_notification(self, message: str) -> None:
        print(f"📱 Notificación: {message}")

    def send_message(self, text: str) -> None:
        print(f"💬 Mensaje enviado: {text}")

    def make_call(self, number: str) -> None:
        print(f"📞 Llamando a: {number}")
