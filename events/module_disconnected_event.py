"""
Evento emitido cuando se desconecta un módulo opcional.
"""
from dataclasses import dataclass
from datetime import datetime
from ..domain.enums.module_type import ModuleType

@dataclass(frozen=True)
class ModuleDisconnectedEvent:
    """
    Notifica la desconexión de un paquete funcional.
    
    Atributos:
        module_type (ModuleType): Tipo de módulo desconectado.
        device_id (str): Identificador del dispositivo.
        timestamp (datetime): Momento de desconexión.
    """
    module_type: ModuleType
    device_id: str
    timestamp: datetime = datetime.now()

    def __str__(self) -> str:
        return f"[Módulo] Desconectado: {self.module_type.value} ({self.device_id})"
