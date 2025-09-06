"""
Servicio que gestiona las preferencias de retroalimentación del usuario.
"""

from dataclasses import dataclass
from ...domain.entity.user_profile import UserProfile

@dataclass
class FeedbackPreferenceService:
    """
    Personaliza cómo el sistema interactúa con el usuario.
    
    Ajusta:
        - Estilo de voz (directo, educado).
        - Intensidad háptica.
        - Uso de braille.
    """
    profile: UserProfile

    def get_voice_settings(self) -> dict:
        """Devuelve la configuración de voz."""
        return {
            "voice": self.profile.voice_preference,
            "speed": "normal",
            "style": self.profile.feedback_style.value
        }

    def update_feedback_style(self, new_style: str) -> None:
        """Actualiza el estilo de retroalimentación."""
        from ...domain.enums.feedback_style import FeedbackStyle
        try:
            style = FeedbackStyle.from_string(new_style)
            old_style = self.profile.feedback_style
            self.profile.feedback_style = style
            print(f"✅ Estilo de retroalimentación cambiado de {old_style} a {style}")
        except ValueError as e:
            print(f"❌ Error: {e}")
