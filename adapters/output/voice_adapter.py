"""
Adaptador para síntesis de voz (TTS).
"""
from ..ports.user_output_port import UserOutputPort

class VoiceAdapter(UserOutputPort):
    """
    Genera voz sintetizada para retroalimentación auditiva.
    
    Soporta múltiples voces, acentos y velocidades.
    """
    def __init__(self, voice: str = "female", speed: float = 1.0):
        self.voice = voice
        self.speed = speed

    def send_feedback(self, message: str) -> None:
        print(f"🗣️  (voz): {message}")

    def alert_critical(self, message: str) -> None:
        print(f"📢 (VOZ ALTA): {message.upper()}")
