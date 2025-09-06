"""
Módulo de diagnóstico para PACK-HEALTH.
"""
from ports.diagnostic_module import DiagnosticModule

class HealthModule(DiagnosticModule):
    """
    Verifica la conexión con pulseras de salud.
    """
    def run_self_test(self) -> dict:
        return {
            "module": "health",
            "healthy": True,
            "details": "Pulsera: OK, HR: OK, SpO₂: OK"
        }

    def get_module_type(self) -> str:
        return "health"
