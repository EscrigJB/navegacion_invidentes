"""
Adaptador para cinturón háptico direccional.
"""
from ..ports.user_output_port import UserOutputPort

class HapticBeltAdapter(UserOutputPort):
    """
    Vibraciones direccionales en cinturón.
    
    Indica dirección de movimiento (izquierda, derecha, frente).
    """
    def __init__(self, motors: int = 8):
        self.motors = motors
        self.intensity = 5

    def send_feedback(self, message: str) -> None:
        # Simulación de vibración
        direction = "frente" if "frente" in message else "derecha" if "derecha" in message else "izquierda"
        print(f"📳 Cinturón háptico: vibración en {direction}")

    def alert_critical(self, message: str) -> None:
        print("💥 Cinturón: vibración intensa en todo el cinturón (EMERGENCIA)")
