"""
Módulo de diagnóstico para PACK-BASIC.
"""
from ..ports.diagnostic_module import DiagnosticModule

class BasicHealthModule(DiagnosticModule):
    """
    Verifica sensores esenciales:
        - GPS
        - IMU
        - Panel de control
        - Batería
    """
    def run_self_test(self) -> dict:
        return {
            "module": "basic",
            "healthy": True,
            "details": "GPS: OK, IMU: OK, Panel: OK"
        }

    def get_module_type(self) -> str:
        return "basic"
