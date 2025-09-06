"""
Adaptador para líneas braille dinámicas.
"""
from ..ports.braille_output_port import BrailleOutputPort
from typing import Dict, Any

class BrailleLineAdapter(BrailleOutputPort):
    """
    Controlador para dispositivos braille (ej: Orbit Reader, Dot Watch).
    
    Permite lectura de texto, menús y alertas sin audio.
    """
    def __init__(self, hardware, translator):
        self.hardware = hardware  # Simulado
        self.translator = translator  # Traductor a braille

    def display_message(self, text: str) -> None:
        braille = self.translator.to_braille(text)
        print(f"🫵 Braille: {braille} ({text})")

    def display_route_info(self, destination: str, distance: float) -> None:
        msg = f"Llegar a {destination} en {distance:.0f}m"
        self.display_message(msg)

    def clear_display(self) -> None:
        print("🫵 Braille: pantalla limpiada")
