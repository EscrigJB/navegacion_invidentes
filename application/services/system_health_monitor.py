"""
Monitor de salud del sistema.
Verifica el estado de sensores y módulos.
"""

from dataclasses import dataclass
from typing import List
from ...infrastructure.diagnostic.diagnostic_module import DiagnosticModule
from ...ports.event_publisher import EventPublisher

@dataclass
class SystemHealthMonitor:
    """
    Realiza diagnósticos automáticos del sistema.
    
    Detecta fallos en sensores, batería baja, desconexiones.
    """
    modules: List[DiagnosticModule]
    event_publisher: EventPublisher

    def get_overall_status(self) -> str:
        """Devuelve el estado general del sistema."""
        results = [module.run_self_test() for module in self.modules]
        all_healthy = all(result["healthy"] for result in results)
        status = "OK" if all_healthy else "DEGRADED"
        print(f"🔧 Estado del sistema: {status}")
        return status

    def run_full_diagnostic(self) -> List[dict]:
        """Ejecuta pruebas en todos los módulos."""
        return [module.run_self_test() for module in self.modules]
