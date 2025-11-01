# main.py

import sys
import os
project_root = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, project_root)
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
    
"""
Punto de entrada del sistema de navegación y asistencia para personas invidentes.

Este archivo:
- Inicializa el Event Store y el Event Publisher.
- Crea el perfil del usuario.
- Arranca los servicios principales.
- Detecta y carga módulos opcionales.
- Ejecuta un bucle principal que simula la interacción del usuario.

Es el corazón del sistema, que orquesta todos los componentes.
"""

# --- Importaciones ---
from datetime import datetime
import logging
import time

# Dominio
from domain.entity.user_profile import UserProfile
from domain.enums.feedback_style import FeedbackStyle
from domain.enums.module_type import ModuleType
from domain.enums.power_mode import PowerMode

# Aplicación
from application.services.navigation_command_service import NavigationCommandService
from application.services.navigation_query_service import NavigationQueryService
from application.services.route_learning_service import RouteLearningService
from application.services.communication_service import CommunicationService
from application.services.power_manager_service import PowerManagerService
from application.services.feedback_preference_service import FeedbackPreferenceService
from application.services.system_health_monitor import SystemHealthMonitor
from application.services.sensor_fusion_engine import SensorFusionEngine
from application.commands.start_navigation_command import StartNavigationCommand
from application.queries.get_current_route_query import GetCurrentRouteQuery

# Eventos
from events.domain_event import DomainEvent
from events.system_health_check_event import SystemHealthCheckEvent
from events.obstacle_detected_event import ObstacleDetectedEvent
from events.route_created_event import RouteCreatedEvent
from events.user_profile_updated_event import UserProfileUpdatedEvent

# Puertos
from ports.event_publisher import EventPublisher

# Adaptadores
from adapters.input.lidar_adapter import LidarAdapter
from adapters.input.tof_adapter import ToFAdapter
from adapters.input.imu_adapter import IMUAdapter
from adapters.input.beacon_adapter import BeaconAdapter
from adapters.input.navilens_adapter import NavilensAdapter
from adapters.input.control_panel_adapter import ControlPanelAdapter
from adapters.input.health_sensor_adapter import HealthSensorAdapter
from adapters.output.binaural_audio_adapter import BinauralAudioAdapter
from adapters.output.haptic_belt_adapter import HapticBeltAdapter
from adapters.output.braille_line_adapter import BrailleLineAdapter
from adapters.external.traffic_system_gateway import TrafficSystemGateway
from adapters.external.smartphone_communication_adapter import SmartphoneCommunicationAdapter

# Infraestructura
from infrastructure.persistence.in_memory_event_store import InMemoryEventStore
from infrastructure.diagnostic.basic_health_module import BasicHealthModule
from infrastructure.diagnostic.advanced_health_module import AdvancedHealthModule
from infrastructure.diagnostic.braille_health_module import BrailleHealthModule
from infrastructure.diagnostic.health_module import HealthModule
from infrastructure.module.module_manager import ModuleManagerService

