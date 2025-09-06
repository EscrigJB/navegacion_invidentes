"""
Adaptador para panel de control físico con botones y ruletas.
"""
from ..ports.control_input_port import ControlInputPort
from typing import Optional

class ControlPanelAdapter(ControlInputPort):
    """
    Interfaz física para usuarios que prefieren no usar voz.
    
    Ideal en entornos ruidosos o para privacidad.
    """
    def __init__(self, button_count: int = 6, rotary_count: int = 2):
        self.buttons = [False] * button_count
        self.rotaries = [0] * rotary_count

    def on_button_pressed(self, button_id: int) -> None:
        if 0 <= button_id < len(self.buttons):
            print(f"🔘 Botón {button_id} presionado")
            # Aquí se manejaría el evento

    def on_rotary_turned(self, encoder_id: int, direction: str) -> None:
        if 0 <= encoder_id < len(self.rotaries):
            delta = 1 if direction == "clockwise" else -1
            self.rotaries[encoder_id] += delta
            print(f"🎛️  Ruleta {encoder_id}: {direction}")

    def navigate_menu(self, direction: str) -> None:
        print(f"🗂️  Navegando menú: {direction}")
