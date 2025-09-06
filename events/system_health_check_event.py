"""
Evento emitido tras un chequeo del estado del sistema.
"""
from dataclasses import dataclass
from datetime import datetime
from typing import List

@dataclass(frozen=True)
class SystemHealthCheckEvent:
    """
    Registro del resultado de un diagnóstico del sistema.
    
    Atributos:
        results (List[dict]): Resultados de cada módulo.
        status (str): Estado general ("OK", "DEGRADED").
        timestamp (datetime): Momento del chequeo.
    """
    results: List[dict]
    status: str
    timestamp: datetime = datetime.now()

    def __str__(self) -> str:
        return f"[Salud] Sistema: {self.status} ({len(self.results)} módulos)"
