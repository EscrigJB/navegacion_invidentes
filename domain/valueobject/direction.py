"""
Dirección relativa del usuario (izquierda, derecha, frente, atrás).
"""

from enum import Enum


class Direction(Enum):
    """
    Dirección relativa del usuario respecto al obstáculo.
    """
    LEFT = "izquierda"
    RIGHT = "derecha"
    FRONT = "frente"
    BACK = "atrás"

    def __str__(self) -> str:
        return self.value
