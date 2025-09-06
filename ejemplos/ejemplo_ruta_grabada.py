"""
Ejemplo: grabación y reproducción de ruta manual (modo entrenamiento).
"""
from application.services.route_learning_service import RouteLearningService
from ports.event_publisher import EventPublisher
from domain.valueobject.location  import Location

# EventPublisher simulado
class MockEventPublisher(EventPublisher):
    def publish(self, event):
        print(f" {event}")

def simular_grabacion_de_ruta():
    print("\n Modo entrenamiento: grabando ruta desde casa hasta la farmacia")
    
    event_publisher = MockEventPublisher()
    route_service = RouteLearningService(event_publisher=event_publisher)
    
    # Iniciar grabación
    route_service.start_recording()
    
    # Simular puntos del camino
    puntos = [
        Location(latitude=40.4168, longitude=-3.7038),
        Location(latitude=40.4175, longitude=-3.7045),
        Location(latitude=40.4180, longitude=-3.7060),
        Location(latitude=40.4190, longitude=-3.7080),
        Location(latitude=40.4200, longitude=-3.7100),  # Farmacia
    ]
    
    for i, punto in enumerate(puntos):
        route_service.add_waypoint(punto)
        print(f" Punto {i+1} añadido: {punto}")
        # Simular tiempo entre pasos
        import time; time.sleep(0.3)
    
    # Detener grabación
    route_service.stop_recording("Casa a Farmacia")
    
    # Reproducir ruta
    print("\n Reproduciendo ruta guardada...")
    route_service.guide_by_recorded_route("Casa a Farmacia")

if __name__ == "__main__":
    simular_grabacion_de_ruta()
