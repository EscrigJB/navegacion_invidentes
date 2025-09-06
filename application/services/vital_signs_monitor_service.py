"""
Monitor de signos vitales para integración con dispositivos de salud.
"""

from dataclasses import dataclass
from datetime import datetime
from ...domain.entity.user_profile import UserProfile
from ...events.health_alert_event import HealthAlertEvent
from ...ports.event_publisher import EventPublisher

@dataclass(frozen=True)
class HealthAlertEvent:
    user_id: str
    type: str
    value: float
    timestamp: datetime

class VitalSignsMonitorService:
    """
    Supervisa frecuencia cardíaca y saturación de oxígeno.
    Emite alertas si se superan los umbrales.
    """
    def __init__(self, health_adapter, event_publisher: EventPublisher):
        self.health_adapter = health_adapter
        self.event_publisher = event_publisher

    def check_vital_signs(self, profile: UserProfile) -> None:
        """Verifica signos vitales y emite alertas si es necesario."""
        hr = self.health_adapter.read_heart_rate()
        spo2 = self.health_adapter.read_spo2()

        if hr > profile.heart_rate_threshold:
            event = HealthAlertEvent(
                user_id=profile.user_id,
                type="HIGH_HEART_RATE",
                value=hr,
                timestamp=datetime.now()
            )
            self.event_publisher.publish(event)
            print(f"⚠️  Alerta médica: frecuencia cardíaca alta ({hr} ppm)")

        if spo2 < profile.spo2_threshold:
            event = HealthAlertEvent(
                user_id=profile.user_id,
                type="LOW_SPO2",
                value=spo2,
                timestamp=datetime.now()
            )
            self.event_publisher.publish(event)
            print(f"⚠️  Alerta médica: baja saturación de oxígeno ({spo2}%)")
