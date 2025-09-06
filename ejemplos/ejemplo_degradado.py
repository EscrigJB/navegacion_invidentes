"""
Ejemplo: fallo de múltiples sensores y activación del modo degradado.
"""
from application.services.system_health_monitor import SystemHealthMonitor
from ports.diagnostic_module import DiagnosticModule
from ports.event_publisher import EventPublisher

# Módulo simulado con fallo
class SimulatedFailureModule(DiagnosticModule):
    def __init__(self, module_type: str, healthy: bool):
        self._type = module_type
        self._healthy = healthy

    def run_self_test(self):
        return {
            "module": self._type,
            "healthy": self._healthy,
            "details": "Fallo simulado para demostración"
        }

    def get_module_type(self):
        return self._type

# EventPublisher simulado
class MockEventPublisher(EventPublisher):
    def publish(self, event):
        print(f"🔧 {event}")

def simular_modo_degradado():
    print("\n Simulando fallo de sensores: LiDAR + GPS + Braille")
    
    # Módulos con fallos
    modules = [
        SimulatedFailureModule("lidar", False),
        SimulatedFailureModule("gps", False),
        SimulatedFailureModule("braille", False),
        SimulatedFailureModule("tof", True),
        SimulatedFailureModule("imu", True),
    ]
    
    event_publisher = MockEventPublisher()
    health_monitor = SystemHealthMonitor(modules=modules, event_publisher=event_publisher)
    
    status = health_monitor.get_overall_status()
    print(f" Estado del sistema: {status}")
    
    if status == "DEGRADED":
        print(" Activando modo degradado: usando ToF + IMU + audio binaural")

if __name__ == "__main__":
    simular_modo_degradado()
