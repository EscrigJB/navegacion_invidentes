"""
Gestor de módulos opcionales.
Detecta y carga dinámicamente paquetes funcionales.
"""

from dataclasses import dataclass
from typing import List
from ...domain.enums.module_type import ModuleType

@dataclass
class ModuleManagerService:
    """
    Detecta módulos conectados (PACK-BRAILLE, PACK-HEALTH, etc.).
    Los activa o desactiva según disponibilidad.
    """
    active_modules: List[ModuleType] = None

    def __post_init__(self):
        if self.active_modules is None:
            self.active_modules = [ModuleType.BASIC]

    def detect_and_load_modules(self) -> None:
        """Detecta módulos físicos conectados."""
        # Simulación de detección
        detected = [
            ModuleType.BASIC,
            ModuleType.ADVANCED,
            ModuleType.HEALTH
        ]
        self.active_modules.extend(
            m for m in detected if m not in self.active_modules
        )
        print(f"🔌 Módulos detectados: {[str(m) for m in self.active_modules]}")

    def is_module_available(self, module: ModuleType) -> bool:
        """Verifica si un módulo está disponible."""
        return module in self.active_modules
