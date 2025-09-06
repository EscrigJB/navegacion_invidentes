"""
Evento emitido cuando cambia el perfil del usuario.
"""
from dataclasses import dataclass
from datetime import datetime

@dataclass(frozen=True)
class UserProfileUpdatedEvent:
    """
    Registra un cambio en las preferencias del usuario.
    
    Atributos:
        user_id (str): Identificador del usuario.
        field_changed (str): Campo modificado (ej: "feedback_style").
        old_value (any): Valor anterior.
        new_value (any): Valor nuevo.
        timestamp (datetime): Momento del cambio.
    """
    user_id: str
    field_changed: str
    old_value: any
    new_value: any
    timestamp: datetime = datetime.now()

    def __str__(self) -> str:
        return (f"[Perfil] {self.user_id}: {self.field_changed} "
                f"→ '{self.old_value}' → '{self.new_value}'")
