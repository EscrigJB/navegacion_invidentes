"""
Ejemplo: detección y uso de códigos Navilens en interiores.
"""
from adapters.input.navilens_adapter import NavilensAdapter
from adapters.input.camera_adapter import CameraAdapter
from ports.event_publisher import EventPublisher
from infrastructure.persistence.in_memory_event_store import InMemoryEventStore

# Clase concreta del EventPublisher
class MockEventPublisher(EventPublisher):
    def publish(self, event):
        print(f" {event}")

def simular_navegacion_con_navilens():
    print("\n Simulando detección de códigos Navilens en un hospital")
    
    # Crear dependencias
    event_store = InMemoryEventStore()
    event_publisher = MockEventPublisher()
    camera = CameraAdapter()
    
    # Adaptador Navilens
    navilens = NavilensAdapter(camera_adapter=camera)
    
    # Simular detección (5 ciclos)
    for i in range(5):
        print(f" Ciclo {i+1}: escaneando entorno...")
        navilens.on_data_received({"image": f"frame_{i}.jpg"})
    
    print(f"?{len(event_store.get_all())} eventos registrados")

if __name__ == "__main__":
    simular_navegacion_con_navilens()
