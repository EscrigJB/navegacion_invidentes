# camera_adapter.py
"""
Adaptador para cámaras digitales (fotográficas o en tiempo real).

Este adaptador:
- Captura imágenes del entorno.
- Las procesa para detectar códigos Navilens, texto o escenas.
- Envía los datos al motor de análisis.

Es esencial para:
- Navegación indoor con Navilens
- Reconocimiento de señales (OCR)
- Detección de personas y objetos
"""
from ports.sensor_input_port import SensorInputPort
from typing import Dict, Any
import time
import random

class CameraAdapter(SensorInputPort):
    """
    Adaptador concreto para una cámara digital o webcam.

    Simula la captura de imágenes y su procesamiento.
    En producción, se integraría con OpenCV o una API de cámara.
    """
    def __init__(self, resolution: str = "1080p", fps: int = 30):
        self.resolution = resolution
        self.fps = fps
        self.is_active = False
        self.frame_count = 0
        self.last_image = None

    def start_stream(self) -> None:
        """Inicia la transmisión de video."""
        self.is_active = True
        self.frame_count = 0
        print(f"📹 Cámara iniciada: {self.resolution} a {self.fps} FPS")

    def stop_stream(self) -> None:
        """Detiene la transmisión de video."""
        self.is_active = False
        print(f" Cámara detenida. Total de frames: {self.frame_count}")

    def capture_frame(self) -> Dict[str, Any]:
        """
        Captura un fotograma (frame) del entorno.

        Returns:
            Dict[str, Any]: Diccionario con la imagen y metadatos.
        """
        if not self.is_active:
            raise RuntimeError("La cámara no está activa")

        self.frame_count += 1
        timestamp = time.time()

        # Simulación de imagen (en producción, sería un array NumPy)
        image_id = f"frame_{self.frame_count}_{int(timestamp)}.jpg"
        
        # Simular contenido de la imagen (¿qué hay en ella?)
        possible_contents = [
            {"navilens": None, "text": None, "objects": []},
            {"navilens": "RUTA-08", "text": None, "objects": ["persona"]},
            {"navilens": None, "text": "Farmacia", "objects": ["puerta"]},
            {"navilens": "BAÑO-ACCESIBLE", "text": None, "objects": []},
            {"navilens": None, "text": "Salida", "objects": ["silla"]},
        ]
        content = random.choice(possible_contents)

        frame = {
            "image_id": image_id,
            "timestamp": timestamp,
            "resolution": self.resolution,
            "content": content,
            "raw_data": b"simulated_image_bytes"
        }

        self.last_image = frame
        return frame

    def on_data_received(self, data: Dict[str, Any]) -> None:
        """
        Método requerido por SensorInputPort.
        En este caso, no se usa directamente, ya que la cámara genera sus propios datos.
        Pero se mantiene por compatibilidad.

        Args:
            data (Dict[str, Any]): Datos externos (poco común en cámaras).
        """
        print(f" Cámara recibió datos externos (poco común): {data}")

    def get_sensor_type(self) -> str:
        """Devuelve el tipo de sensor."""
        return "camera"

    def has_navilens_code(self) -> bool:
        """
        Verifica si la última imagen contiene un código Navilens.

        Returns:
            bool: True si hay un código detectado.
        """
        if self.last_image and self.last_image["content"]["navilens"]:
            return True
        return False

    def get_navilens_code(self) -> str:
        """
        Devuelve el código Navilens detectado.

        Returns:
            str: Código (ej: "CONSULTA-3B") o None si no hay.
        """
        if self.has_navilens_code():
            return self.last_image["content"]["navilens"]
        return None

    def get_detected_text(self) -> str:
        """
        Devuelve el texto detectado en la imagen (OCR).

        Returns:
            str: Texto reconocido (ej: "Farmacia").
        """
        return self.last_image["content"]["text"] if self.last_image else None

    def get_detected_objects(self) -> list:
        """
        Devuelve los objetos detectados en la imagen.

        Returns:
            list: Lista de objetos (ej: ["persona", "puerta"]).
        """
        return self.last_image["content"]["objects"] if self.last_image else []