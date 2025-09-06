"""
Comando para iniciar la navegación hacia un destino.
"""

from dataclasses import dataclass

@dataclass
class StartNavigationCommand:
    """
    Representa un comando de navegación emitido por el usuario.
    
    Atributos:
        destination (str): Lugar al que se quiere ir (ej: "hospital", "casa").
        user_id (str): Identificador del usuario.
        use_voice (bool): Si se debe usar retroalimentación de voz.
    """
    destination: str
    user_id: str = "U001"
    use_voice: bool = True

    def __str__(self) -> str:
        return f"Comando: Ir a {self.destination}"
