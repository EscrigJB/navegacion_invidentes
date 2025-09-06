"""
Puerto para entradas físicas (botones, ruletas).
"""
from abc import ABC, abstractmethod
from typing import Optional

class ControlInputPort(ABC):
    """
    Interfaz para paneles de control físicos.
    
    Ideal para entornos ruidosos o usuarios que prefieren no hablar.
    """
    @abstractmethod
    def on_button_pressed(self, button_id: int) -> None:
        """
        Maneja la pulsación de un botón.
        
        Args:
            button_id (int): Identificador del botón.
        """
        pass
    
    @abstractmethod
    def on_rotary_turned(self, encoder_id: int, direction: str) -> None:
        """
        Maneja el giro de una ruleta.
        
        Args:
            encoder_id (int): Identificador de la ruleta.
            direction (str): "clockwise" o "counterclockwise".
        """
        pass
    
    @abstractmethod
    def navigate_menu(self, direction: str) -> None:
        """
        Navega por un menú (arriba, abajo, seleccionar).
        
        Args:
            direction (str): "up", "down", "select".
        """
        pass
