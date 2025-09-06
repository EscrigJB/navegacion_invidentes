"""
Evento emitido cuando se conecta un módulo opcional.
"""
from dataclasses import dataclass
from datetime import datetime
from ..domain.enums.module_type import ModuleType

@dataclass(frozen=True)
class ModuleConnectedEvent:
    """
    Notifica la conexión de un paquete funcional.
    
    Atributos:
        module_type (ModuleType): Tipo de módulo conectado.
        device_id (str): Identificador del dispositivo.
        timestamp (datetime): Momento de conexión.
    """
    module_type: ModuleType
    device_id: str
    timestamp: datetime = datetime.now()

    def __str__(self) -> str:
        return f"[Módulo] Conectado: {self.module_type.value} ({self.device_id})"
