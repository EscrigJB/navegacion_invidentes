"""
Estilos de retroalimentación auditiva que el usuario puede preferir.
"""

from enum import Enum


class FeedbackStyle(Enum):
    """
    Estilos de retroalimentación auditiva.
    
    - DIRECT: Mensajes breves y directos.
    - POLITE: Mensajes educados y suaves.
    - MINIMAL: Solo lo esencial, sin detalles.
    """
    DIRECT = "directo"
    POLITE = "educado"
    MINIMAL = "mínimo"

    def __str__(self) -> str:
        return self.value

    @classmethod
    def from_string(cls, value: str) -> 'FeedbackStyle':
        """
        Convierte una cadena al enum correspondiente.
        
        Args:
            value (str): Cadena como "directo", "educado", etc.
        
        Returns:
            FeedbackStyle: Valor del enum.
        
        Raises:
            ValueError: Si el valor no es válido.
        """
        value = value.lower().strip()
        if value in ("directo", "direct"):
            return cls.DIRECT
        elif value in ("educado", "polite"):
            return cls.POLITE
        elif value in ("mínimo", "minimal"):
            return cls.MINIMAL
        else:
            raise ValueError(f"Estilo de retroalimentación desconocido: {value}")
