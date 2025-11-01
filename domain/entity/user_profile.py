"""
Perfil de usuario con preferencias personalizables.
Almacena configuraciones de retroalimentación, sensores y módulos activos.
"""

from dataclasses import dataclass
from typing import List
from domain.enums.feedback_style import FeedbackStyle
from domain.enums.power_mode import PowerMode
from domain.enums.module_type import ModuleType


@dataclass
class UserProfile:
    """
    Perfil personalizable del usuario.
    
    Atributos:
        user_id (str): Identificador único del usuario.
        voice_preference (str): Preferencia de voz ("female", "male", "neutral").
        feedback_style (FeedbackStyle): Estilo de retroalimentación (directo, educado, mínimo).
        language (str): Idioma preferido (ej: "es-ES", "en-US").
        haptic_intensity (int): Intensidad de vibración (1-10).
        power_mode (PowerMode): Modo de energía actual.
        active_modules (List[ModuleType]): Módulos funcionales activos.
        use_braille (bool): Si se utiliza salida braille.
        use_haptic_belt (bool): Si se utiliza cinturón háptico.
        use_audio (bool): Si se utiliza audio.
        favorite_routes (List[str]): IDs de rutas favoritas.
        heart_rate_threshold (int): Umbral de frecuencia cardíaca para alertas.
        spo2_threshold (int): Umbral de saturación de oxígeno para alertas.
    """
    user_id: str
    voice_preference: str = "female"
    feedback_style: FeedbackStyle = FeedbackStyle.POLITE
    language: str = "es-ES"
    haptic_intensity: int = 5
    power_mode: PowerMode = PowerMode.NORMAL
    active_modules: List[ModuleType] = None
    use_braille: bool = False
    use_haptic_belt: bool = True
    use_audio: bool = True
    favorite_routes: List[str] = None
    heart_rate_threshold: int = 110
    spo2_threshold: int = 90

    def __post_init__(self):
        """Inicializa listas por defecto."""
        if self.active_modules is None:
            self.active_modules = [ModuleType.BASIC]
        if self.favorite_routes is None:
            self.favorite_routes = []

    def enable_module(self, module: ModuleType) -> None:
        """Activa un módulo opcional."""
        if module not in self.active_modules:
            self.active_modules.append(module)

    def disable_module(self, module: ModuleType) -> None:
        """Desactiva un módulo opcional."""
        if module in self.active_modules:
            self.active_modules.remove(module)

    def is_module_active(self, module: ModuleType) -> bool:
        """Verifica si un módulo está activo."""
        return module in self.active_modules

    def add_favorite_route(self, route_id: str) -> None:
        """Añade una ruta a favoritos."""
        if route_id not in self.favorite_routes:
            self.favorite_routes.append(route_id)

    def __str__(self) -> str:
        return (f"Perfil(ID={self.user_id}, Voz={self.voice_preference}, "
                f"Estilo={self.feedback_style.value}, Módulos={len(self.active_modules)})")
