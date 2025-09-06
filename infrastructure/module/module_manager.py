"""
Gestor central de módulos opcionales.
"""
from typing import List
from ...domain.enums.module_type import ModuleType
from ..diagnostic.diagnostic_module import DiagnosticModule

class ModuleManagerService:
    """
    Detecta, carga y gestiona paquetes funcionales.
    
    Permite una arquitectura modular y dinámica.
    """
    def __init__(self):
        self.active_modules: List[ModuleType] = [ModuleType.BASIC]
        self.available_modules: List[ModuleType] = []
        self.diagnostic_modules: List[DiagnosticModule] = []

    def detect_and_load_modules(self) -> None:
        """
        Detecta módulos físicos conectados.
        """
        # Simulación de detección
        detected = [
            ModuleType.ADVANCED,
            ModuleType.BRAILLE,
            ModuleType.HEALTH
        ]
        for module in detected:
            if module not in self.active_modules:
                self.active_modules.append(module)
        print(f"🔌 Módulos activos: {[m.value for m in self.active_modules]}")

    def is_feature_available(self, feature: str) -> bool:
        """
        Verifica si una funcionalidad está disponible.
        """
        required_modules = {
            "navilens": ModuleType.ADVANCED,
            "braille": ModuleType.BRAILLE,
            "health_monitor": ModuleType.HEALTH,
        }
        module = required_modules.get(feature)
        return module in self.active_modules if module else False

    def get_active_modules(self) -> List[ModuleType]:
        """Devuelve los módulos activos."""
        return self.active_modules.copy()
