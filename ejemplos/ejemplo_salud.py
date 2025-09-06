"""
Ejemplo: monitorización de signos vitales con PACK-HEALTH.
"""
from application.services.vital_signs_monitor_service import VitalSignsMonitorService
from adapters.input.health_sensor_adapter import HealthSensorAdapter
from ports.event_publisher import EventPublisher
from domain.entity.user_profile import UserProfile
from domain.enums.module_type import ModuleType

# Clase concreta del EventPublisher
class MockEventPublisher(EventPublisher):
    def publish(self, event):
        print(f" {event}")

def monitorizar_salud():
    print("\n Iniciando monitor de salud (frecuencia cardíaca y SpO₂)")
    
    # Perfil del usuario
    profile = UserProfile(
        user_id="U001", 
        active_modules=[ModuleType.HEALTH],
        heart_rate_threshold=110,
        spo2_threshold=90
    )
    
    # Eventos
    event_publisher = MockEventPublisher()
    
    # Sensor de salud
    health_adapter = HealthSensorAdapter(device_address="AA:BB:CC:DD:EE", event_publisher=event_publisher)
    
    # Servicio de monitoreo
    monitor = VitalSignsMonitorService(health_adapter, event_publisher)
    
    # Simulación (10 ciclos)
    for i in range(10):
        print(f"\n--- Ciclo {i+1} ---")
        monitor.check_vital_signs(profile)

if __name__ == "__main__":
    monitorizar_salud()
