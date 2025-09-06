"""
Puerto para entrada de comandos por voz.
"""
from abc import ABC, abstractmethod

class VoiceInputPort(ABC):
    """
    Interfaz para sistemas de reconocimiento de voz.
    
    Permite al usuario interactuar mediante comandos de voz.
    """
    @abstractmethod
    def listen_for_command(self) -> str:
        """
        Escucha y devuelve un comando de voz.
        
        Returns:
            str: Comando reconocido (ej: "ir a casa").
        """
        pass
    
    @abstractmethod
    def is_listening(self) -> bool:
        """
        Indica si el sistema está escuchando.
        
        Returns:
            bool: True si está activo.
        """
        pass