# --- Configuración de logging ---
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def main():
    
    """
    Función principal del sistema.
    """
    logger.info(" Iniciando sistema de navegación para personas invidentes...")

    # --- 1. Crear Event Store y Event Publisher ---
    logger.info(" Inicializando Event Store...")
    event_store = InMemoryEventStore()
    
    class ConcreteEventPublisher(EventPublisher):
        def __init__(self, store):
            self.store = store
        def publish(self, event: DomainEvent) -> None:
            self.store.append(event)
            logger.info(f" Evento publicado: {event}")
    
    event_publisher = ConcreteEventPublisher(event_store)

    # --- 2. Crear perfil de usuario ---
    logger.info("👤 Creando perfil de usuario...")
    user_profile = UserProfile(
        user_id="U001",
        feedback_style=FeedbackStyle.POLITE,
        language="es-ES",
        haptic_intensity=5,
        power_mode=PowerMode.NORMAL
    )
    logger.info(f" Perfil creado: {user_profile}")

    # --- 3. Inicializar adaptadores de salida ---
    logger.info(" Inicializando adaptadores de salida...")
    audio_adapter = BinauralAudioAdapter()
    haptic_adapter = HapticBeltAdapter()
    braille_adapter = BrailleLineAdapter(hardware=None, translator=None)
    smartphone_adapter = SmartphoneCommunicationAdapter()

    # --- 4. Inicializar adaptadores de entrada ---
    logger.info(" Inicializando adaptadores de entrada...")
    lidar_adapter = LidarAdapter()
    tof_adapter = ToFAdapter()
    imu_adapter = IMUAdapter()
    beacon_adapter = BeaconAdapter()
    navilens_adapter = NavilensAdapter(camera_adapter=None)
    control_panel = ControlPanelAdapter()
    health_adapter = HealthSensorAdapter(device_address="AA:BB:CC:DD:EE")

    # --- 5. Inicializar servicios externos ---
    logger.info(" Inicializando servicios externos...")
    traffic_gateway = TrafficSystemGateway()

    # --- 6. Inicializar servicios de aplicación ---
    logger.info("  Inicializando servicios...")
    sensor_fusion = SensorFusionEngine(
        navilens_adapter=navilens_adapter,
        beacon_adapter=beacon_adapter,
        traffic_gateway=traffic_gateway
    )
    
    navigation_command_service = NavigationCommandService(event_publisher)
    navigation_query_service = NavigationQueryService()
    route_learning_service = RouteLearningService(event_publisher)
    communication_service = CommunicationService(smartphone_adapter)
    feedback_service = FeedbackPreferenceService(user_profile)
    power_manager = PowerManagerService(event_publisher)
    
    # --- 7. Diagnóstico del sistema ---
    logger.info(" Ejecutando diagnóstico del sistema...")
    diagnostic_modules = [
        BasicHealthModule(),
        AdvancedHealthModule(),
        BrailleHealthModule(),
        HealthModule(),
    ]
    health_monitor = SystemHealthMonitor(
        modules=diagnostic_modules,
        event_publisher=event_publisher
    )
    system_status = health_monitor.get_overall_status()
    if system_status == "DEGRADED":
        audio_adapter.alert_critical("Advertencia: algunos componentes no están funcionando correctamente.")
    else:
        audio_adapter.send_feedback("Sistema listo. Bienvenido.")

    # --- 8. Gestor de módulos ---
    logger.info(" Inicializando gestor de módulos...")
    module_manager = ModuleManagerService()
    module_manager.detect_and_load_modules()
    active_modules = module_manager.get_active_modules()
    logger.info(f" Módulos activos: {[m.value for m in active_modules]}")

    # --- 9. Bucle principal del sistema ---
    logger.info(" Sistema listo. Esperando comandos...")
    try:
        while True:
            # Simular escucha de comandos
            command = None
            # En producción: voz, botón, etc.
            import random
            if random.random() < 0.1:  # Simulación de comando
                destinos = ["casa", "hospital", "farmacia", "trabajo"]
                command = StartNavigationCommand(
                    destination=random.choice(destinos),
                    user_id=user_profile.user_id
                )
                logger.info(f"  Comando de voz detectado: Ir a {command.destination}")
                navigation_command_service.handle(command)

            # Simular consulta de ruta
            if random.random() < 0.05:
                query = GetCurrentRouteQuery(user_id=user_profile.user_id)
                navigation_query_service.handle(query)

            # Verificar batería
            if power_manager.is_low_battery():
                power_manager.activate_low_power_mode()
                audio_adapter.alert_critical("Batería baja. Activando modo de supervivencia.")

            time.sleep(1)  # Ciclo de 1 segundo

    except KeyboardInterrupt:
        logger.info(" Sistema detenido por el usuario.")
    except Exception as e:
        logger.error(f" Error crítico: {e}")
        audio_adapter.alert_critical("Error en el sistema. Reiniciando...")


if __name__ == "__main__":
    main()