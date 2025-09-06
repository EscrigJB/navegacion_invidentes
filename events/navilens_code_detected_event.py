"""
Evento emitido cuando se detecta un código Navilens.
"""
from dataclasses import dataclass
from datetime import datetime

@dataclass(frozen=True)
class NavilensCodeDetectedEvent:
    """
    Se genera al leer un código Navilens o Navilens GO.
    
    Atributos:
        code (str): Contenido del código.
        location_hint (str): Información adicional (ej: "CONSULTA-3B").
        timestamp (datetime): Momento de la detección.
    """
    code: str
    location_hint: str
    timestamp: datetime = datetime.now()

    def __str__(self) -> str:
        return f"[Navilens] Código detectado: {self.code} → {self.location_hint}"
