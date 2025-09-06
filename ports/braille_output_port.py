"""
Puerto específico para dispositivos de salida braille.
"""
from abc import ABC, abstractmethod

class BrailleOutputPort(ABC):
    """
    Interfaz para líneas braille y dispositivos táctiles.
    
    Permite leer texto, menús y alertas sin necesidad de audio.
    """
    @abstractmethod
    def display_message(self, text: str) -> None:
        """
        Muestra un mensaje en braille.
        
        Args:
            text (str): Texto a convertir y mostrar.
        """
        pass
    
    @abstractmethod
    def display_route_info(self, destination: str, distance: float) -> None:
        """
        Muestra información de navegación.
        
        Args:
            destination (str): Destino.
            distance (float): Distancia en metros.
        """
        pass
    
    @abstractmethod
    def clear_display(self) -> None:
        """
        Limpia la pantalla braille.
        """
        pass
