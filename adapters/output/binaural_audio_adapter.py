"""
Adaptador para audio binaural (3D).
"""
from ..ports.user_output_port import UserOutputPort
from typing import Dict, Any

class BinauralAudioAdapter(UserOutputPort):
    """
    Genera sonido 3D para localización espacial.
    
    Usa técnicas HRTF (Head-Related Transfer Function).
    """
    def __init__(self, hrtf_profile: str = "default"):
        self.hrtf_profile = hrtf_profile
        self.volume = 5

    def send_feedback(self, message: str) -> None:
        print(f"🔊 (audio 3D): {message}")

    def alert_critical(self, message: str) -> None:
        print(f"🚨 (ALERTA 3D): {message} (¡¡¡URGENTE!!!)")
