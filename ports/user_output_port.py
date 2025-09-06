"""
Puerto para la salida de retroalimentación al usuario.

Soporta múltiples canales: voz, háptica, braille, etc.
"""
from abc import ABC, abstractmethod

class UserOutputPort(ABC):
    """
    Interfaz para todos los dispositivos de salida.
    
    Permite retroalimentación multimodal:
        - Voz
        - Vibración
        - Braille
        - Audio 3D
    """
    @abstractmethod
    def send_feedback(self, message: str) -> None:
        """
        Envía un mensaje al usuario.
        
        Args:
            message (str): Texto a transmitir.
        """
        pass
    
    @abstractmethod
    def alert_critical(self, message: str) -> None:
        """
        Envía una alerta crítica (prioridad alta).
        
        Args:
            message (str): Mensaje de emergencia o peligro inminente.
        """
        pass
